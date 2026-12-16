# fde-case-factory-cloud

Run from the repository checkout. This environment has no daemon or service to keep running.

1. Read `docs/PROJECT-STATUS.md`, `AGENTS.md`, `README.md`, and the V1.0 PRD. Check open issues, PRs, and the intended branch.
2. Select Python 3.12 and Node 24. During setup run `bash scripts/cloud/install.sh` once. On Linux if Chromium reports missing system libraries, rerun setup with `FDE_INSTALL_OS_DEPS=1` only if the host grants OS package installation. Verify a Traditional or Simplified Chinese font is installed (`fc-list :lang=zh`); for a Linux image without one, provision Noto CJK fonts using the host's approved package manager.
3. Run `bash scripts/cloud/smoke.sh`. It needs package-registry access for its npm test, uses a disposable workspace, and never reads old case products. The smoke includes a real Chromium click, fresh SVG/PNG and a Chinese HTML-to-PDF round trip. Root has no JavaScript manifest; in a case with a reviewed committed lockfile, run `npm ci` only in that case.
4. Use the platform's GitHub connection. In this exact Codex Cloud environment test an authorized private repository read, then a harmless non-main branch commit and Draft PR for this repository. Do not put credentials into scripts, files, terminal output, or PR descriptions. A workspace's connection results do not transfer to a different workspace.
5. Keep access private. Use package-manager allowlisting and add the browser install hosts actually reported by Playwright if required; avoid enabling general internet access. If reproducible across new tasks, publish under `fde-case-factory-cloud`. Record the run and keep the PR a draft; do not merge or modify history or the product baseline.

The install script expects Python and Node already selected in the image. `FDE_PYTHON` can select a Python 3.12 executable; `FDE_CLOUD_VENV` sets the virtualenv directory. Configure the same environment variables for install and smoke, including `PLAYWRIGHT_BROWSERS_PATH` if set.
