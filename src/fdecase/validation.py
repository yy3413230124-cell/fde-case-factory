"""Cross-file validation for the V1.0 case contract."""

from __future__ import annotations

import json
from pathlib import Path

from fdecase.models import (
    CaseFile,
    EvidenceFile,
    RunStateFile,
    SkillRegistryFile,
    VisualPlanFile,
    load_yaml_model,
)


def validate_workspace(workspace: Path, registry_path: Path) -> list[str]:
    errors: list[str] = []
    try:
        case = load_yaml_model(workspace / "case.yaml", CaseFile)
        evidence = load_yaml_model(workspace / "evidence.yaml", EvidenceFile)
        visual = load_yaml_model(workspace / "visual-plan.yaml", VisualPlanFile)
        state = load_yaml_model(workspace / "run-state.yaml", RunStateFile)
        registry = load_yaml_model(registry_path, SkillRegistryFile)
    except ValueError as error:
        return [str(error)]

    if case.case.id != state.case_id:
        errors.append("run-state.yaml case_id must match case.yaml case.id")

    claim_ids = {claim.id for claim in evidence.claims}
    try:
        source_index = json.loads((workspace / "source-index.json").read_text(encoding="utf-8"))
        indexed_sources = {
            (record.get("path"), record.get("sha256"))
            for record in source_index.get("files", [])
        }
        for source in evidence.sources:
            if not any(path == source.path for path, _ in indexed_sources):
                errors.append(f"evidence source {source.id} is not present in source-index.json: {source.path}")
            elif source.hash and (source.path, source.hash) not in indexed_sources:
                errors.append(f"evidence source {source.id} hash does not match source-index.json")
    except (OSError, json.JSONDecodeError, AttributeError):
        pass

    for item in visual.visuals:
        missing_claims = set(item.source_claims) - claim_ids
        if missing_claims:
            errors.append(
                f"visual {item.id} references unknown claims: {sorted(missing_claims)}"
            )

    skill_ids = {skill.id for skill in registry.skills}
    for item in visual.visuals:
        missing_skills = set(item.skill_route) - skill_ids
        if missing_skills:
            errors.append(
                f"visual {item.id} references unregistered Skills: {sorted(missing_skills)}"
            )

    plan_path = workspace / "editorial-plan.md"
    if not plan_path.is_file() or not plan_path.read_text(encoding="utf-8").strip():
        errors.append("editorial-plan.md is missing or empty")

    index_path = workspace / "source-index.json"
    try:
        index = json.loads(index_path.read_text(encoding="utf-8"))
        if index.get("schema_version") != 1 or index.get("case_id") != case.case.id:
            errors.append("source-index.json schema_version or case_id is invalid")
        if not isinstance(index.get("files"), list) or not isinstance(index.get("roots"), list):
            errors.append("source-index.json must contain roots and files arrays")
    except (OSError, json.JSONDecodeError, AttributeError) as error:
        errors.append(f"source-index.json is invalid: {error}")

    return errors
