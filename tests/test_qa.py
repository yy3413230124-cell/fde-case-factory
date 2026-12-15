from __future__ import annotations

from pathlib import Path

from fdecase.publishing.renderer import render_html, render_pdf
from fdecase.qa import run_quality_checks
from fdecase.workspace import create_workspace


def _ready_workspace(root: Path) -> Path:
    workspace = create_workspace(root, "qa-case", "QA Case", "technical")
    asset = workspace / "assets" / "mark.svg"
    asset.parent.mkdir(parents=True, exist_ok=True)
    asset.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="240" height="120">'
        '<rect width="240" height="120" fill="#e8eef7"/></svg>',
        encoding="utf-8",
    )
    (workspace / "article.md").write_text(
        "# QA Case Article\n\nIntro.\n\n## Architecture\n\n![Diagram](assets/mark.svg)\n",
        encoding="utf-8",
    )
    render_html(workspace)
    render_pdf(workspace)
    return workspace


def test_quality_engine_passes_valid_html_and_pdf_and_writes_evidence(tmp_path: Path) -> None:
    workspace = _ready_workspace(tmp_path)
    report, checks = run_quality_checks(workspace)
    assert report.is_file()
    assert all(check.status == "PASS" for check in checks), report.read_text(encoding="utf-8")
    assert (workspace / ".fdecase" / "qa" / "screenshots" / "desktop.png").is_file()
    assert (workspace / ".fdecase" / "qa" / "screenshots" / "mobile.png").is_file()
    assert (workspace / ".fdecase" / "qa" / "pdf-pages" / "page-001.png").is_file()


def test_quality_engine_fails_missing_images_and_heading_hierarchy(tmp_path: Path) -> None:
    workspace = create_workspace(tmp_path, "bad-case", "Bad Case", "technical")
    (workspace / "article.md").write_text(
        "# Bad Case\n\n#### Skipped heading\n\n![Missing](assets/missing.svg)\n",
        encoding="utf-8",
    )
    report, checks = run_quality_checks(workspace)
    failed = {check.name for check in checks if check.status == "FAIL"}
    assert {"assets.images", "content.heading-hierarchy", "html.exists", "pdf.exists"} <= failed
    assert "Result: FAIL" in report.read_text(encoding="utf-8")


def test_quality_engine_rejects_malformed_svg(tmp_path: Path) -> None:
    workspace = create_workspace(tmp_path, "svg-case", "SVG Case", "technical")
    asset = workspace / "assets" / "broken.svg"
    asset.parent.mkdir(parents=True, exist_ok=True)
    asset.write_text("<svg><g></svg>", encoding="utf-8")
    (workspace / "article.md").write_text(
        "# SVG Case\n\n![Broken](assets/broken.svg)\n", encoding="utf-8"
    )
    _, checks = run_quality_checks(workspace)
    assert any(check.name == "assets.svg" and check.status == "FAIL" for check in checks)
