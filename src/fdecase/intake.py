"""Read-only source inventory and SHA-256 audit."""

from __future__ import annotations

import hashlib
import json
import os
from datetime import UTC, datetime
from pathlib import Path

from fdecase.workspace import WorkspaceError, atomic_write

EXCLUDED_DIRS = {".git", ".venv", "__pycache__", "node_modules", ".pytest_cache"}
CHUNK_SIZE = 1024 * 1024


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(CHUNK_SIZE):
            digest.update(chunk)
    return digest.hexdigest()


def _inventory_root(root: Path, label: str) -> list[dict]:
    if not root.exists() or not root.is_dir():
        raise WorkspaceError(f"Source root does not exist or is not a directory: {root}")
    records: list[dict] = []
    for current, dirs, files in os.walk(root, followlinks=False):
        current_path = Path(current)
        dirs[:] = sorted(
            name for name in dirs
            if name not in EXCLUDED_DIRS and not (current_path / name).is_symlink()
        )
        for name in sorted(files):
            path = current_path / name
            if path.is_symlink() or not path.is_file():
                continue
            before = path.stat()
            digest = sha256_file(path)
            after = path.stat()
            if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                raise WorkspaceError(f"Source changed while being audited; retry: {path}")
            records.append({
                "root": label,
                "path": path.relative_to(root).as_posix(),
                "sha256": digest,
                "size_bytes": after.st_size,
                "mtime_ns": after.st_mtime_ns,
            })
    return records


def build_source_index(workspace: Path, source_roots: list[Path]) -> dict:
    roots: list[dict] = []
    records: list[dict] = []
    for index, raw_root in enumerate(source_roots, start=1):
        root = raw_root.expanduser().resolve()
        if root == workspace or root in workspace.parents:
            raise WorkspaceError(
                f"Source root must not contain the workspace itself: {root}"
            )
        label = f"source-{index}"
        roots.append({"id": label, "path": str(root)})
        records.extend(_inventory_root(root, label))
    records.sort(key=lambda item: (item["root"], item["path"]))
    return {
        "schema_version": 1,
        "case_id": workspace.name,
        "generated_at": datetime.now(UTC).isoformat(),
        "hash_algorithm": "sha256",
        "roots": roots,
        "file_count": len(records),
        "total_bytes": sum(item["size_bytes"] for item in records),
        "files": records,
    }


def audit_sources(workspace: Path, source_roots: list[Path]) -> dict:
    index = build_source_index(workspace, source_roots)
    atomic_write(
        workspace / "source-index.json",
        json.dumps(index, ensure_ascii=False, indent=2) + "\n",
    )
    return index
