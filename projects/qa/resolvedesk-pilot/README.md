# ResolveDesk v2.0 — Executable API quality lab

An original local-only demonstration product, built to test the selected pilot requirements in the [PRD](../../product/pilot-prd-addendum.md) and [UAT plan](../../business/pilot-uat-plan.md). All data and accounts are synthetic. This is not a production service, customer launch, or claim of independent stakeholder sign-off.

## Observed evidence — 22 Dec 2026

- 17 initial automated HTTP/database integration checks passed.
- One added malformed-input regression (R06) exposed a real defect (DEF-01): an array instead of a string caused a server-side TypeError and client disconnection.
- Input type validation was corrected; **18/18 final automated test methods passed** (including R06 and the 12 UAT-linked technical checks). See [initial run](initial-test-log.txt), [redacted failing run](defect-reproduction-redacted.txt), and [final run](final-test-log.txt).
- Recovery was executed against temporary SQLite databases, including exact row comparison of tickets and audit events, database integrity check, and a negative authorization request after restoration.
- [Independent baseline check](baseline-results.json) confirmed 240 unique tickets, 127/222 met (57.21%), 92.5% timed coverage, median 394.5 minutes. Separate synthetic slices: urgent 18/26 (69.23%); assignment 82/113 (72.57%). Open means Open/In progress in the source; resolved and closed are excluded. These are baseline figures, not product improvements.
- A Postman-format [collection](resolvedesk.postman_collection.json) is provided for manual reproduction. It has 14 request steps and is JSON-valid; the original was subsequently executed using Newman (Postman CLI): 14 requests and 18 assertions passed. The expanded collection passed 28 requests and 56 assertions; see [actual advanced run](postman/README.md). Desktop Postman GUI was not used.

## Run from a checkout

Python 3.10+ (stdlib only; tested with 3.12):

```sh
cd qa/resolvedesk-pilot
python test_api.py
python baseline-check.py
python app.py --db demo.sqlite --port 8765
```

The server binds to loopback only. Import the collection into Postman on the same computer and run sequentially against a fresh database. Demo credentials are hardcoded fictional tokens, not secure authentication. Do not deploy this API publicly or use real data. Automated fixtures use an injected clock; manual requests use current UTC. No external dependencies.

## Acceptance traceability

| Test | Requirement | Expected and observed technical result | Status |
|---|---|---|---|
| U01 | P01/BR-01 | Distinct IDs and timestamp; invalid required fields rejected; persisted rows=2 | PASS |
| U02 | P02/BR-02 | Urgent overrides billing; audit records actor, high-to-urgent and timestamp | PASS |
| U03 | P03/BR-03 | Unassigned urgent visible until assignment; unauthorized queue excludes ticket | PASS |
| U04 | P04/BR-06 | Empty resolution rejected; assigned agent resolves with audited state change | PASS |
| U05 | P05/BR-04 | Exact 60/240/1440 minutes met, later responses breached; 3/6 met | PASS |
| U06 | P05/BR-04 | No warning at 60, warning at 61; missing FRT excludes from valid timed metrics | PASS |
| U07 | P06/BR-05 | Viewer, nonowner agent and customer writes return 403; state unchanged; denial events | PASS |
| U08 | P06/BR-05 | Customer sees own record; cross-customer direct read returns 403 without content | PASS |
| U09 | P08/BR-07 | 3/4 met=75%; 4/6 timed=66.67%; missing=1, invalid=1; median 40 | PASS |
| U10 | P08/BR-07 | 3/4 open assigned=75%; closed excluded; empty valid timing denominator returns null | PASS |
| U11 | Recovery | SQLite backup restored; full ID/row and audit history comparison equals before; integrity ok; role boundary retained | PASS (local lab) |
| U12 | Workaround | Aggregate-only approved fields, access logging, unauthorized viewer blocked; manual linked follow-up preserves original row | TECHNICAL PASS; portfolio reviewer approved SOP |

Additional regressions R01–R06: invalid timing/priority, spoofed role, repeat first response idempotence, disabled deferred reopen/export and terminal-state guard, validation, and malformed assignee type. All six passed in final run.

## DEF-01 — Actual defect and remediation

- **Severity proposal:** Major (invalid input disrupts the API response; no customer impact claimed).
- **Reproduction:** create and triage a ticket, then PATCH its assignment with JSON `{"assignee":["agent-a"]}` as a synthetic lead.
- **Expected:** HTTP 400, invalid_assignee; no mutation.
- **Actual before fix:** TypeError: unhashable type 'list'; RemoteDisconnected.
- **Root cause:** membership test against set before verifying input type.
- **Fix:** check for string before checking allowed agent IDs.
- **Retest:** R06 passes and confirms no state change; all 18 methods pass.
- The original failure is preserved with local filesystem and transient port redacted.

## Release decision

**CONDITIONAL HOLD**. Technical checks pass for this local prototype, not for a production deployment. The portfolio reviewer approved the manual aggregate reporting/follow-up SOP on 22 December 2026. The restricted-folder control remains a proposed operational procedure rather than executed evidence. No actual stakeholder sign-off, manual UI usability evaluation, performance/load, production identity/authentication or full security assessment is claimed. P07/P09/P10/P11 remain deferred; the ticket-detail endpoint serves scoped access, not an exact-ID search feature. No live rollout or real-world achieved KPI improvements. The prior 13 pure-rule tests are separate, not double-counted.

See [portfolio-approved manual SOP](manual-sop.md) and [source code](app.py).

