from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from fdecase.cli import app
from fdecase.publishing.renderer import render_html, render_pdf
from fdecase.workspace import WorkspaceError, create_workspace

runner = CliRunner()


def _publication_case(root: Path) -> Path:
    workspace = create_workspace(root, "publication-case", "Publication Case", "technical")
    image = workspace / "assets" / "diagrams" / "architecture.svg"
    image.parent.mkdir(parents=True, exist_ok=True)
    image.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="640" height="240" viewBox="0 0 640 240">'
        '<rect width="640" height="240" fill="#edf3fa"/>'
        '<text x="320" y="125" text-anchor="middle" font-size="28">Architecture</text>'
        '</svg>',
        encoding="utf-8",
    )
    article = """# A Working Engineering System

This article explains the system and its implementation.

## Architecture and data flow

```python
def answer():
    return 42
```

![System architecture](assets/diagrams/architecture.svg)

| Layer | Responsibility |
|---|---|
| API | Request handling |
| Core | Business logic |

[External reference](https://example.com/engineering)

<script>alert("not executable")</script>
"""
    (workspace / "article.md").write_text(article, encoding="utf-8")
    return workspace


def test_render_html_creates_standalone_publication_and_copies_assets(tmp_path: Path) -> None:
    workspace = _publication_case(tmp_path / "case")
    output = render_html(workspace)
    html = output.read_text(encoding="utf-8")
    assert output.name == "index.html"
    assert "<title>A Working Engineering System · FDE Case Factory</title>" in html
    assert 'id="architecture-and-data-flow"' in html
    assert 'src="assets/diagrams/architecture.svg"' in html
    assert (output.parent / "assets" / "diagrams" / "architecture.svg").is_file()
    assert (output.parent / "style.css").is_file()
    assert (output.parent / "print.css").is_file()
    assert "image-viewer" in html
    assert 'class="k"' in html
    assert "External reference" in html
    assert 'target="_blank"' in html
    assert "<script>alert" not in html
    assert "sidebar" not in html.lower()


def test_render_html_rejects_path_traversal_images(tmp_path: Path) -> None:
    workspace = create_workspace(tmp_path / "case", "unsafe-case", "Unsafe Case", "technical")
    (workspace / "article.md").write_text(
        "# Unsafe\n\n![Traversal](../README.md)\n",
        encoding="utf-8",
    )
    try:
        render_html(workspace)
    except WorkspaceError as error:
        assert "Unsafe local image path" in str(error)
    else:
        raise AssertionError("Renderer accepted a path traversal image")


def test_render_html_rejects_missing_local_images(tmp_path: Path) -> None:
    workspace = create_workspace(tmp_path / "case", "missing-image", "Missing Image", "technical")
    (workspace / "article.md").write_text(
        "# Missing image\n\n![Missing](assets/missing.png)\n",
        encoding="utf-8",
    )
    try:
        render_html(workspace)
    except WorkspaceError as error:
        assert "does not exist" in str(error)
    else:
        raise AssertionError("Renderer accepted a missing local image")


def test_render_pdf_uses_chromium_and_produces_pdf(tmp_path: Path) -> None:
    import pymupdf

    workspace = _publication_case(tmp_path / "case")
    output = render_pdf(workspace)
    assert output.name == "article.pdf"
    assert output.is_file()
    assert output.stat().st_size > 1024
    assert output.read_bytes().startswith(b"%PDF-")
    with pymupdf.open(output) as document:
        # The first paragraph must follow the cover without an intervening footer-only page.
        assert "This article explains" in " ".join(document[1].get_text().split())


def test_cli_render_html_and_pdf_commands(tmp_path: Path) -> None:
    workspace = _publication_case(tmp_path / "case")
    html_result = runner.invoke(app, ["render", "html", str(workspace)])
    assert html_result.exit_code == 0, html_result.output
    assert (workspace / "publication" / "html" / "index.html").is_file()

    pdf_result = runner.invoke(app, ["render", "pdf", str(workspace)])
    assert pdf_result.exit_code == 0, pdf_result.output
    assert (workspace / "publication" / "pdf" / "article.pdf").is_file()


def test_publication_templates_are_packaged_with_python_module() -> None:
    from fdecase.publishing.renderer import HTML_TEMPLATE_DIR

    assert (HTML_TEMPLATE_DIR / "article.html.j2").is_file()
    assert (HTML_TEMPLATE_DIR / "style.css").is_file()
    assert (HTML_TEMPLATE_DIR / "print.css").is_file()
