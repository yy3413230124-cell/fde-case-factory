from __future__ import annotations

from pathlib import Path

import fitz
from PIL import Image
from typer.testing import CliRunner

from fdecase.cli import app
from fdecase.publishing import PublicationError, render_html, render_pdf
from fdecase.workspace import create_workspace

runner = CliRunner()


def _workspace(tmp_path: Path) -> Path:
    root = create_workspace(tmp_path / "case", "publish-case", "Publication Case", "technical")
    image_path = root / "assets" / "overview.png"
    image_path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (480, 240), (30, 70, 120)).save(image_path)
    (root / "article.md").write_text(
        "# A Real Engineering Story\n\n"
        "A concise introduction to the project.\n\n"
        "## The Business Problem\n\n"
        "The workflow had three steps.\n\n"
        "![Workflow overview](assets/overview.png)\n\n"
        "## Technical Design\n\n"
        "| Layer | Responsibility |\n"
        "|---|---|\n"
        "| CLI | Workflow entry |\n"
        "| Renderer | Publication |\n\n"
        "```python\n"
        "def publish(source):\n"
        "    return render(source)\n"
        "```\n",
        encoding="utf-8",
    )
    return root


def test_render_html_creates_responsive_publication_and_copies_images(tmp_path: Path) -> None:
    root = _workspace(tmp_path)
    output = render_html(root)
    html = output.read_text(encoding="utf-8")
    assert output == root / "publication" / "html" / "index.html"
    assert "<title>A Real Engineering Story</title>" in html
    assert html.count("<h1") == 1
    assert 'href="#the-business-problem"' in html
    assert "<table>" in html
    assert "<pre><code" in html
    assert "article-image-link" in html
    assert (output.parent / "site.css").is_file()
    copied = list((output.parent / "assets").glob("*.png"))
    assert len(copied) == 1
    assert copied[0].read_bytes() == (root / "assets" / "overview.png").read_bytes()


def test_render_html_rejects_missing_images_and_workspace_escape(tmp_path: Path) -> None:
    root = _workspace(tmp_path)
    (root / "article.md").write_text("# Title\n\n![Missing](assets/missing.png)\n", encoding="utf-8")
    try:
        render_html(root)
    except PublicationError as error:
        assert "does not exist" in str(error)
    else:
        raise AssertionError("Publisher accepted a missing local image")

    (root / "article.md").write_text("# Title\n\n![Escape](../outside.png)\n", encoding="utf-8")
    try:
        render_html(root)
    except PublicationError as error:
        assert "escapes the case workspace" in str(error)
    else:
        raise AssertionError("Publisher accepted an image path outside the workspace")


def test_render_pdf_uses_chromium_and_contains_article_text(tmp_path: Path) -> None:
    root = _workspace(tmp_path)
    output = render_pdf(root)
    assert output == root / "publication" / "pdf" / "article.pdf"
    assert output.is_file() and output.stat().st_size > 1000
    with fitz.open(output) as document:
        assert document.page_count >= 1
        text = "\\n".join(page.get_text() for page in document)
    assert "A Real Engineering Story" in text
    assert "Technical Design" in text


def test_cli_render_html_and_pdf_commands(tmp_path: Path) -> None:
    root = _workspace(tmp_path)
    html = runner.invoke(app, ["render", "html", str(root)])
    assert html.exit_code == 0, html.output
    pdf = runner.invoke(app, ["render", "pdf", str(root)])
    assert pdf.exit_code == 0, pdf.output
    assert (root / "publication" / "html" / "index.html").is_file()
    assert (root / "publication" / "pdf" / "article.pdf").is_file()
