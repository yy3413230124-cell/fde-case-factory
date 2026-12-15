"""Bounded, stage-specific context packing for external Agents."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from fdecase.workspace import WorkspaceError

STAGE_FILES = {
    "intake": ["case.yaml", "run-state.yaml", "source-index.json"],
    "editorial": ["case.yaml", "run-state.yaml", "evidence.yaml", "editorial-plan.md", "source-index.json"],
    "visual_planning": [
        "case.yaml", "run-state.yaml", "evidence.yaml", "editorial-plan.md", "visual-plan.yaml", "source-index.json",
    ],
    "production": [
        "case.yaml", "run-state.yaml", "evidence.yaml", "editorial-plan.md", "visual-plan.yaml", "article.md",
        "source-index.json",
    ],
    "publishing": ["run-state.yaml", "article.md", "visual-plan.yaml", "source-index.json"],
    "quality": [
        "case.yaml", "evidence.yaml", "editorial-plan.md", "visual-plan.yaml", "article.md",
        "qa-report.md", "run-state.yaml", "source-index.json",
    ],
}
MAX_CONTEXT_BYTES = 512 * 1024
MAX_SOURCE_BYTES = 32 * 1024


def _read_text(path: Path, limit: int = MAX_CONTEXT_BYTES) -> str:
    data = path.read_bytes()
    if len(data) > limit:
        raise WorkspaceError(
            f"Context file exceeds {limit} bytes: {path.name}. Select a narrower source excerpt."
        )
    return data.decode("utf-8")


def _source_excerpt(workspace: Path, source_index: dict, selected: list[str]) -> list[tuple[str, str]]:
    available = {}
    for record in source_index.get("files", []):
        available[(record["root"], record["path"])] = record
    excerpts = []
    for selector in selected:
        matches = [
            record for record in available.values()
            if selector == record["path"] or selector == f"{record['root']}:{record['path']}"
        ]
        if len(matches) != 1:
            raise WorkspaceError(
                f"Source selector must match exactly one indexed file: {selector}"
            )
        record = matches[0]
        root_info = next(item for item in source_index["roots"] if item["id"] == record["root"])
        source_root = Path(root_info["path"]).resolve()
        raw_source_path = source_root / record["path"]
        if raw_source_path.is_symlink():
            raise WorkspaceError(f"Symbolic-link sources are not included: {selector}")
        source_path = raw_source_path.resolve()
        if source_root not in source_path.parents or not source_path.is_file():
            raise WorkspaceError(f"Indexed source path is missing or unsafe: {selector}")
        data = source_path.read_bytes()
        if len(data) > MAX_SOURCE_BYTES:
            raise WorkspaceError(f"Selected source exceeds {MAX_SOURCE_BYTES} bytes: {selector}")
        digest = hashlib.sha256(data).hexdigest()
        if digest != record["sha256"]:
            raise WorkspaceError(f"Source changed since audit; rerun fdecase audit: {selector}")
        excerpts.append((selector, data.decode("utf-8", errors="replace")))
    return excerpts


def build_context(
    workspace: Path,
    stage: str,
    selected_sources: list[str] | None = None,
) -> str:
    if stage not in STAGE_FILES:
        raise WorkspaceError(f"Unsupported context stage: {stage}")
    sections = [
        "# FDE Case Factory｜Agent Context",
        "",
        f"- Case: {workspace.name}",
        f"- Stage: {stage}",
        "- Contract baseline: FDE Case Factory V1.0",
        "",
    ]
    total = 0
    for name in STAGE_FILES[stage]:
        path = workspace / name
        if not path.is_file():
            continue
        content = _read_text(path)
        total += len(content.encode("utf-8"))
        if total > MAX_CONTEXT_BYTES:
            raise WorkspaceError("Packed context exceeds the 512 KiB stage budget.")
        sections.extend([f"## {name}", "", content.rstrip(), ""])
    if selected_sources:
        index_path = workspace / "source-index.json"
        if not index_path.is_file():
            raise WorkspaceError("Run fdecase audit before selecting source excerpts.")
        source_index = json.loads(index_path.read_text(encoding="utf-8"))
        excerpts = _source_excerpt(workspace, source_index, selected_sources)
        for name, content in excerpts:
            sections.extend([f"## Source excerpt: {name}", "", content.rstrip(), ""])
    packed = "\n".join(sections).rstrip() + "\n"
    if len(packed.encode("utf-8")) > MAX_CONTEXT_BYTES:
        raise WorkspaceError("Packed context exceeds the 512 KiB stage budget.")
    return packed
