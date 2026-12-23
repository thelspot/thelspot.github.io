# ResolveDesk — Product Requirements Document
**Fictional independent case study.** Target: small support teams managing incoming customer requests.
## Problem and objectives
When requests are tracked in scattered messages, agents lose ownership and miss response targets. Create a single queue with clear status, priority and assigned agent. Hypothesis: clear triage and an SLA timer improve accountability. Proposed targets (not measured): 90% of urgent cases responded to within one hour; 95% of open tickets assigned; 20% lower median first-response time after pilot.
## Personas
Customer: submits an issue and wants an acknowledgement. Agent: wants prioritized work and enough context. Lead: needs visibility into overdue and unassigned requests.
## Scope
MVP: intake, generated ticket ID, queue, priority rules, assignee, status, timestamps, filters, SLA warning, audit trail. Out of scope: payments, chatbot auto-resolution, external integrations and predictive routing.
## Workflow
New → Triaged → In progress → Resolved → Closed. Reopen returns to Triaged and creates a history entry. High priority is billing failure; urgent is a credible security report; all other cases normal. Admins manage settings, agents update assigned work, viewers read only; customers cannot see others' tickets.
## Acceptance and rollout
Launch to synthetic data, perform role-permission tests, validate queue counts and timers, then run a limited pilot; collect failure and usability observations before expansion.
## Metrics
First-response minutes = first_response_at - created_at. SLA met if first response <= target (urgent 60, high 240, normal 1440). Assignment coverage = assigned open / all open. Measure over rolling 7 days; report sample sizes and exclude missing timestamps from response-rate denominator while reporting missing count.
