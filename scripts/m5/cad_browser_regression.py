"""Real headless Chromium regression for the CAD standard-parts case.

Starts the local CAD product on a fresh SQLite database, drives the workbench in
Chromium, captures screenshots and logs, then restarts the service against the
same database to verify persistence.
"""
from __future__ import annotations

import argparse
import contextlib
import csv
import io
import json
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def request(base: str, path: str, method: str = "GET", body: dict | None = None):
    payload = None if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        base + path,
        data=payload,
        method=method,
        headers={"Content-Type": "application/json"} if payload is not None else {},
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as response:
            return response.status, response.read(), response.headers
    except urllib.error.HTTPError as error:
        return error.code, error.read(), error.headers


def start_server(case_root: Path, db_path: Path, log_path: Path):
    server_file = case_root / "product" / "server.py"
    if not server_file.is_file():
        raise FileNotFoundError(f"CAD server not found: {server_file}")
    port = free_port()
    env = os.environ.copy()
    env.setdefault("PYTHONUTF8", "1")
    log_handle = log_path.open("ab")
    process = subprocess.Popen(
        [sys.executable, str(server_file), "--db", str(db_path), "--port", str(port)],
        cwd=case_root,
        stdout=log_handle,
        stderr=subprocess.STDOUT,
        env=env,
    )
    base = f"http://127.0.0.1:{port}"
    for _ in range(80):
        try:
            status, raw, _ = request(base, "/healthz")
            if status == 200 and json.loads(raw).get("storage") == "sqlite":
                return process, base, log_handle
        except (OSError, TimeoutError, urllib.error.URLError):
            pass
        if process.poll() is not None:
            log_handle.close()
            output = log_path.read_text(encoding="utf-8", errors="replace")
            raise RuntimeError(f"CAD server exited before startup: {output}")
        time.sleep(0.15)
    process.terminate()
    log_handle.close()
    raise RuntimeError("CAD server did not become ready")


