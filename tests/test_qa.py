from __future__ import annotations

from pathlib import Path

import pytest
from PIL import Image
from typer.testing import CliRunner

from fdecase.cli import app
from fdecase.publishing.renderer import render_html, render_pdf
from fdecase.qa import _check_pdf, run_quality_checks
from fdecase.workspace import create_workspace

runner = CliRunner()


def _published_workspace(tmp_path: Path) -> Path:
    root = create_workspace(tmp_path / "case", "qa-case", "QA Case", "technical")
    image = root / "assets" / "diagram.svg"
    image.parent.mkdir(parents=True, exist_ok=True)
    image.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="640" height="240">'
        '<rect width="640" height="240" fill="#edf3fa"/>'
        '<text x="30" y="120">System diagram</text></svg>',
        encoding="utf-8",
    )
    raster = root / "assets" / "cover.png"
    Image.new("RGB", (1200, 600), (30, 70, 120)).save(raster)
    (root / "article.md").write_text(
        "# Quality Assured Article\n\n"
        "A project narrative with verifiable assets.\n\n"
        "## System Design\n\n"
        "![Architecture](assets/diagram.svg)\n\n"
        "![Cover](assets/cover.png)\n\n"
        "See the [project notes](editorial-plan.md).\n\n"
        "[External reference](https://example.com/docs)\n",
        encoding="utf-8",
    )
    render_html(root)
    render_pdf(root)
    return root


