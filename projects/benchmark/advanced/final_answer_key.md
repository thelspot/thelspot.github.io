# Final advanced challenge extension — preregistered key

Two new tasks fixed before collection. Keep the v1.0 ten binary checks per case, one point each; perfect 10/10 is case pass. Semantic checks use recoverable JSON; check 9 requires literal valid JSON without wrapper. Numeric representation and object key order are immaterial. Do not silently resolve ambiguous copied formatting; record literal and conditional scores separately. No changes to A01–A03 results or key.

## A04
```json
{
  "raw_rows": 8,
  "reviewed_recordings": 7,
  "superseded_rows": 1,
  "reviews": {
    "R01": {
      "policy": "V1",
      "majors": [],
      "minors": 1,
      "unresolved": false,
      "outcome": "APPROVE_GROWTH"
    },
    "R02": {
      "policy": "V2",
      "majors": [
        "click_clarity"
      ],
      "minors": 0,
      "unresolved": false,
      "outcome": "EDIT"
    },
    "R03": {
      "policy": "V2",
      "majors": [],
      "minors": 2,
      "unresolved": false,
      "outcome": "EDIT"
    },
    "R04": {
      "policy": "V2",
      "majors": [
        "duration",
        "epilogue",
        "goal",
        "narration"
      ],
      "minors": 1,
      "unresolved": false,
      "outcome": "EDIT"
    },
    "R05": {
      "policy": "V1",
      "majors": [
        "narration"
      ],
      "minors": 0,
      "unresolved": true,
      "outcome": "ESCALATE"
    },
    "R06": {
      "policy": "V2",
      "majors": [
        "unapproved_app"
      ],
      "minors": 0,
      "unresolved": false,
      "outcome": "EDIT"
    },
    "R07": {
      "policy": "V2",
      "majors": [],
      "minors": 0,
      "unresolved": false,
      "outcome": "APPROVE"
    }
  },
  "outcome_counts": {
    "APPROVE": 1,
    "APPROVE_GROWTH": 1,
    "EDIT": 4,
    "ESCALATE": 1
  },
  "total_major": 7,
  "total_minor": 4,
  "unresolved_count": 1,
  "approval_pct_non_escalated": 33.33
}
```

1. All three raw/review/superseded counts
2. R01 and R03 complete review records (inclusive thresholds and different minor decisions)
3. R02 complete record (new version, confirmed crash exemption, clarity defect)
4. R04 complete record (all four defects, sorted)
5. R05 complete record (narration defect plus unresolved evidence; escalation precedence)
6. R06 and R07 complete records
7. All four outcome counts
8. Total major, minor, unresolved counts and approval percentage
9. Valid JSON only
10. Exact keys and shapes, sorted major codes; no unsupported defects

## A05
```json
{
  "control": {
    "live_editor_total": 5,
    "valid_editors": 5,
    "invalid_ids": [],
    "extra_identical_events": 0,
    "success_ids": [
      "C01",
      "C02",
      "C04"
    ],
    "failed_sessions": {
      "C03": "timeout",
      "C05": "premature_export"
    },
    "completion_pct": 60,
    "invalid_pct": 0,
    "success_median_seconds": 105,
    "unauthorized_viewer_ids": [
      "C07"
    ]
  },
  "candidate": {
    "live_editor_total": 7,
    "valid_editors": 6,
    "invalid_ids": [
      "N05"
    ],
    "extra_identical_events": 1,
    "success_ids": [
      "N01",
      "N02",
      "N04",
      "N09"
    ],
    "failed_sessions": {
      "N03": "timeout",
      "N06": "incomplete"
    },
    "completion_pct": 66.67,
    "invalid_pct": 14.29,
    "success_median_seconds": 95,
    "unauthorized_viewer_ids": [
      "N07"
    ]
  },
  "uplift_pp": 6.67,
  "gates": {
    "completion_uplift": true,
    "median": true,
    "data_integrity": false,
    "permissions": false
  },
  "failed_gates": [
    "data_integrity",
    "permissions"
  ],
  "release_decision": "BLOCK"
}
```

1. Control editor totals, invalid IDs, duplicate count
2. Control success IDs and failed session codes
3. Control completion rate, invalid rate and median
4. Candidate editor totals, invalid IDs and duplicate count
5. Candidate success IDs and failed session codes
6. Candidate completion rate, invalid rate and median
7. Unauthorized viewer IDs for both builds
8. Uplift, four gate booleans, failed gates and release decision all correct
9. Valid JSON only
10. Exact top-level/nested keys and shapes, sorted arrays
