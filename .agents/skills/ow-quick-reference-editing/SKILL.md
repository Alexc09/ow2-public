---
name: ow-quick-reference-editing
description: Use when editing ow2 QUICK_REFERENCE.md style tight docs.
---

# Editing QUICK_REFERENCE.md (ow2 corpus)

This file is read in-queue on a phone/monitor between matches, scanned with Ctrl-F.
Every line must act on in one horizontal pass. Cap growth at ~250 lines; cut the
weakest material rather than blow past it.

## Verifying numbers
Source of truth for hero/ability numbers is `source/heroes/NN-<hero>.md` (tank/DPS)
and `source/support/<hero>.md` (support), anchored to whatever patch date the corpus
header states. Cross-check every cooldown/stat claim in QUICK_REFERENCE.md against
the corresponding source file with search_files (grep the ability name) before
trusting it — do not assume prior numbers are stale just because the task says to
verify; they are often already correct, and the report should say so explicitly
rather than inventing a change.

## a)/b) inline enumeration
Apply ONLY where multiple options are genuinely parallel and interchangeable (modes,
triggers, per-side variants of one decision) — e.g. "Escort: a) attack makes ground
ahead of cart, b) defense holds chokes". Do NOT apply to sequential fight-phase lists
or single-idea bullets. A useful test: if you can freely reorder a) and b) without
changing meaning, it fits; if b) depends causally on a), it's a sequence (use an
arrow or plain prose instead).

## Internal links
Every internal Markdown link must resolve. GitHub-style anchors are the heading
text lowercased, punctuation stripped, spaces to hyphens (e.g. "## D.Va" -> `#dva`,
"## Positioning, Angles and Rotations — the Skill..." -> the long hyphenated form).
Verify by grepping the target file for `^## <Heading>$` with search_files — do not
guess the anchor. When a companion file (e.g. ow_tips_v2.md) was "rewritten today"
per task instructions, its hero-section anchors may have moved; always re-grep
rather than trusting the anchor already in QUICK_REFERENCE.md.

## House style reminders
- Cooldowns in ROUND brackets (14s), never [14s].
- Zero em-dashes in this file; use comma/colon/period, or a plain hyphen for a
  trailing caveat.
- Boundary conditions ("not for", "unless", "provided") are half the tip, never trim.
- After any heading-count claim (e.g. "Top N Most Common Mistakes"), recount the
  actual list items and fix N if they drift.
