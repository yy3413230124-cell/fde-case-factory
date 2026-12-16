"""Markdown to HTML and Chromium PDF publication."""

from __future__ import annotations

import html
import os
import re
import shutil
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit, urlunsplit

from jinja2 import Environment, FileSystemLoader, select_autoescape
from markdown_it import MarkdownIt
from pygments import highlight as pygments_highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name
from pygments.util import ClassNotFound

from fdecase.workspace import WorkspaceError, atomic_write, load_yaml, resolve_workspace

HTML_TEMPLATE_DIR = Path(__file__).resolve().parents[1] / "templates" / "html"
MAX_ARTICLE_BYTES = 8 * 1024 * 1024


def _slugify(value: str) -> str:
    slug = re.sub(r"[^\w-]+", "-", value.strip().lower(), flags=re.UNICODE)
    return re.sub(r"-{2,}", "-", slug).strip("-") or "section"



def _launch_chromium(playwright, **kwargs):
    """Launch Playwright Chromium, optionally using a host-provided executable."""
    executable_path = os.environ.get("FDE_CHROMIUM") or os.environ.get("CHROMIUM_PATH")
    if executable_path:
        kwargs["executable_path"] = executable_path
    return playwright.chromium.launch(**kwargs)

def _highlight_code(code: str, language: str, _attrs: str) -> str:
    if not language:
        return ""
    try:
        lexer = get_lexer_by_name(language)
    except ClassNotFound:
        lexer = TextLexer()
    return pygments_highlight(code, lexer, HtmlFormatter(nowrap=True))


def _markdown_parser() -> MarkdownIt:
    parser = MarkdownIt(
        "default",
        {"html": False, "typographer": True, "highlight": _highlight_code},
    )

    def add_heading_ids(state) -> None:
        tokens = state.tokens
        seen: dict[str, int] = {}
        for index, token in enumerate(tokens):
            if token.type != "heading_open" or index + 1 >= len(tokens):
                continue
            inline = tokens[index + 1]
            if inline.type != "inline":
                continue
            base = _slugify(inline.content)
            seen[base] = seen.get(base, 0) + 1
            anchor = base if seen[base] == 1 else f"{base}-{seen[base]}"
            token.attrSet("id", anchor)

    parser.core.ruler.after("inline", "fde_heading_ids", add_heading_ids)

    def render_image(_renderer, tokens, index, _options, _env) -> str:
        token = tokens[index]
        src = token.attrGet("src") or ""
        alt = token.content or ""
        title = token.attrGet("title")
        title_attr = f' title="{html.escape(title, quote=True)}"' if title else ""
        caption = (
            f'<span class="article-figure-caption">{html.escape(alt)}</span>'
            if alt.strip()
            else ""
        )
        return (
            '<span class="article-figure">'
            f'<img src="{html.escape(src, quote=True)}" '
            f'alt="{html.escape(alt, quote=True)}"{title_attr} loading="lazy">'
            f"{caption}</span>"
        )

    parser.add_render_rule("image", render_image)
    return parser


def _prepare_images(tokens, workspace: Path, output_dir: Path) -> None:
    for block in tokens:
        if not block.children:
            continue
        for token in block.children:
            if token.type != "image":
                continue
            src = token.attrGet("src") or ""
            parsed = urlsplit(src)
            if parsed.scheme in {"http", "https"}:
                continue
            if parsed.scheme or parsed.netloc:
                raise WorkspaceError(f"Unsupported image URL scheme: {src}")
            relative = Path(unquote(parsed.path))
            if relative.is_absolute() or not relative.parts or ".." in relative.parts:
                raise WorkspaceError(f"Unsafe local image path: {src}")

            candidate = workspace
            for part in relative.parts:
                candidate = candidate / part
                if candidate.is_symlink():
                    raise WorkspaceError(f"Symbolic-link image assets are not supported: {src}")
            source = candidate.resolve()
            if workspace not in source.parents or not source.is_file():
                raise WorkspaceError(f"Local image does not exist inside workspace: {src}")

            destination = (
                output_dir / relative
                if relative.parts[0] == "assets"
                else output_dir / "assets" / relative
            )
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
            rewritten = destination.relative_to(output_dir).as_posix()
            token.attrSet(
                "src",
                urlunsplit(("", "", rewritten, parsed.query, parsed.fragment)),
            )



def _prepare_local_links(tokens, workspace: Path, output_dir: Path) -> None:
    """Copy local downloadable/product links into the HTML publication bundle."""
    for block in tokens:
        if not block.children:
            continue
        for token in block.children:
            if token.type != "link_open":
                continue
            href = token.attrGet("href") or ""
            if not href or href.startswith("#"):
                continue
            parsed = urlsplit(href)
            if parsed.scheme in {"http", "https", "mailto", "tel"}:
                continue
            if parsed.scheme or parsed.netloc:
                raise WorkspaceError(f"Unsupported local link URL scheme: {href}")

            path = unquote(parsed.path)
            if not path:
                continue
            relative = Path(path)
            if relative.is_absolute() or not relative.parts or ".." in relative.parts:
                raise WorkspaceError(f"Unsafe local link path: {href}")

            candidate = workspace
            for part in relative.parts:
                candidate = candidate / part
                if candidate.is_symlink():
                    raise WorkspaceError(f"Symbolic-link local assets are not supported: {href}")
            source = candidate.resolve()
            if workspace not in source.parents or not source.is_file():
                raise WorkspaceError(f"Local link target does not exist inside workspace: {href}")

            destination = (
                output_dir / relative
                if relative.parts[0] == "assets"
                else output_dir / "assets" / relative
            )
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
            rewritten = destination.relative_to(output_dir).as_posix()
            token.attrSet(
                "href",
                urlunsplit(("", "", rewritten, parsed.query, parsed.fragment)),
            )

