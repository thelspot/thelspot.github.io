# ResolveDesk v2.0 — Product Decision Memo
**Decision authority:** Ahuruezenma Tochukwu, portfolio reviewer  
**Assessment date:** 21 December 2026  
**Status:** Conditional hold — pending control-test evidence  
**Scope:** Fictional product, synthetic baseline data and simulated stakeholder positions. No customer rollout, actual stakeholder sign-off or production outcomes.

## Executive decision
Adopt the seven-story revised scope P01–P06 plus P08; delivery effort 22 points, protected acceptance/security/recovery reserve 3, total 25. Defer P07, P09 and P10/P11. This is a feasible planning decision against the [source brief](pilot-decision-brief.md), not a release authorization.

## Initial plan
P01 (3), P02 (3), P03 (3), P04 (2), P05 (4), P06 (4), P08 (3), P09 (2) = 24 implementation points; 3 reserve; 0 unused out of 27. Defer P07 (3) and P10/P11 (5). P08 supports the Support Lead's demand for SLA insights; P09 enables Operations' exact-ID search. P06 and audit controls remain mandatory. Source B permits a documented temporary follow-up procedure and authorized aggregate reporting instead of export, subject to actual approval before a pilot.

Pilot objective: zero unattributed state changes and 100% visibility of urgent unassigned escalation in an agreed acceptance sample, using P01–P06 and P08. Proposed targets, not achieved results.

## Capacity reduction and sponsor decision
After a 2-point cut, implementation budget is 22; retain P01–P06 (19) plus P08 (3). Drop P09. Reserve stays 3; unused 0. P10 export and P11 authorization/minimization controls cost five points as an inseparable bundle, two beyond the remaining three points after mandatory scope. Do not remove security or testing to fund export. Offer a weekly approved aggregate report, prepared by an authorized Lead/Admin from approved counts (priority, SLA met/breached, missing response, unassigned). No personal data, ticket bodies or ad hoc agent dumps. Store in restricted folder with access logging; SOP must be approved before pilot use.

Temporary reopen handling: record a new, uniquely identified follow-up when appropriate using an approved manual cross-reference to the original ID; retain the original history and closed status. Do not create an unauthorized transition or assert P07 functionality. Exact-ID search remains deferred; use permitted queue filters or lead-assisted lookup consistent with role scope.

## Business rules and release gates
- Given an Urgent ticket's first valid response is exactly 60 minutes, when SLA compliance evaluates, then record Met. For elapsed time over 60 with no response, show lead warning.
- Given a Viewer or unassigned Agent attempts to resolve a ticket through the server, reject the request (proposed HTTP 403), keep state unchanged and log denial.
- Mandatory acceptance, negative authorization and recovery restore reconciliation must pass. Require exact reconciliation of ticket IDs and audit events. Test selected P08 analytics too. Block when any required acceptance or evidence is failed, missing or unexecuted.

## Measurement
Source A: 127 / 222 = 57.2% overall timed SLA compliance on 240 synthetic tickets; 18 missing = 7.5%; timed coverage 222 / 240 = 92.5%. The case reports valid timed records; in a pilot exclude invalid or missing timestamps separately from the compliance denominator. Median 394.5 minutes, proposed 20% reduction target 315.6 minutes on comparable cohorts. Urgent SLA target at least 90%; assignment coverage at least 95%; collect separate baselines, not inferred from aggregate data. Product Owner/BA tracks KPIs; Engineering and Security validate execution evidence. Required artifacts: passed rule logs, RBAC denial logs, P08 independently reconciled dashboard, restore counts and signed manual-reporting SOP.

## Calibration and scope notes
The reviewer submitted the plan and acceptance scenarios. Arithmetic and dependencies were checked against the source. The initial and revised capacity, key decisions and KPI calculation are consistent. Editorial clarifications: simulated stakeholder positions are not actual sign-off; temporary reopen cannot use a deferred feature; selected P08 needs acceptance evidence; objective denominators need defined test populations. The resulting delivery plan and supporting documents are planning artifacts, not executed UAT.

See [PRD addendum and rollout plan](pilot-prd-addendum.md), [prioritized backlog and traceability](../business/pilot-traceability.csv), [UAT and interview guide](../business/pilot-uat-plan.md).
