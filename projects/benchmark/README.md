# LLM Evaluation Benchmark

## Problem
AI support assistants can answer confidently while making calculation errors, violating output instructions or inventing missing information.
## Solution
A 50-item benchmark with reference answers, item-specific criteria and a consistent four-dimension rubric. The five categories contain 10 items each.
## Method
Collect three models’ raw outputs using identical prompts and conditions; score blindly against gold answers and record disagreement. Compare pass rates by category with denominators.
## Evidence
Question set and scorer are original, synthetic, reproducible work samples. A five-item pilot has been run with all three models (15 submitted responses). See [pilot results](pilot_results.md) and [raw responses and scores](pilot_responses.csv). Each model passed 5/5 under the provisional scoring; no model ranking is claimed.
## Validation scope
The completed portfolio exercise comprises the five-item pilot and five advanced cases per model. The remaining 45 questions from the original question bank are available for future validation, not reported as executed.

## Advanced challenge benchmark
A separate preregistered five-case challenge includes SLA audit, financial reconciliation, constrained roadmap optimization, software-recording quality review, and release-gate auditing. [Final results and combined scores](advanced/final_results.md). [Initial results](advanced/results.md), [final prompts](advanced/final_cases.md), [final scoring key](advanced/final_answer_key.md), and [final captures](advanced/final_responses.json) are preserved. This completes the selected benchmark exercise; it is not a statistically representative model ranking.
