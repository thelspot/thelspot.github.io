# ResolveDesk — Business Analysis
## AS-IS
Request arrives via message → agent manually copies detail → informal ownership → response → separate reporting. Risks: duplicate requests, unassigned items, inconsistent priorities, missing time evidence.
## TO-BE
Intake validates required fields → ticket ID and creation time → rule-guided triage → assign owner → first response timestamp → work → resolution → reporting.
Exceptions: invalid intake returns validation error; unassigned urgent ticket escalates to lead; closed ticket reopens via logged transition; missing first-response time is reported separately.
## Stakeholders and assumptions
Customer wants acknowledgement, agents want clear ownership, lead owns routing and monitoring, admin manages permissions. Scope is an assumed small support team; interviews and observations are proposed, not conducted.
## Rules
BR-01 unique ID; BR-02 urgency based on stated policy; BR-03 one accountable assignee or explicitly unassigned; BR-04 timers use creation and first response timestamps; BR-05 viewer can read only; BR-06 history is preserved; BR-07 missing timestamps excluded from rate denominator and counted.
## Success criteria
Stakeholders can trace every request from intake to closure; queue and audit data reconcile; KPI definitions are unambiguous. Validate with process walkthrough and acceptance scenarios before pilot.
