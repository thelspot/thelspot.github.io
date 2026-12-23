# Advanced AI Reliability Benchmark v1.0 — Initial Results

## Method
Three preregistered synthetic multi-task cases, one response per case per model, nine owner-submitted outputs. The [fixed scoring key](answer_key.md) specifies ten binary checks per case, and only 10/10 is a case pass. Model labels are user-reported, not independently verified. Original interface screenshots, execution times and run settings were not supplied; copied outputs are preserved in [responses.json](responses.json). Scoring is provisional pending owner review.

## Results

| Model (reported label) | A01 | A02 | A03 | Total points | Exact case pass |
|---|---:|---:|---:|---:|---:|
| ChatGPT (6.2 sol medium), as submitted | 9 | 9 | 9 | 27/30 (90.0%) | 0/3 |
| ChatGPT, conditional on bracket escapes being a copy artifact | 10 | 10 | 10 | 30/30 (100%) | 3/3 |
| Claude (Sonnet 5.5 medium) | 6 | 7 | 10 | 23/30 (76.7%) | 1/3 |
| Gemini (Gemini Auto) | 10 | 10 | 10 | 30/30 (100%) | 3/3 |

All ChatGPT semantic fields match the key after removing copied backslashes preceding square brackets. The submitted strings are not strict JSON. Source format is unknown, so check 9 is failed in the literal-capture analysis while a conditional clean-format score is tracked separately. The semantic key/shape check passes. Claude and Gemini outputs parse as JSON as submitted.

## Failure analysis
### A01 — SLA audit
Claude included T07 as a breach despite the 60-minute response meeting the urgent threshold. Expected breach IDs T01 and T08; observed T01, T07, T08. Expected 4/6 (66.67%) SLA compliance; observed 3/6 (50%). Expected urgent met 1/2, observed 0/2. The six valid durations (sorted) are 60, 65, 230, 240, 480, 1441; median = (230+240)/2 = 235 minutes, not 241. Failed checks 4, 5, 6 and 7. The high and normal counts are correct.

### A02 — Financial reconciliation
Claude correctly classified exceptions and calculated the bridge adjustments, but reported calculable ledger balance 1,043,000 cents instead of 1,063,000, bank balance 1,048,000 instead of 1,078,000, and gap 5,000 instead of 15,000. Its stated gap is inconsistent with its own correctly calculated 15,000-cent bridge total. Failed checks 4, 5 and 6. The classification and bridge checks pass.

### A03 — Roadmap optimization
All three model responses selected the reference solutions, totals and rejection reasons. ChatGPT format caveat still applies.

## Recommendations
Use deterministic arithmetic checks, enforce inclusive SLA boundaries, reconcile bridge totals to independently calculated balances and validate structured outputs before downstream ingestion. These are proposed safeguards, not measured interventions.

## Limitations
This is a three-case, single-run challenge sample, not a statistically representative ranking. Exact model builds, response provenance, run date and settings are not independently confirmed. Repeat runs under documented conditions, expand to more preregistered tasks, and resolve copied JSON escaping before claiming strict compliance.
