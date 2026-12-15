"""Workspace layout, safe paths, atomic writes, and single-writer locking."""

from __future__ import annotations

import contextlib
import json
import os
import socket
import tempfile
import time
from collections.abc import Iterator
from pathlib import Path

WORKSPACE_FILES = (
    "case.yaml",
    "evidence.yaml",
    "editorial-plan.md",
    "visual-plan.yaml",
    "article.md",
    "qa-report.md",
    "run-state.yaml",
    "source-index.json",
)
STAGES = ("intake", "editorial", "visual_planning", "production", "publishing", "quality")


class WorkspaceError(RuntimeError):
    """Raised when a workspace is invalid or unsafe."""


def resolve_workspace(path: Path) -> Path:
    root = path.expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise WorkspaceError(f"Workspace directory does not exist: {root}")
    if not (root / "case.yaml").is_file() or not (root / "run-state.yaml").is_file():
        raise WorkspaceError(f"Not an FDE Case Factory workspace: {root}")
    return root


def atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    except Exception:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(temp_name)
        raise


def _process_is_alive(pid: int) -> bool:
    """Check process existence without using os.kill(pid, 0) on Windows."""
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
        kernel32.OpenProcess.restype = wintypes.HANDLE
        kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
        kernel32.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
        kernel32.GetExitCodeProcess.restype = wintypes.BOOL
        handle = kernel32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
        if handle:
            exit_code = wintypes.DWORD()
            checked = kernel32.GetExitCodeProcess(handle, ctypes.byref(exit_code))
            kernel32.CloseHandle(handle)
            return not checked or exit_code.value == 259  # STILL_ACTIVE
        return ctypes.get_last_error() != 87  # ERROR_INVALID_PARAMETER means no such PID
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _lock_is_stale(lock_path: Path) -> bool:
    """Return true only when a same-host owner process is demonstrably gone."""
    try:
        before = lock_path.stat()
        payload = lock_path.read_text(encoding="utf-8")
        after = lock_path.stat()
    except FileNotFoundError:
        return True
    if (before.st_ino, before.st_mtime_ns) != (after.st_ino, after.st_mtime_ns):
        return False
    try:
        import json

        owner = json.loads(payload)
        if owner.get("host") != socket.gethostname():
            return False
        pid = int(owner["pid"])
        if pid <= 0:
            return False
    except (ValueError, KeyError, TypeError):
        # A process may have died between creating the file and writing metadata.
        return time.time() - after.st_mtime > 30
    if _process_is_alive(pid):
        return False
    try:
        current = lock_path.stat()
        if (current.st_ino, current.st_mtime_ns) != (after.st_ino, after.st_mtime_ns):
            return False
        lock_path.unlink()
        return True
    except FileNotFoundError:
        return True


@contextlib.contextmanager
def workspace_lock(root: Path, timeout: float = 5.0) -> Iterator[None]:
    """Acquire a single-writer lock and recover locks left by a dead local process."""
    lock_path = root / ".fdecase.lock"
    deadline = time.monotonic() + timeout
    descriptor: int | None = None
    while descriptor is None:
        try:
            descriptor = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            import json

            payload = json.dumps({"pid": os.getpid(), "host": socket.gethostname()})
            os.write(descriptor, payload.encode("utf-8"))
            os.fsync(descriptor)
        except FileExistsError:
            _lock_is_stale(lock_path)
            if time.monotonic() >= deadline:
                raise WorkspaceError(
                    f"Workspace is locked ({lock_path}). Another live process may be writing."
                )
            time.sleep(0.05)
    try:
        yield
    finally:
        if descriptor is not None:
            os.close(descriptor)
        with contextlib.suppress(FileNotFoundError):
            lock_path.unlink()


def load_yaml(path: Path) -> dict:
    import yaml

    with path.open("r", encoding="utf-8") as stream:
        value = yaml.safe_load(stream)
    if not isinstance(value, dict):
        raise WorkspaceError(f"Expected a YAML mapping in {path.name}")
    return value


def dump_yaml(value: dict) -> str:
    import yaml

    return yaml.safe_dump(value, allow_unicode=True, sort_keys=False, default_flow_style=False)


