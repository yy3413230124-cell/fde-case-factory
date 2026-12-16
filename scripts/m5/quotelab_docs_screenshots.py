"""Regenerate the 8 QUOTELAB docs screenshots from a live local server."""
from __future__ import annotations

import argparse
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--case-root", type=Path, required=True)
    args = parser.parse_args()
    case_root = args.case_root.resolve()
    tmp = Path(tempfile.mkdtemp(prefix="quotelab-docs-"))
    port = free_port()
    env = os.environ.copy()
    env.update({"QUOTELAB_DB_PATH": str(tmp / "docs.db"), "PYTHONPATH": str(case_root),
                "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"})
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", str(port)],
        cwd=case_root, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    base = f"http://127.0.0.1:{port}"
    try:
        for _ in range(150):
            try:
                with urllib.request.urlopen(base + "/api/health", timeout=2) as resp:
                    if resp.status == 200:
                        break
            except (OSError, TimeoutError, urllib.error.URLError):
                pass  # service still starting
            time.sleep(0.2)
        shots = case_root / "screenshots"
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
            page = browser.new_context(viewport={"width": 1440, "height": 1050}, locale="zh-CN").new_page()
            page.goto(base + "/", wait_until="networkidle")
            expect(page.locator("h1")).to_contain_text("非标报价工作台")
            page.locator('button.nav-item[data-page="overview"]').click()
            expect(page.locator("h1")).to_contain_text("经营总览")
            page.screenshot(path=shots / "01_经营总览_真实浏览器.png", full_page=True)
            page.locator('button.nav-item[data-page="quote"]').click()
            expect(page.locator("h1")).to_contain_text("非标报价工作台")
            page.locator('#quoteForm select[name="material"]').select_option("304")
            page.locator('#quoteForm select[name="process"]').select_option("铣削")
            page.locator('#quoteForm select[name="finish"]').select_option("镀锌")
            page.locator('#quoteForm select[name="tolerance"]').select_option("精密")
            page.locator('#quoteForm input[name="volume_cm3"]').fill("120")
            page.locator('#quoteForm input[name="qty"]').fill("100")
            page.locator('#quoteForm input[name="low_conf_fields"][value="tolerance"]').check()
            page.get_by_role("button", name="计算并保存草稿").click()
            expect(page.locator("#quoteResult")).to_contain_text("待人工确认")
            page.screenshot(path=shots / "02_报价计算结果_真实浏览器.png", full_page=True)
            page.locator('button.nav-item[data-page="rfqs"]').click()
            expect(page.locator("h1")).to_contain_text("询价管理")
            page.screenshot(path=shots / "03_询价管理_真实浏览器.png", full_page=True)
            page.locator('button.nav-item[data-page="reviews"]').click()
            expect(page.locator("h1")).to_contain_text("人工复核中心")
            page.screenshot(path=shots / "04_人工复核队列_真实浏览器.png", full_page=True)
            page.locator(".review-card").get_by_role("button", name="开始复核").click()
            form = page.locator("#reviewForm")
            expect(form).to_be_visible()
            form.locator('select[name="action"]').select_option("revise")
            form.locator('input[name="confirmed_price"]').fill("188.80")
            form.locator('input[name="reason"]').fill("教学工艺单确认普通公差；188.80 元是演示人工报价")
            form.locator('textarea[name="corrected_fields"]').fill('{"tolerance":"普通"}')
            form.locator('input[name="use_for_training"]').check()
            form.get_by_role("button", name="保存复核结果").click()
            expect(page.locator("#toast")).to_contain_text("复核已保存")
            expect(page.locator("#pageRoot")).to_contain_text("已完成复核")
            page.locator('button.nav-item[data-page="rules"]').click()
            expect(page.locator("h1")).to_contain_text("成本规则库")
            page.screenshot(path=shots / "05_成本规则版本_真实浏览器.png", full_page=True)
            page.locator('button.nav-item[data-page="flywheel"]').click()
            expect(page.locator("h1")).to_contain_text("校准实验")
            page.locator('#trainForm select[name="base_sample_count"]').select_option("80")
            page.get_by_role("button", name="运行训练并生成模型版本").click()
            expect(page.locator("#trainResult")).to_contain_text("未切换当前模型")
            expect(page.locator("#trainResult")).to_contain_text("81 条训练样本")
            page.screenshot(path=shots / "06_数据飞轮训练_真实浏览器.png", full_page=True)
            page.locator('button.nav-item[data-page="evaluation"]').click()
            expect(page.locator("h1")).to_contain_text("模型评测中心")
            page.locator("#runEval").click()
            expect(page.locator("#toast")).to_contain_text("评测已完成并保存")
            page.screenshot(path=shots / "07_模型评测中心_真实浏览器.png", full_page=True)
            page.locator('button.nav-item[data-page="archive"]').click()
            expect(page.locator("h1")).to_contain_text("报价档案")
            page.screenshot(path=shots / "08_报价档案_真实浏览器.png", full_page=True)
            browser.close()
        print("docs screenshots written:", len(list(shots.glob("0[1-8]_*.png"))))
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
