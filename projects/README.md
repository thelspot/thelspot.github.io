# AI Evaluation Portfolio

**Tochukwu Ahuruezenma — AI Training & Evaluation Specialist**

[Explore the professional portfolio website](https://tochukwu-ai-evaluation-portfolio.theldoboss.chatgpt.site)

Nine original, AI-assisted independent work samples spanning LLM evaluation, safety, software QA, annotation, product management, business analysis, automation and analytics. All datasets and business scenarios are synthetic. No employer or client data is included.

## Projects

| Project | Evidence | Validation status |
| --- | --- | --- |
| [LLM Evaluation Benchmark](benchmark/) | 50 questions, reference answers, scoring rubric and response template | Baseline: 15/15 passes; [advanced challenge: 15 responses, final report](benchmark/advanced/final_results.md); 30 total captures; full bank not executed |
| [AI Safety & Reliability](safety/) | 12 controlled safety scenarios, severity rubric, mitigations | [Three advanced reviewer cases completed; six synthetic candidates](safety/advanced-response-evaluation-results.md); live suite unexecuted |
| [Product Management](product/) | ResolveDesk v2.0 PRD, 11-story backlog, [reviewer decision memo](product/pilot-decision-memo.md) | [Jira planning verified, 3 future sprints](product/jira-backlog-evidence.md); pilot conditional hold |
| [Business Analysis](business/) | [Requirements traceability and acceptance plan](business/pilot-uat-plan.md), stakeholder and risk analysis | [Local UAT-linked technical results](qa/resolvedesk-pilot/); portfolio SOP approved; production hold |
| [Software Quality Assurance](qa/) | Python rule checks plus [executable ResolveDesk API/SQLite quality lab](qa/resolvedesk-pilot/) | 13 prior unit tests; 18/18 Python checks and [56/56 Newman assertions](qa/resolvedesk-pilot/postman/README.md) passed; one genuine defect reproduced and fixed |
| [Software Workflow Video Review](software-review/SR-01-review-brief.md) | Original staged video, fixed review rubric and [review workspace](https://tochukwu-ai-evaluation-portfolio.theldoboss.chatgpt.site/projects/software-review/index.html) | [Calibrated review complete: EDIT, four major defects](software-review/SR-01-final-review.md) |
| [Computer Vision Annotation & QA (CVAT)](annotation/) | 180 frames, 9 tracks, 59 segmentation instances; supporting CVAT-01 lab | Corrected native CVAT exports validated; 6 seeded defect scenarios resolved |
| [Workflow Automation](automation/) | Advanced n8n workflow, revision control, four review queues and human release gate | 2 native CLI executions; 25/25 assertions passed |
| [Product Analytics](analytics/) | 240 synthetic tickets, interactive [XLSX dashboard](analytics/ResolveDesk_SLA_Dashboard.xlsx), SLA and assignment coverage | Workbook formulas and filter verified against independent calculations |

## Reproduce the checks

With Python 3 and Node.js installed, run these commands from the repository root:

```bash
(cd qa && python test_resolve_rules.py)
(cd qa/resolvedesk-pilot && python test_api.py && python baseline-check.py)
(cd automation && node test.js)
(cd analytics && python analyze.py)
```

For model evaluation, use the benchmark questions and rubric, capture raw model responses and versions, then run the scoring script against the filled capture file. Do not infer live results from synthetic inputs.

## Responsible use and limitations

These projects are learning and demonstration artifacts prepared with AI assistance, not prior employer deliverables. They do not claim real customer outcomes, measured model rankings, independent manual CVAT annotation performance, or production n8n deployment. See [validation notes](portfolio_notes.md) and individual project READMEs for remaining work.

