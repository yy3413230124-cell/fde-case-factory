"""Host-aware skill routing. Unknown host availability is never treated as ready."""

from __future__ import annotations

from pathlib import Path

from fdecase.models import SkillRegistryFile, load_yaml_model


class SkillRouter:
    def __init__(self, registry_path: Path):
        self.registry = load_yaml_model(registry_path, SkillRegistryFile)

    def route(self, task_type: str, host: str) -> list[dict]:
        matches = []
        by_id = {skill.id: skill for skill in self.registry.skills}

        def availability_status(skill_id: str, trail: set[str] | None = None) -> tuple[str, str]:
            skill = by_id.get(skill_id)
            if skill is None:
                return "unverified", f"Prerequisite Skill is not registered: {skill_id}."
            if skill.runtime == "project_bundled":
                return "ready", "Bundled in the FDE Case Factory repository."
            availability = skill.hosts.get(host)
            if availability is None:
                return "unverified", f"No availability record for host '{host}'."
            if availability.installation != "installed":
                return "unverified", f"Installation status: {availability.installation}."
            if availability.tool_connection != "connected":
                return "unverified", f"Tool connection status: {availability.tool_connection}."
            visited = set() if trail is None else set(trail)
            if skill_id in visited:
                return "unverified", f"Circular Skill prerequisite detected: {skill_id}."
            visited.add(skill_id)
            for prerequisite in skill.prerequisites:
                status, reason = availability_status(prerequisite, visited)
                if status != "ready":
                    return "unverified", f"Prerequisite {prerequisite} is not ready: {reason}"
            return "ready", "Skill, prerequisites and tool connection are confirmed for this host."

        for skill in self.registry.skills:
            if task_type not in skill.task_types:
                continue
            status, reason = availability_status(skill.id)
            matches.append({
                "id": skill.id,
                "purpose": skill.purpose,
                "runtime": skill.runtime,
                "status": status,
                "reason": reason,
                "prerequisites": skill.prerequisites,
                "outputs": skill.outputs,
            })
        return matches
