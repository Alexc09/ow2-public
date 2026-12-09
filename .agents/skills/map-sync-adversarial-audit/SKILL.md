---
name: map-sync-adversarial-audit
description: Use when auditing OW2 map-sync edits with source citations.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [overwatch, audit, citations]
    related_skills: [ow-quick-reference-editing]
---

# OW2 map-sync adversarial audit

## When to Use

Use for a row-by-row adversarial review of a map-sync JSONL edit against its source chapter, staged guide, evidence ledger, and audit report.

1. Read the target JSONL rows as `old` → `new`; treat the staged guide and source chapter as independent comparison texts, not proof of each other.
2. Locate and quote the named map ledger. Separate direct source support from editorial inferences and from claims the audit report marks unresolved.
3. For every row, report: preserved support, meaningful loss, unsupported addition, and an exact replacement only when needed. Do not call a concision-only omission a factual error.
4. Give path-and-line citations. Treat a report's `unresolved` and its summary of prior softening/cuts as active constraints, even when an older source chapter is categorical.
5. Prefer qualified wording such as “Blizzard announced” when the ledger has an announcement but the report cannot verify that the change shipped. Preserve concise actionable advice only where a named source supports it.
6. Do not edit the JSONL or guide unless asked; an audit deliverable is findings plus precise repair text.
