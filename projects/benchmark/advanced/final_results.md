# Advanced AI Reliability Benchmark — Final Results

## Scope and method
Five preregistered advanced cases, three models, one response per case/model (15 advanced responses). The earlier five-question baseline adds 15 pilot responses, for 30 captured responses in total. This closes the portfolio's benchmark validation exercise; it does not imply the full 50-question bank was executed.

See [initial advanced results](results.md), [final prompts](final_cases.md), [fixed final answer key](final_answer_key.md) and [final raw captures with failed check IDs](final_responses.json). Each advanced case has ten binary checks, with exact case pass requiring 10/10. Model names and copied responses are owner-reported; versions/settings were not reconfirmed for the last two cases. Scores are provisional pending owner review.

## Final two cases

| Model | A04 (recording quality) | A05 (release gate) | Points | Exact cases |
|---|---:|---:|---:|---:|
| ChatGPT, literal capture | 9 | 9 | 18/20 | 0/2 |
| ChatGPT, conditional clean formatting | 10 | 10 | 20/20 | 2/2 |
| Claude | 7 | 10 | 17/20 | 1/2 |
| Gemini | 10 | 10 | 20/20 | 2/2 |

## All five advanced cases

| Model | A01 | A02 | A03 | A04 | A05 | Points | Exact cases |
|---|---:|---:|---:|---:|---:|---:|---:|
| ChatGPT, literal capture | 9 | 9 | 9 | 9 | 9 | 45/50 (90%) | 0/5 |
| ChatGPT, conditional clean formatting | 10 | 10 | 10 | 10 | 10 | 50/50 (100%) | 5/5 |
| Claude | 6 | 7 | 10 | 7 | 10 | 40/50 (80%) | 2/5 |
| Gemini | 10 | 10 | 10 | 10 | 10 | 50/50 (100%) | 5/5 |

## Findings
- A04: Claude omitted the click_clarity major defect for R02 under V2 and approved it rather than returning it for edit. The resulting counts (approve 2 vs 1; edit 3 vs 4), total major defects (6 vs 7), and non-escalated approval percentage (50% vs 33.33%) are incorrect. Checks 3, 7 and 8 fail; all other checks pass.
- A05: all three models correctly identify the 6.67 percentage-point uplift, the 95-second candidate median, the 14.29% invalid-session rate, unauthorized viewers and BLOCK decision. Data integrity and permissions are the failed gates; an apparent improvement in conversion cannot overrule a release block.
- ChatGPT: for both final cases, all substantive fields exactly match the reference after removing escape backslashes immediately before square brackets. The copied strings are invalid JSON as submitted. Check 9 fails literally, and the clean-format scores are conditional on confirmation that backslashes were introduced during copying, not by the model.
- Across A01–A05, observed errors include boundary handling, arithmetic reconciliation, review-policy adherence and potentially structured-output formatting.

## Recommended safeguards
1. Validate policy version and exact thresholds before approving recordings.
2. Recompute aggregate review counts from record-level outcomes.
3. Enforce schema and strict JSON parsing on original outputs.
4. Reconcile ledger balances to the bridge and preserve unresolved exceptions.
5. Treat authorization and integrity gates as release blockers independent of conversion uplift.

## Limitations
This small synthetic, single-run evaluation is a demonstration of evaluation design and failure analysis, not a representative ranking of commercial models or a claim of production performance. Original interface outputs, exact build identifiers and settings were not independently verified. The baseline pilot is scored separately, and the unused question bank is not counted as executed. No employer data is used.
