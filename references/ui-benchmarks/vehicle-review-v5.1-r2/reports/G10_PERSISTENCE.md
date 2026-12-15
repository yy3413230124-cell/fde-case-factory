# V5.1 R2 G10 — SQLite 跨进程持久化验收报告

<badge>PASS</badge>

**验收范围：** G10 SQLite persistence subgate  
**执行日期：** 2026-12-11（UTC）  
**执行环境：** GitHub Actions hosted Linux runner，Python 3.12  
**结论：** PASS。两次独立 Uvicorn 进程使用同一个 SQLite 文件，完整业务状态与五条审计记录跨进程重启保留，重启前后数据库 SHA-256 完全一致。

> 本报告签收的是 SQLite 跨进程持久化专项，不等于整个车辆审核产品已正式发布。FDE 教学文章、最终交付包和剩余独立签收仍需完成。

## 1. 版本绑定

- Product source directory: `versions/v5.1-r2-g9/`
- Source commit: `2d869ced99608ef3374272002c822e2708d47b80`
- Expected and actual source fingerprint: `2c655b98209055d5d2c026f326ef4068c98f4ae279e9d47f92a4d49f06ca3ce9`
- G7 evidence: `evidence/v5.1-r2-g9/direct-chromium/manifest.json`
- G9 decision: `docs/acceptance/V5.1_R2_G9_FINAL.md`

## 2. Execution record

- GitHub Actions workflow: `Vehicle G10 SQLite persistence`
- Run ID: `48776689524` (run number 4)
- Job ID: `149954275844`
- Workflow conclusion: `success`
- Evidence commit: `65ba5c2440a4cd17c3d41187a8ec3bcc4bed619b`
- [Workflow run](https://github.com/yy3413230124-cell/fde-vehicle-review/actions/runs/48776689524)

Python compilation, browser JavaScript syntax validation and the G9 regression-test step completed successfully before the G10 runner.

## 3. Two-process restart evidence

| Item | Process A | Process B |
|---|---:|---:|
| PID | 2291 | 2293 |
| Local port | 49477 | 46135 |
| Database path | `evidence/v5.1-r2-g10/gha-48776689524-1/vehicle_review.sqlite3` | Same exact path |
| Health | `ok / sqlite` | `ok / sqlite` |
| Stop signal | SIGTERM | SIGTERM |
| Process return code | -15 | -15 |
| Application shutdown log | `Application shutdown complete` | `Application shutdown complete` |

The negative process return code is retained rather than hidden: the runner sent SIGTERM and Uvicorn's logs confirm that application shutdown completed. Process A was fully stopped before process B was started. The process IDs are distinct.

## 4. State before and after restart

| Check | Before restart | After restart |
|---|---|---|
| Case ID | `REG-2026-1209-0842` | Same |
| Status | `approved` | `approved` |
| Vehicle VIN | `LVRH6P9Y6R0008421` | Same |
| Certificate VIN | `LVRH6P9Y6R0008421` | Same |
| Case row count | 1 | 1 |
| Audit event count | 5 | 5 |
| SQLite `integrity_check` | `ok` | `ok` |

Audit events remained exactly:

1. `intake` — 受理系统
2. `return` — 审核专员
3. `resubmit` — 申请人
4. `recheck` — 审核专员
5. `approve` — 审核专员

No sixth initialization/intake event was added. API results matched read-only SQLite queries before and after restart. The complete logical case and event snapshots were identical.

## 5. Database integrity

| Measurement | Value |
|---|---|
| SHA-256 before restart | `d7851e08991c53f32fa86fcf58b18466a1eb25121112b06d7e6bb6d5688b052b` |
| SHA-256 after restart | `d7851e08991c53f32fa86fcf58b18466a1eb25121112b06d7e6bb6d5688b052b` |
| Hash equality | PASS |

The database file is preserved in the repository, not only referenced by a report.

## 6. Automated checks

All 13 checks in `run-report.json` are true:

- G9 source fingerprint matches.
- Process A started and stopped.
- API and SQLite agree before restart.
- Process B restarted and stopped.
- Same SQLite path reused.
- Distinct process IDs.
- Approved case persisted.
- Both VIN values persisted.
- Exactly five audit events persisted.
- No duplicate intake event.
- SQLite integrity checks pass before and after.
- API matches SQLite after restart.
- Logical state is unchanged across restart.

## 7. Evidence files and hashes

Directory: `evidence/v5.1-r2-g10/gha-48776689524-1/`

| File | SHA-256 |
|---|---|
| `vehicle_review.sqlite3` | `d7851e08991c53f32fa86fcf58b18466a1eb25121112b06d7e6bb6d5688b052b` |
| `server-before-restart.log` | `cf7fce2f009c309c761596bb75b4cf9cd0d0936b25debb50c0b7e1696d4f9977` |
| `server-after-restart.log` | `e586eb8f712768fcaaffaafbe2f176f4ae480b0efcb82518c3cea6f83fbb6598` |
| `run-report.json` | `3a6b6e988a176d5fab15a2db70b974333e768e5eaaf4089f073cb9ecdb18e6cb` |

The `SHA256SUMS` file is stored alongside these assets.

## 8. Scope and limitations

This test proves that the implemented FastAPI application, in the tested Linux environment, retained the approved case and audit history across a full service-process stop and restart using the same local SQLite file.

It does not prove production deployment, power-loss durability, multi-host coordination, backup/restore, external registry integration or measured business outcomes. These claims must not be added to the article.

## 9. Final decision

**G10 SQLite restart-persistence subgate: PASS.**

Formal product release remains **NOT ISSUED** until the primary FDE article, article/supporting-asset review, delivery manifest compatibility and remaining sign-offs are complete.
