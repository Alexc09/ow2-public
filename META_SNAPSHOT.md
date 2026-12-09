# Meta Snapshot: Tank and Damage

## Contents

1. [What the patches actually did (verified against Blizzard's own notes)](#what-the-patches-actually-did-verified-against-blizzards-own-notes)
2. [Tank meta](#tank-meta)
3. [Damage meta](#damage-meta)
4. [What to actually learn if you're climbing](#what-to-actually-learn-if-youre-climbing)
5. [What the project's guides may have gotten wrong or that's changed](#what-the-projects-guides-may-have-gotten-wrong-or-thats-changed)

**As of: September 21, 2026** (research date). Patch anchor: the September 17, 2026 hotfix, layered
on the September 8, 2026 balance patch.

> **Season 5 (6 Oct 2026):** the Season 5 patch reworked Roadhog (Trash Compactor replaced the
> alt-fire, shorter Chain Hook stun, shorter Take a Breather), moved Sombra from Damage to Support,
> added Doctrine (support) and changed Genji, Bastion, Cassidy, Emre, D.Va and Domina. Every tier,
> win rate and ban count below predates that patch. Sombra's damage-role numbers and Roadhog's tank
> numbers describe heroes that no longer exist in that form. No post-patch tier data is recorded
> here yet.

> **Read this warning before anything else.** Tier lists are opinion polls dressed up as rankings,
> aggregate stats lag the newest patch by days to weeks, and pro-play observations reflect maybe a
> few hundred games from a few dozen elite players. Nothing below is "the meta" in any objective
> sense: it's a synthesis of what trackers, guide sites, and pro-play data were saying in the days
> immediately after September 17, 2026. Every claim is labeled with its source and approximate date.
> Where sources disagreed with each other, I say so instead of picking a winner. If you're reading
> this more than a few weeks after the date above, treat everything here as historical context, not
> current advice: go re-run this research.

## What the patches actually did (verified against Blizzard's own notes)

The project's internal notes about the September changes check out against Blizzard's official
patch notes (overwatch.blizzard.com/en-us/news/patch-notes/, retrieved live):

**September 8, 2026 (main patch):**

- D.Va: mech base health 175 → 200 (5v5), confirmed, a straight +25 HP buff.
- Mauga: base armor 150 → 125, confirmed, a straight −25 armor nerf, plus his dual-gun spread got
  worse at range (falloff minimum cut from 15m to 10m) while single-gun spread was reverted to be
  tighter: a mixed but net-negative change for his brawl uptime.
- Winston: Barrier Projector (10s from use, lasts 7s): cooldown cut 12s → 10s but duration cut 8s → 7s, confirmed: faster
  cycling but less shield uptime, exactly the 10s/7s the project notes.
- Zarya: Particle Barrier (self-shield) cooldown 11s → 12s, confirmed. Projected Barrier (the ally
  shield) was left untouched, which Blizzard's own dev comment says is intentional, to push Zarya
  toward shielding teammates rather than farming her own charge.
- Wrecking Ball: Adaptive Barrier major perk duration cut 1.5s → 1s, confirmed.
- D.Mon: first-round nerf, armor 325→300 (6v6 only), Plasma Saber damage 65→60, offset by faster
  Call Mech transform and better Fusion Repeater accuracy at range.

**September 17, 2026 (hotfix, same day as this project's anchor):**

- D.Mon got hit *again*: armor cut further to 275 (5v5) / 250 (6v6), her Focused Fusion perk bullet
  damage cut 45→36, Fusion Repeater damage and cooldown both nerfed. This is the "double-nerfed" the
  project notes describe, and it's real: two separate balance passes nine days apart, both aimed at
  the same hero.

So the project's patch-note anchor is accurate. The open question the trackers below can't yet
answer is how much the September 17 hotfix has actually moved D.Mon's win rate, since most
tier-list snapshots were pulled September 13 or earlier, before that second nerf landed.

## Tank meta

| Source (date) | Read on the tank role |
|---|---|
| Counterwatch Season 4 snapshot (Sep 8, 2026) | D.Mon led tanks at 54.75% over about 88,400 matches. Reinhardt followed at 53.65%; Junker Queen was 53.50%. D.Va was the lowest tank at 45.87%, below Orisa at 46.18%. |
| Counterwatch methodology | These are shrunk 5v5, all-rank, all-game-type community-match rates, not a coach tier list or a pro-play result. |

Two things worth flagging honestly. First, Counterwatch's September 8 snapshot put D.Mon,
Reinhardt and Junker Queen at the top of its tank sample, while D.Va and Orisa were at the bottom.
Second, **D.Va's +25 HP patch buff has not lifted her ladder standing so far.** The September 8
snapshot is a pre-buff baseline, but Counterwatch's 2 Oct 2026 tier list still had her last among
tanks at 45.8%. That's the kind of disconnect a bare patch-notes read would miss.

**Pro play tells a different story.** Using OWCS 2026 Stage 2 hero-ban data (Liquipedia, live
tournament stats, Korea region, largest sample size in this dataset): the most-banned tanks were
**Mauga (22 bans)**, **Sigma (20 bans)**, D.Va (14), Wrecking Ball (11), Zarya (9), Ramattra (9),
Roadhog (7), Hazard (6), Orisa (4). In the smaller NA Stage 2 sample, Sigma and D.Va tied as the
most-banned tanks, with Zarya, Wrecking Ball, Orisa, and Winston seeing occasional bans. Notably,
**Domina and Doomfist barely register in pro ban counts** (D.Mon was not yet released): the heroes topping ladder tier
lists aren't the heroes pro teams are afraid of. A North American regional recap (owtv.gg, Stage 2
week coverage) describes tanks "rotating primarily around Sigma, D.Va, and Zarya," Orisa playtime
rising, and Mauga only just entering the NA rotation this stage, "which differs from the EMEA and
Korea regions, which have been using it much more." A tracked reddit stats thread on the OWCS
bootcamp adds color: "D.Va and Zarya have a similar dynamic, where D.Va gets banned for being meta,
and Zarya gets banned to get rid of D.Va's biggest counter," meaning Zarya's pro value right now is
largely as a D.Va enabler/counter-removal tool, not a standalone pick.

**Dated ladder/pro contrast:** Counterwatch's September 8 snapshot had D.Mon leading its all-rank
tank sample. Liquipedia's earlier Korea Stage 2 table (July 2026) recorded Mauga (22) and Sigma (20) as
the most banned tanks, while Doomfist had 1 ban and D.Mon, released 11 August, was not yet playable. That is a useful contrast between this
tracker snapshot and one pro event, not proof that any hero is inherently weak or strong in
coordinated play.

**Pro-ban signal:** Mauga and Sigma drew the most Korea Stage 2 tank bans. Ban counts show what
teams removed in that event; they do not establish a ladder ranking or the reason for a ban.

## Damage meta

| Source (date) | Read on damage |
|---|---|
| Counterwatch Season 4 snapshot (Sep 8, 2026) | Torbjörn led damage at 55.93%; Symmetra was 54.88%; Mei was 53.13%. Sojourn was last at 45.91%. |
| Counterwatch methodology | This was a shrunk 5v5, all-rank, all-game-type community-data snapshot, not a Mobalytics-style editorial tier list. |

Counterwatch's September 8 snapshot put Sojourn last among damage heroes at 45.91%. That is a
dated all-rank community-data result, not a verdict on her ceiling or a comparison with a verified
editorial tier list. Don't take one aggregate number at face value without checking its date, rank
filter and methodology.

Freja was directly nerfed on September 8 (Revdraw Crossbow damage 30→28, Take Aim explosion damage
80→75, and her damage-refund perk cut from 8 to 5 bolts) after "recent changes have significantly
increased [her] damage output," per Blizzard's own patch notes. A fetched post-patch editorial
tier list was not available here, so this record does not claim where the nerf left her.

**Pro play:** an OWCS 2026 bootcamp thread called Vendetta "far and away the most banned DPS" and
said Cassidy was banned to facilitate big dives. Korea Stage 2's recorded overall bans were Bastion
27, Pharah 20, Vendetta 17 and Sojourn 11. These are event-specific ban observations, not a tier
list, a reason for each ban, or a verdict on solo-queue strength.

**Pro-ban signal:** Bastion, Pharah and Vendetta drew notable Korea Stage 2 bans. Compare event bans
with a current rank-filtered ladder source before turning them into pick advice.

## What to actually learn if you're climbing

Use the dated observations above as prompts to check a current source, not a hero-pool prescription:

- **Tank:** September 8's Counterwatch snapshot had D.Mon first and D.Va last among tanks. The
  September 17 D.Mon hotfix makes that earlier snapshot particularly stale for her.
- **Damage:** September 8's snapshot had Sojourn last among damage heroes; Korea Stage 2 ban counts
  are a separate pro-event signal. Check your rank, map and matchup before treating either as a main
  recommendation.
- **Recently changed picks:** D.Mon was changed on September 8 and 17; Freja was nerfed on September
  8. Re-check a current source before making either a long-term meta bet.

## What the project's guides may have gotten wrong or that's changed

- **Season 5 (6 Oct 2026) supersedes this snapshot for Roadhog and Sombra.** Treat every Roadhog
  ban or win rate above as pre-rework history, and read Sombra as a support from now on
  (`META_SNAPSHOT_SUPPORT.md`).

- The project's own patch-anchor notes (D.Mon double-nerf, D.Va +25 HP, Mauga armor −25, Winston
  10s/7s, Zarya 12s barrier, Wrecking Ball perk 1.5→1s) all check out against Blizzard's official
  notes: no correction needed there.
- If the project's guides describe D.Va as a strong or recommended tank pick because of the +25 HP
  buff, soften that claim. Counterwatch had her last among tanks both before the buff (September 8
  snapshot) and after it (2 Oct 2026 tier list, 45.8%).
- If the project's guides treat tier lists as a single settled ranking, present dated aggregate
  tracker results as one input, not flat facts or a substitute for rank, map and matchup context.
- I could not find a creator video (Kajor, Spilo, KarQ, Awkward, Samito, Emongg, Flats) published
  after the September 8/17 patches with an explicit tank or DPS tier list reacting to these specific
  changes: searches surfaced older or undated videos from these creators. If the project cites a
  specific creator take on the current patch, verify the video's upload date before trusting it; I
  did not find one recent enough to cite with confidence here.
- Official ladder ban-rate data is live: Blizzard's Hero Statistics page shows competitive ban rates
  filtered by rank, map and region. The May 2025 "Weekly Recall: Hero Bans" dev blog was a one-off
  article, so check the Hero Statistics page rather than citing it. The OWCS Liquipedia ban tables
  used in this snapshot reflect elite pro play, not ladder ban behavior, and the two are not
  interchangeable.
