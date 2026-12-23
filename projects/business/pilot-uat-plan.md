# ResolveDesk v2.0 — Business analysis UAT and interview guide

**Plan status:** NOT RUN. All cases below are proposed acceptance scenarios, not execution evidence. The earlier portfolio's 13 unit tests do not prove these integration/recovery gates.

## Traceability and release evidence
See [prioritized backlog & traceability](pilot-traceability.csv). Tests cover each of the seven revised stories plus recovery and workaround validation. Test evidence includes test ID, environment/build, timestamp, inputs, expected and actual outputs, result, reviewer, defect ID if applicable, and relevant audit or reconciliation artifacts. Use synthetic accounts/records only. Never fabricate results.

| Test | Story/rule | Given / When / Then | Evidence | Status |
|---|---|---|---|---|
| U01 | P01 / BR-01 | Given two valid requests, when submitted, then distinct IDs and timestamps persist; missing subject/body produces no ticket | Two IDs, validation result, persisted rows | NOT RUN |
| U02 | P02 / BR-02 | Given credible security and billing failure together, when triaged, then Urgent; priority edit records actor, old/new and time | Priority and audit event | NOT RUN |
| U03 | P03 / BR-03 | Given urgent unassigned ticket, when queue evaluates, lead sees escalation until valid assignment; scoped filters exclude other work | Queue and assignment evidence | NOT RUN |
| U04 | P04 / BR-06 | Given assigned agent, when resolving without resolution, reject; with nonempty resolution, persist actor, prior/new state and timestamp | Mutation response and audit row | NOT RUN |
| U05 | P05 / BR-04 | Given urgent, high and normal first responses exactly 60/240/1440 min, when evaluated, all met; later valid responses fail | Expected/actual boundaries | NOT RUN |
| U06 | P05 / BR-04 | Given unanswered urgent at 60 and 61 minutes, when timer evaluates, warning only at 61; missing first response not met or evaluable | Clock-controlled warning + report | NOT RUN |
| U07 | P06 / BR-05 | Given viewer or agent not assigned, when PATCH resolve, reject (proposed 403), preserve state, log denial | API response, before/after state, audit | NOT RUN |
| U08 | P06 / BR-05 | Given customer A and another customer's ticket, when direct read attempted, deny disclosure; A's own ticket remains accessible | Scoped positive and negative auth results | NOT RUN |
| U09 | P08 / BR-07 | Given three met, one breached, one missing and one negative-duration record, when report renders, then valid=4, met=3, compliance=75.00%, missing=1, invalid=1, coverage=4/6 | Dashboard vs hand calculation | NOT RUN |
| U10 | P08 / BR-03/BR-07 | Given 4 open tickets, 3 assigned, 1 closed assigned and valid timing cohort, then assignment=75% (3/4); zero evaluable timing cohort reports N/A | Aggregation check with row IDs | NOT RUN |
| U11 | Recovery / BR-01/BR-06 | Given known synthetic snapshot, when isolated restore occurs, then exact ticket-ID and audit-event reconciliation; verify role boundary retained | Backup/restore log and exact ID/event comparison | NOT RUN |
| U12 | Workaround / BR-05/BR-06 | Given approved aggregate report template and access list, when authorized lead produces manual report, only aggregate approved fields exist; no raw ticket data; manual follow-up retains original history | SOP approval, report schema/sample and access record | NOT RUN |

Deferred tests: Future-U01 reopen with same ticket ID and audit history; Future-U02 role-scoped exact-ID search; Future-U03 export only authorized scoped minimal fields, denied attempt produces no file and audit event. Do not mark as pilot pass or claim functionality.

## Release acceptance checklist
- Mandatory P01–P06 and included P08 acceptance all passed with evidence.
- Negative roles/direct API checks passed; no unresolved critical/major control issue.
- Recovery performed and ticket IDs/audit events reconcile exactly.
- KPI baselines independently verified and missing/invalid shown separately.
- Manual operating/reporting SOP approved and demonstrated without disclosure.
- Product Owner/BA records decision, Security verifies control findings, Engineering provides evidence. Any failed or unexecuted mandatory gate blocks approval. Current decision: **CONDITIONAL HOLD** (all UAT not run).

## Interview preparation: defensible examples
**How did you prioritize a backlog?** In the synthetic case I selected six nonnegotiable foundation stories (19 points), SLA analytics (3) and exact-ID search (2) within 24 implementation points, preserving 3 for acceptance. When capacity fell by 2, I deferred search while retaining analytics and mandatory controls.

**How did you manage sponsor pressure?** The proposed export feature was three points but its mandatory security companion cost two, beyond remaining capacity. I proposed an authorized aggregate report rather than waive controls or test reserve. The agreement is part of the fictional case; no actual stakeholder approvals were obtained.

**How do you translate a requirement into an acceptance test?** For urgent SLA, exactly 60 minutes meets the target; unanswered beyond 60 triggers a lead warning. For a viewer's write request, test the direct server endpoint, unchanged state and logged denial.

**How do you measure product impact?** The simulated timed-response data gave 127/222 SLA met, 57.2%, and 92.5% timed coverage. A 20% reduction from median 394.5 implies 315.6 minutes as a proposed target, not a measured improvement. Urgent and assignment baselines need separate validated slices.

**What would block release?** Failed/untested controls, restore discrepancy, unauthorized access, unverified selected-story acceptance or unapproved workaround. I would maintain conditional hold rather than manufacture readiness evidence.

No actual production launch, stakeholder interviews, test execution or achieved savings claimed. The decision memo is reviewer-submitted with editorial refinements; supporting planning documents are derived from that decision with proposed tests and owners.
