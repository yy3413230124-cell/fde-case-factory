"""Manual Agent task packets generated from validated workspace contracts."""

from __future__ import annotations

from pathlib import Path

from fdecase.context import build_context
from fdecase.models import VisualPlanFile, load_yaml_model
from fdecase.skill_router import SkillRouter
from fdecase.validation import validate_workspace\nfrom fdecase.workspace import WorkspaceError

TASKS = {
    "intake": {
        "role": "FDE Case Researcher",
        "goal": "Understand the project, inventory source material and establish traceable facts.",
        "outputs": ["case.yaml", "evidence.yaml", "source-index.json"],
    },
    "editorial": {
        "role": "FDE Technical Editor",
        "goal": "Plan a compelling project-driven article with accurate technical depth.",
        "outputs": ["editorial-plan.md"],
    },
    "visual_planning": {
        "role": "FDE Visual Director",
        "goal": "Plan each necessary visual by reader purpose, evidence, diagram type, Skill and output.",
        "outputs": ["visual-plan.yaml"],
    },
    "production": {
        "role": "FDE Case Producer",
        "goal": "Produce article content and visual assets in coordination with the approved plans.",
        "outputs": ["article.md", "assets/"],
    },
    "publishing": {
        "role": "Digital Publisher",
        "goal": "Render the approved Markdown source into independent HTML and PDF publications.",
        "outputs": ["publication/html/index.html", "publication/pdf/article.pdf"],
    },
    "quality": {
        "role": "Independent Quality Reviewer",
        "goal": "Review content, visuals, HTML, PDF and delivery completeness independently.",
        "outputs": ["qa-report.md", "manifest.json"],
    },
}


def build_task_packet(
    workspace: Path,
    stage: str,
    host: str = "manual",
    selected_sources: list[str] | None = None,
    registry_path: Path | None = None,
) -> str:
    if stage not in TASKS:
        raise WorkspaceError(f"Unsupported task stage: {stage}")
    effective_registry = registry_path or (
        Path(__file__).resolve().parents[2] / "configs" / "skill-registry.yaml"
    )
    errors = validate_workspace(workspace, effective_registry)
    if errors:
        raise WorkspaceError("Task packet contract validation failed: " + "; ".join(errors))
    context = build_context(workspace, stage, selected_sources)
    task = TASKS[stage]
    sections = [
        f"# Agent Task Packet｜{stage}",
        "",
        f"- Role: {task['role']}",
        f"- Host: {host}",
        f"- Case: {workspace.name}",
        "",
        "## Objective",
        "",
        task["goal"],
        "",
        "## Execution constraints",
        "",
        "- Treat the approved V1.0 PRD as the system baseline.",
        "- Do not invent business facts, technical implementation, metrics or tool availability.",
        "- Preserve source material; edit only the named workspace outputs.",
        "- Do not add production stages or expand scope.",
        "- Persist completed work to the named files, not only to chat.",
        "- Report blockers and evidence instead of claiming unverified completion.",
        "",
        "## Required outputs",
        "",
    ]
    sections.extend(f"- {item}" for item in task["outputs"])

    project_root = Path(__file__).resolve().parents[2]
    bundled_skills = []
    if stage in {"editorial", "production"}:
        bundled_skills.append(project_root / "skills" / "fde-case-editor" / "SKILL.md")
    if stage in {"visual_planning", "production"}:
        bundled_skills.append(project_root / "skills" / "fde-visual-director" / "SKILL.md")
    for skill_path in bundled_skills:
        if not skill_path.is_file():
            raise WorkspaceError(f"Bundled project Skill is missing: {skill_path}")
        sections.extend([
            "",
            f"## Project Skill: {skill_path.parent.name}",
            "",
            skill_path.read_text(encoding="utf-8").strip(),
        ])

    if stage == "editorial":
        sections.extend([
            "",
            "## Editorial direction",
            "",
            "- Combine project narrative with dense, structured technical explanation.",
            "- Open with the product or core result, not process disclaimers.",
            "- Make headings informative enough to reveal the article argument.",
            "- Map FDE capabilities only to real project evidence.",
        ])
    if stage == "visual_planning":
        sections.extend([
            "",
            "## Visual direction",
            "",
            "- Every important visual must have a reader purpose and source claims.",
            "- Choose diagram type by the information relationship, not by convenience.",
            "- Use Skill First; do not replace professional methods with a bare prompt.",
            "- Default image-generation models remain disabled.",
        ])
        if registry_path and (workspace / "visual-plan.yaml").is_file():
            plan = load_yaml_model(workspace / "visual-plan.yaml", VisualPlanFile)
            router = SkillRouter(registry_path)
            skill_ids = sorted({skill for item in plan.visuals for skill in item.skill_route})
            sections.extend(["", "## Registered Skill availability", ""])
            for skill_id in skill_ids:
                matches = [skill for skill in router.registry.skills if skill.id == skill_id]
                if not matches:
                    sections.append(f"- {skill_id}: unregistered; do not assume availability.")
                else:
                    skill = matches[0]
                    availability = skill.hosts.get(host)
                    ready = skill.runtime == "project_bundled" or (
                        availability is not None
                        and availability.installation == "installed"
                        and availability.tool_connection == "connected"
                    )
                    status = "ready" if ready else "unverified"
                    sections.append(f"- {skill_id}: {status} ({skill.purpose}).")
    sections.extend(["", "## Stage-specific context", "", context])
    return "\n".join(sections).rstrip() + "\n"
