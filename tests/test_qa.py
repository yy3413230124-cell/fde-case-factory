from __future__ import annotations

from pathlib import Path

from PIL import Image
from typer.testing import CliRunner

from fdecase.cli import app
from fdecase.publishing.renderer import render_html, render_pdf
from fdecase.qa import run_quality_checks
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
    assert any(issue.code == "ANCHOR_MISSING" for issue in result.issues)


def test_cli_qa_command_returns_pass_and_fail_exit_codes(tmp_path: Path) -> None:
    root = _published_workspace(tmp_path)
    passed = runner.invoke(app, ["qa", str(root)])
    assert passed.exit_code == 0, passed.output

    (root / "article.md").write_text("# Broken\n\n![Missing](missing.png)\n", encoding="utf-8")
    failed = runner.invoke(app, ["qa", str(root)])
    assert failed.exit_code == 1
    assert "IMAGE_MISSING" in failed.output
