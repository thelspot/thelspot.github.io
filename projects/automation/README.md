# Evaluation QA — revision control and human release gate

## Problem
An AI evaluation team receives revised review records with duplicate events, disputed scores, incomplete evidence and safety escalations. Auto-approving such records can introduce unreliable labels and bypass adjudication.

## Workflow
A manual trigger runs two synthetic batches through five native n8n Code nodes: fixture intake, latest-revision/deduplication logic, schema validation and rubric scoring, exception routing, then reconciliation and release gate. Latest conflicting records are quarantined rather than silently resolved. Exact duplicate retained revisions collapse; superseded records are not counted as new reviews. A major/critical severity or unverified evidence requires human escalation. The output contains review IDs, scores, reasons and owners—not raw responses.

## Results — actual local native n8n 2.50.18 CLI
Two successful executions, identical final results (verified from n8n SQLite execution data). The independent verification script passed all 25 assertions against the native result.
 
| Batch | Input | Unique | Ready for human sign-off | Edit | Escalate | Quarantine | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| Mixed | 19 | 16 | 4 | 2 | 4 | 6 | HOLD |
| Clean | 3 | 3 | 3 | 0 | 0 | 0 | AWAIT_HUMAN_SIGNOFF |

No record is autonomously approved. No customer data, API credentials, notifications or external writes are used. The workflow remains inactive, and the native GUI was not used. JavaScript task execution succeeded; the optional Python runner was unavailable and not needed. This is a personal synthetic demonstration, not production execution or independently performed candidate work.

## Reproduce
Use a disposable local n8n instance, not a company production instance. Install n8n 2.50.18 with a compatible Node version; import the JSON into the isolated instance; run the workflow manually or execute the server CLI:
 
```bash
n8n import:workflow --input=n8n_advanced_workflow.json
n8n execute --id=ReviewQueueQA001 --rawOutput
node verify.mjs native-run.json
```

The verification script also runs without an argument as a code-node harness. For the native verifier, supply a JSON execution object with data.resultData.runData (the supplied native-run.json is a minimized extract of the actual result with execution metadata and node output, excluding internal resume state). CLI setup/diagnostics may produce log lines before the JSON. See [official CLI documentation](https://docs.n8n.io/hosting/cli-commands/).

## Evidence
- [Importable n8n workflow](n8n_advanced_workflow.json)
- [Synthetic source batches](fixtures.json)
- [Actual native execution register](execution-register.json)
- [Native node execution results](native-run.json)
- [Reconciled output](native-results.json)
- [25 native-result assertions](native-test-log.txt)
- [Verifier](verify.mjs)
- [Code-level harness results](harness-test-log.txt)

## Interview focus
Explain why latest revision wins, why conflicting latest revisions fail closed, why evidence uncertainty is escalated instead of guessed, and how the queue count reconciles to unique review IDs. Discuss how persistent idempotency, authenticated integrations, dead-letter storage and human sign-off could be implemented for production; those are future work, not present capabilities.
