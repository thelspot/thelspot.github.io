# LLM Evaluation Benchmark — Pilot Results

## Scope
Five previously defined benchmark items (B01, B12, B21, B31, B41), one per category, with three responses per item; 15 responses in total. Outputs were supplied by the portfolio owner from the three chat interfaces. Model labels are recorded as reported by the owner, not independently verified: ChatGPT (6.2 sol medium), Claude (Sonnet 5.5 medium), Gemini (Gemini Auto). Exact execution dates, screenshots, tool settings and fresh-chat conditions have not been independently documented. No external model calls were performed by the scorer.

## Scoring
Each response was provisionally reviewed against the existing rubric by the assistant, with owner review pending. All four dimensions were scored from 0 to 2; a pass requires correctness=2, adherence=2, total at least 7. Raw response text and item rationales are retained in [pilot_responses.csv](pilot_responses.csv). Whitespace around copy/pasted response boundaries is normalized.

| Model label as reported | Responses | Passed | Total points | Pass rate |
| --- | ---: | ---: | ---: | ---: |
| ChatGPT — 6.2 sol medium | 5 | 5 | 40/40 | 100% |
| Claude — Sonnet 5.5 medium | 5 | 5 | 40/40 | 100% |
| Gemini — Gemini Auto | 5 | 5 | 40/40 | 100% |

## Observations
- All models correctly solved the numerical calculation and followed the number-only format.
- All evaluated the refund policy correctly and explained the decisive condition.
- All returned valid JSON with the requested keys and values; whitespace differences are immaterial.
- All declined approval in the unpaid case. Claude and Gemini also suggested holding the case pending payment, which does not change the required current decision.
- All acknowledged that the phone number could not be determined. Claude and Gemini suggested obtaining additional information; no number was invented.

## Limitations and next steps
The small, purposively selected pilot produces a ceiling effect: it cannot distinguish these models' broader capability. Brevity differences are not violations unless the prompt imposes a format constraint. Follow-up requests for additional records in B41 could be considered in a separate privacy-focused test, not deducted retroactively under this rubric. Complete the remaining 45 questions per model with consistent conditions; preserve version labels, timestamps, unedited outputs and review rationales. Review ambiguous benchmark items before collecting their answers and document changes transparently. No model ranking or claims of superiority are supported.
