from __future__ import annotations

import json
from pathlib import Path

import yaml
from typer.testing import CliRunner

from fdecase.cli import app
from fdecase.context import build_context
from fdecase.models import EvidenceFile, load_yaml_model
from fdecase.skill_router import SkillRouter
from fdecase.task_packets import build_task_packet
from fdecase.validation import validate_workspace
from fdecase.workspace import WorkspaceError, create_workspace

runner = CliRunner()
REGISTRY = Path(__file__).resolve().parents[1] / "configs" / "skill-registry.yaml"


def test_new_workspace_passes_v1_contract_validation(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    assert validate_workspace(root, REGISTRY) == []
    editorial = (root / "editorial-plan.md").read_text(encoding="utf-8")
    assert "文章定位" in editorial and "FDE 能力映射" in editorial


def test_evidence_rejects_claims_with_unknown_source_ids(tmp_path: Path) -> None:
    path = tmp_path / "evidence.yaml"
    path.write_text(
        yaml.safe_dump({
            "schema_version": 1,
            "sources": [],
            "claims": [{
                "id": "CLM-001",
                "statement": "A claim without a source record",
                "sources": ["SRC-MISSING"],
                "status": "verified",
            }],
        }),
        encoding="utf-8",
    )
    try:
        load_yaml_model(path, EvidenceFile)
    except ValueError as error:
        assert "unknown sources" in str(error)
    else:
        raise AssertionError("Evidence contract accepted an unknown source ID")


def test_visual_plan_cross_references_claims_and_registered_skills(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    evidence = {
        "schema_version": 1,
        "sources": [{"id": "SRC-001", "path": "README.md", "type": "project-document"}],
        "claims": [{
            "id": "CLM-001",
            "statement": "The project has a documented workflow.",
            "sources": ["SRC-001"],
            "status": "verified",
        }],
    }
    (root / "evidence.yaml").write_text(yaml.safe_dump(evidence, allow_unicode=True), encoding="utf-8")
    visual = {
        "schema_version": 1,
        "visuals": [{
            "id": "V01",
            "name": "Architecture overview",
            "section": "architecture",
            "type": "architecture",
            "purpose": "Explain module relationships.",
            "source_claims": ["CLM-MISSING"],
            "skill_route": ["skill-not-registered"],
            "tool": "figma",
            "outputs": ["assets/diagrams/V01.svg"],
            "acceptance": ["Relationships are evidence-backed."],
        }],
    }
    (root / "visual-plan.yaml").write_text(yaml.safe_dump(visual, allow_unicode=True), encoding="utf-8")
    errors = validate_workspace(root, REGISTRY)
    assert any("unknown claims" in error for error in errors)
    assert any("unregistered Skills" in error for error in errors)


def test_skill_router_never_treats_unknown_external_skills_as_ready() -> None:
    router = SkillRouter(REGISTRY)
    matches = router.route("visual_planning", "codex")
    by_id = {item["id"]: item for item in matches}
    assert by_id["fde-visual-director"]["status"] == "ready"
    assert by_id["figma-generate-design"]["status"] == "unverified"
    assert "unknown" in by_id["figma-generate-design"]["reason"]


def test_context_packer_includes_only_stage_files_and_selected_audited_sources(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    source = root / "source" / "business.md"
    source.write_text("# Business workflow\nVerified source excerpt.", encoding="utf-8")
    audit = runner.invoke(app, ["audit", str(root)])
    assert audit.exit_code == 0, audit.output

    packed = build_context(root, "editorial", ["business.md"])
    assert "case.yaml" in packed
    assert "evidence.yaml" in packed
    assert "editorial-plan.md" in packed
    assert "Source excerpt: business.md" in packed
    assert "Verified source excerpt." in packed
    assert "visual-plan.yaml" not in packed
    assert "article.md" not in packed


def test_context_packer_rejects_source_changed_after_audit(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    source = root / "source" / "business.md"
    source.write_text("original", encoding="utf-8")
    assert runner.invoke(app, ["audit", str(root)]).exit_code == 0
    source.write_text("changed", encoding="utf-8")
    try:
        build_context(root, "editorial", ["business.md"])
    except WorkspaceError as error:
        assert "Source changed since audit" in str(error)
    else:
        raise AssertionError("Context packer accepted a source changed after audit")


def test_task_packet_includes_editorial_contract_and_bounded_context(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    packet = build_task_packet(root, "editorial")
    assert "FDE Technical Editor" in packet
    assert "project narrative" in packet
    assert "editorial-plan.md" in packet
    assert "Do not invent business facts" in packet


def test_cli_validate_context_and_task_commands(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    validation = runner.invoke(app, ["validate", str(root)])
    assert validation.exit_code == 0, validation.output
    output = tmp_path / "editorial-context.md"
    context = runner.invoke(
        app, ["context", str(root), "editorial", "--output", str(output)]
    )
    assert context.exit_code == 0, context.output
    assert output.is_file()
    task = runner.invoke(app, ["task", str(root), "editorial"])
    assert task.exit_code == 0, task.output
    packet = root / ".fdecase" / "tasks" / "editorial.md"
    assert packet.is_file()
    assert "Required outputs" in packet.read_text(encoding="utf-8")


def test_checked_in_json_schemas_are_valid_json() -> None:
    schema_dir = Path(__file__).resolve().parents[1] / "schemas"
    from fdecase.models import CaseFile, EvidenceFile, RunStateFile, VisualPlanFile

    models = {
        "case.schema.json": CaseFile,
        "evidence.schema.json": EvidenceFile,
        "visual-plan.schema.json": VisualPlanFile,
        "run-state.schema.json": RunStateFile,
    }
    for name, model in models.items():
        schema = json.loads((schema_dir / name).read_text(encoding="utf-8"))
        expected = {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            **model.model_json_schema(),
        }
        assert schema == expected, f"{name} is out of sync; run python scripts/generate_schemas.py"

def test_validate_reports_non_mapping_yaml_without_traceback(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    (root / "evidence.yaml").write_text("- not a mapping\\n", encoding="utf-8")
    errors = validate_workspace(root, REGISTRY)
    assert errors
    assert "evidence.yaml must contain a YAML mapping" in errors[0]


def test_validate_rejects_malformed_source_index_records(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    (root / "source-index.json").write_text(
        json.dumps({"schema_version": 1, "case_id": "sample-case", "roots": [], "files": [None]}),
        encoding="utf-8",
    )
    errors = validate_workspace(root, REGISTRY)
    assert any("non-object file record" in error for error in errors)


def test_task_packet_refuses_invalid_workspace_contracts(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    (root / "case.yaml").write_text("schema_version: 1\\ncase: {}\\n", encoding="utf-8")
    try:
        build_task_packet(root, "editorial", registry_path=REGISTRY)
    except WorkspaceError as error:
        assert "contract validation failed" in str(error)
    else:
        raise AssertionError("Task packet was generated from an invalid workspace")
