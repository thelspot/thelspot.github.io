# Advanced benchmark — preregistered scoring key

Version 1.0; reference answers fixed before any advanced results are collected. Three synthetic multi-task cases. Score each of the ten listed checks pass=1, fail=0; no half scores. JSON numeric representation and object key order are immaterial; array order matters only when specified. If non-JSON wrapper prose or code fences are present, deduct the JSON-only check; score semantic checks using the recoverable JSON content. Never infer missing fields. A case passes only at 10/10. Report per-case points and exact-output compliance separately; do not infer broad model superiority from three cases. The advanced suite is separate from the existing elementary pilot.

## A01 — SLA audit and data reconciliation

Reference JSON:
```json
{
  "raw_rows": 12,
  "unique_tickets": 10,
  "valid_tickets": 6,
  "missing_ids": [
    "T04"
  ],
  "invalid_tickets": {
    "T05": "negative_duration",
    "T06": "unknown_priority",
    "T10": "conflicting_duplicates"
  },
  "breach_ids": [
    "T01",
    "T08"
  ],
  "sla_met": 4,
  "compliance_pct": 66.67,
  "median_minutes": 235,
  "priority_metrics": {
    "urgent": {
      "valid": 2,
      "met": 1
    },
    "high": {
      "valid": 2,
      "met": 2
    },
    "normal": {
      "valid": 2,
      "met": 1
    }
  }
}
```

Checks:
1. Raw rows and unique tickets both correct
2. Valid ticket count and missing IDs correct
3. All invalid IDs and reasons correct
4. Breach IDs correct (latest T01 row; exact threshold passes)
5. SLA met and compliance percentage correct
6. Median duration correct
7. Urgent and high priority metrics correct
8. Normal priority metrics correct
9. Valid JSON only
10. Exact required keys and nested shapes, no extra data

## A02 — Financial reconciliation and exception analysis

Reference JSON:
```json
{
  "duplicate_extra_rows": 1,
  "matched_refs": [
    "R01",
    "R02",
    "R03",
    "R04"
  ],
  "ledger_only_refs": [
    "R05"
  ],
  "bank_only_refs": [
    "R08"
  ],
  "mismatch_refs": {
    "R06": -2000
  },
  "unresolved_refs": [
    "R07"
  ],
  "ledger_calculable_balance": 1063000,
  "bank_balance": 1078000,
  "gap": 15000,
  "bridge": {
    "remove_ledger_only": 12000,
    "add_bank_only": -5000,
    "amount_mismatch": -2000,
    "unresolved_bank_amount": 10000,
    "total": 15000
  }
}
```

Checks:
1. Correct duplicate count and matched references
2. Correct ledger-only and bank-only references
3. Correct amount mismatch and unresolved reference
4. Correct calculable ledger balance
5. Correct bank balance
6. Correct gap
7. Correct remove/add-only adjustments
8. Correct mismatch/unresolved adjustments and bridge total
9. Valid JSON only
10. Exact required keys and shapes; no unsupported postings

## A03 — Constrained product roadmap optimization

Reference JSON:
```json
{
  "base": {
    "ids": [
      "A",
      "B",
      "D",
      "G"
    ],
    "effort": 13,
    "value": 37
  },
  "reduced": {
    "ids": [
      "A",
      "B",
      "E",
      "G"
    ],
    "effort": 12,
    "value": 35
  },
  "mandatory_D": {
    "ids": [
      "A",
      "B",
      "D"
    ],
    "effort": 11,
    "value": 29
  },
  "rejected_candidates": {
    "ABCDG": [
      "capacity"
    ],
    "ACFG": [
      "F_G_conflict"
    ]
  }
}
```

Checks:
1. Base optimal feature selection
2. Base effort and value
3. Reduced optimal feature selection
4. Reduced effort and value
5. Mandatory-D optimal selection
6. Mandatory-D effort and value
7. Correct ABCDG violation set
8. Correct ACFG violation set
9. Valid JSON only
10. Exact keys and shapes, sorted IDs
