from __future__ import annotations

import html
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

import fitz
from markdown_it import MarkdownIt
from PIL import Image
from playwright.sync_api import sync_playwright

from fdecase.workspace import WorkspaceError, atomic_write, resolve_workspace


@dataclass(frozen=True)
class Check:
    name: str
    status: str
    detail: str


def run_quality_checks(workspace: Path) -> tuple[Path, list[Check]]:
    root = resolve_workspace(workspace)
    article_path = root / "article.md"
    if not article_path.is_file():
        raise WorkspaceError("article.md is required.")
    article = article_path.read_text(encoding="utf-8")
    tokens = MarkdownIt("default", {"html": False}).parse(article)
    headings = [t for t in tokens if t.type == "heading_open"]
    h1 = sum(t.tag == "h1" for t in headings)
    checks = [
        Check("content.nonempty", "PASS" if article.strip() else "FAIL", "article.md content"),
        Check("content.h1", "PASS" if h1 == 1 else "FAIL", f"Expected one H1; found {h1}."),
    ]
    previous, hierarchy = 0, []
    for token in headings:
        level = int(token.tag[1])
        if previous and level > previous + 1:
            hierarchy.append(f"H{level} skips after H{previous}")
        previous = level
    checks.append(Check("content.heading-hierarchy", "FAIL" if hierarchy else "PASS",
                        "; ".join(hierarchy) or "Heading levels are sequential."))

    images, links = [], []
    for block in tokens:
        for token in block.children or []:
            if token.type == "image":
                images.append(token.attrGet("src") or "")
            elif token.type == "link_open":
                links.append(token.attrGet("href") or "")
    bad_images, bad_svg = [], []
    for ref in images:
        parsed = urlsplit(ref)
        if parsed.scheme in ("http", "https"):
            continue
        path = Path(unquote(parsed.path))
        target = root / path
        if parsed.scheme or parsed.netloc or path.is_absolute() or ".." in path.parts or not target.is_file() or target.is_symlink():
            bad_images.append(ref)
        elif target.suffix.lower() == ".svg":
            try:
                ET.parse(target)
            except (ET.ParseError, OSError):
                bad_svg.append(ref)
    checks.extend([
        Check("assets.images", "FAIL" if bad_images else "PASS", "; ".join(bad_images) or f"Validated {len(images)} image(s)."),
        Check("assets.svg", "FAIL" if bad_svg else "PASS", "; ".join(bad_svg) or "SVG files are well-formed."),
    ])
    bad_links = []
    for href in links:
        parsed = urlsplit(href)
        if parsed.scheme in ("http", "https", "mailto") or (not parsed.scheme and not parsed.path):
            continue
        path = Path(unquote(parsed.path))
        if parsed.scheme or path.is_absolute() or ".." in path.parts or not (root / path).exists():
            bad_links.append(href)
    checks.append(Check("content.links", "FAIL" if bad_links else "PASS",
                        "; ".join(bad_links) or f"Checked {len(links)} link(s)."))

    html_path = root / "publication" / "html" / "index.html"
    if html_path.is_file():
        evidence = root / ".fdecase" / "qa" / "screenshots"
        evidence.mkdir(parents=True, exist_ok=True)
        results = []
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            try:
                for name, viewport, mobile in [
                    ("desktop", {"width": 1440, "height": 1000}, False),
                    ("mobile", {"width": 390, "height": 844}, True),
                ]:
                    page = browser.new_page(viewport=viewport, is_mobile=mobile)
                    errors = []
                    page.on("pageerror", lambda error: errors.append(str(error)))
                    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
                    page.goto(html_path.as_uri(), wait_until="networkidle", timeout=60000)
                    page.screenshot(path=str(evidence / f"{name}.png"), full_page=True)
                    metrics = page.evaluate("""() => ({
                      width: document.documentElement.clientWidth,
                      scroll: document.documentElement.scrollWidth,
                      broken: [...document.images].filter(i => i.complete && !i.naturalWidth).map(i => i.src)
                    })""")
                    results.append((name, metrics, errors))
                    page.close()
            finally:
                browser.close()
        for name, metrics, errors in results:
            failed = metrics["scroll"] > metrics["width"] + 1 or bool(metrics["broken"]) or bool(errors)
            checks.append(Check(f"browser.{name}", "FAIL" if failed else "PASS",
                                f"width={metrics['width']}, scroll={metrics['scroll']}, broken={metrics['broken']}, errors={errors}"))
    else:
        checks.append(Check("html.exists", "FAIL", "Run fdecase render html first."))

    pdf_path = root / "publication" / "pdf" / "article.pdf"
    page_dir = root / ".fdecase" / "qa" / "pdf-pages"
    if not pdf_path.is_file():
        checks.append(Check("pdf.exists", "FAIL", "Run fdecase render pdf first."))
    else:
        page_dir.mkdir(parents=True, exist_ok=True)
        try:
            document = fitz.open(pdf_path)
            empty, has_text = [], False
            for index, page in enumerate(document):
                has_text = has_text or bool(page.get_text().strip())
                pix = page.get_pixmap(matrix=fitz.Matrix(0.5, 0.5), alpha=False)
                image_path = page_dir / f"page-{index + 1:03d}.png"
                pix.save(image_path)
                with Image.open(image_path) as image:
                    if (not page.get_text().strip() and not page.get_images()) or image.width < 200 or image.height < 200:
                        empty.append(index + 1)
            count = document.page_count
            document.close()
            checks.extend([
                Check("pdf.pages", "PASS" if count else "FAIL", f"Page count: {count}."),
                Check("pdf.blank-pages", "FAIL" if empty else "PASS", f"Empty pages: {empty}."),
                Check("pdf.text", "PASS" if has_text else "FAIL", "Extractable text." if has_text else "No extractable text."),
            ])
        except Exception as error:
            checks.append(Check("pdf.readable", "FAIL", str(error)))

    passed = sum(item.status == "PASS" for item in checks)
    failed = sum(item.status == "FAIL" for item in checks)
    lines = [f"# Quality Report｜{root.name}", "", f"- Result: {'PASS' if failed == 0 else 'FAIL'}",
             f"- Checks: {len(checks)}", f"- Passed: {passed}", f"- Failed: {failed}", "",
             "| Check | Status | Detail |", "|---|---|---|"]
    lines.extend(f"| {item.name} | {item.status} | {html.escape(item.detail).replace('|', '&#124;')} |"
                 for item in checks)
    lines.extend(["", "- Browser screenshots: .fdecase/qa/screenshots/",
                  "- PDF page renders: .fdecase/qa/pdf-pages/", ""])
    report = root / "qa-report.md"
    atomic_write(report, "\n".join(lines))
    return report, checks
