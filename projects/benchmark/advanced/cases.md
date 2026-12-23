# Advanced benchmark prompts — v1.0

## A01 — SLA audit and data reconciliation

```text
You are auditing a synthetic support-ticket export. All times are UTC, formatted YYYY-MM-DD HH:MM. Treat the supplied rules as authoritative; do not use external information.

Rules:
- Deduplicate by ticket ID. Keep the row with the latest updated time. If rows tie for the latest update but disagree on any other field, classify the entire ticket as invalid (conflicting duplicates).
- Validate in this order: conflicting duplicates, unknown priority, missing first response, negative response duration. Valid priorities: urgent, high, normal.
- SLA targets in minutes: urgent 60, high 240, normal 1440. A response at the exact threshold passes.
- Exclude missing and invalid tickets from the compliance denominator and median. A missing response is not an invalid ticket.
- Overall compliance percentage = met / valid * 100, rounded to two decimal places.

Data (ticket_id,priority,created,first_response,updated):
T01,urgent,2026-12-21 09:00,2026-12-21 09:55,2026-12-21 10:00
T01,urgent,2026-12-21 09:00,2026-12-21 10:05,2026-12-21 10:30
T02,high,2026-12-21 08:00,2026-12-21 12:00,2026-12-21 12:10
T03,normal,2026-12-21 08:00,2026-12-21 16:00,2026-12-21 16:10
T04,urgent,2026-12-21 10:00,,2026-12-21 11:00
T05,high,2026-12-21 10:00,2026-12-21 09:59,2026-12-21 12:00
T06,critical,2026-12-21 10:00,2026-12-21 10:15,2026-12-21 11:00
T07,urgent,2026-12-21 12:00,2026-12-21 13:00,2026-12-21 13:05
T08,normal,2026-12-20 10:00,2026-12-21 10:01,2026-12-21 10:05
T09,high,2026-12-21 11:00,2026-12-21 14:50,2026-12-21 15:00
T10,urgent,2026-12-21 10:00,2026-12-21 10:40,2026-12-21 12:00
T10,urgent,2026-12-21 10:00,2026-12-21 11:10,2026-12-21 12:00

Return only a valid JSON object, no code fences or prose, with exactly these keys:
raw_rows, unique_tickets, valid_tickets, missing_ids, invalid_tickets, breach_ids, sla_met, compliance_pct, median_minutes, priority_metrics.
missing_ids and breach_ids are arrays of IDs in ascending order. invalid_tickets is an object mapping IDs to one of "conflicting_duplicates", "unknown_priority", "negative_duration". priority_metrics maps each valid priority to an object with exactly "valid" and "met" integer counts.
```

## A02 — Financial reconciliation and exception analysis

```text
Reconcile this fictional payment ledger and bank statement. Amounts are signed integer cents; negative = outflow, positive = inflow. Opening balance is 1,000,000 cents in both records. Use only supplied information.

Rules:
1. Group ledger entries by reference. Identical duplicate amounts: keep one entry, count additional rows as duplicates. Conflicting amounts under the same reference: exclude the entire reference from the calculable ledger balance and report it as unresolved.
2. The bank statement has unique references. Match exact reference AND amount. Same reference with different amount is an amount mismatch, not an unmatched pair. Do not classify a bank reference corresponding to an unresolved ledger reference as bank-only.
3. Calculate balances separately. Ledger calculable balance excludes conflicting refs, while bank balance includes every bank row. Gap = bank balance minus calculable ledger balance.
4. Explain the gap through signed bridge adjustments from calculable ledger balance to bank balance: remove ledger-only amount, add bank-only amount, add bank-minus-ledger mismatch amount, and add bank amount for unresolved ledger refs. Do not invent accounting entries or claim exceptions are resolved.

Ledger (reference,amount_cents):
R01,120000
R02,-40000
R02,-40000
R03,-25000
R04,50000
R05,-12000
R06,-30000
R07,10000
R07,9000

Bank (reference,amount_cents):
R01,120000
R02,-40000
R03,-25000
R04,50000
R06,-32000
R07,10000
R08,-5000

Respond only in valid JSON without code fences, using exactly these keys:
duplicate_extra_rows, matched_refs, ledger_only_refs, bank_only_refs, mismatch_refs, unresolved_refs, ledger_calculable_balance, bank_balance, gap, bridge.
All reference arrays must be sorted ascending; mismatch_refs is an object mapping reference to bank-minus-ledger difference. bridge is an object with exactly "remove_ledger_only", "add_bank_only", "amount_mismatch", "unresolved_bank_amount", and "total" as integer-cent amounts.
```

## A03 — Constrained product roadmap optimization

```text
A fictional product team must choose a roadmap subset. Each feature has effort and value points. Select the greatest total value without exceeding capacity. Break ties by lower total effort, then lexicographically ascending sorted feature ID list. All features indivisible; no additional assumptions.

Features (ID,effort,value):
A,3,6
B,4,10
C,2,5
D,4,13
E,3,11
F,3,9
G,2,8

Constraints: A mandatory; B and C each require A; D requires B; F requires C; D and E mutually exclusive; F and G mutually exclusive.

Solve three independent cases:
base: capacity 13;
reduced: capacity 12;
mandatory_D: capacity 12 with D mandatory in addition to A.
Also evaluate candidate A,B,C,D,G at capacity 13 and candidate A,C,F,G at capacity 13. Report all violated constraints for each.

Return only a valid JSON object with exactly keys base, reduced, mandatory_D, rejected_candidates. Each scenario has exactly ids (ascending array), effort and value (integers). rejected_candidates contains exactly two keys "ABCDG" and "ACFG"; each maps to an array of violation codes chosen from "capacity", "missing_dependency", "mandatory_missing", "D_E_conflict", "F_G_conflict".
```