def load_state(root: Path) -> dict:
    state = load_yaml(root / "run-state.yaml")
    if state.get("schema_version") != 1:
        raise WorkspaceError("Unsupported run-state schema_version; expected 1")
    if state.get("case_id") != load_yaml(root / "case.yaml").get("case", {}).get("id"):
        raise WorkspaceError("run-state.yaml case_id does not match case.yaml")
    stages = state.get("stages")
    if not isinstance(stages, dict) or tuple(stages.keys()) != STAGES:
        raise WorkspaceError("run-state.yaml must contain the six V1.0 stages in order")
    if state.get("current_stage") not in STAGES:
        raise WorkspaceError("run-state.yaml current_stage is not one of the six V1.0 stages")
    if not isinstance(state.get("next_action"), list):
        raise WorkspaceError("run-state.yaml next_action must be a list")
    if not isinstance(state.get("blocked"), bool):
        raise WorkspaceError("run-state.yaml blocked must be a boolean")
    checkpoint = state.get("last_checkpoint")
    if checkpoint is not None and not isinstance(checkpoint, dict):
        raise WorkspaceError("run-state.yaml last_checkpoint must be a mapping or null")
    return state


def save_state(root: Path, state: dict) -> None:
    atomic_write(root / "run-state.yaml", dump_yaml(state))


def create_workspace(root: Path, case_id: str, title: str, case_type: str) -> Path:
    root = root.expanduser().resolve()
    root.parent.mkdir(parents=True, exist_ok=True)
    try:
        root.mkdir()
    except FileExistsError as error:
        raise WorkspaceError(f"Target directory already exists: {root}") from error
    (root / "source").mkdir(exist_ok=True)
    (root / "assets" / "cover").mkdir(parents=True, exist_ok=True)
    (root / "assets" / "product").mkdir(parents=True, exist_ok=True)
    (root / "assets" / "diagrams").mkdir(parents=True, exist_ok=True)
    (root / "assets" / "charts").mkdir(parents=True, exist_ok=True)
    (root / "assets" / "illustrations").mkdir(parents=True, exist_ok=True)
    (root / "publication" / "html").mkdir(parents=True, exist_ok=True)
    (root / "publication" / "pdf").mkdir(parents=True, exist_ok=True)
    (root / "qa").mkdir(exist_ok=True)

    case = {
        "schema_version": 1,
        "case": {
            "id": case_id,
            "title": title,
            "type": case_type,
            "language": "zh-CN",
            "primary_angle": "product-and-technology",
            "audience": [],
            "reader_promise": "",
            "key_points": [],
            "learning_outcomes": [],
        },
        "writing": {
            "profile": "project-driven-structured-technical",
            "technical_density": "high",
            "scan_friendly": True,
        },
        "visual": {"art_direction": "", "image_generation": "disabled"},
        "implementation": {"scopes": []},
        "publishing": {
            "markdown": "required",
            "html": "required",
            "pdf": "required",
            "social_assets": "optional",
        },
    }
    evidence = {"schema_version": 1, "sources": [], "claims": []}
    visual_plan = {"schema_version": 1, "visuals": []}
    state = {
        "schema_version": 1,
        "case_id": case_id,
        "current_stage": "intake",
        "stages": {stage: "not_started" for stage in STAGES},
        "last_checkpoint": None,
        "next_action": ["将项目原始资料放入 source/，或通过 audit --source 指定外部只读资料目录"],
        "blocked": False,
    }
    atomic_write(root / "case.yaml", dump_yaml(case))
    atomic_write(root / "evidence.yaml", dump_yaml(evidence))
    template_path = Path(__file__).resolve().parents[2] / "templates" / "article" / "editorial-plan.md"
    if not template_path.is_file():
        template_path = Path(__file__).resolve().parent / "templates" / "article" / "editorial-plan.md"
    if template_path.is_file():
        editorial_template = template_path.read_text(encoding="utf-8")
    else:
        editorial_template = "# 文章策划\n\n> 待完成阶段 02：文章策划与内容架构。\n"
    atomic_write(root / "editorial-plan.md", editorial_template)
    atomic_write(root / "visual-plan.yaml", dump_yaml(visual_plan))
    atomic_write(root / "article.md", f"# {title}\n\n> 正文待生产。\n")
    atomic_write(root / "qa-report.md", "# 质量验收记录\n\n状态：NOT_STARTED\n")
    atomic_write(root / "source-index.json", json.dumps(
        {"schema_version": 1, "case_id": case_id, "roots": [], "files": []},
        ensure_ascii=False, indent=2,
    ) + "\n")
    save_state(root, state)
    return root
