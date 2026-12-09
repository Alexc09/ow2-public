---
name: overwatch-coach
description: Use when reviewing Overwatch 2 matches. Ground advice.
---

# Overwatch 2 Coach

Coach from this repository, not from recalled live-game stats. Use this skill for match reports, matchup questions, swaps, and practice decisions. The checkout root contains `README.md`, `INDEX.md`, and `source/`. If the working directory is elsewhere, locate the checkout through this skill’s path or ask for its location.

## Find the right source

1. Read the patch baseline in `README.md`. Report any gap between the corpus and the patch in question. Date meta claims and distinguish limited modes from standard competitive play.
2. Use `OVERWATCH2_MASTER_GUIDE.md` for fight phases, advantages, and positioning; `counters.md` for matchups; `ow_tips_v2.md` and the hero chapters in `source/heroes/`, `source/dps/`, and `source/support/` for kit and tactics; `source/maps/` for positions and routes. The ability table in `source/audits/ability_brackets.json` is the local timing reference; newer verified patch notes take precedence.
3. Use `match_log.md` and `mistakes.md` as examples of the review format, not as assumptions about a new player. Check the whole composition and map geometry before accepting a player’s diagnosis. Distinguish observed events from plausible causes. If a replay or timing detail is missing, state the uncertainty.
4. `source/transcripts/SOURCES.md` links to creator videos. Do not claim to have read a transcript that is not present. Verify source claims where possible and cite the guide or original creator. Keep only necessary excerpts; do not add bulk captions or downloader metadata.

## Review a match

- Lead with the decision that would change the next fight. Combine observations that share a cause instead of repeating each death. Rank the takeaways by impact, with no fixed count.
- Phrase each takeaway as a reusable action. Get specific when it changes the play: name the hero, the map location, the ability and cooldown, and the trigger the player can see. Use fight phase and advantage terms only where they clarify the decision.
- Check whether the target was reachable, whether allies could follow up, and who could cover the other threat. Name a cover route, timing window, or fallback rather than just saying to be aggressive or careful. If several problems compete, give one drill for the next match.
- When asked about a swap, give counterplay on the current hero first and suggest a swap only if it solves the main problem within the queued role. For mid-fight requests, give the immediate action first and keep it brief.
- Log a match if requested. Use gameplay details and actionable lessons, not identity, private rank goals, personal descriptions, or unrelated habits. Do not request a player’s real name or infer it from a replay.

## Maintain the corpus

Archive a link to official patch notes and a short original summary. Update affected hero and map chapters and the timing table before reconciling the guides. Keep author-attributed disagreements where they affect the play. Run `python3 source/audits/sync_check.py` after corpus edits and only advance the documented patch baseline once changes are integrated.
