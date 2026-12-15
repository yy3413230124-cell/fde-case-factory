"""Typer command-line interface for the V1.0 M1 workspace slice."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

import typer

from fdecase.context import build_context
from fdecase.intake import audit_sources
from fdecase.publishing.renderer import render_html, render_pdf
from fdecase.qa import run_quality_checks
from fdecase.task_packets import build_task_packet
from fdecase.validation import validate_workspace
from fdecase.workspace import (
    STAGES,
    WorkspaceError,
    atomic_write,
    create_workspace,
    load_state,
    resolve_workspace,
    save_state,
    workspace_lock,
)

app = typer.Typer(
    name="fdecase",
    help="FDE Case Factory — local-first case production workspace.",
    no_args_is_help=True,
    add_completion=False,
)


@app.callback()
def configure_output_encoding() -> None:
    """Use UTF-8 for CLI output, including Windows redirected stdout/stderr."""
    if os.name != "nt":
        return
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def _slug(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9-]+", "-", value)
    value = re.sub(r"-{2,}", "-", value).strip("-")
    if not value or not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,62}", value):
        raise typer.BadParameter("case id must be 2-63 characters: lowercase letters, digits, hyphens")
    return value


def _handle_error(error: Exception) -> None:
    typer.secho(f"Error: {error}", fg=typer.colors.RED, err=True)
    raise typer.Exit(code=2)


@app.command()
def init(
    case_id: str = typer.Argument(..., help="Stable case identifier, e.g. smart-logistics-loading"),
    title: str | None = typer.Option(None, "--title", help="Human-readable case title"),
    case_type: str = typer.Option(
        "technical", "--type",
        help="One of product, technical, business, system, agent, comprehensive.",
    ),
    root: Path = typer.Option(Path("workspaces"), "--root", help="Workspace parent directory"),
) -> None:
    """Create a new case workspace with the six V1.0 core files."""
    try:
        normalized = _slug(case_id)
        allowed = {"product", "technical", "business", "system", "agent", "comprehensive"}
        if case_type not in allowed:
            raise typer.BadParameter(f"--type must be one of: {', '.join(sorted(allowed))}")
        destination = root.expanduser().resolve() / normalized
        create_workspace(destination, normalized, title or normalized.replace("-", " ").title(), case_type)
        typer.secho(f"Created workspace: {destination}", fg=typer.colors.GREEN)
        typer.echo("Next: add source files to source/ and run fdecase audit.")
    except (WorkspaceError, OSError, typer.BadParameter) as error:
        _handle_error(error)


@app.command()
def audit(
    workspace: Path = typer.Argument(..., exists=True, file_okay=False, dir_okay=True),
    source: list[Path] = typer.Option(
        [], "--source", help="Additional read-only source directory; repeat for multiple roots.",
    ),
) -> None:
    """Inventory source files and calculate SHA-256 without modifying source material."""
    try:
        root = resolve_workspace(workspace)
        roots = source or [root / "source"]
        with workspace_lock(root):
            index = audit_sources(root, roots)
            state = load_state(root)
            previous = state.get("last_checkpoint") or {}
            state["last_checkpoint"] = {
                "artifact": "source-index.json",
                "revision": int(previous.get("revision", 0)) + 1,
            }
            state["next_action"] = [
                "核对 source-index.json 与资料清单",
                "整理 evidence.yaml 中的重要事实及其来源",
            ]
            save_state(root, state)
        typer.echo(
            f"Audited {index['file_count']} files "
            f"({index['total_bytes']} bytes) across {len(index['roots'])} source root(s)."
        )
        typer.echo(f"Index: {root / 'source-index.json'}")
    except (WorkspaceError, OSError, ValueError) as error:
        _handle_error(error)


@app.command()
def status(
    workspace: Path = typer.Argument(..., exists=True, file_okay=False, dir_okay=True),
    as_json: bool = typer.Option(False, "--json", help="Print machine-readable run state."),
) -> None:
    """Show the persisted six-stage production state."""
    try:
        root = resolve_workspace(workspace)
        state = load_state(root)
        if as_json:
            typer.echo(json.dumps(state, ensure_ascii=False, indent=2))
            return
        typer.echo(f"Case: {state['case_id']}")
        typer.echo(f"Current stage: {state['current_stage']}")
        for stage in STAGES:
            typer.echo(f"  {stage:16} {state['stages'][stage]}")
        typer.echo(f"Blocked: {state.get('blocked', False)}")
        if state.get("last_checkpoint"):
            typer.echo(f"Checkpoint: {state['last_checkpoint']}")
        for action in state.get("next_action") or []:
            typer.echo(f"Next: {action}")
    except (WorkspaceError, OSError) as error:
        _handle_error(error)


@app.command()
def resume(
    workspace: Path = typer.Argument(..., exists=True, file_okay=False, dir_okay=True),
    as_json: bool = typer.Option(False, "--json", help="Print machine-readable resume context."),
) -> None:
    """Reconstruct the next action from local state; does not silently advance a stage."""
    try:
        root = resolve_workspace(workspace)
        state = load_state(root)
        context = {
            "case_id": state["case_id"],
            "current_stage": state["current_stage"],
            "stage_status": state["stages"].get(state["current_stage"]),
            "last_checkpoint": state.get("last_checkpoint"),
            "next_action": state.get("next_action", []),
            "blocked": state.get("blocked", False),
        }
        if as_json:
            typer.echo(json.dumps(context, ensure_ascii=False, indent=2))
            return
        typer.echo(f"Resume case: {context['case_id']}")
        typer.echo(f"Stage: {context['current_stage']} ({context['stage_status']})")
        if context["last_checkpoint"]:
            typer.echo(f"Last checkpoint: {context['last_checkpoint']}")
        if context["blocked"]:
            typer.secho("Workspace is blocked; inspect the recorded blocker before continuing.", fg=typer.colors.YELLOW)
        for action in context["next_action"]:
            typer.echo(f"Next action: {action}")
        typer.echo("State was read from disk; no stage was advanced.")
    except (WorkspaceError, OSError) as error:
        _handle_error(error)



def _registry_default() -> Path:
    path = Path(__file__).resolve().parents[2] / "configs" / "skill-registry.yaml"
    if not path.is_file():
        path = Path(__file__).resolve().parent / "resources" / "configs" / "skill-registry.yaml"
    return path


@app.command()
def validate(
    workspace: Path = typer.Argument(..., exists=True, file_okay=False, dir_okay=True),
    registry: Path = typer.Option(_registry_default(), "--registry", help="Skill registry YAML."),
) -> None:
    """Validate case, evidence, visual plan, run state and cross-file references."""
    try:
        root = resolve_workspace(workspace)
        errors = validate_workspace(root, registry.expanduser().resolve())
        if errors:
            typer.secho(f"Validation failed ({len(errors)} issue(s)):", fg=typer.colors.RED)
            for error in errors:
                typer.echo(f"- {error}")
            raise typer.Exit(code=1)
        typer.secho("Workspace contracts: PASS", fg=typer.colors.GREEN)
    except (WorkspaceError, OSError, ValueError) as error:
        _handle_error(error)


@app.command("context")
def pack_context(
    workspace: Path = typer.Argument(..., exists=True, file_okay=False, dir_okay=True),
    stage: str = typer.Argument(..., help="One of the six V1.0 stages."),
    source_file: list[str] = typer.Option(
        [], "--source-file", help="Include an audited source path; repeat to add more files.",
    ),
    output: Path | None = typer.Option(None, "--output", help="Write packed context to this file."),
) -> None:
    """Print or save a stage-specific, size-bounded Agent context."""
    try:
        root = resolve_workspace(workspace)
        packed = build_context(root, stage, source_file)
        if output:
            destination = output.expanduser().resolve()
            atomic_write(destination, packed)
            typer.echo(f"Context written: {destination}")
        else:
            typer.echo(packed, nl=False)
    except (WorkspaceError, OSError, ValueError) as error:
        _handle_error(error)


@app.command()
def task(
    workspace: Path = typer.Argument(..., exists=True, file_okay=False, dir_okay=True),
    stage: str = typer.Argument(..., help="One of the six V1.0 stages."),
    host: str = typer.Option("manual", "--host", help="manual, chatgpt, codex or claude_code."),
    source_file: list[str] = typer.Option(
        [], "--source-file", help="Include an audited source path; repeat to add more files.",
    ),
    output: Path | None = typer.Option(None, "--output", help="Override generated task packet path."),
    registry: Path = typer.Option(_registry_default(), "--registry", help="Skill registry YAML."),
) -> None:
    """Generate a persistent task packet for an external Agent."""
    try:
        root = resolve_workspace(workspace)
        packet = build_task_packet(
            root, stage, host, source_file, registry.expanduser().resolve()
        )
        destination = (
            output.expanduser().resolve()
            if output
            else root / ".fdecase" / "tasks" / f"{stage}.md"
        )
        atomic_write(destination, packet)
        typer.secho(f"Task packet written: {destination}", fg=typer.colors.GREEN)
    except (WorkspaceError, OSError, ValueError) as error:
        _handle_error(error)



render_app = typer.Typer(
    name="render",
    help="Render the Markdown article into HTML or PDF.",
    no_args_is_help=True,
)
app.add_typer(render_app, name="render")


@render_app.command("html")
def render_html_command(
    workspace: Path = typer.Argument(..., exists=True, file_okay=False, dir_okay=True),
) -> None:
    """Render article.md into the standalone HTML publication."""
    try:
        output = render_html(workspace)
        typer.secho(f"HTML publication: {output}", fg=typer.colors.GREEN)
    except (WorkspaceError, OSError, ValueError) as error:
        _handle_error(error)


@render_app.command("pdf")
def render_pdf_command(
    workspace: Path = typer.Argument(..., exists=True, file_okay=False, dir_okay=True),
) -> None:
    """Render article.md into the independently paginated PDF publication."""
    try:
        output = render_pdf(workspace)
        typer.secho(f"PDF publication: {output}", fg=typer.colors.GREEN)
    except (WorkspaceError, OSError, ValueError) as error:
        _handle_error(error)


@app.command("qa")
def quality_assurance(
    workspace: Path = typer.Argument(..., exists=True, file_okay=False, dir_okay=True),
) -> None:
    """Run content, asset, desktop/mobile browser, PDF and delivery checks."""
    try:
        result = run_quality_checks(workspace)
        typer.secho(
            f"Publication QA: {'PASS' if result.passed else 'FAIL'}",
            fg=typer.colors.GREEN if result.passed else typer.colors.RED,
        )
        for check in result.checks:
            typer.echo(f"- {check}")
        for issue in result.issues:
            typer.echo(f"{issue.severity} · {issue.code}: {issue.message}")
        typer.echo(f"Report: {result.workspace / 'qa-report.md'}")
        if not result.passed:
            raise typer.Exit(code=1)
    except (WorkspaceError, OSError, ValueError) as error:
        _handle_error(error)



if __name__ == "__main__":
    app()