def _add_external_link_safety(tokens) -> None:
    for block in tokens:
        if not block.children:
            continue
        for token in block.children:
            if token.type != "link_open":
                continue
            href = token.attrGet("href") or ""
            if urlsplit(href).scheme in {"http", "https"}:
                token.attrSet("target", "_blank")
                token.attrSet("rel", "noopener noreferrer")


def render_html(workspace: Path) -> Path:
    root = resolve_workspace(workspace)
    article_path = root / "article.md"
    article_bytes = article_path.read_bytes()
    if len(article_bytes) > MAX_ARTICLE_BYTES:
        raise WorkspaceError("article.md exceeds the 8 MiB publication input limit.")
    article = article_bytes.decode("utf-8")
    case = load_yaml(root / "case.yaml")
    case_data = case.get("case", {})
    fallback_title = str(case_data.get("title", root.name))

    parser = _markdown_parser()
    env: dict = {}
    tokens = parser.parse(article, env)
    _prepare_images(tokens, root, root / "publication" / "html")
    _prepare_local_links(tokens, root, root / "publication" / "html")
    _add_external_link_safety(tokens)
    body = parser.renderer.render(tokens, parser.options, env)

    title = fallback_title
    for index, token in enumerate(tokens[:-1]):
        if token.type == "heading_open" and token.tag == "h1":
            inline = tokens[index + 1]
            if inline.type == "inline" and inline.content.strip():
                title = inline.content.strip()
                break
    subtitle = str(case_data.get("reader_promise") or "")

    output_dir = root / "publication" / "html"
    output_dir.mkdir(parents=True, exist_ok=True)
    for stylesheet in ("style.css", "print.css"):
        source = HTML_TEMPLATE_DIR / stylesheet
        if not source.is_file():
            raise WorkspaceError(f"Publication stylesheet is missing: {source}")
        shutil.copy2(source, output_dir / stylesheet)
    style_path = output_dir / "style.css"
    pygments_css = HtmlFormatter(style="default").get_style_defs(".article-body")
    with style_path.open("a", encoding="utf-8") as stream:
        stream.write("\n\n/* Pygments syntax highlighting */\n")
        stream.write(pygments_css)

    environment = Environment(
        loader=FileSystemLoader(HTML_TEMPLATE_DIR),
        autoescape=select_autoescape(["html", "j2"]),
    )
    template = environment.get_template("article.html.j2")
    rendered = template.render(
        title=title,
        subtitle=subtitle,
        body=body,
        case_title=fallback_title,
    )
    index_path = output_dir / "index.html"
    atomic_write(index_path, rendered)
    return index_path


def render_pdf(workspace: Path) -> Path:
    root = resolve_workspace(workspace)
    html_path = render_html(root)
    destination = root / "publication" / "pdf" / "article.pdf"
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        from playwright.sync_api import sync_playwright

        with tempfile.NamedTemporaryFile(
            prefix=".article-", suffix=".pdf", dir=destination.parent, delete=False
        ) as stream:
            temporary = Path(stream.name)

        with sync_playwright() as playwright:
            browser = _launch_chromium(playwright, headless=True)
            try:
                page = browser.new_page(viewport={"width": 1440, "height": 1000})
                page.emulate_media(media="print")
                page.goto(html_path.as_uri(), wait_until="networkidle", timeout=60_000)
                page.evaluate("document.fonts.ready")
                page.pdf(
                    path=str(temporary),
                    format="A4",
                    print_background=True,
                    display_header_footer=True,
                    header_template="<div></div>",
                    footer_template=(
                        '<div style="width:100%;font-size:8px;text-align:center;'
                        'color:#64748b;"><span class="pageNumber"></span>'
                        ' / <span class="totalPages"></span></div>'
                    ),
                    margin={
                        "top": "18mm",
                        "right": "18mm",
                        "bottom": "20mm",
                        "left": "18mm",
                    },
                    prefer_css_page_size=True,
                )
            finally:
                browser.close()
        if not temporary.is_file() or temporary.stat().st_size < 1024:
            raise WorkspaceError("Chromium did not produce a valid PDF file.")
        temporary.replace(destination)
    except WorkspaceError:
        raise
    except Exception as error:
        raise WorkspaceError(f"PDF rendering failed: {error}") from error
    finally:
        if temporary and temporary.exists():
            temporary.unlink()
    return destination
