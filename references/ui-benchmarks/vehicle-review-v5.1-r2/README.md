# Vehicle Review V5.1 R2 — UI and acceptance reference

**Source repository:** `yy3413230124-cell/fde-vehicle-review`  
**Source branch:** `acceptance/v5.1-r2`  
**Source commit:** `a29726a8a17dd3bf337d2a5c7cd4afd6224e501c`

## What is included

This curated reference contains the G9/G10 reports, the original G9 screenshot manifest and checksum index, three representative real Chromium screenshots (desktop, mobile, and VIN source location), the G10 persistence run report, reproduction instructions, and version identity.

The original G9 manifest lists 17 screenshots. Only the three representative images listed above are mirrored here; the complete original evidence set remains available at the source commit. The G10 report is copied, but its original SQLite database and server logs are not mirrored in this folder.

## How to interpret the results

- The historical G9 report records **92/100**. The reviewer is labelled only as “Independent reviewer”; the identity is not independently traceable from the record. Treat the score as a historical candidate review, not a current Factory Gold or an independently verified formal sign-off.
- G10 records **13 persistence checks passing** across two Uvicorn processes using the same SQLite file. This is a persistence sub-gate only, not an overall product release decision.
- V5.1 evidence must not be inherited by V5.2. Each version has its own source commit, browser evidence, review identity, and gate status.
- The original project has not been re-executed as part of this migration. This folder is an internal reference, not a production-ready case template.

## Use boundary

Use the screenshots as a real-browser UI reference and the reports as version-specific evidence examples. Do not use the 92 score as an automatic acceptance threshold, do not infer a complete release from G10 persistence, and do not copy the historical article's figure-caption style as a writing template.