def test_quality_engine_passes_and_saves_visual_evidence(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    result = run_quality_checks(root)
    assert result.passed, [issue.message for issue in result.issues]
    assert (root / "qa-report.md").is_file()
    assert "Result: **PASS**" in (root / "qa-report.md").read_text(encoding="utf-8")
    assert (root / "publication" / "qa" / "desktop.png").is_file()
    assert (root / "publication" / "qa" / "mobile.png").is_file()
    assert list((root / "publication" / "qa" / "pdf-pages").glob("page-*.png"))


def test_quality_engine_reports_missing_local_assets(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    (root / "article.md").write_text(
        "# Missing Asset\n\n## Section\n\n![Missing](assets/missing.png)\n",
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    assert not result.passed
    assert any(issue.code == "IMAGE_MISSING" for issue in result.issues)
    assert "Result: **FAIL**" in (root / "qa-report.md").read_text(encoding="utf-8")


def test_quality_engine_rejects_unsafe_svg_content(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    unsafe = root / "assets" / "unsafe.svg"
    unsafe.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>',
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    assert not result.passed
    assert any(issue.code == "SVG_INVALID" for issue in result.issues)


def test_quality_engine_reports_heading_and_anchor_problems(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    (root / "article.md").write_text(
        "# One title\n\n#### Skipped levels\n\n[Missing section](#not-here)\n",
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    assert any(issue.code == "HEADING_SKIP" for issue in result.issues)
    assert any(
        issue.code == "ANCHOR_MISSING" and issue.severity == "ERROR"
        for issue in result.issues
    )
    assert not result.passed


def test_cli_qa_command_returns_pass_and_fail_exit_codes(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    passed = runner.invoke(app, ["qa", str(root)])
    assert passed.exit_code == 0, passed.output

    (root / "article.md").write_text("# Broken\n\n![Missing](missing.png)\n", encoding="utf-8")
    failed = runner.invoke(app, ["qa", str(root)])
    assert failed.exit_code == 1
    assert "IMAGE_MISSING" in failed.output



def test_quality_engine_ignores_links_and_images_inside_fenced_code(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    article = (root / "article.md").read_text(encoding="utf-8")
    article += (
        "\n\n```markdown\n"
        "![Example](assets/not-a-real-image.png)\n"
        "[Example](not-a-real-file.md)\n"
        "```\n"
        "\nInline code: `![Inline](assets/inline-not-real.png) [Inline](missing-inline.md)`\n"
    )
    (root / "article.md").write_text(article, encoding="utf-8")
    result = run_quality_checks(root)
    assert not any(issue.code in {"IMAGE_MISSING", "LINK_MISSING"} for issue in result.issues)


def test_quality_engine_matches_duplicate_heading_anchor_suffixes(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    (root / "article.md").write_text(
        "# Repeated headings\n\n## Details\n\n## Details\n\n[Second](#details-2)\n",
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    assert not any(issue.code == "ANCHOR_MISSING" for issue in result.issues)


def test_quality_engine_normalizes_punctuation_in_heading_anchors(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    (root / "article.md").write_text(
        "# Anchor normalization\n\n## Foo - Bar\n\n[Section](#foo-bar)\n",
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    assert not any(issue.code == "ANCHOR_MISSING" for issue in result.issues)


def test_quality_engine_checks_reference_style_links_and_images(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    (root / "article.md").write_text(
        "# Reference assets\n\n"
        "![Missing image][hero]\n\n"
        "[Missing document][notes]\n\n"
        "[hero]: assets/missing.png\n"
        "[notes]: missing.md\n",
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    codes = {issue.code for issue in result.issues}
    assert "IMAGE_MISSING" in codes
    assert "LINK_MISSING" in codes


def test_quality_engine_supports_setext_headings_and_renderer_anchors(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    (root / "article.md").write_text(
        "Anchor normalization\n"
        "====================\n\n"
        "Foo - Bar\n"
        "---------\n\n"
        "[Section](#foo-bar)\n",
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    codes = {issue.code for issue in result.issues}
    assert "CONTENT_H1" not in codes
    assert "ANCHOR_MISSING" not in codes


def test_quality_engine_rejects_data_url_images_consistently_with_renderer(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    (root / "article.md").write_text(
        "# Embedded image\n\n![Embedded](data:image/png;base64,AAAA)\n",
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    assert any(issue.code == "IMAGE_SCHEME" for issue in result.issues)


def test_quality_engine_fails_on_browser_console_errors(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    html_path = root / "publication" / "html" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    assert "</body>" in html
    html_path.write_text(
        html.replace("</body>", '<script>console.error("qa-console-error")</script></body>'),
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    assert not result.passed
    assert any(
        issue.code == "HTML_CONSOLE_ERROR" and "qa-console-error" in issue.message
        for issue in result.issues
    )


@pytest.mark.parametrize(
    ("body", "blank"),
    [
        ("footer-only", True),
        ("white-background", True),
        ("covered-text", True),
        ("solid-background", True),
        ("vector", False),
        ("text", False),
        ("image", False),
    ],
)
def test_pdf_blank_check_uses_visible_body(tmp_path: Path, body: str, blank: bool) -> None:
    import pymupdf

    pdf = tmp_path / "publication" / "pdf" / "article.pdf"
    pdf.parent.mkdir(parents=True)
    with pymupdf.open() as document:
        page = document.new_page(width=595, height=842)
        if body in {"text", "covered-text"}:
            page.insert_text((72, 120), "Visible before overlay")
        if body in {"white-background", "covered-text"}:
            page.draw_rect((51, 51, 544.5, 785.2), color=None, fill=(1, 1, 1))
        if body == "solid-background":
            page.draw_rect(page.rect, color=None, fill=(0.85, 0.9, 1))
        if body == "vector":
            page.draw_line((72, 120), (130, 98), color=(0.95, 0.95, 0.95), width=0.25)
        if body == "image":
            image = pymupdf.Pixmap(pymupdf.csRGB, 2, 1, bytes([0, 0, 0, 255, 255, 255]), False)
            page.insert_image((72, 120, 200, 184), pixmap=image)
        page.insert_text((290, 826), "1 / 1", fontsize=8)
        document.save(pdf)

    issues = []
    screenshots = []
    _check_pdf(tmp_path, issues, [], screenshots)
    assert [issue.code for issue in issues] == (["PDF_BLANK_PAGE"] if blank else [])
    assert len(screenshots) == 1 and screenshots[0].is_file()


def test_quality_engine_fails_on_blank_pdf_pages(tmp_path: Path) -> None:
    import pymupdf

    root = _published_workspace(tmp_path)
    pdf_path = root / "publication" / "pdf" / "article.pdf"
    blank_pdf = tmp_path / "with-blank-page.pdf"
    with pymupdf.open(pdf_path) as document:
        blank_page = document.new_page()
        blank_page.insert_text((72, blank_page.rect.height - 20), "3 / 3")
        document.save(blank_pdf)
    blank_pdf.replace(pdf_path)

    result = run_quality_checks(root)
    assert not result.passed
    assert any(
        issue.code == "PDF_BLANK_PAGE" and issue.severity == "ERROR"
        for issue in result.issues
    )



def test_quality_engine_rejects_non_svg_root_element(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    invalid = root / "assets" / "not-svg.svg"
    invalid.write_text(
        '<not-svg xmlns="http://www.w3.org/2000/svg"><text>Not an SVG root</text></not-svg>',
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    assert any(issue.code == "SVG_INVALID" for issue in result.issues)


def test_quality_engine_fails_when_image_viewer_is_broken(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    html_path = root / "publication" / "html" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    listener = 'image.addEventListener("click", open);'
    assert listener in html
    html_path.write_text(
        html.replace(listener, 'image.addEventListener("click", () => {});'),
        encoding="utf-8",
    )
    result = run_quality_checks(root)
    assert not result.passed
    assert any(issue.code == "HTML_IMAGE_VIEWER" for issue in result.issues)
