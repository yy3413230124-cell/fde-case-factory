"""Cross-file validation for the V1.0 case contract."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from fdecase.models import (
    CaseFile,
    EvidenceFile,
    RunStateFile,
    SkillRegistryFile,
    VisualPlanFile,
    load_yaml_model,
)


def _load_source_index(path: Path, case_id: str) -> tuple[dict[str, Any] | None, list[str]]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        return None, [f"source-index.json is invalid: {error}"]
    if not isinstance(payload, dict):
        return None, ["source-index.json must contain a JSON object"]

    errors: list[str] = []
    if payload.get("schema_version") != 1 or payload.get("case_id") != case_id:
        errors.append("source-index.json schema_version or case_id is invalid")
    roots = payload.get("roots")
    files = payload.get("files")
    if not isinstance(roots, list) or not isinstance(files, list):
        return payload, errors + ["source-index.json must contain roots and files arrays"]

    root_ids = set()
    for root in roots:
        if not isinstance(root, dict) or not isinstance(root.get("id"), str) or not isinstance(root.get("path"), str):
            errors.append("source-index.json contains an invalid root record")
            continue
        if root["id"] in root_ids:
            errors.append(f"source-index.json contains duplicate root ID: {root['id']}")
        root_ids.add(root["id"])

    for record in files:
        if not isinstance(record, dict):
            errors.append("source-index.json contains a non-object file record")
            continue
        if not all(isinstance(record.get(key), str) for key in ("root", "path", "sha256")):
            errors.append("source-index.json file records require string root, path and sha256 fields")
        elif record["root"] not in root_ids:
            errors.append(f"source-index.json file references unknown root: {record['root']}")
    return payload, errors


def validate_workspace(workspace: Path, registry_path: Path) -> list[str]:
    errors: list[str] = []
    try:
        case = load_yaml_model(workspace / "case.yaml", CaseFile)
        evidence = load_yaml_model(workspace / "evidence.yaml", EvidenceFile)
        visual = load_yaml_model(workspace / "visual-plan.yaml", VisualPlanFile)
        state = load_yaml_model(workspace / "run-state.yaml", RunStateFile)
        registry = load_yaml_model(registry_path, SkillRegistryFile)
    except (ValueError, TypeError) as error:
        return [str(error)]

    if case.case.id != state.case_id:
        errors.append("run-state.yaml case_id must match case.yaml case.id")

    source_index, index_errors = _load_source_index(workspace / "source-index.json", case.case.id)
    errors.extend(index_errors)
    if source_index is not None and isinstance(source_index.get("files"), list):
        indexed_sources = {
            (record["path"], record["sha256"])
            for record in source_index["files"]
            if isinstance(record, dict)
            and isinstance(record.get("path"), str)
            and isinstance(record.get("sha256"), str)
        }
        indexed_paths = {path for path, _ in indexed_sources}
        for source in evidence.sources:
            if source.path not in indexed_paths:
                errors.append(
                    f"evidence source {source.id} is not present in source-index.json: {source.path}"
                )
            elif source.hash and (source.path, source.hash) not in indexed_sources:
                errors.append(f"evidence source {source.id} hash does not match source-index.json")

    claim_ids = {claim.id for claim in evidence.claims}
    for item in visual.visuals:
        missing_claims = set(item.source_claims) - claim_ids
        if missing_claims:
            errors.append(f"visual {item.id} references unknown claims: {sorted(missing_claims)}")

    skill_ids = {skill.id for skill in registry.skills}
    for item in visual.visuals:
        missing_skills = set(item.skill_route) - skill_ids
        if missing_skills:
            errors.append(f"visual {item.id} references unregistered Skills: {sorted(missing_skills)}")

    plan_path = workspace / "editorial-plan.md"
    try:
        if not plan_path.is_file() or not plan_path.read_text(encoding="utf-8").strip():
            errors.append("editorial-plan.md is missing or empty")
    except (OSError, UnicodeError) as error:
        errors.append(f"editorial-plan.md cannot be read: {error}")

    return errors
