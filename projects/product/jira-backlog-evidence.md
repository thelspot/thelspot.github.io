# ResolveDesk v2.0 — Jira backlog evidence

**Verified 2026-12-22.** Actual Jira work items created in a personal demonstration space. This sanitized record is based on Jira read-back; it is not an independent certification. Product, operational data and stakeholders are fictional. No employer or customer records are used. Publication of the ticket IDs, titles, synthetic requirements and dependencies was authorized by the portfolio owner.

## Verified configuration

- Two epics, ten stories and four tasks (16 records); 14 verified child-parent relationships.
- 31 unique native Blocks dependencies, verified from both endpoints (62 link entries).
- Seven selected implementation stories: 22 planned effort points, plus a shared protected three-point testing reserve. Total 25. Four deferred items total 10 points.
- All records are To Do. Backlog, sprints and estimation are enabled; three future sprints and ten native story-point estimates were created and verified on 2026-12-22. No active sprint, velocity or completed implementation claimed.
- Release decision: **conditional HOLD**. Integration, security and recovery validation are not run.

## Verified sprint configuration (planning only)

| Future sprint | Assigned work | Native estimate | Goal |
|---|---|---:|---|
| ResolveDesk 01 — Foundation & core workflow | THEL-8, THEL-3, THEL-4, THEL-5, THEL-6 | 15 | Role contract and auditable core workflow |
| ResolveDesk 02 — SLA & analytics | THEL-7, THEL-10 | 7 | SLA and independently reconciled metrics |
| ResolveDesk 03 — Acceptance & release gates | THEL-14, THEL-15, THEL-16 | 3 | Evidence-based release decision |
| Total | 10 items | 25 | No release without acceptance evidence |

The three testing tasks each hold one point within the existing protected three-point reserve, not extra capacity. Four deferred implementation items are excluded from these sprints. All three sprints are in future state: dates, actual execution, velocity and completion are not claimed. The seven implementation estimates and three reserve estimates were separately read back from Jira. Publication of the sprint names, ticket allocations and estimates was approved by the portfolio owner.

## Work-item register

| Jira key | Type | Summary | Epic parent | Planned points | Observed status |
|---|---|---|---|---:|---|
| THEL-1 | Epic | ResolveDesk v2.0 — Controlled pilot delivery | — | — | To Do |
| THEL-2 | Epic | ResolveDesk v2.0 — Deferred scope and change control | — | — | To Do |
| THEL-3 | Story | P01 — Validated intake, unique ID and timestamp | THEL-1 | 3 | To Do |
| THEL-4 | Story | P02 — Triage with audit and urgent precedence | THEL-1 | 3 | To Do |
| THEL-5 | Story | P03 — Assignment, queue filters and escalation | THEL-1 | 3 | To Do |
| THEL-6 | Story | P04 — Resolve assigned ticket and retain audit | THEL-1 | 2 | To Do |
| THEL-7 | Story | P05 — SLA timer and warning | THEL-1 | 4 | To Do |
| THEL-8 | Story | P06 — Server-side role enforcement | THEL-1 | 4 | To Do |
| THEL-9 | Story | P07 — Reopen without losing history | THEL-2 | 3 | To Do |
| THEL-10 | Story | P08 — SLA and assignment analytics | THEL-1 | 3 | To Do |
| THEL-11 | Story | P09 — Exact ID search | THEL-2 | 2 | To Do |
| THEL-12 | Story | P10 — CSV export | THEL-2 | 3 | To Do |
| THEL-13 | Task | P11 — Export role and field-minimization controls | THEL-2 | 2 | To Do |
| THEL-14 | Task | G01 — Selected-story acceptance and metrics verification | THEL-1 | 1 | To Do |
| THEL-15 | Task | G02 — Security and negative authorization verification | THEL-1 | 1 | To Do |
| THEL-16 | Task | G03 — Backup restore reconciliation and release decision | THEL-1 | 1 | To Do |

## Dependency relationships

| Blocks | Dependent |
|---|---|
| THEL-3 | THEL-4 |
| THEL-3 | THEL-5 |
| THEL-3 | THEL-7 |
| THEL-3 | THEL-11 |
| THEL-3 | THEL-14 |
| THEL-4 | THEL-5 |
| THEL-4 | THEL-7 |
| THEL-4 | THEL-14 |
| THEL-5 | THEL-6 |
| THEL-5 | THEL-7 |
| THEL-5 | THEL-12 |
| THEL-5 | THEL-14 |
| THEL-6 | THEL-9 |
| THEL-6 | THEL-14 |
| THEL-7 | THEL-10 |
| THEL-7 | THEL-14 |
| THEL-8 | THEL-3 |
| THEL-8 | THEL-4 |
| THEL-8 | THEL-5 |
| THEL-8 | THEL-6 |
| THEL-8 | THEL-7 |
| THEL-8 | THEL-9 |
| THEL-8 | THEL-10 |
| THEL-8 | THEL-11 |
| THEL-8 | THEL-12 |
| THEL-8 | THEL-13 |
| THEL-8 | THEL-15 |
| THEL-10 | THEL-14 |
| THEL-13 | THEL-12 |
| THEL-14 | THEL-16 |
| THEL-15 | THEL-16 |

## Synthetic requirements and validation scope

- Intake: validate subject and body; distinct IDs and creation timestamps; reject invalid requests without persistence.
- Triage: credible security report takes urgent precedence; audit priority changes.
- Ownership and resolution: scoped queue, one accountable assignee, urgent unassigned escalation; nonempty resolution and attributable state changes.
- SLA: exact thresholds pass (60/240/1440 minutes); warning only after threshold; missing and invalid timing excluded and separately reported.
- Security: reject direct unauthorized mutations; unchanged state, denial log and customer read scope. Deferred export requires role enforcement and field minimization.
- Reporting: 75% compliance for 3 met of 4 valid in test cohort, 4/6 timed coverage; 75% assignment for 3/4 open; no evaluable rows = N/A.
- Release: evidence for U01–U12, negative authorization and exact recovery reconciliation. Any mandatory failed or unexecuted gate blocks release.

## Reproducible JQL views

- Full initiative (used for verification): `project = THEL AND labels = resolvedesk-v2 ORDER BY key ASC`
- Pilot work: `project = THEL AND labels = pilot-selected AND issuetype != Epic`
- Deferred work: `project = THEL AND labels = pilot-deferred AND issuetype != Epic`
- Open release gates: `project = THEL AND labels = release-gate AND statusCategory != Done`

The last three are suggested views, not separate verified result sets. Private workspace hostname, account details and personal information are intentionally excluded.

## Source artifacts

- [Decision memo](pilot-decision-memo.md)
- [PRD addendum](pilot-prd-addendum.md)
- [Traceability matrix](../business/pilot-traceability.csv)
- [UAT plan](../business/pilot-uat-plan.md)

No actual product release, stakeholder sign-off, completed tests, sprint completion or achieved business impact is claimed.

