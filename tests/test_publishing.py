from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

import pytest

from fdecase.cli import app
from fdecase.publishing.renderer import _launch_chromium, render_html, render_pdf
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
    workspace = _publication_case(tmp_path / "case")
    output = render_pdf(workspace)
    assert output.name == "article.pdf"
    assert output.is_file()
    assert output.stat().st_size > 1024
    assert output.read_bytes().startswith(b"%PDF-")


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


def test_render_html_copies_local_download_and_product_links(tmp_path: Path) -> None:
    workspace = _publication_case(tmp_path / "case")
    download = workspace / "assets" / "downloads" / "H-001.csv"
    download.parent.mkdir(parents=True, exist_ok=True)
    download.write_text("id,quantity\\nH-001,2\\n", encoding="utf-8")
    prototype = workspace / "assets" / "product" / "prototype.html"
    prototype.parent.mkdir(parents=True, exist_ok=True)
    prototype.write_text("<!doctype html><title>Local prototype</title>", encoding="utf-8")
    article = (workspace / "article.md").read_text(encoding="utf-8")
    article += "\\n\\n[Download H-001](assets/downloads/H-001.csv?download=1#row-2)\\n\\n[Open prototype](assets/product/prototype.html)\\n"
    (workspace / "article.md").write_text(article, encoding="utf-8")

    output = render_html(workspace)
    html = output.read_text(encoding="utf-8")
    assert 'href="assets/downloads/H-001.csv?download=1#row-2"' in html
    assert 'href="assets/product/prototype.html"' in html
    assert (output.parent / "assets" / "downloads" / "H-001.csv").read_text(encoding="utf-8") == download.read_text(encoding="utf-8")
    assert (output.parent / "assets" / "product" / "prototype.html").is_file()


def test_render_html_rejects_missing_local_links(tmp_path: Path) -> None:
    workspace = create_workspace(tmp_path / "case", "missing-link", "Missing Link", "technical")
    (workspace / "article.md").write_text(
        "# Missing link\\n\\n[Download](assets/downloads/missing.csv)\\n",
        encoding="utf-8",
    )
    try:
        render_html(workspace)
    except WorkspaceError as error:
        assert "Local link target does not exist" in str(error)
    else:
        raise AssertionError("Renderer accepted a missing local link")


def test_render_html_rejects_path_traversal_links(tmp_path: Path) -> None:
    workspace = create_workspace(tmp_path / "case", "unsafe-link", "Unsafe Link", "technical")
    (workspace / "article.md").write_text(
        "# Unsafe link\\n\\n[Escape](../README.md)\\n",
        encoding="utf-8",
    )
    try:
        render_html(workspace)
    except WorkspaceError as error:
        assert "Unsafe local link path" in str(error)
    else:
        raise AssertionError("Renderer accepted a path traversal link")


def test_launch_chromium_uses_host_executable_when_configured(monkeypatch) -> None:
    class FakeChromium:
        def __init__(self):
            self.calls = []

        def launch(self, **kwargs):
            self.calls.append(kwargs)
            return kwargs

    class FakePlaywright:
        def __init__(self):
            self.chromium = FakeChromium()

    fake = FakePlaywright()
    monkeypatch.setenv("FDE_CHROMIUM", "/opt/chromium/chrome")
    monkeypatch.setenv("CHROMIUM_PATH", "/usr/bin/chromium")
    assert _launch_chromium(fake, headless=True) == {
        "headless": True,
        "executable_path": "/opt/chromium/chrome",
    }
    assert fake.chromium.calls == [{"headless": True, "executable_path": "/opt/chromium/chrome"}]

    monkeypatch.delenv("FDE_CHROMIUM")
    assert _launch_chromium(fake) == {"executable_path": "/usr/bin/chromium"}


def test_render_html_rejects_symlink_local_links(tmp_path: Path) -> None:
    workspace = create_workspace(tmp_path / "case", "symlink-link", "Symlink Link", "technical")
    outside = tmp_path / "outside.csv"
    outside.write_text("private,data\\n", encoding="utf-8")
    link = workspace / "assets" / "downloads" / "outside.csv"
    link.parent.mkdir(parents=True, exist_ok=True)
    try:
        link.symlink_to(outside)
    except (OSError, NotImplementedError) as error:
        pytest.skip(f"symlink creation is unavailable on this host: {error}")
    (workspace / "article.md").write_text(
        "# Symlink link\\n\\n[Download](assets/downloads/outside.csv)\\n",
        encoding="utf-8",
    )
    try:
        render_html(workspace)
    except WorkspaceError as error:
        assert "Symbolic-link local assets are not supported" in str(error)
    else:
        raise AssertionError("Renderer accepted a symlink local link")


def test_render_html_does_not_emit_unsupported_url_schemes(tmp_path: Path) -> None:
    workspace = create_workspace(tmp_path / "case", "unsafe-scheme", "Unsafe Scheme", "technical")
    (workspace / "article.md").write_text(
        "# Unsafe scheme\\n\\n[Run](javascript:alert(1))\\n",
        encoding="utf-8",
    )
    output = render_html(workspace)
    html = output.read_text(encoding="utf-8")
    assert 'href="javascript:' not in html
    assert "[Run](javascript:alert(1))" in html  # unsafe URL is rendered as plain text, not a link
