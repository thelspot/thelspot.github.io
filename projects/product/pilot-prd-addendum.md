# ResolveDesk v2.0 — PRD addendum, stakeholder plan and delivery roadmap

## Problem and product hypothesis
Fragmented customer requests obscure accountability, priority, first-response SLA and resolution history. Consolidating intake and role-scoped queues with auditable transitions and SLA warnings could improve response-time visibility. The case extends the original [PRD](PRD.md) and [business rules](../business/requirements.md); no live product or stakeholder interviews.

## Approved planning scope (portfolio decision only)
Revised plan P01–P06 and P08; 22 synthetic effort points plus 3 protected acceptance/security/recovery points. 25 total. P07, P09, P10/P11 deferred. P11 must accompany P10 if export is reconsidered. Dependencies are functional prerequisites, not scheduling guarantees. P06 authorization contracts should be established before write-path implementation, not added as a last-minute control.

### Functional requirements
- Intake validates subject/body, assigns unique ID and creation timestamp; invalid request persists no ticket.
- Triage uses urgent credible security report over high billing failure, otherwise normal. Priority changes record old/new values and actor/time.
- Ownership is one accountable assignee or explicitly unassigned. Queue filters preserve scope; urgent unassigned appears to lead until assignment.
- Assigned agent resolves with nonempty resolution; audit includes actor, old/new state, time. Unauthorized mutation cannot change state.
- SLA targets urgent 60, high 240, normal 1440 minutes; exact boundary passes; unanswered overdue warning only after threshold. Invalid elapsed or unknown priority separate; missing response separate.
- Server-side role enforcement: customer own ticket only; viewer read only; agent assigned write only; admin manages settings. Access is scoped even via direct API calls.
- Lead-facing P08 analytics reconciles to independently calculated totals, showing valid timed denominator, missing and invalid coverage, per-priority SLA and assignment coverage. Distinguish no evaluable records from zero compliance.

### Proposed workflow
Intake → validation → ticket ID + timestamp → triage → assign / urgent escalation → first response → work → resolved → closed → reporting. Reopen functionality is deferred; manual follow-up may reference original ID in an approved procedure without rewriting history. P09 search and P10/P11 export disabled/not delivered in pilot. No payments, auto-resolution, external integrations or predictive routing.

## Stakeholders and communications
| Stakeholder | Need | Proposed response | Follow-up / evidence |
|---|---|---|---|
| Support Lead | SLA insights and unassigned urgent view | Retain P03/P05/P08 | Walkthrough priority and warning rules; reconcile metrics |
| Operations Manager | P09 search and P07 reopen | Defer both after cut; use role-scoped existing queue workflow and approved follow-up SOP | Obtain acceptance of workaround; log time/duplicate risks |
| Executive Sponsor | Weekly CSV report | Defer P10/P11; authorized aggregate report | Approve restricted report template and access logging; next scope review |
| Security Lead | Role scope, audit and privacy | Retain P06; prohibit untested export | Review negative paths, audit evidence and recovery result |
| Engineering Lead | Capacity and dependencies | 22 points plus protected 3 | Confirm estimate and feasibility; escalate if reserve inadequate |
| Product Owner/BA | Evidence-based launch and KPIs | Conditional hold | Maintain decision log, baseline and acceptance record |

All communications and approvals are planned; source B describes simulated stakeholder preferences, not real agreement.

## Delivery roadmap
| Stage | Planned work | Points | Exit evidence |
|---|---|---:|---|
| Foundation | P06 server authorization contract, P01 validated intake | 7 | Defined role-scope rules and intake tests |
| Core workflow | P02 triage, P03 ownership, P04 resolution | 8 | Integrated priority, assignment and state-transition evidence |
| Monitoring | P05 SLA, P08 analytics | 7 | Independently reconciled SLA and coverage results |
| Acceptance & recovery | Protected test reserve | 3 | All selected-story acceptance, security negatives, restore reconciliation, SOP decision |
| Subtotal | Implementation 22 + acceptance 3 | 25 | Release remains on hold until evidence |
| Later scope review | P07, P09, P10 + P11 | 10 | New capacity and explicit prioritization; export bundle inseparable |

Stage sequencing is proposed; point estimates are not dates or hours. Integrate authorization from the start and repeat negative checks across all write paths. If test effort exceeds reserve, escalate and maintain hold; no scope creep or waived gate.

## KPI measurement plan
| Metric | Definition | Synthetic baseline | Proposed target |
|---|---|---|---|
| Overall SLA | met valid timed records / valid timed records | 127/222 = 57.2% | Monitor trend, not a promised outcome |
| Timed coverage | valid timed / total evaluated unique tickets | 222/240 = 92.5% | Track missing and invalid separately |
| Median FRT | Median of valid timed first-response delays | 394.5 min | <=315.6 min in comparable cohort |
| Urgent SLA | urgent met / urgent evaluable | Not established for pilot | >=90% |
| Assignment coverage | assigned open / all open | Not established | >=95% |
| Escalation visibility | urgent unassigned shown to lead / urgent unassigned in agreed test sample | Not run | 100% acceptance sample |
| Attributable state transitions | transitions with actor, prior/new status and time / tested transitions | Not run | 100% acceptance sample |

Use a comparable rolling seven-day cohort as proposed in original PRD, agreed population and unique ticket IDs. No evaluable records = report N/A with count, not 0% or 100%. Establish the urgent and assignment baselines before comparing pilot performance. Product Owner/BA accountable for metric definitions; Support and Engineering validate inputs and reconcile dashboard results.

## Risk register (proposed)
| ID | Risk | Priority | Mitigation / owner | Trigger |
|---|---|---|---|---|
| R01 | Sponsor pressure leads to unsafe export | High | PM and Security: P10/P11 inseparable; aggregate workaround only | Export demanded without capacity or gate evidence |
| R02 | Unassigned urgent work missed | High | Support Lead: escalation and queue walkthrough | Urgent unassigned invisible or unresolved |
| R03 | Unauthorized write or customer cross-scope access | Critical | Engineering + Security: server-enforced RBAC and negative UAT | Any successful unauthorized access/mutation |
| R04 | Missing/invalid timing biases SLA reporting | High | BA: coverage + denominator reconciliation | Dashboard fails independent calculation |
| R05 | Lost audit data after restore | High | Engineering: isolated restore and exact ID/audit reconciliation | Mismatch or unexecuted recovery |
| R06 | Duplicate follow-ups due deferred reopen/search | Medium | Ops: approved manual reference SOP and review for duplicates | Follow-ups cannot be traced safely |
| R07 | Acceptance effort exceeds reserve | High | Engineering & PM: hold and renegotiate capacity | Reserve insufficient for mandatory evidence |

No risks are asserted as actual incidents. No pilot approval until required controls and selected P08 accepted, baseline validation complete and workaround SOP approved. See [test plan](../business/pilot-uat-plan.md).
