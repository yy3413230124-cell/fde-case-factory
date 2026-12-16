#!/usr/bin/env bash
# Non-mutating against the checkout, historical cases, credentials, and GitHub.
set -uo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$root" || exit 1
py="${FDE_CLOUD_VENV:-$HOME/.cache/fde-case-factory-cloud/venv}/bin/python"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
failed=0
check() { local label="$1"; shift; if "$@"; then printf 'PASS %s\n' "$label"; else printf 'FAIL %s\n' "$label"; failed=1; fi; }
test_npm() {
  mkdir "$tmp/npm" && cd "$tmp/npm" || return 1
  printf '%s\n' '{"name":"fde-cloud-smoke","version":"1.0.0","private":true,"dependencies":{"is-number":"7.0.0"}}' > package.json
  npm --version && npm install --package-lock-only --ignore-scripts --no-audit --no-fund && npm ci --ignore-scripts --no-audit --no-fund && node -e 'if(!require("is-number")(42))process.exit(1)'
  local rc=$?; cd "$root"; return "$rc"
}
check 'Python >=3.12' "$py" -c 'import sys; print(sys.version); assert sys.version_info >= (3,12)'
check 'Node 24' node -e 'console.log(process.version); if(process.versions.node.split(".")[0]!=="24")process.exit(1)'
check 'Chinese publication fonts' bash -c 'fc-list :lang=zh | grep -q . '
check 'npm installation with lockfile' test_npm
check 'Chromium interaction, SVG/PNG, Factory HTML/PDF' "$py" scripts/cloud/smoke.py "$tmp"
check 'Factory tests' "$py" -m pytest -q
check 'Ruff' "$py" -m ruff check src tests
check 'Git checkout' git rev-parse --verify HEAD
echo 'GitHub private read, actual branch push and Draft PR: verify separately using the Codex Cloud user connection.'
exit "$failed"
