# ResolveDesk — Advanced Postman API acceptance and regression testing

**Status: PASS, 28 requests / 56 assertions / 0 failures.** Run 23 December 2026 with Newman 6.2.3 (Postman's collection CLI), against the existing local synthetic ResolveDesk Python/SQLite lab. No cloud or production deployment. The original 14-request collection separately passed 18 assertions before this expanded run; do not add the totals because the advanced collection reuses earlier cases.

## Scope and evidence
The original collection was extended with authorization failures, negative inputs, idempotent response timestamps, terminal-state immutability, customer scope, warning eligibility, report denominator reconciliation, and data minimization. Requests use fixed fictional identities; no actual credentials or customer data are in these artifacts. The same API implementation was retained from the prior 18/18 Python technical checks.

| Area | Verified result |
|---|---|
| Core workflow | Create, urgent precedence, triage, assignment, response and resolution |
| Access control | Missing/invalid credentials 401; viewer/nonowner writes and cross-customer read 403; customer list scoped |
| Invalid inputs | Missing body, array assignee, nonboolean flags, empty resolution rejected |
| State integrity | Assignment before triage blocked; prohibited mutations do not change state; resolved state cannot be overwritten |
| Idempotence | Repeated first response retains original timestamp; SQLite audit contains exactly one first_response event |
| Metrics | Two urgent tickets; one valid timed, one missing; 50% timed coverage, 100% compliance among timed, one unassigned urgent |
| Privacy | Aggregate report contains approved fields only; viewer blocked from detailed and aggregate reports |

## Reproduce from the parent lab directory
1. Install Node and Newman 6.2.3: `npm install -g newman@6.2.3`.
2. Start a fresh local database: `python app.py --db fresh-demo.sqlite --port 8765`. Do not reuse a populated database.
3. In a second terminal, `newman run postman/resolvedesk-advanced.postman_collection.json --reporters cli,json,junit --reporter-json-export run.json --reporter-junit-export run.xml`.
4. Alternatively import the collection into the desktop Postman application on the same machine; run in sequence. The initial request captures a dynamic ticket ID and later requests use it. No desktop GUI run was performed in this portfolio exercise.
5. Review the actual [CLI transcript](advanced-run.txt), [machine-readable report](advanced-run.json), [JUnit](advanced-run.xml), [request results](request-results.csv) and [SQLite readback](sqlite-readback.json).

## Role and limitations
Technical collection creation, CLI execution and database readback are assistant-supported portfolio demonstrations, not evidence that the candidate independently operated the desktop UI. No external service load, real credential security, production rollout, or stakeholder acceptance claimed. The local lab's conditional production hold remains. The runtime durations are local observations, not performance SLA evidence.
