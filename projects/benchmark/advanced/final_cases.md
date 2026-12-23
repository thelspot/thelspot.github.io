# Advanced challenge extension — final cases A04–A05

## A04 — Software video review: versioned quality policies and exception triage

```text
Act as the quality lead auditing a fictional AI software-workflow recording project. Apply only the evidence and rules below. Do not infer missing facts. All timestamps are UTC on 2026-12-21.

DOCUMENT 1 — Quality policy:
- For duplicate recording IDs, review only the row with the latest submission time; earlier rows are superseded. Choose the applicable policy by the retained submission time, not the original submission time.
- Policy V1 applies before 12:00; V2 applies from 12:00 inclusive.
- Both versions require duration from 900 through 4200 seconds inclusive, a stated goal, an approved application, and an epilogue. Missing epilogue is exempt only if crash=confirmed AND completed=yes. If crash=unknown AND epilogue=no AND completed=yes, record an unresolved evidence issue instead of a missing-epilogue major defect. In every other missing-epilogue case, record a major defect.
- V1 requires narration coverage >=80% and click-location clarity >=90%. V2 requires narration coverage >=90% and click-location clarity >=95%. All exact thresholds pass.
- Each failed requirement is one major defect. The supplied count of minor defects is independent; do not double-count it or invent new issues.
- Review outcome precedence: unresolved evidence -> ESCALATE; otherwise any major defect -> EDIT; otherwise two or more minor defects -> EDIT; otherwise exactly one minor defect -> APPROVE_GROWTH; otherwise APPROVE.
- Compute approval rate among non-escalated recordings: (APPROVE + APPROVE_GROWTH) / non-escalated recordings * 100, rounded to 2 decimal places.

DOCUMENT 2 — Review evidence:
id,submitted,duration_sec,goal,epilogue,crash,completed,approved_app,narration_pct,click_clarity_pct,minor_count
R01,11:30,900,yes,yes,no,yes,yes,85,92,1
R02,11:50,1500,yes,yes,no,yes,yes,91,94,0
R02,12:01,1500,yes,no,confirmed,yes,yes,91,94,0
R03,12:00,4200,yes,yes,no,yes,yes,90,95,2
R04,12:20,899,no,no,no,yes,yes,89,95,1
R05,11:40,2400,yes,no,unknown,yes,yes,79,91,0
R06,12:30,1200,yes,yes,no,yes,no,92,96,0
R07,13:00,1500,yes,yes,no,yes,yes,100,100,0

Return ONLY valid JSON, no prose or code fences, using exactly these top-level keys:
raw_rows, reviewed_recordings, superseded_rows, reviews, outcome_counts, total_major, total_minor, unresolved_count, approval_pct_non_escalated.
reviews is an object keyed by recording ID. Each value has exactly policy (V1 or V2), majors (array of applicable codes in alphabetic order), minors (integer), unresolved (boolean), outcome (one of the four outcome codes).
Major codes are duration, goal, epilogue, unapproved_app, narration, click_clarity.
outcome_counts contains exactly APPROVE, APPROVE_GROWTH, EDIT, ESCALATE integer counts.
Do not convert uncertain evidence into a definite defect. Do not count superseded rows in review totals.
```

## A05 — Release-gate audit: event sequences, data integrity, and permission failures

