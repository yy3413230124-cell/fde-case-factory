#!/usr/bin/env bash
# Codex Cloud Install script; run from the repository checkout.
set -Eeuo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$root"
venv="${FDE_CLOUD_VENV:-$HOME/.cache/fde-case-factory-cloud/venv}"
py="${FDE_PYTHON:-python3.12}"
"$py" -c 'import sys; assert sys.version_info >= (3,12), sys.version'
command -v node >/dev/null && command -v npm >/dev/null
node -e 'if (process.versions.node.split(".")[0]!=="24") throw Error("Select Node 24 in Codex Cloud before installation")'
"$py" -m venv "$venv"
"$venv/bin/python" -m pip install --disable-pip-version-check -e '.[dev,qa]'
if [[ "${FDE_INSTALL_OS_DEPS:-0}" == 1 ]]; then
  "$venv/bin/python" -m playwright install --with-deps chromium
else
  "$venv/bin/python" -m playwright install chromium
fi
printf '\nDependencies installed. Run bash scripts/cloud/smoke.sh before publishing.\n'
