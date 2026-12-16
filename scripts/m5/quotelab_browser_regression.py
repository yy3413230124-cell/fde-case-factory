"""Real headless Chromium regression for the QUOTELAB case.

Starts the FastAPI quote workbench against a fresh SQLite database, walks the
quote -> review -> archive -> training/evaluation flow in Chromium, captures
screenshots and logs, then restarts the service to verify persistence. It also
opens the offline reader while the browser context is offline.
"""
from __future__ import annotations

import argparse
import contextlib
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urljoin

from playwright.sync_api import expect, sync_playwright


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def api_get(base: str, path: str):
    with urllib.request.urlopen(base + path, timeout=20) as response:
        return json.loads(response.read())


def start_server(case_root: Path, db_path: Path, log_path: Path):
    port = free_port()
    env = os.environ.copy()
    env.update({
        "QUOTELAB_DB_PATH": str(db_path),
        "PYTHONPATH": str(case_root),
        "PYTHONUTF8": "1",
        "PYTHONIOENCODING": "utf-8",
    })
    log_handle = log_path.open("ab")
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", str(port)],
        cwd=case_root, env=env, stdout=log_handle, stderr=subprocess.STDOUT,
    )
    base = f"http://127.0.0.1:{port}"
    for _ in range(150):
        try:
            with urllib.request.urlopen(base + "/api/health", timeout=2) as resp:
                if resp.status == 200:
                    return proc, base, log_handle
        except (OSError, TimeoutError, urllib.error.URLError):
            if proc.poll() is not None:
                log_handle.close()
                raise RuntimeError("QUOTELAB server exited before startup: " + log_path.read_text(encoding="utf-8", errors="replace")) from None
        time.sleep(0.2)
    proc.terminate()
    log_handle.close()
    raise RuntimeError("QUOTELAB server did not become ready")


