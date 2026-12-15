"""Host-aware skill routing. Unknown host availability is never treated as ready."""

from __future__ import annotations

from pathlib import Path

from fdecase.models import SkillRegistryFile, load_yaml_model


class SkillRouter:
    def __init__(self, registry_path: Path):
        self.registry = load_yaml_model(registry_path, SkillRegistryFile)

    def route(self, task_type: str, host: str) -> list[dict]:
        matches = []
        for skill in self.registry.skills:
            if task_type not in skill.task_types:
                continue
            if skill.runtime == "project_bundled":
                status = "ready"
                reason = "Bundled in the FDE Case Factory repository."
            else:
                availability = skill.hosts.get(host)
                if availability is None:
                    status = "unverified"
                    reason = f"No availability record for host '{host}'."
                elif availability.installation != "installed":
                    status = "unverified"
                    reason = f"Installation status: {availability.installation}."
                elif availability.tool_connection != "connected":
                    status = "unverified"
                    reason = f"Tool connection status: {availability.tool_connection}."
                else:
                    status = "ready"
                    reason = "Skill and required tool connection are confirmed for this host."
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
