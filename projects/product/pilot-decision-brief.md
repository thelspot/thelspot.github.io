# ResolveDesk — Product Manager & Business Analyst: pilot launch decision

**Version:** 2.0, advanced portfolio work sample. Fictional company, synthetic data, simulated stakeholder requests. No interviews or customer rollout actually occurred. This extends the existing [PRD](PRD.md), [backlog](backlog.csv), [business requirements](../business/requirements.md) and [analytics case](../analytics/README.md). The decision authority is the portfolio reviewer; proposed recommendations are not production results.

## Situation
ResolveDesk is a proposed customer-support operations product. The pilot must demonstrate accountability for incoming tickets, reliable triage, ownership and SLA warnings, controlled access, and auditable status changes. Stakeholders disagree about optional additions. The product manager must make a defensible scope decision; the business analyst must translate it into verifiable rules and acceptance criteria.

## Source A — observed synthetic baseline
From the existing 240-ticket synthetic analytics case: 222 tickets have first-response times; 18 are missing; 127 of 222 timed tickets met their priority-specific SLA (57.2%); median first response among timed records is 394.5 minutes. These are simulation results, not operational measurements. The draft PRD proposes urgent SLA compliance of at least 90%, open-ticket assignment coverage of at least 95%, and a 20% reduction in median first-response time. Urgent-specific and assignment baselines have not been established for this pilot brief. Do not infer those baselines from the overall figures.

## Source B — simulated stakeholder positions
- Support Lead: wants queue ownership, unassigned urgent escalation and reliable service timers; without these, pilot is not useful. Strongly favors P08 analytics to discover missed targets.
- Operations Manager: wants exact ticket search P09, to reduce time locating requests; says reopen handling P07 would reduce duplicate tickets. Accepts a documented manual workaround during limited pilot.
- Executive Sponsor: wants P10 CSV export for weekly reporting, even if dashboard analytics must wait. A manual authorized aggregate report is acceptable during pilot if export cannot be safely delivered.
- Security Lead: role-based access and audit history cannot be traded away. CSV export must be separately tested for role authorization, server-side filter scope, and minimal fields; the export button cannot merely match the visible page. No unapproved data disclosure.
- Engineering Lead: delivery budget is fixed; story effort estimates below are indivisible. Keep a separate acceptance and recovery-test reserve. No parallel delivery assumptions; no hidden capacity.
- Product Owner: proposed pilot measures are targets, not promises. The pilot must remain blocked until mandatory control tests are passed and evidence exists.

## Source C — backlog and effort
The existing P01–P10 IDs are preserved; pilot extensions clarify the scope. Story effort points are synthetic planning estimates, not hours.

| ID | Deliverable | Effort | Dependency / constraint |
|---|---|---:|---|
| P01 | Validated intake, unique ID and creation timestamp | 3 | Mandatory |
| P02 | Policy-based triage: credible security urgent, billing failure high, otherwise normal; audit edits | 3 | Mandatory; P01 |
| P03 | Ownership, queue filters, urgent-unassigned escalation to lead | 3 | Mandatory; P01/P02 |
| P04 | Resolve assigned ticket with required resolution and auditable status timestamp | 2 | Mandatory; P03 |
| P05 | Priority SLA timers and boundary warnings | 4 | Mandatory; P01/P02/P03 |
| P06 | Role enforcement on server, deny viewer writes, enforce own-ticket customer scope | 4 | Mandatory; all write paths depend on it |
| P07 | Reopen closed ticket with logged transition, same retained ID | 3 | Optional; P04/P06 |
| P08 | SLA analytics with coverage and invalid/missing rows reported | 3 | Optional; P05/P06 |
| P09 | Exact-ID search with existing role scope | 2 | Optional; P01/P06 |
| P10 | Export filter-matched rows as CSV | 3 | Optional; P03/P06 and P11 |
| P11 | Export-specific authorization, field minimization and scope tests | 2 | Mandatory only if P10 selected; P06 |

Planning capacity: 27 points total, **3 reserved exclusively for acceptance, security and recovery testing**, leaving 24 implementation points. P01–P06 must ship together for the pilot. P07–P11 may be deferred if not selected; never promise a feature without dependencies and capacity. If selected, P10 and P11 are inseparable. Do not trade the test reserve for additional features.

Change event: before implementation starts, delivery capacity is reduced by two points (25 total; reserve of 3 unchanged). The sponsor requests an export regardless. Provide revised scope, explain what changes and communicate the consequence. If export is deferred, describe a safe manual reporting workaround. If chosen, show feasibility and required security work.

## Source D — acceptance rules
- Urgent = credible security report; high = billing failure; otherwise normal. Where both urgent and high apply, urgent wins. An urgent ticket with no owner must be visible as escalated to lead until assigned.
- First-response SLA: urgent <=60 minutes, high <=240, normal <=1440. Negative elapsed or unknown priority invalid; missing first response reported separately, not counted as met or denominator. Exact time threshold passes. At elapsed greater than target with no response, lead warning appears.
- Customers may see only own tickets, agents update assigned tasks only, viewers read only, admins manage settings; server-side restrictions required.
- Resolve records actor, previous/new state, event time and nonempty resolution; reopen, if included, returns to Triaged with unchanged ticket ID and history.
- Pilot acceptance reserve must cover mandatory rule tests, negative authorization paths and recovery (restore test with reconciliation of ticket IDs and audit events). Any failed or unexecuted mandatory gate blocks release.
- If export is included, only authorized users can export permitted fields for server-scoped filtered rows; unauthorized export has no file delivered; audit event recorded.

## Your decision memo (one professional deliverable)
1. **Initial scope:** list selected story IDs, implementation-point total, reserve, unused points; explicitly identify deferred stories and why. Explain trade-offs between Support, Ops, Executive and Security. State one measurable pilot objective and the associated feature/control.
2. **Capacity change:** list revised stories and costs; communicate one stakeholder decision (including export if requested). Do not promise unavailable scope. Explain how a manual workaround would preserve safety if applicable.
3. **Business rules:** provide two Given/When/Then acceptance tests (one exact SLA boundary or urgent triage/escalation; one negative permission/control test). Cover the test gate for release.
4. **Measurement:** define overall SLA compliance denominator, coverage baseline and median-response target using Source A; explain why urgent SLA and assignment coverage need separate baselines. State who owns collection/validation and what evidence must exist before the pilot is approved.

The memo may be concise (roughly 350–500 words). It is not an optimization puzzle: different feasible scopes can be defended using business value, risk, dependencies, opportunity cost and measurable goals. The final portfolio package will preserve the reviewer-approved decision, traceability, release plan, and interview rationale. No fabricated stakeholder approval, rollout or measured improvement.
