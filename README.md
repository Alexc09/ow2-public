# Overwatch 2 coaching toolkit

Guides, match examples, and agent skills for Overwatch 2. Start with [INDEX.md](INDEX.md) for a reading order or [QUICK_REFERENCE.md](QUICK_REFERENCE.md) between matches.

**Gameplay patch baseline: 6 October 2026 (Season 5).** See the [patch summary and Blizzard notes](source/patch_notes/README.md). Later game updates are not reflected. September meta and map-stat snapshots are historical, and the tank map appendix does not cover Grímsvötn. Check a file’s last edit with `git log -1 --format='%as %h %s' -- path/to/file`. A documentation commit does not change the gameplay baseline.

## Files at the top level

| File | Contents |
| --- | --- |
| [INDEX.md](INDEX.md) | Reading order and known coverage gaps. |
| [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | Fight checks, comps, matchup decisions, and cooldowns. |
| [ow_tips_v2.md](ow_tips_v2.md) | Hero playstyles, ability use, matchups, perks, and map calls. |
| [counters.md](counters.md) | Who counters each hero and what to do without swapping. |
| [ULTIMATES_REFERENCE.md](ULTIMATES_REFERENCE.md) | Ultimate combos, timing, and denial. |
| [OVERWATCH2_MASTER_GUIDE.md](OVERWATCH2_MASTER_GUIDE.md) | Strategy, positioning, team comps, and common terms. |
| [OVERWATCH2_TANK_GUIDE.md](OVERWATCH2_TANK_GUIDE.md), [OVERWATCH2_DAMAGE_GUIDE.md](OVERWATCH2_DAMAGE_GUIDE.md), [OVERWATCH2_SUPPORT_GUIDE.md](OVERWATCH2_SUPPORT_GUIDE.md) | Role fundamentals and detailed hero chapters. |
| [OVERWATCH2_MAP_GUIDE.md](OVERWATCH2_MAP_GUIDE.md) | Attack and defence plans by map and stage. |
| [META_SNAPSHOT.md](META_SNAPSHOT.md), [META_SNAPSHOT_SUPPORT.md](META_SNAPSHOT_SUPPORT.md) | Dated meta snapshots for tanks, DPS, supports, and compositions. |
| [CLIMBING_ROADMAP.md](CLIMBING_ROADMAP.md), [training_routine.md](training_routine.md), [training_scenarios.md](training_scenarios.md) | Practice planning, drills, and situations to diagnose. |
| [HEROES_TO_LEARN.md](HEROES_TO_LEARN.md) | An example hero pool and a matchup-based learn order. |
| [match_log.md](match_log.md), [mistakes.md](mistakes.md) | Past match takeaways and examples of recurring gameplay mistakes. |
| [vod_lessons.md](vod_lessons.md) | Lessons from coaching videos and VODs, with citations. |

## Source material

- [Hero chapters](source/heroes/), [damage chapters](source/dps/), [support chapters](source/support/), and [map chapters](source/maps/) sit behind the guides. See also the [tank fundamentals](source/00-fundamentals.md), [tank map appendix](source/16-maps-appendix.md), and [working tips](source/tips/).
- The [creator source index](source/transcripts/SOURCES.md) links to original videos. Some guides name caption files as source labels; the files themselves are not included. Neither are raw download metadata, cached wiki dumps, or private research briefs.
- [Audits](source/audits/) contains the [ability timing table](source/audits/ability_brackets.json) and consistency scripts. Run `python3 source/audits/sync_check.py` from the repo root after editing. It checks for internal inconsistencies, not live patch accuracy.

## Agent skills

The skills are ordinary Markdown files in [`.agents/skills/`](.agents/skills/):

- [overwatch-coach](.agents/skills/overwatch-coach/SKILL.md): grounded gameplay advice and concise match reviews.
- [ow-quick-reference-editing](.agents/skills/ow-quick-reference-editing/SKILL.md): editing and fact-checking the quick reference.
- [map-sync-adversarial-audit](.agents/skills/map-sync-adversarial-audit/SKILL.md): reviewing map edits against supplied sources and evidence.

In Hermes Agent, run `hermes skills trust` from the checkout root in the profile you want to use, then start a session there. Other agents can load the Markdown directly. This checkout does not install anything globally. See the [Hermes skill docs](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills).
