# Agent Operating Contract

This file is the entry contract for Codex, Claude Code, ChatGPT and any external Agent working in this repository.

## Before every task

1. Read `README.md` and `docs/PROJECT-STATUS.md` first; then read relevant files under `docs/audit/`.
2. Read `docs/product/FDE_CASE_FACTORY_PRD_V1.0.md` as the authoritative product and implementation baseline. Do not replace it with legacy Harness specifications.
3. Check the current GitHub branch, commit, issue and task state before editing. For M5, read Issue #25 and `docs/handoff/CODEX-FRESH-M5-REBUILD.md`.
4. State which source files and evidence support the work.

## Repository boundaries

- This repository is the only writable source of truth for FDE Case Factory V1.0.
- Historical repositories are read-only. Never push, edit, merge or rewrite them.
- Do not migrate an asset unless its source repository/library, branch or version, commit where applicable, original path, Git blob SHA where applicable, SHA-256, license and migration status are recorded.
- Keep original assets unchanged. Any adaptation is a new file with a traceable source reference.

## M5 clean-room production boundary

- The previously produced historical case articles, product UIs, prototypes, code, CSS, diagrams, illustrations, screenshots, HTML and PDFs were rejected by the user as deliverables. They are not starting points, templates or reusable content for the new M5 works.
- Original case input packages are read-only and may be inspected only to extract and verify business requirements, constraints, technical facts and data definitions. Do not copy or adapt their old outputs.
- Rebuild each M5 case in a new workspace. New product implementations, articles, visual source files, browser screenshots, HTML and PDFs must be created and verified in this production run.
- The Factory system implementation on the approved M4 baseline remains the production tool; this does not authorize reuse of rejected historical case deliverables.
- Previous case test results, reviews, scores and PASS labels are not evidence for the new M5 version.

## Evidence and acceptance

- Distinguish `candidate`, `automated_pass`, `independently_reviewed`, and `human_accepted`.
- A test passing is not visual acceptance; a visual score is not a release decision; a previous version's acceptance cannot be inherited by a new version.
- Never claim a command, test, browser run, migration or GitHub operation succeeded unless its result was observed.
- Preserve failed runs, rejected candidates and negative findings as auditable evidence.

## Design constraints

- The production workflow has exactly six stages as defined in `docs/product/FDE_CASE_FACTORY_PRD_V1.0.md`. Do not copy the legacy S0-S11 workflow.
- Do not copy the legacy Repository-Native architecture, 20-task DAG, G0-G10 gates, 2+N portfolio topology or AgentTeams integration as V1.0 defaults without an explicit decision in the approved baseline.
- Local-first, file-driven Workspace and CLI contracts must remain recoverable and inspectable.
- External Agents must use documented file/CLI contracts; do not couple the core system to one vendor or one orchestration product.
- Skills are registered, versioned capabilities. Do not auto-load every historical Skill into every task.

## Article and visual rules

- A case article tells the story of a real engineering delivery: the problem, the decisions, what was built, what failed, how it was verified and what changed.
- Explain technical decisions where they help the reader; do not turn the article into a file-by-file source-code report.
- Product interfaces must come from running source code and real browser capture. Generated or hand-assembled UI images are not product evidence.
- Keep provenance, licenses and audit metadata in internal records rather than overlaying them on reader-facing figures.
- Do not impose a fixed 3:4 layout on all visuals. Choose responsive composition based on content and device.
- Visual iteration is expected: create a first version, inspect it, identify concrete defects, then revise or redesign.

## Change control

- Every architecture or contract change requires an ADR with context, decision, consequences and migration impact.
- Do not add a new rule to compensate for a defect before identifying the root cause and checking whether an existing rule or contract is wrong.
- Keep this file short. Detailed capabilities belong in versioned Skills; data contracts belong in Schemas; workflow rules belong in the approved design baseline.
