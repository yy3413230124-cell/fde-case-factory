"""Build-wheel smoke test for installed runtime resources."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

REQUIRED = {
    "fdecase/templates/html/article.html.j2",
    "fdecase/templates/html/style.css",
    "fdecase/templates/html/print.css",
    "fdecase/templates/article/editorial-plan.md",
    "fdecase/resources/configs/skill-registry.yaml",
    "fdecase/resources/skills/fde-case-editor/SKILL.md",
    "fdecase/resources/skills/fde-visual-director/SKILL.md",
    "fdecase/resources/schemas/case.schema.json",
}

SMOKE_CODE = """
from pathlib import Path
import os
import tempfile

import fdecase
from fdecase.cli import _registry_default
from fdecase.publishing.renderer import HTML_TEMPLATE_DIR, render_html
from fdecase.task_packets import build_task_packet
from fdecase.workspace import create_workspace

wheel_target = Path(os.environ["FDECASE_WHEEL_TARGET"]).resolve()
assert Path(fdecase.__file__).resolve().is_relative_to(wheel_target), fdecase.__file__
assert HTML_TEMPLATE_DIR.is_dir(), HTML_TEMPLATE_DIR
assert HTML_TEMPLATE_DIR.resolve().is_relative_to(wheel_target), HTML_TEMPLATE_DIR
assert _registry_default().is_file(), _registry_default()
assert _registry_default().resolve().is_relative_to(wheel_target), _registry_default()
root = Path(tempfile.mkdtemp()) / "wheel-case"
create_workspace(root, "wheel-case", "Wheel Case", "technical")
assert "文章定位" in (root / "editorial-plan.md").read_text(encoding="utf-8")
packet = build_task_packet(root, "editorial")
assert "FDE Case Editor" in packet
html = render_html(root)
assert html.is_file()
print("Installed wheel runtime resources: PASS")
"""


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python scripts/validate_wheel.py DIST_DIRECTORY")
    dist = Path(sys.argv[1]).resolve()
    wheels = sorted(dist.glob("*.whl"))
    if len(wheels) != 1:
        raise SystemExit(f"Expected exactly one wheel in {dist}, found {len(wheels)}")
    wheel = wheels[0]

    with zipfile.ZipFile(wheel) as archive:
        names = set(archive.namelist())
    missing = REQUIRED - names
    if missing:
        raise SystemExit(f"Wheel is missing runtime resources: {sorted(missing)}")

    with tempfile.TemporaryDirectory(prefix="fdecase-wheel-smoke-") as temporary:
        root = Path(temporary)
        target = root / "site"
        workdir = root / "work"
        workdir.mkdir()
        subprocess.run(
            [
                sys.executable,
                "-m",
                "pip",
                "install",
                "--no-deps",
                "--target",
                str(target),
                str(wheel),
            ],
            check=True,
        )
        environment = os.environ.copy()
        environment["PYTHONPATH"] = str(target)
        environment["FDECASE_WHEEL_TARGET"] = str(target)
        subprocess.run(
            [sys.executable, "-c", SMOKE_CODE],
            cwd=workdir,
            env=environment,
            check=True,
        )
    print("Wheel resource manifest: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
