"""Regenerate the checked-in JSON Schema contracts from Pydantic models."""

from __future__ import annotations

import json
from pathlib import Path

from fdecase.models import CaseFile, EvidenceFile, RunStateFile, VisualPlanFile

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = {
    "case": CaseFile,
    "evidence": EvidenceFile,
    "visual-plan": VisualPlanFile,
    "run-state": RunStateFile,
}


def main() -> None:
    schema_dir = ROOT / "schemas"
    schema_dir.mkdir(exist_ok=True)
    for name, model in SCHEMAS.items():
        schema = model.model_json_schema()
        schema = {"$schema": "https://json-schema.org/draft/2020-12/schema", **schema}
        (schema_dir / f"{name}.schema.json").write_text(
            json.dumps(schema, ensure_ascii=False, indent=2) + "\\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
