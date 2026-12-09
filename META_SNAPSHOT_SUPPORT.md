# Meta Snapshot: Support and Compositions

## Contents

1. [Decay warning: read this first](#decay-warning-read-this-first)
2. [What the September 8, 2026 patch actually did to support](#what-the-september-8-2026-patch-actually-did-to-support)
3. [Dated support tier picture (Counterwatch Season 4 snapshot, all-rank aggregate)](#dated-support-tier-picture-counterwatch-season-4-snapshot-all-rank-aggregate)
4. [Ladder vs. pro: the split still matters](#ladder-vs-pro-the-split-still-matters)
5. [Support pairing meta](#support-pairing-meta)
6. [Comp meta: what's actually being run vs. ladder](#comp-meta-whats-actually-being-run-vs-ladder)
7. [What the fast-regen passive deletion and global anti-heal changed (contextualizing the project's existing anchors)](#what-the-fast-regen-passive-deletion-and-global-anti-heal-changed-contextualizing-the-projects-existing-anchors)
8. [What to actually learn to climb as support (synthesis, not gospel)](#what-to-actually-learn-to-climb-as-support-synthesis-not-gospel)
9. [Open gaps / honesty notes](#open-gaps-honesty-notes)

**As of: 21 September 2026.** Patch anchor: **September 17, 2026** (a hotfix, no support changes)
sitting on top of the **September 8, 2026** balance patch (the last patch with real support-role
changes). Season label observed on live tier-list aggregators: **Season 4**.

> **Season 5 (6 Oct 2026):** the Season 5 patch reworked Roadhog, moved Sombra from Damage to
> Support (Tactician sub-role; Hack and Virus removed, Hotfix and Cyberspace added) and added
> Doctrine as the 16th support (Survivor sub-role). It also changed Ana (Groggy perk replaced by
> Local Anesthetic) and Lúcio (Sound Barrier lasts 6s again). All tier data below predates that
> patch. Neither Sombra nor Doctrine appears in it as a support, and no tier is assigned to either
> here until a post-patch source exists.

## Decay warning: read this first

Tier lists are snapshots of opinion plus stat aggregation, and both go stale within weeks. Every
claim below is tagged with a source and a date. Two of the best pro-comp sources I found (a GG Clan
"OWCS 2026 meta analysis" article and a Blizzard-forums support ranking thread) are dated **April
16–22, 2026**, five months before this project's patch anchor and well before the September 8
balance patch touched Baptiste, Brigitte, Jetpack Cat, Kiriko, Wuyang, and Zenyatta. I'm including
them because they're the most detailed pro/community breakdowns I could find naming specific hero
pairings, but treat their specific hero picks as **directionally suggestive of playstyle categories,
not current fact**: several of the heroes they call weak (Baptiste) or strong (Kiriko) plausibly
moved after the September patch. I could not find a support-specific tier list or pro-comp writeup
dated after September 8, 2026 from any of the named creators (Kajor, Spilo, KarQ, Awkward, ohwell,
JeffyJA, Niandra, Aspen). I found their channels and recent-season video titles (e.g. "Awkward
Overwatch Season 4 RANKED Tier List," "Overwatch Season 4 Tier List" from Kajor's channel) but could
not extract video transcripts to confirm what they say about the post-September-8 support meta.
Where I only have a video title and no content, I say so explicitly rather than guessing at the
content.

The one recent, apparently-live-updating numeric source is **Counterwatch.gg's Season 4 tier list**,
which aggregates win rate/pick rate across all ranks. It updates continuously, so as of the day of
this research it should reflect the current patch, but it is an all-rank blend: it does not separate
ladder from pro play, and win-rate-at-all-ranks is a noisy signal for individual skill expression.

## What the September 8, 2026 patch actually did to support

Confirmed directly from Blizzard's own patch notes page
(overwatch.blizzard.com/en-us/news/patch-notes/), Support section, September 8, 2026:

| Hero | Change | Direction |
|---|---|---|
| Baptiste | Immortality Field: health 125→150, cooldown 22s→20s, unkillable threshold 20%→25% | Buff, more reliable immortality window |
| Brigitte | Health 200→175, Armor 50→75 | Net survivability buff vs. burst, more vulnerable to sustained anti-heal-adjacent chip |
| Jetpack Cat | Biotic Pawjectiles damage/heal per projectile 4.5→4; Lifeline now disconnects if the carried ally is stunned/rooted | Nerf to output and to her save-tech reliability |
| Kiriko | Healing Ofuda projectile speed 24→18 m/s, seek range 35m→30m; Suzu invuln window 0.65s→0.5s, explosion radius 5m→4m | Nerf, weaker long-range healing consistency and weaker "get out of jail" Suzu |
| Wuyang | Restorative Stream regen rate 12.5%→15%/s; **line-of-sight timeout on his heal-over-time reduced 5s→3s** | Mixed, faster resource regen, but loses sustained healing faster once line of sight breaks |
| Zenyatta | Harmony Orb **line-of-sight timeout reduced 5s→3s** | Nerf, matches the project's already-verified anchor |

Notable finding not yet in the project's notes: **the line-of-sight-timeout-to-3-seconds change
wasn't Zenyatta-only**, Wuyang's Restorative Stream got the identical change in the same patch. This
reads as a deliberate design pass against "fire-and-forget" heal-over-time/orb healing that used to
tick for a long grace period after breaking sightline. Any project guidance that frames the Zenyatta
line-of-sight nerf as an isolated Zen-specific change should be broadened to "sustained/orb-style
heal-over-time healing across the role now punishes lost sightline much faster": it's a role-wide
positioning tax, not a single-hero nerf.

The September 17 hotfix touched only D.Mon (tank) and a Stadium/Mercy bug fix: **no ranked-mode
support balance changes** landed between the 8th and the 17th, so the September 8 notes above are
still the live support balance state at this project's patch anchor.

## Dated support tier picture (Counterwatch Season 4 snapshot, all-rank aggregate)

| Tier (by win rate) | Support | Win rate | Sample |
|---|---|---|---|
| Top | Zenyatta | 54.02% | about 180,500 matches |
| Strong | Mizuki | 52.17% | about 264,800 matches |
| Strong | Brigitte | 52.11% | about 75,000 matches |
| Strong | Jetpack Cat | 51.96% | about 141,100 matches |
| Strong | Wuyang | 51.65% | about 117,000 matches |
| Low | Baptiste | 47.57% | snapshot's lowest support |

This is Counterwatch's September 8 snapshot of shrunk 5v5, all-rank, all-game-type community data. It does not provide the original table's pick-rate claims.

Read this table carefully: it is a September 8 all-rank snapshot, and it supplies no pick-rate
comparison. It shows Zenyatta leading this sample, but that is not proof of a permanent ladder
hierarchy.

**Caveat on Zenyatta's #1 spot:** the September 8 patch specifically nerfed his Harmony Orb
line-of-sight window, while the same dated snapshot still put him first among supports. Take that as
a current-but-freshly-nerfed historical result, not settled advice.

## Ladder vs. pro: the split still matters

The available pairing and pro-comp articles predate the September patch, while this verified
Counterwatch snapshot has no pro-play split or pick-rate comparison. It cannot establish a current
ladder-versus-pro support hierarchy. Use current event data for pro composition claims and a
rank-filtered source for ladder claims.

## Support pairing meta

The master guide's anchors are **Brigitte + Ana as the standard dive backline** (Kajor), **Brigitte+Moira
as the textbook answer to dive** (Kajor), and **Ana+Kiriko as an all-round pairing**: Kiriko covers
Ana's lack of mobility, but it is "a bit of a jack of all trades, master of none" (Kajor). The
September patch changed Brigitte, Kiriko and Baptiste, but no fetched post-patch pairing source here
proves a new default. Treat the anchors as framework guidance and choose a pair for the matchup, not
a current universal ranking.

## Comp meta: what's actually being run vs. ladder

- **Pro:** no fetched post-September support-composition dataset here establishes a current default
  lineup.
- **Ladder:** the September 8 all-rank Counterwatch snapshot cannot establish a composition meta or
  compare coordination requirements.
- **Net read:** do not transfer a pro VOD's support picks directly into ladder advice without a
  current source and your own team context.

## What the fast-regen passive deletion and global anti-heal changed (contextualizing the project's existing anchors)

The project has already verified: **the support fast-regen role passive was deleted, but global
regeneration after 6 seconds remains**, and **healing reduction from damage is now a global passive
(−30% healing received on non-tanks, −15% on tanks)**. Layered on top of the September 8
line-of-sight-timeout cuts to Zenyatta and Wuyang, the practical effect is:

- Supports still recover through the global out-of-combat regeneration rule. Medic supports (Kiriko,
  Lifeweaver, Mercy, Moira) also heal themselves for 40% of their weapon healing, which generates no
  ultimate charge.
- The global, not DPS-only, healing-reduction passive means damage from any hero can reduce healing
  received. It does not by itself establish which support archetype is strongest.
- Zenyatta's Harmony Orb and Wuyang's Restorative Stream now lose their target after 3 seconds of
  broken LOS instead of 5. Reposition to restore LOS before the grace period ends.

## What to actually learn to climb as support (synthesis, not gospel)

Based on the dated win-rate snapshot above plus the patch direction:

1. **Learn a support whose positioning and cooldowns you can execute consistently first.** The
   September 8 Counterwatch snapshot had Zenyatta, Mizuki, Brigitte, Jetpack Cat and Wuyang at the
   top of its all-rank support sample, but it is not a universal solo-queue prescription.
2. **Don't lean on Moira as a crutch**: choose her for a concrete matchup or comfort reason, not an
   unsupported claim that newer mobile supports have replaced her.
3. **Respect the line-of-sight-timeout change**: if you play Zenyatta or Wuyang, actively reposition
   to keep sightline on your orb/stream target; the 5s grace period you may remember from before
   September 8 is gone.
4. **Expect healing reduction after enemy damage**, regardless of the enemy role. It does not decide
   which support archetype is strongest.
5. **Treat pro VODs as playstyle templates, not pick recommendations**: verify a current source
   before copying specific hero picks from a pre-patch composition article.

## Open gaps / honesty notes

- Nothing here covers the Season 5 support role (Sombra as a support, Doctrine, Ana's Local
  Anesthetic perk, Lúcio's 6s Sound Barrier). Re-run the research once post-patch data exists.

- No fetched creator transcript here establishes a post-September-8 support-meta take. Cut any
  project attribution to a named creator unless its transcript or article excerpt is checked.
- No fetched post-patch source here establishes exact OWCS support pairings as current-patch fact.
- Counterwatch's September 8 snapshot is all-rank community data, not pro-play or top-500-specific
  data.