def stop_server(proc: subprocess.Popen, log_handle) -> None:
    if proc.poll() is None:
        proc.terminate()
        try:
            proc.wait(timeout=8)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=8)
    log_handle.close()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--case-root", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    case_root = args.case_root.resolve()
    out = args.output_dir.resolve()
    shots = out / "browser-screenshots"
    shots.mkdir(parents=True, exist_ok=True)
    db_dir = out / "database"
    if db_dir.exists():
        shutil.rmtree(db_dir)
    db_dir.mkdir(parents=True)
    db_path = db_dir / "quotelab-m5-browser.db"
    app_log = out / "application.log"
    console_log = out / "console.log"
    network_log = out / "network-errors.log"
    app_log.write_text("", encoding="utf-8")
    console_lines: list[str] = []
    network_entries: list[dict] = []
    checks: list[dict] = []
    started = datetime.now(UTC).isoformat(timespec="seconds")

    def check(name: str, condition: bool, detail=None):
        checks.append({"name": name, "passed": bool(condition), "detail": detail})
        if not condition:
            raise AssertionError(f"check failed: {name} ({detail!r})")

    proc, base, log_handle = start_server(case_root, db_path, app_log)
    browser_version = "unknown"
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
            browser_version = browser.version
            context = browser.new_context(viewport={"width": 1440, "height": 1050}, locale="zh-CN", accept_downloads=True)
            page = context.new_page()

            def on_console(msg):
                if msg.type in ("error", "warning"):
                    console_lines.append(f"[{msg.type}] {msg.text} @ {msg.location.get('url')}")

            page.on("console", on_console)
            page.on("pageerror", lambda err: console_lines.append(f"[pageerror] {err}"))
            page.on(
                "requestfailed",
                lambda req: network_entries.append({"url": req.url, "failure": req.failure})
                if req.failure != "net::ERR_ABORTED"
                else None,
            )
            page.on(
                "response",
                lambda resp: network_entries.append({"url": resp.url, "status": resp.status})
                if resp.status >= 400 and resp.url.startswith(base)
                else None,
            )

            # 1. Workbench homepage
            page.goto(base + "/", wait_until="networkidle")
            expect(page.locator("h1")).to_contain_text("非标报价工作台")
            expect(page.locator("#apiStatusText")).to_contain_text("服务已连接")
            expect(page.locator("#quoteForm")).to_be_visible()
            page.screenshot(path=shots / "01-quote-workbench-home.png", full_page=True)
            overview_before = api_get(base, "/api/overview")
            check("rfq_seed_600", overview_before["rfq_count"] == 600, overview_before["rfq_count"])

            # 2. Browse RFQ records and open a detail
            page.locator('button.nav-item[data-page="rfqs"]').click()
            expect(page.locator("h1")).to_contain_text("询价管理")
            expect(page.locator(".pagination")).to_contain_text("共 600 条")
            expect(page.locator("table tbody tr")).to_have_count(10)
            page.screenshot(path=shots / "02-rfq-list.png", full_page=True)
            first_row = page.locator("table tbody tr").first
            rfq_id = first_row.locator("td").first.inner_text().strip()
            rfq_detail = api_get(base, "/api/rfqs/" + rfq_id)["rfq"]
            first_row.get_by_role("button", name="载入报价").click()
            expect(page.locator("h1")).to_contain_text("非标报价工作台")
            expect(page.locator("#quoteForm")).to_be_visible()
            expect(page.locator("#quoteForm select[name=material]")).to_have_value(rfq_detail["material"])
            check("rfq_detail_matches_backend",
                  abs(float(page.locator("#quoteForm input[name=volume_cm3]").input_value()) - float(rfq_detail["volume_cm3"])) < 1e-6
                  and int(page.locator("#quoteForm input[name=qty]").input_value()) == int(rfq_detail["qty"]),
                  rfq_id)
            page.screenshot(path=shots / "03-rfq-detail-loaded.png", full_page=True)

            # 3. Select materials/process parameters and compute rule cost
            page.locator("#resetQuoteForm").click()
            expect(page.locator("#quoteForm")).to_be_visible()
            page.locator('#quoteForm select[name="material"]').select_option("304")
            page.locator('#quoteForm select[name="process"]').select_option("铣削")
            page.locator('#quoteForm select[name="finish"]').select_option("镀锌")
            page.locator('#quoteForm select[name="tolerance"]').select_option("精密")
            page.locator('#quoteForm input[name="volume_cm3"]').fill("120")
            page.locator('#quoteForm input[name="qty"]').fill("100")
            page.locator('#quoteForm input[name="low_conf_fields"][value="tolerance"]').check()
            page.locator('#quoteForm select[name="model_key"]').select_option("calibrated")
            page.get_by_role("button", name="计算并保存草稿").click()
            expect(page.locator("#quoteResult")).to_contain_text("待人工确认")
            quote_record = api_get(base, "/api/quotes?limit=5")["items"][0]
            reviews = api_get(base, "/api/reviews")["items"]
            review_record = next(item for item in reviews if item["status"] == "待复核")
            breakdown = quote_record["breakdown"]
            recomputed = round(
                breakdown["material_cost"] + breakdown["labor_cost"] + breakdown["finish_cost"]
                + breakdown["management_cost"] + breakdown["rounding_adjustment"], 2,
            )
            check("breakdown_sums_to_rule_cost", abs(recomputed - quote_record["rule_cost"]) <= 0.01,
                  {"recomputed": recomputed, "rule_cost": quote_record["rule_cost"], "breakdown": breakdown})
            check("low_confidence_field_detected", review_record["low_conf_fields"] == ["tolerance"], review_record["low_conf_fields"])
            result_text = page.locator("#quoteResult").inner_text()
            check("ui_matches_backend_quote_price", f"{quote_record['unit_price']:,.2f}" in result_text
                  and f"{quote_record['rule_cost']:,.2f}" in result_text, result_text[:300])
            page.screenshot(path=shots / "04-cost-calculation.png", full_page=True)
            page.locator("#quoteResult").screenshot(path=shots / "05-quote-result.png")

            # 4. Low-confidence review queue and manual review
            page.get_by_role("button", name="打开复核队列").click()
            expect(page.locator("h1")).to_contain_text("人工复核中心")
            expect(page.locator(".review-card")).to_have_count(1)
            expect(page.locator(".review-card")).to_contain_text("公差待确认")
            page.screenshot(path=shots / "06-low-confidence-review-queue.png", full_page=True)
            page.locator(".review-card").get_by_role("button", name="开始复核").click()
            form = page.locator("#reviewForm")
            expect(form).to_be_visible()
            check("training_opt_in_default_off", not form.locator('input[name="use_for_training"]').is_checked())
            check("confirmed_price_not_prefilled", form.locator('input[name="confirmed_price"]').input_value() == "")
            form.locator('select[name="action"]').select_option("revise")
            form.locator('input[name="confirmed_price"]').fill("188.80")
            form.locator('input[name="reason"]').fill("教学工艺单确认普通公差；188.80 元是演示人工报价")
            form.locator('textarea[name="corrected_fields"]').fill('{"tolerance":"普通"}')
            page.screenshot(path=shots / "07-manual-review-modal.png", full_page=True)
            form.locator('input[name="use_for_training"]').check()
            form.get_by_role("button", name="保存复核结果").click()
            expect(page.locator("#toast")).to_contain_text("复核已保存")
            expect(page.locator("#pageRoot")).to_contain_text("已完成复核")
            page.screenshot(path=shots / "08-manual-review-completed.png", full_page=True)
            quotes_after_review = api_get(base, "/api/quotes?limit=20")["items"]
            original = next(q for q in quotes_after_review if q["id"] == quote_record["id"])
            revised = next(q for q in quotes_after_review if q["model_key"] == "manual_review")
            check("original_quote_unchanged", original["unit_price"] == quote_record["unit_price"]
                  and original["rules_version"] == quote_record["rules_version"])
            check("manual_review_quote_saved", abs(revised["unit_price"] - 188.80) < 1e-6
                  and revised["rules_version"] == quote_record["rules_version"], revised["id"])
            orig_rfq = api_get(base, "/api/rfqs/" + quote_record["rfq_id"])["rfq"]
            rev_rfq = api_get(base, "/api/rfqs/" + revised["rfq_id"])["rfq"]
            check("revision_traceability", orig_rfq["tolerance"] == "精密" and rev_rfq["tolerance"] == "普通"
                  and rev_rfq["source_ref"] == orig_rfq["id"], {"orig": orig_rfq["id"], "revised": rev_rfq["id"]})
            check("training_sample_recorded", api_get(base, "/api/overview")["training_samples"] == 1)

            # 5. Quote archive / history and UI persistence
            page.locator('button.nav-item[data-page="archive"]').click()
            expect(page.locator("h1")).to_contain_text("报价档案")
            expect(page.locator("table tbody tr")).to_have_count(2)
            archive_text = page.locator("table tbody").inner_text()
            check("archive_lists_both_quotes", quote_record["id"] in archive_text and revised["id"] in archive_text)
            page.screenshot(path=shots / "09-quote-archive-history.png", full_page=True)

            # 6. Algorithm training candidate (must stay inactive) and evaluation
            page.locator('button.nav-item[data-page="flywheel"]').click()
            expect(page.locator("h1")).to_contain_text("校准实验")
            page.locator('#trainForm select[name="base_sample_count"]').select_option("80")
            page.get_by_role("button", name="运行训练并生成模型版本").click()
            expect(page.locator("#trainResult")).to_contain_text("未切换当前模型")
            models = api_get(base, "/api/models")["items"]
            candidate = next(m for m in models if "candidate_comparison" in m["metrics"])
            current = api_get(base, "/api/overview")
            check("candidate_trained_81_samples", candidate["sample_count"] == 81, candidate["version"])
            check("candidate_not_auto_activated", candidate["active"] is False
                  and current["model_version"] != candidate["version"], candidate["metrics"]["candidate_comparison"])
            active_model = next(m for m in models if m["active"])
            active_mape = next(m["mape"] for m in active_model["metrics"]["models"] if m["key"] == "calibrated")
            candidate_mape = next(m["mape"] for m in candidate["metrics"]["models"] if m["key"] == "calibrated")
            page.screenshot(path=shots / "10-algorithm-training-candidate.png", full_page=True)

            page.locator('button.nav-item[data-page="overview"]').click()
            expect(page.locator("h1")).to_contain_text("经营总览")
            overview_bars = page.locator(".bar-list").first.inner_text()
            check("overview_shows_active_model_metrics",
                  f"{active_mape}%" in overview_bars and f"{candidate_mape}%" not in overview_bars,
                  {"active": active_mape, "candidate": candidate_mape, "text": overview_bars[:200]})

            page.locator('button.nav-item[data-page="evaluation"]').click()
            expect(page.locator("h1")).to_contain_text("模型评测中心")
            expect(page.locator(".grid.three-col")).to_contain_text(f"{active_mape}%")
            eval_cards = page.locator(".grid.three-col").inner_text()
            check("evaluation_shows_active_model_not_candidate",
                  f"{candidate_mape}%" not in eval_cards, {"active": active_mape, "candidate": candidate_mape})
            check("evaluation_pill_names_active_version",
                  active_model["version"] in page.locator(".head-meta").inner_text())
            page.locator("#runEval").click()
            expect(page.locator("#toast")).to_contain_text("评测已完成并保存")
            expect(page.locator("table tbody tr")).to_have_count(1)
            evals = api_get(base, "/api/evaluations")["items"]
            check("evaluation_record_uses_active_model", evals[0]["model_version"] == active_model["version"],
                  evals[0]["model_version"])
            page.screenshot(path=shots / "11-algorithm-evaluation.png", full_page=True)

            # 7. Page refresh and service restart persistence
            page.reload(wait_until="networkidle")
            page.locator('button.nav-item[data-page="archive"]').click()
            expect(page.locator("table tbody tr")).to_have_count(2)
            stop_server(proc, log_handle)
            proc, base, log_handle = start_server(case_root, db_path, app_log)
            page.goto(base + "/", wait_until="networkidle")
            expect(page.locator("h1")).to_contain_text("非标报价工作台")
            page.locator('button.nav-item[data-page="archive"]').click()
            expect(page.locator("table tbody tr")).to_have_count(2)
            expect(page.locator("table tbody")).to_contain_text(revised["id"])
            check("persisted_after_restart", api_get(base, "/api/overview")["quote_count"] == 2
                  and api_get(base, "/api/overview")["training_samples"] == 1)
            page.screenshot(path=shots / "12-persistence-after-restart.png", full_page=True)

            # 8. Offline reader (offline browser context, file:// URL)
            reader = case_root / "dist" / "非标制造智能报价-FDE实战.html"
            check("reader_html_exists", reader.is_file(), str(reader))
            offline_context = browser.new_context(viewport={"width": 1440, "height": 950}, locale="zh-CN", offline=True)
            offline_page = offline_context.new_page()
            offline_errors: list[str] = []
            offline_external: list[str] = []
            offline_page.on("pageerror", lambda err: offline_errors.append(str(err)))
            offline_page.on("request", lambda req: offline_external.append(req.url)
                            if req.url.startswith(("https:", "http:")) else None)
            offline_page.goto(reader.resolve().as_uri(), wait_until="load")
            offline_page.evaluate("document.fonts.ready")
            expect(offline_page.locator("h1")).to_contain_text("非标制造智能报价")
            offline_page.locator("#qty").evaluate("(e)=>{e.value=250;e.dispatchEvent(new Event('input'))}")
            expect(offline_page.locator("#demo")).to_contain_text("250 件")
            images_ok = offline_page.locator("img").evaluate_all("(ims)=>ims.every(i=>i.complete && i.naturalWidth>0)")
            check("offline_reader_no_external_or_errors", not offline_external and not offline_errors and images_ok,
                  {"external": offline_external, "errors": offline_errors, "images_ok": images_ok})
            offline_page.screenshot(path=shots / "13-offline-reader.png", full_page=True)
            offline_context.close()

            # 9. Article/docs consistency and reader markdown
            article_resp = context.request.get(base + "/article")
            article_html = article_resp.text()
            check("article_route_serves_repaired_article", article_resp.status == 200
                  and "我把一套非标制造报价算法" in article_html and "10.26%" not in article_html
                  and "路由桥接" not in article_html, article_resp.status)
            docs_md = case_root / "docs" / "FDE_非标制造智能报价引擎.md"
            md_text = docs_md.read_text(encoding="utf-8")
            md_refs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md_text)
            missing_md = [ref for ref in md_refs if not (docs_md.parent / ref).resolve().is_file()]
            check("docs_markdown_images_exist", not missing_md, missing_md)
            check("docs_claims_updated", "10.26%" not in md_text and "reports/" not in md_text
                  and "Codex 交接" not in md_text and "路由桥接" not in md_text)
            index_html = (case_root / "docs" / "index.html").read_text(encoding="utf-8")
            index_srcs = re.findall(r'<img[^>]+src="([^"]+)"', index_html)
            index_statuses = []
            for src in index_srcs:
                if src.startswith(("data:", "http")):
                    continue
                url = urljoin(base + "/article", src)
                status = context.request.get(url).status
                index_statuses.append((src, status))
            check("docs_index_images_served", bool(index_statuses)
                  and all(status == 200 for _, status in index_statuses), index_statuses)
            check("docs_index_claims_updated", "10.26%" not in index_html and "Codex 交接" not in index_html
                  and "路由桥接" not in index_html)
            reader_md = (case_root / "reader" / "case-study.md").read_text(encoding="utf-8")
            check("reader_markdown_has_gfm_tables", reader_md.count("| --- |") >= 3
                  and "| 方案 | 能解决的问题与代价 |" in reader_md
                  and "| 规则项 | 真实样本结果 |" in reader_md
                  and "| 材料 | ¥" in reader_md, reader_md[:600])

            page_console_errors = [line for line in console_lines if line.startswith("[error]")]
            check("no_page_errors", not [line for line in console_lines if line.startswith("[pageerror]")], console_lines)
            check("no_browser_console_errors", not page_console_errors, page_console_errors)
            check("no_network_errors", not network_entries, network_entries)
            browser.close()
    finally:
        with contextlib.suppress(OSError, subprocess.SubprocessError):
            stop_server(proc, log_handle)

    console_log.write_text("\n".join(console_lines) + "\n", encoding="utf-8")
    network_log.write_text(json.dumps(network_entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    result = {
        "status": "PASS" if all(c["passed"] for c in checks) else "FAIL",
        "case": "quotelab",
        "started_at": started,
        "finished_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "browser": f"Chromium {browser_version}",
        "checks_passed": sum(1 for c in checks if c["passed"]),
        "checks_total": len(checks),
        "checks": checks,
        "console_entries": len(console_lines),
        "network_errors": len(network_entries),
    }
    (out / "quotelab-browser-results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "checks": f"{result['checks_passed']}/{result['checks_total']}",
                      "browser": result["browser"]}, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
