"""Automated content, asset, browser, PDF and delivery quality checks."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

from fdecase.workspace import atomic_write, resolve_workspace

IMAGE_RE = re.compile(r"!\[[^\]]*\]\((<[^>]+>|[^)\s]+)(?:\s+[^)]*)?\)")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\((<[^>]+>|[^)\s]+)(?:\s+[^)]*)?\)")


@dataclass(frozen=True)
class QAIssue:
    severity: str
    code: str
    message: str


@dataclass
class QAResult:
    workspace: Path
    issues: list[QAIssue]
    checks: list[str]
    screenshots: list[Path]

    @property
    def passed(self) -> bool:
        return not any(issue.severity == "ERROR" for issue in self.issues)


def _slug(value: str) -> str:
    slug = re.sub(r"[^\w-]+", "-", value.strip().lower(), flags=re.UNICODE)
    return re.sub(r"-{2,}", "-", slug).strip("-") or "section"


def _without_code_fences(source: str) -> str:
    """Remove fenced code blocks before checking Markdown prose and references."""
    lines = source.splitlines()
    output: list[str] = []
    fence_char: str | None = None
    fence_length = 0
    for line in lines:
        if fence_char is None:
            opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
            if opening:
                marker = opening.group(1)
                fence_char = marker[0]
                fence_length = len(marker)
                output.append("")
                continue
            output.append(line)
            continue

        closing = re.match(
            rf"^ {{0,3}}{re.escape(fence_char)}{{{fence_length},}}[ \t]*$",
            line,
        )
        output.append("")
        if closing:
            fence_char = None
            fence_length = 0
    return "\n".join(output)


def _check_content(root: Path, issues: list[QAIssue], checks: list[str]) -> set[str]:
    article = root / "article.md"
    if not article.is_file():
        issues.append(QAIssue("ERROR", "CONTENT_EMPTY", "article.md is missing or empty."))
        checks.append("Content structure: FAIL")
        return set()
    try:
        source = article.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        issues.append(QAIssue("ERROR", "ARTICLE_UNREADABLE", f"article.md cannot be read: {error}"))
        checks.append("Content structure: FAIL")
        return set()
    if not source.strip():
        issues.append(QAIssue("ERROR", "CONTENT_EMPTY", "article.md is missing or empty."))
        checks.append("Content structure: FAIL")
        return set()
    content_without_fences = _without_code_fences(source)
    headings = re.findall(r"^(#{1,6})\s+(.+?)\s*$", content_without_fences, re.MULTILINE)
    if not headings or len(headings) == 0 or len([item for item in headings if len(item[0]) == 1]) != 1:
        issues.append(QAIssue("ERROR", "CONTENT_H1", "Article must contain exactly one H1 title."))
    previous = 0
    anchors: set[str] = set()
    seen_anchors: dict[str, int] = {}
    for marks, label in headings:
        level = len(marks)
        if previous and level > previous + 1:
            issues.append(
                QAIssue("WARNING", "HEADING_SKIP", f"Heading level jumps from H{previous} to H{level}: {label}")
            )
        previous = level
        base_anchor = _slug(label)
        seen_anchors[base_anchor] = seen_anchors.get(base_anchor, 0) + 1
        occurrence = seen_anchors[base_anchor]
        anchors.add(base_anchor if occurrence == 1 else f"{base_anchor}-{occurrence}")
    if re.search(r"章节标题|待补充|TODO|Lorem ipsum", content_without_fences, re.IGNORECASE):
        issues.append(QAIssue("WARNING", "CONTENT_PLACEHOLDER", "Article contains an editorial placeholder."))
    checks.append(f"Content structure: {len(headings)} headings checked")
    return anchors


def _check_links_and_images(root: Path, source: str, anchors: set[str], issues: list[QAIssue], checks: list[str]) -> None:
    source = _without_code_fences(source)
    image_count = 0
    for match in IMAGE_RE.finditer(source):
        raw = match.group(1).strip("<>")
        image_count += 1
        parts = urlsplit(raw)
        if parts.scheme in {"http", "https"}:
            continue
        if parts.scheme or parts.netloc:
            issues.append(QAIssue("ERROR", "IMAGE_SCHEME", f"Unsupported image URL: {raw}"))
            continue
        target = (root / unquote(parts.path)).resolve()
        if root not in target.parents or not target.is_file():
            issues.append(QAIssue("ERROR", "IMAGE_MISSING", f"Local image is missing or outside workspace: {raw}"))

    link_count = 0
    for match in LINK_RE.finditer(source):
        raw = match.group(1).strip("<>")
        link_count += 1
        parts = urlsplit(raw)
        if parts.scheme in {"http", "https", "mailto", "tel"}:
            continue
        if parts.scheme or parts.netloc:
            issues.append(QAIssue("ERROR", "LINK_SCHEME", f"Unsupported link URL: {raw}"))
            continue
        if not parts.path:
            if parts.fragment and _slug(unquote(parts.fragment)) not in anchors:
                issues.append(QAIssue("ERROR", "ANCHOR_MISSING", f"Internal heading anchor not found: {raw}"))
            continue
        target = (root / unquote(parts.path)).resolve()
        if root not in target.parents or not target.exists():
            issues.append(QAIssue("ERROR", "LINK_MISSING", f"Local link target is missing or outside workspace: {raw}"))
    checks.append(f"Markdown links and images: {link_count} links, {image_count} images checked")


def _check_images(root: Path, issues: list[QAIssue], checks: list[str]) -> None:
    try:
        from PIL import Image
    except ImportError:
        issues.append(QAIssue("ERROR", "PILLOW_MISSING", "Pillow is required for raster image checks."))
        return
    files = []
    for directory in (root / "assets", root / "publication" / "html" / "assets"):
        if directory.is_dir():
            files.extend(path for path in directory.rglob("*") if path.is_file())
    checked = 0
    for path in files:
        if path.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tif", ".tiff"}:
            continue
        try:
            with Image.open(path) as image:
                image.verify()
            checked += 1
        except (OSError, ValueError, SyntaxError) as error:
            issues.append(QAIssue("ERROR", "IMAGE_CORRUPT", f"Invalid image {path.relative_to(root)}: {error}"))
    checks.append(f"Raster images: {checked} files verified")


def _check_svgs(root: Path, issues: list[QAIssue], checks: list[str]) -> None:
    files = []
    for directory in (root / "assets", root / "publication" / "html" / "assets"):
        if directory.is_dir():
            files.extend(path for path in directory.rglob("*.svg") if path.is_file())
    for path in files:
        try:
            tree = ET.parse(path)
            root_tag = tree.getroot().tag.rsplit("}", 1)[-1].lower()
            if root_tag != "svg":
                raise ValueError("root element is not svg")
            for element in tree.iter():
                tag = element.tag.rsplit("}", 1)[-1].lower()
                if tag in {"script", "foreignobject"}:
                    raise ValueError(f"disallowed SVG element: {tag}")
                if any(name.lower().startswith("on") for name in element.attrib):
                    raise ValueError("event-handler attributes are not allowed in SVG")
        except (ET.ParseError, OSError, ValueError) as error:
            issues.append(QAIssue("ERROR", "SVG_INVALID", f"Invalid or unsafe SVG {path.relative_to(root)}: {error}"))
    checks.append(f"SVG assets: {len(files)} files checked")


def _check_browser(root: Path, issues: list[QAIssue], checks: list[str], screenshots: list[Path]) -> None:
    html_path = root / "publication" / "html" / "index.html"
    if not html_path.is_file():
        issues.append(QAIssue("ERROR", "HTML_MISSING", "publication/html/index.html is missing; run fdecase render html."))
        checks.append("Browser QA: SKIPPED")
        return
    try:
        from playwright.sync_api import Error as PlaywrightError
        from playwright.sync_api import sync_playwright
    except ImportError:
        issues.append(QAIssue("ERROR", "PLAYWRIGHT_MISSING", "Playwright is required for browser QA."))
        return

    qa_dir = root / "publication" / "qa"
    qa_dir.mkdir(parents=True, exist_ok=True)
    runtime_errors: list[str] = []
    console_errors: list[str] = []

    def record_console_message(message) -> None:
        if message.type == "error":
            console_errors.append(message.text)

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                for name, width, height in (("desktop", 1440, 1000), ("mobile", 390, 844)):
                    page = browser.new_page(
                        viewport={"width": width, "height": height},
                        device_scale_factor=1,
                    )
                    page.on("pageerror", lambda error: runtime_errors.append(str(error)))
                    page.on("console", record_console_message)
                    page.goto(html_path.as_uri(), wait_until="networkidle", timeout=60_000)
                    page.evaluate("document.fonts.ready")
                    overflow = page.evaluate(
                        "() => document.documentElement.scrollWidth > window.innerWidth + 1"
                    )
                    if overflow:
                        issues.append(
                            QAIssue("ERROR", "HTML_OVERFLOW", f"{name} viewport has horizontal page overflow.")
                        )
                    broken_images = page.locator("img").evaluate_all(
                        "(images) => images.filter(img => img.hasAttribute('src') "
                        "&& (!img.complete || img.naturalWidth === 0)).map(img => img.currentSrc || img.src)"
                    )
                    for image in broken_images:
                        issues.append(
                            QAIssue("ERROR", "HTML_IMAGE_BROKEN", f"{name} viewport has a broken image: {image}")
                        )
                    if not page.title().strip():
                        issues.append(
                            QAIssue("ERROR", "HTML_TITLE_EMPTY", f"{name} viewport has an empty document title.")
                        )
                    figures = page.locator(".article-figure img")
                    if figures.count():
                        figure = figures.first
                        expected_source = figure.evaluate("(image) => image.currentSrc")
                        figure.click()
                        dialog = page.locator("dialog.image-viewer")
                        if not dialog.count():
                            issues.append(
                                QAIssue("ERROR", "HTML_IMAGE_VIEWER", "Image viewer dialog is missing.")
                            )
                        else:
                            is_open = dialog.evaluate("(element) => element.open")
                            preview = dialog.locator("img").first
                            preview_source = preview.evaluate("(image) => image.currentSrc")
                            if not is_open or preview_source != expected_source:
                                issues.append(
                                    QAIssue(
                                        "ERROR",
                                        "HTML_IMAGE_VIEWER",
                                        f"{name} viewport could not open the selected image in the viewer.",
                                    )
                                )
                            if is_open:
                                dialog.locator(".image-viewer-close").click()
                                if dialog.evaluate("(element) => element.open"):
                                    issues.append(
                                        QAIssue(
                                            "ERROR",
                                            "HTML_IMAGE_VIEWER",
                                            f"{name} viewport could not close the image viewer.",
                                        )
                                    )
                    screenshot = qa_dir / f"{name}.png"
                    page.screenshot(path=str(screenshot), full_page=True)
                    screenshots.append(screenshot)
                    page.close()
            finally:
                browser.close()
    except (OSError, RuntimeError, ValueError, PlaywrightError) as error:
        issues.append(QAIssue("ERROR", "BROWSER_RUN_FAILED", f"Chromium browser QA failed: {error}"))
        checks.append("Browser QA: FAIL")
        return
    for error in runtime_errors:
        issues.append(QAIssue("ERROR", "HTML_RUNTIME_ERROR", error))
    for error in console_errors:
        issues.append(QAIssue("ERROR", "HTML_CONSOLE_ERROR", error))
    checks.append("Browser QA: desktop 1440px and mobile 390px rendered")


def _check_pdf(root: Path, issues: list[QAIssue], checks: list[str], screenshots: list[Path]) -> None:
    pdf_path = root / "publication" / "pdf" / "article.pdf"
    if not pdf_path.is_file():
        issues.append(QAIssue("ERROR", "PDF_MISSING", "publication/pdf/article.pdf is missing; run fdecase render pdf."))
        checks.append("PDF QA: SKIPPED")
        return
    try:
        import pymupdf as fitz
    except ImportError:
        issues.append(QAIssue("ERROR", "PYMUPDF_MISSING", "PyMuPDF is required for PDF page inspection."))
        return
    page_dir = root / "publication" / "qa" / "pdf-pages"
    page_dir.mkdir(parents=True, exist_ok=True)
    try:
        with fitz.open(pdf_path) as document:
            page_count = document.page_count
            if page_count < 1:
                issues.append(QAIssue("ERROR", "PDF_EMPTY", "PDF contains no pages."))
            for index, page in enumerate(document, start=1):
                if page.rect.width <= 0 or page.rect.height <= 0:
                    issues.append(QAIssue("ERROR", "PDF_PAGE_SIZE", f"PDF page {index} has invalid dimensions."))
                body_bottom = page.rect.height - 45
                has_body_text = any(
                    len(block) > 4 and str(block[4]).strip() and block[1] < body_bottom
                    for block in page.get_text("blocks")
                )
                has_body_image = any(
                    rect.y0 < body_bottom
                    for image in page.get_images(full=True)
                    for rect in page.get_image_rects(image[0])
                )
                has_body_drawing = any(
                    drawing.get("rect") is not None and drawing["rect"].y0 < body_bottom
                    for drawing in page.get_drawings()
                )
                if not (has_body_text or has_body_image or has_body_drawing):
                    issues.append(QAIssue("ERROR", "PDF_BLANK_PAGE", f"PDF page {index} appears blank."))
                pixmap = page.get_pixmap(matrix=fitz.Matrix(1.1, 1.1), alpha=False)
                screenshot = page_dir / f"page-{index:03d}.png"
                pixmap.save(screenshot)
                screenshots.append(screenshot)
        checks.append(f"PDF QA: {page_count} pages rendered")
    except (OSError, RuntimeError, ValueError, fitz.FileDataError) as error:
        issues.append(QAIssue("ERROR", "PDF_INVALID", f"PDF could not be opened or rendered: {error}"))


def _check_deliverables(root: Path, issues: list[QAIssue], checks: list[str]) -> None:
    required = (
        "case.yaml",
        "evidence.yaml",
        "editorial-plan.md",
        "visual-plan.yaml",
        "article.md",
        "publication/html/index.html",
        "publication/pdf/article.pdf",
    )
    missing = [name for name in required if not (root / name).is_file()]
    for name in missing:
        issues.append(QAIssue("ERROR", "DELIVERY_FILE_MISSING", f"Required delivery file is missing: {name}"))
    checks.append(f"Delivery files: {len(required) - len(missing)}/{len(required)} present")


def _report(result: QAResult) -> str:
    status = "PASS" if result.passed else "FAIL"
    lines = [
        f"# Publication QA Report — {result.workspace.name}",
        "",
        f"- Result: **{status}**",
        f"- Errors: {sum(issue.severity == 'ERROR' for issue in result.issues)}",
        f"- Warnings: {sum(issue.severity == 'WARNING' for issue in result.issues)}",
        "",
        "## Checks",
        "",
    ]
    lines.extend(f"- {item}" for item in result.checks)
    lines.extend(["", "## Findings", ""])
    if result.issues:
        lines.extend(
            f"- **{issue.severity} · {issue.code}** — {issue.message}"
            for issue in result.issues
        )
    else:
        lines.append("No issues found.")
    lines.extend(["", "## Evidence", ""])
    lines.extend(f"- {path.relative_to(result.workspace).as_posix()}" for path in result.screenshots)
    return "\n".join(lines) + "\n"


def run_quality_checks(workspace: Path) -> QAResult:
    root = resolve_workspace(workspace)
    issues: list[QAIssue] = []
    checks: list[str] = []
    screenshots: list[Path] = []
    anchors = _check_content(root, issues, checks)
    article = root / "article.md"
    if article.is_file():
        try:
            source = article.read_text(encoding="utf-8")
            _check_links_and_images(root, source, anchors, issues, checks)
        except (OSError, UnicodeError) as error:
            issues.append(QAIssue("ERROR", "ARTICLE_UNREADABLE", f"article.md cannot be read: {error}"))
    _check_images(root, issues, checks)
    _check_svgs(root, issues, checks)
    _check_browser(root, issues, checks, screenshots)
    _check_pdf(root, issues, checks, screenshots)
    _check_deliverables(root, issues, checks)
    result = QAResult(root, issues, checks, screenshots)
    atomic_write(root / "qa-report.md", _report(result))
    return result