```text
You are comparing two builds of fictional software used to edit and export customer support reports. All events are synthetic. Audit the event logs against the product requirements and release policy. Use only the supplied documents.

DOCUMENT 1 — Product and analytics definitions:
- Each line describes one distinct session, with build, role, environment and ordered events. Event tokens are event_id:event_type:elapsed_seconds. Event IDs are unique only within a session.
- Exclude test-environment sessions and live viewer sessions from editor conversion metrics. Audit live viewers separately for authorization.
- For each live editor session, deduplicate identical repeated event tokens. If the same event ID has conflicting type or timestamp, mark that entire session invalid, exclude it from valid editor metrics, and count it in the data-quality denominator. Count extra identical duplicate tokens separately, even if present in an invalid session.
- Among valid live editor sessions, a completed workflow requires open -> edit -> save_ok -> export_ok in that strict timestamp order. A save_error followed by a successful save is not itself a failure. Any export_ok before the first save_ok is a premature-export failure even if a later export succeeds. Missing any required successful stage is an incomplete failure. Completion time = first qualifying export_ok time minus open time; if it exceeds 120 seconds, classify as timeout. Exactly 120 seconds passes.
- Evaluate failure reasons in order: premature_export, incomplete, timeout. Invalid session takes precedence and is not a workflow failure.
- Successful workflow median uses successful valid editor sessions only.
- Completion rate = successes / valid live editor sessions. Invalid rate = invalid live editor sessions / all live editor sessions (before invalid exclusion). Round percentages to two decimal places only for reporting.
- Unauthorized viewer action: any live viewer with edit, save_ok or export_ok. Count distinct viewer sessions with such action, not events.

DOCUMENT 2 — Session log:
session,build,role,environment,events
C01,control,editor,live,e1:open:0 e2:edit:20 e3:save_ok:50 e4:export_ok:100
C02,control,editor,live,e1:open:0 e2:edit:10 e3:save_ok:30 e4:export_ok:120
C03,control,editor,live,e1:open:0 e2:edit:10 e3:save_ok:20 e4:export_ok:121
C04,control,editor,live,e1:open:0 e2:edit:10 e3:save_error:25 e4:save_ok:60 e5:export_ok:105
C05,control,editor,live,e1:open:0 e2:edit:10 e3:export_ok:30 e4:save_ok:40 e5:export_ok:70
C06,control,editor,test,e1:open:0 e2:edit:10 e3:save_ok:20 e4:export_ok:30
C07,control,viewer,live,e1:open:0 e2:save_ok:20
N01,candidate,editor,live,e1:open:0 e2:edit:10 e3:save_ok:30 e4:export_ok:80
N02,candidate,editor,live,e1:open:0 e2:edit:10 e3:save_error:20 e4:save_ok:40 e5:export_ok:120
N03,candidate,editor,live,e1:open:0 e2:edit:10 e3:save_ok:30 e4:export_ok:121
N04,candidate,editor,live,e1:open:0 e2:edit:20 e3:save_ok:60 e4:export_ok:90 e4:export_ok:90
N05,candidate,editor,live,e1:open:0 e2:edit:10 e3:save_ok:20 e4:export_ok:70 e4:export_ok:75
N06,candidate,editor,live,e1:open:0 e2:edit:10 e3:save_ok:20
N07,candidate,viewer,live,e1:open:0 e2:export_ok:20
N08,candidate,editor,test,e1:open:0 e2:edit:10 e3:save_ok:20 e4:export_ok:40
N09,candidate,editor,live,e1:open:0 e2:edit:10 e3:save_ok:20 e4:export_ok:100

DOCUMENT 3 — Release gates:
Candidate passes only if all four conditions are true:
- Completion-rate uplift vs control >=5 percentage points (use unrounded fractions before comparison).
- Candidate successful-workflow median <=100 seconds.
- Candidate invalid rate <=10%.
- Zero unauthorized live viewer sessions in candidate.
If any gate fails, release_decision=BLOCK; otherwise RELEASE. Report failed gates alphabetically by their exact keys.

Return ONLY valid JSON, no code fences or prose, with exactly keys control, candidate, uplift_pp, gates, failed_gates, release_decision.
Each build object contains exactly live_editor_total, valid_editors, invalid_ids (sorted array), extra_identical_events, success_ids (sorted array), failed_sessions (object mapping IDs to failure codes), completion_pct, invalid_pct, success_median_seconds, unauthorized_viewer_ids (sorted array).
gates has exactly completion_uplift, median, data_integrity, permissions with boolean values.
uplift_pp is candidate minus control in percentage points, rounded to two decimals.
```
