from __future__ import annotations

import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, ValidationError
from jsonschema import validate as validate_json_schema
from typer.testing import CliRunner

from fdecase.cli import app
from fdecase.context import STAGE_FILES, build_context
from fdecase.models import CaseFile, EvidenceFile, load_yaml_model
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
    for name in (
        "case.schema.json",
        "evidence.schema.json",
        "visual-plan.schema.json",
        "run-state.schema.json",
    ):
        schema = json.loads((schema_dir / name).read_text(encoding="utf-8"))
        assert schema["$schema"].endswith("2020-12/schema")
        assert schema["type"] == "object"


def test_skill_router_respects_prerequisite_availability(tmp_path: Path) -> None:
    registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    for skill in registry["skills"]:
        if skill["id"] == "figma-use":
            skill["hosts"]["codex"] = {
                "installation": "not_installed",
                "tool_connection": "not_connected",
            }
        elif skill["id"] == "figma-generate-design":
            skill["hosts"]["codex"] = {
                "installation": "installed",
                "tool_connection": "connected",
            }
    path = tmp_path / "skill-registry.yaml"
    path.write_text(yaml.safe_dump(registry, allow_unicode=True), encoding="utf-8")
    matches = SkillRouter(path).route("product-ui", "codex")
    by_id = {item["id"]: item for item in matches}
    assert by_id["figma-generate-design"]["status"] == "unverified"
    assert "figma-use is not ready" in by_id["figma-generate-design"]["reason"]


def test_skill_registry_records_only_verified_chatgpt_connections() -> None:
    router = SkillRouter(REGISTRY)
    matches = {item["id"]: item for item in router.route("visual_planning", "chatgpt")}
    assert matches["figma-generate-design"]["status"] == "ready"
    assert matches["figma-use"]["status"] == "ready"
    assert matches["figma-3d-transforms"]["status"] == "unverified"


def test_workspace_yaml_files_validate_against_checked_in_json_schemas(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "schema-case", "Schema Case", "technical")
    schema_dir = Path(__file__).resolve().parents[1] / "schemas"
    pairs = [
        ("case.yaml", "case.schema.json"),
        ("evidence.yaml", "evidence.schema.json"),
        ("visual-plan.yaml", "visual-plan.schema.json"),
        ("run-state.yaml", "run-state.schema.json"),
    ]
    for data_name, schema_name in pairs:
        instance = yaml.safe_load((root / data_name).read_text(encoding="utf-8"))
        schema = json.loads((schema_dir / schema_name).read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        validate_json_schema(instance=instance, schema=schema)


def test_json_schema_rejects_invalid_case_type() -> None:
    schema_dir = Path(__file__).resolve().parents[1] / "schemas"
    schema = json.loads((schema_dir / "case.schema.json").read_text(encoding="utf-8"))
    invalid_case = {
        "schema_version": 1,
        "case": {
            "id": "bad-case",
            "title": "Bad Case",
            "type": "not-a-case-type",
            "primary_angle": "technical",
        },
    }
    try:
        validate_json_schema(instance=invalid_case, schema=schema)
    except ValidationError as error:
        assert "not-a-case-type" in str(error)
    else:
        raise AssertionError("JSON Schema accepted an invalid case type")



def test_json_schema_rejects_invalid_nested_case_configuration() -> None:
    schema_dir = Path(__file__).resolve().parents[1] / "schemas"
    schema = json.loads((schema_dir / "case.schema.json").read_text(encoding="utf-8"))
    invalid_case = {
        "schema_version": 1,
        "case": {
            "id": "nested-case",
            "title": "Nested Case",
            "type": "technical",
            "primary_angle": "technical",
        },
        "writing": {"technical_density": "extreme"},
    }
    try:
        validate_json_schema(instance=invalid_case, schema=schema)
    except ValidationError:
        pass
    else:
        raise AssertionError("JSON Schema accepted an invalid nested writing configuration")



def test_evidence_schema_rejects_invalid_sha256_hash() -> None:
    schema_dir = Path(__file__).resolve().parents[1] / "schemas"
    schema = json.loads((schema_dir / "evidence.schema.json").read_text(encoding="utf-8"))
    invalid_evidence = {
        "schema_version": 1,
        "sources": [{"id": "SRC-1", "path": "README.md", "type": "project", "hash": "not-a-sha256"}],
        "claims": [],
    }
    try:
        validate_json_schema(instance=invalid_evidence, schema=schema)
    except ValidationError:
        pass
    else:
        raise AssertionError("JSON Schema accepted an invalid SHA-256 digest")


def test_visual_task_packet_reports_prerequisite_aware_skill_status(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "visual-case", "Visual Case", "technical")
    visual = {
        "schema_version": 1,
        "visuals": [{
            "id": "V01",
            "name": "System overview",
            "section": "architecture",
            "type": "architecture",
            "purpose": "Explain system modules.",
            "source_claims": [],
            "skill_route": ["fde-visual-director", "figma-generate-diagram"],
            "tool": "figma",
            "outputs": ["assets/diagrams/V01.svg"],
            "acceptance": ["Relationships are correct."],
        }],
    }
    (root / "visual-plan.yaml").write_text(yaml.safe_dump(visual), encoding="utf-8")
    packet = build_task_packet(
        root, "visual_planning", host="codex", registry_path=REGISTRY
    )
    assert "Project Skill: fde-visual-director" in packet
    assert "fde-visual-director: ready" in packet
    assert "figma-generate-diagram: unverified" in packet
    assert "Installation status: unknown" in packet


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


def test_all_six_stage_contexts_use_only_the_declared_files(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "six-stage-case", "Six Stage Case", "technical")
    for stage, expected_files in STAGE_FILES.items():
        packed = build_context(root, stage)
        for filename in expected_files:
            assert f"## {filename}" in packed, (stage, filename)
        for filename in set(("case.yaml", "evidence.yaml", "visual-plan.yaml", "article.md", "qa-report.md")) - set(expected_files):
            assert f"## {filename}" not in packed, (stage, filename)


def test_case_contract_accepts_all_six_declared_case_types(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "type-matrix", "Type Matrix", "technical")
    case_path = root / "case.yaml"
    payload = yaml.safe_load(case_path.read_text(encoding="utf-8"))
    schema = json.loads(
        (Path(__file__).resolve().parents[1] / "schemas" / "case.schema.json").read_text(encoding="utf-8")
    )
    for case_type in ("product", "technical", "business", "system", "agent", "comprehensive"):
        payload["case"]["type"] = case_type
        CaseFile.model_validate(payload)
        validate_json_schema(instance=payload, schema=schema)


def test_task_packet_can_be_built_for_each_of_the_six_stages(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "six-stage-task", "Six Stage Task", "technical")
    for stage in STAGE_FILES:
        packet = build_task_packet(root, stage, host="codex", registry_path=REGISTRY)
        assert f"Agent Task Packet｜{stage}" in packet
        assert "Required outputs" in packet
        assert "Stage-specific context" in packet
