from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest
from typer.testing import CliRunner

from fdecase.cli import app
from fdecase.workspace import STAGES, WorkspaceError, create_workspace, load_state, workspace_lock

runner = CliRunner()


def test_init_creates_v1_core_files_and_six_stages(tmp_path: Path) -> None:
    result = runner.invoke(app, ["init", "sample-case", "--root", str(tmp_path), "--title", "Sample Case"])
    assert result.exit_code == 0, result.output
    root = tmp_path / "sample-case"
    for name in ("case.yaml", "evidence.yaml", "editorial-plan.md", "visual-plan.yaml",
                 "article.md", "qa-report.md", "run-state.yaml", "source-index.json"):
        assert (root / name).is_file()
    state = load_state(root)
    assert tuple(state["stages"]) == STAGES
    assert state["current_stage"] == "intake"
    assert state["stages"]["intake"] == "not_started"


def test_init_rejects_existing_destination_without_overwriting(tmp_path: Path) -> None:
    root = tmp_path / "workspaces" / "sample-case"
    root.mkdir(parents=True)
    (root / "keep.txt").write_text("do not overwrite", encoding="utf-8")
    result = runner.invoke(app, ["init", "sample-case", "--root", str(tmp_path / "workspaces")])
    assert result.exit_code != 0
    assert (root / "keep.txt").read_text(encoding="utf-8") == "do not overwrite"


def test_init_rejects_existing_empty_destination(tmp_path: Path) -> None:
    root = tmp_path / "workspaces" / "sample-case"
    root.mkdir(parents=True)
    result = runner.invoke(app, ["init", "sample-case", "--root", str(tmp_path / "workspaces")])
    assert result.exit_code != 0
    assert list(root.iterdir()) == []


def test_audit_hashes_sources_and_does_not_modify_them(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    source = root / "source" / "nested"
    source.mkdir()
    original = source / "input.txt"
    original.write_text("FDE Case Factory", encoding="utf-8")
    before = original.read_bytes()
    result = runner.invoke(app, ["audit", str(root)])
    assert result.exit_code == 0, result.output
    index = json.loads((root / "source-index.json").read_text(encoding="utf-8"))
    assert index["file_count"] == 1
    assert index["files"][0]["path"] == "nested/input.txt"
    assert index["files"][0]["sha256"] == hashlib.sha256(b"FDE Case Factory").hexdigest()
    assert original.read_bytes() == before


def test_audit_supports_external_read_only_source_root(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "workspace" / "case", "sample-case", "Sample", "technical")
    external = tmp_path / "external-project"
    external.mkdir()
    (external / "README.md").write_text("# source", encoding="utf-8")
    result = runner.invoke(app, ["audit", str(root), "--source", str(external)])
    assert result.exit_code == 0, result.output
    index = json.loads((root / "source-index.json").read_text(encoding="utf-8"))
    assert index["roots"][0]["path"] == str(external.resolve())
    assert index["files"][0]["path"] == "README.md"
    assert (external / "README.md").read_text(encoding="utf-8") == "# source"


def test_status_and_resume_read_persisted_state_without_advancing(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    status_result = runner.invoke(app, ["status", str(root), "--json"])
    resume_result = runner.invoke(app, ["resume", str(root), "--json"])
    assert status_result.exit_code == 0
    assert resume_result.exit_code == 0
    assert json.loads(status_result.output)["current_stage"] == "intake"
    assert json.loads(resume_result.output)["current_stage"] == "intake"
    assert load_state(root)["stages"]["intake"] == "not_started"


def test_workspace_lock_rejects_second_writer(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    with (
        workspace_lock(root),
        pytest.raises(WorkspaceError, match="locked"),
        workspace_lock(root, timeout=0.01),
    ):
        pass



def test_workspace_lock_recovers_after_owner_process_is_gone(tmp_path: Path) -> None:
    import socket

    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    lock_path = root / ".fdecase.lock"
    lock_path.write_text(
        json.dumps({"pid": 2147483647, "host": socket.gethostname()}),
        encoding="utf-8",
    )
    with workspace_lock(root, timeout=0.1):
        assert lock_path.exists()
    assert not lock_path.exists()


def test_workspace_lock_keeps_live_owner_lock(tmp_path: Path) -> None:
    import os
    import socket

    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    lock_path = root / ".fdecase.lock"
    lock_path.write_text(
        json.dumps({"pid": os.getpid(), "host": socket.gethostname()}),
        encoding="utf-8",
    )
    with (
        pytest.raises(WorkspaceError, match="live process"),
        workspace_lock(root, timeout=0.01),
    ):
        pass
    assert lock_path.exists()


def test_audit_rejects_source_root_that_contains_workspace(tmp_path: Path) -> None:
    parent = tmp_path / "projects"
    root = create_workspace(parent / "case", "sample-case", "Sample", "technical")
    result = runner.invoke(app, ["audit", str(root), "--source", str(parent)])
    assert result.exit_code == 2
    assert "must not contain the workspace" in result.output


def test_repeated_audit_preserves_source_hash_and_advances_checkpoint(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    source = root / "source" / "input.txt"
    source.write_text("stable input", encoding="utf-8")
    first = runner.invoke(app, ["audit", str(root)])
    second = runner.invoke(app, ["audit", str(root)])
    assert first.exit_code == second.exit_code == 0
    index = json.loads((root / "source-index.json").read_text(encoding="utf-8"))
    state = load_state(root)
    assert index["files"][0]["sha256"] == hashlib.sha256(b"stable input").hexdigest()
    assert state["last_checkpoint"]["revision"] == 2


def test_load_state_rejects_unknown_current_stage(tmp_path: Path) -> None:
    root = create_workspace(tmp_path / "case", "sample-case", "Sample", "technical")
    state_path = root / "run-state.yaml"
    state = state_path.read_text(encoding="utf-8").replace(
        "current_stage: intake", "current_stage: legacy_stage"
    )
    state_path.write_text(state, encoding="utf-8")
    with pytest.raises(WorkspaceError, match="current_stage"):
        load_state(root)
