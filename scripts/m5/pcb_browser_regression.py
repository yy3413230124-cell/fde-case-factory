"""Real headless Chromium regression for the PCB Atlas case.

Opens the rebuilt offline prototype and the rebuilt article reader with the
browser context in offline mode, verifies board rendering, component location,
network relationships, measurement/repair state transitions and data parity
with the prototype's embedded teaching dataset.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import UTC, datetime
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def extract_data(prototype_html: Path) -> dict:
    text = prototype_html.read_text(encoding="utf-8")
    match = re.search(r"const DATA\s*=\s*(\{.*?\});\s*\n", text, re.DOTALL)
    if not match:
        raise RuntimeError("embedded DATA not found in prototype")
    return json.loads(match.group(1))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--case-root", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    case_root = args.case_root.resolve()
    out = args.output_dir.resolve()
    shots = out / "browser-screenshots"
    shots.mkdir(parents=True, exist_ok=True)
    proto = case_root / "prototype-offline.html"
    article = case_root / "PCB三维检修图谱-FDE图解实战.html"
    data = extract_data(proto)
    components = {c["id"]: c for c in data["components"]}
    nets = {n["id"]: n for n in data["nets"]}
    measurements = {m["id"]: m for m in data["measurements"]}

    console_lines: list[str] = []
    external_requests: list[str] = []
    checks: list[dict] = []
    started = datetime.now(UTC).isoformat(timespec="seconds")

    def check(name: str, condition: bool, detail=None):
        checks.append({"name": name, "passed": bool(condition), "detail": detail})
        if not condition:
            raise AssertionError(f"check failed: {name} ({detail!r})")

    browser_version = "unknown"
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=[
            "--no-sandbox", "--disable-dev-shm-usage", "--enable-webgl",
            "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
        ])
        browser_version = browser.version
        context = browser.new_context(
            viewport={"width": 1512, "height": 1080}, offline=True, reduced_motion="reduce", locale="zh-CN",
        )
        page = context.new_page()

        def watch(p):
            p.on("console", lambda msg: console_lines.append(f"[{msg.type}] {msg.text}")
                 if msg.type in ("error", "warning") else None)
            p.on("pageerror", lambda err: console_lines.append(f"[pageerror] {err}"))
            p.on("request", lambda req: external_requests.append(req.url)
                 if req.url.startswith(("http:", "https:")) else None)

        watch(page)
        page.goto(proto.as_uri(), wait_until="load")
        expect(page.locator("html")).to_have_attribute("data-board-ready", "true", timeout=40000)
        page.set_default_timeout(10000)

        # 1. Project loading and offline WebGL board homepage
        expect(page.locator(".prototype-intro h2")).to_contain_text("PCB 板卡检修图谱")
        expect(page.locator("#rendererBadge")).to_contain_text("THREE.JS / WEBGL")
        expect(page.locator("#partCount")).to_have_text(str(len(data["components"])))
        expect(page.locator("#componentList [data-part]")).to_have_count(len(data["components"]))
        net_options = page.locator("#netSelect option").evaluate_all("os => os.map(o => o.value)")
        check("net_options_match_dataset", net_options == ["all"] + [n["id"] for n in data["nets"]], net_options)
        canvas_ok = page.locator("#boardHost canvas").evaluate(
            "c => !!c.getContext('webgl2') && c.width > 300 && c.height > 100")
        check("offline_webgl2_canvas_rendered", canvas_ok)
        check("dataset_counts_match_article", len(data["components"]) == 56 and len(data["nets"]) == 14)
        page.screenshot(path=shots / "01-product-homepage.png", full_page=True)

        # 2. Board view controls
        page.locator("#rotateToggle").click()
        for view in ("top", "bottom", "iso"):
            page.locator(f'[data-view="{view}"]').click()
            expect(page.locator(f'[data-view="{view}"]')).to_have_class(re.compile(r"active"))
        page.locator('[data-view="top"]').click()
        page.screenshot(path=shots / "02-pcb-main-view.png", full_page=True)

        # 3. Component location via net + search
        page.locator("#netSelect").select_option("3V3")
        page.locator("#partSearch").fill("TP3")
        page.locator('[data-part="TP3"]').click()
        expect(page.locator("#detailId")).to_have_text("TP3")
        expect(page.locator("#detailName")).to_have_text(components["TP3"]["name"])
        expect(page.locator("#detailStatus")).to_have_text("存在异常")
        tp3_measure = measurements[components["TP3"]["measurement"]]
        detail_text = page.locator("#detailContent").inner_text()
        check("tp3_detail_matches_dataset",
              f"{tp3_measure['value']:.2f}" in detail_text
              and f"{tp3_measure['low']:.2f}–{tp3_measure['high']:.2f} V" in detail_text
              and tp3_measure["source"] in detail_text, detail_text[:220])
        page.screenshot(path=shots / "03-component-locate-tp3.png", full_page=True)

        # 4. Component detail and BOM parity
        page.locator("#partSearch").fill("U3")
        page.locator('[data-part="U3"]').click()
        u3 = components["U3"]
        expect(page.locator("#detailId")).to_have_text("U3")
        expect(page.locator("#detailName")).to_have_text(u3["name"])
        expect(page.locator("#detailValue")).to_have_text(f"{u3['value']} · {u3['package']}")
        expect(page.locator("#detailStatus")).to_have_text("待分析")
        detail_text = page.locator("#detailContent").inner_text()
        check("u3_detail_matches_dataset", u3["description"] in detail_text
              and f"{len(u3['nets'])} 条" in detail_text
              and f"{tp3_measure['value']:.2f}" in detail_text, detail_text[:260])
        page.screenshot(path=shots / "04-component-detail-u3.png", full_page=True)

        # 5. Network relationships
        page.locator('[data-detail-tab="nets"]').click()
        chips = page.locator(".net-chip").evaluate_all("els => els.map(e => e.dataset.net)")
        check("u3_net_chips_match_dataset", chips == u3["nets"], chips)
        page.locator('[data-net="3V3"]').click()
        expect(page.locator("#netSelect")).to_have_value("3V3")
        nets_text = page.locator("#detailContent").inner_text()
        net_3v3 = nets["3V3"]
        expected_net_line = " · ".join(net_3v3["components"][:10])
        check("network_members_match_dataset", "3.3V供电" in nets_text and expected_net_line in nets_text,
              nets_text[:240])
        page.screenshot(path=shots / "05-network-relationships.png", full_page=True)

        # 6. Measurements and repair interactions
        page.locator('[data-app-tab="connections"]').click()
        rows_text = page.locator("#measurementRows").inner_text()
        for m in data["measurements"]:
            check(f"measurement_row_{m['id']}", m["name"] in rows_text
                  and f"{m['value']:.2f} V" in rows_text
                  and f"{m['low']}–{m['high']} V" in rows_text)
        page.screenshot(path=shots / "06-measurement-overview.png", full_page=True)
        check("connections_copy_matches_local_storage_boundary",
              "浏览器本地保存记录" in rows_text or "浏览器本地保存记录" in page.locator("#view-connections").inner_text())

        page.locator('[data-app-tab="cases"]').click()
        expect(page.locator("#caseRows tr")).to_have_count(len(data["cases"]))
        expect(page.locator("#caseTotal")).to_have_text("03")
        case_text = page.locator("#caseRows").inner_text()
        check("initial_cases_match_dataset",
              all(f"{c['id']}" in case_text and c["status"] in case_text for c in data["cases"]), case_text[:260])
        page.screenshot(path=shots / "07-repair-records-initial.png", full_page=True)

        # Learner role boundary across cases table, component repair tab and BOM
        page.locator("#roleSelect").select_option("learner")
        page.locator('[data-app-tab="cases"]').click()
        expect(page.locator("#caseRows tr")).to_have_count(1)
        expect(page.locator("#newCaseBtn")).to_be_disabled()
        page.locator('[data-app-tab="atlas"]').click()
        page.locator("#partSearch").fill("U3")
        page.locator('[data-part="U3"]').click()
        page.locator('[data-detail-tab="repair"]').click()
        learner_repair = page.locator("#detailContent").inner_text()
        check("learner_cannot_read_open_case_in_detail_tab",
              "AN-0001" not in learner_repair and page.locator("#openCaseDetail").count() == 0, learner_repair[:160])
        page.screenshot(path=shots / "07b-learner-boundary.png", full_page=True)
        page.locator('[data-app-tab="bom"]').click()
        bom_text = page.locator("#bomRows").inner_text()
        check("learner_bom_hides_open_case_status", "待分析" not in bom_text and "待复核" not in bom_text, bom_text[:200])
        page.locator('[data-app-tab="help"]').click()
        check("help_removes_fake_reset_claim", "恢复演示数据" not in page.locator("#view-help").inner_text())

        def fill_repair(value: str):
            page.locator('[name="cause"]').fill("仿真：模拟读数偏离参考范围")
            page.locator('[name="repair"]').fill("仿真：确认教学任务中的元件关联")
            page.locator('[name="reading"]').fill(value)
            page.locator('[name="verification"]').fill("仿真：同一测试点的复测演练")

        page.locator("#roleSelect").select_option("engineer")
        page.locator('[data-app-tab="cases"]').click()
        page.locator('[data-case="AN-0001"]').click()
        expect(page.locator("#modalTitle")).to_have_text("提交检修与复测")
        expect(page.locator('[name="reading"]')).to_have_value("")
        fill_repair("3.60")
        page.locator("#modalSubmit").click()
        expect(page.locator("#toast")).to_contain_text("复测值须在 3.14–3.47 V 范围内")
        expect(page.locator("#modalTitle")).to_be_visible()
        expect(page.locator('[name="reading"]')).to_have_value("3.60")
        check("out_of_range_reading_blocked_with_chinese_message", True)
        page.screenshot(path=shots / "08-repair-invalid-reading.png", full_page=True)
        fill_repair("3.31")
        page.locator("#modalSubmit").click()
        expect(page.locator("#modalTitle")).not_to_be_visible()
        expect(page.locator("tr").filter(has_text="AN-0001")).to_contain_text("待复核")
        page.locator('[data-app-tab="connections"]').click()
        expect(page.locator("#measurementRows")).to_contain_text("2.86 V")
        check("pending_review_does_not_change_public_reading", "3.31" not in page.locator("#measurementRows").inner_text())
        page.locator('[data-app-tab="cases"]').click()
        page.screenshot(path=shots / "09-repair-pending.png", full_page=True)

        page.locator("#roleSelect").select_option("manager")
        page.locator('[data-app-tab="cases"]').click()
        page.locator('[data-case="AN-0001"]').click()
        expect(page.locator("#modalTitle")).to_have_text("主管复核")
        page.locator('[name="decision"]').select_option("return")
        page.locator('[name="note"]').fill("请补充模拟复测的参考范围")
        page.locator("#modalSubmit").click()
        expect(page.locator("tr").filter(has_text="AN-0001")).to_contain_text("待分析")
        page.locator('[data-case="AN-0001"]').click()
        modal_text = page.locator("#modalBody").inner_text()
        check("return_keeps_first_reading_history", "退回补充" in modal_text and "3.31 V" in modal_text, modal_text[:260])
        page.screenshot(path=shots / "10-repair-returned-history.png", full_page=True)
        page.locator("#modalCancel").click()

        page.locator("#roleSelect").select_option("engineer")
        page.locator('[data-app-tab="cases"]').click()
        page.locator('[data-case="AN-0001"]').click()
        fill_repair("3.29")
        page.locator("#modalSubmit").click()
        expect(page.locator("tr").filter(has_text="AN-0001")).to_contain_text("待复核")
        page.locator("#roleSelect").select_option("manager")
        page.locator('[data-app-tab="cases"]').click()
        page.locator('[data-case="AN-0001"]').click()
        page.locator('[name="decision"]').select_option("approve")
        page.locator('[name="note"]').fill("核对了仿真复测范围，同意关闭")
        page.locator("#modalSubmit").click()
        expect(page.locator("tr").filter(has_text="AN-0001")).to_contain_text("已关闭")
        page.screenshot(path=shots / "11-status-closed.png", full_page=True)

        page.locator('[data-app-tab="connections"]').click()
        expect(page.locator("#measurementRows")).to_contain_text("3.29 V")
        check("approved_reading_updates_shared_measurement", True)
        page.locator('[data-app-tab="atlas"]').click()
        page.locator("#partSearch").fill("TP3")
        page.locator('[data-part="TP3"]').click()
        expect(page.locator("#detailId")).to_have_text("TP3")
        page.locator('[data-detail-tab="overview"]').click()
        expect(page.locator("#detailContent")).to_contain_text("3.29")
        page.screenshot(path=shots / "12-final-measurement-sync.png", full_page=True)
        page.reload(wait_until="load")
        expect(page.locator("html")).to_have_attribute("data-board-ready", "true", timeout=40000)
        page.locator('[data-app-tab="connections"]').click()
        expect(page.locator("#measurementRows")).to_contain_text("3.29 V")
        check("practice_state_persists_after_reload", True)
        context.close()

        # 7. Offline article reader with embedded workbench
        reader_context = browser.new_context(viewport={"width": 1440, "height": 960}, offline=True, locale="zh-CN")
        reader = reader_context.new_page()
        reader.on("console", lambda msg: console_lines.append(f"[{msg.type}] {msg.text}")
                  if msg.type in ("error", "warning") else None)
        reader.on("pageerror", lambda err: console_lines.append(f"[pageerror] {err}"))
        reader.on("request", lambda req: external_requests.append(req.url)
                  if req.url.startswith(("http:", "https:")) else None)
        reader.goto(article.as_uri(), wait_until="load")
        reader.evaluate("document.fonts.ready")
        expect(reader.locator("h1")).to_contain_text("PCB 三维检修图谱")
        check("article_has_seven_sections", reader.locator("main section").count() == 7)
        images_ok = reader.evaluate(
            "[...document.images].every(i => i.complete && i.naturalWidth > 0) && document.documentElement.scrollWidth <= innerWidth")
        check("article_images_and_layout_ok", images_ok)
        reader.screenshot(path=shots / "13-offline-article-reader.png", full_page=True)
        reader.locator("#open-workbench").click()
        frame = reader.frame_locator("#workbench")
        expect(frame.locator("html")).to_have_attribute("data-board-ready", "true", timeout=40000)
        frame.locator("#partSearch").fill("TP3")
        frame.locator('[data-part="TP3"]').click()
        expect(frame.locator("#detailId")).to_have_text("TP3")
        expect(frame.locator("#detailContent")).to_contain_text("2.86")
        check("embedded_workbench_offline_ready", True)
        reader.screenshot(path=shots / "14-offline-article-workbench.png", full_page=True)
        reader_context.close()

        # 8. Pre-seeded pending case AN-0002 must be approvable
        seed_context = browser.new_context(viewport={"width": 1512, "height": 1080}, offline=True, reduced_motion="reduce", locale="zh-CN")
        seed_page = seed_context.new_page()
        seed_page.on("console", lambda msg: console_lines.append(f"[{msg.type}] {msg.text}")
                     if msg.type in ("error", "warning") else None)
        seed_page.on("pageerror", lambda err: console_lines.append(f"[pageerror] {err}"))
        seed_page.on("request", lambda req: external_requests.append(req.url)
                     if req.url.startswith(("http:", "https:")) else None)
        seed_page.goto(proto.as_uri(), wait_until="load")
        expect(seed_page.locator("html")).to_have_attribute("data-board-ready", "true", timeout=40000)
        seed_page.locator("#roleSelect").select_option("manager")
        seed_page.locator('[data-app-tab="cases"]').click()
        seed_page.locator('[data-case="AN-0002"]').click()
        expect(seed_page.locator("#modalTitle")).to_have_text("主管复核")
        seed_page.locator('[name="decision"]').select_option("approve")
        seed_page.locator('[name="note"]').fill("同意关闭预置待复核工单")
        seed_page.locator("#modalSubmit").click()
        expect(seed_page.locator("#modalTitle")).not_to_be_visible()
        expect(seed_page.locator("tr").filter(has_text="AN-0002")).to_contain_text("已关闭")
        check("preseeded_pending_case_an0002_can_be_approved", True)
        seed_page.screenshot(path=shots / "15-an0002-approved.png", full_page=True)
        seed_page.locator('[data-app-tab="connections"]').click()
        expect(seed_page.locator("#measurementRows")).to_contain_text("24.08 V")
        seed_context.close()

        console_errors = [line for line in console_lines if line.startswith(("[error]", "[pageerror]"))]
        check("no_external_requests", not external_requests, external_requests)
        check("no_console_or_page_errors", not console_errors, console_errors)
        browser.close()

    (out / "console.log").write_text("\n".join(console_lines) + "\n", encoding="utf-8")
    (out / "network-errors.log").write_text(
        json.dumps({"external_requests": external_requests}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    result = {
        "status": "PASS" if all(c["passed"] for c in checks) else "FAIL",
        "case": "pcb",
        "started_at": started,
        "finished_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "browser": f"Chromium {browser_version}",
        "checks_passed": sum(1 for c in checks if c["passed"]),
        "checks_total": len(checks),
        "checks": checks,
        "console_entries": len(console_lines),
        "external_requests": len(external_requests),
    }
    (out / "pcb-browser-results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "checks": f"{result['checks_passed']}/{result['checks_total']}",
                      "browser": result["browser"]}, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
