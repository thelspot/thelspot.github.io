# ResolveDesk Product Analytics

## Problem
Support leads need to understand service-level performance and missing data without overstating results.
## Solution
Create 240 reproducible fictional tickets with priority, channel, status and first-response timestamps in minutes. Apply priority-specific thresholds and report invalid/missing coverage.
## Findings (synthetic only)
222 of 240 tickets had a first-response value; 18 had missing values. 127 of 222 timed responses met their SLA (57.2%). Median first-response time was 394.5 minutes across timed tickets. Priority results are available in the summary.
## Recommendation
Investigate groups with low compliance and validate missing response timestamps before drawing operational conclusions. Do not treat simulated metrics as real company outcomes.

## Executed spreadsheet dashboard

[Download the interactive XLSX](ResolveDesk_SLA_Dashboard.xlsx) · [Dashboard preview](Dashboard.png)

The workbook contains a 240-row source register with formula-driven SLA classification, channel filtering, a native spreadsheet chart, editable pilot targets, and a dashboard.

| Metric | Verified synthetic baseline |
| --- | --- |
| Timed coverage | 222/240 = 92.5% |
| SLA met | 127/222 = 57.2% |
| Breached | 95 |
| Missing | 18 |
| Median first response | 394.5 minutes |
| Urgent SLA | 18/26 = 69.2%; below 90% draft target |
| Open-ticket assignment | 82/113 = 72.6%; below 95% draft target |

The workbook calculation engine was checked against independent calculations, including the Chat filter (73 source records) and an exact-zero duration boundary. The default view was restored to All. No native Google Sheets or Excel desktop session was executed; the XLSX is an importable spreadsheet artifact and not a claim of production dashboard usage.
