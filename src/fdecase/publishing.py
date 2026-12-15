"""Markdown-first HTML and Chromium PDF publishing for case workspaces."""

from __future__ import annotations

import hashlib
import re
import shutil
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, urlunsplit

from jinja2 import Environment, FileSystemLoader, select_autoescape
from markdown_it import MarkdownIt

from fdecase.models import CaseFile, load_yaml_model
from fdecase.workspace import WorkspaceError

TEMPLATE_DIR = Path(__file__).parent / "templates" / "html"


class PublicationError(WorkspaceError):
    """Raised when a publication cannot be rendered safely."""


def _slug(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff]+", "-", value.strip().lower()).strip("-")
    return value or "section"


def _copy_image(workspace: Path, output_dir: Path, source: str) -> str:
    parts = urlsplit(source)
    if parts.scheme in {"http", "https", "data"}:
        return source
    if parts.scheme or parts.netloc:
        raise PublicationError(f"Unsupported image URL scheme: {source}")
    source_path = (workspace / unquote(parts.path)).resolve()
    if workspace not in source_path.parents:
        raise PublicationError(f"Image path escapes the case workspace: {source}")
    if not source_path.is_file():
        raise PublicationError(f"Referenced image does not exist: {source}")
    digest = hashlib.sha256(source_path.read_bytes()).hexdigest()[:12]
    safe_name = re.sub(r"[^A-Za-z0-9._-]+", "-", source_path.name) or "image"
    asset_dir = output_dir / "assets"
    asset_dir.mkdir(parents=True, exist_ok=True)
    destination = asset_dir / f"{digest}-{safe_name}"
    if not destination.exists():
        shutil.copy2(source_path, destination)
    relative = f"assets/{quote(destination.name)}"
    return urlunsplit(("", "", relative, parts.query, parts.fragment))


def _markdown_renderer(workspace: Path, output_dir: Path) -> tuple[str, list[dict[str, str]]]:
    markdown = MarkdownIt("default", {"html": False, "linkify": False, "typographer": True})
    markdown.enable(["table", "strikethrough"])
    headings: list[dict[str, str]] = []
    seen: dict[str, int] = {}

    def add_heading_ids(state) -> None:
        for index, token in enumerate(state.tokens):
            if token.type != "heading_open" or index + 1 >= len(state.tokens):
                continue
            inline = state.tokens[index + 1]
            if inline.type != "inline":
                continue
            label = inline.content.strip()
            base = _slug(label)
            seen[base] = seen.get(base, 0) + 1
            slug = base if seen[base] == 1 else f"{base}-{seen[base]}"
            token.attrSet("id", slug)
            headings.append({"level": token.tag, "title": label, "id": slug})

    markdown.core.ruler.after("inline", "fde_heading_ids", add_heading_ids)
    default_image = markdown.renderer.rules.get("image")

    def render_image(tokens, index, options, env):
        token = tokens[index]
        source = token.attrGet("src") or ""
        token.attrSet("src", _copy_image(workspace, output_dir, source))
        rendered = default_image(tokens, index, options, env)
        return f'<a class="article-image-link" href="{token.attrGet("src")}">{rendered}</a>'

    if default_image is not None:
        markdown.renderer.rules["image"] = render_image
    source = (workspace / "article.md").read_text(encoding="utf-8")
    source = re.sub(r"^#\\s+.+?(?:\\n|$)", "", source, count=1)
    return markdown.render(source), headings


def render_html(workspace: Path) -> Path:
    """Render article.md to a self-contained HTML publication directory."""
    root = workspace.expanduser().resolve()
    if not root.is_dir() or not (root / "case.yaml").is_file():
        raise PublicationError(f"Not an FDE case workspace: {root}")
    article_path = root / "article.md"
    if not article_path.is_file() or not article_path.read_text(encoding="utf-8").strip():
        raise PublicationError("article.md is missing or empty")

    case = load_yaml_model(root / "case.yaml", CaseFile)
    output_dir = root / "publication" / "html"
    output_dir.mkdir(parents=True, exist_ok=True)
    body, headings = _markdown_renderer(root, output_dir)
    title_match = re.search(r"^#\s+(.+?)\s*$", article_path.read_text(encoding="utf-8"), re.MULTILINE)
    title = title_match.group(1).strip() if title_match else case.case.title
    toc = [item for item in headings if item["level"] in {"h2", "h3"}]

    environment = Environment(
        loader=FileSystemLoader(TEMPLATE_DIR),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = environment.get_template("article.html.j2")
    rendered = template.render(
        title=title,
        case_title=case.case.title,
        body=body,
        toc=toc,
    )
    (output_dir / "site.css").write_text(
        (TEMPLATE_DIR / "site.css").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (output_dir / "index.html").write_text(rendered, encoding="utf-8")
    return output_dir / "index.html"


def render_pdf(workspace: Path) -> Path:
    """Render the same Markdown source to PDF using Playwright Chromium."""
    html_path = render_html(workspace)
    output = workspace.expanduser().resolve() / "publication" / "pdf" / "article.pdf"
    output.parent.mkdir(parents=True, exist_ok=True)
    try:
        from playwright.sync_api import Error as PlaywrightError
        from playwright.sync_api import sync_playwright
    except ImportError as error:
        raise PublicationError(
            'PDF export requires the publishing extra: pip install -e ".[publishing]"'
        ) from error
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page()
            page.goto(html_path.as_uri(), wait_until="networkidle")
            page.pdf(
                path=str(output),
                format="A4",
                print_background=True,
                prefer_css_page_size=True,
                display_header_footer=True,
                header_template='<div></div>',
                footer_template=(
                    '<div style="font-size:8px;width:100%;text-align:center;color:#64748b">'
                    '<span class="pageNumber"></span> / <span class="totalPages"></span></div>'
                ),
            )
            browser.close()
    except PlaywrightError as error:
        raise PublicationError(
            "Chromium PDF export failed. Install the browser with: playwright install chromium"
        ) from error

    try:
        import fitz

        with fitz.open(output) as document:
            if document.page_count < 1 or not any(page.get_text().strip() for page in document):
                raise PublicationError("Generated PDF contains no readable article text.")
    except ImportError:
        pass
    return output