def stop_server(process: subprocess.Popen, log_handle) -> None:
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)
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
    db_path = out / "m5-cad-browser.sqlite"
    for suffix in ("", "-wal", "-shm", "-journal"):
        candidate = Path(str(db_path) + suffix)
        if candidate.exists():
            candidate.unlink()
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

    process, base, log_handle = start_server(case_root, db_path, app_log)
    browser_version = "unknown"
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
            browser_version = browser.version
            context = browser.new_context(
                viewport={"width": 1440, "height": 960},
                device_scale_factor=1,
                accept_downloads=True,
                locale="zh-CN",
            )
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

            # 1. Product homepage / workbench
            page.goto(base + "/", wait_until="networkidle")
            expect(page.locator("#part-id")).to_contain_text("BRG-200 · R1")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "fit")
            page.screenshot(path=shots / "01-product-homepage.png", full_page=True)
            observation = page.evaluate("window.cadObservation()")
            check("webgl_model_loaded", observation["id"] == "BRG-200" and observation["objects"] > 0, observation)
            check("default_spec_20_48_14", page.locator("#shaft").input_value() == "20"
                  and page.locator("#housing").input_value() == "48"
                  and page.locator("#width").input_value() == "14")
            check("homepage_fit_status", page.locator("#fit-result").get_attribute("data-status") == "fit")

            # 2. Catalog browsing
            catalog = page.locator(".catalog")
            catalog.scroll_into_view_if_needed()
            catalog.screenshot(path=shots / "02-standard-parts-catalog.png")
            catalog_ids = page.locator("#parts button").evaluate_all("els => els.map(e => e.dataset.part)")
            check("catalog_seed_three_parts", catalog_ids == ["BRG-200", "BRG-201", "BRG-202"], catalog_ids)

            # 3. Model and specification selection
            page.get_by_role("button", name="BRG-201").click()
            expect(page.locator("#part-id")).to_contain_text("BRG-201 · R1")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "conflict")
            switched = page.evaluate("window.cadObservation()")
            check("switch_part_model_geometry", switched["id"] == "BRG-201"
                  and switched["envelope"]["maxDiameter"] == 52 and switched["envelope"]["width"] == 15, switched)
            page.screenshot(path=shots / "03-spec-selection-brg201.png", full_page=True)
            page.get_by_role("button", name="BRG-200").click()
            expect(page.locator("#part-id")).to_contain_text("BRG-200 · R1")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "fit")

            # 4. Nominal 20/47/14 verification and boundary behaviour
            page.locator("#shaft").fill("20")
            page.locator("#housing").fill("48")
            page.locator("#width").fill("14")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "fit")
            check("48_mm_nominal_fit", True)
            page.locator("#housing").fill("47")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "fit")
            check("47_mm_boundary_fit", page.locator("#lock-button").is_enabled())
            page.locator("#fit-panel").screenshot(path=shots / "04-fit-normal-47-boundary.png")

            # 5. 46 mm conflict blocks the lock
            page.locator("#housing").fill("46")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "conflict")
            expect(page.locator("#fit-result")).to_contain_text("外径空间少 1 mm（46 < 47）")
            check("46_mm_conflict_blocks_lock", page.locator("#lock-button").is_disabled())
            page.locator("#fit-panel").screenshot(path=shots / "05-conflict-46-blocked.png")
            conflict_payload = {
                "id": "BRG-200",
                "revision": 1,
                "shaft": "20",
                "housing": "46",
                "width": "14",
                "quantity": 2,
                "usage": "输送模组驱动端复核",
            }
            status, raw, _ = request(base, "/api/lock?role=engineer", "POST", conflict_payload)
            check("46_mm_api_lock_rejected_422", status == 422, raw.decode("utf-8", "replace")[:300])
            handoffs_after_conflict = json.loads(request(base, "/api/handoffs")[1])["handoffs"]
            check("conflict_creates_no_snapshot", handoffs_after_conflict == [], handoffs_after_conflict)

            # 6. Empty and invalid input handling
            page.locator("#housing").fill("")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "pending")
            check("empty_input_pending", page.locator("#lock-button").is_disabled())
            page.locator("#fit-panel").screenshot(path=shots / "06-empty-input-pending.png")
            page.locator("#housing").fill("0")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "pending")
            check("zero_input_pending", page.locator("#lock-button").is_disabled())
            page.locator("#housing").fill("-5")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "pending")
            check("negative_input_pending", page.locator("#lock-button").is_disabled())
            page.locator("#housing").fill("47")
            page.locator("#shaft").fill("20")
            page.locator("#width").fill("14")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "fit")

            # 7. Lock, handoff and CSV snapshot export
            page.locator("#lock-button").click()
            expect(page.locator("#lock-feedback")).to_contain_text("H-001 已锁定")
            page.get_by_role("link", name="打开交接").click()
            expect(page.locator("#H-001")).to_contain_text("H-001 · BRG-200 · R1")
            expect(page.locator("#H-001")).to_contain_text("20 / 47 / 14 mm")
            page.locator("#H-001").screenshot(path=shots / "07-csv-export-handoff.png")
            with page.expect_download() as download_info:
                page.get_by_role("link", name="导出 CSV").click()
            download = download_info.value
            csv_path = shots / "H-001.csv"
            download.save_as(csv_path)
            exported = list(csv.DictReader(io.StringIO(csv_path.read_text(encoding="utf-8-sig"))))
            expected_row = {
                "交接号": "H-001",
                "状态": "已锁定",
                "规格号": "BRG-200",
                "规格修订": "1",
                "孔径 d (mm)": "20",
                "外径 D (mm)": "47",
                "宽度 B (mm)": "14",
                "外径上限 (mm)": "47",
                "件数": "2",
                "用途": "输送模组驱动端复核",
            }
            check("csv_snapshot_export", len(exported) == 1
                  and all(exported[0].get(k) == v for k, v in expected_row.items()), exported)
            csv_preview = context.new_page()
            csv_preview.set_content(
                "<meta charset=utf-8><body style='font:14px/1.6 Consolas,monospace;padding:24px;background:#fff'>"
                "<h2>H-001.csv（Chromium 下载快照）</h2><pre>"
                + csv_path.read_text(encoding="utf-8-sig").replace("<", "&lt;")
                + "</pre></body>"
            )
            csv_preview.screenshot(path=shots / "08-csv-export-content.png", full_page=True)
            csv_preview.close()

            # 8. Role boundaries
            deny_draft = request(base, "/api/draft?role=engineer", "POST", {
                "id": "BRG-231",
                "name": "深沟球轴承 · 薄型教学件",
                "d": "20",
                "D": "44",
                "B": "12",
                "material": "轴承钢 / 黄铜保持架",
            })
            check("engineer_cannot_draft_403", deny_draft[0] == 403, deny_draft[1].decode("utf-8", "replace")[:200])
            page.goto(base + "/", wait_until="networkidle")
            page.get_by_role("searchbox").fill("BRG-231")
            expect(page.locator(".empty-catalog")).to_contain_text("没有符合搜索的已发布规格")
            check("engineer_cannot_see_unpublished_draft", True)
            page.screenshot(path=shots / "09-role-engineer-draft-hidden.png", full_page=True)
            admin = context.new_page()
            admin.goto(base + "/admin", wait_until="networkidle")
            draft = {
                "id": "BRG-231",
                "name": "深沟球轴承 · 薄型教学件",
                "d": "20",
                "D": "44",
                "B": "12",
                "material": "轴承钢 / 黄铜保持架",
            }
            for field, value in draft.items():
                admin.locator(f'input[name="{field}"]').fill(value)
            admin.get_by_role("button", name="保存目录草稿").click()
            row = admin.locator('.admin-row[data-part="BRG-231"]')
            expect(row).to_contain_text("发布草稿")
            check("admin_creates_draft", True)
            admin.locator("#admin").screenshot(path=shots / "10-role-admin-draft.png")
            admin.locator('.admin-row[data-part="BRG-231"]').get_by_role("button", name="发布草稿").click()
            expect(row).to_contain_text("已发布")
            admin.locator("#admin").screenshot(path=shots / "11-role-admin-published.png")
            page.reload(wait_until="networkidle")
            page.get_by_role("searchbox").fill("BRG-231")
            page.get_by_role("button", name="BRG-231").click()
            expect(page.locator("#part-id")).to_contain_text("BRG-231 · R1")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "fit")
            published_obs = page.evaluate("window.cadObservation()")
            check("engineer_sees_published_draft", published_obs["envelope"]["maxDiameter"] == 44
                  and published_obs["envelope"]["width"] == 12, published_obs)
            page.screenshot(path=shots / "12-role-published-visible.png", full_page=True)

            # 9. Restart the product server and verify persistence in Chromium
            stop_server(process, log_handle)
            process, base, log_handle = start_server(case_root, db_path, app_log)
            page.goto(base + "/handoff", wait_until="networkidle")
            expect(page.locator("#H-001")).to_contain_text("H-001 · BRG-200 · R1")
            expect(page.locator("#H-001")).to_contain_text("20 / 47 / 14 mm")
            check("handoff_persists_after_restart", True)
            page.locator("#H-001").screenshot(path=shots / "13-persistence-handoff-restart.png")
            page.goto(base + "/", wait_until="networkidle")
            expect(page.locator("#parts button")).to_have_count(4)
            page.get_by_role("searchbox").fill("BRG-231")
            page.get_by_role("button", name="BRG-231").click()
            expect(page.locator("#part-id")).to_contain_text("BRG-231 · R1")
            expect(page.locator("#fit-result")).to_have_attribute("data-status", "fit")
            check("published_part_persists_after_restart", True)
            page.screenshot(path=shots / "14-persistence-catalog-restart.png", full_page=True)

            check("no_page_errors", not [line for line in console_lines if line.startswith("[pageerror]")], console_lines)
            page_console_errors = [line for line in console_lines if line.startswith("[error]")]
            check("no_browser_console_errors", not page_console_errors, page_console_errors)
            check("no_network_errors", not network_entries, network_entries)
            browser.close()
    finally:
        with contextlib.suppress(OSError, subprocess.SubprocessError):
            stop_server(process, log_handle)

    console_log.write_text("\n".join(console_lines) + "\n", encoding="utf-8")
    network_log.write_text(json.dumps(network_entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    result = {
        "status": "PASS" if all(c["passed"] for c in checks) else "FAIL",
        "case": "cad",
        "started_at": started,
        "finished_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "browser": f"Chromium {browser_version}",
        "base_url": base,
        "checks_passed": sum(1 for c in checks if c["passed"]),
        "checks_total": len(checks),
        "checks": checks,
        "console_entries": len(console_lines),
        "network_errors": len(network_entries),
    }
    (out / "cad-browser-results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "checks": f"{result['checks_passed']}/{result['checks_total']}",
                      "browser": result["browser"]}, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
