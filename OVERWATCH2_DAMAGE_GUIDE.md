# Overwatch 2 — Damage Guide

*Patch 17 Sept 2026. Revised with creator-video research: 82 distinct creators across 305
transcripts (Kajor, Spilo, KarQ, Awkward, Ants, Temporal, Questron, redeznt, JeffyJA, Niandra,
ChoiceOW, NerdBrain and others). Numbers are wiki/patch-verified; technique is creator-sourced.*

*Season 5 sync (6 Oct 2026 patch): Genji, Bastion, Emre and Cassidy numbers updated. Sombra moved to the Support guide on 6 Oct 2026.*

*Companion files: `OVERWATCH2_MASTER_GUIDE.md` (how the game is won), `ow_tips_v2.md`
(point-form tips), `counters.md` (who to swap to mid-match).*

---

## Contents

1. [Part I. Damage Fundamentals](#part-i-damage-fundamentals)
2. [Anran](#anran)
3. [Ashe](#ashe)
4. [Bastion](#bastion)
5. [Cassidy](#cassidy)
6. [Echo](#echo)
7. [Emre](#emre)
8. [Freja](#freja)
9. [Genji](#genji)
10. [Hanzo](#hanzo)
11. [Junkrat](#junkrat)
12. [Mei](#mei)
13. [Pharah](#pharah)
14. [Reaper](#reaper)
15. [Shion](#shion)
16. [Sierra](#sierra)
17. [Sojourn](#sojourn)
18. [Soldier: 76](#soldier-76)
19. [Symmetra](#symmetra)
20. [Torbjörn](#torbjörn)
21. [Tracer](#tracer)
22. [Vendetta](#vendetta)
23. [Venture](#venture)
24. [Widowmaker](#widowmaker)

---

## Part I — Damage Fundamentals

### What the role actually does

Damage does not exist to "get kills." Kills are a side-effect of a resource fight the role wins upstream: space, the master guide's real win condition. Every Overwatch 2 fight is a contest over who is allowed to stand where, and the damage role is the instrument that makes standing in a given spot cost health. A tank without a DPS behind it is a slow-moving hitbox: it can hold a choke, but it cannot punish anyone for stepping wide of that choke, and enemies will simply walk around it. The two damage slots exist to cover everything the tank's frontal presence doesn't: the angles the shield doesn't block, the flank the barrier doesn't cover, the backline the tank can't reach without dying. If you finish a fight with five kills but your team lost the fight for map control, you did not do your job. If you finish with zero kills but the enemy support duo played twenty meters further back all game because they were scared of your sightline, you did.

This reframes almost every decision in the role. Positioning is not "where can I do damage" but "where can I threaten someone into making a worse decision than they wanted to." A Widowmaker holding an off-angle who never fires a shot is still working: she is removing an angle of approach from the enemy tank and forcing a healer to path behind cover a beat longer than they wanted to. A Genji who dashes in and dies but forces the enemy Zenyatta to Discord him instead of your tank has converted his own life into your tank's survivability, a real trade even though it reads as a plain death on the scoreboard. Damage players who chase stat-sheet kills over win-condition space consistently underperform relative to their mechanical skill. Damage players who understand they are a pressure-and-denial tool overperform.

There is no damage role passive any more. The old "your damage suppresses healing" effect became a **global** passive (−30% healing received on non-tanks, −15% on tanks, non-stacking, self-damage exempt), and every hero including supports and tanks now applies it. Practically, this means your damage output doesn't buy you a *unique* anti-heal edge over other roles, so your value has to come from precision of target selection and angle, not from the mere fact that you're shooting someone.

### The three archetypes: Dive, Brawl, Poke

Every team composition in Overwatch 2 leans toward one of three archetypes (Bunker is a posture, and most ranked comps are hybrids of the three), and the archetype is set by the **tank**, not the DPS. This is the single most load-bearing idea in team-comp theory: you do not pick your DPS first and hope the tank matches; you read (or call) the tank pick and let it dictate everything downstream.

- **Dive**: high-mobility tank (Winston, D.Va, Ball, Doomfist, Hazard) whose job is to isolate a single backline target and delete it in a coordinated burst, then retreat before the enemy can punish the overextension. Dive lives and dies on follow-up timing: the tank's engage is worthless without DPS who can capitalize in the same 2-3 second window.
- **Brawl**: high-HP, low-mobility tank (Reinhardt, Junker Queen, Mauga, Roadhog, Zarya, D.Mon, Orisa, Ramattra in Nemesis Form) that wins by walking a wall of health into the enemy and out-sustaining them at close-to-mid range, daring the enemy to either match the health stack or get run over.
- **Poke**: mid-to-long-range tank (Sigma, Domina, Ramattra in Omnic form, Orisa as a flex out of Brawl) that chips HP from distance before committing, trading damage for space rather than bodies for space, and only pushing once the enemy is already behind on HP.

DPS pairs pick themselves off this. A dive tank wants flankers or high-mobility recon heroes who can arrive in the same instant the tank does. Tracer, Genji, Echo, Venture. A brawl tank wants heroes who thrive in the sustained close-range trade the tank creates. Reaper, Anran, shotgun-range Cassidy, Junkrat lobbing over the wall. A poke tank wants long-range Sharpshooters who can chip from the same distance the tank is chipping from. Widowmaker, Hanzo, Sojourn, Ashe. Pairing a flanker with a poke tank, or a long-range sniper with a dive tank, produces a comp that fights itself: the tank creates one kind of opportunity and the DPS is built to exploit a different one, so nobody's cooldowns line up and nobody's positioning supports anyone else's.

### The four sub-roles as a strategic framework

Since Season 1 (Conquest), every damage hero additionally belongs to one of four sub-roles, each with a passive that rewards a specific style of play. Read them as strategic archetypes, not just numbers:

- **Flanker** (Anran, Genji, Reaper, Shion, Tracer, Vendetta, Venture): health packs restore more (small 75→125, large 250→300, though only Reaper, Venture with Explorer's Resolve active, and Vendetta actually benefit from the large-pack bump). Anran, Genji and Tracer also get 6.0 m/s base move speed instead of 5.5. This passive is a design signal: these heroes are meant to live away from the healing line, sustaining themselves off the map instead of off cooldowns, so their value model is "how long can I stay alive and disruptive without support," not "how much healing can I soak." Note the bonus healing grants **no ult charge**: don't play a flanker expecting pack-sustain to speed up your ultimate; it only extends your life, not your value curve.
- **Recon** (Echo, Freja, Pharah, Sierra): damaging an enemy below 50% HP reveals them, refreshed for 3.5s from the last damage instance while they stay sub-50. This rewards *chip* over alpha: landing partial damage on a support and then disengaging still pays off, because you can now see that low-HP target through walls for the next 3.5 seconds, and your team sees it only if you ping it. Recon heroes should think of poke damage as information warfare, not just DPS.
- **Sharpshooter** (Ashe, Cassidy, Hanzo, Sojourn, Widowmaker): critical hits reduce movement-ability cooldowns by 0.75% of damage dealt. This is a snowball passive: landing headshots buys you the mobility to reposition for the *next* headshot, so sharpshooters who play a static angle and never get punished for missing compound their cooldown advantage over the course of a fight. It also means baiting a Sharpshooter into whiffing (breaking line of sight right as they fire) denies them more than just one shot: it denies the cooldown refund that would have let them reset the angle.
- **Specialist** (Bastion, Emre, Junkrat, Mei, Soldier: 76, Symmetra, Torbjörn): eliminations make reload 1.5× faster for 3s, refreshed by further elims. This rewards heroes already good at picking off weakened or isolated targets in succession: the passive turns one kill into ammunition for the next, so Specialists should hunt clustered, low-HP targets (a fight's dying moments, a staggered flank) rather than opening on full-HP priority targets where a single elimination won't chain.

Sub-role and archetype interact but are not identical. Sharpshooters are effectively all Poke (Hanzo at a shorter, mid-range band), Recon skews Dive/Poke on mobility heroes, and Specialist splits between jack-of-all-trades poke/brawl (Soldier, Bastion) and close-range area-denial brawl (Mei, Junkrat, Torbjörn, Symmetra). When you're deciding a hero swap mid-draft, sub-role passive plus archetype together tell you whether a hero actually fits the fight you're in, not just whether it's "meta."

### Target priority and the tank ult-charge tax

The tank role passive means damage you deal to tanks generates **40% less** ultimate charge and perk progress than damage dealt to anyone else. This is not flavor text: it is the single biggest lever on where you should be aiming in a neutral fight. Shooting the enemy tank because it's the biggest hitbox in your crosshair is the least efficient way to spend your bullets in every sense that matters: it heals for less against a non-tank's healing budget anyway (only −15% anti-heal instead of −30%), it's usually the best-healed target on their team, and it charges your ultimate at 60% the rate of hitting literally anyone else.

Target priority resolves to two questions, asked simultaneously: **who is easiest to kill, and who is most dangerous if left alive.** These often point at the same hero, and when they don't, danger wins in a losing fight and ease-of-kill wins in a winning one (because a winning fight is about closing it out fast, a losing fight is about survival math). Concretely:

- An isolated support or DPS who has pushed forward of their healing line is both easy (low HP pool, no immediate peel) and often dangerous (aggressive players are aggressive because their kit rewards it): this is the default priority target.
- A hero playing at extreme range or behind full peel (a sniper tucked in a corner with a Reinhardt shield covering the angle) may be dangerous but is not *easy*; committing resources to reach them is usually a losing trade unless you have a dedicated dive tool.
- The enemy tank is rarely the answer unless it is the only thing you can hit (a poke stalemate where nobody is exposed) or you are specifically trying to deny their tank ultimate charge by forcing them to play defensively: denial, not farming.
- A grouped, undifferentiated enemy team with no one isolated or overextended means there is no efficient target; this is when you pick your poison on the softest available angle rather than forcing a bad engage.

The practical upshot: track your own ult charge against who you've been shooting. If your ultimate feels perpetually behind your healers' or your teammates', check whether you've been farming the tank out of habit: hitscan players in particular default to "biggest thing on screen" under pressure, and it is the most common invisible mistake in mid-rank play.

### Off-angles and crossfire theory

An off-angle is any position from which you can damage the enemy team while they are focused on your team's main group: the defining test is not distance or elevation but *attention*: if the enemy isn't looking at your position, you're off-angle regardless of where you physically stand. The value of an off-angle is asymmetric information: you can see and punish someone who cannot immediately turn and punish you back, because turning costs them tracking on whoever they were aiming at before.

Off-angles fail in three specific, avoidable ways. First, taking one without cooldowns or HP in reserve: if you're at 50% health with your escape ability on cooldown, an off-angle is now just a place to die alone, because the moment you're spotted you have no way to survive the retaliation. Second, taking one that isn't actually supported by anything your team is doing: an off-angle only works as *pressure* if your main group is simultaneously threatening something the enemy has to respect; an off-angle with no accompanying frontal threat just gets ignored or casually cleaned up. Third, over-committing to the angle past the point it's still surprising: the instant the enemy has clocked your position and turned even one player toward you, the informational advantage is gone and you should be repositioning, not continuing to fire from the same spot.

Crossfire is off-angle theory applied at the team level: two or more damage players (or a DPS and a flexible support/tank) covering the same chokepoint from different angles so that cover which blocks one line of fire doesn't block the other. A Reinhardt shield stops a frontal Soldier: 76, but it doesn't stop a Widowmaker firing from a 45-degree side angle into the space behind the shield: the enemy is forced to either give up the shield's protection against one shooter or eat damage from the other. Well-built crossfires are why good teams hold chokepoints that look, on paper, indefensible: the choke isn't held by raw damage, it's held by making every possible position within it exposed to *something*. When you're deciding where your second off-angle should sit relative to your first DPS or your poke tank, the question is never "where's free space": it's "what does this angle see that the other one doesn't."

### Cooldown and ult economy

A fight is a resource-depletion race across three currencies: health, cooldowns, and ultimate charge. Damage heroes influence all three, but the biggest lever most players under-use is *cooldown baiting*: forcing the enemy to spend a defensive or escape cooldown before your team commits its real engage. Chipping a Cassidy until he burns his roll before your tank charges in isn't just removing mobility, it's removing an "out" from the fight; a Widowmaker forcing a Lúcio to wall-ride away from an angle takes that angle off him even if the shot misses.

Track cooldowns the way you'd track ammo: every enemy escape, shield, or invulnerability you see used is time-stamped in your head, and the correct engage window for your team's ultimates is the moment the enemy's answers are down, not the moment yours are up. This is why "just ult when it's full" is a mid-rank habit and not a high-rank one: a full ultimate held for eight extra seconds until the enemy support's cooldown is on cooldown is worth more than the same ultimate used the instant it fills.

Ult economy for damage specifically is shaped by the tank tax above: because tank damage charges slower, damage-role ultimates tend to come online in bursts tied to backline engagements rather than steady grinding on the front line. Plan your ultimate's use case around *who you've actually been able to hit*, not a fixed mental checklist: an ultimate that's "good" in the abstract but built on damage farmed off a tank is weaker than expected because it arrived slower and the enemy has had more time to prepare an answer.

### Trading and the fight cycle

A fight runs the master guide's five phases: Setup, Engage, Commit, Resolution, Reset. In Setup, before contact, you're confirming sightlines and cooldown state, not fighting yet. Engage is the poke/skirmish stage: both teams chip from partial cover, testing angles and baiting cooldowns. Commit is one side's tank or dive hero spending its key cooldown or ultimate because the enemy is demonstrably out of theirs. Resolution is the 2-4 second window where that spend actually lands and the trade settles. Reset is regrouping, banking cooldown and ultimate timers, before the cycle repeats.

Damage players need a different job for each phase. In Setup, confirm what you and the enemy have available before anyone commits to anything. In Engage, the job is information and chip: find out who's exposed, force early cooldown use, and avoid over-extending since nothing is actually won here. In Commit, the job is to follow the engage within its effective window: dive follow-up that arrives a full second after the tank's initial burst is functionally wasted, because the enemy has already reacted. In Resolution, target priority (above) governs everything. In Reset, the discipline is knowing when a fight is already won and switching from "get value" to "don't die for free": chasing a low-HP retreating enemy into an angle you can't see is how winning fights turn into 1-for-1 trades.

The overarching principle is that a "trade" is not automatically good just because both sides lose a player. Trading your ultimate-charged, fully-cooldown DPS for their support who was about to use a game-swinging ultimate is an excellent trade. Trading your same DPS, on cooldown, for a flanking enemy Tracer who was already isolated and low is a bad trade, because you gave up more relative value than you took. Evaluate every trade by resource state, not just kill count.

### When to group vs. flank

Grouping (staying within your team's sightlines and peel range) trades individual damage output for survivability and reinforces the crossfire your team is building. Flanking (leaving the group to attack from an unsupported angle) trades survivability for surprise and the chance to pressure the backline directly. The decision isn't a fixed hero trait so much as a fight-state read:

- **Group** when your team is actively engaged or about to be: a flank that leaves your tank without DPS support during the enemy's commitment phase is a net loss even if the flank itself gets a kill, because your team eats a 4v5 for several seconds.
- **Group** when the enemy has a live pick-heavy sniper or a mobility hero who punishes isolation (Widowmaker, Ball, Tracer, Genji): flanking into their vision without support is how you feed them.
- **Flank** when the fight is stagnant (a poke stalemate where nobody wants to commit): a well-timed flank breaks the stalemate by forcing the enemy to either turn and lose the poke exchange or ignore the flank and lose a backline player.
- **Flank** when your tank is dead/retreating and the group fight is unwinnable in its current form: repositioning to a flank angle during a stagger can let you pick off the enemy's push before your team respawns, buying time for the ultimate economy to reset in your favor.
- Flankers (the sub-role) are built for the second and fourth cases specifically; Sharpshooters and Specialists are generally better used in the first and third, since their passives reward sustained positioning over mobility-driven repositioning.

### Reading enemy comps and the hero-swap decision

Every enemy composition telegraphs its archetype within the first 10-15 seconds of a fight, and your hero-swap decisions should follow that read, not a fixed counter-pick chart. Ask three questions in order: **What is their tank's archetype (dive/brawl/poke)? Do they have a hard-dive threat (Tracer, Genji, Ball, Doomfist, Venture) that punishes isolated positioning? Do they have long sightlines (Widowmaker, Hanzo, Ashe, open map geometry) that punish grouped, static positioning?**

If the enemy is dive-archetype and you're playing a long-range Sharpshooter with no escape, you are the softest target on your team and should expect to be the dive's focus: either swap to a hero with self-peel (mobility ability, self-heal, or a kit that trades favorably at close range) or play glued to your tank's hip rather than at max range. If the enemy is poke/brawl with a sniper, the read flips: grouping too tightly feeds a single pick that snowballs, so spread your positioning and use off-angles to deny a clean sightline. Comps with no clear dive or poke threat (brawl mirrors) usually come down to whichever team's DPS wins the sustained mid-range duel, which is a mechanical and cooldown-economy question rather than a positional one.

The swap decision itself should be made at a **checkpoint**, not mid-fight: after a won or lost team fight, or at a respawn wave, not in the middle of an engagement where a swap costs you your ultimate charge (you keep at most 15% of the new hero's cost) and cooldown timing for no immediate benefit. The exception is a hard, obvious counter being run into repeatedly (e.g., your poke hero getting dove three fights running with no adjustment): at that point the cost of staying is higher than the cost of resetting.

### The perk system

Every hero unlocks one minor perk and one major perk as the match progresses, each a choice between two options, gated by accumulated damage and healing (itself subject to the 40%-off-tanks reduction, so perks unlock slightly slower in tank-heavy engagements). Perks are a mid-match power spike, not a draft-time decision, which means the strategic question is less "which perk is best" and more "which perk answers what I'm currently facing." A minor perk taken to answer a dive threat that never shows up is wasted value relative to one that generalizes; a major perk that transforms a hero's identity (turning a poke tool into a burst tool, or vice versa) should be chosen based on the fight you're actually in, not a generic tier list. Because perk unlocks are gated by the same damage/healing accumulation that drives ultimate charge, the same target-priority logic applies: farming a tank slow-rolls both your ultimate and your perk power spike simultaneously, compounding the inefficiency. Treat perk timing as part of your resource read: a team that hits its perk power spike a full minute before the enemy, because it prioritized non-tank damage, has a real and measurable advantage in the next engagement.

### DPS duo synergies

Not every two damage heroes pair well just because both are "DPS." Genuine synergy comes from one of three mechanical interactions: **shared timing** (both heroes threaten the same window so their pressure compounds: a flanker and a burst hitscan hero both spiking damage into the same 2-second engage), **angle coverage** (one hero denies the angle the other's counter would use: a Widowmaker holding the sightline that would otherwise let an enemy dive hero reach a poke-range partner safely), or **cooldown chaining** (one hero's disable or setup directly enables the other's follow-up, independent of team ultimates). Examples that hold up mechanically rather than by reputation:

- **A poke Sharpshooter + a poke tank**: both are operating at the same range band, so neither is exposing themselves to cover the other's positioning gap; their damage compounds on the same targets without either having to babysit the other's angle.
- **A flanker + a dive tank**: shared timing by design; the tank's engage and the flanker's burst are meant to land in the same window, and a flanker who waits for the tank's commitment gets a much higher-value trade than one who dives independently.
- **Two long-range Sharpshooters (e.g., Widowmaker + Ashe/Sojourn)** on very open maps is a real, if situational, synergy: doubled sightline denial makes it nearly impossible for the enemy to find a safe approach angle, at the cost of having no one who can punish a flank if the enemy goes under the poke.

The anti-synergy to watch for is two heroes who both want the *same* resource from the team: two flankers who both need isolated squishy targets and end up splitting rather than compounding pressure, or a poke Sharpshooter paired with a flanker whose entire kit assumes the team is grouped and pushing, leaving the Sharpshooter's angle unsupported the moment the flanker leaves the group.

### Mode-specific macro

Standard competitive play spans five modes, Control, Escort, Hybrid, Push, and Flashpoint, and each imposes a different spatial logic on damage positioning.

- **Control** (best-of-three on a single contested point) rewards off-angles and crossfire because each round is stationary, but the map rotates among three objective areas. The enemy will remember and adapt to an angle you used in the first fight, so vary your positions rather than repeating a "solved" off-angle. Ultimate economy is compressed since fights are short and frequent; expect to use ultimates more reactively than on payload maps.
- **Escort** (single payload, one attacking one defending) means the attacking damage players should prioritize *space ahead of the payload*, not damage on the payload's current chokepoint: pushing the enemy off the next corner matters more than farming the current one. Defending, damage players should hold sightlines that delay the payload's advance rather than contest every meter, since a delayed payload with intact cooldowns beats a fully-contested one that trades away the team's ultimates early.
- **Hybrid** (payload plus a capture point) front-loads a Control-style point fight before transitioning into Escort-style payload macro: the point phase rewards the off-angle/crossfire discipline above, and the payload phase that follows rewards space-ahead thinking; damage players should recognize the transition and adjust rather than playing the same style throughout.
- **Push** (single contested barricade pushed in either direction) varies sharply by map: Esperança's long streets favour Dive and Poke, New Queen Street favours Poke and fast Brawl, and Runasapi rewards Dive and rush Brawl over static Poke. The barricade's position is a visible, constantly-updating scoreboard for who is winning space, so track it directly rather than relying on team fight outcomes alone to judge whether your macro is working.
- **Flashpoint** (rotating capture objectives across New Junk City, Suravasa, and Aatlis) rotates to a new point 40 seconds after a capture, so use that window to scout the specific point's geometry and establish an angle before it opens. Because objectives rotate, prior-round off-angle knowledge transfers less than in Control.

None of these modes support Assault/2CP or Clash play patterns: Assault is absent from Standard Play, and Clash was removed from Competitive Play in Season 15 and from Quick Play in Season 1 (2026), so macro built around 2CP chokepoint attrition does not transfer; treat every standard competitive map as some combination of the five spatial logics above.

---

## Anran

**Flanker · Dive/Brawl · 0–10 m effective band (hard-capped by her secondary) · 250 HP · A tier, 51.8% winrate over 129,078 tracked matches, 10% pickrate** (counterwatch.gg, 5V5, all ranks, 2 Oct 2026). Released 10 Feb 2026 in Season 1: Conquest as the 46th hero.

Her Counterwatch statline is the whole hero in four numbers: 16.3 kills/10min against a 16.3 damage-role average, 8.8 deaths against 7.8, 0.6 assists against 1.6, and 7,335 damage against 8,131. She kills at exactly the rate of an average DPS, dies noticeably more, and does substantially *less* damage doing it. That is not a flaw to fix: it is the shape of a hero whose damage is all delivered inside 10 metres onto one isolated target and whose escape button is a coin flip. Anran does not build a damage graph. She removes a person and leaves.

She leans Rush (80%; counterwatch's label for fast Brawl) and Dive (80%) and scores 30% on Poke. Winrate holds flat across the ladder, 50.7% Bronze, 52.0% Gold, 51.2% Diamond, 50.8% Master, while pickrate falls from 11.1% to 6.1%. She is not a rank-gated hero; she is a hero whose ceiling is not much above her floor.

### Kit — exact numbers

| Ability | Damage | Crit | Cooldown / cost | Cast & duration | Ammo / reload | Speed & range | Rules that matter |
|---|---|---|---|---|---|---|---|
| **Ignition** (passive) | 10/s base, **20/s while Fan the Flames is refreshing it** | ✕ | — | 3 s burn | — | — | Fills a per-target meter; 100% = ignite. Meter decays to 0 after **4 s** without an igniting hit. Burning **ignores armor**, is **cleansable**. Hits deployables (turrets, Tree of Life), not barriers. |
| **Zhuque Fans** (M1) | 22/shot, **44/volley** (2 projectiles) | **✓ ×2** → 88/volley | — | 1.667 volleys/s (0.6 s) | 20 ammo, 2/volley, 1.5 s | 90 m/s, 0.225 m radius, **no falloff** | Keyword *Travel Time* → **can be negated**: Defense Matrix, Kinetic Grasp and Deflect all eat it, barriers block it. 25% ignition per hit (17% on tanks) — 4 hits / 2 volleys to ignite, 6 hits / 3 volleys on tanks. **Ignition gain scales with headshots**, so 2 headshots ignite instantly. 73.3 DPS firing, 83.3 while burning. |
| **Fan the Flames** (M2) | 6/pellet × 6 = **36**, **72 if target is burning** | ✕ (the ×2 is an *Ability Critical* on burning, not a headshot) | — | 1.667 shots/s | 10 ammo, 1/shot, 1.5 s | 90 m/s, 0.4 m radius, **hard 10 m max range** | *Strong Projectile* + *Beam✱*: **cannot be negated** — goes through Defense Matrix, Kinetic Grasp, Deflect and Javelin Spin. **Pierces heroes, not barriers.** 30% reduced vs armor. Amplifies burn 10→20/s for 2 s, refreshed on every hit. 25% ignition per successful shot (17% on tanks). **60 DPS cold, 140 DPS on a burning target.** Uniquely for a beam, **it can be amplified by Amplification Matrix**. |
| **Inferno Rush** (Shift) | 30 impact | ✕ | **8 s, 2 charges** (starts counting on activation) | 0.3 s cast + 0.1 s recovery, 1.3 s duration | — | 18 m/s burst, +110% move speed (partial cap +75%) | 50% ignition (33% tanks). *Evasive* — passes through enemies. *Movement* — **ends instantly on Displace, EMP hack, Hinder, Sleep or Stun**. Auto-climbs small ledges, +20% jump height. Locks you out of strafing. **Cancellable with quick melee.** Knockback 8.5 m/s. |
| **Dancing Blaze** (E) | 50 | ✕ | 8 s | 0.2 s cast + 0.1 s recovery, **0.8 s + 0.16 s per extra target** | — | 8 m radius, **2.25 m of movement** | 50% ignition (33% tanks). **Invulnerable + Phased** — all damage passes through, strips sticky abilities. Heals **50 on first target, 25 on each subsequent**, and this healing is **not reduced by the global −30% anti-heal**. Tagged *Melee*: **pierces barriers and Negate Projectile, but is fully blocked by Ignore Melee** (Genji Deflect, Orisa Javelin Spin, Vendetta's block). No longer cleanses — that was removed. |
| **Vermillion Ascent** (Q, **2000**) | **165 → 90** by radius | ✕ | 2000 charge | ~1.2 s cast, 3 s targeting window | Reloads you | 40 m max range; 2.5 → 10 m blast; 40 m/s charge | **100% ignition on everyone hit.** *Barrier Piercing* — pierces barriers **and heroes**. Knocks targets *toward* impact (6.1–10.8 m/s). Auto-snaps the landing zone under a targeted player. Out of range = travels max distance and detonates. Any hinder/stun/phase during the ascent wastes it. |
| **Vermillion Revival** (Q **while dead**, 2000) | **55 → 30** AoE + 10 DoT | ✕ | Same 2000 charge | **2.5 s** (was 3 s before 8 Sep 2026); 2.3 s explosion, 0.7 s animation | Reloads you | 2.5 → 7 m | Castable up to **5 s after death**. 100% ignition. *Armor Piercing* — treats armor as health — but **does not pierce barriers**. Invulnerable/Phased during the channel. 0.048 s before you can shoot. **Cooldowns do not refresh.** Can be Nano'd, Mercy-beamed, Harmony-orbed, Tidal Blasted, and benefits from Sound Barrier mid-revive. **Mercy's Resurrect and Vermillion Revival are mutually exclusive — whoever pressed first wins.** |

The single most misunderstood point: **these are not two ultimates you choose between at 2000.** It is one charge with two forms, and the form is decided by whether you are alive or dead when you press Q. Die with ult up and a flame appears over your corpse, **visible to both teams**, announcing the window. Every decision below flows from that.

The 8 Sep 2026 patch removed the enemy-visible clones from Dancing Blaze. Blizzard framed it as clarity; read it as a nerf. Those clones were the reason your 0.8 s of invulnerability also hid *where you came out*. Combined with the fact that Dancing Blaze returns you to almost exactly where you started, Kajor's comparison to Tracer's Recall is the right one, your exit is now a pre-aimable point in space. Play it as a damage-dodge, not a disappearing act.

### Perks

**Minor: Smoulder (67% pick):** burn duration 3 → 4.5 s. It explicitly **does not extend the critical burn from Fan the Flames**, so the extra 1.5 s ticks at the base 10/s. That is **15 damage**. Sixty-seven percent of the playerbase is paying a perk slot for 15 damage.

**Minor: Heat Shield (33%):** +50 overhealth on ult activation, +50 per enemy ignited by it, decaying 4 s after you become actionable. Works with **both** ult forms. On Ascent into a three-stack that is +200 overhealth arriving exactly when four people turn on you; on Revival it is the difference between resurrecting into a trade and resurrecting into a free kill for them.

**Decision rule:** take Heat Shield. The only case for Smoulder is the tank-pressure game, tanks need 6 hits to ignite and the longer tail is what forces the reposition, and even then the swing is smaller than 200 overhealth on the one play per fight that decides it. EU rank-1 Faxell runs Heat Shield. Take Smoulder only on maps where you genuinely cannot reach the backline and your job is chip pressure on the tank (Numbani, Circuit Royal).

**Major: Short Fuse (40%):** each enemy impacted by Inferno Rush cuts 1.5 s off its cooldown; all five = 7.5 s, leaving a **1 second** cooldown. Whether re-tagging the *same* target inside one rush double-triggers it is *unverified*: the ignition re-tag definitely works, the cooldown refund is unconfirmed.

**Major: Hungering Blaze (60%):** Dancing Blaze's subsequent strikes heal 50 instead of 25. Five targets = 50 + 4×50 = **250, a full heal from zero**, and none of it is cut by the anti-heal passive.

**Decision rule:** Hungering Blaze into brawl and grouped comps (Reinhardt/Junker Queen/Zarya mirrors, Flashpoint, enclosed Control points) where 3+ bodies inside 8 m is normal. Short Fuse into dive and spread comps where you will only ever clip one or two people with Blaze, and where a near-permanent Inferno Rush is a mobility engine rather than a damage one. The pros Kajor reviewed mostly took the Blaze perk; Faxell takes Short Fuse. Both are correct for their comp: the tell is how many enemies you can put inside an 8 m sphere.

### Damage breakpoints

Everything keys off the 140 DPS you get from Fan the Flames on a burning target versus 60 on a cold one. **Getting the ignite up is the entire game.**

**Ignition thresholds (non-tank):** 4 body shots · 2 headshots · Inferno Rush + Dancing Blaze · Inferno Rush tagging the same target twice in one rush (tag early, loop, re-tag at the end). **Tank:** 6 body shots (3 volleys), or Rush + Blaze (66%) + one primary volley.

**Fan the Flames itself grants 25% ignition.** You do not wait for the meter to fill. At 75% you start fanning and the third quarter triggers the ignite itself: you skip a full 0.6 s of primary fire on every engagement.

**The opener, 250 HP target:** Inferno Rush (30) → Dancing Blaze (50) → ignited at 80 damage in ~0.7 s of cast time. Three Fan volleys at 72 = 216, plus ~24 of 20/s burn across those 1.2 s. **Total ≈ 320 on a 250 pool; the kill lands on the third fan at roughly 2.0 s from contact.** Two fans leaves them at ~10–25 HP: that is the single most common way Anran players lose a won duel.

**On 175/200/225 pools:** Rush+Blaze (80) plus two fans (144) plus burn is ~236 and kills everything up to 225 on the second fan. A 175 dies to Rush+Blaze+two fans, like every pool up to 225.

**The counterintuitive one:** burning primary fire with headshots is 88/volley × 1.667 = 146.7 DPS **plus** 10/s burn ≈ **157 DPS: higher than Fan the Flames' 140.** Body-shot primary is 83 and loses badly. This is precisely why Kajor's footage shows a pro weaving primary shots between fans and why Ants tells you to "rotate the fan between headshots": if your aim is landing, primary out-damages your secondary even on a lit target, and it preserves the fan magazine so you never reload mid-kill. If your aim is not landing, hold M2 and never think about it again. Community technique is to hold both inputs to alternate with near-zero downtime; Kajor's practice-range test measured the mixed rotation about **0.5 s faster to a kill**. The exact interleave cadence is *unverified*.

**The global −30% anti-heal is your best stat and you never press a button for it.** Ignition is a continuous damage source, so it keeps the debuff applied for the full burn duration on a target you are no longer looking at, through walls, with no line of sight. Tagging a support and leaving costs their team 30% of every heal landing on that target for 3 seconds. This is why "burn and disengage" is not a consolation prize: it is a real teamfight contribution that the scoreboard will never show you, and it is the actual reason her assist number (0.6/10min) is so misleadingly low.

**Into tanks:** 44/volley body is 22.7 volleys per 1000 effective HP; a burning tank under sustained Fan the Flames dies at 140 DPS, i.e. **~7.1 s per 1000 HP**: and armor cuts Fan the Flames by 30% while the burn itself ignores armor entirely. Now apply the tank passive: **all of that damage gives you 40% less ult charge and perk progress.** Farming the tank is the slowest possible route to 2000. Burn them to force a reposition or to deny their healing, then leave.

### Macro playstyle

You are the team's second point of contact, not the first. Anran has **no poke**. Awkward is blunt about it after a full ranked session: "you will lose every poke battle." Her primary is a 90 m/s projectile with a 0.225 m radius and her real weapon stops at 10 metres. Standing on the team's sightline contributing 44s is worse than doing nothing, because you are also not in position.

**First-fight setup:** leave before contact. The flank has to be walked while the enemy is still looking at your team's approach, not after they have already engaged. Kajor's sharpest point about the pro footage is that the cycle everyone clips is trivial: the hard part was *arriving there unseen*. Your 6.0 m/s base speed (one of three heroes in the game with it, alongside Genji and Tracer) exists so that this walk costs you less tempo than it costs anyone else.

**The cycle, and it is not negotiable:** first Inferno Rush to engage and proc the burn → Dancing Blaze to cleave and heal → **second Inferno Rush to leave**. One full cycle on a squishy is worth roughly 25% ult charge. The failure mode that defines bad Anran play is spending *both* dashes on the entry to force the ignite, which leaves you standing in their backline with an 8 s cooldown and a Blaze that returns you to the same square metre. Kajor's footage catches a pro doing exactly this and then burning a self-res to undo it.

**Where you exit to matters as much as that you exit.** Dash out to an angle that is hard to reach, still contributes damage, and is visible to your supports. Dashing out into a corner your Kiriko cannot see is a delayed death.

**Team tempo is the masters-and-above skill.** Faxell's climb hinged on it: if you enter their backline while your tank is still 5 metres off the choke, you die and your team then fights 4v5 waiting on your respawn. Go when your tank goes. Below Diamond, invert this: play aggressively enough to find the mechanical limits of the kit, because your teammates will not follow a well-timed dive anyway and you learn more from overextending than from waiting.

**Target priority is disruption, not kill-ability.** Ants' formulation is the right one: go for whoever is easiest to *disrupt*. A support forced off their angle, a DPS who has to turn around, a tank who has to walk back for a health pack: all of these are worth more than a greedy 1v1 you win at 40 HP. Anran is, in ZBRA's words, a 1v1 demon: if you can force an isolated duel you are heavily favoured. If you cannot, force a reposition and take the free 30% anti-heal.

**Won fights:** push the advantage. **Lost fights:** you have the cleanest disengage in the role and no excuse for staggering. If you are going to die anyway and your ult is up, die *near their team* and hold Q.

**Respawn discipline:** the flame over your corpse is visible to the enemy. If you are not going to use Revival, you have still telegraphed to them that you might, which buys your team a couple of seconds of hesitation. If you *are* going to use it, do not announce it by hovering.

### Micro playstyle

**Aim:** two-projectile volleys at 90 m/s with a 0.225 m radius. Lead moderately; do not treat it as hitscan. Fan the Flames is a 0.4 m-radius projectile inside 10 m and does not need aim so much as it needs *range discipline*: the difference between 9.5 m and 10.5 m is 140 DPS and zero.

**Sequencing with timings:** Inferno Rush is 0.3 s cast + 0.1 s recovery (recovery was cut from 0.3 s on 16 Jun 2026); Dancing Blaze is 0.2 s + 0.1 s (also cut from 0.2 s). Those two reductions are why the Rush→Blaze chain now feels continuous. The full combo, Rush → Blaze → fan, costs about 0.7 s of animation for 80 damage and a guaranteed ignite. **Only run it when the target is isolated and you are certain you survive**, because it spends a dash and a Blaze simultaneously and leaves exactly one escape charge.

**Movement tech.** Inferno Rush gives an initial high-speed burst in your look direction for roughly half a second, then soft-locks you to horizontal travel. So: **activate it, cancel it immediately with quick melee, then fire the second charge**: two launches in quick succession reach ground you cannot otherwise touch (Faxell uses it for the King's Row high flank). Turn on **"Hold to use Inferno Rush"** in Options → Hero & HUD if the double-tap timing is awkward; it converts the cancel into a release.

**The re-tag.** Inferno Rush applies 50% ignition on impact. Tag a target at the start of the rush, curve around them, and clip them again before the 1.3 s expires: guaranteed ignition on any non-tank from one charge, for 60 damage, without spending Blaze.

**Animation cancel.** Cancelling the tail of a Fan the Flames volley with your second Inferno Rush is the standard exit: you sneak the last volley in and are already gone during what would have been recovery.

**Cover and reload discipline.** Both weapons reload in 1.5 s. Ten primary volleys or ten fans per magazine: and a mixed rotation stretches both. **Both ultimates fully reload you**, so a magazine is a resource you can spend to zero before pressing Q. Never reload standing in their line of sight; the Blaze invulnerability window is not a reload window, it is 0.8 s and you need it for the burst you are about to eat.

**Blaze as a dodge, with a timing.** 0.8 s of invulnerability, +0.16 s per extra target, castable in 0.2 s. It eats Ana's Sleep Dart, Roadhog's Hook, Ashe's Dynamite, D.Va's Self-Destruct, and Vendetta's heavy swing. It strips sticky abilities. It does **not** cleanse: that was removed, so it cannot save you from something already ticking. And because it is tagged *Melee*, **Genji's Deflect, Orisa's Javelin Spin and Vendetta's block null the damage entirely** while you stand there invulnerable doing nothing.

### What to DO

- Walk the flank before contact, not after. Set up, then wait for your team to engage.
- Ignite with the cheapest available threshold. Two headshots is cheaper than any ability.
- Start fanning at 75% ignition, not 100%.
- Weave primary between fans when your aim is landing; pure-fan when it isn't.
- Keep one Inferno Rush charge as an escape at all times. Treat this as a hard rule.
- Exit to an angle your supports can see and you can still shoot from.
- Burn the enemy tank on the way past: the anti-heal is free and the reposition is often better than a kill.
- Break line of sight to reset the 4 s ignition-meter clock in your favour before re-engaging.
- Use Ascent in enclosed geometry where the 2.5 m centre matters and the knockback pins people together.

### What to AVOID

- **Do not take Smoulder by default.** It is the 68% pick and it buys you 15 damage, because it does not extend the Fan the Flames critical burn.
- **Do not spend both dashes on entry.** The single most common death on this hero.
- **Do not treat Dancing Blaze as an escape.** It returns you to almost your starting position, and since 8 Sep 2026 the enemy no longer even has the clone clutter to lose you in. It is a damage-dodge with a heal attached.
- **Do not poke.** Time spent on your team's sightline is time not spent walking the angle.
- **Do not chase the ult with tank damage.** 40% less charge and 40% less perk progress.
- **Do not press Q at low HP when you could die and press it anyway.** Ascent from 70 HP into a live team is a donated ultimate; Revival from that same position is a trade.
- **Do not ult into an uncleared Suzu, Immortality Field, or Fade.** All three erase it.
- **Do not chain Rush+Blaze into a group.** It ignites everyone and leaves you with one charge among five people.

### Matchups

**DPS you beat.** **Genji is her single best matchup (−8.4 counter rating, i.e. strongly in Anran's favour)** and the mechanism is precise: Deflect eats her primary and *fully blocks* Dancing Blaze, but **Fan the Flames is a Strong Projectile and goes straight through Deflect**. Inside 10 m, Deflect is a dead button against 140 DPS. The same range-based logic favours her into **Soldier: 76 (−4.7)**, **Shion (−4.4)**, **Ashe (−4.2)**, **Hanzo (−4.0)**, **Widowmaker (−3.4)** and **Sierra (−3.4)**: every hero whose defensive answer is range, because she closes it at 6.0 m/s with two 18 m/s dashes.

**DPS you lose to.** **Cassidy** is the most-named DPS counter even though counterwatch has it neutral (+0.1): Awkward, The WatchOver, Faxell and KirbZM all name him, because Flashbang (12s, lasts 1.2s) saved for the Dancing Blaze exit stops her; he loses if he throws it first. **Junkrat (+7.0, stat-led)**: his damage is AoE and unaimed, so her evasion does nothing, and his mine and trap punish the fixed flank routes and the predictable Blaze exit point. **Venture (+6.7)**. Burrow's invulnerability resets her burst and Drill Dash out-trades at her range. **Pharah (+6.5)**: 90 m/s projectiles and a 10 m secondary cannot answer the skybox; **Echo** is the same problem only while she can stay airborne. **Mei (+3.2)**. Ice Wall severs the flank route and the escape lane, and Cryo-Freeze resets the trade she was losing.

**Tanks.** **Winston (+9.5) is counterwatch's top tank counter, but no named creator discusses it, so treat it as stat-led.** Tesla Cannon auto-locks, so her movement speed is worth nothing defensively; his barrier blocks *both* her primary and Fan the Flames; the barrier denies her the 10 m window entirely; tanks take 17% ignition per hit so she needs 6 to light him; and Primal Rage displaces her out of fan range. **Wrecking Ball (+9.4)** wins by never being inside 10 m and by generating adaptive overhealth faster than a 10/s burn removes it; Piledriver ends Inferno Rush outright (Stun cancels *Movement* abilities). **D.Mon (+8.9)** is a stat-led top counter; **Domina (+1.5)** is near-neutral. **Reinhardt (+7.3)** is the creator-backed tank read (Awkward on Anran leaves rather than take his 1v1): he blocks her entire loop with one barrier and hard-stops her dash with Shatter or Charge. **Hazard (+5.8)** and **Doomfist (+4.8)** convert her approach into a 1v1 she is not built to win. **Zarya (+1.6)** answers her through the bubble, which cleanses the burn if thrown after she has spent her dashes (The WatchOver). **Roadhog (+3.5)** is contested on Reddit (unkillable for her vs "she ignites and farms him"); he works only when Chain Hook is saved for the Dancing Blaze exit. **She is favoured into Sigma (−2.1), D.Va (−2.8) and Mauga (−3.7)**. D.Va because Defense Matrix eats her primary but is helpless against Fan the Flames, and Mauga because his own incendiary burn lights targets for her ×2 before she has fired a shot.

**Supports who ruin you.** **Moira (+8.3) is the hardest support matchup on the list.** Fade cleanses Ignition entirely, erasing the meter you spent two volleys building, and dodges Ascent cleanly. **Brigitte (+5.2)**: armor cuts Fan the Flames by 30%, Inspire out-heals a 10/s burn outright, and Shield Bash or Whip Shot end Inferno Rush mid-flight. **Jetpack Cat (+2.4)** is simply unreachable: ignore her, kill the grounded support. **Illari** and **Lúcio** blunt her by out-healing the burn (Pylon, Crossfade) and by knocking her out of Inferno Rush (Outburst, Soundwave). **Mizuki**'s Binding Chain hinders and grounds her mid-dash, and Kekkai Sanctuary eats her primary from outside: though Fan the Flames still works through it.

**Kiriko is contested; Baptiste is stat-favourable.** Counterwatch has both at −5.1 in Anran's favour, but Kiriko's Protection Suzu cleanses the burn and Vermillion Ascent blast if she holds it until you commit. Bait Suzu with a cheap ignite, then commit; Faxell still bans Kiriko first. Baptiste's Immortality Field negates the burst, but counters.md has no creator-backed verdict beyond Counterwatch's stat read, so force Lamp rather than call the matchup a nightmare.

**Her two easiest targets** are Zenyatta (immobile, wide hitbox, and your #3 duo at 55.3%) and Lifeweaver (largest support hitbox in the game: 100% ignition from mid-range in two volleys, and you can dash *up* onto his Petal Platform by looking skyward).

### Synergies

**Anything that applies burn is a force multiplier, because Fan the Flames crits on a burning target regardless of who lit it.** Torbjörn's Molten Core, Ashe's Dynamite, Bastion's incendiary chain gun, Illari's Outburst with the Sunburn perk, and Mauga all flip you from 60 DPS to 140 DPS instantly, with no build-up. **Torbjörn is her #1 duo at 57.3%** and this is exactly why. The caveat from the wiki: Fan the Flames *amplifies* ally-applied burn damage but **does not refresh its duration**.

**Baptiste's Amplification Matrix is the specialist pick.** Beams normally cannot be amplified. Fan the Flames is explicitly listed as the exception. A burning target under Amp Matrix is taking doubled 140 DPS. There is no better 2 s window in her kit.

**Ana's Nano Boost turns Vermillion Ascent into a genuine one-shot on squishies** (Awkward confirms it on camera, with no counterplay once it lands), and Nano can also be applied to Revival mid-channel. **Lúcio** closes the 10 m gap with Speed and his **Sound Barrier explicitly benefits Vermillion Revival during the channel**. **Zarya**'s bubble is the cleanest way to buy the 2 extra seconds she needs inside fan range.

**Tanks: D.Mon (56.7%) and Junker Queen (55.2%)** top the duo list: both brawl archetypes that create the clumped, enclosed fights where Dancing Blaze hits three bodies and Ascent's 2.5 m centre lands. **Symmetra (55.2%)** is the sleeper: her Teleporter gives repeatable flank access without spending a single Inferno Rush charge, which means you arrive at the angle with both escapes intact.

**Anti-synergies on your own team.** **Mercy is a hard mechanical conflict**: her Resurrect and your Vermillion Revival cannot both be used on your corpse; whichever fires first locks the other out, so a Mercy who doesn't know the interaction will waste her cooldown and delete your ultimate. Long-sightline poke comps (Widowmaker/Hanzo/Ashe holding an angle) want map control Anran cannot use and cannot contest. Barrier tanks who plant at a choke leave you no route to the 10 m band. And a second Flanker with no frontline presence means your tank fights alone twice.

### Maps

**Best (Counterwatch winrates):** Colosseo 53.6%, Esperança 53.4%, Samoa 53.3%, Aatlis 52.9%, New Junk City 52.8%. **Worst:** Numbani 49.3%, Blizzard World 50.0%, Circuit Royal 50.2%.

**By mode:** Push 53.3% and Flashpoint 52.8% are her best; Control 51.5%, Escort 51.5%, Hybrid 51.4%. The pattern is exact: modes where the fight has no fixed defensive anchor reward the hero who arrives from an unexpected angle at 6.0 m/s.

**Esperança** and **Colosseo** are Push maps with heavy verticality and multi-level side buildings flanking a central lane; the Rush-cancel-Rush double launch puts you on roofs and balconies that overlook the robot, and Push's back-and-forth means your travel speed is a compounding advantage on every retake. **New Junk City** is her archetype map: enclosed interiors, catwalks and short sightlines mean nearly every fight happens inside 10 m and Dancing Blaze routinely clips three people: take Hungering Blaze here without thinking. Kajor notes pros played her with Zarya and Domina specifically on New Junk City for this reason. **Samoa**'s Control points have tight interiors and flanking stairwells on every stage. **Route 66** gives you the indoor diner and the underpass: two enclosed pockets adjacent to the payload where the enemy backline has nowhere to retreat that isn't also inside your fan range.

**Numbani** is her worst map and the reason is geometry, not matchup: the first-point approach and the long payload street are wide open with sightlines she cannot cross. **Circuit Royal** is the same problem harder: it is built for Widowmaker and Ashe angles, and Anran spends the fight walking. **Blizzard World**'s long first-point approach has the same issue before it opens up. On all three, consider Smoulder, play closer to your team, and accept that your job is tank pressure and burn chip rather than backline assassination. If you can swap, swap.

### Tricks & tech

- **Rush-cancel-Rush** for height: launch, quick-melee cancel during the vertical burst, immediately launch the second charge. Reaches ledges nothing else on the DPS roster can.
- **The single-rush double-tag**: clip a target at the start of Inferno Rush, loop, clip them again before 1.3 s expires = free ignition for 60 damage.
- **Fan-cancel exit**: cancel the recovery of your last Fan volley with Inferno Rush. Free damage, no exposure.
- **Start fanning at 75% ignition**: the fan's own 25% completes the meter.
- **Ascent snaps to a targeted player** and follows them for the whole 3 s targeting window; shoulder-swap for the camera angle.
- **Ascent pierces barriers and heroes**. Revival does not, but Revival treats armor as health.
- **Ascent as a chase tool**: after an enemy has burned their Teleport and Suzu, Ascent is an un-dodgeable 40 m closer.
- **Ascent as a map split**: committing it to one side forces their team to answer, so your team takes a 5v4 through the other entrance. Announce it.
- **Audio/visual cue you give away**: the flame over your corpse is visible to the enemy team. So is the Ascent telegraph. Plan around being seen.
- **Audio cue you should listen for**: every one of her abilities has a distinct musical sound signature, so good enemies track your cooldowns by ear. Vary your rhythm.
- **Cooldowns do not refresh on Revival.** If you intend to die with ult up, bank your dashes first. Kajor's footage shows a pro deliberately holding cooldowns before baiting his own death.
- **Any hinder, stun, EMP hack, sleep or displace ends Inferno Rush and wastes Ascent.** Bait those before committing either.

### Ult usage

**2000 charge, and the tank passive means damage into tanks pays 40% less toward it.** One full cycle on a squishy, Rush, Blaze, three fans, is worth roughly 25% charge, so **four clean backline cycles is an ultimate.** That is the fastest available route and it is not close. Farming the enemy tank for 7 seconds is not.

**Ascent or Revival?** Resolve it this way rather than hedging:

- **Enemy is already damaged, and Suzu/Lamp/Fade are spent → Ascent.** 165 at the centre, 100% ignition on everyone hit, knockback pulling them inward, a free reload, and +50/enemy overhealth if you took Heat Shield. Best in enclosed geometry where the 2.5 m core lands on more than one person.
- **Enemy is at full health with cooldowns up, and you are low → hold it, die, and press Q.** Vermillion Revival's 55–30 blast is a rounding error; you are not paying 2000 charge for damage. You are paying it for a body that reappears where they did not plan for one, at the moment their cooldowns are already spent on killing you.

**Revival is a bait, not a second life.** The play Kajor identifies in pro footage: position deep, deliberately draw two or three people, do damage, die, and revive *while your team pushes in*: the whole value is in the trade-up kills your team gets because the enemy spent the fight on you. Revival without a team following up is a donated ultimate and a second death. The 8 Sep cut from 3 s to 2.5 s shortens the window they have to walk away or pre-aim the corpse, which meaningfully improves the solo case, but it does not change the logic.

**How it loses value:** Suzu cleanses the ignite from either ult. Immortality Field blanks the whole blast. Fade dodges Ascent outright. Sojourn can hold her slide through it. Any hinder or stun during the 1.2 s ascent wastes the entire thing. And a Mercy on your team can lock you out of Revival by pressing Resurrect first.

**Baiting theirs:** against an enemy Anran, the flame over her corpse is your cue. Either clear the area for 5 seconds or stand ready to burst the 2.5 s channel's exit: she is invulnerable during the channel but has 0.048 s of helplessness after it and no refreshed cooldowns.

### Learning path

**Drill first, in this order:** (1) the ignite thresholds until you stop over-committing to reach 100%: 2 headshots, 4 body, Rush+Blaze, single-rush double-tag; (2) the Rush-cancel-Rush height gain on three maps until it is muscle memory; (3) the escape-charge rule, which is a discipline drill, not a mechanical one.

**Three measurable benchmarks:**
1. **Time-to-kill in the practice range**: a 250 HP bot from first contact to death in **under 2.2 s** using Rush → Blaze → three fans. If you're over 2.5 s you are waiting for the ignite meter instead of fanning at 75%.
2. **Deaths per 10 minutes under 8.8** while holding kills per 10 at or above **16.4**. Those are the community averages for this hero; beating the death rate at equal kill rate *is* the skill expression.
3. **Escape audit**: review ten of your own fights and count how many you ended with at least one Inferno Rush charge remaining. Target 9 of 10.

**The plateau** is the two-dash death spiral: you need the ignite, the ignite is not up, you spend the second charge to force it, you get the kill, and you die to the trade. It feels like a mechanical problem and is actually a sequencing problem: the answer is to ignite with your *weapons* on the approach and save both dashes for movement. The second plateau, which arrives around Diamond, is tempo: Faxell's specific climb lever was going in when his tank went in rather than when his cooldowns came up.

## Ashe

**Sharpshooter · Poke · mid-to-long range (effective 20–35 m) · 250 HP, no armor.** A tier at **51.6% win rate across 161,088 tracked matches** (Counterwatch, all ranks, 5v5, updated 2 Oct 2026). Her stat profile is the tell: **8,951 damage per 10 min vs. the 8,131 damage-role average, 7.0 deaths vs. 7.8, but only 15.7 kills vs. 16.3.** Ashe out-damages and out-survives the average DPS while converting slightly fewer of those numbers into eliminations. She is a pressure hero who forces cooldowns and repositions, not a duel-winner. Pick rate rises from 10.9% in Bronze to a 13.2% Platinum peak, then falls to 8.4% at GM+, while win rate stays close (51.9% → 52.3%), which means she is neither a low-elo stomper nor a hero that only unlocks at GM, the skill floor and ceiling both sit inside her aim.

### Kit — exact numbers

| | Damage | Crit | Falloff | Rate / cast | Ammo / CD | Other |
|---|---|---|---|---|---|---|
| **The Viper (hipfire)** | 35 → 10.5 | ×2 (70) | 20–40 m | 3.9 shots/s | 12 rounds | Hitscan, 0.04 m bullet radius (0.07 before 6 Oct 2026). Max spread 1.85°. **Spread starts on the 3rd shot and maxes at the 6th; it resets 1.5 s after the last unscoped shot.** 136.5 DPS while firing |
| **The Viper (ADS)** | 75 → 22.5 | ×2 (150) | 35–55 m | 1.52 shots/s | same 12 | Scope-in **0.19 s**, scope-out **0.16 s**, max zoom reached halfway through the scope-in animation. **−25% move speed** while scoped (5.5 → 4.125 m/s). Zero spread. 114 DPS while firing |
| **Reload** | — | — | — | 0.5 s start **+0.25 s per bullet**, 3.5 s from empty | — | Per-bullet loop; **cancel at any point and you keep the rounds already loaded** |
| **Coach Gun** | 6 per pellet, **90 per volley**, 15 pellets | **No crits** | Damage falls with distance, knockback does not | Cast 0.16 + 0.38 s | **10 s** | Enemy knockback to 15 m at 20 m/s; self-knockback to **9.4 m at 18 m/s**. 20° spread, 0.45 m total cone. **You can steer the shot during the cast.** Pellets need not hit anything for the self-boop to apply. Usable while rooted/hindered — enemy gets booped, you do not move |
| **Dynamite** | Explosion **50 → 20** (self 25 → 10); burn **100 over 5 s** (self 50) | No crits | Radius 1.5 m full → 5 m edge | Cast 0.54 s, 25 m/s arcing projectile, 2 s ground fuse | **12 s** | Burn is **armor-piercing** (ignores the −7 armor reduction) and damages barriers and turrets. **Detonate early by shooting it with Viper or Coach Gun** |
| **B.O.B.** | Charge **120** + knockup; cannons **17 × 8/s = 136 DPS** | No crits | Cannons 40 m, 1.45° spread | Cast 0.5 s | **2450 ult cost** | **1000 HP**, has the **Tank role passive**. Charges 4 s / up to 65 m at 15 m/s, then turrets for **10 s**. Immobilize 1.5 s grounded, 0.5 s airborne. Max theoretical output 1326 |
| **Sharpshooter passive** | — | — | — | — | — | Crits cut **movement-ability** cooldowns by 0.75% of damage dealt: **hipfire crit 0.525 s, ADS crit 1.125 s** |

**Non-obvious rules that decide fights:**

- The passive only touches **Coach Gun**. Dynamite is not a movement ability and gets nothing. The reduction scales with *damage dealt*, so a crit inside falloff gives less (an ADS crit at max falloff is 45 damage → only 0.3375 s). Nine perfect scoped headshots would refund the whole 10 s; realistically three scoped headshots in a fight turns Coach Gun into a ~6.6 s cooldown. **Your escape budget is a function of your headshot rate**, which is the single most important sentence in this chapter: bad aim on Ashe is punished twice, once in damage and once in mobility.
- **Dynamite can be eaten only as a *projectile* in flight.** D.Va's Defense Matrix, Sigma's Kinetic Grasp, Javelin Spin, Doomfist's Power Matrix and Kekkai Sanctuary all delete it mid-air; Genji's Deflect **reflects it and transfers ownership**, so it does full (not halved) damage to you. Once it has detonated, the explosion and the burn ignore all of that.
- Bullets are ordinary hitscan: stopped by barriers, eaten by DM/Kinetic Grasp, reflected by Deflect. **A deflected Coach Gun does not boop Genji, and doubles your own knockback**: that is how Ashes fall off Ilios.
- Burn is a cleansable status. **Suzu, any Zarya bubble, and picking up a health pack remove it instantly.** Plan for a 50-damage dynamite, not a 150-damage one, against Kiriko/Zarya.
- **Amplification Matrix boosts a Dynamite only if the projectile flies through the window.** Boosting the explosion or a burning player does nothing.
- You can **jump while scoped without breaking ADS**. After a scoped shot, re-scoping and firing costs at least **0.240 s**, and Ashe eats an extra ~0.096 s of recoil-settle that Cassidy does not.
- **B.O.B. gives no ult charge to anyone who shoots or heals him** (Mercy damage boost still works on him directly), applies the global anti-heal himself, and does **not** receive it. He contests and captures objectives and pushes payloads. Sombra's Hotfix can disable him for 3 s; Sleep Dart takes ~5 s off the clock; a charging B.O.B. that collides with Reinhardt Charge, Rocket Punch, Shield Bash, Whirlwind Dash or another B.O.B. **knocks both down for 1.7 s**. He walks into a Symmetra Teleporter if one is in his path, and he prefers to shoot whatever Ashe is shooting.

### Perks

**Minor: Remote Detonator (87% pick):** press Ability 2 again, Dynamite blows after a 0.5 s delay. **Minor: Double-Barreled (13%):** booping an enemy with Coach Gun lets you fire it once more within 2 s (the second shot's knockback penalty was removed 16 Jun 2026; the window was widened 1 s → 2 s on 14 Apr 2026).

**Major: Viper's Sting (80% pick):** two consecutive scoped shots on the same target apply **25 extra damage** as a 1-second DoT. The shot that *applies* it doesn't count toward the next one, so from four scoped shots the 2nd and 4th proc. Missing, hitting a different enemy, or waiting 3 s resets the counter; unscoped shots in between are harmless to the count. **Major: Airburst (20%):** Dynamite's radius goes **5 m → 7 m** while airborne and the throw refunds **6 ammo** (up from 3 on 16 Jun 2026).

**Decision rule.** Take **Remote Detonator + Viper's Sting** by default and stop thinking about it (Kajor: Remote Detonator "99% of the time"; KarQ sees both taken almost every time). Kajor's exception is Double-Barreled into dive. Remote Detonator removes the ~0.3 s of aiming-at-your-own-dynamite tax and, more importantly, lets you detonate around a corner you cannot shoot through and while already scoped on a different target. Viper's Sting is what makes **scoped headshot + scoped bodyshot = 250 exactly**, which is the whole squishy roster; without it that combo leaves a sliver. Warn's framing is the right one: Ashe's cooldowns are long (10 s / 12 s), so perks that improve a cooldown are rate-limited by that cooldown, while perks that improve your gun pay out on every single shot.

Deviate in two cases. **Double-Barreled** is worth it against committed dive (Winston/Ball/Doomfist plus a Genji or Tracer) where one boop does not create enough distance: the second barrel within 2 s is the difference between surviving a Leap+Bubble and dying inside it, and it doubles as a second dynamite detonator. **Airburst** earns its slot on Push and Flashpoint chokes where you are throwing into clumped bodies: 7 m of airborne radius reliably catches two supports behind a tank, and the 6-ammo refund is effectively half a reload every 12 s, which matters on a 12-round magazine that reloads at 0.25 s per bullet.

### Damage breakpoints

Everything below is at full damage (inside 20 m hipfire / 35 m ADS).

- **ADS head 150 + ADS body 75 = 225** → kills every 225-HP hero outright (Widowmaker, Sojourn, Mercy, Kiriko, Pharah, Sombra, Moira, Lúcio, Freja, Juno, Jetpack Cat, Wuyang). **With Viper's Sting the second shot adds 25 → exactly 250**, killing the entire 250-HP block (Ana, Cassidy, Genji, Hanzo, Soldier, Ashe, Venture, Junkrat, Emre, Shion, Sierra, Baptiste, Illari, Mizuki, Lifeweaver, Zenyatta). This single breakpoint is why Viper's Sting is at 80% pick.
- **Two ADS bodyshots + Sting = 175** → kills Tracer, leaves a 225 on 50.
- **ADS head 150 + hipfire body 35 = 185** → kills Tracer, leaves a 225 on 40 and a 250 on 65.
- **Two ADS heads = 300** → kills Mei (300) and Reaper (275), but not Torbjörn (225 + 75 armor, which survives on a sliver after armor), armored Bastion (350) or a Role Queue tank with the Tank passive's extra 150 health.
- The popular hipfire → scope → hipfire combo (Awkward) is **35 + 150 + 35 = 220** when only the scoped shot crits: that leaves a 250 alive on 30. It executes only if the opening hipfire also crits (**70 + 150 + 35 = 255**) or you land a fourth shot. Use it as the *fastest* way to strip a target and force a cooldown; the guaranteed execute is scoped head → scoped body with Sting.
- **Dynamite full value = 50 + 100 = 150.** Dynamite (150) + one ADS body (75) = 225. Dynamite + ADS head = 300. Dynamite explosion alone (50) + ADS head (150) = 200, and the burn finishes any 250 by itself if they don't cleanse: **that is the real dynamite kill pattern: chip, then let the DoT collect.**
- **The global −30% anti-heal does your DoT's work for you.** Each burn tick is a damage instance, so a 5-second burn keeps the enemy's incoming healing suppressed for 5 seconds without you firing a shot. Against a 250 HP target being healed for ~60 HPS, burning them is worth roughly 90 denied healing on top of the 100 burn damage. It does not stack with itself, so a second Ashe's burn adds damage, not more suppression.
- **Scoped bodyshots into armor take 68 instead of 75; burn ignores armor entirely.** Tank kill counts vary with the current 150-health Role Queue bonus and each tank's armor, so do not use a fixed shots-to-kill list. Remember the tank passive: **damage into tanks gives 40% less ult charge and perk progress.** Ten scoped bodyshots into Reinhardt is 6.6 seconds of your life for 60% credit. Farm the supports.

### Macro playstyle

Ashe's job in the formation is to **own a sightline that the enemy tank cannot contest and the enemy supports cannot heal through**, and to make the enemy backline pay rent for standing anywhere their tank is not. You are the second-longest-range threat on most teams after a Widowmaker, which means you set the *distance* of the fight: if you hold a 25–30 m line, the enemy either walks into your damage or gives up ground.

**First fight setup.** Throw Dynamite at the choke **10–12 seconds before the fight starts** (Kajor's number) for free ult charge and to have it back the moment bodies commit. Reload between every engagement. Ashe reloads one round at a time, so a partial magazine is a partial fight. Take your angle *timed to your tank's aggression*, not before it: an off-angle only forces a response while your team is applying pressure, so the trigger to move up is the moment your team starts shooting, not a fixed distance or a feeling that the angle looks open. An off-angle taken early, before that pressure exists, is a solo death; the same angle taken while the enemy is looking at your tank is a free crossfire, because the enemy now has to split attention between the frontal threat and you instead of turning on you for free.

**Angles.** The Kajor/Awkward rule is the same one: do not stack on your team and do not isolate from it. The correct position has four properties: cover to break line of sight, a sightline onto squishies, distance from flank routes, and **both an aggressive and a defensive rotation** you can take with Coach Gun. If any of those four is missing you are in the wrong spot.

**Ult and cooldown economy.** Coach Gun is your only escape: against dive, holding it is correct even if it means giving up damage, because the crit-CDR only refunds it if you're hitting heads, which you won't be while being dived. B.O.B. is cheap for what he does; hold him only long enough for the enemy to commit. Spilo's rule is the right one: **once an ultimate is charged it becomes a liability to hold, because unspent ult charge is not building your next ult.** Use him mid-fight when Sleep Dart, Hotfix and Suzu have already been spent.

**Won vs. lost fights.** Won: push your angle forward with the team and chase. Coach Gun *forward* to close distance is a legitimate, under-used aggressive option when you have a numbers advantage. Lost: leave early. Ashe has no escape once Coach Gun is down and no self-sustain; staggering as Ashe costs your team the only long-range answer to their high ground. If you are the last alive and the fight is lost, regroup: a staggered Ashe means the enemy holds the sightline uncontested for the next 20 seconds.

**Your pick dictates teammates' positioning:** an Ashe on a high-ground off-angle pulls at least one enemy support's attention off their tank, which is what lets your Reaper/Anran walk in. Tell your team where your angle is.

**VOD-review refinement.** Spilo's diagnosis of a Diamond Ashe is that she was "too urgent to do something, but not urgent enough to be somewhere": decide the destination before pressing Coach Gun (10s), and if a better angle is under three or four seconds away, take it rather than firing from the wrong place, because doing nothing for two seconds beats shooting from a position that produces nothing. He also treats downtime as correct play, since a good position with the burst already spent does not need 100% uptime. From Warn's five-coach session: start the fight on the angle Coach Gun reaches rather than the shallow one you spawn into, because opening low means spectating the first 10 to 15 seconds of every fight (Hunter); throw Dynamite (12s) onto a stack you baited through the choke instead of onto a prediction (Apply); and treat consistent crosshair placement and click timing as the mechanic, with flicking as a last resort (Shri). Note that session is played in 6v6, so its comp math does not transfer, and Spilo's falloff figures in the Diamond VOD are stale against this chapter's current numbers. WizardHyeong adds three duelling habits: do not share a sightline with your own supports, since one enemy cooldown then catches both; sit diagonally opposite whichever flank is currently live; and pre-aim beside the cover an enemy Ashe keeps retreating behind, switching to a flick only once she varies the route. Skufzy's run contributes jumping against a scoped Hanzo or Widowmaker at long range, where it ruins their headshot at almost no cost, and aiming through strafes rather than flicks. B.O.B. amplifies an engage your tank already started; thrown first to manufacture pressure he simply gets shot down (Spilo).

### Micro playstyle

**Aim.** Pure flicking with a pre-placed crosshair. Ashe is not a tracking hero. Kajor's coaching point is the one that fixes most players: **put the crosshair on the exact corner at head height and wait**; the miss usually happens before the flick, because the crosshair started 30° off-line. Relative zoom sensitivity defaults to 60%; leave it unless your scoped flicks are consistently short.

**Ability sequencing with timings.**
- *Dynamite self-detonation:* the dynamite lands on your crosshair the instant you regain control. Throw, hold primary fire without moving the crosshair (moving *forward* is fine, backward is not) and it detonates in front of you. With Remote Detonator, tap E instead: 0.5 s fuse, and you can be scoped on someone else while it goes off.
- *Anti-dive:* dynamite at your own feet → Coach Gun the moment the flanker arrives. The boop and the detonation happen together; you take **half** the damage they do (25 + 50 self vs. 50 + 100), and a Mercy pocket or Brig repair pack erases even that. Against a dashing Dragonblade Genji this both separates you and denies him the dash reset.
- *Mobility:* Coach Gun fires 0.16 + 0.38 s after input and **you can re-aim during the cast**: input it looking forward, then snap to the ground behind you to launch up and back. Straight down for height, horizontal for distance (9.4 m at 18 m/s).
- *Weapon switching:* hipfire the moment an enemy is inside ~10 m. You lose the 25% move-speed penalty, your hitbox stays mobile, and the first two hipfire shots have **zero spread**: spread only begins on the third. Two accurate hipfires after a headshot is the correct finisher at any range, including long ones.

**Reload discipline.** Never enter a fight below ~8 rounds. Tap reload during every lull; you keep every bullet loaded when you cancel. A full reload is 3.5 s, which is five scoped shots of tempo you do not get back.

**Cover.** Jiggle-peek scoped: scope behind cover (0.19 s), step out, fire, step back. Do not hold the scope in the open: the 25% slow makes you a stationary target, which is Awkward's number-one listed mistake.

### What to DO

- Time your angle to your tank's aggression, not to when it looks open: hold back until your team starts shooting, because that's what forces the enemy to split attention instead of turning a free gun on you.
- Scope for anything past ~15 m; hipfire for anything closer. Do not split the difference.
- Open every duel with the headshot, then commit to the Viper's Sting follow-up on the **same** target: swapping targets resets the counter and wastes the perk.
- Throw Dynamite where it hits the most bodies *or* where it sets up a specific kill, and time it to your tank's swing. Throwing it into a Reinhardt shield is a 12-second cooldown spent on nothing.
- Detonate mid-air over barriers rather than fighting the barrier. Dynamite bounces off Reinhardt's shield and gets stuck on slopes: do not trust geometry.
- Use Coach Gun on enemies mid-ability: Winston mid-Leap (he stays suspended and helpless), Ball at the apex of Piledrive, Roadhog the instant he hooks a teammate, Torbjörn while he places Molten Core, Reinhardt before he Charges a teammate.
- Burn a Reaper to force Wraith, burn an Ana to force her own Biotic Grenade, burn a Soldier off his Biotic Field.
- Place B.O.B. on a **backline or flank angle that creates a third firing line**, not at the enemy tank. Check he can see over the payload.

### What to AVOID

- **Playing like a sniper.** Ashe reaches 22.5 per scoped bodyshot at 55 m, and cannot land Dynamite reliably from that far out. The hero's damage lives at 20–35 m.
- **Spamming hipfire into barriers, Fortify, Defense Matrix or bubbles.** You are burning a 3.5-second reload for zero value.
- **"Use Dynamite off cooldown, always."** This is the most common bad advice and both Kajor and Spilo reject it explicitly: waiting two seconds for a better dynamite regularly converts one kill into two. It is a 12-second cooldown, not a 6-second one.
- **Holding B.O.B. for the perfect moment.** He is a 2450-cost ult, not a Grav: an average B.O.B. now beats a great B.O.B. two fights from now.
- Pressing Q into an un-spent Ana or Sombra. Wait out Sleep Dart, Hotfix and EMP; Hotfix disables B.O.B. for 3 s of his 10 s window and a slept one loses half his life.
- Coach-Gunning a deflecting Genji or a boosting/matrixing D.Va: no boop on them, double boop on you.
- Holding the scope in a 1v1. Slower and stationary loses to everything.
- Dying for the objective as Ashe. You are not the body that touches.

### Matchups

**You beat at range:** **Pharah** and **Jetpack Cat** are Ashe's strongest settled matchups. **Junkrat**, **Torbjörn**, **Bastion**, **Echo** and **Freja** are favourable only while you maintain the 30 m sightline. Against Bastion in Sentry, expose a sliver of your body from an off-angle and chip; against Recon Bastion, take the range duel. **Symmetra is conditional:** Counterwatch rates Ashe strongly into her, but Kajor says an immobile Ashe loses if she flanks into beam range. Dynamite the far end of her Teleporter and detonate it when someone walks through. Against Torbjörn, three unscoped shots drop his turret if you are not far away (KarQ), so clear it with a jiggle-peek before it chips you.

**Threats to manage:** **Widowmaker (+9.8, your hardest counter)**: she outranges you, her charged headshot kills you outright, and yours doesn't kill her. Never take a straight sniper duel at her range. Either force the fight onto a short sightline where your 0.19 s scope-in beats her charge time, or play an angle she has to swing wide to see. Understand corner matchups: the player *next to* the corner chooses when the duel happens, the player *far from* it wins the duel that results: so if she's hugging the corner, don't peek it, rotate. **Hanzo (+5.8)** one-shots you at max charge and bursts with Storm Arrows; only duel a Hanzo who is visibly missing. **Anran (+4.1)**, **Vendetta (+3.4)**, **Genji (+2.2)**: flankers who close before Coach Gun comes back. **Venture (+3.8)** is overrated: Kajor's Venture guide says your range "can make your life hell" and Venture gets dynamited before it reaches you, so only Burrow engages work. KarQ's dragon-blade counter is specific and worth internalising: the moment a Genji dashes in with Blade up, throw dynamite at your own feet, coach-gun to separate, then detonate: this both denies the dash reset and threatens the kill. **Cassidy (−0.8, near-even)** is a pure range question: he wins inside his falloff, you win past ~25 m where Peacekeeper decays before your ADS does. **Tracer (+0.0)** is coin-flip statistically and miserable in practice: a scoped headshot leaves her on 25 HP, so you need a hipfire follow-up on a blinking target. Play high ground she can't reach instead of gambling on the flick.

**Tanks.** **Winston (+5.9)** and **Doomfist (+6.2)** are your two worst (Winston by creator read, with The WatchOver calling dive tanks "her absolute worst nightmare"; Doomfist on wiki and counterwatch only, no current creator covers him): both close instantly and out-sustain your close-range output; vertical Coach Gun dodges Rocket Punch and suspends a leaping Winston. **Wrecking Ball (+5.8)** is the same problem with more health, though Ashe is the best Minefield-clearer in the game (one dynamite or B.O.B.). **Orisa (+1.0)** is the most annoying stalwart: Fortify eats the boop, the knockup, headshots and much of the dynamite, and Javelin Spin deletes both bullets and the dynamite projectile: only shoot her when Fortify is down. **Ramattra (−6.0)** is your best tank matchup: throw dynamite over the barrier and detonate mid-air.

**Supports who ruin you.** **Lifeweaver (+7.2)** has a high counterwatch rating, but only Awkward's Lifeweaver guide backs it and no Ashe player discusses it, so rank it low: Life Grip pulls your target out of the 150+75 combo at the exact moment it lands, and Petal Platform gives low-ground enemies a high-ground answer. **Kiriko (+5.0)** cleanses your burn and teleports out of the kill. **Mercy (+3.5)** is the reason you shouldn't take the mirror duel into a pocket. **Ana (+2.6)** out-ranges you with no falloff and sleeps B.O.B.

### Synergies

**Tanks: Doomfist (+0.8% above expected), Reinhardt (+0.6%), Domina (+0.4%).** Doomfist is the counter-intuitive one and it makes mechanical sense: he creates chaos in the backline while you hold the long angle, and Rocket Punch's knockup is a free scoped-head window on anyone pinned.

**Damage: Anran (+1.7% above expected), Mei (+1.2%), Reaper (+1.0%).** The Flanker + Sharpshooter split is the classic crossfire: Reaper forces the enemy to turn inward, you punish from the outside.

**Supports: Baptiste (+0.8% above expected), Jetpack Cat (+0.6%), Mercy (+0.5%).** Baptiste's Amp Matrix doubles a Dynamite if the projectile flies through the window (aim the throw *through* it), Immortality Field covers your angle, and his Window turns your scoped shots into 150 bodyshots. Mercy's 25% boost turns an ADS headshot into 187.5 damage, not a one-shot on a 225-HP hero, and pairs with your ability to stay at mid-range where she's safe. Ana can Nano-Boost B.O.B., a 1150-HP turret in Role Queue whose damage applies the normal combat healing reduction. Zenyatta's Discord only raises a scoped headshot to 195, still short of a 225-HP Widowmaker.

**Anti-synergies on your own team:** a second long-range poke hero (Widowmaker, Hanzo, Sierra) on top of you means neither of you gets a clean sightline and your team has no one contesting close range. Symmetra's Teleporter is an active hazard: a charging B.O.B. will walk into it. A Mei wall placed mid-fight regularly cuts your only sightline.

### Maps

Counterwatch's 2 Oct snapshot is clear about what she wants: **Havana 54.0%, Junkertown 53.4%, Circuit Royal 53.3%, Samoa 52.6%, Suravasa 52.5%**. By mode: **Escort 52.5% > Flashpoint 51.6% = Hybrid 51.6% > Push 50.3% > Control 49.9%.**

**Best.** *Circuit Royal* and *Havana* are long, straight, high-ground-rich Escort maps where a defended sightline decides the push: on Havana attack, the corner matchup against the defending sniper on the long street is the fight; play *away* from the corner so you win the duel, or ignore it and rotate. *Junkertown* first-point attack: take the left/scaffold high ground surrounding your team rather than pushing right side: right side is a short-sightline proximity fight against a Reinhardt/Zarya that you lose. *Numbani* and *Dorado* both give you a defender's high ground over a long payload street: play *back* off the high ground and force the enemy sniper to grapple up into you rather than trading peeks.

**Worst.** *Ilios 48.3%, Nepal 49.3%, Antarctic Peninsula 49.1%*. Control points are small circles with short sightlines, multiple flank routes and a lot of vertical geometry, which is the exact inverse of what her gun wants. On Lijiang Control Center, split wide for a long aggressive angle rather than fighting on the point; on Ilios Ruins, find the Goldilocks position between "isolated off-angle" (free dive kill) and "stacked on your backline" (surrounded).

**Per mode.** *Escort/Hybrid:* you're the defender's best long-lane hold and the attacker's best answer to a defended high ground. *Push:* Colosseo, Esperança, New Queen Street and Runasapi all have a long central lane, good for the gun, but teams bunch behind the robot, which is where Airburst earns a look. *Flashpoint* (New Junk City, Suravasa, Aatlis): points are far apart, so B.O.B. as an extra body contesting or stalling a point during a rotation is worth as much as his damage. *Control:* accept it's her worst mode, play for the flanks and off-angles rather than the point.

### Tricks & tech

- **The two-shot sniper.** Hipfire spread starts on the *third* shot. Two hipfire rounds fired back-to-back are pinpoint at any range, which makes "scoped headshot, unscope, two hipfires" the fastest long-range finisher in the kit and far better than eating the 0.658 s scoped recovery.
- **Reload-cancel.** Start reloading the moment you break line of sight and fire the instant you re-peek: you keep whatever loaded. Ashe is the only hero for whom a 0.75-second reload is a real thing.
- **Dynamite around corners.** With Remote Detonator you can lob a dynamite over cover onto a corner an enemy is holding and detonate **without ever peeking**, taking them past your one-shot breakpoint before the duel starts. This is the cleanest way to force an advantageous sniper duel.
- **Coach Gun as a detonator.** The pellets reliably detonate a just-thrown dynamite, which means one input both boops the flanker off you and burns them.
- **Vertical Coach Gun displacement.** Boop yourself straight up on the cast to dodge Rocket Punch and its follow-up, and Reinhardt's Charge and Earthshatter (KarQ). Being *rooted* mid-air (Steel Trap) cancels the movement, but being *hindered* does not.
- **B.O.B. collision knockdown.** Firing B.O.B. into a charging Reinhardt or a Rocket-Punching Doomfist knocks both down for 1.7 s: a legitimate defensive use of the ult that also answers an ult.
- **B.O.B.'s uppercut is a shooting gallery.** A 225-HP hero dies to a scoped headshot in the air; a 250 survives a bodyshot by exactly 5 HP after the 120 charge damage: so land the head, or have the burn already ticking.
- **Audio cues:** Pharah's jetpack and Genji's dash are loud enough to Coach Gun on reaction; Airburst's successful air detonation plays a distinctly louder SFX, which is how you learn the timing.
- **Recoil recovery aim compensation** (default On) stops the downward return pull if you apply enough vertical input after the shot: leave it on and learn to pull down, or your second scoped shot climbs.
- **Force the cleanse.** KarQ's general rule for fighting sustain heroes: land dynamite on a Reaper and he almost always Wraith Forms to cleanse the burn rather than eat it: same logic applies to a Soldier standing in his own Biotic Field (it heals through the burn, but the explosion plus lingering DoT usually still threatens a kill, so he has to leave the circle) and to Moira, who Fades the instant the burn starts ticking during her own Coalescence. You are trading a guaranteed 100 damage for a guaranteed cooldown; take that trade every time it's offered.
- **Rip-Tire mixed answer.** Scope and shoot it twice to destroy it outright, or dynamite it and let the burn finish the job if you don't have the angle for a clean shot: either works, but don't try to outrun it.
- **Zenyatta's static hitbox during Transcendence.** He cannot be killed while transcended, but he also cannot Crouch or juke. Coach Gun or B.O.B. can knock him up mid-cast, which is free zoning value even though the kill won't land.

### Ult usage

**Charging.** 2450 cost. Dynamite thrown at a choke 10–12 s pre-fight is the cheapest ult charge in the kit; damage into tanks pays **40% less** charge and perk progress, so scraping the enemy Reinhardt all game is the slowest possible route to B.O.B. Damage to B.O.B. gives the enemy no charge, which makes him a defensively cheap ult to spend.

**Placement.** Two things matter (Spilo): **crossfire** and **hitting someone with the charge**. When you can't have both, take crossfire. The question to ask is "where do they hide from my team, my gun, and B.O.B. at the same time?": the answer should be nowhere. Backline > flank > payload > enemy tank. Check his line of sight isn't blocked by the cart or a Symmetra barrier before you commit, and check he isn't about to run off the map: he charges where you're looking for up to 65 m.

**Timing.** Mid-fight, after the enemy has committed cooldowns. Early B.O.B. gets slept, disabled by Hotfix, bubbled or simply focused before the fight starts. Against a mirror Ashe, answer B.O.B. with B.O.B. and focus theirs: yours survives, theirs gets nothing.

**Other uses:** contesting or stalling a point when you would otherwise be C9'd, clearing a Minefield, shielding a team inside Primal Rage by forcing Winston to deal with 1000 HP of distraction.

**When it loses value:** into an unspent Suzu/Sleep/Hotfix, into Fortify (no knockup), in a corridor where he has one target and full enemy focus, or when the enemy already has the objective and 10 seconds of turret time changes nothing.

### Learning path

**Drill first, in order:** (1) scoped-headshot crosshair placement: put the crosshair on the corner at head height *before* the peek; (2) the scope-head → scope-body Viper's Sting execute on the same target, because that is the only guaranteed 250-HP kill in the kit; (3) hipfire/ADS switching by range, with the two-pinpoint-hipfire finisher; (4) Dynamite lead on a 25 m/s arcing projectile: place the crosshair where it will *land* rather than tracking it.

**Three measurable benchmarks:**
1. **Scoped critical hit rate ≥ 30%** in ranked play. Below that, your Coach Gun is on a real 10-second cooldown and you are playing a worse Soldier.
2. **Damage per 10 minutes above 9,000** (the hero average is 8,985; the DPS-role average is 8,156) with **deaths per 10 min at or below 7.0**. If damage is high and kills are low, you are farming the tank: retarget to supports.
3. **B.O.B. used within 15 seconds of charging, in three fights out of four**, with at least two enemies in his cone at deployment.

**The common plateau** is the passive-angle trap: comfortable damage numbers, low deaths, losing games. A good K/D with a losing scoreboard means your risk is too low. The fix is not more aim; it is taking the off-angle timed to your team's aggression, so your damage lands on people who cannot shoot back instead of into a shield from behind your tank.

## Bastion

Specialist sub-role, Poke/Brawl archetype (the wiki files him under jack-of-all-trades alongside Soldier: 76). Effective range band is mid: his Recon weapon has real falloff-adjusted reach and his Assault cannon is spread-limited past 30m, so he is neither a poke sniper nor a true brawler. Current standing: **48.5% win rate, Tier D**, 161,569 tracked 5v5 matches (counterwatch.gg, updated 2 Oct 2026). He leans **Rush 100% / Poke 60% / Dive 0%** in that dataset (Rush = its label for fast Brawl): he simply cannot function in dive shapes. Pick rate falls from 16.6% in Bronze to 6.8% in GM+, while win rate remains between 47.9% and 48.9% across the listed ranks: he is picked as a "free win" button in low ranks far more than he actually performs like one.

### Kit — exact numbers

| Component | Values |
|---|---|
| **Configuration: Recon** (default, hitscan) | 23 dmg (7.5 at falloff), falloff 30–50m, headshot ×2, 6 shots/s, 25 ammo, reload 1.2s, no spread, DPS 138 while firing (103.4 sustained w/reload) |
| **Configuration: Assault** (toggle, hitscan) | 12 dmg (3.6 at falloff), falloff 30–50m, **no headshot**, 30 shots/s, infinite ammo, 2° spread, **−35% move speed**, DPS 360 while firing. Cannot crouch. Lasts up to 5s (6s before 6 Oct 2026), then reverts to Recon; toggle back early and the 12s Reconfigure cooldown starts sooner |
| **Reconfigure** (ability 1) | 12s cooldown; cast ≈1s into Assault, ≈0.5s back to Recon. Usable mid-air. Recon ammo auto-refills ~1.5s after returning to Recon |
| **A-36 Tactical Grenade** (secondary fire, either form) | 8s cooldown; direct hit 115 total, splash to enemies 100→50, splash self-damage 50→25; radius 2–4m falloff; 0.37s explosion delay after impact; projectile speed 40 m/s; bounces once off a wall, **not** off the ground; sticks to enemies/barriers |
| **Configuration: Artillery (ultimate)** | 2050-point cost; 3 shots, top-down aim camera (secondary fire toggles it); 550 center damage, 250→50 AoE falloff, radius 1–6m; 1.25s impact delay per shot, 0.18s minimum between shots, 8s max total targeting window; no headshot; immobile and stunnable out of it |
| **Ironclad (passive)** | −20% damage taken while fully transformed into Assault or Artillery, applied before armor is factored, capped at −50% total when stacked with other reduction-cap effects |
| **Specialist passive** | Eliminating an enemy grants 1.5× reload speed for 3s, refreshed on further kills |
| **Health pool** | 250 health + 100 armor = 350 total. Armor applies a flat −7 reduction per hit ≥14 damage (halves hits under 14) before health is touched |

Non-obvious rules: the grenade is **partially** blocked by Defense Matrix, Kinetic Grasp, Power Matrix, Javelin Spin, and Kekkai Sanctuary: they can destroy the airborne projectile, but if it has already impacted, the explosion still applies. Genji's Deflect reflects the live projectile back at you. Artillery shells are interactable only on the way down: the upward launch animation is purely cosmetic and cannot be blocked, but the descending shells can be intercepted by barriers, Defense Matrix, Javelin Spin, Kinetic Grasp, Power Matrix, Kekkai Sanctuary, or Deflected by Genji. Amplification Matrix boosts grenade damage only if the projectile itself passes through it: splash alone passing through gets nothing.

### Perks

| Slot | Perk | Effect | Pick rate |
|---|---|---|---|
| Minor | **Smart Bomb** | Grenade self-knockback +25%, no longer self-damages you | 29% |
| Minor | **Configuration Reload** | A-36 cooldown −4s when changing configs. Assault refreshes it on both entering *and* leaving; Artillery only on leaving | 71% |
| Major | **Lindholm Explosives** | Assault's weapon fires slow explosive shells instead of the rotary cannon: 50 direct-hit (140 total with splash), splash to enemies 90→27, splash self 36→10.8, radius 3.5m, 1.33 shots/s, DPS 186.2 (roughly half raw Assault DPS), projectile speed 100 m/s, no falloff or spread | 26% |
| Major | **Self-Repair** | Press ability 2 to heal 90/s; resource meter (3.3s max duration from full, needs ~20% charge to activate, regens starting 1s after release, full recharge 6.7s); usable in Assault, **not** in Artillery; interrupted by firing, other abilities, stun, knockdown, or EMP hack | 74% |

Decision rule: **Configuration Reload almost always** (71% adoption is not herd behavior, it's correct: more grenade uptime is more kill pressure and lets you refresh mobility via nade-jumps more often). Take Smart Bomb only on maps where you lean on the grenade for vertical repositioning and the self-damage was costing you HP you needed. For majors: **Self-Repair is the default (74%)** because it turns Bastion from a hero who dies to chip damage into one who can hold an angle through poke: take it versus dive, versus long engagements, and on maps with room to disengage and heal. Take **Lindholm Explosives** specifically versus sniper-heavy comps (Widowmaker, Hanzo, Ashe) and on long-sightline maps, because it converts Assault into a burst-damage, zero-falloff poke tool that can two-tap squishies and trades range advantage back to you. Spilo's numbers: nade + explosive shell back-to-back does 255 raw burst, enough to delete most non-tanks outright.

### Damage breakpoints

- **Lindholm Explosives one-shot math**: grenade (115) + explosive direct hit (140) = 255 in under a second: kills every 250 HP hero outright and nearly every 225 HP hero even after the global −30% anti-heal reduces their sustain mid-trade.
- **Assault cannon TTK on 200 HP**: 200/360 ≈ 0.56s of sustained fire at point-blank (ignoring spread falloff at range): this is why Bastion out-damages almost every hitscan hero in a stand-and-shoot duel, and why enemies must never let him complete the transform uncontested.
- **Tank shredding**: Assault's 360 DPS makes tanks respect the window, but armor and mitigation substantially reduce its raw damage. Tank damage feeds your ult 40% slower, though, so don't farm tank HP as your primary ult-charge plan.
- **The verified Bastion breakpoint**: a full Tracer Pulse Bomb stick deals 355 damage. Bastion's 350 total HP (250 health + 100 armor) looks like it should die: it does **not**. Armor halves the 5-damage stick to 2.5 and takes 7 off the 350 explosion, so 345.5 lands and he survives at roughly **4.5 HP** in Recon; full Assault has Ironclad on top. This is a genuinely useful number: if you're Bastion and you eat a Tracer bomb stick at full HP, do not panic-cancel your form: you almost certainly live and can still fire back once, and if you're playing against Bastion, that means Pulse Bomb alone is not a guaranteed pick unless he's already taken chip damage first.
- **Recon vs squishies**: 138 DPS while firing means a clean, uninterrupted 25-round clip (no headshots) deals 575: enough to kill any 250 HP-and-under hero without ever transforming, assuming you land every shot, which is why Recon mode is not "just the mode you travel in."

### Macro playstyle

Bastion has two viable playstyles that both cycle around the same resource, your Assault window, and you pick one per game based on comp, not per fight:

- **Ballbuster**: classic shield-into-barrier setup, sit behind a Reinhardt/Sigma/Orisa and clonk Assault into whatever is exposed. Works in poke-brawl comps where the enemy runs a frontline tank you can punish for standing still.
- **Flanker**: take short-to-medium off-angles, time your Assault burst to catch backline squishies, and disengage before the enemy regroups. Works better in poke and dive-adjacent comps where there's no shield to hide behind.

Both styles run on the same discipline: **have cover, have line of sight on the enemy, have distance from flank routes, and have a rotation option both aggressive and defensive.**

**Reconfigure timing is the single highest-leverage decision in the kit, ahead of aim, and it is off-angle theory applied to a transformation instead of a position.** An off-angle (or a burst window) only works while the enemy's attention is already split by your team's pressure; popping Assault the instant your tank lands announces two threats at once and the enemy splits attention evenly between them. Both Kajor and Spilo converge on the same fix: transform roughly half a second *after* your tank's engage, not simultaneously with it, the "pickpocket at the fireworks show" principle. Wait that half-second and their crosshairs and cooldowns are already spent reacting to the loud threat, so your burst window opens against people who aren't looking at you yet. The deeper your flank and the higher the enemy's skill, the more that half-second matters: coordinated teams punish premature transforms instantly.

**"Surprise," concretely.** Awkward's single organizing rule for the difference between a Plat and a Champion Bastion is not mechanical, it's timing discipline around visibility: the moment the enemy *sees* you begin transforming, your value has already been spent, because they can simply back off and wait out the 6-second window. The fix is to disappear from view for a beat, break line of sight, let their attention fully land on your team's engagement, and only then pop Assault, so the first thing they register is already 360 DPS in their face. Popping the instant it's off cooldown, in the open, in full view, is the single biggest habit separating low-rank from high-rank Bastion play.

Target priority in Assault: prioritize whoever is **both dangerous and currently unable to mitigate**: a fortified Orisa is a bad target even though tanks look tempting, because her cooldown negates your burst; an exposed Soldier: 76 standing in the open with no cover is the correct target even though "kill the tank" is the reflexive read. Bastion rewards reading defensive cooldowns, not reflexively focusing the biggest hitbox.

On lost fights, disengage into Recon immediately: you have zero comeback tools once your Assault and grenade are both down, so staggering respawns as Bastion is unusually costly; you contribute nothing to a fight you can't burst.

### Micro playstyle

Aim in Recon is straight hitscan tracking with a tight, no-spread beam: treat it like a Soldier: 76 rifle with slightly less range and DPS but perfect accuracy; land headshots, since Recon is your only form that critical-hits. In Assault, aim is closer to "point it at the largest part of the target and hold" given the 2° spread and lack of headshot multiplier: precision matters far less than positioning and not getting flanked mid-burst.

Grenade sequencing: lead it, don't chase: arc it slightly ahead of a moving target and walk into the explosion timing, don't try to track with it. The bomb-jump tech (fire the grenade at your own feet, jump exactly as it detonates) is a genuine mobility tool for reaching otherwise-unreachable high ground, and stacking it with a Reconfigure cast (fire nade → immediately start transforming → jump right as it explodes) overlaps your transformation downtime with the jump's air time, giving you a burst of speed the enemy will not expect. Use this sparingly and only when your team has map control: you lose your Assault window for 12 seconds if you burn it on traversal instead of a fight.

**Grenade-into-Assault as a lockdown combo, not just for damage.** Awkward's framing: firing the sticky at a target right before transforming knocks them airborne, and an airborne target has no ground to strafe on: it's the closest thing Bastion has to a hard CC lockdown, and it's what lets the follow-up Assault burst actually connect instead of chasing a strafing hitbox. Use it specifically when you want to guarantee the burst lands, not just when the grenade is off cooldown.

Never hold left-click through a miss: trigger discipline matters because both weapons are precise enough that spraying blind wastes ammo and gives away your position. Reload during the 3-second Specialist passive window after a kill whenever possible; it's a free 1.5× reload speed you should be chaining kills around, not an afterthought.

### What to DO

- Cycle Assault around your team's engage timing, roughly half a second late: transforming before the enemy's attention is split gives away both threats at once and lets them wait you out.
- Treat Recon as a real mid-range weapon, not just a travel mode: use it to apply accurate pressure while staying out of open sniper sightlines.
- Use the grenade constantly: it's your highest-value cooldown for both burst damage and mobility, and it's up nearly every engagement (8s base, faster with Configuration Reload).
- Cancel Assault the instant you don't get value: the 12s cooldown restarts the moment you leave the form, so bailing early costs you nothing extra.
- Play off-angles with real rotation options, not a single committed hard flank.

### What to AVOID

- Don't jam your face into close range assuming Ironclad and armor make you a brawler: your hitbox is enormous and any competent close-range hero (Genji, Reaper, Junkrat, Venture, Torbjörn with Overload) wins that fight.
- Don't pre-fire Assault the moment it's up; a visible, early transform lets the enemy simply wait you out and then walk through you once it's down.
- Don't focus a defensively-cooled tank (Fortify Orisa, Barrier Sigma) just because it's the biggest target in front of you: that's the single most common low-rank misplay and it wastes your entire burst window.
- Don't treat him as a pure "pick this to bully tanks" hero: several tanks (Sigma, Orisa with cooldowns up, situational Roadhog/Doomfist/D.Va) actively beat Bastion 1v1, and assuming an easy matchup is how low-rank Bastions lose their turret for nothing.
- Don't overstay a flank window: the higher the rank, the smaller and more punished your flank timing becomes; if you're spotted, disengage rather than commit further.
- **Don't mistake 350 effective HP for invincibility.** Awkward's specific warning, repeated across a full VOD: Bastion's size and health pool create a false sense of safety that leads to walking into obvious shooting lanes ("very difficult to miss me, if I'm being honest"): the hitbox and lack of mobility mean every point of that HP still gets spent fast against focus fire, and greedy over-extensions off a flank are punished at every rank, not just high ones.

### Matchups

**DPS matchup**: Echo can be forced into face-to-face fights with Bastion on layouts that are hard to flank, where his hitscan pressure matters. King of the Hill and Flashpoint are the opposite case: their flank routes give Echo more ways to go around you. At close range, Junkrat is dangerous rather than free, and Genji, Venture, Reaper and other brawlers punish an overextended Bastion. Cassidy is the DPS you do beat in Assault: Ironclad blunts Peacekeeper (Counterwatch +1.7 for Bastion).

**DPS that beat you**: **Genji** (counter rating +7.6 vs you, Deflect eats your burst and his mobility escapes your Assault penalty), **Tracer** (+6.5, her Pulse Bomb nearly kills you outright and her mobility means she dictates the engage), **Hanzo** (+5.1, one-shot potential on your oversized hitbox from range you can't easily close). Snipers generally are a bad matchup band for you, not just Hanzo. Spilo is explicit that "Bastion's matchup versus snipers is not good," so treat **Widowmaker** the same way even though she isn't in the counter-rating dataset: her one-shot headshot threatens your oversized hitbox from a range neither Recon nor Assault closes safely, and Ironclad's flat reduction does little against a single huge hit. A **Symmetra** running the Hovering Barrier build is also a real check on you specifically: her perk build is explicitly tuned to counter "long-range hitscan DPS with high burst damage that is impeded by barriers," naming Bastion alongside Cassidy and Soldier: 76: the barrier denies your Assault burst line of sight outright (Nerdbrain).

**Tanks you beat**: Winston is punishable while Reconfigure is available, and Reinhardt's barrier melts to Assault. Wrecking Ball is conditional: Bastion catches him in compressed chokes, but Ball can bait the turret and leave on maps with room to roll. **Zarya** is a burst counter after her bubbles are spent, but congested maps let her reach you. Roadhog is favourable on the stats (Counterwatch +10.8) but not a free shred: Hook can pull you out of the angle, so keep Assault ready for his commitment (provisional: pre-rework source).

**Tanks that beat you**: Sigma is "terrible" for Bastion per Spilo. Accretion plus a barrier to hide behind lets Sigma out-trade you before your burst lands. Orisa with cooldowns available (Fortify + Javelin Spin) denies your entire burst window. Roadhog's hook (a displacement tool, less lethal since the 6 Oct 2026 rework), situational Doomfist, D.Va, and map-dependent Wrecking Ball or congested-map Zarya can all flip the 1v1. This is the core reason his win rate stays mediocre: **he does not automatically counter tanks anymore**, and high-rank play means respecting these matchups rather than reflexively clonking into Assault.

**Supports that ruin you**: **Ana** (top ban target, +4.2 rating, 28% pick rate: Sleep Dart cancels your Assault and forces you back to a defenseless Recon state, Biotic Grenade cripples your burst and healing), **Kiriko** (+3.8, 27% pick rate: Suzu can save a target you thought was dead), **Illari** (+5.1), **Mercy** (+2.8: enables her whole team to outheal your Recon poke while she is nearly unkillable herself if she plays safe).

### Synergies

**Best tank pairing: Reinhardt or Sigma**: a barrier gives you a safe reconfigure window and lets you commit to Assault without exposing yourself mid-transform; Counterwatch’s current duo data has D.Mon as a top-3 partner (52.4% combined win rate) for the same shield-cover reason. **Best DPS pairing: Torbjörn (53.9% combined) and Symmetra (53.7%)**: both hold the same backline turret-adjacent real estate as you, reinforcing chokepoints rather than competing for space, and Torbjörn's Overload/turret damage stacks target pressure onto whoever you're focusing.

**Support synergy**: a friendly Mercy's damage boost on your Assault burst is devastating (menacing firepower, per the wiki strategy notes), and Ana's Nano Boost is best timed to land *during* your transform animation rather than before it, so you don't waste its duration on the cast time.

**Anti-synergy on your own team**: heavy-dive comps (Winston/Ball/Doomfist engage) leave you completely unsupported: you cannot keep pace with dive tempo and end up isolated on the backline exactly like the enemy team wants. Bastion wants a comp that holds ground, not one that constantly relocates.

### Maps

**Best**: Circuit Royal (50.6%), Shambali Monastery (49.8%), Blizzard World (49.5%) and Antarctic Peninsula (49.4%). **Worst**: Ilios (46.8%), Suravasa (47.1%) and New Queen Street (47.4%). These maps reward or punish his ability to hold a mid-range angle with cover to retreat into.

**By mode** (win rate): Escort 48.8%, Hybrid 48.7%, Control 47.9%, Push 47.7%, Flashpoint 47.4%: he performs best on Escort/Hybrid where a payload gives a natural chokepoint to hold Assault behind, and worst on Flashpoint where the constantly-shifting frontline denies him a stable angle to set up rotational options from.

**Push specifically**: the grenade-into-Reconfigure high-ground tech (fire nade at feet, start transforming, jump as it detonates) has above-average value here because defenders naturally hold more high ground as attackers push: use it to contest ground you otherwise couldn't reach, but only when your team isn't mid-fight and needs your Assault cooldown available.

### Tricks & tech

- **Nade-jump**: fire A-36 at your feet, walk onto it, jump exactly as it detonates for a large vertical boost: the highest consistent height is achievable on flat ground with a direct hit under your feet.
- **Nade + Reconfigure overlap**: chain the nade-jump with an immediate Reconfigure cast so the cast's downtime overlaps the jump's airtime, giving you a burst of movement speed mid-transform that looks like nothing the enemy has seen from Bastion before.
- **Cancel discipline**: exiting Assault the moment it stops earning value restarts the 12s cooldown immediately: there's no penalty for bailing early, so never force a bad Assault window to completion.
- **Audio/positional cue**: because Recon has no back-weakspot but Assault does (behind the model), rotate your idle facing in Assault toward the most likely flank angle, not toward your primary target, whenever you're not actively bursting.
- **Grenade through Deflect**: firing the grenade at the ground near a Deflecting Genji still lands the AoE explosion even though the direct-hit projectile is reflected: useful for chip damage without eating a reflected bomb yourself, at the cost of near-zero direct damage.

### Ult usage

Artillery costs 2050 points and, remember, damage dealt to tanks charges it 40% slower: farming a shielded Reinhardt is a slow way to your ult compared to trading with squishies. Use it two ways: **to secure a pick** (pre-fight or mid-fight on a single clustered, low-mobility target. Zenyatta, a scoped Widowmaker, anyone who can't dash away between your 1.25s-delay shots) or **to zone space** (cover a high-ground angle the enemy controls, timed so it lands exactly as they're forced to react to something else, like a teammate's own ultimate or an aggressive push). The single biggest execution error is firing all three shots in a predictable rhythm (1-2-3 evenly spaced); instead fire shot one to force movement, read the strafe direction, then fire two and three faster to actually connect: or front-load 1-2 quickly and finish with a read on 3. Stationary or slow targets can be deleted outright by a full 3-shot hit: the 550 center damage totals 1,650 if all three land, but that requires the target to remain predictable. Hold it when the enemy has no clustered, slow, or predictable targets available: a wasted Artillery on a scattering enemy team produces almost nothing.

**Against a genuinely grouped enemy team, prioritize covering surface area over sequencing shots on one body.** Awkward's correction to the "read the strafe, fire faster" default: when multiple enemies are stacked together (not one isolated target), fire all three shots to hit as much of the cluster as close to simultaneously as possible rather than chaining them onto a single strafe read: the value of a grouped-target Artillery comes from denying the whole group room to stand, not from perfecting the kill on one hero. Pick the sequencing rule that matches what's actually in front of you: single mobile target → read-and-chase: a grouped team → spread for coverage.

### Learning path

1. **Drill Recon accuracy first**: spend time in the range hitting moving-target headshots with the submachine gun before ever touching Assault; it's your only crit-capable weapon and most new Bastions never learn to use it as a real gun.
2. **Benchmark 1: land the nade-jump consistently** on a stationary target before trying it in a real match: if you can't hit the ground under your own feet reliably, you'll waste the grenade cooldown in games.
3. **Benchmark 2: track your Assault "wasted window" rate**: count how often you transform and get zero kills/meaningful damage versus how often you cancel early; champion-level Bastions cancel far more than they force.
4. **Benchmark 3: identify target priority correctly** in VOD review: pause every time you enter Assault and ask whether the target you focused was actually the most vulnerable, not just the most obvious.
5. **The common plateau**: mid-rank Bastions get stuck treating him as "the hero that beats tanks by holding left-click," never learning that his real value is burst-timing and target discrimination: this caps them hard once they face any coordinated team, because the read-and-react layer (half-second-late engages, canceling bad windows, respecting tank cooldowns) is where all of his actual skill expression lives.

## Cassidy

Sharpshooter sub-role, Poke archetype, medium-range hitscan duelist (effective ~0-25m, usable to 35m). Counterwatch's 2 Oct 2026 snapshot puts Cassidy at **47.8% winrate across 207,055 community-tracked matches (D-tier)**. Its rank table bottoms at 47.2% in Diamond and rises to 49.5% in Grandmaster+, but those figures describe that tracker snapshot, not Cassidy's mechanical floor or ceiling. He was hit with a base HP nerf, 275→**250**, on 26 Aug 2025.

### Kit — exact numbers

| Component | Values |
|---|---|
| **Peacekeeper (primary)** | 70 dmg → 21 falloff (25-35m), headshot x2 (140), 2 shots/s, 6 ammo, 1.5s reload, hitscan, 0.04m projectile radius (0.07 before 6 Oct 2026), no spread. 140 DPS firing / 93.33 DPS with reload factored in. |
| **Fan the Hammer (secondary)** | Base-kit still exists: 50 dmg → 15 falloff (20-30m), **no headshots**, 8.33 shots/s, dumps all remaining ammo, 6° spread (first shot spread-free), 1.5s reload. 416.67 DPS while firing (135.14 DPS w/reload). Kills any ≤300 HP target if every pellet connects — in practice 3-4 of 6 land. |
| **Combat Roll** | 5s cooldown (cut from 6s on 10 Feb 2026), 0.4s duration, -50% damage reduction (a reduction, **not an i-frame** — you still take half damage), 6.22m distance at 15 m/s, full instant reload, passes through enemy hero collision, destroys breakables, silenced (cancelled) by Hinder/Stun/Sleep/EMP hack/Displace. |
| **Flashbang** | Live, base kit (the 2022-24 homing grenade rework was reverted back to Flashbang on 20 Jun 2024). 75 dmg, no headshot, 7m max range, 3m explosion radius, 30 m/s projectile, 0.13+0.6s cast, explodes on contact with enemy/terrain/max range (**not homing** — it's an aimed arcing projectile), 1.2s Hinder duration (buffed from 0.9s on 11 Nov 2025), -50% move slow for the duration. 12s cooldown. Hinder silences movement abilities and crouch; cleansable (Suzu); destructible in flight by Defense Matrix, Kinetic Grasp, Javelin Spin, Power Matrix, Kekkai Sanctuary; reflectable by Deflect (splash still lands). |
| **Deadeye (ult)** | 1800 charge. 150 DPS during the 2s warning window, ramping to 300 DPS after; max duration 7s; 200m range; 105° cone; -70% move penalty decaying to -35%, -40% damage reduction decaying to 0% (both fade over 1.4s after the 2s mark). Locks onto the **chest**, not the head — target indicator is cosmetic. Channeled: cancelled instantly by Stun, EMP hack, Sleep or knockdown (not by Hinder or slows). Can no longer attach to Jetpack Cat's Lifeline (6 Oct 2026). Instantly reloads Peacekeeper on activation. Can lock B.O.B. and Baptiste's Immortality Field as targets; barriers and invulnerability can still negate the fired shot. Barriers and invulnerability negate the shot but don't stop lock-on or pause the charge timer. |
| **Sharpshooter passive** | Peacekeeper crits refund 1.05s of Combat Roll cooldown (0.75% of damage dealt). |

### Perks

- **Minor: Bang Bang**: throws a 2nd flashbang, but **both** deal 40% reduced damage (75→45 each), 2nd grenade has 10m range and detonates 0.1s after the first. Doubles your Hinder uptime/area: huge in dive lobbies and for locking down duo-dive engages, weaker for straight duel damage since you lose raw burst.
- **Minor: Giddy Up** (added 11 Aug 2026, replaced Even the Odds): Combat Roll grants a 60% move speed boost decaying over 1.5s. Turns Roll into an escape/reposition tool as much as a reload/mitigation tool: take it when you need to disengage repeatedly or chase a flank rather than duel in place.
- **Major: Rollin' Round-Up**: Combat Roll heals 15 HP per bullet reloaded (also triggers off Deadeye's instant reload, despite the tooltip only mentioning Roll: up to 90 HP off a full Deadeye reload, 90 HP off a full 6-bullet Roll). Sustain-oriented; strong when you're forced into extended trades without a support pocket.
- **Major: Silver Bullet**: Peacekeeper secondary fire is replaced by an ADS piercing shot: same 70→21 falloff/headshot profile as primary, plus 50 bleed damage over 1.5s. Pierces enemies and deployables (not barriers). 8s cooldown, refreshed by both Combat Roll and Deadeye. Bleed ignores armor and can crit on the base hit but bleed itself can't. Pick rate is **90% overall, 84% at Champion**; it is close to a must-pick because it converts Fan the Hammer's wasted spread damage into guaranteed single-target burst plus armor-piercing bleed, and the CD-reset-on-Roll interaction lets you re-poke immediately after repositioning.

Decision rule: **Silver Bullet is the default major perk in almost every matchup**: it's your highest-value pick versus armored heroes (Torbjörn, Orisa, Vendetta) and whenever you can't safely get Fan the Hammer range (dive tanks like D.Va) (Kajor). Kajor's own exception is to keep Fan the Hammer (take Rollin' Round-Up) into Winston, Hazard or Bastion, where point-blank Fan the Hammer is the kill, and Fapelele also keeps it against a stunned Wrecking Ball. Otherwise skip it for Rollin' Round-Up only when you're starved for sustain against poke comps with no pocket. For minors, Bang Bang is the default and the higher-pickrate overall choice; Kajor's "just pick Bang Bang" verdict was made against the since-replaced Even the Odds. Giddy Up is the situational choice when you need cleaner disengages and rotations between angles; at Champion it edges ahead (52% to Bang Bang's 48% on owperks). Fapelele dissents by comp: into Vendetta he takes Giddy Up, since she is slow and easy to flash, the single full-damage flashbang hurts her armored HP more, and the speed gets you away from her and her tanks.

### Damage breakpoints

Bodyshot = 70, headshot = 140 (all pre-falloff, pre-armor, pre-heal-reduction).

- **175 HP (Tracer)**: 1 headshot + 1 bodyshot = 210, two shots and she's dead. A single headshot (140) leaves her at 35: any follow-up, including one Fan the Hammer pellet, finishes her; this is why the wiki calls her matchup "even → strong" once you can land the initial crit.
- **200 HP**: headshot + bodyshot = 210, kills in 2 shots (1s apart). Without any crit, 3 bodyshots (210) does it.
- **225 HP (Kiriko-tier)**: 2 headshots (280) or headshot + 2 bodyshots (280): 3 total shots.
- **250 HP (Cassidy's own current HP band)**: 2 headshots (280) in 2 shots, or headshot + 2 bodyshots (280) in 3.

Fan the Hammer at point-blank (all 6 pellets, 50 each = 300) overkills anything ≤300 HP but rarely lands clean past 3-4 hits due to 6° spread: treat it as a 150-200 damage finisher, not a guaranteed kill tool. Flashbang (75) + a follow-up headshot (140) = 215, enough to kill Tracer outright and leave a 225 or 250 one bodyshot from death, and the Hinder denies their escape cooldown in the same action. Against tanks, remember the role passive: damage dealt to tanks gives **40% less** ultimate charge, so farming a Roadhog or Orisa for ammo practice is real but slow economy: prioritize squishies whenever the fight allows it. The global -30% healing-received debuff (non-tank) means a single landed headshot meaningfully cuts into what a healer can undo that GCD: factor it into "can I win this extended trade" math, not just the burst kill math.

### Macro playstyle

Cassidy is an anti-flank / mid-range poke DPS who plays **just off** his own backline, not on top of it and not isolated in no-man's-land. Kajor's positional framework applies directly: have cover, have line of sight, have distance from flank routes, have a rotation option both forward and back. Standing directly stacked on your supports lets enemy divers approach from an angle your Peacekeeper can't cover; standing fully isolated gets you split off and picked. The fix is the "off-angle, not on-angle" rule: a position slightly wide of your team that still has an escape line back to them.

**Time the off-angle to your team's pressure, not to when the angle looks open.** An off-angle only works because the enemy has to split attention between your team's frontal threat and you; taken on its own, with nobody else pressuring, it's just an exposed body the enemy answers for free. Sync your off-angle pushes with your tank's cooldowns (per Kajor's Reinhardt-desync example: if your tank isn't shielding/engaging at the same moment you peek, you're just feeding a free pick). The trigger to commit is the moment your team starts shooting, that's the beat where the enemy's attention is forced elsewhere and your angle becomes a real **Positional advantage** stacked on top of the **Numbers advantage** your team is already pressing for. BKAir's practical sequencing for this: walk out on **main with your team first** and keep shooting whatever's exposed while you read the enemy composition, only rotate to the off-angle once you actually know what you're playing around (a Widowmaker sighted, for instance, should tighten your positioning immediately). Treat main presence as the default opening move, not the off-angle; the off-angle is something you earn once you have information on their comp, not a start-of-fight habit.

Target priority is squishy-first because of the 40% tank-damage ult penalty and because your burst (headshot+bodyshot combos) is wasted on high-HP pools. Anti-flanker duty is a first-class job: Flashbang into a headshot threatens Tracer, Genji and Sombra's escape and gives your team a follow-up window, but it is not a guaranteed solo kill, especially on tank Doomfist, so holding an angle that threatens the flank route is often more valuable than chasing frontline damage.

When your team is winning a fight, walk forward incrementally to convert range advantage into kills; when losing, disengage early and re-stage rather than trading your one life for marginal chip damage. Awkward's core thesis is that "it's never actually a 1v1" once a third party (a Doomfist, a healer topping someone off) enters, so treat every duel as contested until proven otherwise.

Respawn/stagger discipline: because Cassidy has no reliable disengage besides a 6.22m roll, dying early in a stagger fight is expensive: you lose your positioning and your team loses your zone pressure for a full respawn cycle. Prefer to hold cover and poke rather than commit to trades you can't cleanly win when your team isn't ready to follow up.

**VOD-review refinement.** Architecture controls risk: choose a compact, cover-dense room where Combat Roll (5s) returns you to cover. After your team wins a pick, keep that angle instead of dropping to the cart or main. A kill advantage only matters while the enemy has no safe path to clutch the fight back (Spilo Coaching, 2025).

### Micro playstyle

Aim is pure tracking/flicking hitscan: no leading required, but recoil recovery aim compensation (on by default) changes how the camera returns after a shot, so learn your setting. Sequence a standard engage as: primary-fire poke from cover → flashbang the instant an enemy commits into your Hinder range or dives → follow-up headshot → roll away to reload and reposition, not roll forward into more danger. Never blind-fire Fan the Hammer or a flashbang directly at a deflecting Genji: throw the flashbang to the side or above his hitbox so the splash still Hinders him without giving Deflect a target.

Stand-still discipline: per BKAir, **deliberately stop moving to land your shots in windows where you're confident you haven't been spotted**. AD-strafing desyncs your own crosshair the same way it denies an opponent's, so trade the extra survivability of movement for guaranteed accuracy specifically when nobody is tracking you. Break the habit the instant you're seen or the fight turns fast-paced; standing still in a spotted duel is a liability, not an edge, and Overwatch's pace punishes holding it too long.

Flashbang economy: BKAir's rule is to spend the grenade liberally rather than hoard it: throw it into any exchange where a target is in range instead of saving it for a "perfect" pick, since Hinder is a positioning/disengage tool as much as a burst-damage combo piece. Beyond the flash-into-headshot combo, use it defensively: flashing a diving Doomfist mid-charge, or any melee-range diver closing on you, denies their combo the same way it denies yours on them, and is often the correct use of the cooldown even if it produces zero kill credit.

Movement tech: roll-tech (roll exactly one frame after a jump input) converts horizontal roll distance into vertical height, letting you reach off-map high grounds on nearly every competitive map (Ilios Well's coastal high ground off the indestructible post, Lijiang Garden's roll-across gap, Nepal Sanctum's dresser-to-mega-highground, King's Row's trash-can roll, and dozens more cataloged by Tale's roll-tech guide). Jump-then-roll (input roll while still airborne) adds up to 3.6m of extra ground distance versus a grounded roll, useful purely for crossing gaps or escaping faster. Combat Roll instantly reloads regardless of ammo state, so weaving a roll into your rotation as a "free reload + reposition" is correct even outside danger, provided the 5s cooldown is available when you actually need the damage mitigation.

Peeking discipline: jiggle-peek from a held angle rather than walking forward onto the space you're already threatening. Kajor's clip of a Cassidy walking from a strong corner onto open point illustrates the exact mistake to avoid. You keep the same damage output from cover; walking forward only adds risk.

### What to DO

- Take off-angles synced to your team's engage timing, never as a random isolated push: the moment your team starts shooting is the trigger, because that's what forces the enemy to split attention onto you instead of answering you for free.
- Hold sightlines from cover and jiggle-peek; you deal identical damage whether exposed or tucked, so stay tucked.
- Use Flashbang proactively on any diver closing distance, even at risk of it being eaten by Defense Matrix/Kinetic Grasp/Deflect: a missed flash against an isolated Cassidy is often better than saving it and dying anyway.
- Track enemy dive-tank position at all times and default to playing the opposite side of the map from it when possible.
- Use Deadeye to zone space (holding it visibly to force a back-up) as often as you use it to secure kills: a zoning Deadeye that gets 0 eliminations but lets your team push freely is a good ultimate.
- Disengage the instant you're seen on a strong angle; get the pick or the poke, then reposition before they can organize a push onto you.

### What to AVOID

- Don't treat this as "the Wild West": chasing fair 1v1 duels is the single biggest rank-suppressing habit (Awkward's core lesson). Sucker-punch off-guard targets; don't announce yourself into an even fight.
- Don't blind-fire Fan the Hammer or Flashbang directly into a Genji holding Deflect.
- Don't walk forward off a good angle onto open ground just because you're winning the exchange: you're trading safety for zero extra value.
- Don't pop Deadeye without checking for Sigma/Symmetra walls, Sleep Dart, EMP, or an enemy Defense Matrix in your cone: all of these cancel or waste it for nothing.
- Don't stand stacked on your healers against a dive comp: it invites a clean double-dive with no escape lane.
- Don't spend your whole clip on a full Fan the Hammer volley at 15-20m; the spread wastes most pellets outside close range.

### Matchups

**DPS you beat**: Echo and Pharah (very strong / strong, low risk): hitscan bypasses their aerial evasion entirely, and Deadeye trivially locks slow-moving airborne targets. Genji (strong, high risk if you fumble Deflect timing) and Torbjörn/Symmetra (strong, low risk: both lack mobility and burst to punish your poke; though a Symmetra running the Hovering Barrier build is a real exception, see Tanks/Supports note below). Tracer swings even-to-strong once you land the opening headshot, since Flashbang fully denies her Blink/Recall escape. **Freja** is another strong matchup for the same aerial-mobility reason: her Updraft is loud and telegraphed, and creators warn her own players to respect your crosshair before going vertical, since a Cassidy who tracks the audio cue punishes her out of the sky before she gets height (Asydix). On King of the Hill / Flashpoint specifically, both this and your Echo matchup get easier still: the map layout denies flankers a route around you, forcing face-to-face fights you win by default (Awkward). Against **Venture**, the relationship is closer to mutual: your poke is a real annoyance to their burst dive, but your own total lack of mobility is exactly what they're built to punish once they close, so don't mistake being an annoyance for winning the duel (Ocie).

**DPS that beat you**: Widowmaker is your worst matchup (very weak, extreme risk): no falloff on her rifle, one-shot headshot range, and her hook repositions away from your Flashbang threat entirely; play exclusively behind hard cover against her, never challenge the sightline. Ashe is dangerous at range (her falloff profile and Coach Gun disengage beat you clean at distance) though closing to Fan-the-Hammer range flips it. Sojourn out-pokes you at mid-to-long range via Disruptor Shot and can one-shot with a charged Railgun headshot regardless of distance.

**Tanks**: D.Va is explicitly "your hardest counter in the entire game" (Tale). Defense Matrix eats Peacekeeper shots, Fan the Hammer, and Flashbang outright, and her boosters close distance faster than you can react. Play the opposite side of the map from her, avoid stacking on supports she can dive, and preemptively flash the floor she's boosting into rather than waiting to be hit (this stops the booster-melee burst combo cold). Sigma is an even/medium-risk matchup where his Kinetic Grasp shuts down your abilities and his barrier denies Deadeye sightlines: stay outside his Hyperspheres' spam range rather than trading poke for poke. Reinhardt is a strong matchup for you at range (his shield eats your poke but he can't punish it back), but never approach for a Fan-the-Hammer finish: you die to Rocket Hammer first. Roadhog is extreme-risk despite being an easy farming target: land a hook and you're dead with no defensive tool to survive the follow-up Scrap Gun blast. **Orisa** is a favorable pick-over-Sojourn matchup (Sierra): her armor blunts Sojourn's railgun value in a way it doesn't blunt your headshots, so if your team is choosing between the two hitscan DPS specifically to answer an Orisa anchor, take Cassidy. **Wrecking Ball** is a threat in the other direction: dive players are coached explicitly to abuse your total lack of mobility and strike from an angle you can't reach or expect, so treat any live Ball as a reason to tighten your positioning rather than hold a static angle (Redeznt).

**Supports that ruin you**: Zenyatta (extreme risk both ways. Discord makes you die in two bodyshots, but he's also your easiest one-shot-adjacent kill if you flank him; a good Zenyatta plays at 20m or more specifically to sit outside your effective Peacekeeper range, close to where your own falloff starts (Karq)). Ana's Sleep Dart cancels a committed Deadeye for free and reverses any duel. Kiriko's no-falloff Kunai deals 240 from two headshots, leaving 10 HP on Cassidy, and Suzu cleanses your Hinder mid-engage. Baptiste's Immortality Field is a hard counter to Deadeye specifically: it negates the killing shot outright, so confirm it's down or destroyed before committing your ultimate. A **Symmetra** with a teleporter up is a soft evasion threat to Deadeye specifically: she has "a lot of tools to evade" a channeled ultimate (Nerdbrain), namely just TPing out mid-channel, so don't bank on locking her down with it the way you would an immobile target; her Hovering Barrier build is also explicitly tuned to counter long-range hitscan burst like yours, denying your line of sight outright.

### Synergies

- **Symmetra / Junker Queen / D.Mon** are Counterwatch's current top Cassidy duos (52.3%, 52.3%, 52.0% respectively). Symmetra's Teleporter can create a pocketed flank window; the tanks create space and distraction for uncontested poke rather than dueling.
- **Sombra** (support since 6 Oct 2026) synergy: EMP destroys nearby barriers and disables every enemy it hits for 3 s, so those enemies cannot Sleep Dart or Chain Hook you during a Deadeye fired straight after it. Anyone outside the EMP still can.
- **Mercy/Tracer-style low-resource comps**: when your supports don't need to spend cooldowns on a mobile DPS or a self-sufficient dive tank, you become the pocket target by default (per Tale's Nepal game): a Mercy with nothing else to heal will keep you topped and let you play significantly more aggressively from your effective range.
- **Anti-synergy**: doubling up angles with another flanker or off-angle player on your own team is a recurring, explicitly-named mistake in Tale's VODs, "avoid doubling up 90% of the time", because it removes pressure from your team's main space and makes your whole formation kiteable. Check where your Genji/Tracer/other DPS is already applying pressure before committing to a flank yourself.

### Maps

**Conditional**: Nepal Sanctum and similar open-sightline Control points work when you have pocket healing and the enemy lacks range; then you can play from 200 million miles away, in Tale's words. Neon Junction main space and the cage/mini-room complex on Ilios Ruins give you short sightlines with an accompanying off-angle, matching Kajor's "short sight line + angle" rule. Illios Well's roll-tech spot onto the coastal high ground is a strong ratting/flanking tool most enemies don't expect.

**Worst**: maps dominated by out-ranging poke/sniper comps without a pocket. Tale calls Nepal "kind of hell for Cassidy" in that situation. Counterwatch's 2 Oct snapshot lists Suravasa worst at 46.0%, then Ilios at 46.8%.

**Per mode**: on Escort/Hybrid, hold sightlines that cover the payload's approach and rotate with the cart rather than pushing ahead of it. On Push, contest high grounds early since losing them locks you out of your effective range for the whole fight. On Flashpoint (New Junk City, Suravasa, Aatlis), the frequent map resets favor his poke-and-retreat loop over commitment-heavy dive, but Suravasa's open ranges favor snipers over him specifically.

### Tricks & tech

- **Roll-tech**: hit Roll one gameplay frame after your jump input (not before) to convert the roll into pure horizontal-to-vertical momentum, letting you reach high-ground spots most heroes need stairs for. This is a timing skill, not a positional one: orientation barely matters, input timing does.
- **Lat-tech**: an arbitrary-delay version of roll-tech for props that require rolling later in your jump arc rather than immediately (e.g., Blizzard World's hay bale, Route 66's ice box/dumpster spots).
- Combat Roll passes through enemy hero hitboxes: you can roll straight through a blocking body when repositioning, and it destroys breakable fences/props on contact.
- Rollin' Round-Up triggers off Deadeye's reload as well as Roll's, despite the tooltip text: a full Deadeye reload can heal you up to 90 HP if you were previously low on ammo.
- Deadeye's lock-on point is the target's chest, not head: line-of-sight to that specific point matters more than a visually-clear headshot angle; a target's head poking out from behind cover while their torso is blocked will NOT let Deadeye charge.
- Sound cues matter against dive: track D.Va's booster audio specifically, since it's your only warning window to preemptively flashbang the floor she's dashing toward, per Tale.

### Ult usage

Deadeye's economy is expensive (1800) and gutted by the 40% tank-damage ult-charge penalty: farm squishies, not the tank, to fill it efficiently. Three legitimate uses, per Kajor: (1) **zone space**: hold it visibly so the enemy backs off a chokepoint, letting your team push for free even without landing a kill; (2) **late-fight flank confirmation**: fire it mid-fight after the enemy has already burned their interrupt cooldowns (D.Va Matrix, Zarya bubble, Ana sleep), since a "clean" Deadeye into a defended team gets stunned out for nothing; (3) **counter enemy ultimates**: neutralize an incoming Overclock, Blade, or Flux by threatening/forcing a defensive response. Gain height before committing so your 105° cone sees over cover. Bait it out of the enemy by exposing a squishy target isolated in the open: they'll often burn a stun/EMP reactively, which you can then use to confirm your own engage cooldown-free. It loses value entirely against Baptiste (Immortality Field negates the kill), Sombra (EMP pre-empts it or removes the enemy's counter-tools first, so time your cast around her cooldown), any Sigma/Symmetra wall that blocks line of sight mid-channel, and a **Lúcio holding Sound Barrier**: a documented OWCS case (Twisted Minds vs T1) has a team simply survive a landed Deadeye through Beat's shield HP, so confirm Sound Barrier is down or already spent before you commit the full channel into a grouped enemy team (Ocie).

### Learning path

1. **Drill primary-fire tracking and headshot consistency first**. Fan the Hammer and Flashbang are supplementary; a Cassidy who can't land the 140-damage headshot consistently gets none of the perk or breakpoint value described above. Benchmark: hit 2-shot kills (headshot+bodyshot) on 175-200 HP targets in the practice range consistently before queuing ranked.
2. **Learn 5-10 roll-tech spots on your most-played maps**: measurable via Tale's rolltech guide; benchmark is landing the same spot 8/10 tries without looking up the clip.
3. **Practice disengage discipline over duel-seeking**: track your own deaths-per-10-minutes; Awkward calls 10 deaths per 10 minutes a common Cassidy problem below Grandmaster when players force apparent 1v1s. Switch angles instead of forcing those fights.
4. **Common plateau**: players get stuck sitting main space holding a "safe" angle instead of taking synced off-angles, and/or panic-Deadeye without checking for Sleep/EMP/wall counters. Both cost significant value at Diamond+ where those interrupts are consistently available.

## Echo

Recon sub-role, Dive/Poke archetype, effective band 8–18 m (beam caps at 16 m; Tri-Shot has no falloff but its 75 m/s projectile makes 25 m+ a lottery). Currently **C tier at 48.8% win rate across 54,310 tracked matches, "Very high" confidence** (counterwatch.gg hero page, updated Oct 2 2026). The rank curve is the tell: 47.1% in Bronze rising to 52.4% in Master, then 49.2% in GM+ (171 matches, low confidence). Her floor is buried and her ceiling is real, but a 225-HP body must use cover and Flight well.

Two numbers most guides still get wrong: Focusing Beam's bonus is **2.33× at exactly ≤50% of maximum HP**, and Duplicate's charge boost is **5.5×, not 4.5×** (the patch note was ambiguous; the effect is +450% on top of the base 100%).

### Kit — exact numbers

Base durability: **150 health + 75 shields = 225 total**. Shields regenerate independently of the global out-of-combat regen, which is why disengaging for 6 s refills a third of your pool for free.

| Component | Numbers | Mechanical rules |
|---|---|---|
| **Tri-Shot** (primary) | 17 per pellet × 3 = **51/volley**, headshot ×2 (34/pellet, **102/volley**), 2.97 volleys/s, 12 ammo (1 per volley), 1.5 s reload, **75 m/s** projectile, 0.175 m radius, **1.1° spread**, 151.79 DPS firing / 110.63 with reload | Standard projectile: blocked by barriers, eaten by Defense Matrix / Kinetic Grasp, reflected by Deflect and Javelin Spin. Takes damage boosts and Amp Matrix. Full magazine = 612 body / 1224 all-crit. **Three separate damage instances** — see the armor note below. |
| **Sticky Bombs** (E) | 6 bombs/volley, **5 direct + 25 explosion = 30 per bomb**, **180 max single-target**, 12.5 self-damage per explosion, **6 s CD**, cast 0.05 + 0.3 s, **1 s fuse**, 2 m explosion radius, **50 m/s** projectile, 0.27 m radius, no headshot | In flight they are destroyed by Defense Matrix, Kinetic Grasp, Javelin Spin, Doomfist's Power Matrix perk and Mizuki's Kekkai Sanctuary, and reflected by Deflect. **Once stuck, the bomb and its detonation are immune to all of that.** Phased (Wraith Form, Fade) strips stuck bombs; Suzu's invulnerability nullifies the damage without removing them. Amp Matrix only boosts them if the *projectile* passed through the window — splash crossing it later is not amplified. |
| **Flight** (Shift) | **6 s CD**, no cast time, 0.2 s min / 3 s max duration, **28 m/s burst decaying to 8 m/s over ~0.5 s**, −50% knockback received, manual cancel on the ability key | Reveals enemy health bars without damaging them. Stun / knockdown / mobility-lock suspend flight but do not end it; **only the hack from Sombra's EMP fully interrupts it**. Vertical and horizontal speed share a budget — perfectly diagonal input gives 5.66/5.66, adding strafe gives 4 vertical / 6.93 horizontal. Nov 11 2025 patch doubled air acceleration when changing direction. |
| **Glide** (passive, hold jump) | 4 m/s descent, **+50% horizontal speed** | Does **not** count against the global movement-speed buff cap. Glide's horizontal speed is 0.25 m/s *faster* than Flight's — gliding down a long line is quicker than flying it. |
| **Focusing Beam** (secondary) | **75 DPS above half HP, 175 DPS at ≤50% max HP (2.33×)**, **8 s CD**, cast 0.14 + 0.26 s, 0.24 s min / **2 s max** duration → **350 max damage per channel**, **16 m** range, 0.25 m radius, no crits | Beam keyword: **ignores Defense Matrix, Kinetic Grasp, Deflect and Javelin Spin**, but is blocked by barriers and takes **−30% damage against armor**. Channelled: no weapon or ability use during it, cancelled by stun/knockdown/EMP hack. **Flight and Glide can be used freely while beaming and vice versa**; Duplicate cancels it. If it's interrupted before the cast finishes, **the cooldown never starts**. Overhealth counts as current HP but not max HP — overhealth can push a target above the 50% line and kill your bonus. |
| **Duplicate** (Q) | **1850 charge**, cast 0.34 + 0.9 s, **15 s** duration, 40 m range, 1.3 s invulnerability on cast + 1 s on revert | Copies the target's full base HP **capped at 350 combined**. Blocked by barriers (needs clear LOS). Cannot target another Echo. Since 14 Apr 2026, **can target allies**. Target is locked out of hero swap for 20 s. **You gain no perks.** **5.5× ultimate charge from all sources** while duplicated. On revert you return to your pre-ult HP, or 50% of max (112) if it was lower. Falling off the map while duplicated is an instant elimination, not a revert. Phased during both transitions — immune to damage and most status effects (Sierra's Tracking Shot survives it). |

**Recon passive:** damaging an enemy below half health reveals them for **3.5 s, counted from your last damage instance** while they remain below half. This is not a side-effect: it's the same 50% threshold Focusing Beam uses. The moment your beam flips into bonus mode, the target is also wallhacked for your whole team, and every tick refreshes the 3.5 s timer. A beam that doesn't kill still hands your hitscan a free target through smoke, corners and Mei walls.

**The armor tax nobody accounts for.** Armor subtracts 7 *per damage instance* (capped at 50% of the instance) and reduces beam damage by a flat 30%. Tri-Shot fires three 17-damage instances, so each pellet loses 7: **51 → 30 per volley against armor, a 41% loss.** Sticky Bombs bundle direct + splash into one instance, so 30 → 23 per bomb (180 → 138 for a full volley). Focusing Beam drops to 122.5 DPS in bonus mode. Against Orisa's 300 armor, Reinhardt's 300, D.Va's 325, Winston's 200 or Bastion's 100, your printed DPS is fiction. Shoot the health bar, not the orange.

### Perks

**Minor. Aerial Munitions: Echo has infinite ammo during Flight.**
**Minor. Partial Scan: Duplicate starts with 30% of its ultimate charge** (nerfed from 50% on 16 Jun 2026). 30% of 1850 = 555 free charge; you only ever farm 1295.

owperks.com (statistics from 13 Aug 2026) shows **Partial Scan at 93%** of minor picks, against 7% Aerial Munitions. Partial Scan is the default when Duplicate is your fight-swinging resource; Aerial Munitions is for repeated Flight angles where reloads would cut the pressure.

**Major. Full Salvo: Sticky Bombs fires 2 additional projectiles (6 → 8), max single-target 180 → 240** (was +3 projectiles until 16 Jun 2026).
**Major. Focused Rush: Focusing Beam range 16 → 24 m and +25% move speed while channelling.**

Full Salvo is the correct default (Kajor; KarQ: "almost 100%"; Spilo: "the auto pick") and it is a breakpoint perk, not a damage perk: 8 sticks = 240 kills every 225-HP hero outright with no follow-up, and leaves 250-HP heroes at 10. Six sticks (180) kill nothing above 175. owperks lists Focused Rush at 55% of major picks and Full Salvo at 45%. Focused Rush is the range-and-movement option for targets that repeatedly escape the base 16 m beam. Those creator verdicts were given when the major alternative was High Beams; after Focused Rush moved to major, KarQ says "we could take the beam range now". The +25% speed is the underrated half: you can beam *while repositioning*, so Focused Rush turns a 2-second channel from a commitment into a moving one.

### Damage breakpoints

Tri-Shot volleys to kill, body / all-crit: **175 (Tracer) 4/2 · 225 (Pharah, Sojourn, Widowmaker, Sombra, Freja, Kiriko, Lúcio, Mercy, Moira, Juno) 5/3 · 250 (most DPS and supports) 5/3 · 275 (Reaper, Vendetta, Symmetra) 6/3 · 300 (Mei, Torbjörn) 6/3.** At 2.97 volleys/s a 5-volley body kill takes 1.35 s of uninterrupted tracking: long enough for any support to react, which is why raw Tri-Shot is a chip weapon, not an execute.

The combos that actually matter:

- **Tri-Shot → Sticky volley (base): 51 + 180 = 231.** Kills every 225-HP hero. Fire one volley *first*: Sticky Bombs cancel Tri-Shot's recovery animation, so the primary shot is free in tempo and lands in the same window as the 1 s fuse.
- **Full Salvo volley alone: 240.** Same 225 kill with no primary needed; leaves 250 HP at 10 and 275 HP at 35: both trivially finished by one Tri-Shot or 0.25 s of beam.
- **Sticky → Beam on a 250-HP target:** 180 leaves 70 (28% of max) → bonus beam kills in **0.40 s**. This is the bread-and-butter execute and it beats every heal-over-time support in the game.
- **Sticky → Beam on a 225-HP target:** 180 leaves 45 (20%) → **0.26 s** of beam. Note the 0.24 s minimum channel deals 42: one frame short. Don't tap; hold a beat.
- **Partial sticks:** 4 of 6 bombs (120) on a 250 leaves 130, i.e. 52%: *above* the threshold. One Tri-Shot volley (51) drops them to 79/250 and unlocks the 2.33×. Knowing which side of the line a partial stick left them on is the single highest-value piece of Echo arithmetic.
- **Mercy damage boost (+25%):** 6 sticks = 225 (one-shots 225), 8 sticks = 300 (one-shots Mei's 300), Tri-Shot volley = 63.75 so 4 volleys kill a 250. Never take Nano Boost intending to Duplicate. Duplicate ends Nano instantly and wastes it.
- **Global anti-heal (−30% on non-tanks, −15% on tanks):** the moment your first sticky lands, the target's support is healing them at 70% rate for the duration of the debuff. On a 250-HP hero left at 70, a Kiriko ofuda burst that would have cleared the threshold now doesn't: the target stays sub-50% and stays beam-food and stays revealed. Chip damage into a retreating target is not wasted; it's threshold maintenance.

**Into tanks** (5v5 role-queue totals), with the caveat that damage to tanks yields **40% less ult charge and perk progress**: the enemy tank is the worst Duplicate battery on the field:

| Tank | Total HP | Beam time from exactly half (no armor / with armor) |
|---|---|---|
| Sigma (350 + 250 shield) | 600 | 300 HP in **1.71 s** — a solo kill inside one channel |
| Orisa (300 + 300 armor) | 600 | at half the armor is already gone: 300 in **1.71 s** |
| Zarya (325 + 225 shield) | 550 | 275 in **1.57 s** |
| Winston (425 + 200 armor) | 625 | 312 in **1.78 s** |
| Reinhardt (400 + 300 armor) | 700 | 350 in exactly **2.00 s** — the maximum a single beam can deal |
| Roadhog (750) | 750 | 375 > 350 cap — **one beam cannot finish him**, plan the Tri-Shot tail |

Armor-heavy tanks flip these numbers badly: if any armor is left when the beam starts, that portion resolves at 122.5 DPS. The general rule is that Focusing Beam solo-kills a half-health tank only when their remaining pool is health or shields.

### Macro playstyle

Echo is the team's **second-wave threat**, not the opener. The loop every high-level source converges on, Awkward states it as the whole video's thesis, Kajor as the "five playstyles," Samito as the "Goldilocks zone", is: **poke to enable → wait for the enemy's attention to commit forward → sneak an off-angle → sticky-beam one target → Flight out → back to poke.** The trigger for that off-angle is the same one that governs every off-angle in the game: the moment your team's attention-grabbing threat (your tank's engage, a teammate's dive) has actually landed, not before, because that's what forces the enemy to split attention between the frontal fight and you. An off-angle taken before your team commits is just an isolated Echo the enemy answers for free; taken after, it's a **Positional advantage** stacked on top of whatever **Numbers advantage** your team's engage already bought. The failure mode that defines C-tier Echo is getting stuck in step one and spraying Tri-Shot from 30 m all fight. Poking is what you do while you wait for the angle, not what you do instead of taking it.

**Flight is a disengage, not an engage.** This is the strongest single correction available. Walk or glide into your angle; spend Flight to leave. You take angles you can *exit*, which means angles with a high ground to land on. Kajor's framing: treat high ground as helipads: ending Flight on elevation means your next cycle starts higher and lasts longer, while ending it in a pit means each cycle strands you further down with fewer options.

**Samito's Goldilocks zone** is the positioning rule with real geometry behind it: be either inside 16 m (beam range, in their face with cover to drop behind) or far enough back to be in hitscan falloff. The killbox is the 17–25 m band: too far to beam, too close to escape, and a 20 m drop to cover while a Soldier tracks you. Because Flight caps at 8 m/s and Glide at 8.25, you cannot outrun a bullet; you can only be out of its damage band.

**Cooldown trading.** Your three cooldowns cost 6/6/8 s; the enemy's answers cost far more. Every Defense Matrix, Kinetic Grasp, Suzu, Fade or Recall you bait with a sticky volley trades 6 seconds against 10–20. Bait deliberately: throw stickies at a D.Va who is *looking at you* to burn Matrix, then commit the real volley 2 s later.

**Ult economy and first fight.** With Partial Scan you need 1295 of charge: roughly one poke phase of sticky spam into a choke plus a fight's worth of Tri-Shot. Spam pre-fight stickies at grouped bodies; it's free charge and it sets thresholds for your team's opening burst. Farm squishies, never the tank (40% reduction). Dying with Duplicate up throws away ~90 seconds of work, so your stagger discipline is stricter than most DPS: leave early, and note that the respawn walk doubles as a Flight reset: fly up on the way in, cancel, glide back with the cooldown already ticking.

**After a won fight**, don't chase: reposition to the high ground covering their re-entry and use the Recon reveal to call their regroup. **After a lost fight**, you're the least useful body on a retreat: burst damage, slow escape. Hold the far angle, spam stickies for charge, let the team reset.

**Your pick dictates teammates' positioning.** A high off-angle pulls one enemy's attention upward; that's only worth it if your team takes the freed space. Kajor's rule is blunt and correct: do not go aggressive into the backline while your own backline plays passive: their angle was never cleared, so you're the only thing to shoot. With Mercy plus an immobile second support, position relative to that support, not to the sky, or Mercy has to abandon a Zenyatta to follow you.

**The assassination pattern in practice (KROW's breakdown of Yakat, a top Asia-region Echo one-trick):** the recurring shape of a winning Echo round is not "find one angle and hold it": it's *rotate opposite your team's push*. When the Allies commit to one side of the map, Yakat deliberately routes the other way, which opens a second angle the enemy has to answer with split attention; if they instead group to defend that second angle, they hand your team's push a two-way crossfire for free. The corollary that matters most: **don't immediately reuse an angle you just killed from.** The moment the enemy knows your exact position (because you just took a pick from it), staying there converts your surprise angle into a predictable one they can now pre-aim; rotate to spawn, cross to the opposite flank, and come from a location they haven't updated their read on. A successful assassination is also a cue to commit forward immediately rather than resetting: following your own kill into the space it opened creates the crossfire described above, whereas resetting every time gives the enemy a free beat to regroup.

### Micro playstyle

**Aim.** Tri-Shot is projectile tracking with a lead: 75 m/s means at 15 m the shot lands in 0.2 s, so you aim where a strafing target will be, not where they are. The 1.1° spread (tightened from 1.4° in June 2025) makes the triangle tight enough that centred hits often land all three pellets: your practical damage is 51, not "somewhere between 17 and 51," and you should treat a 34-damage hit as a miss to correct for. Stickies at 50 m/s need roughly a full body-length of lead at 15 m.

**Sequencing with real timings.** Tri-Shot volley (0.34 s) → Sticky cast (0.35 s, animation-cancels the primary recovery) → 1 s fuse → beam cast (0.40 s) → kill. Total ≈ 2.1 s from first shot to corpse, of which you're exposed for about 1.5 s. Start the beam *during* the fuse if the sticks are already on: the fuse damage lands mid-channel and flips the threshold without wasting beam time at 75 DPS.

**The flight-boost cancel** (Samito's first setting, and the most important one): set *Hold to use Flight* to **On**. Tap-and-release gives you the 28 m/s burst and immediately starts the 6 s cooldown, so you bank the velocity and get the ability back in about half the time it takes to fly the same distance manually. Chain it with Glide, burst forward, release, hold jump, and you cover more ground, faster, with Flight already recharging.

**Vertical assassination.** Fly high and close to a wall (people don't check ceilings), glide to hold altitude while the cooldown ticks, then drop with stickies on the way down and beam on landing. Because the glide descent is 4 m/s, a high enough perch means **Flight is already back by the time you touch down**: the escape is paid for before the engage starts.

**Cover discipline in the air.** Vertical space has cover too: rooflines, awnings, ceiling beams, the far side of tall buildings. Every Echo who dies "in the open sky" was flying in the open sky by choice.

**Reload discipline.** 12 volleys, 1.5 s reload. Reload during Flight repositioning, during a glide, and always after a kill. Echo has no reload-speed passive (that's the Specialist sub-role, not yours). Never start a 2 s beam channel on 2 ammo, because the instant it ends you're a 225-HP target with an empty gun.

**Settings that change how playable the flight-cancel and Duplicate techniques feel (OCZSAVAGE, controller-focused but the underlying settings exist on PC too):** turn on **"Hold to use Flight"** in hero-specific options: without it, activating Flight requires looking up and holding the jump input in a fixed pattern, which makes burst-cancel timing inconsistent; with Hold to Use on, a quick tap-and-release gives the clean 28 m/s burst described above, with no extra input fuss. Separately, **Duplicate confirmation** (a second, distinct hero option) lets you lock in *which* enemy to copy while still behind cover, then confirm the actual cast a moment later once you've committed to your entry: this means the enemy never sees who you targeted until you're already round the corner shooting, denying them the "who did Echo just copy" read that normally lets a team instantly focus the duplicate.

**Cancel rules worth memorising:** cancel the beam the moment the target dies or rises above half: above 50% you deal 75 DPS, which is worse than Tri-Shot, and holding the channel delays an 8 s cooldown. If you're stunned during the beam's 0.40 s cast, the cooldown never starts: a free re-attempt.

### What to DO

- Wait for your team's engage to land before taking an off-angle: entering while the enemy's attention is still free just hands them a free kill.
- Open fights with sticky spam into chokes and grouped bodies for charge; open *kills* with Tri-Shot → sticky → beam.
- Track the 50% line on every enemy, not their absolute HP. Your entire kit is built around one threshold.
- Call your reveals. Recon paints a sub-half target for 3.5 s refreshed per hit: that's free target-calling for a hitscan teammate.
- Fly to scout before the first fight, then cancel and glide back so Flight is up for the engage.
- Duplicate proactively at ~60–70% HP while you still have 1.3 s of invulnerability to spend as a defensive reset, not at 30 HP under fire where the cast can be interrupted and the ult lost.
- Use cooldowns *before* Duplicating: 15 s of another hero refreshes everything for free on revert.
- Take D.Va's Defense Matrix seriously: throw stickies only when she's looking elsewhere or Matrix is spent; your beam ignores it entirely, so beam her instead.

### What to AVOID

- **"Echo is a poke hero."** She has no falloff, which tempts long-range spam, but 75 m/s projectiles at 30 m hit nobody who is moving. Awkward's whole thesis: poke is the filler between angles, not the gameplan.
- **Using Flight to enter.** Entering with Flight means exiting with nothing.
- **Beaming above 50%.** 75 DPS is worse than your primary and burns an 8 s cooldown to feel busy.
- **Beaming a target who just got overhealth.** Ball's Adaptive Shield, JQ's Commanding Shout and Rally push current HP above the 50% line. Zarya's bubble prevents sticky damage while it is up, but does not unstick bombs.
- **Farming the enemy tank.** 40% less charge and 40% less perk XP, and Tri-Shot's per-pellet armor tax makes it worse still.
- **Duplicating for durability.** The 350 cap means Roadhog's 750 HP, Mauga's bulk and Junker Queen's 525 all evaporate. Samito's verdict is right and mechanically explainable: "hog is bad, he doesn't have enough health."
- **Ego-duelling in Duplicate.** You are not invulnerable in copy form. Dive to force cooldowns, *then* Duplicate and punish while their answers are down.
- **Flying near a Sombra with EMP up.** The hack from EMP is the only effect that fully cancels Flight: everything else merely suspends it.

### Matchups

**DPS you beat.** **Pharah (+10.6 counter rating in Echo's favour, the largest on her page)**: you fire ~3 volleys/s of leadable projectiles against her single slow rocket, you out-DPS her in the air, and any splash that dents her 225 hands you a beam threshold. The wiki's Pharah page agrees from the other side and adds the specific kill condition: Tri-Shot deals massive burst if you close the distance, and a Sticky Bombs volley can "instantly spell doom" if it lands on her mid-flight. Pharah has to meticulously manage her HP pool in this matchup, not just her positioning. **Widowmaker (+4.4)** if she's unsupported: approach on the ground, then burst the last 15 m with Flight; her grapple can't outrun a committed dive and 8 sticks kill her outright. **Junkrat, Mei, Reaper, Torbjörn**: all ground-bound with short effective range; stay above their arcs. Junkrat specifically is a live dispute worth recording rather than adjudicating: Awkward's own VOD-review commentary has an enemy Junkrat picking him off twice with well-aimed grenades while a teammate asks "who said that Echo counters Junkrat?". Awkward's own read is "it's the other way around" in that specific exchange, even while his kit notes above class Junkrat as ground-bound and low-threat in general. Take it as situational: an aimed Junkrat who predicts your landing spot can punish an Echo who dives predictably, even though the matchup favors Echo on paper.

**DPS that beat you.** **Cassidy** is the hardest hitscan matchup (Spilo): Combat Roll halves a full sticky volley and two taps then kill you, though past his falloff qrxu is not scared of him. **Shion (+5.1)** tops counterwatch's list, but that is a stat rating only; no creator discusses it. **Soldier: 76 (+4.2)** is contested: qrxu says "even a soldier doesn't really matter that much" because Flight gets you out first. **Sojourn (+3.9)** is stat-only, and qrxu is "still not very scared" of her. Against hitscan that does track you, a 225-HP target moving at 8 m/s in a straight line is not a duel, it's target practice. Do not contest their sightlines; make them come to you or make your team trade for them. **Bastion** in either configuration shreds you through the air: the wiki independently confirms this from Bastion's side, calling his hitscan Recon configuration "highly effective at taking long shots against Widowmaker Meccers from across the map" and killing an annoying Lúcio, and the same no-falloff hitscan logic applies directly to a low-flying Echo (Xryoto). **Sombra** moved to support on 6 Oct 2026 and her Hack and Opportunist were removed, so the old Flight-cancel threat now comes only from EMP: respect it when her ult is up.

**Tanks.** Favourable: **Reinhardt (+6.6)**: no answer to altitude, huge crit box, and his barrier is beam food; **Sigma (+6.4)**: your beam ignores Kinetic Grasp entirely, though Accretion deletes a channel; **Doomfist (+4.8)**: his cast animations are the best sticky windows in the game. Awkward: **D.Va** is the single most annoying tank for you. Boosters chase you at altitude and Defense Matrix eats both your projectiles (beam her, don't stick her); Isterman's practical advice on this exact matchup is patience over aggression: wait out her Boosters/Matrix rather than trading into them, boop-and-reposition if she closes, and take the free kill once her cooldowns are spent: the same "wait them out" discipline he applies to Echo herself when he's the one facing a diving Echo (bait the abilities, then punish once she's used them). **Orisa** negates sticks and primary with Javelin Spin but is helpless against the beam, and her Javelin can pin you mid-air; **Zarya** bubbles both eat your sticks and reset the 50% threshold; **Wrecking Ball's** Adaptive Shield overhealth does the same, so beam him *before* he presses E.

**Supports who ruin you.** **Moira is the #1 recommended ban against Echo (+4.8 counter rating at 27% pickrate)**, a counterwatch rating only that no creator discusses, though the mechanism is clear: her lock-on drains you at range no matter how you move, Fade strips stuck bombs, and her sustained throughput out-heals a partial sticky volley on a target. **Baptiste (+3.9)**: hitscan burst-heal that clears your threshold in one shot, plus Immortality Field (kill it with one sticky volley and a Tri-Shot) and an Amp Matrix that will pick you out of the sky; a Baptiste who is specifically prioritizing you over your D.Va in a mixed target call ("shoot everybody else but D.Va wherever possible, especially Echo") is a live read that Echo, not the tank, is the higher-value hitscan target on his team's priority list (Karq): expect to be the first thing a competent Baptiste tracks, not an afterthought. **Juno (+3.6 at 21% pickrate)** and **Kiriko (+2.4 at 27% pickrate)**. Suzu nullifies your entire fuse window. The Juno rating is stat-only, so treat it as a draft signal rather than a claimed Pylon interaction. **Ana** is the exception that swings both ways: her burst heal beats your burst damage and Sleep Dart is death, but she has one of the smallest hitboxes in the game and no escape when you get inside 16 m. Freja is a newer addition to this list worth noting explicitly: her own creator content groups Echo with Pharah as effectively the same matchup from her side, both fly, both fight on projectiles, both sit at 225 HP with no self-heal, and states there's no excuse for her not to two-shot either of you if you're caught in her face (Asydix). Treat a close-range Freja the way you'd treat Moira: deny the range, don't contest it.

### Synergies

**Tanks.** Counterwatch's duo data puts **D.Mon at 54.2%** and **Junker Queen at 52.0%** alongside Echo: both are aggressive, space-forcing tanks that pull the enemy's attention to the ground floor while you work the roof. Mechanically the classic pairings still hold best: **D.Va** (Defense Matrix covers your approach; your burst finishes what her Micro Missiles start), **Winston** (bubble blocks LOS for their supports while your beam melts whoever he isolates), **Zarya** (Projected Barrier lets you commit an angle you couldn't otherwise survive, and it is the single best way to protect a Duplicate). **Anti-synergy:** Orisa/Ramattra-style anchor comps: they hold a line you can't contribute to, and their own barriers block your Duplicate's line of sight.

**Supports.** **Mercy** is the mechanical fit: Guardian Angel is the only kit in the game that can reliably follow you into the air, and her +25% boost pushes a 6-sticky volley from 180 to 225, one-shotting every 225-HP hero. **Zenyatta**. Discord plus two Tri-Shot volleys puts a 250-HP target under the beam threshold, and his Harmony Orb is one of the few heals that reaches an airborne Echo. **Baptiste**: one Biotic Launcher burst leaves a 250 near-critical, so your beam opens in bonus mode immediately. **Anti-synergy:** Lúcio and Brigitte, whose heal-over-time and short range simply never reach you; **Torbjörn** shows up as Echo's highest-winrate duo (55.2%) not through interaction but because a turret holding one angle frees the other for you.

**Ult combos.** Sigma's Gravitic Flux and Orisa's Terra Surge both deliver a clump of sub-half targets straight into beam range: beam the survivor of the slam, don't waste it during the lift. Mei's Blizzard: sticky a squishy (dead) and beam a tank. Zarya's Graviton is the textbook 8-sticky window.

### Maps

Per counterwatch's current map splits: best are **Route 66 (51.0%)**, **Ilios (50.8%)**, **Hollywood (50.3%)**, **Suravasa (50.2%)** and **Numbani (50.0%)**; worst are **Havana (45.4%)**, **Blizzard World (46.7%)** and **Runasapi (47.6%)**. By mode she is best on **Control and Flashpoint (49.0%)**, worst on **Hybrid (48.6%)**.

The pattern is legible: she wants **compact arenas ringed with reachable elevation and short sightlines**, and loses on **long straight boulevards and low-ceilinged interiors**. Ilios is the ideal shape: every point is a circle with a wraparound balcony ring (Lighthouse), a pit you can beam down into (Well) or terraced ruins (Ruins), so an off-angle is always 3 seconds of glide away and the sightlines are all short enough for 75 m/s projectiles. Route 66 works because the canyon is open vertically but full of rock ledges and rooftop cover, letting you hold altitude with something to duck behind.

Havana is the worst case and the reason is structural: the long open boulevard in the middle third gives enemy hitscan full uncontested lines with nothing to break them, and the interior sections have ceilings too low to use Flight at all: you get the downsides of both bands of the Goldilocks zone. Shambali's bridge is the same problem in one straight line. Blizzard World's indoor first point removes your vertical axis entirely.

**Per mode.** *Control*: first fight is a race for the high ring; scout with Flight, cancel, glide in with it up. *Escort/Hybrid*: the payload is a fixed line of enemy attention, so the off-angle almost always exists; attack from the side the payload isn't facing, and remember the defenders' spawn advantage makes losing your Duplicate on a stagger far costlier. *Push*: the robot's forward position means the fight geometry moves constantly; your ability to abandon a dead angle and re-establish a new one in one Flight is worth more here than raw damage. *Flashpoint*. New Junk City, Suravasa and Aatlis have long rotations between points; use Flight-cancel-glide chains to arrive first and take the elevation before the fight forms; Suravasa's palace and temple layers are her best Flashpoint geometry.

**6v6 note:** two tanks means more barriers blocking Duplicate's LOS and more of your damage going into the tank-taxed pool (20% less charge in 6v6, 40% in 5v5), so Partial Scan matters more and your ult comes online noticeably later. Sub-role passives, including your Recon reveal, do not exist in Stadium.

### Tricks & tech

- **Flight-cancel cooldown farming**: tap Flight for the 28 m/s burst, release immediately, Glide the rest. Cooldown starts on cancel, so you convert one ability into distance *plus* uptime. Do this every single time you leave spawn.
- **Glide is faster than Flight horizontally** (by 0.25 m/s) and its speed bonus ignores the global movement-buff cap. For pure horizontal travel, get height once and glide.
- **Beam while flying.** Flight and Glide do not interrupt Focusing Beam in either direction. Beaming while drifting backwards out of a fight is free damage most Echos never take.
- **Beam interrupt refund**: if a stun lands during the 0.40 s cast, the cooldown never starts. Losing a beam to Accretion or Shield Bash isn't always a loss.
- **Sticky-cancel the primary**: Sticky Bombs cut Tri-Shot's recovery animation, so "one volley then E" costs nothing in tempo and adds 51 damage to every combo.
- **Stuck bombs are immune to everything in-flight defences do**: a sticky that lands before Defense Matrix comes up still detonates through it.
- **Immortality Field** dies to one sticky volley plus a Tri-Shot; **Mei's Ice Wall** takes 200 from a volley, so sticks + beam cut through a segment fast.
- **Overhealth is a threshold, not just HP**: learn which abilities create it (Adaptive Shield, Commanding Shout, Rally, Lifeweaver's Tree) because each one cancels your 2.33× on a target you'd already won.
- **Duplicate i-frames**: 1.3 s of invulnerability on cast and 1 s on revert. Duplicate *into* a Deadeye, a Blade, a Self-Destruct or a hook to phase out of it: and then revert timed so the 1 s of phasing covers your re-entry.
- **Duplicate locks the target's hero swap for 20 s.** Copying the enemy tank freezes their counter-swap for the whole next fight, which is sometimes worth more than the copy itself.
- **Audio**: Flight, Sticky Bombs and Duplicate all have loud, distinct cues. Enemies who hear stickies usually pre-move: throw the first volley at a wall near a distracted target, then the real one at their reposition.

### Ult usage

**Cost 1850**: the same as Ball's Minefield, cheap by 2026 standards, and with Partial Scan effectively **1295**. Farm it off squishies: tank damage yields 40% less. Sticky spam into chokes during the pre-fight is the most efficient charge source in the kit because it damages several bodies per cast.

**While duplicated you generate 5.5× charge from all sources, damage and healing alike.** That reframes the whole ability: a copy is a machine for producing a second ultimate, and you should pick the target whose ult you can finish inside 15 seconds. Divide the target's ult cost by 5.5 for the damage-equivalent you must produce: **Tracer's Pulse Bomb (1375) ≈ 250**, **Widowmaker (1400) ≈ 255**, **D.Va's Self-Destruct (1700) ≈ 309**, **Hanzo (1700) ≈ 309**, **Cassidy (1800) ≈ 327**, **Ball's Minefield (1850) ≈ 336**, **Mei (1925) ≈ 350**. Those are one good sticky-equivalent's worth of output: genuinely reachable inside the window. At the other end, Illari (2975), Mizuki (3100), Sombra's EMP (~3100 since 6 Oct 2026), Juno (2900) and Lúcio (2900) demand 530–565 and usually won't land. High-throughput supports beat their price tags anyway: Moira (2700) heals and damages simultaneously, which is why she is consistently rated one of the best copies in the game despite the cost.

**Best tank copies in the current 15-tank roster,** governed entirely by the 350 HP cap: pick tanks whose survivability lives *outside* their health pool. **Zarya** is the best: both bubbles are 225-HP overhealth layered on top of your 350, and Graviton (2500) is the ult you most want on a body the enemy must kill. **D.Va**. Matrix, Boosters and Missiles all work identically at 350 HP, and Self-Destruct is the cheapest tank ult at 1700. **Sigma**. Kinetic Grasp plus barrier is HP-independent mitigation, and Accretion denies ults. **D.Mon**: her 650-HP Power Barrier is a separate pool the cap doesn't touch. **Wrecking Ball**. Adaptive Shield overhealth stacks on top, Minefield is 1850. **Domina**. Barrier Array's 6,075 HP of panels is entirely external. **Winston** is a special case: Primal Rage sets max health to 700 and fully restores, overriding the cap outright: but you must land the leap on multiple targets to reach 2375 in time. **Avoid**: Roadhog (750 HP is 100% wasted; Take a Breather heals 400 into a 350 pool), Mauga (2700 ult, all value is bulk), Junker Queen (2700, HP-based brawl), Reinhardt (a melee tank at 350 is a free kill), Hazard and Doomfist (kits that require diving while durable).

**Ally Duplicate** (enabled 14 Apr 2026) is underused. It cannot be blocked by enemy barriers, cannot be dodged, and gives you a second copy of a resource your team already has: a second Ana for a double-Nade window, a second Zarya bubble set, or an emergency second support when one dies. The cost is that your ally is locked out of swapping for 20 s.

**When to hold**: if the enemy has a Sleep Dart, an EMP or a Suzu up and you would be copying into it, or if your team can't push with you: a copy in a 1v5 is just a 15-second death animation. **How to lose its value**: dying during the 0.34 + 0.9 s cast (the invulnerability starts *after* the initial cast), falling off the map (instant elimination, no revert), or Nano-boosting yourself first (Duplicate ends Nano). **How to bait it out of an enemy Echo**: force her Flight with a hitscan angle: an Echo without Flight will usually Duplicate as a second life rather than die, which converts her ult into nothing.

### Learning path

**Drill first, in order:** (1) the flight-boost cancel until it's automatic on every spawn exit: it is the highest-leverage mechanical habit on the hero; (2) threshold reading, i.e. calling "half" on a target before you press beam, in a custom game against bots with varied HP; (3) the full combo at tempo, Tri-Shot → sticky-cancel → beam, against a moving target at 12–15 m.

**Three measurable benchmarks:** (a) **Flight uptime**: you should be cancelling and regaining Flight at least twice per minute of fight time, not once per fight; check the replay for how often you're sitting on a full 6 s cooldown; (b) **beam efficiency**: at least 70% of your Focusing Beam casts should begin with the target already below half; if you're regularly opening at 75 DPS you're reading thresholds wrong; (c) **Duplicates per 10 minutes ≥ 2 with zero of them lost to death-before-cast**, and at least one enemy ultimate fired per copy.

**The common plateau** is the poke trap: a comfortable Echo who sits at altitude doing 8,000 damage and getting 3 kills. Counterwatch has her at **15.9 kills and 7,684 damage per 10 minutes against a damage-role average of 16.3 and 8,131**: she is slightly *below* average on both, which tells you the hero does not win through output. She wins through the single-target execute at an angle nobody covered. If your damage is high and your kills are low, you are in the plateau: stop shooting and start sneaking.

## Emre

Sub-role: **Specialist** (Damage). Archetype: hybrid poke/brawl "run-and-gun": a mid-range hitscan burst rifle backed by a close-range lifesteal sidearm, built to flex between angles rather than commit to one range band the way Widowmaker or Reaper do. Effective range band: 0–25m at full damage, falling off through 40m (hipfire) or 50m (ADS), with real teeth up to point-blank thanks to Siphon Blaster.

Current standing: **D tier, 48.0% win rate** across 86,681 community-tracked matches (Counterwatch, all ranks, updated Oct 1 2026). Kajor's analysis says Emre sits only "ever so slightly behind Sojourn" in pick rate, but does not establish a general pro-meta standing.

### Kit — exact numbers

| Component | Values |
|---|---|
| **Synthetic Burst Rifle** (hipfire) | 3-round burst, hitscan. 22 dmg/shot (66/burst) close, falls to 6.67/shot (20/burst) beyond 25–40m falloff. Headshot x2. Rate of fire 2.08 volleys/s (699 shots/s cyclic within a burst). Ammo 36 (12 bursts), reload 1.8s. Spread 0.45° max, reached after 2 shots — the 3rd shot of a burst is always at max spread. DPS: 137.5 while firing, 104.76 accounting for reload. |
| **Synthetic Burst Rifle (ADS/Take Aim)** | Identical damage values; falloff extends to 35–50m, spread drops to ~0 (all 3 shots land tight). Cast 0.192s to scope in. **Does not slow movement speed** — unique among OW2 ADS weapons. |
| **Siphon Blaster** (E) | 11s cooldown. Temporarily swaps to an explosive lifesteal sidearm for 5s. 10 direct / 15→5 AoE (0.5–2.3m radius) per shot, no headshots. Heals 60% of damage dealt (post May 12 2026 nerf from 80%; **not reduced by the global −30%/−15% anti-heal passive**). Fire rate 4.8 shots/s; each shot builds 10% heat, so 10 shots overheats and force-ends the ability early. Heat dissipates 20–35%/s after a 0.25s delay. Grants +35% move speed and higher jump (12.5 m/s) while active — capped at +75% total with other speed-cap effects. Cast 0.24+0.4s. Cooldown starts on exit, so ending it early (overheat, or manual cancel) does not save cooldown time. Can only lifesteal from players and Ashe's B.O.B — not turrets/deployables (confirmed by KarQ's mythbusting video). |
| **Cyber Frag** (Shift) | 9s cooldown per charge (10s before 6 Oct 2026), 2 charges. Arcing grenade, explodes 0.6s after first bounce (or wall collision). 110 dmg direct falling to 55 at edge of 1.5–4m radius (post-patch; was 1.25–2m before 13 Feb, tightened again 12 May 2026 from 2m to 1.5m minimum-damage radius). No headshot. Self-damage possible; provides a Bastion-style knockback jump (12.3 m/s self-knockback, or 6 m/s if combined with Siphon Blaster movement). Projectile speed 35 m/s — must be led/banked, not hitscan. |
| **Override Protocol** (Ultimate) | Cost 2750 (raised 10% on 16 Jun 2026 patch — was previously cheaper). Cast grants −40% damage taken during the cast window, then 8.8s of free flight with a weapon swap: primary = light rounds (spammable, 45 direct / 30→9 AoE, 100 m/s, 1–2.3m radius), secondary = heavy rounds (175 direct / 140→70 AoE, 70 m/s, 2–6m radius, 2.5s internal cooldown between heavy shots — you can fire 3 light rounds during that window). No headshots on either round. Self-damage on heavy rounds only. Movement speed 8 m/s with flight (not disabled by knockback the way ground movement is; −50% knockback resistance while flying). Instantly reloads your rifle on exit. |
| **Passive: Specialist reload** | Eliminations grant 1.5x (−33% time) reload speed for 3s, refreshed on further kills. Shared with all Specialists. |
| **Passive: Altered Vitals** | Out-of-combat regen triggers after 4s (reduced from 4.5s on 10 Mar 2026) and instantly restores 30 HP on activation, before the normal regen tick. Grants no ult charge. |
| **Global**: −30% healing received on damaged non-tanks / −15% on tanks (global passive on every hero, not Emre-specific). | |

Non-obvious mechanical rules: the rifle is plain hitscan with no "ignores" icons on the wiki, so Defense Matrix and Kinetic Grasp eat it and Deflect reflects it. Siphon Blaster, Cyber Frag and both Override Protocol rounds are only **partially** blocked/negated by those tools (their projectile/AoE components interact differently than pure hitscan); Defense Matrix eats Cyber Frag and both Override Protocol round types. Heavy Override rounds deal self-damage; light rounds do not. Ultimate's −40% damage reduction applies only during the cast animation, not the full 8.8s flight: you are not tanky while ulting, just briefly protected on activation.

### Perks

| Type | Option A | Option B |
|---|---|---|
| Minor | **Suppressive Security** — Override Protocol's light rounds slow enemies 30% for 1.5s. 30% pick rate (owperks.com, calculated from Aug 13 2026 data). | **Enhanced Agility** — Siphon Blaster's move-speed bonus +35%→+55% while not firing. 70% pick rate — the community-favorite by a 2:1 margin. |
| Major | **Heat Sink** — direct Siphon Blaster hits refund 60% of the heat they generated and add 0.1s to the ability's duration. 83% pick rate, decisively the stronger option. | **Cyber Adhesion** — Cyber Frag sticks on contact and deals up to 150 total damage (40 bonus on top of base) to the stuck target. 17% pick rate. |

Decision rule: **Enhanced Agility over Suppressive Security** by default. Kajor's analysis states plainly it lets you "come out of spawn faster, rotate faster, and make quicker escapes," while the 30% ult-slow is "not that difficult already" to land kills with unassisted. Flip to Suppressive Security only when your team plans to chain crowd control off your ult (Zarya bubble baiting into your ult, or you're the primary pick-securer and need the slow to stop a low-HP target's escape): situational, not a default.

For the major perk, **Heat Sink is close to mandatory** at high level: it lets you duel tanks indefinitely (their damage output is comparatively low, so trading heat back on every direct hit keeps Siphon Blaster's clock effectively running forever against big hitboxes), and every serious Emre player interviewed in the Kajor breakdown uses it because it removes the "running out of heat while being jumped" failure state entirely: you just need to keep landing shots. Take Cyber Adhesion only against squishy dive comps where you rarely need Siphon Blaster's extended uptime and want guaranteed burst on a flanker who is already committed to you; it turns your nade into a reliable pick tool but sacrifices your primary survival cooldown's ceiling.

### Damage breakpoints

- **175 HP** (squishy floor, e.g. Tracer, Kiriko): one full hipfire burst at close range (66 dmg) plus roughly half of a second burst, or one Cyber Frag direct (110) + a single rifle shot (22) finishes almost any 175 target.
- **200 HP**: one full burst (66) is a third of the kill; two full bursts (132) plus one more shot closes it, or a Cyber Frag (110) + one burst (66) = 176, needing one more shot.
- **225 HP**: two full bursts (132) is not lethal; Cyber Frag (110) + one full burst (66) = 176, still short: add roughly 2 more shots (44.4 avg) to finish. In practice: nade + burst + partial second burst.
- **250 HP**: per the wiki's own strategy note, **"landing two full bursts as headshots will kill 250 hp targets"**: that's 2 × 132 (66 × 2, headshot doubling each shot) = 264, comfortably lethal in two full 3-shot bursts if every shot crits. Without headshots, two full bursts (132) leave 118 remaining; a Cyber Frag direct (110) nearly finishes from there.
- **Anti-heal math**: because damaging a non-tank drops their incoming healing by 30% globally, a burst that doesn't kill still meaningfully cripples the target's sustain window: factor this into trading against a pocketed target rather than disengaging after a non-lethal poke.
- **Tanks**: rifle DPS (137.5 sustained) plus Siphon Blaster's rate (4.8 × 10 direct = 48/s at max fire, higher with lifesteal sustain) puts real pressure on big hitboxes. Kajor's video specifically credits Emre's raw damage output for shredding D.Va and pressuring Zarya's shield uptime faster than a comparable Symmetra beam, since Symmetra's beam is short-range with ramp-up while Emre's rifle is instant hitscan. Remember tank damage gives 40% less ult/perk charge, so don't farm a shielded tank purely for economy: target squishies once the tank is softened.

### Macro playstyle

Emre sits as your team's flexible mid-range anchor: not a pure poke hero like Widowmaker who holds one sightline all fight, and not a dive flanker: he plays the space just behind/beside your tank, using ADS to threaten falloff-range picks and dropping to hipfire/Siphon Blaster the instant someone closes distance. His identity is "if you can't commit to a hard flank and can't out-duel a dedicated sharpshooter at max range, be the DPS who is deadly at every range instead."

**Hold an off-angle timed to your team's pressure, not to a fixed distance.** An off-angle only forces the enemy to respond while your team is actively pressuring them at the same moment: alone, it's just space nobody's using. The trigger to commit to one isn't a distance, a timer or a feeling, it's the moment your team starts shooting at the choke. BKAir and yeatle both flag the same low-elo mistake independently: walking with the tank and shooting from directly behind them. It's fine to open a fight from main to scout what the enemy has, but then relocate to an off-angle, any position the enemy doesn't expect and where you aren't clumped with your team, the instant your team's push begins. yeatle's flip side: following your team into the chokepoint puts you in the same crossfire and the same enemy attention as everyone else, when your actual job is to sneak to a side angle and catch whichever enemy DPS also thought no one was watching that flank. Hold within 25m so your hipfire retains full damage, and don't take the angle until Siphon Blaster and Cyber Frag are both up: without them you have no true escape once you're spotted, so the position is a Positional advantage you can't back up with a Cooldown advantage if it goes wrong. Altered Vitals (instant 30 HP after 4s out of combat) lets you disengage to a nearby corner between pokes without needing constant healer attention, the single biggest reason Emre "doesn't require that many resources to stay alive" (Kajor), so play more independently of your supports than Sojourn or Ashe would. Neither creator's read banks on extra kills: the value is walking a lane uncontested while the enemy's attention is fixed on the main clash, which pulls a defender off the point and hands your team a live Numbers advantage there even if you never fire a shot.

Won fights: push the advantage by chasing with Siphon Blaster's mobility rather than over-committing your ultimate; the lifesteal turns a won fight into a near-unkillable pursuit against anyone without an escape. Lost fights: Altered Vitals plus Siphon Blaster's speed lets you disengage cleanly: respect stagger discipline, since Emre has no hard reset (no Recall, no invuln) once both cooldowns are down.

Target priority: backline squishies first when accessible, especially anyone below half HP where a Cyber Frag secures the kill outright; against a shielded/bubbled tank, use rifle pressure to force cooldowns rather than committing your nade, since Cyber Frag's burst is your primary kill tool and shouldn't be wasted eating a Zarya bubble.

Your pick dictates teammate positioning less rigidly than Widowmaker/Ashe (no long-range demand for a wide holding angle) but more than a dive DPS: teammates should expect you to rotate between the front-line off-angle and mid-fight repositioning via Siphon Blaster jumps, so don't expect you to hold one static sightline all fight the way a sniper does.

**Won-fight discipline (yeatle): take the best available position immediately, don't idle.** The instant a fight ends in your favor, move to the strongest nearby high ground or angle even if you only hold it for a second before rotating again: every second spent not repositioning is lost damage potential, lost ult charge, and lost information relative to a player who used the down time. AFK-ing in place after a won fight (tabbing to chat, standing still) is a measurable habit to eliminate.

### Micro playstyle

Aim model: **tracking, not flicking**: the burst rifle rewards keeping crosshair placement on a moving target through all 3 shots of the burst (max spread hits on shot 3, so early-burst precision matters most). ADS removes spread almost entirely, so for distant, low-movement targets (turtled backline, stationary tank), scope in; up close, stay hipfire since ADS's narrower FOV is "cumbersome" in mid-range brawls (wiki strategy section): the tradeoff is FOV, not speed, since ADS doesn't slow you.

**Hold-fire over tap-fire (yeatle).** Holding the trigger through all three burst shots removes the human timing error of tapping too early or too late: his framing: of two equally-aimed Emres, the one holding fire will not die first, because there's no gap between bursts for the tap-timing to go wrong. Hold by default; only tap when you deliberately want to stop mid-burst (switching targets, baiting a Deflect).

**Nade-then-shoot, not shoot-then-nade (BKAir).** Treat Cyber Frag like a Soldier: 76 rocket: throw it first, then follow with rifle fire, rather than opening with bullets and using the nade as an afterthought. Leading with the nade means its damage is already landing while your burst is still tracking onto the target, which is more total burst than firing the combo in the reverse order.

**Siphon Blaster has no falloff and, ignoring headshots, out-damages the rifle (yeatle).** Most players default to it purely as an escape button, but because its 10-per-shot direct damage doesn't fall off the way the rifle does past 25–40m: it is a legitimate poke tool at mid-range distances where the rifle is already losing damage: not just a panic-button lifesteal cooldown. Rapid-fire it to dump damage fast, or pace the shots deliberately when you're being chased and want to maximize the lifesteal per shot rather than the raw DPS.

Ability sequencing: open exchanges with a Cyber Frag bank around a corner if the enemy holds an unpeekable angle: per Kajor's video this is the single highest-value nade use, since "Emre nades are best when you physically cannot get off the corner" and Emre can bank them around tight geometry other heroes' abilities can't reach. Follow with rifle bursts as the target is forced to reposition. Two direct Cyber Frags very nearly kill outright on their own (yeatle): if you ever catch someone off guard and both charges are up, double-nading is a legitimate kill combo without touching the rifle at all. Save Siphon Blaster specifically for engage/disengage windows when you need the mobility or the tank-duel that outlasts their cooldowns, but don't be afraid to fire it for poke damage in the gap outlined above.

**Nade-jumping is not optional (yeatle): "if you're not nade jumping, you might as well be on Cass."** Mobility gets you to better positioning sooner than any other input in the kit, so look for every legal opportunity to jump off a Cyber Frag's knockback toward high ground, including while moving: don't stand still to set it up mid-fight. A pistol-cancel adds extra height on top of the jump for advanced routes, but it is niche; drilling the plain nade-jump until it is reflexive is the priority. To practice the arc quickly, set ability cooldowns to zero in a custom game and repeat it for a few minutes rather than trying to learn it live.

Movement tech: Cyber Frag knockback doubles as a Bastion-style jump pad for reaching unconventional verticality (explicitly called out on the wiki), amplified further if timed with Siphon Blaster's movement buff and easier to land precisely while using the Cyber Adhesion perk (grenade sticks in place instead of bouncing away before you jump on it).

Reload discipline: burst-fire reload (1.8s) is short, and the Specialist passive makes it 1.5x faster after any elimination: hold your reload until you've secured a pick if a fight is close to over.

### What to DO

- Relocate to an off-angle the instant your team's push begins, not on a fixed distance or timer: it only forces the enemy to respond while your team is actively pressuring them.
- Bank Cyber Frags around corners against backline targets who can't otherwise be dislodged: this is the highest-value, hardest-to-outplay use of the ability.
- Take Enhanced Agility + Heat Sink as your default perk pair; deviate only for specific matchup reasons listed above.
- Use ADS at range for the spread-free burst, hipfire in brawls for FOV.
- Hold Siphon Blaster in reserve whenever you don't have to trade cooldowns: it is your only panic button.
- Target squishies and bait cooldowns before committing Cyber Frag/ultimate to a shielded tank.
- Pop Override Protocol from cover or an unseen angle, and only when the enemy is positionally committed (walking onto a point, forced to hold a choke) so they can't simply walk away from your lack of one-shot burst.

### What to AVOID

- Don't play Emre like Ashe/Widowmaker and camp one long sightline all game: his falloff (40–50m) and lack of a one-shot mean he loses straight damage races to true snipers at max range; his value is flexibility, not a superior long-range duel.
- Don't pop Override Protocol while already under fire: the cast has no hard invulnerability (only −40% damage reduction during cast, none once flying), and the wiki explicitly warns the enemy can burst you down before you get a shot off if you activate reactively instead of proactively.
- Don't waste Cyber Frag charges on a barriered/bubbled tank: it's your only burst-damage tool outside the ultimate and Siphon Blaster; hoard it for kill windows.
- Don't treat Cyber Adhesion as free value: 83% of players correctly skip it; only take it with a specific dive-matchup reason.
- Don't ult from far away expecting a guaranteed kill: since it isn't hitscan and doesn't one-shot, Kajor's video shows it's "actually pretty easy to kite" at range compared to Sojourn's Overclock, which can one-tap from 41m. Ult when the target is cornered or committed, not just because it's up.
- Don't assume Siphon Blaster lifesteal works on deployables: confirmed false by KarQ's mythbusting video (turrets do not heal you back).

### Matchups

**Damage duels you win**: Torbjörn (−11.0 counter rating against Emre per Counterwatch), Pharah (−7.7, one Pharah player names Emre as especially annoying), Junkrat (−4.2), Symmetra (−2.8, "Symmetra just isn't doing this"; Kajor says Emre can pressure tanks more consistently), Echo (−2.4, one source names Emre as a hitscan that can shoot her out of the air when he has an open line).

**Damage duels you lose**: Widowmaker (+4.4 rating in her favor, conditional on range), Soldier: 76 (+3.6, a soft counter; Kajor shows an Emre out-sustaining a Soldier with the pistol up close), Anran (+3.2, stat only), Genji (+1.1, dangerous up close until Deflect is spent), Vendetta (+1.0). Hanzo (+1.4), Bastion (+1.2) and Shion (+0.9) are Counterwatch-only edges that counters.md does not list.

**Tanks**: D.Va is the creator-named tank counter, although the matchup flips once Matrix is drained. Counterwatch has D.Va −3.7, Reinhardt −2.4, Ramattra −2.0 and Mauga −1.6 against Emre. Zarya is contested: once both bubbles are baited, Emre's two nades plus rifle burn her quickly, but she is a counter while a charge is up. Sigma is conditional: Kajor says Emre struggles to burst him through Barrier, but the matchup flips if the barrier breaks and Sigma is left in the open. Junker Queen (+2.2), Winston (+1.8) and Orisa (+1.5) are Counterwatch ratings, but counters.md calls Junker Queen overrated as a counter and says Doomfist and Hazard are not clean answers while Siphon Blaster is up.

**Supports who ruin you**: Mercy has Counterwatch's largest rating against Emre (+5.9), but no creator discusses the matchup, so treat it as stat-only. Lifeweaver is second (+5.3, also stat-only). Kiriko is not a sourced Emre answer, although Counterwatch rates her +1.5.

### Synergies

**Best tank pairing**: any tank that isolates a single target for you to burst. Zarya's bubble-bait dynamic described in Kajor's video works because your team punishes the moment her bubble drops, and D.Mon/Torbjörn show up as Emre's top-rated hero synergies on Counterwatch's best-duos data specifically because they create the space/chokepoint control your mid-range burst needs to connect safely.

**Best support pairing**: any dive-enabling healer who lets you push your off-angle without losing your Siphon Blaster window to chip damage. Lúcio speed boost gets you onto favorable angles faster and lets you disengage after a Siphon Blaster commitment; Ana nade removes enemy sustain right as your burst lands, compounding with the global anti-heal passive.

**Anti-synergy**: a heavy-shield, slow-push anchor tank (Sigma, Orisa, or Ramattra) wastes your Cyber Frag charges on the barrier and force you into long, low-value pokes better suited to a dedicated hitscan sniper. Emre wants dynamic, broken-formation fights, not grinding shield HP.

### Maps

Best: maps with tight sightlines, bankable corners, and reachable verticality for the ultimate. Esperança is explicitly called out by Kajor as a map where Emre's pistol-jump tech accesses "all the high ground," giving him "a leg up over Cass and especially Sojourn." Midtown and Gibraltar feature repeatedly in the pro-play breakdown for Emre-vs-Sojourn duels, with corners tight enough that Cyber Frag banking dominates. King's Row and Eichenwalde (Hybrid) offer the tight-corridor geometry Cyber Frag rewards.

Worst: long, flat, wide-open maps (Route 66, Junkertown's long straightaways, Circuit Royal) where Sojourn's Overclock one-shot potential and Widowmaker's true sniping simply out-range Emre's falloff-limited burst rifle. Kajor's video concludes plainly "on long flat maps, Overclock is better."

Per-mode notes: on Control, verticality-heavy maps (Ilios, Busan) let Override Protocol reach angles ground-bound hitscans can't; on Escort/Hybrid, use first-point corners to bank nades before the enemy team spreads out; on Push, exploit the map's typically longer sightlines only at the choke points near the robot, not down the open lane; on Flashpoint, the shorter, more vertical layouts (Suravasa, Aatlis) favor Emre's flexible range band over dedicated snipers.

### Tricks & tech

- **Grenade-jump stacking**: Cyber Frag's self-knockback (12.3 m/s) can chain with Siphon Blaster's mobility for extra vertical reach: easier to land precisely with Cyber Adhesion active since the grenade sticks instead of rolling away before detonation (per KarQ's mythbusting clip).
- **No-slow ADS**: unlike every other scoped DPS hero, Emre's Take Aim doesn't reduce move speed: you can peek-scope-fire-reposition without the speed penalty Ashe/Widowmaker eat.
- **Ult-then-reload**: exiting Override Protocol instantly fully reloads your rifle: factor this into ult timing when your ammo is otherwise low.
- **Heat management with Heat Sink**: direct hits refund 60% heat, so pace shots for confirmed hits against tanks rather than spraying: a tank duel with Heat Sink can genuinely run the clock out on their cooldowns rather than yours.
- **Fall-back after ulting**: per Kajor's video, always retreat to high ground at the end of Override Protocol's duration (example: falling back to the Lijiang coastline) since you don't want to burn Siphon Blaster purely to survive the ult's landing.
- **Bait the bubble, then nade**: the anti-Zarya-Vendetta line from pro VOD analysis: hold position just outside Zarya bubble range to force a wasted cycle, then push in with Cyber Frag once it's down.

### Ult usage

Charge economy: like all ults, damage to tanks generates 40% less charge: prioritize squishy damage for ult economy, not just kill potential. The wiki's balance log flags that Emre's ult charge rate was explicitly seen as too fast relative to ult impact, hence the 16 Jun 2026 10% cost increase: expect it slightly slower to charge than it felt at launch.

**Nade-jump into ult is the single highest-value ultimate tech (yeatle, BKAir, independently confirmed).** Throwing a Cyber Frag and jumping off its knockback the instant before you activate Override Protocol launches you into the air far faster and higher than the ult's own cast animation alone: both creators call this out as close to mandatory on any map with a high ceiling, since the extra verticality gives sightlines the enemy has not prepared for and makes it harder for hitscan to track you on the way up. Even when you don't have a clean angle to combo into, BKAir's habit is to throw a nade before ulting purely for the free launch, since Override Protocol's exit instantly refills Cyber Frag's charge anyway. Both creators also converge on the same firing pattern once airborne: hold both primary and secondary fire simultaneously and let the weapon auto-sequence light/heavy rounds rather than trying to manually time the heavy-round cooldown yourself.

When to hold: never activate reactively while already being shot at: the cast has only partial damage reduction (−40% during cast only) and zero once airborne; get to cover or an unseen angle first. Hold until enemies are positionally committed (forced through a choke, walking onto a point, unable to simply back off) since the lack of hitscan/one-shot means a free-standing enemy can kite you. yeatle's practical checklist for every ult press: best angle, best cover, biggest threat: then either focus that threat or deliberately avoid it, which alone raises ult value above most players' instinctive "shoot whoever's closest."

**Using the ult to swing momentum, not just to kill (yeatle).** If the enemy team is pushing and you have no clean follow-up available, ulting from a safe distance either gets picks or simply halts their push by forcing a reaction: that's still a win even at zero kills. If your own team is pushing, doubling down with Override Protocol compounds the pressure rather than waiting for a "perfect" isolated pick. The floor value of the ult (forcing enemy cooldowns, buying map control) is high enough that a slightly-early press against a committed team beats holding it for a cleaner read that never arrives.

Combo ults: pairs well with any CC/slow that keeps enemies grounded while you fly and burst (Suppressive Security minor perk self-applies a slow on light-round hits, extending your own combo potential); works as a follow-up to a teammate's engage ult (Zarya Graviton-style grouping) since your AoE rounds punish clustered targets hard. BKAir's live-game read on support ults specifically: Mercy's Valkyrie combos unusually well with any teammate's simultaneous ultimate (not just yours) because her healing/damage-boost uptime covers the vulnerable window every other ult creates: watch for it and time your own press to overlap rather than stagger.

How it loses value: popped from long range where the target can walk/dash away before your rounds connect. Kajor's direct comparison shows this is Override Protocol's biggest weakness against Sojourn's Overclock, which threatens from 41m with a hitscan one-tap. Also loses value if you fly straight over the fight without cover, letting hitscan DPS or a Widowmaker delete you mid-air before you get full value.

### Learning path

Drill first: burst-tracking accuracy on a moving target dummy: 3-shot bursts landing all headshots is the single biggest DPS multiplier (turns a 250 HP two-burst kill from theoretical into consistent). Second priority: Cyber Frag bank-shot timing around common map corners (practice range geometry, then the corners called out above on Esperança/Midtown/Gibraltar).

Three measurable benchmarks: (1) land 2+ full bursts on a moving target without missing a shot in a 1-minute drill; (2) consistently bank Cyber Frag kills around a blind corner in custom games against a bot holding an angle; (3) win a straight 1v1 duel against a Torbjörn or Symmetra bot using only rifle + Siphon Blaster (both are confirmed favorable matchups: losing consistently flags an aim or heat-management gap, not a matchup problem).

Common plateau: players stall out using Siphon Blaster purely as a DPS cooldown rather than a survival tool: burning it in every fight for the extra 48 DPS instead of holding it for the escape/chase window it's actually built for, then dying to a flank with no answer. The fix is disciplined "if I don't need it, don't press it" cooldown tracking, matching how Kajor frames it: "always play around when it is available."

## Freja

Recon Damage. Poke-first hybrid with dive-grade verticality: a projectile sniper who buys her angles with movement instead of with a scope. Effective band is roughly 15–40 m: close enough that a 125 m/s bolt leads cleanly, far enough that hitscan has to work for the trade. Current standing in Counterwatch data, refreshed 1 Oct 2026: **48.3% win rate over 88,962 tracked 5v5 matches, 7% pick, Tier D**, peaking at 49.3% in Diamond and dipping to 47.6% in GM+. She no longer two-shots a 225 HP target with two body bolts.

### Kit — exact numbers

| Thing | Numbers | Rules that actually matter |
|---|---|---|
| **Recon** (sub-role passive) | Damaging an enemy below half HP reveals them, **3.5 s** | Timer restarts on every damage instance while they stay below half. Your chip damage gives you vision; ping or call it for the team. |
| **Bounty Hunting** (hero passive) | Every **3 final blows → 33% ult charge**, paid over 1.9 s | Persists through death. Counts ult final blows. Does **not** count self-damage kills from Take Aim/Bola, or B.O.B. (deployable). One refund can be banked if your ult is already up; a second is lost. |
| **Revdraw Crossbow** (primary) | **28** dmg, **×2 headshot (56)**, 5.5 shots/s (154 DPS), 15 ammo, 1.6 s reload, 125 m/s, 0.175 m projectile radius, max spread 1.5° horizontal-only reached at shot 12 | No damage falloff listed. Fireable while Take Aim is reloading. Ordinary projectile: eaten whole by Defense Matrix, Kinetic Grasp, Deflect, Javelin Spin. |
| **Take Aim** (secondary) | Direct **35** (×2 head = 70), explosion **75 → 30** over 0.6–2.5 m, self 40 → 13.3. 1 ammo, 1.5 s reload. Scope-in 0.192 s, 0.4 s recovery after the shot, 0.112 s to un-scope dry. Slow lasts 1 s (−80% ground / −85% air, −35% after), **−90% gravity**, 0.8 s fuse, 125 m/s, no spread | Sticks to enemies, terrain **and barriers**. Direct impact can crit; the explosion cannot. Quick Dash refreshes it instantly; Updraft *interrupts* it. 0.4 s lockout after release before you can re-scope. A stuck bolt is removed by **Phased** (Wraith, Fade, translocate). Wiki flags it *partially* blocked by DM/Deflect/Javelin/Amp Matrix — the in-flight projectile is eaten, an already-stuck bolt is not. |
| **Quick Dash** | **4.5 s, 2 charges**, no cast, 20 m/s with directional input / 10.2 m/s straight up with none, **−50% knockback received** | Evasive (passes through enemies). Does **not** interrupt Take Aim — this is the whole hero. No input = vertical vault. |
| **Updraft** | **10 s**, 17 m/s, up to **8.4 m** of height, no cast | Cancels Take Aim on activation. Loud. Cancel its momentum with a dash to avoid cresting into a sightline. |
| **Bola Shot** (ult) | **1750** charge. Direct 25, DoT 75 over 1.4 s, explosion **100 → 60** (2–5.5 m), self 50–30. **200 total to the stuck target, up to 175 to everyone else.** Cast 0.64 + 0.4 s, 70 m/s, 0.77 m projectile radius, 5 m pull at 20 m/s | Direct hit **hinders** (movement abilities locked) and slows −85%; pulled targets −70%, area −45%. No headshots. **Instantly reloads both weapons** — including a spent Take Aim. You are slowed 90% for the last 0.5 s of cast and cannot use abilities during it. |

### Perks

**Minor: Relentless Barrage (77% pick):** direct Take Aim hits refund **5** auto bolts (was 8 before 8 Sept). **Momentum Boost (23%):** Quick Dash distance +20% → 23.3 m/s horizontal, 12.3 m/s vertical.

The 77/23 split is current community data. Barrage still gives an infinite loop, bolt, five crossbow shots, bolt, but the nerf capped that loop at exactly 5 shots per landed direct, and the loop only pays against bodies big enough to hit reliably, i.e. tanks, which return **40% less ult and perk progress**. Momentum Boost is unconditional: +3.3 m/s on *both* dash charges is more escape range, more reachable roofs, and a wider dash-peek. Take Barrage only when the enemy tank is Roadhog/Mauga/Winston/Wrecking Ball and you expect a sustained poke lane; take Momentum Boost into dive, on flat maps (Flashpoint, Push), and any time your dashes are being spent as escapes.

*(Note: yeatle's "Ultimate Freja Guide" and Nicky's video both reference an older perk set, Frostbolts/Tracking Instinct as the minor pair and Ready to Hunt as a major option, that predates the current Relentless Barrage/Momentum Boost + Aerial Recovery/Rising Winds structure. Per sourcing policy those retired perk names are not carried into this chapter; their *technique* content, positioning, dash sequencing, angle selection, is used below where it doesn't depend on the old kit.)

**Major: Aerial Recovery (72%):** 30 HP/s from Updraft until you land. **Rising Winds (28%):** Updraft gains a second charge; since 12 May 2026 it **no longer costs height**.

Aerial Recovery is correct by default: a well-hovered Updraft keeps you airborne 3–5 s, which is 90–150 HP on a 225 pool with no other self-sustain, and it converts chip into free resets against poke. Rising Winds is the dive/verticality answer and its 28% share pairs a second escape with a second angle: a second Updraft is a second escape *and* a second angle on maps with two distinct roof lanes (Gibraltar, Shambali, Rialto). Rule: hitscan mirror or long poke → Aerial Recovery. Winston/D.Va/Genji/Tracer on the enemy team, or a map where you rotate between two high grounds → Rising Winds.

### Damage breakpoints

One full Take Aim on a body = **110** (35 + 75 centered). One with a headshot direct = **145**.

- **225 HP** (Sojourn, Widowmaker, Sombra, Pharah, Echo, Mercy, Kiriko, Lúcio, Moira, Juno, Wuyang, Jetpack Cat, the mirror): two body bolts = **220. Leaves 5 HP.** This is the nerf. You need one crossbow tick (248), or one headshot direct (255).
- **250 HP** (Cassidy, Ashe, Soldier, Genji, Hanzo, Ana, Baptiste, Zenyatta, Mizuki, Illari, Venture, Anran, Sierra, Shion, Emre, Lifeweaver): two bolts + **two** crossbows = 276. Two bolts + one crossbow is 248 and leaves them alive. One headshot direct fixes it in one input (255).
- **175 HP Tracer:** one bolt (110) + three crossbows (194). Two crossbows leaves 9.
- **Crossbow-only, post-nerf:** 8 body shots = 224: one short of 225. 4 headshots = 224: also one short. At 30 damage both of those killed. Count to **nine body / five head** on a 225, nine body on a 250 (252); five headshots deal 280.
- **Global −30% anti-heal** doesn't change your arithmetic, it changes the clock: a 225 target left at 5 HP by a double-bolt now needs ~1.4× the healing time to get back over your breakpoint, which is exactly the window your crossbow spam or a teammate's follow-up closes. Land the bolts, then keep tapping: do not disengage on a "failed" combo.
- **Tanks** (5v5 HP): a full 15-round magazine is **420** to unarmored health. Roadhog (750) is two magazines; Junker Queen/Doomfist (525) is one magazine plus five. Armor subtracts 7 per damage instance: a crossbow bolt becomes **21**, and because Take Aim's impact and its 0.8 s-delayed explosion land as separate instances, a direct bolt into armor is roughly 28 + 68 = **96** rather than 110. A Relentless Barrage cycle (bolt + 5 crossbows) is **250** into a soft body, ~**201** into armor.

### Macro playstyle

Freja is the lone-wolf angle in a poke formation: Counterwatch lists Poke as her best fit, and Kajor describes a three-pronged setup: tank down main, dive DPS wide, Freja alone on a vertical angle within line-of-sight of one support but not inside the clump. Her whole macro thesis is that she can take *both* the Cassidy angle and the Genji angle on the same map, so pick the angle from enemy positions, not from habit: list where the enemy hitscan and the enemy dive are before the fight starts, then commit.

Nicky's three-rule framework is the cleanest summary of the above and worth internalizing as a checklist: **(1) fly high and stay alive**: use Updraft to float into angles the enemy team is not physically looking at (they are watching your tank at ground level; height alone breaks their tracking reps even when you're technically inside their FOV), and abuse cover the way a ground hitscan would. **(2) play the dash for cooldowns, not kills**: every landed bolt that doesn't secure a pick is still forcing the enemy to disengage or burn a resource, and that pressure compounds into the pick a fight or two later. **(3) a greedy tank is a free punish**. Freja's burst is high enough that any tank stepping even slightly out of position (before their shield/block/bubble is up again) eats a combo that a slower hero could not land in time.

**Time your Updraft angle to your team's commitment, not to a clock.** An off-angle only forces the enemy to split attention while your team is actively pressuring them on the ground: taken before that, it's just a body floating alone for the enemy to answer for free. The trigger to commit isn't a distance or a feeling, it's the moment your team starts shooting. Nicky times his engagement to a teammate's commitment, on the logic that the enemy's attention is provably on the ground threat at that exact moment, which is when a vertical angle is most invisible: a Positional advantage you only get to cash in because your team is simultaneously forcing a Numbers-advantage split. The same discipline applies in reverse when your team is not ready: "sometimes doing nothing is better" than floating in for a marginal poke, since a whiffed Updraft with both dashes down is a guaranteed death to any coordinated punish.

Cooldown economy is the golden rule from Kajor's pro breakdown: **first dash for damage, second dash for escape.** Two charges on a 4.5 s cooldown means the third bolt in a chain is almost always paid for with your life insurance. Break the rule only when you're unscouted or so far out that nothing can reach you.

Ult economy is her structural edge. 1750 charge plus Bounty Hunting's 33% per three final blows means Kajor observed **5–6 Bolas in a ten-minute game where most DPS get 3–4**: only Tracer matches her. That means Bola is a resource you spend to *start* fights, not to save them. Farm it on squishies: tanks pay 40% less, so a Roadhog you're chipping for 3,000 damage yields less charge than 1,750 into backline bodies, and tank final blows into a three-stack are often not available anyway.

First fight: take height before the doors open (Updraft into a spawn-door sightline is 15–20% free charge on several maps), then fall back to a repeatable angle. Won fights: don't chase: re-hover and hold the re-entry choke; your reveal is what stops the enemy regroup from being invisible. Lost fights: your dash pair gives you a strong disengage, so preserve it for a lost fight. Stagger discipline matters more than for most DPS because Bounty Hunting's progress survives death but your angle does not: rejoin with your team so the first Bola lands into a set fight.

### Micro playstyle

The base combo is **hold Take Aim → fire → dash → fire**, one held input plus two taps. Holding scope through the dash re-applies the 1 s slow and the −90% gravity, which lets you hang in the air and aim. Dash *without* directional input to vault straight up: many small ledges are reachable without spending Updraft at all.

**Play the hero like a "Far Echo," not a duelist (yeatle).** Keep range, control the sides of the map, and treat a fair grounded 1v1 as a last resort rather than your win condition: her strength is peek-a-boo, not a stand-and-trade fight. Shoot and hide until the skill shot lands, then clean up rather than committing to a prolonged exchange.

Movement tech, in order of value:

1. **Scope-cancel momentum stacking.** Tap Take Aim in the first ~0.3 s of a jump, dash, or Updraft animation and the height gained increases substantially; it chains (jump → dash → scope → dash → scope). Late taps do nothing.
2. **Never let the 1 s slow expire.** Letting it run out puts scope on an internal lockout and you drop. Pulse it, scope, unscope, scope, to hold altitude for 4–5 s.
3. **S-key dashing.** Backward movement is slower in Overwatch, so dashing with the S key (or stick pulled back) produces far less crosshair displacement than W or strafe dashes. Use it whenever you want three tight bolts rather than an evasive pattern.
4. **Corner Updrafts.** Updraft is loud and telegraphed. Drift behind a wall, Updraft there, hover, then crest. It reduces the warning before you crest and you arrive already looking at a player whose crosshair is at head height on the ground.
5. **Dash-peek.** At close range, spend the dash purely as a Tracer-style reposition after a quick-scope: scope, fire, dash sideways, crossbow, repeat. Standing still in scope at 20% move speed in front of a Cassidy is death.
6. **Bunny-hop the dash landing (yeatle).** Hold the jump input as you land out of a Quick Dash and you preserve horizontal momentum into the next input instead of losing it to ground friction: small individually, but it stacks across a fight and is the difference between reaching cover a half-second sooner or eating the finishing shot.

Aim: this is projectile leading at 125 m/s plus a 0.8 s fuse, so you are predicting *two* things: where they'll be at impact and whether they can leave the 2.5 m blast before it goes off. Deliberately aimed bolts beat flicked ones at every rank; the explosion punishes a missed lead anyway, and it forces a predictable strafe you can pre-aim the next bolt into. Learn strafe animations individually (Baptiste's jump arc, Juno's glide, Lúcio's wall-ride rise, Sojourn's diagonal slide). Against Tracer specifically, yeatle's rule is to hipfire rather than committing scope: a hit doesn't come close to a kill on her low HP pool at range, so the goal of the exchange is to force her Recall, not to land the bolt: and a vertical dash-hop mid-chase is enough to break her tracking and buy the flick. Reload discipline: 15 rounds, 1.6 s: top off in cover during Take Aim's reload, never mid-hover.

### What to DO

- Time your Updraft entry to your team's engagement, not a timer or feeling: pop it the instant your tank or diver commits, since that's the moment the enemy's attention is provably on the ground and your vertical angle is most invisible.
- Open every duel with verticality. Peeking flat is throwing: the enemy has thousands of reps tracking horizontally and very few tracking a target that appears 6 m above eye level.
- Bolt the floor at their feet when you can't get the body: splash still damages, still applies your reveal if they're under half, and dictates their next strafe.
- Shoot Reinhardt's and Brigitte's shields when they're walking toward you: the bolt sticks to the barrier, and if it drops (Fire Strike, Whip Shot) the explosion lands on them.
- Solo-Bola. It's a 200-damage single-target ult you get 5–6 times a game: using it on one walking support is correct, not greedy. Bola also instantly reloads Take Aim, so ult → immediate bolt is a real combo.
- Use Bola on the immobile and the committed: a bubble-less Winston, a post-slam Wrecking Ball (pair it with a teammate hinder, Cassidy's nade or Mizuki's chain), a burrowing Venture at the emergence point, a Doomfist or Hazard already blocking.
- Bait first, commit second. One bolt makes Genji deflect, Reaper wraith, Moira fade, Kiriko TP/Suzu, Zenyatta pop Trans. Spend one bolt, watch the cooldown burn, then dump everything.
- Ping revealed targets. Recon's 3.5 s reveal is only yours visually, so a ping shares the callout.
- **Use vision to pre-shape the fight, not just to shoot (Nicky).** With a reveal or a wallhack view of the enemy's low-health targets, you already know roughly where their supports are routing to protect them: swing to the side that creates a "hallway": a narrow gap between two pieces of cover that forces the enemy to funnel single-file. A bolt lined up on a hallway threatens two targets at once instead of one.
- **Take height before the door opens.** Nicky's round-start habit: the instant Updraft is off cooldown at the start of a fight, go straight to the highest reachable point on the map, even if it means giving up ground-level poke for a few seconds: most teams are looking down at the tank, not up, so the opening angle is nearly always free damage.

### What to AVOID

- Dumping both dashes into a tank's active mitigation (Roadhog's Take a Breather, Ramattra/Doomfist/Hazard block, Orisa Fortify, Zarya bubble, Sigma shield, DM). It feels productive, it isn't, and it charges nothing but Zarya.
- The popular "Freja is a tank-spam hero" framing. Tank damage pays 40% less ult and perk progress, and the Barrage loop exists to *punish over-extension*, not to farm. When Updraft is up, that window belongs to a squishy.
- Hovering without lateral cover in a hitscan matchup. You're a 225 HP kite. Updraft near a wall you can drop behind.
- Letting Take Aim's slow run to expiry mid-air, or Updrafting straight up into an open skybox: cancel the crest with a dash if you'd otherwise peak in a sightline.
- Assuming the old two-tap. Two body bolts on a 225 leaves 5 HP; commit the follow-up crossbow before you rotate off.
- Casting Bola in the open. 1.04 s of cast with a 90% self-slow at the end and no abilities available is a free kill for anything watching you.

### Matchups

**You beat:** Pharah and Echo: both are 225 HP; meet them in the air and get close so your lead shortens. Junkrat and Bastion (large, ground-bound targets). Hanzo from an Updraft angle. Widowmaker is conditional: the angle helps, but counters.md calls her a counter on flat sniper maps. Sojourn once her rail is spent. Brigitte and Zenyatta among supports, both of whom you outrange and neither of whom can contest height.

**You lose to:** Sombra (a support since 6 Oct 2026) is a major answer: Freja has no CC, and Translocator can escape the bolt fuse; Kajor says Sombra disappears from pro lobbies when Freja is banned (provisional: pre-rework source). Ashe and Cassidy: hitscan that can punish your slowed scope; peek Ashe as if she always lands the head-body, i.e. only at full HP and only once per cooldown cycle. Tracer and Genji on flat maps where verticality doesn't exist. Emre is conditional: Asydix says Freja counters him during Override Protocol, but otherwise lists him among her hitscan threats.

**Tanks:** D.Va is her hardest tank matchup. Defense Matrix eats your bolts outright and Boosters close 20 m before your dash can pay for itself; hold your distance the way you would against a Roadhog hook. Winston alone is favourable, since you break Barrier Projector fast; save Updraft against a Winston-led dive. Roadhog and Mauga are the Barrage farm, but don't peek Mauga into Cardiac Overdrive, and don't feed bolts into Roadhog's Trash Compactor (10s, lasts 2s): it absorbs projectiles in front of him and fires back a 75-200 explosive. Zarya punishes undisciplined bolts; track her bubbles and burst in the gap. Ramattra's reworked Vortex catching you mid-air is dangerous: hold a dash for it. Orisa, Sigma, Reinhardt and Wrecking Ball are all shield/matrix walls for your bolt; shoot them only as filler.

**Supports who ruin you:** Illari is Counterwatch's largest stat-only counter rating (+9.5); no creator in the corpus names her as a Freja counter; the stat case is a pylon that out-sustains your chip plus a hitscan that contests your hover. Juno can regenerate through a double-bolt when Glide Boost triggers her passive regen, which is why "I hit both and she lived" happens. Kiriko's Suzu cleanses the stick and the Bola; spend one bolt to bait it. Mercy self-heals through the 5 HP gap. Ana's sniper perk shreds a 225 pool: check the scoreboard for it. Moira fades out of everything, including the ult.

### Synergies

Best tank is anything that forces the enemy to hold still where your 0.8 s fuse doesn't matter and your angle is protected. Current Counterwatch duos are **Torbjörn (54.0%)**, **Symmetra (53.2%)**, **Zenyatta (52.9%)** and **D.Mon (52.5%)**. Zenyatta is also the mechanical fit: Discord lifts two body bolts from 220 to 286, closing the 225 breakpoint the September nerf opened. Winston/Doomfist dives that commit the enemy backline into an open room are the cleanest Bola setups. Mizuki's chain and Cassidy's nade are the hinder setups that make Bola land on mobile targets. Hard anti-synergy: a second air-dependent hero (Pharah, Echo) who shares your skybox and your hitscan counter-pick, and any comp that wants you inside the 5-man clump. Freja on the tank's shoulder generates no angle and no reveal.

### Maps

Current Counterwatch map leaders are **Numbani 50.5%, Oasis 50.0%, Ilios 49.9%, Route 66 49.9%, Watchpoint: Gibraltar 49.8%.** Worst: **Runasapi 46.3%, Neon Junction 46.7%, Rialto 46.9%.** By mode: Escort 48.7%, Control 48.6%, Flashpoint 48.2%, Hybrid 48.0%, Push 47.6%.

- **Ilios (Control).** Ruins: the ledge above the point is standable without cooldowns: combo from there and you're outside the HUD's natural scan zone. Lighthouse: skip the obvious open high ground everyone contests; hold the side building and dash up one level to peek faster, breaking the barriers for line-of-sight. Well: three stacked roof levels: escalate one tier each time they adapt, and the top tier sees their high ground, their choke and their spawn exit.
- **Shambali / Rialto / Junkertown (Escort).** All three have roofs you can hold indefinitely with scope-pulsing while both dashes recharge (4.5 s each: count them). On Junkertown you can perch on the structure past the first choke with one dash and hold Bola for the door. Rialto's rooftops are the standard Widowmaker answer: arrive from above and she never gets the flat duel she wants.
- **Circuit Royal (Escort).** On defense, hover-peek instead of body-peeking the long lane: showing 30% of your model to an Ashe is the difference between a trade and a death.
- **King's Row / Midtown / Eichenwalde / Paraíso (Hybrid).** Chokes are your best splash real estate. King's Row's first choke funnels bodies into 2.5 m blast radii. Midtown: the spawn-exit peek is free ult charge at round start. Paraíso: the tree-side high ground is quiet to reach and you can shoot through foliage gaps, which most players don't check.
- **Push / Flashpoint.** Neon Junction and Runasapi are her floor for the same reason: flat, tight, and full of forced frontal contests where 225 HP and a 1 s scope slow are liabilities. On New Junk City, the value comes from unreachable perimeter positions where the golden rule can be ignored: you can spend both dashes on damage because nothing can punish you.

### Tricks & tech

- Take Aim's −90% gravity means jumping *into* scope reaches heights a plain jump cannot; chain it with the non-directional dash to climb without Updraft.
- Bola reloads a spent Take Aim instantly: ult → bolt is faster than ult → wait 1.5 s.
- The bolt sticks to barriers; a Reinhardt walking forward carries his own explosion with him when the shield drops.
- Doomfist and Hazard: land the bolt on the tail end of their block and the 0.8 s fuse detonates after block expires.
- Mei's Cryo-Freeze is a fixed timer: stick the block late so she exits into the detonation.
- The bolt's impact VFX and audio panic players into cooldowns. Genji deflects on the first stick almost every time; spend one bolt, then commit.
- A stuck bolt is stripped by Phased. Sombra, Reaper and Moira genuinely escape the damage, so don't count it as dealt.
- Hunt invisible Sombras with crossbow taps rather than Take Aim or Bola, since taps don't lock you out of the weapon.
- Mizuki: hit him once in dash form, then pre-fire bolts onto his Katashiro doll: panicked Mizukis teleport back into your explosions.
- Counting dashes aloud (4.5 s each) is how roof-holders know when they're allowed to take the next peek.

### Ult usage

1750 charge, ~1 damage per point, −40% off tanks: so roughly 1,750 damage into squishies or ~2,900 into a tank buys one Bola, and three final blows shortcut 33% of it. Hold Bola for one of four setups: a support who has just walked up to save their tank (the catch-22 Kajor identifies: they walk and eat Bola, or they don't and their tank dies); a mobility hero whose escape you've already baited; an immobile target (Ana, Widowmaker, Bastion, Torbjörn) at a range where the 70 m/s projectile still arrives; or a flank where you appear from an angle they haven't scanned. It loses value against Suzu, Fade, Wraith, translocate, Lifeweaver Grip, Defense Matrix, Sigma's kit, and any reasonable spread: the pull only reaches 5 m. Bait it out of relevance by forcing Suzu/Grip with a single bolt first. Because you get it back so fast, a Bola spent on one confirmed pick beats a Bola held for a team-wipe that never materialises.

### Learning path

Drill in order: (1) hold-scope shoot-dash-shoot until it's one motion, against a moving bot, not a static one; (2) scope-cancel height stacking: jump, dash, Updraft, all with the early tap; (3) hover maintenance without letting the slow expire; (4) strafe-read reps in a Pharah-only or Vaxta-style custom, since Freja's misses generate nearly zero value.

Benchmarks: **hold altitude for ≥4 s** off a single Updraft while firing two bolts; **≥45% Take Aim direct-hit rate** over a session (the explosion carries misses, so this is the honest number); **deaths ≤7.3 per 10 minutes**: the current tracked average for the hero, and below the DPS role average of 7.8: while keeping 5+ Bolas per ten-minute game.

The plateau is the tank-spam trap: players lock into the Barrage loop because the damage number goes up, stop taking squishy angles, and stall because 40% of that damage never becomes ult or perk progress. The fix is a rule, not a feeling: when Updraft is available, it is spent on a backline angle; the tank is what you shoot while it's on cooldown.

## Genji

Flanker sub-role, Dive archetype, mid-range-to-melee band (effective 0–15m, drops off past that because his shurikens have no falloff but travel at only 75 m/s and take real leading). Current standing: **51.7% winrate, ~10% pickrate, "Very high" confidence, A-tier** per counterwatch.gg's Season 4 (2026) tier list. Counterwatch's current per-rank breakdown is Bronze 51.8%, Silver 51.8%, Gold 52.2%, Platinum 51.5%, Emerald 52.3%, Diamond 50.4%, Master 51.3%, GM+ 49.7%.

As a Flanker, Genji gets the sub-role passive: small health packs heal 125 (up from 75), large packs heal 300 (up from 250), though only Reaper, Venture (with Explorer's Resolve) and Vendetta get the large-pack increase, so Genji does not. The bonus pack healing generates no ult charge. Genji, Anran, and Tracer additionally get a flat **6.0 m/s base move speed** instead of the normal 5.5 m/s.

### Kit — exact numbers

| Component | Value |
|---|---|
| **Health** | 250 (all base health, no armor/shield) |
| **Shuriken (primary)** | 27 dmg/star × 3 stars = 81/volley, headshot ×2, no spread, no falloff, 1.14 volleys/s, 75 m/s projectile speed, 0.125m projectile radius, 30 ammo (10 volleys), 1.5s reload, 92.05 DPS while firing (~78.6 w/reload: 810 per 10-volley magazine over 8.8 s plus the 1.5 s reload; the wiki's listed 87.1 counts 30 volleys) |
| **Fan of Blades (secondary)** | Same 27/81 per-star damage, 4.5° spread, 1.47 volleys/s, same ammo/reload, 119.12 DPS while firing (~97.6 w/reload; the wiki's listed 110.96 counts 30 volleys) |
| **Swift Strike** | 60 dmg (50 pre-patch; buffed 6 Oct 2026; no headshot), 0.4s dash duration, 15m max range, 50 m/s dash speed, 8s cooldown, **resets instantly on any elimination credit** (doesn't need to be the killing blow — an assist counts) |
| **Deflect** | 8s cooldown, 0.27s minimum / 2s maximum active duration, 0.192s recovery after release, roughly 2m tall × 1m wide frontal hitbox, only blocks attacks within 90° of where Genji is facing, ~0.14s turn-lag to redirect the reflect cone if you flick your aim |
| **Cyber-Agility (passive)** | Wall climb at 7.8 m/s, reachable height 9.7m (12.5m with a double jump chained on top of momentum), double jump adds +1.3 m/s and does not consume/reset from wall climbing |
| **Dragonblade (ult)** | 100 dmg/swing (110 pre-patch; melee, no headshot), swing speed +15% on 6 Oct 2026 → ~1.65 swings/s average, ~165 DPS while swinging continuously, 6s duration, 1s cast to unsheathe / 1s to sheathe, +30% move speed for the duration, fully reloads shuriken ammo on activation, resets Swift Strike cooldown on activation, up to 9 swings without a dash-cancel (10 with one) at the old swing speed, 2125 ult charge cost |

Non-obvious mechanical rules:
- **Shuriken ignore Defense Matrix/Kinetic Grasp and pierce barriers? No**: they're blocked by barriers and Deflect/Javelin Spin like any projectile, but they **do** ignore damage boosts and Amplification Matrix as the source, only being affected when passing through as the target.
- **Swift Strike is evasive**: it passes through enemy hero hitboxes and deals contact damage to everyone in its path, and does not block your own movement. It cannot damage or trigger Junkrat's Steel Trap/Concussion Mine or Widowmaker's Venom Mine.
- **Deflect reflects projectiles and healing** (including allied healing projectiles: you can reflect a friendly Biotic Grenade or Healing Ofuda to help an ally standing in the new path), but is **pierced by beam and shockwave** attacks (Winston's Tesla Cannon, Symmetra's Photon Projector primary, Sigma's Accretion, Lúcio's Sound Wave: none of these are deflectable). Homing/guided projectiles lose their homing when reflected and fly straight in your aim direction. Reflected projectiles have their damage falloff reset and are attributed to Genji: meaning some reflected splash abilities can self-damage you. Deflect blocks melee and extended-melee (Roadhog's Chain Hook, Brigitte's Whip Shot) outright but does **not** send damage back on those: they're simply negated. Doomfist's Rocket Punch is technically Melee-tagged but its stun interrupts your Deflect channel before the block resolves, so it goes through.
- **Deflect can be cancelled early** by reactivating it, or by starting wall climb, Swift Strike, or Dragonblade. Cancelling via wall climb specifically **skips the 0.192s recovery window**: this is a real tech, not a myth.
- **Dragonblade replaces your shuriken with the melee slash** for its duration and disables ranged Shuriken entirely; Cyber-Agility (wall climb, double jump) stays fully active throughout, which is how good Blades stay alive.

### Perks

| Slot | Perk | Effect | Pick rate (owperks.com) |
|---|---|---|---|
| Minor | Swift Cuts | Quick Melee reduces Swift Strike's cooldown by 3s per enemy hero hit (deployables don't count) | 27% |
| Minor | **Dragon's Thirst** (Community Choice) | Dragonblade swings gain 30% lifesteal; **not reduced** by the global anti-heal passive (−30%) | 73% |
| Major | **Blade Twisting** (Community Choice) | Swift Strike deals 25 additional damage over 1s if the target is below half health (checked *after* the Strike lands, so a Strike that brings someone below 50% still applies the bleed) | 62% |
| Major | Meditation | Regenerate 50 HP/s while Deflect is channeling; **is** reduced by the global anti-heal passive (−30%) | 39% |

Decision rule: take **Dragon's Thirst** almost always. Blade sustain matters more in every archetype matchup because it lets you dive further into a losing fight and walk out alive, and unlike Meditation it isn't nullified once you're tagged by the anti-heal debuff. Swift Cuts only pulls ahead on maps/comps where you're chaining Swift Strikes through grouped, low-HP targets (Flashpoint capture pushes, dive-vs-dive brawls) and want the CDR without landing a kill. Major: **Blade Twisting** is close to a strict upgrade for most games because Genji's actual Swift Strike usage is a finishing tool against half-health targets: the perk's condition is exactly what you're already doing. Take **Meditation** specifically into poke/hitscan comps (Ashe, Widowmaker, Hanzo, Sojourn) where you're using Deflect defensively and reactively rather than offensively, since the free sustain reduces how often you need to disengage to a health pack.

### Damage breakpoints

Genji's HP pool is 250 (all health, since the 200 HP era ended: don't plan around an old 200 breakpoint). Quick melee is 40 damage across the roster.

- **225 HP targets** (Freja, Kiriko, Jetpack Cat): Swift Strike (60) + one full Shuriken volley (81) + quick melee (40) = 181, then two more shuriken (54) finishes it (235).
- **250 HP targets** (Genji, Hanzo, Ashe, Cassidy, Emre, Illari, Junkrat): Swift Strike (60) + full volley (81) + melee (40) + full second volley (81) = 262, a clean two-volley combo kills an unarmored 250 HP hero if every shuriken connects, no crits required.
- **Dragonblade**: two swings (200) kill unarmored targets up to 200 HP outright; swing + Swift Strike + swing (260) kills a 250 HP hero. Armor and healing can change the breakpoint, so use Swift Strike to close distance or finish a low target.
- **Anti-heal interaction**: damaging any target applies the global in-combat healing reduction: 30% against non-tanks and 15% against tanks. Partial pokes still reduce the healing they receive while the debuff is active.
- **Vs tanks**: armor reduces each Genji shuriken hit (27 damage) by 7, to 20 damage against an armored portion of a health bar. Swift Strike's 60 damage is also reduced by 7 against armor. Tank targets grant 40% less ultimate charge from damage and healing, so do not mistake tank pokes for efficient Blade charge.

### Macro playstyle

Genji's formation role is a second, delayed flank behind the tank's initial engage, not a lone-wolf backline hunter from minute one. This is off-angle theory in practice: the position only forces a response while your team is actively pressuring the enemy, because an off-angle taken with no pressure behind it isn't threatening anyone, it's just a body for the nearest enemy to kill for free. The trigger to commit isn't a timer or a feeling, it's the moment your team starts shooting: that's what forces the enemy to split attention between the frontal threat and your flank, and that split is what turns your entry into a real Numbers advantage (an effective 5v4) instead of an isolated death. Take side routes the moment the fight is inevitable, not before. If you burn cooldowns rotating early you arrive with nothing to punish a good backline peel. First-fight setup: hold a soft off-angle near your team (not a true isolation flank) until your tank commits, then use the noise of that engage to mask your entry. Kajor's breakdown of Frankiep's Route 66 clip is a clean example: the Genji timed his drop-in half a second *after* the tank's engage specifically because attention snaps to the first thing seen, buying him a free angle on the backline, a Positional advantage he could only claim because his team was already committed.

Kajor's DPS megaguide frames Genji's overall identity as a **poke-dive hybrid**, not a pure flanker: against low-mobility, high-poke comps (an Ashe/Widowmaker/Zenyatta-style backline) lean into spamming shuriken from safe off-angles and farming Dragonblade at range; against a broader, lower-range comp lean into the dive-and-assassinate role instead: you can even combine the two by flanking into position and *then* poking once you're there rather than treating them as separate game plans. The same guide's four fundamentals for choosing an angle are worth running as a checklist every time you commit to one: have a corner or piece of cover so a stray hit doesn't force Dash or Deflect early, keep line of sight on the enemy team so you can scout and chip while you wait, have more than one rotation option so you aren't reading as predictable, and know your escape route before you take the angle, not after. Spilo's framing of Dash and Deflect makes the same point from the ability side: both are dual-purpose tools with an engage mode and an escape mode, and the discipline is knowing which mode you're in *before* you press the button: holding Dash in reserve while pressuring an angle so you can bail the instant you're focused is a different decision from spending it to open a duel, and conflating the two is, in his words, "a fast recipe for death" for low-rank Genjis specifically.

Playing a **won** fight: chain Swift Strikes through weakened targets (it resets on any elim credit, including assists), don't overextend for a single extra kill once your team has already broken shape: the fight is already yours. Playing a **lost** fight: dash disengage is your primary defensive tool, not an all-in button. Awkward's coaching point (echoed by every high-rank Genji) is that Swift Strike is fundamentally a *disengage* ability; you only dash forward to finish a kill you're certain of. If you see multiple enemy cooldowns pointed at you (Hanzo + Ana sleep, Cassidy flashbang range), don't take that fight: Deflect to buy time back to cover, or dash out immediately.

Respawn/stagger discipline: use the walk back to identify a flank route and arrive with an off-angle rather than walking down mid by default.

### Micro playstyle

Aim model: **primary fire (three-shot volley) rewards tracking** at mid-range because it has zero spread: three shots land in the same spot you aimed, so lead a moving target's future position and hold. **Secondary fire (Fan of Blades)** trades accuracy for rate of fire via its 4.5° spread: use it inside ~8m where the cone still reliably lands two-to-three stars, never at range where the spread means you're throwing away ammo. Genji has no damage falloff on shurikens, so poking at range with primary fire is legitimate chip damage, just low-value relative to the risk of standing still to land it: the real numbers (92 DPS firing) are worse than they look because reload eats into sustained output.

Ability sequencing that matters: Deflect's ~0.14s turn-lag means you must commit your aim direction *before* the attack you're reflecting actually reaches you if it's coming from an angle you're not already facing: pre-aim where the damage is going to come from, don't react to the visual and then snap. Cancel Deflect into wall climb when you don't need the reflect anymore and want to skip its 0.192s recovery. Dragonblade sequencing: activate it, then move deliberately. Awkward advises practising slowly first: **slow, accurate blade swings kill more than frantic dash-cancel chains**. Practice landing every swing at a controlled pace, then let speed emerge naturally from muscle memory.

Movement tech: wall climb doesn't reset your double jump, so you can climb, jump off mid-climb, and still have your air jump in reserve for an unpredictable vertical angle. Reload discipline: your 1.5s reload is a genuine vulnerability window, reload behind cover rather than mid-engage in the open.

vpizz's VOD-review coaching reframes *when* Deflect should come out, and it's a real correction on a common mid-rank habit: don't save Deflect as a panic button for the one perfect reflect, and don't take an angle that's only survivable *if* Deflect bails you out: if a Moira and a Zarya both already have sightlines on your poke position, having Deflect up doesn't make that a safe angle, because they can simply wait out its 2s window and kill you the moment it drops. The corrected sequencing is to commit Deflect *before* you're already being shredded, either to buy the extra second of cover you need to fall back, or to eat a burst window (a Baptiste ultimate, a heavy volley) proactively so your team gets the tempo advantage: reacting to the first real hit you take is already too late. The same review's dash rule: don't spend Dash chasing a kill unless the target is already low or you have Nano-Boost backing you; the damage difference between dashing in and just landing the same shuriken volley from range is small, and the risk you take on for it is not.

Kajor's DPS megaguide adds three finer points worth folding into your Deflect habits. First, priority: reflecting a stray Fire Strike or Mei ice orb for the visual flex isn't worth committing an 8s cooldown early: save it for value that actually matters, chip pokes aren't it. Second, Deflect can *seal* a duel instead of just surviving one: if you dash onto a Cassidy or Soldier: 76 and they answer with Flashbang or Helix Rockets, deflecting that specific burst back at point-blank range is frequently the difference that finishes the kill rather than trading even. Third, you can cancel Deflect early the instant the enemy stops shooting at you, rather than riding out the full duration, to get your weapon back and land the finishing burst faster; this matters most mid-Dragonblade, where every wasted half-second of a held-up Deflect is a swing you didn't take. On double jump specifically: because it defeats projectile tracking but not hitscan flicking, top-500 Genji Necros' habit of banking one double jump specifically for use *during* Dragonblade, climbing or dashing, then jumping unpredictably mid-air, is what makes his Blade survive point-blank Sleep Darts and similar projectile CC that a grounded, predictable Blade walks straight into.

### What to DO

- Time your flank entry to the moment your team starts shooting, not to when the angle looks open: an off-angle only forces the enemy to split attention while your team is already applying pressure, so entering before that moment just hands the enemy a free, isolated kill.
- Treat Swift Strike as a disengage-first tool; only dash forward when the kill is guaranteed.
- Pre-aim Deflect toward the actual threat direction, and use it to deny burst (Cassidy's Deadeye, Ashe's Dynamite proximity, Pharah's Barrage) even when you don't expect to reflect meaningful damage: surviving the burst *is* the value.
- Poke with primary Shuriken from mid-range before committing, both for chip damage and to force the anti-heal debuff onto your target before you engage.
- Hold Dragonblade for isolated, low-HP clusters (supports, squishies caught out) rather than using it to break an even, grouped fight.
- Use wall climb-cancel out of Deflect to skip recovery when disengaging.
- Track ult economy: 2125 charge and 40% less from tank damage means you should be hunting non-tank damage sources specifically when you're close to Blade threshold.

### What to AVOID

- Don't chain fast dash-cancel Dragonblade combos before you can reliably land slow ones: it's the single most common way mid-rank Genjis waste a 2125-cost ultimate for zero value.
- Don't engage into a stacked cooldown read (multiple CC or burst abilities visibly available) just because an angle is open; disengage and bait those cooldowns out first.
- Don't sit at long range spamming primary fire hoping falloff-free damage wins fights: it doesn't outpace healing or trades against anyone who can actually shoot back.
- Don't use Deflect reactively the instant it's off cooldown; using it early lets the enemy simply wait it out and then punish you when it's down (a mistake Kajor specifically calls out: "you don't want bad positioning to force bad cooldowns").
- Don't farm a shielded/armored tank for ult charge; it's a 40%-reduced-value activity and you have better places to be.
- Don't stand still landing your first volley in the open: every high-level clip of a dying Genji starts with an unnecessary stationary shot.

### Matchups

**DPS you beat**: Bastion (chase down his rear weak-point with Fan of Blades, punish Configuration switches, avoid engaging while Ironclad-Sentry is actively unloading on you), Widowmaker/Ashe if you can close distance without being seen first (deflect their scoped shots on approach), Reaper only at range (his close-range burst and lifesteal wins if he catches you standing still: kite with shuriken, don't brawl). **DPS you lose to**: Anran (Counterwatch's #1 hardest damage counter at +8.4 rating): she out-brawls and out-sustains you in the exact range band you want to fight in. Vendetta (+4.1) and Echo (+3.7) also beat you in duels. Echo specifically because her Focusing Beam cannot be Deflected and she can disengage vertically better than you can chase. **Pharah** is a threat the counter tables understate: the official wiki frames it plainly, "Genji possesses excellent mobility, but he generally operates at a severe disadvantage against Pharah", though Isterman's own Pharah guide lists Genji alongside D.Va and Echo as counters *to her* ("Genji is a big problem sometimes") once you actually reach her face. Her splash punishes your predictable dash lines and you have no reliable way to close vertical distance before she's already unloaded; treat her as a hero to ignore or out-rotate, not to dive.

**Zarya, a live dispute.** Counterwatch's current 1v1 counter rating favours Zarya (+7.6). Kajor's older meta analysis says Genji/Tracer damage could punish Zarya at team level, but the settled matchup guidance remains conditional: Zarya is a ban-level problem on flat maps and becomes vulnerable after both bubble charges are gone and her energy is low. Don't read a favourable team-comp interaction as a licence to take her isolated duel.

**Tanks**: Wrecking Ball is counterwatch's highest-rated counter (+14.5 rating, ~+13% swing), but no creator discusses the duel, so it is stat-only; creators (Awkward, Spilo) name Zarya and Moira as the ban-worthy Genji problems. On paper he out-mobiles you, Deflect doesn't touch Grappling Claw/Piledriver, and his mines punish your predictable dash lines. Winston (+11.8) is nearly as bad: his Tesla Cannon is a beam (undeflectable) that tracks you, and his Jump Pack chase-down erases your disengage advantage. Zarya (+7.6) and Doomfist (+7.2) also win the 1v1 more often than not. Do not call Sigma or Roadhog neutral by the current counter data: they are positive into Genji (+3.1 and +2.8); stay mobile and respect Accretion or Hook. Reinhardt is close to neutral (+0.3).

**Supports who ruin you**: Moira is close to unwinnable 1v1. Biotic Grasp locks on regardless of your mobility, cannot be deflected, and Fade lets her disengage from your dash faster than you can follow. Brigitte similarly: her shield eats your shuriken, Whip Shot/Shield Bash interrupt anything you start, and Repair Pack sustains through your damage: never solo-commit to a Brigitte, except with Nano Blade: Awkward says Brigitte "with nanoblade is fairly easy to kill" unless she has Rally (lasts 10s) up. Kiriko is a bad matchup on paper (Suzu can cleanse your pressure, Swift Step lets her escape) but is listed as one of Genji's best targets per counterwatch's FAQ ("Genji punishes Bastion, Lifeweaver, and Kiriko hardest"): the resolution is that Kiriko's low HP means even a partial connect kills her before Suzu timing saves her, so this is a target-priority call, not a positioning one: engage decisively or not at all.

### Synergies

**Best tank pairing: Zarya.** Her Particle Barrier on you turns your dive into a hard-to-punish burst window, and if you're the one who gets bubbled, you can commit to a dive you'd otherwise have to bail on. **Best support pairing: Ana.** Nano-Boost + Dragonblade ("Nano-Blade") is a defining Genji combo: the damage amplification on top of Blade's already-high ~165 DPS turns a 2-3 swing kill threshold into a 1-2 swing one, letting you clear an unprepared backline in seconds. Stay in Ana's sightline between engages so she can land Biotic Grenade or Sleep Dart support even without Nano. **Anti-synergy on your own team**: heavy-shield comps (Orisa/Sigma double-barrier) that want to play a slow siege. Genji contributes almost nothing standing behind a wall of shields, and you'll be tempted into risky solo dives out of boredom that cost your team map control. Brigitte on your own team won't follow your dive lines (her kit wants the fight to come to her), but she is half of the standard dive backline (Brigitte + Ana, Kajor): she holds and peels for your supports while you and the tank dive, so don't expect her to rescue you on a deep solo flank.

### Maps

Use wall climb routes and short sightlines on Hybrid and Escort maps, and re-check cover on open Control and Flashpoint points before you commit. Current Counterwatch map data lists Aatlis, Colosseo and Ilios among Genji's strongest maps, and Samoa, Runasapi and Antarctic Peninsula among his weakest.

Per-mode notes: on **Escort/Hybrid** attack, use the extra setup time before the gate opens to pre-position on a flank route the defense can't easily rotate to cover; on defense, hold a passive off-angle rather than pushing forward alone. On **Control**, your value is highest contesting the point from an angle the enemy can't pre-fire: don't fight for center point space head-on. On **Push**, the mobile frontline means your flank routes shift constantly; re-scout them every time the barricade moves rather than assuming yesterday's route is still open. On **Flashpoint**, the short round timers punish indecisive dashes: commit to a target fast or don't engage, because there's no time to disengage-and-reset the way there is on a longer Escort push.

### Tricks & tech

- **Wall-climb cancel out of Deflect** skips the 0.192s recovery window entirely: the single highest-value defensive tech most players never learn.
- **Wall climb doesn't reset your double jump**: climb, release, double-jump off the wall mid-air for extra height/unpredictable angles (up to 12.5m total reachable height using momentum).
- **Swift Strike resets on assist credit, not just kills**: you can dash through a target your team is about to finish, get the reset, and immediately chain to the next target without landing the kill yourself.
- **Deflect can turn around entire ultimates**: Pharah's Barrage, Cassidy's Deadeye, Tracer's Pulse Bomb, and (with frame-perfect timing on the very first arrow before it becomes the beam) Hanzo's Dragonstrike are all deflectable. Bait these out rather than pre-firing Deflect on cooldown.
- **Audio cue discipline**: listen for Sombra's decloak sound. Her single-target Hack was removed on 6 Oct 2026, but EMP still disables Deflect, Swift Strike and Cyber-Agility for 3 s, so stay near cover while her ult is up.
- **Cooldown baiting**: intentionally whiff Deflect activation timing (or bait it visibly) to draw out an enemy's burst cooldown before you actually need to block something real: high-rank Genjis manipulate opponent cooldown usage this way rather than just reacting.
- Genji can self-damage himself with reflected splash-damage abilities (a reflected Junkrat grenade or similar can hit Genji on rebound): be aware of your own positioning relative to the reflect vector, not just the enemy's.

### Ult usage

Dragonblade costs 2125 charge, and tank targets grant 40% less ultimate charge from damage and healing. Hold Blade until the enemy has spent key peel cooldowns or defensive ultimates, rather than forcing it into a fully prepared team. Nano-Blade with a coordinated Ana is a powerful planned combo, communicate the timing so Ana can save Nano for your activation.

Spilo's three-part Dragonblade discipline is worth treating as a checklist. (1) Never Blade in isolation: activate with or just after your team's engage so the enemy's attention and defensive cooldowns are split, not all on you. (2) Expect specific counter-ultimates rather than being surprised by them: enemies will often hold their own ult specifically to answer your Blade, and knowing which kind you're facing changes what you do with it: a channelled AoE ultimate is dodgeable (don't swing through it, disengage instead), a targetable single-target ultimate is killable (focus that hero down before or during your Blade rather than ignoring them), and against a vehicle-form ultimate the safer play is to wait until it's already been used or kill that hero first rather than Blade into a live one. (3) Save Deflect specifically for mid-Blade: you'll frequently need it to block a single crucial burst during your swing sequence, or to survive the half-second after your final kill before you can Dash or wall-climb away.

Kajor's megaguide adds the positioning and timing layer on top of that. Enter Blade the same way you'd enter any other dive: from an off-angle the enemy isn't expecting, the way top-level Blade activations take zero chip damage on the way in because nobody is pre-aimed on that entry line: rather than dashing up into the open and popping it where everyone can already see you coming. On timing, the greedier the intended Blade, the later in the fight it needs to happen: a naked, uncoordinated Dragonblade thrown at the very start of a fight walks into every cooldown the enemy has and nets zero kills, while the same Blade thrown after your tank has already drawn out a cleanse, a bubble, or a sleep is a genuine fight-winner. And once you're in it, respect the moments it can't win: swinging through an active enemy area-denial or group-immunity ultimate is throwing away a 2125-cost ultimate for a highlight-reel death: dash out and live instead.

### Learning path

Drill order: (1) shuriken tracking accuracy in a moving-bot range until primary-fire volleys land consistently at 15-20m, (2) Swift Strike-as-disengage discipline in real games: force yourself to use it only to escape for a full session before allowing engage-dashes, (3) slow, deliberate Dragonblade swings, counting hits, before attempting any dash-cancel chaining.

Three measurable benchmarks: landing 2+ full shuriken volleys (6+ of 6 stars) on a strafing target in the practice range consistently; a Dragonblade session where you land every swing you attempt (no misses) even if it means fewer total swings; surviving three consecutive real-game engagements using Deflect purely to buy time back to cover rather than to deal damage.

The common plateau: players stall around Gold-Plat because they treat Swift Strike as an engage tool and Dragonblade as a "press when available" panic button, both of which are the two most-repeated wrong-advice patterns identified by every coach referenced here (Awkward, Kajor, Hiku). The fix is behavioral, not mechanical: slow down, disengage more than instinct suggests, and only commit resources to guaranteed value.

## Hanzo

**Sharpshooter / Poke, 10–30 m effective band, 250 HP.** He is the only non-hitscan Sharpshooter: every other hero in the sub-role (Ashe, Cassidy, Sojourn, Widowmaker) resolves shots instantly, Hanzo throws a 0.125 m arcing ball at 110 m/s. That single fact drives everything: his kill range is *shorter* than Widowmaker's despite a bigger one-shot pool, and his angles must be chosen so the enemy's movement is constrained rather than free. Counterwatch has him at **50.2% winrate, 8% pickrate, B tier, K/10 15.4 · D/10 7.5 · A/10 4.2** across community-tracked Season 4 (2026) matches (counterwatch.gg tier list, updated 2 Oct 2026). That is the signature of a hero who is never wrong and never a priority: he converts individual skill into picks, but does not warp comps.

His Sharpshooter passive gives crits **0.75% of damage dealt** as movement-ability cooldown reduction, and his only movement ability is **Lunge (4 s)**. So: max-charge Storm Bow crit → **1.875 s**, Storm Arrows crit → **1.125 s**, Dragonstrike's initial arrow crit → **1.875 s**. One headshot refunds ~47% of Lunge. Two Storm Arrow crits refund 2.25 s. Head-clicking is not just damage, it is your escape economy. (No sub-role passives in Stadium.)

### Kit — exact numbers

| | Damage | HS | Speed / radius | Cooldown / rate | Rules |
|---|---|---|---|---|---|
| **Storm Bow** (primary) | 125 max charge, 25 min | ✓ ×2 (**250**) | 110 m/s max, 25 m/s min; 0.125 m radius; arcing (gravity) | 0.72 s to full draw; 0.82 shots/s at full (≈1.22 s cycle), 2 shots/s at min; 102.5 DPS; ∞ ammo, no reload | No falloff, no spread. −30% move speed while drawing. Draw held indefinitely and **preserved through Wall Climb**. Undraw with secondary fire. Arrow can't damage for the first 0.032 s of flight. Blocked by barriers, eaten by Defense Matrix / Kinetic Grasp, reflected by Deflect and Javelin Spin. |
| **Storm Arrows** (E) | 75 each, 5 arrows | ✓ ×2 (**150**) | 140 m/s, 0.125 m (same size as normal arrows since 16 Sep 2025) | 0.29 s recovery on cast, 4 shots/s, up to 5 s window; **8 s CD starting when the ability ends** | ~300 DPS. Each arrow bounces once off geometry. Cannot be interrupted by stun/sleep/EMP hack (transformation). Manually cancellable — cancelling early starts the 8 s cooldown early. |
| **Sonic Arrow** (Q/ability) | arrow's own damage | ✓ ×2 | arcing, sticky | 12 s, **starts when fired, not when equipped** | Converts your next Storm Bow *or* Storm Arrow into the Sonic. **9 m radius, 6 s strong reveal** (wallhack for the whole team). Sticks to heroes and barriers; follows a moving target, drops to the ground if the target is cleansed/destroyed. Enemies get a visual pulse and an audible ping. Fired during Storm Arrows it only sticks **after one bounce**. Re-press to cancel. |
| **Lunge** (double jump) | — | — | 7.85 m, 15.66 m/s | 4 s | Directional mid-air jump. Silenced by Hinder. Reduced by crits (above). |
| **Wall Climb** (passive) | — | — | 7.15 m/s vertical, up to 1 s | reusable after landing | Reaches **8.8 m, 10 m if you Lunge off the top**. Ledge-mantling does not consume the climb and breaks fences. |
| **Dragonstrike** (ult, **1700**) | arrow 125 (HS 250); dragons **200/s outer, 400/s inner** | arrow ✓ ×2 | arrow 20 m/s for 10 m, then dragons at 15 m/s; AoE 40 m long, 4 m outer / 2.4 m inner radius | 0.94 s cast | Dragons **pierce barriers, heroes and objects, ignore armor, cannot be blocked by walls**, and their damage is **not amplified by Mercy/Discord/Amp Matrix**. Only the **initial 10 m arrow** can be eaten (Defense Matrix, Kinetic Grasp, Power Matrix, Javelin Spin, Kekkai Sanctuary) or reflected (Deflect). Up to ~1050 damage to a stationary target dead centre over the ~2.6 s pass. Does not drain or interrupt Storm Arrows; the ult's own damage generates no ult charge. |

Quick melee is 40 damage, 2.5 m, 1 s cooldown: it is a real breakpoint tool, not filler.

### Perks

**Minor. Sonic Disruption (72% pick, owperks.com, data from 2 Apr 2026):** Sonic Arrow hacks nearby health packs for 30 s. Hacked packs respawn 4× faster, are visible through walls, are unusable by the enemy, and grant you no ult charge when allies use them. It also overrides Sombra's hack on a health pack.
**Minor: Dragon Fury (28%):** after hitting an enemy with primary fire, **+20% attack speed for 1.5 s**, refreshed by further hits, not stacking. Moved from Major to Minor on 10 Feb 2026 (was 25%/2 s).

Decision rule: **Dragon Fury is the damage perk, Sonic Disruption is the map-control perk.** Sonic Disruption is the default (Kajor: "just pick it"; KarQ calls it "almost always" right and finds Dragon Fury unreliable); Spilo dissents and rates Dragon Fury the better perk. Dragon Fury turns your 1.22 s full-charge cycle into ~1.02 s and pushes Storm Arrows from 4 to 4.8 shots/s: take it when you expect sustained two-shot trading and shield/brawl poke, which is most poke mirrors. Take Sonic Disruption where a specific pack decides the fight, Lijiang stairway mini and spawn mega, King's Row hotel, Dorado's side packs, or against pack-dependent enemies (Tracer, Genji, Sombra, Ball, Venture, Reaper), who lose a chunk of their sustain loop while you already had Sonic up for other reasons.

**Major: Frost Arrow (65%):** press Reload to ready an explosive frost arrow, **4 m explosion for 60 at max charge / 20 at min**, **35% slow for 2 s** (in-game description; the 10 Feb 2026 patch notes said 3 s), **14 s cooldown starting when fired**. It works with Storm Arrows (the next ricochet applies the effect) but **cannot be equipped while Sonic Arrow is equipped**. Note the control tax: with this perk, Reload no longer undraws: only secondary fire does.
**Major: Scatter Arrows (35%):** on first ricochet Storm Arrows split into **5 shots at 33% damage (25 each)** and bounce one extra time; 500 DPS if all five land, but **split arrows cannot crit**.

Decision rule: **Frost by default** (Spilo ranks it above Scatter; KarQ dissents: one missed Frost arrow is wasted, and he sees most Hanzos on Scatter). Everything that beats Hanzo is mobile (Ball, Doomfist, Genji, Vendetta, Tracer), and a 35% slow converts a missed one-shot into a second attempt while simultaneously fixing your lead. Take Scatter only when your value is chokes and geometry rather than duels, Junkertown/Havana chokes, payload-hugging defense, brawl comps with big hitboxes and no dive, and accept that you have traded crit damage for area spam. Frost's real cost is the Sonic lockout: you must un-equip Frost to throw a Sonic, so plan the Sonic first, then arm Frost.

### Damage breakpoints

- **Max-charge headshot = 250.** Kills every 250-or-less non-tank outright. Does **not** kill Reaper (275), Mei (300), Symmetra (125+150 shields), Vendetta (200+75 armor), Torbjörn (225+75), Bastion (250+100). Armor's flat −7 is applied in proportion to the armor absorbed, so **Brigitte (175+75 = 250) survives a headshot at ≈2 HP**: the most common "how did that not kill" moment in the kit.
- **Draw time is a breakpoint, not a habit.** Headshot lethality by draw: 150 HP at ~0.43 s, 175 at ~0.50 s, 200 at ~0.58 s, **225 at ~0.65 s**, 250 at 0.72 s. Against Widowmaker/Sojourn/Kiriko/Mercy/Juno/Pharah/Sombra/Freja (225) you can release **0.07 s early**; against Tracer, 0.22 s early. That is a meaningful shrink of your exposure window in a peek duel.
- **Two full bodyshots = 250** in 1.22 s: exact, so any healing at all saves a 250 target. Body + one Storm Arrow body = 200; body + Storm Arrow **head** = 275 (kills 250s, kills Reaper/Vendetta/Symmetra).
- **Storm Arrows alone:** 75/150. 225 HP dies to **head + body** or **3 bodies** (exactly 225). 250 HP needs **4 bodies (300)**, **2 heads**, or head + 2 bodies. Tracer (175) dies to **head + melee (190)** or 3 bodies. Full clip = 375 body / 750 all-head in ~1.0–1.25 s.
- **Global −30% healing reduction (non-tanks):** your job is to keep a target under the healing curve, not to out-DPS it. After one bodyshot a 250 support needs ~180 raw healing to refill, so the **body → body → Storm Arrow** chain creates a demanding heal check. It also means a body-shot-and-leave has real value if a teammate is anywhere near that target.
- **Tanks (5v5, with the +150 role passive), max-charge bodyshots:** Zarya 550 → 5; Sigma 600 → 5; Orisa 600 → 5 (armor tax makes it exactly 5); Doomfist/Junker Queen/Ramattra 525 → 5; Reinhardt 700 → 6; D.Va 675 → 6; Winston 625 → 6; Roadhog 750 → 6; Wrecking Ball 725 → 6. Each 125 arrow loses 7 to armor (−5.6%), each 150 Storm Arrow crit loses 7 (−4.7%). Remember the tank passive: **damage into tanks gives you 40% less ult and perk progress.** Six arrows into Reinhardt's face is the slowest possible route to a 1700 ult. Shoot tanks to break a push or to punish a mismanaged cooldown, not to farm.

### Macro playstyle

**Hold the off-angle before contact, then let your team's shooting make it work.** You are the team's off-angle pressure and its wallhack. The formation you want: tank engaging and holding attention, your second DPS and supports on the main line, **you one lateral angle off that line, close enough to be traded for and far enough that the enemy must turn to answer you**. Take the angle before contact with an arrow already drawn, since arriving and then charging for 0.72 s wastes the only moment the enemy is looking elsewhere, but the angle itself only forces a response once your team is actively pressuring the enemy: the trigger to fire from it is the moment your team starts shooting, not a fixed distance or a countdown. That's the Positional advantage the pre-drawn arrow lets you cash in immediately, and it only becomes a Numbers advantage (the enemy fighting a genuine two-front problem instead of ignoring you) if you hold fire until your team's push is live.

First-fight setup: lob a **min-charge Sonic almost straight up so it lands in ~6 s**: the cooldown is already 6 s along when it lands, so the next one is ready as the first expires, giving **continuous 12 s reveal** with none of the tell of an arrow thudding next to someone. Use that information to decide the angle, not to decide the shot: no Sonic on the flank means play the flank conservatively; a clean Sonic means you may hold a wide angle you otherwise could not.

Trade cooldowns, not HP. Lunge is your only escape and Sharpshooter crits shorten its cooldown, so land a crit before you take the more aggressive angle, and take it only with a route back to your team. Against dive you do the opposite of the textbook flank: **you group**. You cannot slide to high ground like Sojourn or roll away like Cassidy; against dive, play an angle that makes the Tracer's route unprofitable. Kajor's framing on the current #1 Hanzo is the right one: on a sniper you will die, and the question is only how expensive you made it: drawing three enemies to your angle and trading one is a won exchange.

On won fights, push the angle immediately and hunt the stagger; on lost fights, back out early: with no mobility beyond Lunge, a staggered Hanzo is worth less than any other DPS on the map. Your picks dictate teammates' positioning: call the Sonic, and call the target you have put to half health, because the −30% anti-heal makes that target the correct focus for the next 4–5 s.

**Pro-level comp framing:** YourOverwatch's breakdown of pro VODs (Libero, Mendokusaii, Taimou, flower) identifies the **"protect the president"** triple-tank structure as Hanzo's highest-value team shape: a 3-2-1 lineup where Hanzo replaces the second hitscan slot (typically where a Soldier: 76 would sit) behind two brawl-oriented tanks, with Roadhog/Zarya as the recurring pairing. The tanks absorb the engagement and hold enemy attention at close range, which frees Hanzo to sit behind the action and pepper damage rather than duel: a body shot or two into a headshot or Storm Arrows becomes the team's primary finishing tool instead of Hanzo playing sustained chip DPS. The stated tradeoff is explicit: you lose the sustained damage a Soldier provides but gain a much higher burst ceiling, worth it as long as the Hanzo is actually landing shots. This is a structural argument for playing tucked behind your tank line on brawl-heavy attack comps specifically, distinct from the lateral off-angle framing above: it changes what your team drafts around you, not just where you stand.

### Micro playstyle

**Leading:** at 110 m/s, lead ≈ `distance × (target speed / 110)`. A 5.5 m/s strafing squishy needs ~0.5 m of lead at 10 m, **1.0 m at 20 m, 1.5 m at 30 m, 2.0 m at 40 m**: roughly one body width per 10 m. Min-charge arrows at 25 m/s need 4.4× that, which is why uncharged spam past 15 m is a coin flip.

**Arc:** the bow is an arcing projectile. A min-charge arrow fired straight up lands in ~6 s. Practically: inside 20 m aim flat and ignore arc; at 30 m aim at the hairline to hit the head; past 40 m aim above the head entirely and expect body damage. This is the mechanical reason Hanzo's "sniper" range is a trap: you are stacking a lead error and a drop error on a 0.125 m projectile.

**Dodging:** movement is aim. Random A-D spam desynchronises your own crosshair from your own movement; pick a direction, commit, and shoot *through* it. Against a target who knows you are charging, shoot where they *aren't* going: expecting players reverse direction at the moment they think you release; unaware players continue what they were doing.

**Peek discipline:** un-peek between every shot. It denies return fire, it breaks the rhythm read on your release, and below Top 500 people simply forget you exist after two seconds out of sight. Add a variable 1–2 s pause between peeks.

**Sequencing with timings:**
- Pre-charge → Wall Climb (charge is preserved) → mantle → release at the top. You arrive with a 250 already loaded, and the climb itself skews the enemy's crosshair downward.
- Charge in the gap between jump and wall-climb so no draw time is spent after arriving.
- Body → instantly Storm Arrows to finish (125 + 75 or 125 + 150).
- Hold primary through the **0.94 s Dragonstrike cast**: the arrow looks 0% charged when it comes out but is fully charged: a free 250 immediately after the ult.
- Jump, then Lunge during the ult cast so you are never stationary for that 0.94 s.
- Cancel Storm Arrows with leftover arrows the moment the target is dead: the 8 s cooldown only starts when the ability ends.

**Hitbox manipulation:** against hitscan, look up-and-right while not aiming to tuck your head hitbox; against pinpoint projectiles (a mirror Hanzo), turn to one side and look down to displace the head laterally. PC-relevant, largely irrelevant on controller.

### What to DO

- Hold the off-angle before contact with an arrow already drawn, then fire once your team starts shooting: the angle only forces a response while your team is actively pressuring, not on a timer.
- Open every fight with a lobbed Sonic and a drawn arrow. Target your reveals at the corner the enemy will round, not at the enemy you can already see.
- Hold angles where the enemy's escape is one direction only, then suppress that direction. Predictable enemy movement beats a better crosshair.
- Take high ground on a *lateral* axis. High ground above the enemy adds a second dimension to your lead error; high ground off to the side removes one from theirs.
- Save Storm Arrows for duels and for anti-dive (300+ damage checks a committed Winston/Doomfist/Ball), not for shield chip.
- Keep Lunge charged whenever you take an off-angle, and pay for the angle with crits (1.875 s back per full-charge headshot).
- Bounce arrows deliberately: off the floor under the payload or a parked car, off the back wall of the room your target is fleeing into, around a corner to plant a Sonic without peeking.
- On Dragonstrike, hide behind a wall first: the dragons pass through it, you don't need line of sight.

### What to AVOID

- Long sightlines into hitscan. You lose the Widowmaker/Ashe/Sojourn duel at 40 m by pure mechanics; find the short flank instead or Sonic her and take the angle she is not watching.
- Uncharged spam into open space. 25 damage at 25 m/s builds enemy Zarya/Ana charge and tells the enemy exactly where you are.
- Farming the tank. 40% reduced ult and perk progress off tank damage makes the enemy Orisa the worst object on the map to shoot.
- **The "Hanzo is a spam hero, use Storm Arrows to chip shields" advice is obsolete.** Storm Arrows' 8 s cooldown is the only thing standing between you and a dive; burning it at range is how you die to the Genji you'd otherwise have beaten (300 damage in 1 s wins that duel).
- Sitting in a corner waiting for the enemy to walk into your crosshair. Damage before the fight is what creates picks; an AFK "angled" Hanzo is a 4v5.
- Dragonstriking in the open, or within 10 m of a D.Va/Sigma/Genji: the initial arrow is the only eatable part, so never give them it.
- Tunnelling on a mirror Hanzo. Two Hanzos trading peeks is a fight neither wins while your actual targets are unshot.

### Matchups

**You beat:** Ashe (−5.7 counter rating vs you, i.e. she loses), Tracer (−5.8), Bastion (−4.9), Reaper (−3.6), Sierra (−3.5), Sojourn (−2.9), Widowmaker (−2.5): all counterwatch.gg duel data. Ashe and Cassidy have large head hitboxes and no way to close on you profitably at 15–25 m; you out-burst both at every range you should be fighting at. Bastion and Torbjörn are static objects with no answer to an off-angle. Tracer dies to one Storm Arrow crit plus melee, and Sonic removes her ambush: though the honest read on that matchup is a correction, not a compliment: most Tracer deaths to Hanzo are self-inflicted, she blinks into a crosshair you had already aimed rather than being out-aimed, so the discipline is to hold the crosshair and let her come to you rather than chase the blink (Awkward). Pharah does not belong on this list; she is contested at best. Spilo bans flyers for Hanzo on maps that suit them, Kajor's #1 Hanzo cannot walk forward while "the far will dive him", and The WatchOver calls Pharah and Echo "fantastic counters"; Awkward dissents that they are "challenging not counters", and on low-ceiling maps a good Hanzo can hit a Pharah who hovers in open sky.

**You lose to:** Zarya (+6.8), Wrecking Ball (+6.5), Doomfist (+6.5), Genji (+5.7), Vendetta (+5.8), Sigma (+5.7), Venture (+4.7), Winston (+2.8, contested: The WatchOver says "Hanzo is pretty decent into Winston" because Storm Arrows burst Barrier Projector, so he is only a threat once Storm Arrows are on cooldown), Hazard (+2.9). The mechanism is identical in almost every case: high burst into a barrier/bubble feeds charge or does nothing (Zarya, Sigma), and anything that reaches you inside 8 m kills you before five Storm Arrows resolve. Against Genji, bait Deflect with a drawn-but-unfired bow: he reflects a projectile you never released. Against Zarya, stop shooting bubbles entirely; her charge is your problem, not her HP. Against D.Va, never open Storm Arrows into an up Defense Matrix; bait it with normal arrows and hit the cockpit. Three more habits worth knowing before they cost you a fight: an enemy Sombra will deliberately engage from slightly elevated ground, not because the position is objectively strong but because it specifically beats the eye-level flick most Hanzos default to (Questron); an enemy Freja beats your crosshair prediction by peeking with Updraft rather than the ground-strafe your reads are tuned for (Asydix); and an unexplained teleporter appearing near your angle is the tell for a Symmetra burst combo. TP, sentry turrets and a charged orb converging on you specifically, not a stray building (NerdBrain).

**Supports who ruin you:** Mercy (+6.0): Resurrect can erase your pick; Lifeweaver (+4.5): Life Grip yanks the body out of your second arrow, so kill in one input or don't start; Juno (+4.0): Glide and speed ring destroy your lead; Kiriko: Suzu's invulnerability eats a landed 250. Against all four the answer is the same: kill the enabler first, or kill with a single instance of damage rather than a two-part combo.

### Synergies

Anything that freezes bodies in a line turns Dragonstrike from zoning into a wipe: **Zarya Graviton Surge**, **Reinhardt Earthshatter**, **Orisa Terra Surge**, **Mei Blizzard**, **Sigma Gravitic Flux**. The dragons ignore armor and barriers, so they do not care what the trapped team is standing behind: but they are **unaffected by damage boost**, so do not waste a Mercy pocket on the ult.

For your primary, a **Mercy** boost (+25%) makes a headshot 312: that one-shots Reaper, Symmetra, Vendetta, Mei and Torbjörn, everything except Bastion. **Zenyatta's Discord** (+30% taken) does the same at 325. Both also let a *bodyshot* (156/162) plus one Storm Arrow head close a fight instantly. **Ana** is a strong fit overall: her Nano on a tank creates the bait you angle around, and her anti-heal grenade amplifies the pressure from your burst. Nano Boost aimed at you directly is its own case worth knowing by name: a Nano'd Hanzo headshot deals 375 before armor and other reductions. A friendly Pharah gets value from you too: a Sonic Arrow reveal feeds her pre-fire targeting before she commits to a dive, so treat her as a reason to keep Sonic up even when your own angle doesn't need it.

Tank pairing: a space-making brawl tank (Reinhardt, Junker Queen, Mauga, Hazard) that draws the whole enemy team's attention while you hold a side angle. Dive tanks (Winston/Ball) leave you alone on an angle with no cover for your escape, which is the single worst state for a 250 HP hero with a 4 s dash. At the pro level (YourOverwatch), Sonic Arrow doubles as target-painting for a **Roadhog**: revealing a flanker's position through a wall gives your Roadhog the read he needs to land a blind hook, and the two kits compound. Hanzo's pick pressure plus Roadhog's hook removal is a common source of the "first pick wins the fight" snowball pro teams chase, especially inside King's Row/Hollywood-style tight corridors (provisional: pre-rework source).

Anti-synergies on your own team: a second immobile poke DPS (Widowmaker, Ashe): nobody creates space and the enemy simply dives the pair; and Lifeweaver, whose Grip can pull you out of an angle mid-draw.

### Maps

**Best.** *Lijiang Tower* (Control): tight rooms, climbable walls everywhere, two packs Sonic Disruption can own, and almost no sightline longer than 25 m. *King's Row* (Hybrid): hotel high ground gives short sightlines onto the choke; wall-climb rotations between hotel, statue and the side alleys are faster than anyone else's. *Dorado* (Escort): the map is built for wall-climb roll-outs: the slide up to first-point high ground without a climb, the roof route over to the bridge, the second-point roof slides into the enemy backline, the C-point roof flank. *Route 66* (Escort): third-point high ground on attack is the textbook angle; Storm Arrows win the close duels indoors. *Busan MEKA Base* and *Oasis University* (Control): hard, long splits work because the enemy cannot chase. *Midtown* (Hybrid). Sonic the first choke and pre-fire head level as they walk through. *Blizzard World*. Sonic to the left check against flankers while holding the main line.

**Worst.** *Circuit Royal*, *Havana*, *Junkertown*: long, open, hitscan-owned lanes. Do not contest the Widowmaker at range; on Junkertown take the short right-side flank where your burst wins, or Sonic her and play the angle she isn't holding. Push maps (*Colosseo, New Queen Street, Esperança, Runasapi*) are the other weak class: the robot lane is a long open corridor with slow rotations, so play the side buildings and treat the lane itself as bait.

**Per mode.** Control: the first Sonic of every round is free information about the enemy's mid approach: lob it during setup. Escort: the payload is a moving wall, a shooting platform and a bounce surface (arrows pass under it, since vehicles float); also the anchor that keeps enemies in predictable lanes. Hybrid: first point favours your poke on defense, the back half favours your climbing on attack. Push: hold off-lane geometry and let the robot create the funnel. Flashpoint (New Junk City, Suravasa, Aatlis): huge multi-level terrain that rewards Wall Climb, but rotations are brutal: dying at a flipped point costs you the next fight, so stagger discipline matters more here than anywhere.

In 6v6, two tanks and more barriers can make Storm Arrows and Dragonstrike's barrier pierce more valuable while your per-target ult economy gets worse (more of the HP in front of you is tank HP, at 40% less charge).

### Tricks & tech

- **Sonic lob loop:** min-charge Sonic almost straight up → ~6 s flight → the 12 s cooldown is ~half done when it lands → continuous reveal, and it is far quieter than an arrow landing next to the target.
- **Sonic through Storm Arrows** sticks only after one bounce: bank it around a corner and never expose yourself to plant it.
- **Charge-through-climb:** the bow keeps its draw across Wall Climb and Lunge. Every vertical rotation should end with a loaded arrow.
- **Lunge-jump:** climb to the top of the climb (8.8 m), then Lunge off it for ~10 m of height and a large horizontal gap: this reaches roofs and ledges no other DPS can take, and it is also the clean escape from a charging Reinhardt (climb, then Lunge over him).
- **Ult tech:** hold primary through the cast for a free fully-charged arrow that reads as 0% charge; jump+Lunge during the cast; fire into a wall against Defense Matrix/Deflect; you retain roughly **0.9 s of steering after release** (creator-reported, ping-dependent, *unverified*).
- **Bounce geometry:** aim slightly off-axis at the wall behind a dodging target so the ricochet meets them where they are going. Bounce under payloads and cars. Storm Arrows bounce once naturally, twice with Scatter Arrows.
- **Breakpoint finisher:** Storm Arrow headshot (150) + melee (40) = 190, which kills Tracer and finishes most chipped 225s.
- **Scatter-as-finisher (pro framing):** YourOverwatch's pro-VOD breakdown treats Scatter Arrows less as an AoE spam tool and more as a precision finisher at the highest level: bounce it off the ground in front of an already-damaged, distant target so the pellets arc upward into them for a surprise pickoff, or use it to clean up a winded opponent your team has already chipped. This sits alongside, not against, the chokepoint/brawl framing in the Perks section: the same perk pays off both as an AoE tool in close corridors and as a single well-placed bounce-shot finisher on an isolated target.
- **Audio:** the wall-climb scrape and the Sonic ping are both loud: use them as bait. Climbing next to an angle you do not intend to take makes the duelist turn the wrong way.
- **Cooldown baiting:** a drawn, unfired bow bait Deflect, Suzu, Fade and D.Va's matrix. You lose nothing but a draw.

### Ult usage

1700 charge, and 40% of it is denied to you if you farm tanks: so your ult economy is really "damage into squishies per minute". Dragonstrike is a **zoning and splitting** tool first, a damage ult second: fired into a contested space it forces the entire enemy team to make one decision at the same time, which usually splits front line from back line and lets your team push into the seam. Hold it when the enemy is already retreating or spread; use it when they are stacked in a corridor, when your team is about to engage, or on top of any lockdown ult.

Rules that matter: cast it from behind a wall (it passes through, you do not need line of sight, and you are helpless for 0.94 s); never cast it within 10 m of a matrix/deflect; do not stack it with your own damage boost (the AoE is fixed damage); combine it with a Sonic so you know the dragons are covering bodies rather than air. Against modern supports, Suzu, Fade, Lifeweaver, Kitsune-speed rotations, dragons alone rarely kill a healthy backline; its value is that it takes 40 m of the map away for the duration.

You bait the enemy's ults by being the expensive target: an off-angle Hanzo forcing a Pulse Bomb, a Grav or a Flux is a good trade at 250 HP.

Executing the **dual-dragon** (Graviton Surge + Dragonstrike) wombo: per YourOverwatch's pro-VOD breakdown, account for dragon travel time before committing: pressing Q too late relative to the Graviton's grab lets the enemy start to scatter clear before the dragons arrive, so read the Zarya's cast and time your own slightly ahead of "now," not after. Aim for the center of the grab, or better, an angle where the pull traps the group against a wall or corridor geometry (King's Row has several), since even a partial connect leaves the cluster bunched for cleanup headshots after. Watch for a defensive Transcendence or Sound Barrier absorbing the burst: pro framing notes there is a real damage threshold where the dragons out-DPS what Transcendence can heal through, or simply outlast what Sound Barrier's shield can soak, if they connect fully, so a visible defensive ult going up isn't automatically a reason to hold the combo.

### Learning path

Drill in this order: **(1)** min-charge Sonic lobs until the 12 s loop is automatic from four or five standard spots per map you play; **(2)** the two-shot rhythm, body, un-peek, body, with the 1.22 s cycle internalised so you never stand still through it; **(3)** lead and drop tables at 20/30/40 m in the practice range, then the pre-charge → climb → release combo.

Three measurable benchmarks against the community baseline (counterwatch.gg: K/10 15.5, D/10 7.5, A/10 4.3):
1. **Deaths per 10 minutes under 7.0** while keeping kills at or above 15.5: the whole hero is the ratio between angle aggression and survival.
2. **Storm Bow critical hits ≥ 20% of arrows that hit** over a session. Below that you are body-shotting at range, which means your sightlines are too long.
3. **Sonic Arrows thrown ≥ 4 per 10-minute map** (the cooldown allows far more): under-use of Sonic is the most common competence gap in the hero.

The plateau is the **spam plateau**: comfortable damage numbers from one long sightline, decent accuracy, no picks, and a hero-damage graph dominated by the enemy tank. The way through it is not aim training. It is moving 15 m closer along a lateral axis, trading one long sightline for two short ones, and accepting that you will die more while killing far more.

## Junkrat

**Specialist · Brawl/area-denial · short-to-medium range (effective 0–15 m, unreliable past 20 m) · 250 HP, no armor.** A-tier at **51.9% winrate** (counterwatch.gg snapshot, 29 Sep 2026). Spilo's framing is the one to internalize before anything else: "Junkrat is by far, and it's not even particularly close, the most lethal character in the game in close range: certainly within DPS and support cast." That single sentence is the whole hero. Everything about his kit: the shrinking splash radius, the short reload, the mine, the trap: rewards proximity and punishes spam from distance, which is the opposite of how most players remember him from Overwatch 1's choke-spam era. Counterwatch ranks Pharah, Widowmaker and Ashe among his hardest matchups; its listed easiest matchups include Tracer, Brigitte, Vendetta, Anran and Reinhardt. Treat the stat card as a snapshot, then use the conditional matchup calls below.

### Kit — exact numbers

| | Damage | Falloff | Rate / cast | Ammo / reload | Projectile | Other |
|---|---|---|---|---|---|---|
| **Frag Launcher** | 45 direct, 80→10 falling to splash | Splash falls off between **0.5 m and 2 m** from impact | 1.5 shots/s | 5 grenades, **1.5 s reload** | **30 m/s**, 0.32 m radius shrinking to **0.16 m after the 2nd bounce** | Detonates on **2 ground bounces**, direct enemy contact, or **4.5 s** flight time — whichever comes first. Velocity **decays with each ricochet**, tightening the arc on later bounces. 180 DPS while firing continuously, 124 DPS once reload is amortized in |
| **Concussion Mine** | 120 falling to 55 | Standard falloff curve from mine center | Instant detonation on trigger | **2 charges**, **7 s** cooldown per charge (buffed from 8 s on 8 Sep 2026) | Thrown, sticks/bounces | **25 HP** (shootable), **21.2 m/s knockback launched at a fixed 45° vertical angle regardless of your position relative to the mine.** No self-damage. EMP disables the detonator (can't be triggered while EMP hacked) |
| **Steel Trap** | 100 | None (single hit) | 0.75 s arm time after landing | **10 s** cooldown | 17 m/s thrown | **100 HP** (shootable before it arms), roots for **2.5 s**, applies both hinder and immobilize. **Fortify, Life Grip, and Translocator all cleanse/escape the root** |
| **RIP-Tire** | 600 falling to 60 | Full damage within **2 m**, falling to minimum damage at **10 m** from detonation | Drive for up to 10 s, detonate on input or contact | **2100** ult cost | 12 m/s drive speed | **100 HP** tire, wall-climb toggled in hero-specific options. Damage begins falling outside 2 m and reaches minimum at 10 m, so this is a point-blank execute tool, not an AoE nuke at range |
| **Total Mayhem (passive)** | 300 damage in nade splashes | Same falloff as live nades | On death | — | — | Junkrat drops six live grenades on death |
| **Specialist passive** | — | — | — | — | — | Elimination makes your **next reload 1.5× faster** for 3 s, refreshed by further kills — stacks with the mine-charge and trap-cooldown economy that already rewards chaining kills |

**Non-obvious mechanical rules that decide fights:**

- **The frag launcher's arc, ricochet decay, and shrinking splash radius are why long sightlines are a trap.** At range, a missed direct becomes a low-value, hard-to-predict bounce; up close, every miss still splashes for meaningful damage because you're inside the falloff-heavy zone. This is the mechanical reason "spam down a choke from 25 m": the OW1 playstyle: is now actively bad.
- **A direct frag is 125 (45 impact + 80 splash), so two directs (250) kill every 250 HP hero, but direct + mine does not.** The math you actually live by: **125 direct + 120 mine = 245**, which kills the 225 bracket but leaves a 250 on 5: against 250 you need a second direct, a melee, or a trap tick riding along.
- **Concussion Mine's 45-degree fixed-angle launch is positional, not directional**: you go straight up-and-out regardless of which way you're facing or where the mine sits relative to you, which is what makes "mine, jump, extra momentum" (Kajor's "bronze-level tip") reliable in literally any orientation.
- **Mine has no self-damage**, so it is a pure mobility/engage tool with zero downside beyond the 7 s cooldown; this is a deliberate design divergence from the Overwatch 1 self-damage mine.
- **Steel Trap roots plus hinders**, meaning even heroes with pure-movement dashes (Genji's dash, Tracer's blink) still get slowed and locked in place for the root's 2.5 s: but **Fortify (Orisa), Life Grip (Lifeweaver) and Translocator (Sombra) all remove or bypass it entirely**, so don't rely on trap to hard-lock those specific matchups.
- **RIP-Tire's damage begins falling outside 2 m of the detonation point and reaches minimum damage at 10 m**: it is not a 10 m-radius flat-600 nuke, it's a point-blank execute that tapers hard, which is why "protect your own body with the tire" (Spilo) beats "drive it into the backline and hope."
- **Total Mayhem (the death passive)** drops six live grenades: up to 300 damage in splash. An aggressive all-in death still threatens the kill zone you die in.

### Perks

**Minor: Nitro Boost:** RIP-Tire gets **+100% move speed** (nerfed from +125% on 8 Sep 2026) at the cost of **−50% tire damage** (600 → 300). **Minor: Bomb Voyage:** jumping with a concussion mine grants **35% attack speed for 3 s**.

**Decision rule (minors).** Take Nitro Boost by default (Kajor agrees: Nitro Boost minor, Frag Cannon an obvious 91% major). 300 damage still one-shots every 225/250 HP hero on a direct hit, and the speed makes the tire dramatically harder to headshot down before it detonates: which matters more the higher you climb, since GM/Champion lobbies break tires on reaction. Jessy's summary matches Spilo's: Bomb Voyage is "kind of situational": you're rarely shooting productively while airborne and exposed, and 35% attack speed for 3 s only pays off if you're already spamming into a clumped target, which the jump itself works against. Exception: on very compact maps/chokes where you jump-spam a doorway repeatedly (not to gap-close), Bomb Voyage's uptime is real; on anything open, Nitro Boost wins every time.

**Major: Mine Recycling:** eliminating an enemy with concussion mine **restores one charge of it**. **Major: Frag Cannon:** Frag Launcher projectile speed **30 → 37.5 m/s (+25%)**.

**Decision rule (majors).** Frag Cannon is close to mandatory. Spilo, Jessy and Aquamarine all independently land on it as the default pick. It directly attacks Junkrat's single biggest weakness (slow, arcing, easy-to-dodge-from-range projectiles), tightens the arc so skill shots at 10–20 m become consistent, and there is no drawback. Jessy calls it a "straight buff" and says he takes it "24/7 every single day of the week." Take Mine Recycling only when the enemy composition is stacked with low-HP, mine-comboable targets (Kiriko, Lúcio, Freja, Wuyang, and the rest of the 225 HP bracket) where you expect to chain eliminations: it lets you play an aggressive engage → mine-kill → refunded mine → engage again loop, which both Jessy and the transcript agree was overtuned back when it was a minor perk. Against tankier or spread-out comps where you won't reliably combo-kill, it is dead value; default to Frag Cannon.

### Damage breakpoints

**175 HP (Tracer):** one direct hit (125) leaves her at 50, so a single splash tick or a follow-up melee finishes it; direct + mine (245) kills outright.

**225 HP (Widowmaker, Sojourn, Kiriko, Mercy, Moira, Pharah, Sombra, Lúcio, Freja, Juno, Wuyang, Echo):** **two directs (250) kill, and so does direct + mine (245)**, the safer choice here because the mine is a more forgiving hitbox than a second direct (Spilo: "if this was Moira, if this was Sojourn, Kirico, 225, then you would go one, two, because that mine is a much more forgiving hitbox"). **Trap (100) + one direct (125) = 225** is also exactly lethal, and mine-recycling players are chaining exactly this breakpoint against the 225-HP bracket since it's the largest cluster of meta heroes.

**250 HP (the largest bracket: Ashe, Cassidy, Genji, Hanzo, Soldier: 76, Junkrat mirror, Venture, Emre, Shion, Sierra, Ana, Baptiste, Illari, Mizuki, Lifeweaver, Zenyatta):** **two direct hits (250) kill**, so go double direct rather than spending a mine on a lone target (Spilo: "she's 250, so you need two directs"). **Direct + mine (245) leaves them on 5.** In practice: **grenade → mine → melee (the "one-shot combo")** is the kill pattern Spilo and Kajor both drill, because melee (40) closes the exact gap that direct-plus-mine leaves open at 250, and it comes out fast enough (shoot → mine → melee, all before the mine's own knockback registers) to beat most escape cooldowns.

**Trap changes the math everywhere it lands.** Spilo: "it's going to change break points with 225 where a trap target only needs one frag to be able to get the kill... and then likewise for this one, it's the 120 plus there. You need five damage with the trapped on 225." Trap (100) + one direct (125) = 225, exactly lethal on 225, and on 250 it turns direct + mine (245) into a kill, and it removes the target's ability to strafe-dodge your next shot, which is most of why point-blank Junkrat duels are unwinnable for the other hero.

**Global anti-heal note:** every hit you land already suppresses incoming healing 30% on non-tanks for its duration; since Junkrat's kit is almost entirely burst rather than DoT, this matters less to him than to poke heroes, but it does mean a grenade that doesn't quite kill still meaningfully delays the target's next heal tick: worth factoring when deciding whether to commit the mine or hold it for the follow-up duel.

**Vs. tanks:** direct hits into shielded/armored tanks lose value fast (armor mitigation plus the 40% ult-charge/perk-progress penalty for tank damage), so mine and trap are primarily zone-control and mobility tools against tanks, not kill tools: the exception is finishing a tank already below the tire or mine threshold, where RIP-Tire's raw 600 (or 300 with Nitro Boost) still matters.

### Macro playstyle

**First-fight setup, and the off-angle timing rule.** Time your one-shot combo and any kill-zone off-angle to the moment your team's tank commits, not before. An off-angle only works while your team is actively applying pressure: the instant they start shooting is what forces the enemy to split attention between the frontal fight and whatever angle you're holding, which is what turns a Junkrat sitting alone in a side room into real pressure instead of a free kill for whoever finds him first. Kajor's Antarctica/Esperança examples both hinge on engaging the instant the tank commits, because an early isolated push just dies to the enemy's full cooldown kit with nothing to punish. Pre-place a mine or trap before the fight starts if the map allows it (Kajor: "use a mine just before you tire so that after your tire finishes you effectively get three mines; same thing when rolling out at the start of attacking rounds").

Junkrat's role in the formation is **zone denial, not spam DPS.** Spilo's core thesis: "basically what happens with Junkrat now is about finding your little kill zones, your little squares where nobody wants to go... think of Junkrat as the ultimate zone-control character. Either he's deadly here or he'll find a small space with which to apply pressure." You are not there to out-damage a Soldier: 76 on an open sightline: you will lose that fight, badly, because your projectile is slow and telegraphed once the enemy knows you're there. You are there to make one room, corridor, or off-angle unplayable for the enemy team, forcing them to reroute or trade cooldowns to dislodge you.

**Two flowing playstyles within a single fight (Kajor):** (1) **Spam/softening**: pre-fight, hit the enemy front line from a safe angle to force early cooldowns and chip damage, especially against low-mobility comps that can't punish the angle. (2) **Explosive duelist**: once the fight breaks out, or against mobile comps that can punish sustained spam, switch to close-range engage: mine in, land the combo on an isolated target, retreat. You will move between these two modes multiple times per fight; neither is "the" Junkrat playstyle.

**Reading when attention is elsewhere is the core off-angle skill on this hero.** Kajor's "How The #1 Junkrat Has NO Counters" breakdown of Vulture/Gorkmeister, one of the highest-rated Junkrat one-tricks in the analyzed footage, identifies the single pattern that separates a top-end Junkrat from a spam-bot Junkrat: reading *when attention is elsewhere*, not just tracking cooldowns. Vulture's assassination timing repeatedly keys off a visual cue, a tank retreating, a squishy starting to rotate, an enemy team fully engaged with someone else's flank, and he takes the kill exactly then, on the logic that "if you are a flanker and want to go on the attack, you usually do so right after your tank enters, because everyone will be looking at your tank, not at you." He extends the same idea to traps: rather than reflexively trapping the nearest choke, he places traps in "unorthodox positions you'd never think to walk into," predicting an enemy's most likely retreat or flank path several seconds ahead of them actually taking it: the trap isn't there to stop damage, it's there to remove a strafe option the instant a duel starts, since a rooted target cannot dodge the follow-up nade. Multiple spectated games show him deliberately giving up an available, technically-correct spam position in order to control a *better* space instead: the lesson being that "an available angle isn't automatically a good angle" if it doesn't set up the next kill window.

**Trading cooldowns and ult economy.** Every mine and trap you throw is either area denial or a kill tool: never throw them reflexively. Spilo's repeated correction to the coached players: "you don't need to use double mine there" and "trap has to fortify your lane": a trap thrown blind into open space with no plan is wasted value; a trap thrown to cover your own retreat or lock down the one approach to your kill zone is what actually wins the room.

**Grouping vs. flanking.** Against low-mobility comps (no dive, few dashes), you can afford long, hard splits from your core: there's nothing to punish the split. Against dive, do the opposite: stay closer to your team, because you have almost no self-peel once your mine charges are spent, and becoming the dive target with no escape left is how Junkrat games are lost.

**Playing won vs. lost fights.** Won: push the angle forward, keep applying pressure from the space you already control: "everything else from here on is gravy," in Spilo's words, meaning don't overextend chasing a highlight kill once you've already won the exchange. Lost: back off and hold the choke you still control rather than dying to contest a room you've already lost. Spilo repeatedly flags "better to back off than die... better to hold the lane" as the correct read when a duel is going badly.

**Your pick dictates teammates' positioning.** A Junkrat holding a small room or off-angle absorbs enemy attention and cooldowns that would otherwise go into your front line, which is what lets your tank push. Communicate your kill-zone location explicitly. Spilo's coached VOD repeatedly shows teams failing to capitalize on space the Junkrat player already created because nobody rotated into the gap.

### Micro playstyle

**Aim is projectile leading, not tracking or flicking.** Lead the arc, account for velocity decay on later bounces, and, critically, vary your blind-spam trajectories. Kajor's specific technique: when spamming into a room you can't see into, "subtly change the angles... shoot one here, then shoot one at the ceiling, then shoot one over to the right... if you're shooting like one here, one here, one here, then it's like all bouncing around the room": repeating the identical trajectory lets the enemy identify and dodge the one deadzone; varied trajectories make even good players walk into a bomb.

**The one-shot ("onot") combo, exact sequencing.** Grenade → mine → melee, executed fast enough that the melee lands before the mine's own knockback/boop animation even registers (Spilo, watching a player land it: "you're shooting, mining, and meleeing before the boop from the mine even registers"). This is the mechanically optimal 250 HP kill when you can't trust two clean directs: direct+mine (245) undershoots by 5, but direct+mine+melee (285) clears every 250 with room even for a partial-splash miss on the direct.

**Two flavors of the combo (Kajor):** **defensive**: relies on corners and extreme close range, used to threaten anyone who peeks or jumps you (this is exactly why peeking Junkrat is dangerous even when you think you have the angle); **proactive/aggressive**: you use a mine to close distance first, then land the combo on an isolated target, with an escape already planned (typically cover) since you won't have a mine left to escape with.

**Mine as pure defensive-evasion tool, not just offense (Awkward's spectate commentary on the same player, separately verified footage):** against dive comps stacked with mobile counters (Echo, Cat/Ants-style hitscan, Mercy pocket), a strong Junkrat treats his mine charges as an escape resource first: using one mine purely to gain distance or vertical separation from a diver, holding the second in reserve rather than always spending both on engage. The clearest example: getting knocked airborne by an enemy ability and using a mine mid-air purely to cancel the displacement and land safely, then immediately re-establishing a trap at the chokepoint the diver just came from. This reframes "2 charges, 7s CD" from a pure damage economy into a peel/reposition economy that should be tracked the same way a Sombra tracks Translocator uptime.

**"DPS over support" trade logic (Awkward, quoting the same top Junkrat's philosophy):** when a duel is winnable but costs your own life either way, prioritize trading into a support over a fellow DPS: a support that dies can neither heal nor deal damage for the rest of that fight window, while a DPS death only removes damage. This is a genuinely different heuristic from the "shoot what's easy" targeting logic used by ranged heroes and is specific to Junkrat's all-in duelist identity: since his combo usually forces a genuine trade rather than a free kill, the trade's value should be judged by what the enemy team loses, not just by what's easiest to hit.

**Movement tech.** Mine-jump for extra momentum on rollouts (Kajor's "bronze-level tip," still correct and still universal because of the fixed 45° launch angle). Chain: mine before tire so the tire's 10 s duration doubles as your second mine's recharge window, netting effectively three mines available by the time the tire ends. Jamming RIP-Tire against a wall at launch produces no sound, delaying the enemy's read on timing and direction (Kajor).

**Reload discipline.** 5 nades, 1.5 s reload: don't walk into an engage on 1–2 nades. The Specialist passive (1.5× reload speed for 3 s after a kill, refreshed by further kills) means chaining eliminations effectively removes reload as a constraint; outside of kill chains, reload proactively in the lulls between spam volleys, the same way you'd manage Ashe's magazine.

**Melee cancel.** The one-shot combo depends on melee input landing before the mine's boop animation completes: this is a hard-input-speed skill, not a scripted cancel, and it is the single highest-value mechanical rep to drill.

### What to DO

- Time the one-shot combo, and any off-angle kill zone, to the moment your team's tank commits: this is what forces the enemy to split attention, converting an isolated position into real pressure instead of a free kill for whoever finds you first.
- Prioritize proximity over range on every engagement decision: find the small room, not the long sightline.
- Vary blind-spam trajectories inside contested rooms; never repeat the same bounce path twice in a row.
- Pre-place a mine before rolling into an attacking round and before popping RIP-Tire, to bank a "third mine" off the recharge timer.
- Use trap to fortify a lane you're already holding (cover your own flank/retreat), not as blind reflexive spam into open space.
- Protect your own body with RIP-Tire first: drive it to kill whoever is about to kill you, not blindly toward the backline.
- Take Frag Cannon by default; switch to Mine Recycling specifically against comps stacked with 225 HP mine-comboable heroes.
- Back off from a losing duel rather than committing further resources: "better to back off than die."

### What to AVOID

- **Spamming a long, open choke from range**: the single most common plateau mistake, a direct holdover from Overwatch 1 that no longer works because of the slow arc, splash falloff, and shrinking post-bounce radius.
- **Spending the mine on a lone 250 HP target**: two directs (250) kill it and direct+mine (245) doesn't; going for the combo reflexively against a target you can two-tap wastes a cooldown and telegraphs your position for nothing.
- **Throwing mine or trap on cooldown with no plan**. Spilo's most frequent coaching correction; every charge should answer "what does this accomplish" before it's thrown.
- **Jumping with Bomb Voyage just to spam**: you're airborne and exposed for marginal attack-speed value; Jessy: "I'm not jumping up just to spam."
- **Driving RIP-Tire into the open away from your body**. Spilo: "the biggest mistake people make with rip tire... they will rip tire away from their body" instead of using it to answer the threat actually killing them.
- **Popping RIP-Tire too early**, before the enemy team has committed: an uncommitted enemy has full cooldowns and attention free to delete the tire before it detonates; wait for both teams to be locked into the fight.
- **Taking Mine Recycling as a default**: it's a trap pick (no pun intended) against comps you can't reliably combo-kill; Frag Cannon's consistency gain is broader value more of the time.
- **Holding a long open sightline "because it's an angle"**. Spilo explicitly downgrades this: an available angle is not automatically a good Junkrat angle if a hitscan hero would do the job better from the same spot; Junkrat's value is in enclosed spaces specifically.

### Matchups

**DPS duels you win:** Tracer only if you play your grenades around her Blink and Recall (otherwise she is the better duelist, and Spilo names her on tight "Tracer maps"), Genji-in-the-open (his dash doesn't remove the root from Steel Trap, and up close your mine+melee combo out-times his burst), Ashe/Soldier once you close distance (their falloff-free hitscan advantage evaporates inside your kill radius). Cassidy is the exception: with Flashbang into shots he wins the mid-to-close range you want, and only loses at long range where you can spam freely (JESSY, older guide). Spilo's blunt framing: at short range, "not Reaper, not Bastion, not Torbjörn... not even close": nobody in the DPS or support cast matches Junkrat's point-blank output.

**DPS duels you lose:** any Sharpshooter (Widowmaker, Ashe, Hanzo) that keeps you at range and outside your effective radius: Ashe is one of your best *counter targets* only once you've closed distance; from range, the matchup inverts and she wins comfortably. Widowmaker and Pharah are threats you play around, not targets you beat: both hard-counter you from range, so fight from enclosed rooms and only go for them when they are distracted or you reach them on a flank. Kajor's rule, from his Hanzo section on long poke maps: "you generally don't win the Widow duel from afar either: Sonic the Widow and line up your arrows, or Sonic the Widow and take angles around her where she's not looking."

**Tanks:** you struggle to punish shielded frontline tanks directly (armor mitigation, low ult-charge return), but your mine and trap remain strong zone-control against dive tanks specifically. Winston and Ball routes are exactly what Steel Trap deters, and a well-placed mine denies the exact chokepoints dive tanks want to use for engage.

**Supports to track:** Baptiste's Immortality Field is a hard counter to RIP-Tire until it is used or destroyed; Lifeweaver can pull a trapped target free. Zenyatta is dangerous if he catches you in open space at mid-range, but loses hard up close; Mercy's value is mainly enabling a flying pocket that stays outside your reach.

### Synergies

**Winston (+1.2%):** his dive creates exactly the chaotic, close-range brawl your Frag Launcher and mine want; he also draws attention away from your off-angle so you can spam or combo uncontested.

**Jetpack Cat (+0.7%):** shares your short-to-medium engagement range and creates simultaneous close-range pressure, compounding the "which of these two do we deal with first" problem for the enemy backline.

**Anti-synergies on your own team:** heroes that want you holding long sightlines with them (long-range poke comps built around Widowmaker/Ashe/Hanzo) waste your kit: you're the one hero in that comp who should be doing something completely different (short off-angles), and coordinating that with a poke-oriented team requires explicit communication or you end up spamming a sightline you can't win, exactly the mistake flagged above.

### Maps

**Best:** maps with tight, enclosed rooms and short sightlines near objective. King's Row (first point Hotel interior is Kajor's textbook example: "if anyone dares to walk into a hotel they insta die to your one shot"), Ilios-style compact chokes (Spilo's examples of small killboxes), Hollywood/Route 66-style close third points. Push and Hybrid maps with tight mid-fight rooms reward the zone-control playstyle far more than open Escort/Control maps do.

**Worst:** long-sightline poke maps. Junkertown, Havana, Circle Royale-style layouts where the enemy simply outranges you and your projectile arc has too much travel time to land consistently. Kajor: "on Long ranged Maps like Junkertown, Havana or Circle Royale the key is short sightlines... most of the time you just don't win the Widowmaker duel from afar."

**Per-mode notes.** Control maps' compact point rooms suit the zone-denial kit well. Escort/Hybrid maps vary wildly by section: first-point chokes are usually strong, later open points often are not, so expect to change playstyle map-section to map-section rather than holding one plan the whole match. Flashpoint's varied, often-open map geometry (New Junk City, Suravasa, Aatlis) demands more proactive gap-closing since you can't rely on a single static kill zone for the whole point; Spilo's coached VOD flags exactly this adjustment need on Flashpoint-style open ground.

### Tricks & tech

- **Blind-spam trajectory variation** inside rooms you can't see into: vary bounce paths so the enemy can't pattern-match and dodge the "safe" spot (Kajor).
- **Mine-before-tire chaining**: throw a mine, then RIP-Tire; by the time the tire's 10 s duration ends, that mine charge has recharged and your second mine is close behind: effectively three mines available across the sequence (Kajor).
- **Wall-muffled RIP-Tire launch**: driving the tire into a wall at the start of its run produces no audio tell, delaying the enemy's positional read (Kajor).
- **Pre-throw trap into your own landing spot mid-air** on a rollout, so it's already armed the instant you land (a technique the Spilo VOD's chat specifically calls out: "throw it up a bit so you land first... throw your trap in the air where you're landing and then you land").
- **Grenade-mine-melee input speed**: the one-shot combo's threshold is landing the melee before the mine's boop animation completes: a pure execution skill worth isolated practice.
- **Camp your own tire body**: since many opponents instinctively hunt for Junkrat once the tire is active, staying near your last position and letting them come to you (rather than chasing the tire visually) sets up a counter-punish (Aquamarine).

### Ult usage

RIP-Tire costs **2100** and, remembering the tank-damage 40% ult-charge penalty, farms fastest off squishy damage rather than tank poke: so don't burn your clip into a shielded tank expecting fast ult return. Charge economy favors the aggressive/duelist playstyle because direct hits and mine/trap kills build charge far faster than splash chip.

**When to pull it.** Kajor's timing rule, reinforced by "simpul" in the transcript: pull the tire once *both* teams are already committed and engaged, not before: an uncommitted enemy has full attention and every cooldown free to delete the tire instantly, netting you a minor pick instead of the multi-kill or space-creation the ult is capable of. An early tire "buys you very little time... doesn't maximize the amount of time you took off the clock."

**Protect your own body first.** Spilo's correction to the common mistake: don't drive the tire away from yourself hunting a flashy backline kill: drive it toward whoever is actively threatening you, because it's the single most reliable way to extract value (you kill the threat, you live) rather than gambling on a distant, well-defended target.

**How it loses value.** Against mobile dive tanks at full health, the tire alone often can't finish the job and the post-detonation window leaves you exposed: accept the trade rather than forcing a bad angle. Nitro Boost trades raw kill power (300 vs. 600) for survivability against reactive hitscan players who snipe tires on sight; take it once you're facing lobbies that consistently shoot tires down before they detonate.

**Combo/bait usage.** RIP-Tire doubles as a zone-denial and map-control tool independent of getting a kill: driving it into a key flank or high-ground route can deny that space for the full duration even without landing damage, which is legitimate value at any rank.

### Learning path

1. **Drill the grenade-mine-melee timing** in the practice range against a stationary 250 HP bot until the melee consistently lands before the mine's boop animation completes: this is the highest-leverage single mechanical rep in the kit.
2. **Relearn your breakpoints explicitly**: two directs (250) kill 250; direct+mine (245) kills 225 but leaves a 250 on 5. If you're still playing off the old "combo one-shots everything" assumption, you will whiff kills that should have been guaranteed.
3. **Practice deliberate trajectory variation** when blind-spamming a room: force yourself to consciously change bounce angle on the 2nd and 3rd shot rather than repeating the first.

**Measurable benchmarks:** (a) land the full grenade-mine-melee sequence on a moving target 7/10 tries in the practice range; (b) in a full match, count how many engagements you start from an enclosed off-angle vs. an open sightline: target >80% enclosed; (c) track mine/trap "wasted" throws (no damage, no zone-denial purpose) per game and drive that toward zero.

**Common plateau.** Players stuck in Gold/Plat overwhelmingly keep the Overwatch 1 habit of spamming long, open sightlines because it still generates hit-markers and feels productive. Spilo's coached-VOD verdict on exactly this pattern: "sure, you're getting shield hit markers, but there's no lethality really from here. It's just total RNG." The fix isn't more aim practice, it's spatial: consciously hunt for the smallest room near the fight and re-anchor there before every engagement.

## Mei

**Specialist · area-denial Brawl · 0–12 m beam band with an unlimited-range secondary · A tier, 52.5% win rate over 102,975 tracked matches at 8% pick rate (counterwatch.gg, updated 1 Oct 2026).**

Mei is the only Damage hero whose primary output is *terrain*. Her statline says it plainly: 15.3 kills and 7.0 deaths per 10 minutes against a Damage-role average of 16.3 / 7.8, but **5.5 assists per 10 minutes against a role average of 1.6**, on 7,069 damage against an average of 8,134 (counterwatch.gg). She does less damage than almost every DPS and is present for far more kills than any of them. Everything below follows from that: you are paid for denying the enemy the choice of where and when to fight, not for the freeze duel.

### Kit — exact numbers

| | Value | Non-obvious rules |
|---|---|---|
| **Health** | 300 (no armor/shields) | Behind only Bastion's 350 among non-tanks, level with Torbjörn's 225+75 — and unlike his it is all plain health, so enemy beams do full damage to every HP |
| **Endothermic Blaster (primary)** | 5.5 dmg × 20 ticks/s = **110 DPS** (90.58 with reload), **12 m** range, 40 m/s projectile speed, 0.55 m radius, no spread, **no headshots**, 140 ammo (7.0 s continuous), 1.5 s reload | **Beam**: pierces heroes and ignores Defense Matrix, Kinetic Grasp, Deflect and Javelin Spin, but is **blocked by barriers** (Rein, Sigma, Zarya bubble, Winston dome). Deals **30% less to Armor** (77 DPS). It is a projectile beam, at 12 m the frost takes 0.3 s to arrive, so you lead. Applies **−30% move slow for 1.3 s**, refreshed not stacked, on the first tick; affects base move speed only, never movement abilities |
| **Icicle (secondary)** | **85 body / 170 head (×2)**, 1 shot per 0.8 s (0.4 s cast + 0.4 s recovery), **10 ammo per shot** (14 per magazine), **115 m/s**, 0.195 m radius, **no damage falloff** | Eaten by Defense Matrix, reflected by Deflect, stopped by Doomfist's Power Block. **Recovery is cancelled by quick melee.** With 1–9 ammo left, the next icicle still fires at full effect before the reload |
| **Cryo-Freeze** | **12 s CD (starts when the block ends)**, 62.5 HP/s, **250 total** over the 4 s max, 0.44 s minimum, 0.24 s recovery, restores **15 ammo/s to a cap of 60** | Invulnerable + *unstoppable* + *transformation*: immune to damage, Displace, EMP hack, Hinder, Knockback, Sleep, Stun and Tether, and clears all cleansable debuffs (burn, anti-heal, slows). It is a **physical LOS blocker both ways** — allies cannot heal you through it, and it eats Self-Destruct / Earthshatter / Hook for anyone hiding behind it. It **contests but does not capture** objectives. Can be **lifted by an allied *or enemy* Petal Platform** |
| **Ice Wall** | **12 s CD (starts on cast, not on wall death)**, **5 pillars × 250 HP = 1,250 HP**, 8 m wide, **4.42 m tall**, 5 s duration, 0.5 s recovery, 25 m placement range | Rotate perpendicular/parallel before confirming. **Destroyable by you at any time, including while dead.** Pillars are independent: with one broken most heroes squeeze through, **Reinhardt and D.Va's mech cannot**. World-anchored — a wall placed on a payload stays floating where you put it. Destroys breakable fences. You cannot melt it while stunned. Lifeweaver's Tree of Life destroys pillars it is placed on and blocks them from rising |
| **Blizzard (ult)** | **1925 charge**, 0.4 s throw, 20 m/s arcing projectile, **10 m radius**, 4.25 s, 20 DPS (**85 total**), slow **−50% on the first tick then −25%/s, capped −75%** | Freeze progress: **50% on first tick, +25%/s; at ≥100% the next tick freezes → ~2 s in, frozen for 2.25 s.** Beaming a target inside it accelerates freeze progress. AoE is **line-of-sight from the drone** and blocked by terrain — but **pierces barriers, payloads and Ice Wall** (yours and theirs). The throw is a projectile: **Defense Matrix and Kekkai Sanctuary eat it, Deflect reflects it**, Amplification Matrix doubles everything it does. Once landed the drone is indestructible — **only Sombra's EMP removes it**. Freeze is a stun: it interrupts channels and is removed by Greater Cleanse (Suzu) |
| **Specialist passive** | Elimination → **reload 1.5× faster (1.5 s → 1.0 s)** for 3 s, refreshed by further elims | Indicator right of the crosshair |

### Perks

**Minor. Glacial Propulsion (78% pick, owperks.com)**: double-jump spawns an ice pillar that launches you **~6.5 m** (vs 5.39 m from wall+jump), 10 s CD, usable while airborne under 3 m, not blocked by Hinder. Since Oct 2025 it **no longer shares a cooldown with Ice Wall**: that is the whole argument. Default pick (Kajor on vertical maps like Gibraltar; KarQ calls it "almost a 100% pick"), because it decouples your vertical mobility from your area-denial cooldown; without it every high-ground rotation costs you a 12 s wall. Kajor switches to Skating Rink on flat maps like Suravasa.

**Minor: Skating Rink (22%)**: allies inside Blizzard get +25% move speed and **50 HP/s**. Over 4.25 s that is ~212 healing across a 10 m sphere. Take it only when your team physically has to walk into contested ground: Push chokes, payload contests, Flashpoint point-flips with a brawl tank who will follow the drone in.

**Major: Deep Freeze (68%)**: continuous primary freezes for **1 s** at **21 ticks (1.05 s) vs Damage/Support** and **46 ticks (2.3 s) vs Tanks**; the counter resets after 0.5 s without a hit, and a target can't be re-frozen without a reset. The 16 Jun 2026 patch raised the non-tank freeze rate 30%. Arithmetic: 21 ticks = 115.5 damage, then a guaranteed icicle headshot inside the 1 s window (0.4 s cast) = **285.5 total**: every non-tank without armor at 285 HP or below dies from full health to one uninterrupted beam-and-tap. The tank number is a trap: 2.3 s of beam into a tank is ~253 damage at 40% reduced ult charge.

**Major: Cryo-Storm (32%)**: Cryo-Freeze slows and deals **70 DPS in a 4.5 m radius**: up to **280 damage** dealt while you are invulnerable.

**Decision rule:** Deep Freeze against poke comps, where your fights are 1v1s on an off-angle and the 285 combo converts a duel into a pick; Kajor calls the major genuinely contested and takes Cryo-Storm against dive comps (Winston, Genji) where you won't land freezes anyway. Cryo-Storm against brawl tanks that stand on top of you (Reinhardt, Mauga, Junker Queen, Roadhog) and on Push/Escort chokes where the enemy cannot simply walk 4.5 m away without giving up the objective: there it turns your defensive cooldown into free damage and a second zone. KarQ rates Deep Freeze "really good" and takes Cryo-Storm into Orisa or any tank with an unstoppable that denies the freeze.

### Damage breakpoints

Beam ticks are 5.5 each, so "add N ticks" = N × 0.05 s of held primary.

- **175 (Tracer):** icicle headshot is 170: **5 HP short, by design.** One beam tick before or after the icicle closes it. Two body icicles (170) also fail. Never trust the flick alone.
- **225 (Pharah, Widowmaker, Sojourn, Sombra, Freja, Mercy, Moira, Kiriko, Wuyang, Jetpack Cat):** headshot + **10 ticks (0.5 s)**. Or body icicle + 0.64 s of beam. Or two body icicles + 10 ticks.
- **250 (Ashe, Cassidy, Genji, Hanzo, Soldier: 76, Junkrat, Venture, Anran, Emre, Sierra, Shion, Ana, Baptiste, Zenyatta):** headshot + **15 ticks (0.75 s)**, or three body icicles (255) across 2.4 s, or 2.27 s of pure beam.
- **275 (Reaper, Vendetta, Symmetra):** headshot + **19 ticks (0.95 s)**, or headshot + body + 4 ticks.
- **300 (mirror Mei, Torbjörn):** **two headshots (340)**, or headshot + 24 ticks (1.2 s).
- **Deep Freeze line:** 21 ticks (115.5) + freeze + headshot (170) = **285.5**: kills everything through 285 HP, leaves a 300 HP target on 14.5.

**Into tanks (5v5 Role Queue HP), continuous beam, no healing:** Roadhog 750 → 6.8 s; Reinhardt (400 + 300 armor) → 7.5 s; D.Va (350 + 325 armor) → 7.4 s; Orisa (300 + 300 armor) → 6.6 s; Zarya (325 + 225 shields, shields take full beam damage) → 5.0 s. Your magazine is 7.0 s. So "one full mag ≈ one tank": and it is the **worst ult economy in your kit**, because damage to tanks yields 40% less ult charge and perk progress. Beam the tank to apply pressure and deny space, not to farm.

**Anti-heal:** the global −30% healing-received passive is applied by *every* beam tick, 20 times a second, through Defense Matrix, through Deflect, and **through multiple bodies at once** because the beam pierces. That is why the correct beam target in a stalled brawl is often the *line* of enemies behind the tank, not the tank: three people healing at 70% while you hold left click is a bigger swing than 110 DPS into 550 effective HP.

### Macro playstyle

**Hold the soft off-angle, and only cash it in once your team is pressuring.** You are the second frontliner, stationed on a soft off-angle 10–15 m off your tank: close enough that your wall lands where the fight actually is, far enough that the enemy tank has to choose between your team and you. Never a hard flank: your mobility is a 10 s pillar and a 12 s wall, and a Mei who is 30 m out of position has taken her wall out of the fight. Like every off-angle, this one only forces a response while your team is actively pressuring the enemy at the same moment: the trigger to commit your wall or beam from it is the moment your team starts shooting, not a distance or a timer. That's what turns the position into a real Positional advantage instead of a lone body the enemy answers for free, and it's also why Gefest's "positional/verticality wall" pattern (walling yourself onto an angle nobody pre-aimed) wins the opening exchange: the surprise only matters if your team is already making the enemy choose where to look.

**Ice Wall is the job.** 5 s duration on a 12 s cooldown is ~42% uptime of player-authored terrain: the highest-uptime map-editing tool in the game. Four tests before you press it (Kajor's framing): *timing*: can my team act on this right now, or is the enemy Reinhardt still holding a full shield? *Isolation*: which two enemies stop seeing each other? *Target priority*: after the split, who do I actually kill? *Space*: does this hold the angle I am standing on? The commonest low-elo failure is a technically correct wall thrown 3 s before the team is in position, which is just a free 1,250 HP punching bag.

Gefest (coach) organizes the same decision into a cleaner four-type taxonomy that maps directly onto Kajor's four tests but is worth knowing by name, since creators use these labels interchangeably: **split wall**: bait an enemy (ideally an immobile one, or one who has already burned mobility to overextend) into your team's effective range, then wall behind them to cut off support from their own team; works best paired with an enclosed choke, since a wall across a doorway or corridor denies 100% of their retreat rather than a partial line-of-sight cut in open ground. **Active-angle denial**: when there's no clean split available, wall off whichever single enemy currently poses the most burst threat (a Widowmaker, Hanzo, Ashe on an angle, or a flanking Tracer/Sombra) purely to remove them from the fight for the wall's duration; this also covers denying ultimates outright (Reinhardt's Shatter, Baptiste's window, Illari's Captive Sun: a wall thrown in front of any of them buys several seconds of the ultimate's duration for nothing). **Rotation/spawn-protection wall**: thrown *before* the fight starts, not during it, specifically to block enemy pre-fight poke and let your own team close the distance safely; the tell that distinguishes it from the other types is timing (pre-engagement) rather than target. **Positional/verticality wall**: used purely to get yourself (or occasionally a teammate) onto an unexpected piece of high ground for an off-angle, independent of splitting or denying anyone; Gefest's example shows a Mei skipping the "expected" rotation route entirely by walling herself up and over, arriving at a angle nobody had pre-aimed, which wins the opening exchange of the fight before either wall type is even needed.

**Isolating the enemy tank** is the highest-value pattern and the reason your duo win rates are what they are. When their tank steps past their supports, drop the wall perpendicular *behind* them, between tank and backline. Two things happen: the tank eats your team's full output with no healing, and the supports must reposition or break 250 HP of pillar. A partially broken wall is a one-way door, squishies fit, **Reinhardt and D.Va's mech do not**, so the tank stays boxed even after your team has chewed a pillar. Against tanks with vertical escape (Winston, Wrecking Ball, Doomfist) skip this entirely and go hold an angle instead; walling a hero who jumps over the wall is a donation.

**Then decide who dies.** Walling off Orisa does not oblige you to shoot Orisa. If she is unkillable behind Fortify, turn around and walk into the three squishies you just cut off: your beam pierces all three and your ult charges off all three.

**Trading cooldowns:** Ice Wall and Cryo-Freeze must never be down at the same time. Because Cryo's cooldown starts when the block *ends*, and Wall's starts on *cast*, the natural cycle is wall → aggress → let the wall break/expire → Cryo as the answer → wall is back by the time you exit. Do not open aggression with a wall if Cryo is down; you have no exit.

**First fight:** walk main with your tank and look for a wall on an overextended enemy tank. Use the first 30 seconds to learn whether they have a hero who ignores walls (Pharah, Echo, Juno, Winston, Ball). If they do, abandon the tank-walling plan immediately and take the off-angle their DPS wants.

**Won fights:** push your wall forward to cut the respawn path, not backwards. **Lost fights:** do *not* burn Cryo to survive 4 more seconds in the open: 250 restored HP is 250 more HP of enemy ult charge and several seconds of delayed respawn. The single exception is contesting: Cryo contests the objective without capturing it, so ice-blocking on the point to deny a Control/Push tick while your team respawns is correct even though you die after. Stagger discipline matters more for you than for most DPS because your 300 HP and two escape tools will keep tempting you into fights your team is not in.

**Your pick dictates teammates' positioning**: tell them. A wall changes their sightlines as much as the enemy's; the wall that saves you from Reaper can also cut your Ana off from your tank. Call walls before you throw them, and melt them (ability key again, *even while dead*) the moment they hurt more than they help.

### Micro playstyle

- **Mode switching.** Under 12 m, primary always: 110 DPS beats 106 DPS of icicles and it cannot miss, cannot be deflected, cannot be matrixed and applies slow plus anti-heal. Beyond 12 m, icicles only. The single exception is a Tracer standing in your face: 170 to the head beats 1.6 s of beaming a blinking target.
- **Leading.** Both weapons are projectiles. The beam at 40 m/s needs visible lead at the 12 m edge; the icicle at 115 m/s is *faster than Hanzo's bow* and needs lead only past ~20 m. Keep the crosshair at head height and two-tap; the icicle's fat 0.195 m radius rewards a lazy flick more than most projectiles.
- **The icicle melee cancel.** Quick melee stops the 0.4 s post-shot recovery, so icicle → melee is strictly faster than icicle → wait when an enemy is in melee range, and it lets you start a beam or a wall sooner.
- **Reload discipline.** 140 ammo is 7 s of beam or 14 icicles; a 1.5 s reload in a brawl is a death sentence. Reload behind every wall you throw, and remember **Cryo restores 15 ammo/s to 60**: a full 4 s block is 43% of a magazine refilled *while invulnerable*. Blocking to reload is free; reloading in the open is not. If you have 1–9 ammo, fire the icicle first: it comes out at full damage before the reload.
- **Cryo as a bait, not a heal.** Its best use is eating a specific cooldown: a Widowmaker headshot, Ana's sleep or nade, Ashe's dynamite, Roadhog's hook combo, a Pulse Bomb, D.Va bomb, Doomfist punch. Almost every hero who can kill you needs one specific button to do it; make them spend it on a 0.44 s block. Use the "Cryo-Freeze cancel input" and "Hold to use" hero options to get out in the minimum time: 0.44 s in, 0.24 s recovery.
- **Wall micro.** Rotate before confirming: perpendicular to seal a doorway, parallel to run a 8 m blinding wall *along* a sightline. Place it at your feet and jump for 5.39 m of instant high ground; with Glacial Propulsion, double-jump for ~6.5 m and keep the wall. Rising pillars carry heroes upward: lifting a channelling Mercy out of resurrect range cancels the rez, and lifting an enemy strands them in the open.
- **Peeking.** Corners are your wall cue: the moment an enemy commits around one, the wall lands behind them and they are in your 12 m band with no exit.

### What to DO

- Hold your off-angle until your team starts shooting, then commit the wall or beam from it: taken before that, it's just a body the enemy answers for free.
- Throw the wall on a **cooldown clock**, not on instinct: if a fight has lasted 12 s and you used one wall, you misplayed.
- Beam through bodies. Line up the tank and the support standing behind him and hold left click: you are applying anti-heal to both and charging 1925 twice as fast.
- Open every duel with beam contact for the slow, *then* decide: 21 ticks into the Deep Freeze headshot, or disengage behind your own wall.
- Melt your own wall the instant it blocks an ally's ultimate or retreat: including from the respawn screen.
- Use Cryo to bait, and use the reload/ammo restore it gives you.
- Take the fight your 300 HP wins: a corner, 8–12 m, inside your team's healing range.

### What to AVOID

- **Walling the enemy tank when their tank has vertical mobility.** Against Winston, Ball or Doomfist the wall is a ramp for them.
- **Wall-splitting your own team.** A wall that cuts your Ana from your tank has done the enemy's job.
- **Mag-dumping tanks.** 40% reduced ult charge, ~6 s per tank, and you can't crit with the beam. Pressure, then swap targets.
- **The "freeze duel" identity.** Mei does not stop people any more without the Deep Freeze perk and 1.05 s of *uninterrupted* contact; if you chase somebody sidestepping out of your 12 m band you have already lost the trade.
- **Using Cryo on a lost fight.** Popular, wrong, and it feeds ult charge plus stagger.
- **Wall-riding into the sky for its own sake.** 4.42 m of high ground only helps if it looks into the fight.
- **Assuming your wall protects anyone from Blizzard**: the drone's AoE pierces Ice Wall, barriers and payloads. Only *terrain* blocks it.

### Matchups

**You beat** (counterwatch.gg counter rating): **Mauga (+5.5)**: huge hitbox, no escape, his Cardiac Overdrive can't outheal a wall-isolated dogpile and his lifesteal eats the −30% passive you apply 20×/s. **Sombra (+5.4, rated when she was a DPS)**: your beam pierces, needs no headshot, and ruins her Translocator exit (provisional: pre-rework source). **Roadhog (+4.8)**. Cryo eats the hook combo outright and 4 icicle headshots is his whole pool (provisional: pre-rework source); don't fire icicles into his Trash Compactor (10s, lasts 2s), which absorbs projectiles in front of him. **Sigma (+4.5)**. Kinetic Grasp cannot absorb a beam, and his barrier can't cover a wall-split. **Zarya (+4.6)**: bubbles block your beam and feed her charge, but she has zero vertical mobility and two bubbles on a shared cooldown against your 42% wall uptime; wall her from her team, wait the bubble, then beam.

**You lose to:** **Winston** and dive lead the creator list (Spilo calls Winston dive a soft counter; Awkward found mobile divers "going to be a problem"), and **Pharah (+5.6)** is the standard counter swap teams make against a Mei comp (Kajor). **Jetpack Cat (+5.9)** and **Juno (+5.0)** are counterwatch ratings only; no creator discusses them. For all the flyers the problem is structural. A 12 m beam and a 0.8 s-cycle projectile cannot punish a hero who never touches the ground, the wall gives them cover rather than taking it away, and Blizzard only lands if their mobility is on cooldown. **Widowmaker (+4.3)**: 300 HP dies to two Widow's Bite body shots (150 each; base 120 leaves you on 60); your answer is walls across her sightline, not icicle duels. Among DPS you actively lose to: Cassidy only at his mid-range band (up close Kajor says he struggles, because you Cryo-Freeze his Flashbang), Soldier and Ashe if you accept the fight at 20 m. You beat Genji when he commits into your off-angle (beam pierces Deflect); Reaper and Tracer are close-range duels you can control with Wall and Cryo, but not automatic wins. Junkrat is a listed Mei counter: he spams you from range, so close the gap through cover; you only win once you reach him.

**Tanks:** Reinhardt is the best wall target in the game (shatter is blocked if he's standing on your wall, and the shockwave won't cross it). D.Va's Defense Matrix eats your Blizzard throw and your icicles but not your beam. **Winston soft-counters you**: the bubble blanks your beam at exactly the range you want, his armor blunts your icicles, and he can leave over your wall whenever he likes; do not build your gameplan around walling a monkey.

**Supports who ruin you:** Kiriko, Suzu is a Greater Cleanse and hard-removes Blizzard's freeze from her whole team, but only if timed right: Kajor watched a pro Mei catch all five through it and said it would take "the Suzu of a lifetime"; Lifeweaver, Life Grip can pull a frozen ally out before the headshot, but KarQ tested that Ice Wall and Cryo-Freeze both block Life Grip, so it fails through your wall, and Petal Platform can lift the enemy you were beaming; Juno's speed and Moira's fade/self-sustain (both high-pickrate ban candidates against you).

### Synergies

Statistical duos (counterwatch.gg): **D.Mon 57.9%**, **Torbjörn 57.8%**, **Vendetta 56.4%**, **Symmetra 56.0%**, **Junker Queen 55.5%**.

The mechanism is the same in every case: **a static zone plus an enforced entry point.** Torbjörn's turret and Symmetra's turret nest only produce their full value when the enemy is forced through one door: your wall is that door, and Symmetra's teleporter plus your wall lets a brawl team arrive where the enemy's sightlines don't reach (the strat Backbone rates highly on New Junk City). Junker Queen wants targets who can't retreat from bleed; your wall creates them. Zenyatta discords the one enemy you isolated and has the range to punish everyone on the other side of the wall.

**Ult combos:** Graviton Surge is the cleanest. Blizzard needs ~2 s to freeze and Grav supplies exactly that. Earthshatter, Orisa's Terra Surge and Wrecking Ball's Minefield all work for the same reason (held targets reach 100% freeze progress). Baptiste's Amplification Matrix amplifies everything Blizzard does if the *throw* passes through the window. Your own follow-up matters too: enemies frozen by Blizzard are stunned, and a beam held on them accelerates the freeze and keeps the anti-heal on.

**Anti-synergies on your own team:** Lifeweaver, categorically (Tree of Life kills your pillars, Petal blocks/lifts, Life Grip un-isolates). Barrier tanks who want the choke your wall just sealed. Any comp that needs the map open. Widowmaker/Ashe poke teams, or a Winston/Ball dive that wants to cross open ground fast, since your wall is as likely to cut their re-entry path as the enemy's.

### Maps

**Best (counterwatch.gg win rate):** Hollywood 53.9%, Neon Junction 53.9%, King's Row 53.8%, Antarctic Peninsula 53.5%, Rialto 53.5%. **Worst:** New Junk City 49.7%, Colosseo 49.9%, Ilios 49.9%. **By mode:** Hybrid 53.5% > Escort 52.8% > Flashpoint 51.5% > Push 51.1% > Control 51.0%.

The geometry rule is short sightlines and a mandatory door. **King's Row** is the template: first point defence from the statue courtyard, or attack from the hotel balcony angle, where anyone who comes to contest you, Genji, Hanzo, a flanking DPS, walks into a wall-box and a 12 m beam; the tunnel into second is one long wall-box. **Hollywood** first point funnels attackers through a narrow arch into the set interiors; on attack, wall up to the balconies for an off-angle that looks straight down on the point. **Rialto**, **Dorado**, **Route 66**, **Havana**, **Circuit Royal** and **Shambali** are strong for the same reason: payload corridors with side rooms where every enemy rotation is a 5 s tax. Escort and Hybrid **first and third points are excellent, second points are miserable**: they are open and the defenders hold high ground; Blizzard World's second is the standard example.

**Push:** New Queen Street's mid section is the best wall corridor in the mode (the two main streets when the bot moves up); Colosseo is good and is where the famous wall-to-high-ground play comes from; **Esperança is the worst**: too open for a 12 m hero. **Control:** the enclosed points carry the mode. Lijiang Control Center, Nepal Village and Shrine, Busan MEKA Base, parts of Antarctic Peninsula. Avoid Mei on **Oasis** and **Ilios**, whose open points hand the round to Pharah/Widowmaker and where your wall blocks nothing that matters. **Flashpoint:** Suravasa's palace and temple interiors are good; New Junk City grades badly in the aggregate data but is a specialist pick with Symmetra, so treat the 49.7% as a comp-dependent number rather than a ban.

### Tricks & tech

- **Wall while dead.** The ability key still works from the respawn screen: melt a wall that trapped your team, or leave one standing to stall a payload/point tick after you die.
- **The floating wall.** Placement is world-anchored: a wall dropped on a payload stays hanging in the air when the payload moves. Deliberately make yourself an elevated platform or a roof over a choke.
- **Blind-side Blizzard.** Good players back off the instant they see you hold ult. Throw from behind your own wall or around a corner so the 20 m/s drone lands before they react; the arc lets you place it over cover you can't see through.
- **Lead the drone to the retreat.** The 10 m radius is smaller than it looks; throw where the enemy will be in 1 s, not where they are.
- **Rez denial.** A rising pillar under a resurrecting Mercy displaces her out of range and cancels the channel; a wall between her and the body does the same with line of sight.
- **Fence demolition.** Pillars destroy breakable map fences permanently, which can open a flank or a sightline for the rest of the round.
- **Keybind swap, done right.** Many one-tricks put the icicle on left click for aim muscle memory. It inverts the wall confirmation input: fix it in hero options ("Ice Wall confirmation input: Ability 2 press/release") instead of relearning the wall.
- **Audio.** Cryo-Freeze's shatter is loud and tells the enemy exactly when you are killable again; cancel early at an unexpected moment rather than riding the full 4 s and announcing yourself.
- **Sombra EMP is the only thing that deletes a landed drone**: if they hold EMP, do not spend Blizzard first.

### Ult usage

1925 charge, and your fastest route to it is a pierced beam through clumped squishies, not the tank (40% reduction). Blizzard's floor is genuinely low: **catching one or two people is enough**, especially paired with a wall that removes their escape direction. Hold it when the enemy has Suzu (Greater Cleanse hard-removes the freeze), Immortality Field, Transcendence, or when their mobility cooldowns are all up: the mid-fight throw, after those are spent, is worth three times the opening throw.

It also has a defensive mode that most players never use: when the enemy pops a power-play ult (Trance, Coalescence, Sound Barrier, a nano'd hero), Blizzard both freezes them and denies the follow-up, and a wall thrown in front of the same ult buys 2–3 s of their duration for free while your supports come off cooldown. Where it loses value: airborne enemies (though the vertical column is taller than it looks), D.Va matrix or Kekkai on the throw, Genji deflect on the throw, and any terrain the drone can't see past: it pierces barriers and walls but not map geometry.

### Learning path

Drill in this order: **(1)** wall placement on a cooldown timer in every fight, reviewed in replays with the question "could my team act on this the second it landed?"; **(2)** the Deep Freeze combo: 1.05 s of unbroken beam contact into an immediate icicle headshot; **(3)** the Wall→Cryo cycle so the two are never down simultaneously.

Benchmarks you can actually measure: **eight or more Ice Walls per 5 minutes of contested time** in a replay count; **≥30% critical hit rate on secondary fire** over a session; **deaths below 7.0 per 10 minutes** (the tracked Mei average) while keeping assists above 5.6 per 10: if your damage climbs but assists fall, you have drifted into playing a bad Soldier.

The plateau is universal: players who reach Diamond on Mei use the wall *reactively*: as a panic button or a reflex splitter: and stall there because the wall's value is decided before the fight starts, in where you stood and which enemy you had already decided to isolate.

## Pharah

**Recon** sub-role Damage hero, Dive/Poke hybrid archetype, effectively unlimited engagement range (no damage falloff, 40 m/s projectile with unlimited travel distance). Standing: 51.5% winrate, A-tier, per counterwatch.gg. Pharah is the game's dedicated aerial-denial-immune hero: her value is a function of how much of the map's vertical space she can deny the enemy while staying outside hitscan sightlines, not raw DPS.

### Kit — exact numbers

| Ability | Numbers | Non-obvious rules |
|---|---|---|
| **Recon passive** | Reveals enemies below 50% HP for 3.5s | Timer restarts from your *last* damage instance while they stay sub-50%; no ult charge implication, purely info |
| **Hover Jets** (passive, hold Jump) | 50% fuel/s cost, 45%/s regen after 0.3s delay, ~2.22s empty→full; +30% horizontal speed (nerfed from 40% on 14 Apr 2026); 4.66 m/s vertical climb; 8 m/s slow-fall | Regenerates **only while grounded**; the speed buff does not count toward the global movement-speed buff cap, so it stacks fully with other buffs |
| **Rocket Launcher** | 40 direct + 80 splash (120 total, no headshot mult); splash falls 80→24.6 at 0.8–2.5m blast radius; self-splash 20→6.15; 40 m/s projectile, 0.32m projectile radius; 6 ammo; 1.25 shots/s (0.8s recovery); reload 1.5s animation but ammo is live again after 0.6s | **No distance-based damage falloff** — a hit at 40m does the same as a hit at 4m. Self-knockback caps at 14.2 m/s vs. only 7.5 m/s max on enemies — this asymmetry is what makes rocket-jumping viable. Defense Matrix/Kinetic Grasp/Javelin Spin/Power Matrix/Kekkai Sanctuary destroy the in-flight projectile but the explosion still goes off (splash lands anyway); Deflect reflects it whole. Amplification Matrix boosts total damage only if the *projectile itself* passes through it — splash alone passing through gets nothing |
| **Jet Dash** (9s CD) | 0.85s duration, 20.6 m/s | Horizontal boost in current movement direction (or facing direction if stationary); pure repositioning, deals no damage |
| **Jump Jet** (14s CD) | 8.4m vertical, restores 50% fuel over 0.9s, can overfill fuel for 6s | Getting stunned mid-flight does not interrupt it once activated; horizontal drift is steerable with directional input |
| **Concussive Blast** (8s CD) | 30 damage, **direct hit only, zero base splash**; 8m radius; 60 m/s projectile; 0.16s startup + 0.496s recovery; knockback 31.1 m/s direct / 20.6 m/s splash | Self-boops Pharah with zero self-damage (mobility tool); destroys breakables in radius; projectile can be eaten by Matrix-type abilities (explosion still triggers) or reflected by Deflect |
| **Barrage** (ult, 2200 pts) | 10 direct + 25 splash (35 total) per rocket, no headshot; 30 rockets/s for 2.5s; 45 m/s; 8° spread; self-splash 12.5→3.75; −20% move speed (movement now allowed, added 14 Apr 2026) | Fixed spread pattern per cast, keyed to match-order (1st Barrage ≠ 2nd Barrage pattern); refills fuel and ammo instantly on cast; **cancelled outright by stun, knockdown, or EMP hack**, consuming the charge; total damage window across the full cast: 562.5–2625 to a single stationary target |

### Perks

- **Concussive Force** (minor): Concussive Blast gains up to 30 splash damage (nerfed from 50 on 12 May 2026). Take this over Helix Shields when your team wants Pharah using boops offensively/for picks and environmental kills: it turns Concussive Blast into an actual finisher instead of a pure CC tool.
- **Helix Shields** (minor): converts 125 HP to shields; direct Rocket Launcher hits trigger passive shield regen. Take this into hitscan-heavy lobbies (Ashe/Soldier/Sojourn/Widowmaker) where you need sustain over utility: shields regenerating off your own aggression rewards the poke-and-retreat cycle rather than the boop-heavy dive cycle.
- **Fuel Stores** (major): Jet Dash grants 50% fuel, +100% max overfuel. This is close to a default pick: it directly extends airtime, the resource that determines everything else you can do, and pairs with the rocket-jump→Jump Jet→Jet Dash cycle used to reach the highest sightlines.
- **Rocket Salvo** (major): after any movement ability, next primary fire launches two 30-damage spiraling mini-rockets (nerfed from 40 on 12 May 2026) alongside the main rocket: up to 180 direct damage if everything connects. Take this on maps with tight dive angles or in mirror matchups where guaranteeing burst on a hovering, evasive target (another Pharah, Echo) matters more than sustained uptime.

Decision rule: Fuel Stores is close to mandatory. Kajor's own verdict predates the current roster (he took Sky Spy, cut 10 Feb 2026, and Drift Thrusters, now base kit), but his logic of prioritising the resource-extension pick lands on Fuel Stores; he also took Helix Shields when flanking heavily with no Mercy. For the minor, default Helix Shields against hitscan-dominant comps (extend survivability, poke playstyle); switch to Concussive Force when your team needs pick potential or the map is full of environmental-kill drops (Ilios, Lijiang Garden/Night Market, Rialto). Rocket Salvo over Fuel Stores is a trap unless you're already winning fuel management: you lose the resource that keeps you alive to gain burst you may never land.

### Damage breakpoints

- Rocket Launcher direct hit = up to 120 (40 + 80 splash at the same point). Two direct hits (240) kill any 175–225 HP squishy in 1.6s (limited by 0.8s recovery). A 250 HP tank-adjacent target needs two direct hits (240) plus any splash tick (min 24.6) to finish: effectively "two rockets plus a graze."
- One direct hit (120) alone does **not** kill a 175 HP target outright (leaves 55); it needs roughly a mid-radius splash follow-up (not minimum 24.6, not max 80) to close the gap: this is why Pharah's DPS is described as 150/s while actively firing but only 114/s overall once 0.8s recovery is priced in.
- Concussive Blast alone (30, direct-only without the perk) never kills anything above 30 HP by itself; it's a setup/displacement tool, not a finisher, unless Concussive Force is taken (then up to 60 total on a direct+splash overlap, still rarely lethal solo).
- Barrage's theoretical max (35/rocket × 30/s = 1050 DPS) reaches any squishy's health pool (175–250 HP) in well under half a second of full exposure at point-blank range; at the *minimum* splash-only edge case it takes roughly 0.8–1.1s of continuous 7.5-splash-dmg exposure: the practical range in real fights sits between those extremes, which is why Barrage needs either bad positioning from the enemy or a setup CC (Graviton, Blizzard, Freja's Bola Shot) to guarantee kills rather than just scare damage.
- The global −30% healing-received-on-non-tanks passive triggers off any Pharah damage instance, including splash: meaning even a grazing rocket meaningfully undercuts enemy healer throughput on a trade, which matters when you're poking rather than committing.
- Against tanks: expect 3+ direct hits to meaningfully threaten shields/HP on the 300+ HP tank pool, and remember the tank-damage 40% ult-charge penalty: farming a Reinhardt shield all day builds Barrage far slower than splashing squishies.

### Macro playstyle

Pharah is a split-pressure hero: her entire value is forcing the enemy to either commit resources to anti-air (hitscan attention, cooldowns) or eat continuous splash chip while ignoring her. She does not hold ground or contest chokes directly like a Soldier: she operates a layer above the primary engagement, using altitude as her cover. Her presence dictates enemy positioning: teams facing a good Pharah bunch under overhangs and refuse to group in open sightlines, which your own team should exploit by pushing through the gaps she creates.

**Time your aggression to your team's engagement, not to a clock.** First-fight setup: don't engage before your tank/frontline does. Pharah poking pre-fight softens targets and forces early cooldowns (Matrix, bubbles, Immortality Field) without committing your own kit; once your team's engage draws attention away from you, ramp aggression: this is the single most repeated rule across every high-level Pharah source reviewed (Awkward, Kajor, Isterman all state it independently). The mechanism is the same one that governs every off-angle in the game: height only forces the enemy to split attention while your team is actively pressuring them on the ground, and the trigger to escalate isn't a distance or a feeling, it's the moment your team starts shooting. Escalating before that just hands an unpressured anti-air comp a free target with nothing else to look at, the Positional advantage of altitude with none of the Numbers advantage that makes it pay off. Target priority follows "shoot what's easy": don't drill an enemy Echo or Pharah trying to duel you in the air: that wastes rockets that would otherwise land free splash on grounded tanks/supports. Only engage the enemy flyer if they're being excessively aggressive or you have a clean guaranteed hit.

Won fights: keep pressuring from height, deny stagger space with Concussive Blast, and hunt low-HP retreaters using the Recon passive's wallhack. Lost fights: disengage early via Jet Dash/Jump Jet rather than trading your ultimate charge for a bad Barrage. Pharah dying mid-fight removes your team's entire vertical threat and lets the enemy re-stack their positioning. Respawn discipline: don't solo-return to the fight; regroup with a pocket if one exists, since Pharah unsupported against a coordinated anti-air comp dies fast.

BKAir's correction to the standard "poke, escalate" loop matters when the enemy makes *you* the focus rather than your frontline: if three or more enemies are visibly tracking your position and diving you specifically (a common Diver/Tracer/Moira response to a threatening Pharah), the correct read is not to keep contesting the sky: it's to drop to the ground, use natural low cover, and let your team collapse on the enemies who just spent their attention chasing you. Staying airborne against a team that has committed to hunting you just feeds them a repeated setup; grounding yourself temporarily converts their overcommitment into a free pick for your team, then you can re-take the air once their attention resets.

### Micro playstyle

Aim is almost entirely projectile-leading, not tracking: the 40 m/s rocket speed means leading grounded targets by roughly half a second of their movement at mid-range, more at extreme range. Ability sequencing for maximum airtime: shoot the ground/floor first (self-splash 20 max, cheap since self-damage was halved from 50% to 25% total in the 2023 rework and current self-splash tops at 20), then activate Jump Jet: firing before jumping measurably increases total airtime versus jumping first. The documented height combos from the wiki, timed off ability inputs:
- **22m**: Concussive Blast → wait 0.16s → Jump Jet + hold Jump
- **32m**: primary fire (rocket jump) → wait 0.048s → Jump Jet + hold Jump
- **40m**: primary fire → wait 0.048s → Jump Jet + Concussive Blast simultaneously + hold Jump

Fuel-management detail that separates players who can stay airborne from those who can't (Kajor's guide, quoting a fuel-mechanics breakdown): most of a Pharah's *wasted* flight time isn't spent flying, it's spent in the dead window between releasing Hover Jets and fuel actually starting to regenerate. The fix is deliberate, short, "methodical" taps of Hover Jets rather than long holds or rapid spam: each short tap-and-release banks height while minimizing time stuck in that recharge-delay window. A second concrete rule from the same source: pressing Jump Jet while already boosting upward on Hover Jets nets *less* vertical gain than letting yourself start falling slightly first and then Jump-Jetting from the drop: dropping briefly below your peak before using Jump Jet yields more altitude per fuel spent than chaining it directly off an existing climb. Drill both in the practice range against a moving bot before taking the habit into ranked; several creators reference a dedicated workshop code built specifically for rocket-jump/fuel/aim reps.

Cover discipline is, per multiple sources, the single highest-value skill on Pharah: being a few inches short of cover is the difference between living and dying to hitscan. Treat high ground as a "helipad": land, spam rockets from a covered angle, let fuel/cooldowns regenerate (Hover Jets only regens grounded), then depart again rather than hovering continuously in the open. Reload discipline: since ammo is live again 0.6s into the 1.5s reload, you can cancel via melee or movement ability shortly after that point rather than waiting the full animation out if you need to fire again urgently. Movement discipline: never fly directly above your own team: that's exactly where enemy eyes are already pointed; approach from an angle nobody's currently looking at (a blind spot relative to whatever the enemy team's attention is fixed on), and don't reveal your position by hovering loudly before you need to.

### What to DO

- Escalate aggression only once your team starts shooting, not before: altitude only forces the enemy to split attention while your team is actively pressuring them, so pre-fight is for poke and softening cooldowns, not commitment.
- Fire before using Jump Jet to maximize height per fuel spent (rocket-jump combo).
- Use high ground as a cyclical base: land, regen fuel/cooldowns/HP, redeploy.
- Prioritize whatever target is easiest to hit, usually grounded tanks and supports, over dueling mobile flyers.
- Use Concussive Blast proactively for engage (self-boop into range) and for denying enemy dive ultimates/cooldowns (Charge, Annihilation follow-ups) by displacing divers off your backline.
- Track your own fuel bar constantly; running dry mid-air with no cover below is a guaranteed death.
- Shoot a rocket immediately before casting Barrage: it animation-cancels into the ultimate for a free burst of damage layered onto the opening volley.

### What to AVOID

- Hovering directly above your own team: the exact spot every enemy eye is already on.
- Holding Hover Jets down continuously instead of tapping it; this wastes fuel and telegraphs your position with the audio cue.
- Dueling enemy flyers (Echo, mirror Pharah) with splash rockets that need a hit to matter: you'll burn ammo missing an erratic target while free damage sits on the ground below.
- Casting Barrage the instant it's available: an alert enemy with cooldowns up shuts it down for free; wait until attention/cooldowns are elsewhere, later in the fight than feels natural.
- Taking Rocket Salvo purely for damage without addressing fuel economy first: extra burst is worthless if you can't stay airborne to deliver it.
- Flying to unreachable skybox ceiling heights; it just knocks you back down and wrecks your altitude control afterward.

### Matchups

**Tanks.** D.Va is a **very weak matchup, extreme risk**: her Defense Matrix eats rockets outright and Boosters let her close distance faster than Pharah can reposition; avoid direct engagement, farm splash elsewhere. A concrete pattern for surviving the encounter rather than just avoiding it (Isterman): the moment she commits Boosters into your face, boop her back with Concussive Blast and fly up immediately: repeat the cycle of chip-boop-retreat rather than trying to out-trade her point blank. Reinhardt is **very strong for Pharah, low risk**: grounded, no anti-air tool beyond Fire Strike's arc; the wiki notes Pharah's splash also punishes his shield-huddling team directly, and if he pops Barrier through your rockets that's a cooldown he isn't using to close distance. Doomfist and Hazard are **strong matchups but medium risk**: both threaten a leap into the skybox, so respect their engage windows. Roadhog is **medium matchup, high risk**: hook removes your altitude advantage instantly; never hover predictably in his hook range.

**Damage: extreme priority targets to eliminate, extreme risk to yourself:** Ashe, Sojourn, Soldier: 76, Sierra, Widowmaker, Echo all sit at "extremely high priority target / extreme risk": these are the hitscan/tracking threats that force you into constant cover rotation; if any of these go uncontested, your airtime collapses. Soldier: 76 is the contested one: KarQ calls him "a popular misconception" as a Pharah counter because his falloff does about six damage per bullet against a Pharah playing at distance, so he only threatens you when you play close. Sierra's own community explains *why* she belongs on this list ahead of ordinary hitscan: her weapon is point-and-click rather than travel-time, which denies exactly the erratic, unpredictable flight movement Pharah otherwise uses to dodge: a Sierra who's already tracking you doesn't need to lead the shot the way a projectile hero does (Kajor). Cassidy and Bastion are high priority/high-to-extreme risk (burst and sustained hitscan respectively). Hanzo is medium priority but genuinely dangerous: his Frost Arrow slow cripples your mobility. Sombra moved to support on 6 Oct 2026 and her Hack was removed, so Questron's mid-air hack read is dead; respect her EMP like any other team-wide ult. Low-priority, low-risk targets you should largely ignore in favor of grounded targets: Junkrat, Mei, Symmetra: the wiki calls all three's counter-play against Pharah "practically helpless": Junkrat's Frag Launcher/Concussion Mine/Steel Trap are entirely balanced around grounded, predictable arcs; Mei's Endothermic Blaster maxes out at 12m, useless against an airborne target; Symmetra's Photon Projector and Sentry Turrets are both close-range and stationary. The same wiki matchup list extends this "can't hit her in the air" logic to Reaper, Reinhardt and Lúcio, and separately rates Genji as favouring you at range: his Shuriken are slow-moving projectiles hard to land on an unpredictably hovering target and Swift Strike can't gain enough altitude to threaten Pharah at her ceiling, though Deflect remains his one real answer. Up close he is a real problem (Isterman: "Genji is a big problem sometimes"): when he dashes into your face, fly up above a nearby roof to break his follow-up and reset off a health pack rather than trading at his level. Also low-priority: Tracer, Venture, Vendetta, Anran.

**Supports who ruin you:** Ana, Brigitte, Illari, Juno, Kiriko all rate extremely-high-priority/high-risk on that rating list, though Kiriko is overrated in practice (Awkward on Kiriko: "nothing I can do against the Farah", since two kunai headshots in the air are unrealistic). Juno in particular is described by multiple sources as Pharah's single worst matchup in the current patch, since her flight lets her match your altitude while her hitscan and Pulsar Torpedoes punish every approach; there is close to no safe angle against a well-played Juno. Kexu (top-10 DPS, commentating his own ranked climb) independently reaches the same conclusion in blunter terms: a flying, hitscan-capable backline is "lowkey the worst thing that could happen" to a Pharah, worse even than the traditional hard-counter hitscans, because Juno both matches your altitude *and* out-tracks you, his practical response at high rank is to ban Juno (and, in the 2026 cast, Emre for the same reason, a hero who "turns into Juno" on his mobility ability) before the game even starts rather than try to out-duel either in a live match. Mercy is high-priority/high-risk mainly because she extends whatever hitscan is pocketed. Freja rates as a genuine counter too, and her own creator content states it plainly: Echo and Pharah share the same profile from her side of the fight (both fly, both fight on projectiles, both sit at 225 HP with no self-heal), so if you're in her face there's no excuse for her not to two-shot you out of the sky: treat an aggressive close-range Freja the same as you'd treat Juno, deny her the approach rather than contest the duel (Asydix).

### Synergies

**Sombra, Junkrat, Freja** are rated exceptional synergy (Sombra's rating predates her 6 Oct 2026 move to support). Sombra's EMP into your Barrage is still one of the most reliable team-wipe combos: it strips barriers and disables every hero it hits for 3 s. Junkrat + Pharah ("spam comp") delivers the highest sustained explosive DPS in the game and shreds barrier comps, though it leaves you exposed to hitscan/Echo. Freja's Bola Shot yanks a cluster of enemies into a 5m radius: free Barrage or primary-fire value.

Strong synergy: Ashe (Dynamite scatters clumped enemies into your splash; B.O.B. draws attention off you), Bastion (Assault forces enemies into cover you can punish from angles), Cassidy (anti-flanker cover for your grounded team, Concussive Blast setups into his Peacekeeper/Deadeye), Echo (double-flyer overload of anti-air resources), Emre (dual airborne pressure during Override Protocol), Sierra (Recon wallhack intel feeds your pre-fire), Sojourn (Disruptor Shot traps enemies in predictable movement lanes for your rockets), Torbjörn (turret + Pharah split-pressure crossfire). A Widowmaker on your own team is worth calling out separately: her Infra-Sight reveals the whole enemy team, and Pharah's splash punishes exactly the clustered, cover-hugging response a good team has to a sniper ult: the wiki frames this as mutual, not one-directional (wikitext).

Anti-synergy on your own team: pure dive comps without any hitscan or ground presence leave nobody to punish the enemy anti-air heroes forced to look up at you; a team with zero mobile supports (Ana/Zenyatta/Kiriko-Mercy-style "SPAR" comps) struggles harder against enemy dive while you're airborne and unavailable to peel.

### Maps

Wiki-verified viability: **Ilios: excellent.** Lighthouse rewards hovering over the ocean and booping contesters off the patio; Well is essentially built for her (continuous environmental-kill setups off the pit, windmill for cover); Ruins is her hardest stage on the map: open sightlines favor enemy hitscan, so lean on stone pillars and Jet Dash rather than open hovering. **Lijiang: good.** Control Center is claustrophobic but rewards consistent splash in tight halls; Garden is phenomenal (huge open skybox, bridge environmental kills); Night Market lets you spam through windows from the courtyard with a cliffside boop angle. **Nepal: good**, high-ground flank routes over the main chokes on all three stages, watch for balcony snipers on Shrine.

Escort/Hybrid/Push/Flashpoint have no wiki strategy tables published yet for this patch; based on known map geometry and creator consensus (Isterman rates Rialto and Busan strongly, and rates Junkertown, Blizzard World, and Havana as weak for Pharah), the underlying logic holds: Escort/Hybrid maps with long open courtyards and multiple rooftop tiers (Rialto's canal approach, Busan's Downtown/MEKA rooftops, King's Row's central plaza) give Pharah helipad-style high ground to cycle through; tight linear corridor maps with low ceilings and few sightlines onto the point (Junkertown's interior sections, Blizzard World's Hollywood-style tunnels, Havana's covered central street) suppress her value because there's nowhere to gain the altitude that makes her safe. Flashpoint maps with open central plazas (Suravasa-style geometry per Kajor's helipad examples) favor the same high-ground-cycling pattern; Flashpoint's more vertical stages (Aatlis, New Junk City) offer rooftop options worth scouting per-stage even without formal wiki data: do not treat this paragraph as wiki-sourced, it is inferred from map geometry and creator commentary only.

### Tricks & tech

- Rocket-jumping off your own splash (self-damage now only 20 max at point-blank, down from the old 50%-of-hit self-damage) is nearly free height in the current patch: combine with Jump Jet per the 22/32/40m combos above.
- Shooting the ground right before Jump Jet measurably extends total airtime versus jumping cold.
- Barrage-cancel: fire a rocket immediately before casting Barrage: the animation gets cancelled into the ultimate, giving you a free burst of damage stacked onto the opening volley.
- Sliding off unintended ledges (rather than using Hover Jets to descend) doesn't regenerate fuel but produces zero flight audio: useful for silent repositioning on a flank where you don't want to alert the enemy to your altitude.
- Hover Jets fuel only regenerates on the ground: landing briefly on any reachable surface (railings, thin ledges, props) mid-fight resets your resource clock without fully disengaging.
- Getting stunned mid-Jump-Jet does not cancel the ability once it has started: you can use this to guarantee an escape height even through incoming CC, unlike Barrage which is cancelled outright by stun/knockdown/EMP hack.

### Ult usage

Barrage costs 2200 points and, per the global tank passive, builds 40% slower off tank damage: farm squishies and grounded supports to charge it efficiently rather than chipping a shielded Reinhardt. Hold it rather than firing on cooldown: cast when the enemy's attention and defensive cooldowns (Matrix, bubbles, Immortality Field, Kinetic Grasp) are elsewhere, later into the fight than feels comfortable, since a fresh, alert enemy can shut it down for free: and any stun/knockdown/EMP hack cancels it outright and burns the charge. Combo ults: Freja's Bola Shot cluster, Sombra's EMP (barrier strip + cooldown lockout), Mei's Blizzard (frozen enemies can't stun-cancel you), and Ashe's B.O.B. (draws ground attention while you drop from above) are the highest-value setups. Bait usage: solo Barrage on an isolated flank target (per Kajor, "win duels with it on flanks") is a legitimate niche use when a full team commit isn't available: call for a peel cooldown (Mercy pocket, Kiriko Protection Suzu, D.Va Matrix) beforehand since you're stationary and exposed for the full 2.5s. It loses value fast against comps with reliable hard CC (Ana Sleep, Cassidy Flashbang, Junker Queen-style disables, a held Sombra EMP): expect those to be held specifically to answer your ultimate.

### Learning path

1. Drill fuel management and the rocket-jump→Jump Jet height combos in the practice range before taking Pharah into ranked; airtime control is the prerequisite for everything else on this hero.
2. Benchmark 1: landing direct hits on a moving bot target consistently while yourself moving unpredictably (the "figure-8" drill several high-level players use); benchmark 2: completing full engage-disengage cycles (poke → high-ground helipad → regen → redeploy) without ever running fuel to zero in the open; benchmark 3: a positive win rate over at least 20-30 hours in a season, since below ~50% you cannot climb regardless of mechanical polish.
3. The common plateau is spam-only play: sitting at one angle holding down rockets without rotating cover or varying approach vectors. Players stuck here get hard-punished the moment they face a coordinated double-hitscan comp, because standing still in one lane is the single easiest read for anti-air. Breaking the plateau means internalizing the cover-to-cover cycle and the "shoot what's easy" target-priority rule before trying to force air-to-air duels.

## Reaper

Flanker sub-role, Brawl archetype, ~10-20m effective range band collapsing to near-zero past 20m. Current standing: **51.0% win rate, Tier B across 109,778 tracked matches** (counterwatch.gg, all ranks). Counterwatch's composition model tags him **100% Rush lean, 100% Dive-compatible, 0% Poke**: he is a Brawl hero in the literal sense that his entire kit stops functioning outside brawl range.

Reaper is one of exactly three heroes who benefit from the Flanker sub-role's large-health-pack buff (250→300 HP), alongside Venture (only while Explorer's Resolve is active) and Vendetta. Anran, Genji and Tracer get the sub-role's other bonus, 6.0 m/s base move speed: which Reaper does **not** get. He is the slow, tanky end of the Flanker spectrum: no innate speed boost, but the biggest health-pack payoff in the game and a strong self-sustain passive to go with it.

### Kit — exact numbers

| Component | Value |
|---|---|
| **Health** | 275 (reduced from 300 in the 16 Jun 2026 patch) |
| **The Reaping (passive)** | Heals Reaper for **30%** of all damage he deals (raised from 25% on 14 Jul 2026). Counts primary fire, Dire Triggers, quick melee, and environmental kills. Generates **no ultimate charge**. |
| **Flanker sub-role passive** | Small health packs 75→125, large packs 250→300. Bonus healing shows on scoreboard but grants no ult charge. |
| **Hellfire Shotguns (LMB, hitscan)** | 5.75–1.725 dmg/pellet, 20 pellets/shot = 115–34.5 dmg/shot. Falloff 10–20 m (linear). Headshot ×2 per pellet. Spread 6°. Rate of fire 2 shots/s. Ammo 8, 1 ammo/shot. Reload 1.5 s. Point-blank DPS 230 while firing, 153.3 sustained through reload cycles. Ignores barriers **no** (blocked by barriers/Defense Matrix/Kinetic Grasp/Deflect/Javelin Spin — none of the "ignores" flags apply to Reaper's weapon). Affected by damage boosts and Amplification Matrix normally. |
| **Dire Triggers (RMB, baseline ability, 6 s cooldown)** | Both barrels fire simultaneously: 3.45–1.035 dmg/pellet, 69–20.7 per blast, **138–41.4 total** for both blasts. Falloff 25–35 m — noticeably longer range than primary fire, and tighter 3° spread. Costs 2 ammo; fires both barrels even on 1 ammo remaining. Cast time 0 + 0.5 s. Moved from a Major Perk (3 s CD) into baseline kit on 14 Apr 2026; cooldown was doubled to 6 s in the move. |
| **Wraith Form (Ability 1, 8 s cooldown)** | Invulnerable, phased (removes Sticky effects like Discord Orb/Pulse Bomb/Venom Mine/Biotic Grenade), lesser-cleanses status effects, auto-reloads on activation. +40% move speed (nerfed from 50% on 14 Oct 2025). Channeled: 0.4 s minimum hold, 3 s max, 0.4 s recovery on exit. Max travel range 23.1 m. **Does not stop** Zarya's Graviton Surge, Sigma's Gravitic Flux, or Mauga's Cage Fight — these still lock Reaper's movement while phased, they just deal no damage and don't interrupt the channel. Cannot be activated while affected by a mobility-lock (Graviton, Steel Trap, Flashbang's Hinder) already in progress. |
| **Shadow Step (Ability 2, 10 s cooldown)** | Teleport to any walkable point within 35 m line of sight. Cast 1.15 s aim + 0.13 s commit, 0.53 s teleport, 0.98 s invulnerability window. Invulnerable/immune to stun/knockdown starting 0.7 s into the cast — but **still hackable**. **No longer cleanses status effects** (removed 10 Feb 2026 — do not rely on TP to shed dynamite/DoTs anymore). Channeled: interrupted by stun, knockdown, or hack. Destroys nearby breakables at the destination. Has a loud, distinctive voice line/audio cue audible at range — the single biggest tell that gives away a Reaper flank. |
| **Death Blossom (Ultimate, cost 2050)** | 185 dmg/s per enemy in an 8 m radius for 3 s (no headshots). -50% move speed while channeling. Locks onto every enemy hero and object (barriers, turrets, traps) within line of sight and fires at each simultaneously; a target standing in front of another blocks the shots meant for whoever is behind it. Barriers/D.Va Matrix block the damage like normal weapon fire. Auto-reloads shotguns on completion if uninterrupted. Cannot be manually cancelled in standard play. Ends immediately on stun, knockdown, EMP hack, or death. |

### Perks

**Minor (level 2):**
- **Soul Reaving**: collect Soul Globes from eliminations for 50 bonus healing (8 s window, 8 m pickup radius, increased from 5 m).
- **Lingering Wraith**: leaving Wraith Form grants +30% move speed for 2 s (nerfed from 40% on 16 Jun 2026).

*Decision rule:* take Lingering Wraith almost always (Kajor agrees: "no soul picks the other one"): it turns every defensive Wraith into a re-engage or disengage tool, which matters far more than a conditional heal that requires you to already be winning fights. Soul Reaving is only worth it against low-mobility/low-CC comps where you can safely walk over to pick up globes, or when your team is starved for sustain and you're farming picks anyway (e.g., against a dive comp you're winning duels against).

**Major (level 3):**
- **Shadow Blink**. Shadow Step cooldown and cast time both 25% faster (10→7.5 s CD, 1.15+0.13s → 0.54+0.1s cast), range cut 25% (35→23.2 m). Pick rate ~41%.
- **Trigger Finger**: using any ability or reloading refreshes Dire Triggers' cooldown. Pick rate ~59%, community default.

*Decision rule:* Trigger Finger is the correct pick for almost every brawl/frontline matchup (Kajor's older verdict leans toward Shadow Blink on close-range maps; his other pick, Dire Triggers, is base kit since 14 Apr 2026): reload discipline plus Wraith usage keeps Dire Triggers effectively always up, letting you weave a second 138-damage burst into every extended trade, which single-handedly wins tank duels. Take Shadow Blink specifically on maps with short, punchy flank routes (Ilios, Lijiang, Kings Row hotel side) where the faster, shorter teleport lets you re-position between fights rather than commit to one long flank: and against dive/mobile comps where you need Shadow Step back quickly to escape rather than to reach a distant angle.

### Damage breakpoints

Point-blank (≤10 m), both pellet streams connecting fully:
- One primary shot: 115 dmg. Two shots (0.5 s apart, one full cycle): 230 dmg: kills any 225 HP target outright and takes 200 HP targets to well past dead.
- **175–200 HP heroes** (Tracer, Genji-class, most low-health DPS/supports): one shot (115) + quick melee (40) = 155, not lethal; two shots (230) is a clean overkill. In practice one point-blank shot plus melee finishes anyone at ≤155 effective HP, which covers most low-armor supports after any chip damage.
- **225–250 HP squishies:** two primary shots (230) leaves a 250 HP target at 20 HP; the quick melee (40) or a partial third pellet-connect finishes it. This is why Reaper's opening trade against backline targets is "shoot twice, melee": it is close to a guaranteed kill inside 10 m if the first shot isn't ducked.
- **Dire Triggers burst:** 138 dmg point-blank for 2 ammo in one 0.5 s cast: functionally a third "shot" that costs less time than reloading, and it's the tool that turns a 2-shot near-kill into a 1.5-shot-and-a-trigger-pull actual kill. Falloff on it starts later too (25–35 m vs 10–20 m), so it remains your longest-range source of real damage.

Falloff math: damage per pellet interpolates linearly, `dmg(r) = 5.75 − (r−10)×0.4025` for primary fire between 10 and 20 m. At 15 m you're already down to ~3.74 dmg/pellet (65% of point-blank), meaning a full two-shot volley only does ~149 dmg instead of 230: this is the mathematical reason "poking" as Reaper from mid-range is a losing proposition and why closing the last 5–10 m before committing is the single highest-leverage decision in every engagement.

**Anti-heal interaction:** Reaper's own damage output is unaffected by the global −30%/−15% anti-heal passive (it doesn't touch damage numbers), but it does mean that once he tags a squishy, enemy healers are fighting uphill for the next several seconds: useful information for target priority: focus whoever the enemy support is already trying to save, since your hit compounds their healing problem. The passive does **not** affect The Reaping. Reaper's self-heal is lifesteal generated from *his own* damage dealt, not incoming healing received, so it is completely untouched by anti-heal in either direction, on himself or when applied to him.

**Tank shot counts (point-blank, primary fire only, ignoring lifesteal/armor mitigation for simplicity):**
| Tank | Total HP (Role Queue) | Shots to kill (115 each) |
|---|---|---|
| D.Va (mech) | 675 | 6 |
| Sigma | 600 | 6 |
| Orisa | 600 | 6 |
| Zarya | 550 | 5 |
| Junker Queen | 525 | 5 |
| Ramattra | 525 | 5 |
| Doomfist | 525 | 5 |
| Winston | 625 | 6 |
| Hazard | 650 | 6 |
| Domina | 650 | 6 |
| Wrecking Ball | 725 | 7 |
| Reinhardt | 700 | 7 |
| Mauga | 700 | 7 |
| D.Mon | 700 | 7 |
| Roadhog | 750 | 7 |

Each shot is 0.5 s apart with an 8-round magazine (4 seconds of continuous fire before reload), and The Reaping is healing back 30% of everything you land: against a 700 HP tank (Reinhardt, Mauga, D.Mon) a full uninterrupted point-blank magazine (8 shots = 920 dmg) both kills them and heals Reaper for 276 HP, which is why Reaper "solo-checks" big tanks so effectively when nobody interrupts him. Weaving one Dire Triggers (138 dmg) into that sequence shortens the kill by roughly one full shot cycle.

### Macro playstyle

Reaper has **two live playstyles that you switch between mid-fight**, and knowing which one you're in is the single most important strategic skill on the hero (this is Kajor's framing, and it matches ChoiceOW's rank-1 VOD commentary almost exactly): **frontline tank-buster** or **backline flanker**. Which one you play is dictated by your own tank, not by habit.

- **Frontline mode:** with a dive tank that wants space to work (Doomfist, Winston, Ball, Sigma when he's aggressive), Reaper plays the de facto second frontline: sitting in the enemy's face, off their tank, so the real tank is free to leave and dive. This is not "brawl blindly": it means holding an angle just off the tank's flank, applying constant chip pressure, and being the reason the enemy can't safely disengage.
- **Flank mode:** with a shielded/anchor tank (Reinhardt, Orisa, Sigma turtling, Ramattra Nemesis-camping), Reaper is freed up to work side routes and pressure the backline instead, since the frontline is already handled.

**Flank mode is off-angle theory, and it only works on the back of your team's pressure.** A flank that starts before your team has committed anything is just a lone body walking into a spread-out enemy team that can answer freely, exactly the failure mode the positioning framework calls out: an off-angle taken with no pressure behind it isn't threatening anyone. Reaper wants the enemy's frontline to have already committed cooldowns (shield, block, bubble) before he goes in, baiting these out from a top angle or a chip-poke position, then diving once the tank is spent, is far more consistent than opening blind. The trigger to commit is the moment your team starts shooting: that's the beat that forces the enemy to split attention between the frontal fight and you, converting your flank into a real **Numbers advantage** (fighting an effectively undefended target while the rest of the enemy team is pinned) instead of a solo death.

**Flank around your team's fight, not inside it or apart from it.** Spilo's VOD-coaching correction, delivered against exactly the mistake most Reapers make: a flank isn't a solo trip to the enemy backline, it's a position relative to where *your own team* is setting up. If your team is fighting from a diagonal line between two pieces of cover, your flank route should curl around behind that same line, not straight through the middle where nobody can peel for you, and not so far out that you can't fall back into the fight once you've made your play. Before you commit to a teleport or a walk-in, take a half-second to actually check where your team is set up; Spilo's repeated correction on a flank gone wrong is that the read was good but the execution ignored where the rest of the team had already moved. Reaper has no wall climb or blink to bail himself out of a bad flank the way Genji does. Shadow Step's range and Wraith's short travel mean the "plan of escape" has to exist *before* you commit, not be improvised after.

**Timing discipline: check, check, check.** Spilo's second correction is about the moment right before you pull the trigger on a teleport or an engage: stop shooting for a half-second, physically check who's paying attention to you, and only then commit. Reapers who tunnel on their target and skip this check are the ones who get caught mid-Shadow Step by a team that was never actually distracted. The corollary from Awkward's guide, demonstrated across dozens of live reps: the loop is **scout → wait for "not paying attention" → close distance by walking or teleport → apply pressure → Wraith out before it turns bad**, repeated the same way every single time. Awkward is explicit that a big share of Reaper's value on defense specifically is *not* making plays: when your team already holds the objective, the correct read is often to sit, poke, and scout rather than force a TP, since the pressure is already on the attacker.

Kajor's DPS-megaguide version of the frontline/flank split sharpens the decision rule further: it comes down to whether the enemy backline is **killable and immobile** or **mobile and self-sufficient**. A Baptiste/Zenyatta or Zenyatta/Mercy back row is exactly what flank mode wants: teleport in, hit hard, they have no way to disengage from you. A Lúcio/Kiriko or Lúcio/Moira back row makes the flank close to worthless, they'll simply outrun or cleanse whatever you land, so you default to frontline pressure and let target priority shift only once cooldowns start getting burned mid-fight. Against a comp you hate on paper (Orisa/D.Va/Cassidy/Torbjörn/Brig-or-Ana-or-Lúcio), Kajor's honest answer is that swapping is usually correct, but if you're committed, front-line first and look for a flank opportunity only once the fight has already started to fray.

Cooldown cycle is deliberately simple: walk or Shadow Step in, apply shotgun pressure, Wraith Form out. The team-fight rhythm is set by Wraith's 8 s cooldown: when it's up, play aggressively because you have an escape; when it's down, play passively and don't take unnecessary risk, because a single stun or hook without Wraith available is usually a death. Target priority follows the standard flanker logic (squishy value × killability) but shifts as the fight progresses: early in a fight, if the backline isn't reachable, don't force it; as cooldowns get burned and gaps open, target priority should re-evaluate toward whoever is now isolated. Farming the enemy tank charges Reaper's ultimate 40% slower per the tank role passive: if Death Blossom charge matters for the next fight, get your damage onto squishies, not onto a shielded Orisa.

On a won fight, chase and finish low-health survivors with TP/Wraith; on a lost fight, Wraith out early rather than trying to trade. Reaper dying gives up an ultimate's worth of value and he has no way to fight from spawn distance, so staggering is unusually costly for him specifically.

**VOD-review refinement.** Choose the position before the victim. A "red box" has close range, cover, an exit and a target lane; Shadow Step [10s] into it, let it split attention, then shoot whoever enters it. If the box no longer has a target or an exit, rotate instead of chasing a visible hero through open space (Spilo Coaching, 2025).

### Micro playstyle

Aim style is tracking/burst hybrid, not flicking. Hellfire Shotguns reward staying centered on a hitbox through the volley, not landing single precise shots. **Trigger discipline** matters more than raw aim: both Kajor and ChoiceOW independently flag "taking the extra half-second to re-center your crosshair before firing" as the single biggest self-inflicted damage loss for intermediate Reapers, since the shotgun's pellet spread means a slightly off-center shot loses far more damage than the same miss would on a hitscan rifle. Kajor's DPS-megaguide framing puts a finer point on it: this discipline matters *most* when you're flanking unscouted, because the first shot you land behind the enemy team is close to free damage: whiff it and you've announced yourself for nothing.

**Close the last meters before you fire, don't poke into it.** Awkward's repeated demonstration across a full guide is the same instruction stated as a habit: Reaper's actual win condition is closing distance by walking or teleporting, landing shotgun pressure at true close range, then Wraithing out: not standing at 12–15 m plinking away and hoping falloff-reduced pellets add up. "Notice that I'm never trying to shoot from far away too much. It's always about closing distance" is the whole hero in one sentence; every extended engagement in his footage starts with a deliberate walk-in or TP-in, never a static mid-range hold.

Reload discipline: the ammo counter fills to 8/8 well before the reload animation visually finishes: taking any other input (quick melee, movement input, a stun recovering) the instant the counter shows full skips the remaining animation frames. This matters specifically against high-burst melee tanks like Reinhardt and Roadhog, who can kill you during the vulnerable tail of a reload you didn't need to watch through. Wraith Form also insta-reloads, but using Wraith purely to cancel a reload wastes your only escape tool: don't do it unless you were going to Wraith anyway.

Cover and corner play: Reaper's falloff curve means every meter of unnecessary distance is measurable lost damage, so play tight to cover and only expose for the shot, not for approach. Play your Sidelines: short flank routes that let you apply pressure and duck back to safety rather than fully committing.

Death Blossom tech: cancel your primary-fire animation into the ultimate activation (the "shotgun animation cancel") to gain a small amount of extra burst before the channel locks you in: the same category of tech as Pharah's pre-Barrage rocket. Time the ult late rather than early: the more aggressive/all-in the intended kill, the later in the fight it needs to be popped, because opening with Death Blossom is trivially countered by any free cooldown on the enemy team, while a mid-fight or late Blossom is much harder to react to cleanly.

### What to DO

- Set up your flank route around where **your own team** is fighting from, not straight through the middle of the map or off in total isolation. If your team fights from a diagonal line, curl your route around behind that line so you can peel back in.
- Check who's paying attention before you commit a teleport or a walk-in: stop shooting for a half-second and actually look, rather than tunneling on the target. Spilo's coaching point: the read is often right, the execution ignores that the enemy already turned.
- Identify frontline vs. flank mode based on your own tank pick every fight, and commit to the correct one rather than mixing both.
- Learn Shadow Step landing spots per map in a custom game before relying on it live: a mistimed teleport with no line of sight back to safety is close to a guaranteed death.
- Time Shadow Step for moments when enemy attention is elsewhere (mid-fight, not pre-fight): there are frames at the very end of the teleport animation where a Widowmaker/Hanzo can still headshot you before invulnerability locks in.
- Weave Dire Triggers (RMB) between primary shots in extended trades: it's free burst that doesn't share meaningful downtime with your main gun.
- Use Wraith Form proactively to change your positioning, not just to "wait out" damage in the same spot you started: if you're forced to Wraith, end it somewhere with better cover or a better angle than where you began.
- Hold Death Blossom for a clumped, LOS-clear pick rather than opening with it: a late, well-timed Blossom against a spent enemy team is close to a guaranteed multi-kill.
- Track Wraith Form's cooldown state constantly and gate your aggression by it.

### What to AVOID

- The "fade in, alt fire, fade out" loop with no target read: this is the single most predictable, most punished pattern low-rank Reapers fall into, and experienced players save cooldowns specifically to counter-Wraith you out of it.
- Constant flanking without reading the matchup: some tanks (Reinhardt, Orisa turtling) demand frontline pressure instead, and flanking into a comp with no gaps just gets you picked off alone.
- Ending Wraith Form in the exact spot you started it: if your positioning was bad enough to force the Wraith, it's still bad after it ends unless you moved.
- Popping Death Blossom while critically low on health hoping it removes the damage source: the enemy focuses you immediately and the ult ends the instant you die, so this is close to always a wasted ultimate and a free kill for them.
- Shooting into Sigma's Kinetic Grasp, Symmetra's shield, or Orisa's Fortify/shield: you're feeding them free value; reposition to weave around a shield or hold fire and target someone else.
- Walking straight down open sightlines out of habit. Reaper takes far less unnecessary chip damage by holding corners than by "just existing" in the open, which reduces how often you're forced to retreat and therefore how much total time you spend out of the fight.
- Relying on Shadow Step to cleanse status effects (dynamite, DoTs) since the Feb 2026 patch removed that interaction: only Wraith Form cleanses now.
- Standing at mid-range plinking with primary fire hoping falloff-reduced pellets add up over time. Awkward's footage makes the point mechanically: Reaper's actual DPS only exists inside true close range, so an engagement that never closes distance is an engagement that's under-performing regardless of how clean your tracking looks.
- Ending your flank/teleport in the exact geometric position you'd have ended up in if you'd never left your team. Spilo's coaching catch: if the flank changes nothing about your relative position to your team's fight, you didn't gain anything by leaving cover in the first place.

### Matchups

**DPS you beat:** Doomfist (win the 1v1 as long as you dodge a charged punch: his kit has no answer for your sustained lifesteal damage), Bastion at close range (his hitbox is enormous and once you're in his face his stationary forms can't track you), Symmetra (you slightly outdamage her Photon Projector at point-blank and her 200 HP dies fast, though her powered beam and turrets need respect). That close-range read on Bastion carries one caveat: good Bastions deliberately hold turret form in reserve rather than using it on cooldown, waiting specifically for the instant your Wraith Form ends: the recovery window and the vulnerable moment right after you re-appear is exactly when they drop into turret and punish you before you can fire back (Awkward). Treat "you beat Bastion at close range" as true only while he hasn't banked that turret-form punish; if he's been holding it, expect the drop the moment your Wraith ends, not before.

**DPS that beat you:** Widowmaker and Hanzo (both out-range you completely and punish any approach across open ground, counterwatch.gg lists Widowmaker at +6.2 and Hanzo at +3.5 counter rating against Reaper), Shion (+5.5: high pick/ban priority into Reaper right now), Ashe (mid/long range dominance plus Coach Gun knockback disrupts your engage: bait the Coach Gun with a decoy TP-in before committing), Echo (aerial mobility takes her fully outside your threat range). **Junkrat** is "actually one of the biggest counters for Reaper" (ChoiceOW): one bomb plus Concussion Mine leaves you very low and Steel Trap holds you through Wraith (That1Butler), so stay at medium range. **Vendetta** "still counters Reaper quite effectively" through her armor and Warding Stance, and **Mei** walls off your Wraith escape (ChoiceOW). Genji is not a counter: ChoiceOW says he is "still not that bad to go against" (bait Deflect with one shot plus melee). Sojourn is a counter through mobility, range and charged Railgun damage; bait or wait out Power Slide before committing. Pharah is not a one-line "she flies away, swap" matchup anymore. Dire Triggers moved from an optional Major Perk into Reaper's baseline kit on 14 Apr 2026, so every Reaper now carries the longer 25–35 m falloff range against her by default, not just the players who used to spend a perk slot on it (ChoiceOW). That extends your effective threat window meaningfully further than primary fire alone, but it still doesn't reach her real operating altitude: she simply out-ranges and out-verticals your entire kit regardless. The actual answers are Shadow Step to whatever high ground the map offers so you can threaten her hover angle directly, or patience: her jetpack fuel is finite, and waiting for it to visibly run low forces her down into your range on her own terms rather than yours. Older guides framing this as "if Reaper equips Dire Triggers, he can contest her a bit better" are describing a patch where the ability was optional: it isn't anymore, so that entire caveat is stale; assume every Reaper has it and adjust your read of the matchup accordingly. If neither Shadow Step high ground nor a fuel-drain window is available, swapping is still the correct call.

**Tanks:** you're still a good counter to Winston (Reaper is Winston's single worst matchup listed on counterwatch: +6.4 in your favor), and you punish a Wrecking Ball who lingers in your range, a listed favorable matchup for Reaper. Both dive tanks are forced into your exact effective range and can't out-sustain your lifesteal. It is not a hard counter: ChoiceOW says Winston got trickier to kill after the armor changes, and Kajor says a Winston who times his dives onto your squishies is fine even into a Reaper. Roadhog is a much closer fight in 5v5 than it used to be: his vape lets him tank and escape your damage window, so only commit when his cooldowns are visibly down. Zarya, Sigma, and Orisa are all winnable but require patience: bait their defensive ability (bubble, Kinetic Grasp, shield/Fortify) before committing damage, since shooting into any of them just feeds resources back to the tank. Each of these six carries a specific ability you're dodging, not a generic "tank is scary" read (ChoiceOW). Against Reinhardt, Wraith Form negates Charge outright: if you see the wind-up, pop Wraith rather than trying to strafe out of the hitbox, and save Shadow Step for repositioning after a blocked Fire Strike; close only once Earthshatter is spent, since eating the shatter mid-approach cancels your commit and leaves you defenseless on the ground. Against Roadhog, Wraith the instant Chain Hook fires: an invulnerable target can't be pulled, so a well-timed Wraith voids the hook entirely; if Wraith is down when the hook comes out, Shadow Step away instead of trading, since a landed hook into Scrap Gun is close to a full combo on 275 HP, and only close once the hook is visibly on cooldown. Against Sigma, Wraith through Accretion's rock the moment he winds it up rather than eating the stun, and hold your approach until Kinetic Grasp is down: shooting into an active Grasp just refunds him the damage as a bigger rock. Against Winston, you don't need Wraith for his Tesla Cannon tick damage, but keep it ready for the follow-up if his Jump Pack lands on top of you; Shadow Step out from under a dropped bubble rather than fighting inside it, and close only once Jump Pack (5s cooldown) is spent so he can't cleanly disengage after a bad trade. Against Wrecking Ball, Wraith through a committed Piledriver Slam so the knockback doesn't cancel your own combo, and Shadow Step clear of a dropped Minefield rather than walking it off Wraithed, since the slow lingers after the phase ends; close right after his Grappling Claw commits him to a swing, since he can't reverse direction and Adaptive Shield away in the same beat. Against Zarya, there's no ability worth Wraithing through: bait both Particle Barriers onto empty air or a teammate before you commit shotgun pressure, since shooting a bubbled Zarya only charges her beam, and only close once both bubbles are down.

**Supports who ruin you:** Brigitte is difficult when she is near her team: Kajor names her with Cassidy as having the "sustain and crowd control abilities to handle the reaper", and Shield Bash and Whip Shot create space for that sustain, but ChoiceOW says an isolated Brigitte falls if you keep the pressure on. Mercy at range denies you kills by pocketing damage boost and escaping via Guardian Angel (though she's actually one of your *easiest* matchups if you can pin her: +6.8 in Reaper's favor, since she has no way to fight back once cornered). Ana is "the biggest support counter for Reaper by far" (ChoiceOW): her Sleep Dart and Biotic Grenade both hard-counter a flank attempt and the Grenade specifically nullifies The Reaping's healing for its duration: treat a visible Ana as a reason to disengage rather than push through. Juno is a favourite target, not a counter: Kajor says "Juno has no defensive abilities to deal with Reaper", ChoiceOW calls her "pretty easy" unless she starts flying (Dire Triggers reaches her), and Aspen's Juno guide names Reaper as one of Juno's hardest counters. Her speed ring can still buy distance, so forcing her to retreat is enough.

**Approaching the harder-to-read supports:** Symmetra's real threat is the choke her Photon Barrier and turret nest create, not her own damage. Shadow Step past the barrier's angle instead of trying to melt it with Hellfire Shotguns, and clear her turrets with primary fire before you commit to the duel, since their slow chip adds up during your approach even though she herself dies in one clean two-shot combo. Illari's Healing Pylon (125 effective HP) is the actual target before she is: it auto-heals whoever's lowest, so killing it first denies her team's passive sustain and removes the reason she can afford to duel you from range; Shadow Step onto her flank rather than walking through Outburst's 8 m knockback arc. Lifeweaver's 200 HP dies to one shotgun blast plus melee same as any squishy, but he only needs Rejuvenating Dash's 5 s cooldown or a raised Petal Platform to escape entirely. Shadow Step above or behind him before he can commit to either, and if he's already retreated onto a platform, don't chase into it; wait for him to come back down. Moira's Fade is her only hard defensive tool, on a 6 s cooldown: force the engagement right after she's used it rather than while it's up, since her self-heal from Biotic Grasp makes a prolonged point-blank trade with Fade available a stalemate you can't win on damage alone. Wuyang has no hard CC to stop you, only Guardian Wave's 15 m/s knockback on a 14 s cooldown: bait the wave onto empty space or a teammate before you close, since once it's spent his only remaining tool to create separation is Rushing Torrent's dash. Mizuki's only hard defensive tool is Binding Chain on a 12 s cooldown backed by a 0.25 s invulnerability window on Katashiro Return: once you've located his paper doll, he has no second escape, so a whiffed or spent Chain is your green light to close immediately (ChoiceOW).

**The mirror (enemy Reaper):** whoever Wraiths first loses the exchange. Wraith Form's phase means neither of you can be killed while it's active, so committing it first just hands the other Reaper a free window to reposition or finish whoever else is nearby, and both of you know it, which is why mirror duels tend to stall into a standoff at the edge of shotgun range rather than an immediate trade. The aim duel itself favors whoever re-centers their crosshair through the volley rather than flicking: since Hellfire Shotguns reward tracking over precision, the Reaper who commits to holding a target through both shots (rather than adjusting mid-burst) usually lands the kill first, and The Reaping's 30% lifesteal means whoever lands the first clean hit compounds that advantage every shot after (ChoiceOW).

### Synergies

**Best tank pairings (counterwatch.gg duo data):** Torbjörn (56.6% combined win rate). Torbjörn's turret zone-controls exactly the corridors Reaper wants to flank through, denying the enemy backline's escape routes. D.Mon (55.5%) and Junker Queen (55.1%): both are aggressive frontline tanks that create the exact chaos and isolated targets Reaper's flank mode wants. **Doomfist specifically** (per the aNotSoSpecialNaz VOD breakdown) forces Reaper into frontline mode: since Doomfist needs to be free to dive, Reaper holds the actual front so the tank never has to.

**Support pairings:** Zenyatta (54.4% combined). Discord Orb on Reaper's target multiplies his already-high burst into a guaranteed kill window, and Zenyatta's own damage output supplements Reaper's short range with poke he can't otherwise provide. Ana is the classic combo for a reason: Nano Boost timed with Death Blossom turns the ultimate from a strong area-denial tool into a near-guaranteed team wipe, since the boosted damage rips through barriers that would otherwise fully block the ult. Baptiste's Immortality Field, thrown specifically to cover a Death Blossom, keeps Reaper alive through crowd control that would otherwise cancel the ult outright.

**Anti-synergies:** a passive, shield-camping team composition strands Reaper: his entire kit assumes the fight is coming to him or he's going to it, and a team that refuses to engage gives him nothing to flank into and no frontline pressure to apply.

### Maps

**Best (per counterwatch.gg win rate):** Lijiang Tower (52.9%), Samoa (52.4%), Ilios (52.3%), Nepal (52.2%), Aatlis (52.1%): Control maps plus Flashpoint's Aatlis, all with tight rooms, short sightlines, and abundant flank routes; Control is Reaper's best mode (51.9%). **Worst:** Circuit Royal (48.7%), Havana (49.0%), Oasis (49.4%). Circuit Royal and Havana are Escort maps with long open straightaways that force Reaper through his falloff range before he can engage; Escort, Hybrid and Push tie as his weakest modes (50.6%).

**Per-mode notes:** Flashpoint (51.5%) performs slightly above the Escort baseline, while Push and Hybrid are both 50.6%. On any map with a distinct high-ground/low-ground split (Kings Row hotel side, Ilios well/ruins), dominating the high ground denies the enemy hitscan players their angle on you and gives Shadow Step more usable landing spots.

### Tricks & tech

- **Reload skip:** take any non-fire action (quick melee, a movement input) the instant the ammo counter reads 8/8 rather than waiting out the full reload animation: the weapon is functionally ready before the animation completes.
- **Death Blossom shotgun-cancel:** cancel the primary-fire animation directly into the ultimate activation for a small amount of extra burst before the channel locks in, mirroring Pharah's pre-Barrage rocket cancel.
- **Shadow Step audio tell:** Reaper's teleport has a loud, distinctive voice line and sound effect audible from a considerable distance: as the Reaper player, this means a flank that's audible to the enemy team is a wasted flank; as the enemy, listen for it to preemptively turn and punish an incoming Reaper.
- **Death Blossom target-blocking:** since the ult fires at every visible enemy/object simultaneously, shots aimed at targets behind can hit whoever is in front. Position so a priority target is behind everyone else: they'll eat all the damage meant for their team, and this also melts multi-target barriers fast if several enemies cluster behind one shield.
- **Wraith through hard CC fields:** Wraith Form's phase state passes through Junkrat's Steel Trap, mine fields, and grenade spam untouched: use it to cross a contested choke that would otherwise slow or trap you, at the cost of your escape tool being on cooldown afterward.
- **Baiting cooldowns with Wraith:** stand near a threat that has a strong single-target tool on cooldown-watch (Roadhog's hook, Cassidy's Flashbang, Reinhardt's Charge) and pre-emptively Wraith the moment they commit: once the tool is spent, cancel Wraith early and punish them in the window before it's back up.
- **When you don't need to make a play, don't.** Awkward's under-the-radar point from a live defensive hold: with the objective already yours, the pressure sits on the attacker: poke, scout, and hold rather than forcing a teleport into an uncertain read. Reaper's ultimate specifically doesn't need to be used every single time it's up; if the only targets available are all watching you, holding is correct.

### Ult usage

Death Blossom costs 2050 charge units and generates zero charge from either lifesteal healing or bonus health-pack healing: only direct damage counts, and damage to tanks generates 40% less charge, so farming a shielded tank all fight is the slowest possible way to get value from your ultimate. Prioritize squishy damage for ult economy specifically, not just for kill potential.

Hold the ultimate rather than opening with it: an early Blossom is trivially countered by a single free cooldown (a barrier, a Defense Matrix, a stun) on the enemy side, while a late-fight Blossom thrown once the enemy has burned their answers is close to unstoppable. Combo it with Nano Boost or an Immortality Field specifically thrown to protect the channel from interrupt. Bait it out of the enemy Reaper by forcing him to commit early through pressure, then punish the wasted ultimate.

It loses value fast against comps with reliable CC on cooldown-rotation (Ana Sleep, Roadhog hook, Zarya bubble-denial, Brigitte Shield Bash knockback): against those team compositions, treat Death Blossom as a defensive "clear the area" panic button (e.g., against Wrecking Ball's minefield) rather than a primary win condition, and don't force engagements specifically to use it.

### Learning path

Drill order: (1) primary-fire accuracy and falloff-range awareness in the practice range: learn exactly what 10 m and 20 m feel like at your sensitivity before touching ranked; (2) Wraith Form timing against specific ability windups (Reinhardt Charge, Roadhog Hook, Doomfist Punch) in custom games with a friend; (3) Shadow Step map knowledge: walk every map's short flank routes and identify 3-5 reliable landing spots per map with a safe retreat line.

Three measurable benchmarks: land a two-shot-plus-melee kill on a 250 HP target inside 10 m without missing a pellet-heavy shot; survive 10 consecutive ranked games without dying immediately after a Shadow Step (i.e., every teleport lands somewhere defensible); land at least one Death Blossom per match that gets 2+ eliminations rather than 0-1.

Common plateau: players stall out around mid-rank by treating Reaper as a pure flanker who always plays backline: the actual skill ceiling is in reading which of the two playstyles (frontline tank-buster vs. backline flanker) the current fight calls for and switching fluidly, which is exactly the distinction top-500 Reaper mains make explicitly and low-rank players ignore.

## Shion

Flanker sub-role, Dive archetype with a Brawl fallback, effective range 0–20 m (hard falloff cliff from 20 to 30 m). Released 16 June 2026 in Season 3: Into the Tiger's Den as hero 52. Counterwatch.gg lists her at **49.5% win rate, C tier** across 138,414 tracked 5v5 matches (updated 1 Oct 2026). Her per-10 line is **16.5 kills** (role average 16.3), **8.1 deaths** (role average 7.8), **7,935 damage** (role average 8,134): she kills more than the average DPS while doing less damage and dying more, a burst-conversion hero with no sustain. Her win rate climbs with rank (Bronze 49.4% → Diamond 51.5% → GM+ 50.2%, pick rate 11.3% → 16.1%).

### Kit — exact numbers

| | Damage | Crit | Falloff | Cooldown / cost | Cast & duration | Ammo / reload |
|---|---|---|---|---|---|---|
| **Kira Pistols** (primary) | 35 → 10.5 | ×2 (70) | 20 → 30 m | — | 4 shots/s (0.25 s cadence), 140 DPS firing / 105 w/ reload | 18, 1.5 s |
| **Execution** (X-volley) | 10 → 3 per shot; **140 → 42** total (14 shots) | ×2 (280 all-crit) | 20 → 30 m | 5 s | 0.1 + 0.3 s cast; 0.3 s volley; spread 8.5°→1.3° wide, 1.0°→0.7° tall | — |
| **Evade** (dash) | — | — | — | 6 s | 0 + 0.48 s; 8 m at 20 m/s; **75 overhealth**, 0.6 s decay delay, 1.2 s total | — |
| **Joyride** (bike) | 30 ride impact; **130** ground launch (1.5–4 m radius, 65 at edge); air launch 30 direct + 100 explosion | ✕ | — | 15 s, starts on dismount | 0.38 + 0.4 s ground; 0.56 + 0.37 s aerial; 4 s max ride; 1.5 s aerial targeting window | reloads fully after 1.5 s riding |
| **Satsuriku Spree** (ult) | 180 → 90 per burst (5 → 7 m radius) | ✕ | — | **2400** | 0 + 0.4 s activate; Rush-Burst 0.03+0.16 s; Burst 0.58+0.13 s; 6 s max; 3 rushes, 12 m each at 20 m/s | instant full reload |

Projectile radius on both hitscan tools is 0.04 m (global cut from 0.07 m on 6 Oct 2026). Execution's was 0.17 m until the 25 June 2026 hotfix cut it to match her primary. Knockback on any bike hit is a fixed **10 m/s speed**, not a distance, so a target counter-strafing into it barely moves.

Non-obvious rules that decide fights:

- **Execution's charge only tightens spread. Damage is identical at 0 s and 2.0 s.** Minimum spread lands at 0.7 s; the charge auto-fires 1.3 s later. Charging at contact range is pure exposure for zero gain.
- **Evade does not interrupt an Execution charge, and can be used while reloading.** This is the hero's central combo primitive.
- **Quick melee, Joyride, Satsuriku Spree, an EMP hack, stun and sleep all interrupt the charge and eat the 5 s cooldown.** Melee cannot *start* a dash but can be used immediately after one starts.
- **Both hitscan tools are blocked by barriers, Defense Matrix / Kinetic Grasp, and Deflect.** The bike is a *strong projectile*: barriers stop it, matrices and Deflect do not.
- **Joyride's explosion is `fixed`**: unaffected by Amplification Matrix, though the impact portion still takes damage boosts.
- **Intercepting Joyride does not delete the bike, it launches it.** Stun, sleep, hinder and displace dismount Shion and send the bike forward anyway. **A hack (now only Sombra's EMP) removes the bike outright.** Life Grip dismounts on the ground and *deletes* the bike if you are airborne.
- **While riding, the bike is part of her hitbox**: a straight-line ride is a free Ana sleep.
- **Ulting while riding launches the bike along the ground for free. Ulting during aerial targeting deletes it.** Never do the second one.
- **Satsuriku Spree is a transformation**: displace, EMP hack, sleep and stun do not end it. An EMP hack temporarily disables both burst inputs. **Hinder downgrades Rush-Burst to stationary Burst**, stripping the repositioning that is the entire point.
- **The ult is not true AoE.** Each burst fires 4 damage instances over 0.4 s at every *player and deployable* in line of sight; a body in front blocks shots aimed at targets behind it. Barriers block the shots but do not prevent target acquisition. Each instance is armor-reduced individually.
- Primary fire, melee and all other abilities are disabled for the ult's full duration, with a −50% move speed penalty during each burst. She has zero mitigation for six seconds.

### Perks

**Minor: X Machina (90% pick, owperks.com):** Execution deals +20% to targets below half health: 140 → **168**, or 280 → **336** on a full crit. It re-evaluates mid-volley: pellets that drop the target under 50% cause later pellets in the same volley to land amplified. **Minor: Survival Instinct (new 6 Oct 2026, replaced Rapid Reload):** Evade's 75 overhealth lasts 1 s longer.

Take X Machina. X Machina's +28 lands precisely on the finishing input in every duel you win; Survival Instinct only stretches the overhealth from a dash you were taking anyway. The 90% pick predates 6 Oct 2026, when Survival Instinct replaced Rapid Reload, so there is no pick data on the new minor yet.

**Major: Faces of Death (69%):** grants Recon (3.5 s reveal on sub-half targets you damage), Specialist (1.5× reload for 3 s after an elim), and Sharpshooter (crits reduce **movement** cooldowns by 0.75% of damage dealt). Confirmed to apply to **both Evade and Joyride**. Values: Kira Pistols headshot **0.525 s**, Execution **0.15 s per pellet**, **2.1 s** for a full 14-pellet crit volley. **Major: Refuel (31%):** Joyride instantly restores 50 HP and 20 HP/s while riding: up to ~130 over a full 4 s ride, plus roughly 30 more from an aerial launch. Refuel's self-heal **generates ultimate charge**; the Flanker health-pack bonus explicitly does not.

Decision rule: **Faces of Death by default**, and it is not close in a realistic duel. Three pistol crits plus a tightened Execution landing 6 crit pellets is 1.575 + 0.9 = **2.475 s off both movement cooldowns**, turning a 6 s Evade into ~3.5 s and clipping a sixth off the bike. A full 18-round magazine of headshots is 9.45 s: more than Evade's entire cooldown twice over. **Switch to Refuel when the crits aren't there**: enemy D.Va (Defense Matrix eats the bullets that would pay the cooldown), armor-stacked or shield comps (Sharpshooter reduction on an armored tank headshot falls to roughly a third of a second), Torbjörn/Symmetra deployable clutter, or when you are flanking far enough out that no support can reach you and 130 HP per bike is the only healing you will see.

### Damage breakpoints

Kira Pistols: **5 body shots = 175 exactly. 6 = 210. 7 = 245 (leaves a 250 alive at 5).** 8 body shots = 280 and takes 1.75 s. Headshot lanes: 2 crits + 1 body = 175; 3 crits = 210; 3 crits + 2 body = 280.

Execution finishes:
- **140 + 2 body (70) = 210** → kills 200. Total time ≈ 0.4 s cast + 0.5 s.
- **140 + 3 body = 245** → kills 225, leaves a 250 at 5 HP. The single most common Shion misplay.
- **140 + 4 body (140) = 280**, or **140 + 2 crits = 280** → kills 250 in two pistol shots.
- **X Machina 168 + 3 body = 273** → kills 250. **168 + 1 body = 203** → kills 200.
- **Full-crit Execution = 280 (336 with X Machina)** one-shots any 250 HP hero. Only realistic inside ~5 m with a tightened volley on a stationary or stunned target.

Bike combos: note the **14 July 2026** nerf dropped ride impact 60 → 30, so the widely repeated "bump + launch = 190" is stale:
- **Bump (30) + ground launch (130) = 160**; + Execution (140) = **300**; or + 3 body = **265**. Both kill 250 through chip healing.
- **Ground launch alone (130) puts a 250 HP hero under half**, arming X Machina: **130 + 168 = 298.**

The global −30% anti-heal on non-tanks does most of its work on the trades you *don't* immediately win: a Kiriko healing a 250 target off your 245 gets 70% of her output, so the two extra pistol shots you need arrive before she closes the gap. It applies from any damage instance, including the bike's explosion: clipping a retreating target with the bike before you disengage is worth doing purely to tax their reset.

Into tanks, express it as **~2.9 body shots per 100 HP, ~1.4 crits per 100**. Do not open on armor with Execution: 14 separate 10-damage instances means armor taxes every single one, which is why the volley's effective damage collapses against armored tanks while the pistols lose far less. Same arithmetic kills the ult into armor: 4 instances per burst, each reduced. And remember tank damage returns **40% less ult and perk progress**; farming the tank is the slowest possible route to 2400.

### Macro playstyle

The consensus advice, "she's a flanker, so flank", is wrong as a default, and pro footage says so directly. Shion is one of very few flankers whose guns hold a genuine mid-range angle, so her position is a function of team shape, not of her sub-role:

- **No other ranged damage on your team → hold the front/side angle and be the damage.** You are the main DPS by default.
- **A real hitscan on your team (Freja, Ashe, Cassidy) → flank.** They hold the sightline; you convert the split.
- **Your side-lane support decides how deep you can go.** Kiriko is far better than Lúcio for this: a Swift Step into your 1v1 flips it outright, and Suzu cleanses the sleep or EMP hack that would otherwise delete your bike. If both supports are glued to the tank, your off-angle is a 1v2 and you should be frontlining.

**Only flank a punishable backline.** Open space, large hitboxes and no instant-cast peel (Bastion, Torbjörn) is punishable. A clumped backline in a tight room with a stun available is not: and matching the enemy Flanker on the front line there is the higher-EV play even though it feels passive.

**Time the flank to your tank's engage, and name why.** An off-angle or flank only forces the enemy to respond while your team is actively pressuring them at the same moment: taken early, it's just a body for the enemy's support and flanker to clear for free. The trigger to commit isn't a distance or a read on the map, it's the moment your tank actually commits and your team starts shooting. Taking the angle before that lets the enemy support and enemy flanker clear you out; when your tank finally commits, the fight is 5v4 in their favour. This is the single most common reason a Shion with good aim loses games. Done on time, the flank converts your Positional pick into a real Numbers advantage, because the enemy backline is now fighting a two-front problem instead of one they can answer at their leisure.

**Ants' framing is useful for the "is she a Tracer clone" question**: she isn't. Tracer's game plan is harassment: poke and reposition until the enemy makes a mistake. Shion's kit is built around **one continuous combo with almost zero room for hesitation**: dash in, pistol burst, Execution, finish, bike out, repeat. Commit correctly and it snowballs; commit with a gap in your mechanics and you die mid-animation with no bail-out, unlike Tracer who can always just Blink away between pokes. The practical takeaway matches the corner-timing rule above: she rewards constant close-to-mid engagements chained together, not long-range holding-an-angle play. Ants is explicit that treating her like Soldier (standing in the open, taking long fights) throws away her entire identity.

**Play off the corner, not on it.** Standing on the corner means one enemy rotation clears your angle. Standing a beat behind it means they have to commit to find you, and Evade covers the retreat.

**Ult economy:** 2400, charged fastest off supports and DPS. Evade's 75 overhealth also gives enemies **50% less ult charge** for damage absorbed into it: dashing *into* predictable incoming chip is a real defensive economy play, not just a mobility one.

**Stagger discipline:** Joyride's +263.4% move speed makes her the fastest DPS in the game back to a lost fight, which makes staggering more tempting, not less. Rule: if you still have Joyride after a lost fight, take a health pack (125 small / 300 large as a Flanker) and reset with the team. If Joyride *and* Evade are gone, walk to spawn: you have 250 HP and no way out.

### Micro playstyle

**Aim:** 4 shots/s is a 0.25 s cadence. That is a flicking weapon, not a tracking weapon: closer to a double-speed Cassidy than to Soldier. Reset the crosshair onto the head between shots rather than dragging it across the target.

**The core sequence: charge-dash-release:** hold Execution → Evade through the doorway or around the corner → release on arrival. Evade does not interrupt the charge, so you cross 8 m at 20 m/s with a tightened volley already loaded and arrive with 75 overhealth. This is the only reliable way to land a point-blank tightened Execution on a mobile target.

**Bike entry:** dismount-launch is faster to get your gun back out and safer; jump-launch is slower but you aim the bike, so it is more accurate at range. In enclosed space, dismount. For high ground, hold the aerial launch: the jump gains extra height and you can drift laterally at walking speed for up to 1.5 s.

**Reload discipline:** never reload standing. Joyride reloads you after 1.5 s of riding (aerial targeting time does *not* count toward it), the ult reloads instantly on activation, and Evade covers a manual reload. With 18 rounds and 140 DPS you run dry in 4.5 s of continuous fire: plan the refill around the bike, not around a lull.

**Hero settings worth changing:** *Toggle Execution* (default off, fires on release): switch to On if you want to hold a charge while repositioning without keeping a finger down; leave off for reactive taps. *Relative steering sensitivity during Joyride* (0–200%): lower it if you over-rotate on entry. The Execution crosshair displays live spread while charging; use it in the practice range to internalise where 0.7 s is.

### What to DO

- Time the flank to your tank's committing, not to how open the angle looks: taken early it's a free kill for the enemy's flanker or support, and it only becomes real pressure once your team is shooting too.
- Open long flanks with Joyride, short ones with Execution. Distance decides, not habit.
- Hold Execution for 0.7 s at 8–15 m. Tap it uncharged at contact range and into large hitboxes.
- Use the bike as a 130-damage projectile with knockback and a free reload, not just as a taxi.
- Bike into a target to drop them below half, *then* Execution with X Machina for 298.
- Dash into unavoidable chip damage to eat it on overhealth and deny ult charge.
- Announce which side you are taking so your supports can hold a position that sees it.
- Line enemies up before each ult burst so the front body absorbs the shots meant for the people behind.

### What to AVOID

- **Flanking on cooldown.** Flank when the backline is punishable and when your tank is committing: otherwise hold the front.
- **Opening a tank fight with Execution.** Fourteen 10-damage instances is the worst possible shape against armor.
- **The 190 bike combo.** It has been 160 since 14 July 2026.
- **Charging Execution at point blank.** The 0.7 s buys spread you don't need and exposure you can't afford.
- **Greeding the third ult rush for damage.** Use it to leave. Disciplined Shions end Satsuriku Spree by dashing out; undisciplined ones die with 0.5 s left on the bar.
- **Ulting into a Reinhardt shield or a turret nest.** Barriers block the shots without preventing lock-on, and every deployable in range soaks a share of them.
- **Ulting out of an aerial bike launch.** It deletes the bike.
- **Duelling inside Defense Matrix.** Both of your hitscan tools are eaten and Faces of Death stops paying out.

### Matchups

**You beat** (Counterwatch counter score in your favour): **Reaper +5.3**: he has to close to shotgun range through 140 DPS of hitscan, and Evade's 8 m at 20 m/s outruns his Shadow Step commitment. **Tracer +5.3**: 175 HP against Execution + one body shot, or a bike launch plus a pistol shot; she cannot trade with a hero who has a 140-burst on a 5 s cooldown. **Mercy +4.6** and **Pharah +5.0 / Echo +5.0**: hitscan with a ×2 crit multiplier, plus a bike that reaches high ground they thought was safe.

**You lose to: D.Va (+12.0 against you: by far her hardest matchup).** Defense Matrix eats Kira Pistols *and* Execution, which simultaneously deletes your damage and starves Faces of Death of the crits that pay your cooldowns; Micro Missiles plus boosters burst 250 HP faster than you can burst a 675 HP mech. **Illari (+5.7, a counterwatch rating only; no creator or player thread discusses it)**: pylon sustain outlasts your burst window, Outburst breaks your dash-in timing, and her hitscan wins past your 20 m falloff. **Cassidy**: Shion players rank him top 3, because he out-ranges you and Flashbang knocks you off the bike for a two-tap; duel him only once Flashbang is spent (counterwatch has it even at −0.3). **Torbjörn (+3.6)**: the turret tracks you through Evade and, worse, your ult's lock-on wastes shots on it as a valid deployable target. **Vendetta (+5.8)** and **Anran (+4.4)** are counterwatch ratings only: Kajor's pro footage shows Shion punishing the Vendetta engage with a 130-damage bike hit into Execution, and Salty Phish beats Anran by waiting out Inferno Rush and then landing Execution.

**Tanks generally:** most dive tanks are fine to ignore, since they leave and your damage on them is 40% devalued for ult charge anyway. The exceptions Shion players name: **Roadhog**, whose Chain Hook pulls you off the bike mid-ride so you are "very easy to one shot" on landing (Cyx; provisional: pre-rework source, the 6 Oct 2026 rework cut the hook stun to 0.3 s and leaves you 4.5 m from him), and **Winston** and **Sigma**, which players report as among the hardest to play into (a champion Shion on Sigma: "won't give me any space to work with"). Barrier tanks (Reinhardt, Sigma, Ramattra) blank both hitscan tools but not the bike, so the bike becomes your only reliable way through a held shield. Armor-heavy tanks tax Execution disproportionately; shoot them with pistols or don't.

**Supports who ruin you:** Illari (above); Ana, because a sleep on a straight-line bike ride is free and her anti-nade turns your 245 into a non-kill; Kiriko is not a counter: Kajor shows a Satsuriku Spree forcing Suzu and still winning the fight, and counterwatch has her at −4.5. Brigitte is a counterwatch rating only (+2.6), and stuns do not end Satsuriku Spree.

### Synergies

**Tank: Doomfist (+0.9%, best-rated partner).** Both dive on omnidirectional mobility, and a Rocket Punch wall-slam is the one reliable setup for a full-crit tightened Execution on a stationary target: 280, or 336 with X Machina. **Winston (+0.6%)** and **D.Va (+0.7%)** both give you the single thing you lack: cover during Satsuriku Spree's six seconds with zero mitigation.

**Damage: Echo (+0.8%).** Recon reveal plus her own flight covers your off-angle, and Duplicate off your kit is a real ult option. **Cassidy (+0.6%)** and any Sharpshooter is the structurally correct partner: they hold the long angle so you are free to split.

**Support: Brigitte (+0.7%, best-rated).** Repair Pack and Inspire refill the 250 HP you spend on every entry; Rally overhealth patches the ult hole. **Lúcio (+0.4%)**: you are stuck at base 5.5 m/s and Amp It Up is the closest thing to a defensive cooldown during your ult. **Ana** is the premium ult combo (Nano + Spree one-shots most non-tanks and supplies damage reduction); **Wuyang's Tidal Blast** does the same job and is trivially delivered by the three rushes. **Kiriko** is the best *positional* support: Swift Step into your duel converts a 1v1 into a 2v1 without her committing early.

**Anti-synergies on your own team:** a second pure Flanker with no hitscan means nobody holds the mid-range angle and your team plays the front 3v5. **Mercy** is a bad pocket: you leave her line of sight every 6 s via Evade and every 15 s via Joyride. **Lifeweaver** is actively dangerous: a well-meaning Life Grip dismounts your bike on the ground, **deletes it outright if you are airborne**, and its grace period downgrades Rush-Burst into a stationary Burst mid-ultimate.

### Maps

By mode: **Flashpoint 50.4%**, **Push 50.4%**, **Control 49.9%**, **Escort 49.2%**, **Hybrid 48.8%**. The pattern is map size and route count. Large multi-objective maps let Joyride convert distance into tempo and give her losing fights that don't cost the whole map; choke-gated attack maps make her walk 250 HP into a held sightline.

**Best: Oasis (51.2%).** Three stages of wide rooftops, parallel side buildings and dense health packs that the Flanker passive upgrades to 125/300. City Center's rooftop ring and University's side balconies are bike-accessible via aerial launch and give off-angles that don't cross the enemy's main sightline. **Suravasa (50.8%)**, **Esperança (50.8%)**, **Antarctic Peninsula (50.3%)** and **Colosseo (50.3%)** reward the same thing: long rotations between objectives where a 4 s bike ride beats everyone else's reset.

**Worst: Eichenwalde (48.3%), Rialto (48.2%), King's Row (48.1%).** All three are tight, choke-first Escort/Hybrid maps where the flank routes are long, narrow and well-covered, and where the defender's high ground looks directly down the only approach. On King's Row first point especially, the only real flank is the left alley and every competent defence watches it: frontline with the team and use the bike laterally between the two statue-side angles instead.

**Control** rewards her most in one specific way: environmental kills. The bike's fixed 10 m/s knockback plus the ult's rush displacement make Lijiang Night Market and Control Center, Ilios Well and Nepal Village genuine bike-boop maps: 130 damage *and* a ledge is a free pick. **Push** wants you on the catwalks and side buildings flanking the robot, using Joyride for the long walk-back after a bad trade. **Flashpoint** is the mode where staggering is least punishing and rotation speed matters most, which is exactly her profile.

### Tricks & tech

- **Charge-and-dash** is the whole hero: hold Execution → Evade → release at contact. Dash does not interrupt the charge, and also covers a reload.
- **Aerial bike launch as a jump**: the launch grants extra upward travel, reaching high grounds otherwise inaccessible without a boost.
- **Getting stunned still launches your bike.** Stun, sleep, hinder and displace during Joyride dismount you *and send the bike forward*: bait it deliberately when you were going to launch anyway. An EMP hack is the exception and removes the bike entirely.
- **Ult-while-riding** is a free ground launch on top of activation: you keep the bike's damage and get the reload. **Ult-into-Evade** cancels the dash midway but **you keep the 75 overhealth**.
- **Body-blocking with the ult's lock-on:** align yourself so an enemy stands between you and their teammates; shots aimed at rear targets hit the front one instead. This is how a single burst kills a non-tank outright.
- **Bike separation:** the 10 m/s knockback interrupts a Roadhog hook chain or a Reinhardt charge: a bike into a charging Reinhardt can loop him into a wall.
- **The bike is her setup, not just her damage.** Ants' point: most DPS heroes need a teammate's engage or a specific angle to "get in" on a backline; Shion carries her own gap-closer, so she can appear from a direction the enemy wasn't watching and repeatedly change which angle she pressures faster than the enemy can rotate to answer.
- Bind quick melee away from anything you mash: it silently cancels an Execution charge and burns the cooldown.

### Ult usage

2400 charge, earned off non-tanks: tank damage returns 40% less. It is a **push-an-advantage** ultimate, not an engage. The correct triggers are: you are already a body up; the enemy's defensive ultimate has just been spent (or you want to force it); or the enemy backline is caught in open space. The wrong trigger is "it's up and the fight started."

It loses value against barriers (shots blocked, targets still acquired), armor (4 reduced instances per burst), deployable clutter (turrets and traps soak lock-ons), and hinder (Rush-Burst becomes a stationary Burst, and you are a −50% move speed target with no abilities). An EMP hack disables the inputs but does not end it: wait it out rather than panicking into a wall.

**The discipline rule: spend the third rush on the exit.** Two bursts of value and a clean disengage beats three bursts and a death every time, because dying with the ult spent hands the enemy the next fight on top of this one.

### Learning path

Drill, in order: (1) Execution's 0.7 s minimum-spread point using the live spread crosshair in the practice range, until you release at 0.7 s reflexively rather than holding to the 2.0 s auto-fire. (2) The charge-dash-release sequence against a moving bot, until the release lands within 0.2 s of dash arrival. (3) The bike chain, bump 30 → dismount launch 130 → Execution 140 = 300, as one motor sequence.

Three measurable benchmarks:
1. **Kira Pistols critical hit rate ≥ 35%** across a session. At 35% on a full magazine you bank 6.3 crits = 3.3 s of Faces of Death cooldown reduction per reload cycle, which is what makes the perk mathematically correct.
2. **Deaths per 10 minutes ≤ 7.8**: the DPS role average. Shion's population sits at 8.1; beating the role average on the hero with the worst average is the real skill gate.
3. **Kills per 10 ≥ 18 while damage per 10 stays near 8,000.** The failure mode is inflating damage with chip you never convert.

The plateau is almost always the same: mechanically capable players who flank on cooldown, take the angle before their tank commits, get cleared, and hand the enemy a 5v4. The fix is not aim. It is asking two questions before every entry, *is their backline actually punishable right now, and is my tank already committing?*, and frontlining when either answer is no.

## Sierra

Recon damage hero, released 14 April 2026 (Season 2: Summit, hero 51). 250 HP, 5.5 m/s,
no armor. Archetype: **poke-leaning brawler**. Counterwatch's shape index reads
POKE 80 / DIVE 80 / RUSH 40, which is generous; her honest effective band is **8–22 m**,
and past ~25 m she is a projectile hero pretending to be hitscan. Current standing:
**49.5% win rate, Tier C** across 177,636 tracked 5v5 matches
(counterwatch.gg, all ranks, updated 1 Oct 2026). The rank curve is the story:
50.1% in Bronze (17.8% pick) decaying to 47.5% in Master (5.2% pick). She is a hero whose
power is gated almost entirely by whether the enemy uses cover.

### Kit — exact numbers

| | Damage | Crit | Cooldown / cost | Speed & timings | Notes |
|---|---|---|---|---|---|
| **Helix Rifle** (primary) | 8.5/pellet, **17/volley** (2 pellets) | ✓ ×2 → 34/volley | 80 ammo, 2 per volley (**40 volleys/mag**), reload ≈1.50 s *(derived from 131.45 DPS-with-reload)* | 10.89 volleys/s, **185.13 DPS**; projectile 120 m/s, radius 0.225 m (0.15 base + 0.075 global) | Spread 3° → 0.5° over **0.75 s** of unbroken fire. Projectile: blocked by barriers, eaten by Defense Matrix / Kinetic Grasp, deflectable |
| **Tracking Shot** (secondary) | 35 | ✓ ×2 (70) — **only the dart**; tracking bullets cannot crit | 10 s | Cast **0.3 s + 0.4 s recovery**; projectile 140 m/s, radius 0.26 m; mark lasts **3 s** | Sticky. On hit: **full instant reload, spread snaps to minimum, and tracking bullets cost zero ammo** while the target is in LOS |
| **Tremor Charge** | **100** inner / **60** outer | ✗ | **7 s** (was 8.5, Sept 8 2026) | Cast 0.73 s; projectile 40 m/s; shockwave 12 m, 15° inner / 60° outer, **1.75 m** tall, climbs/drops 1.75 m | Knockback 6 m/s inner, 3 m/s outer (upward). Direct body hit = 100 only, shockwave still fires. Hits a barrier → barrier takes damage, **no shockwave** |
| **Anchor Drone** | — | — | **11 s**, starts on deploy | Deploy 40 m/s to **16 m**; grapple **19 m** at 22 m/s; **9 s** lifetime, **2 grapple charges**; 125 HP | Ignores barriers. Cannot be hacked or stunned, can be shot down. Hinder blocks the grapple but not the deploy. Hold the key = deploy + instant grapple |
| **Trailblazer** (ult) | 180 → 72 per bomb, **23 bombs** | ✗ | **2350** | Cast 0.8 s; 1 s fuse; 1–3 m radius per bomb; knockback 6 m/s up | 7 rows of 3 + a final row of 2, drone flies ≥2 m above ground and always diagonally if over-angled. Bombs are normal projectiles in flight — **Defense Matrix and Kinetic Grasp eat them**; Sombra's EMP destroys drone and primed bombs alike |

Non-obvious rules that decide fights:

- **Tracking Shot is a mag refill, not just an aimbot.** Empty the clip, then land the
  dart: you get an instant reload *plus* 3 s of ammo-free, minimum-spread fire. That is
  the single highest-value sequence in the kit: ~666 body damage in the window with
  *Locked In* (13.07 volleys/s × 17 × 3 s), 35 more from the dart itself.
- Tracking works while the target is within **~90° of your crosshair** and in line of
  sight. You can look away from a diving Tracer and still stream damage into the marked
  Reaper.
- **Phasing strips the mark**: Wraith Form, Fade, Recall, Kiriko's Swift Step. Cleanses
  that don't phase, Zarya bubble, Life Grip, do **not**; Protection Suzu does remove it.
- Genji can deflect the **dart**, but the deflected projectile carries no auto-aim.
- Re-pressing secondary **removes your own mark**: free target-switch, no cooldown loss.
- Grapple keeps momentum; **jumping mid-grapple ends it early and still launches you**.
  You can shoot, nade and dart while grappling. Shooting the drone into a cliff face
  destroys it instantly and eats the cooldown.
- **Recon passive**: damaging an enemy below half health reveals them for 3.5 s, timer
  refreshing from your last damage instance. Against a marked target the tracking stream
  refreshes that timer every ~0.09 s, so from the moment they cross 50% the enemy is a
  permanent team-wide wallhack until they break LOS *and* the timer runs out.

### Perks

**Minor: Full Flight**: deploy 16 → 20 m, grapple 19 → 23.75 m. **18% pick rate**
(13% at Champion, owperks.com, sampled from 17 Jun 2026).
**Minor: Tight Grip**: spread tightens 70% faster and widens 30% slower: time to
minimum spread drops from 0.75 s to ≈**0.44 s**. **82% pick (87% Champion).**

**Major: Medi-Drone**: the drone carries a 100 HP medkit, consumed on proximity (not on
grapple), once per drone, not consumed at full HP. **10% pick (17% Champion).**
**Major: Locked In**: hitting Tracking Shot grants **+20% attack speed for 2 s** →
222.16 DPS. **90% pick (83% Champion).**

Decision rule: **Tight Grip + Locked In is correct in roughly nine games out of ten**,
and the numbers justify the consensus rather than merely repeating it. Tight Grip is
worth ~0.31 s of full-accuracy uptime on every re-peek, which is 3–4 extra volleys
(51–68 damage) in a duel you open from cover. Take **Full Flight** only on Push and
Flashpoint, where the extra 4.75 m of grapple converts otherwise unreachable rooftops
into off-angles. Kajor's read that Full Flight is for "wider, more open maps" matches
that. Take **Medi-Drone** when the enemy has no reliable way to pop your drone and your
supports are already pocketing a diving tank: 100 HP on an 11 s cycle is ~9 effective
HP/s of self-sustain. Do **not** take it into Widowmaker or Hanzo: they can delete a
125 HP drone in one shot and you lose both the heal and the escape.

One piece of popular-but-dead advice: forum and Reddit threads from release still say
Locked In triggers on *pressing* the dart, hit or miss. That was patched **16 June 2026**:
it now requires a hit on an enemy hero. Sequencing that assumes a free attack-speed
buff is throwing a 10 s cooldown.

### Damage breakpoints

Per volley: **17 body / 34 crit**. Everything below is body shots unless stated.

| Target | Volleys | Time (base) | Time (*Locked In*) |
|---|---|---|---|
| 175 (Tracer) | 11 (187) | 1.01 s | 0.84 s |
| 200 (200 HP target) | 12 (204) | 1.10 s | 0.92 s |
| 225 (Sojourn, Widow, Pharah, Kiriko, Moira, Mercy) | 14 (238) | 1.29 s | 1.07 s |
| 250 (Ana, Ashe, Cassidy, Genji, Lifeweaver, Soldier, mirror) | **15 (255)** | 1.377 s | 1.148 s |
| 275 (Reaper, Vendetta) | 17 (289) | 1.56 s | 1.30 s |

Combos that close the gap:

- **Tremor inner (100) + 9 volleys = 253** → kills any 250 in 0.83 s of fire. With
  Locked In, 0.69 s.
- **Tremor inner + 5 volleys = 185** kills Tracer; **outer (60) + 7 volleys = 179** also
  does, so a clipped Tracer still dies.
- **Dart (35) + 13 volleys = 256** kills a 250. **Dart headshot (70) + 11 volleys = 257**
 : the dart is your only reliable crit, so aim it at the head even though the follow-up
  stream can't.
- **14 volleys = 238 leaves a 250 alive at 12 HP.** This is the single most common way
  Sierra loses a won duel: she wins the damage race by 0.09 s and stops firing to reload.
  Never stop at 14; dart instead and the reload disappears.
- 8 crit volleys (272) kill a 250, but her spread and 120 m/s travel make deliberate
  headshot hunting a losing proposition past ~12 m. Aim centre-mass and let hitbox
  height give you free crits at close range.

**Armor halves her.** Armor subtracts 7 per damage instance capped at 50%: an 8.5
pellet takes the cap, so every pellet does **4.25** and a volley does **8.5** into armor.
Shields take full damage. So, full mags into tanks (Role Queue pools, with the +150 tank passive):

| Tank | Pool | Volleys to break | Seconds of pure fire |
|---|---|---|---|
| Ramattra (425 HP + 100 armor) | 525 | ~37 | 3.4 s |
| Mauga (575 HP + 125 armor) | 700 | ~49 | 4.5 s |
| Sigma (350 HP + 250 shield) | 600 | ~36 | 3.3 s |
| Zarya (325 HP + 225 shield) | 550 | ~33 | 3.0 s |
| Winston (425 HP + 200 armor) | 625 | ~49 | 4.5 s |
| Orisa (300 HP + 300 armor) | 600 | ~53 | 4.9 s |
| D.Va (350 HP + 325 armor) | 675 | ~59 | 5.4 s |
| D.Mon (425 HP + 275 armor) | 700 | ~58 | 5.3 s |

That table *is* her matchup chart. A single 40-volley mag (680 raw) only just strips D.Va's
325 armor (38 volleys) and leaves her mech on ~320 health; into Mauga it leaves ~145 of 700. Counterwatch agrees. Mauga is her easiest
matchup at +11.8, D.Mon one of her hardest at +5.3.

Finally, remember there is no DPS-only anti-heal any more: the **global −30% healing
received on non-tanks (−15% on tanks)** applies to everyone. What's specific to Sierra is
*uptime*: the tracking window reapplies it every volley for 3 s through smoke, off-angles
and partial cover, which is why a darted support under Mercy beam still dies inside the
window.

### Macro playstyle

You are the team's **mid-range pressure valve with an escape**, not a sniper and not a
flanker. The formation you want: your tank engaging at 10–15 m, you on a **shallow-to-mid
off-angle** with the drone already deployed behind you, your second DPS holding the
opposite angle. Like any off-angle, this one only forces the enemy to answer you while your
team is actively pressuring them: the trigger to open fire from it is the moment your team
starts shooting, not the moment the angle looks clear. Kajor's warning under What to AVOID
makes the same point from the duel side: having tools to stand your ground up close is not
permission to walk forward on your own clock. Kajor's analysis of Amadou (NA's highest-ranked
Sierra, Champion 2) lands
on exactly this: the drone's two charges let you take **deeper swings than a Sojourn
would**, because the cost of being caught is one button instead of a death.

**First fight**: deploy the drone *before* the first shot is fired, at the retreat
position, not the push position. The 11 s cooldown starts on deploy, so a pre-placed
drone is free tempo: it either becomes an escape or expires and comes back. Open with
poke volleys into the tank to charge ult and perks, not with the dart. Hold Tracking Shot
for the first enemy who commits: her whole punish pattern is reactive.

**Cooldown trading**: Tremor Charge (7 s) is your anti-dive tax; never spend it on a
tank standing in the open. Tracking Shot (10 s) is your execution and your reload: if
you fire it into a full-health tank you have converted a kill button into ~200 chip.
Against a full-health Ramattra or Mauga it *is* correct, because those pools are thin
enough that burn damage forces a support cooldown; against Orisa or D.Mon it's wasted.

**Ult economy**: 2350, and damage into tanks yields **40% less** ult and perk progress.
Her raw 185 DPS means she still charges Trailblazer fast (the devs raised its cost 30% in
April for exactly that reason), but if your entire output goes into an Orisa you are
paying a 40% tax on the slowest-melting tank in the game. Split damage onto supports
whenever the angle exists: that's both faster charge and faster perk levels.

**Won vs lost fights**: after a won fight, do *not* chase with the grapple; you have no
cooldown left to leave with and you are a 250 HP body with a thick hitbox. After a lost
fight, grapple out on the *first* death, not the second. Sierra staggers badly because
her walk speed is a flat 5.5 m/s and the drone doesn't help you regroup unless you
pre-deploy it mid-rotation (deploy forward, grapple, repeat: worth roughly one extra
16 m step per 11 s on the walk back).

Your pick dictates teammates' positioning through the Recon reveal: call the reveal out
loud. A darted, sub-50% support is visible to your whole team for 3.5 s rolling, which is
what turns your chip into someone else's confirm.

### Micro playstyle

**Aim**: this is tracking, not flicking. Two 0.225 m projectiles at 120 m/s means you
lead roughly one body-width at 12 m and closer to three at 25 m. Lead *below* the head,
not at it: crit hitboxes and travel time don't co-operate, and the DPS difference
between a 100%-accurate body stream and an inconsistent crit hunt is enormous in your
favour.

**The core sequence**, in order, with timings:

1. Fire from cover to burn spread down (0.44 s with Tight Grip, 0.75 s without).
   **start the stream before you have a target in view**, because spread is a function of
   continuous fire, not of hitting anything.
2. Empty most or all of the mag.
3. **Dart at ~5–10 ammo remaining.** 0.3 s to fire, 0.4 s recovery. On hit: full mag,
   min spread, free ammo, +20% fire rate.
4. Stream for the full 3 s. If the target breaks LOS, the stream stops tracking: keep
   the crosshair where they will re-emerge, since the dart's UI mark shows through walls
   (white and large behind cover, red and small in LOS).
5. Tremor Charge as the execute at ≤100 HP, or pre-emptively at their feet if they are
   walking toward you.

**Tremor discipline**: throw it *in front of* a moving target, not at them: the
shockwave travels along the ground at 40 m/s and only reaches 1.75 m high. At chokes,
throw it directly at the enemy instead. Never throw it at a tank's head: above 1.75 m it
deals nothing. Be aware it makes your own follow-up *harder*, not easier: the knockup
adds vertical hitbox jitter. AbbyAZK is right that the "nade sets up your tracking shot"
pitch from the reveal stream doesn't survive contact with the game; use it as a finisher
or a zoning tool.

**Movement tech**: hold the drone key to deploy-and-grapple in one input. Grapple, then
**jump at the apex**: it cancels the grapple early and preserves momentum, launching you
further than the grapple alone and making you much harder to track mid-flight. Two
charges means in-and-out: swing to an off-angle, dart, kill, grapple back. You can fire
the whole time. Tap Interact to delete a drone you don't want to grapple to: there is no
destruction penalty, so there is no reason to keep a drone in a bad spot, and equally no
reason to hold the ability: a deployed drone is a started cooldown.

**Reload discipline**: with 80 ammo and 1.5 s reloads, the discipline is not "reload in
cover": it's "**dart instead of reloading**". Two full mags back to back with a dart
between them is 40 volleys + 3 free seconds + 40 volleys, with no reload animation at all.

### What to DO

- Hold your off-angle until your team starts shooting, then open fire: it only forces a response while your team is actively pressuring, not on a clear-looking angle alone.
- Deploy the drone on every rotation and before every engage. Free tempo, free escape.
- Dart on an *empty* clip, not a full one.
- Aim the dart at heads (70) and the stream at bodies.
- Open on Mauga, Ramattra, Zarya and Sigma; those pools melt on your timescale.
- Play interiors. Kajor's Blizzard World breakdown via Amadou: you suffer in the long
  approach to the pyramid building and come online *inside* it.
- Call Recon reveals; they are team-wide information, not a personal buff.
- Use Tremor Charge on flankers the instant they commit: 100 damage plus displacement
  wins the Tracer and Genji duels that her gun alone would lose at range.
- Re-press the dart to switch targets when a lower-HP body walks into view.

### What to AVOID

- **Don't duel at 25 m+.** Your projectile is slower than Lifeweaver's thorns; every
  hitscan on the roster beats you at that range and knows it.
- **Don't dart a full-health Orisa or D.Mon.** Armor halves you; you've spent a 10 s
  cooldown to do ~200 to 450.
- Don't stop at 14 volleys on a 250 HP target.
- Don't grapple *into* the fight without an exit charge banked.
- Don't take Medi-Drone into a sniper. Don't take Full Flight on a corridor map.
- Don't believe "Locked In works on the press": patched 16 June 2026.
- Don't treat her as a flanker because her close range is strong. Kajor's warning is
  precise: having tools to stand your ground up close is not permission to walk forward;
  you push *after* a poke advantage or a support cooldown is spent, not before.
- Don't ult for kills by default. Half the time Trailblazer's value is zoning: forcing
  a scatter that your team converts.

### Matchups

**DPS you beat**: **Torbjörn** (+5.4 for Sierra): you out-range his turret's
punish and your Tremor clears it off ledges; **Reaper** only while your drone is up,
since Wraith Form removes the mark and a surprise Shadow Step catches you once it is
spent (ChoiceOW); **Bastion** in turret form,
who cannot dodge a dart and dies to a tracked stream. **Mirror Sierra** is a pure
first-dart contest: the one who darts second wins, because the first dart telegraphs a
1.4 s commitment.

**DPS you lose to**: **Genji** (+6.4 against you) is contested: a Sierra guide calls her a soft counter to
Tracer and Genji up close, so he wins only if he Deflects the dart and closes, and loses
if he dives while you still hold Tremor Charge and the dart. When it goes his way,
Deflect eats the dart and Dash resets break the 3 s window.
**Widowmaker** (+5.4) is contested: counterwatch is the only support, and The WatchOver
says to avoid Widow and Ashe into Sierra because she "can spam down those sight lines". **Hanzo** (+3.5) and **Anran** (+3.4, counterwatch rating only) for range and burst
reasons. **Soldier: 76** (+1.7) is a near-coinflip that tips on range: inside 15 m you
win on raw DPS, outside it his hitscan wins. **Sojourn, Cassidy and Emre** are better
generalists. Kajor is blunt that Sierra is not better than any of them, and the honest
answer to "when do I pick Sierra over Sojourn" is: tight maps, low-armor enemy tanks, and
comps where your team can convert reveals.

**Tanks**: easiest are **Mauga (+11.8), Junker Queen (+6.4), Zarya (+6.0), Domina
(+4.4)**: big, low-armor or shield-based pools on your damage type. Hardest by rating are
**D.Mon (+5.3)** and **Winston (+5.1)**: Winston's bubble denies your projectiles, his
beam tracks you automatically and 200 armor halves you; D.Mon's 275 armor plus Power
Barrier (650 HP) simply eats your primary fire. **D.Va** is the real hardest tank despite her −1.4 rating: The WatchOver
calls her "the hardest counter in the entire game" to Sierra, and Kajor and Moreweth agree,
because kill-feed data understates Defense Matrix: she can delete a Tracking Shot,
your whole stream and the Trailblazer bombs in flight.

**Supports who ruin you**: **Moira is her single hardest counter (+6.6)**. Fade strips
the mark outright, her heal output out-paces your chip on a non-darted target, and her
damage orb punishes you for standing still to tighten spread. **Kiriko (+2.1)**: Protection
Suzu cleanses the mark (KarQ) and she has the mobility to break LOS on reaction. **Lifeweaver**
Life Grips a darted teammate behind cover: the mark survives, but line of sight doesn't,
so your free window evaporates.

### Synergies

**Best tank: D.Mon (54.3% paired win rate)** creates the enclosed, LOS-dense fight where
her range weakness stops mattering and her tracking never loses sight of a target.
Reinhardt's shield gives you a cover edge to burn spread against, and Earthshatter plus a
dart is a 3 s execution window on a downed target.

**Best DPS: Torbjörn (55.9%)**: the highest-synergy partner on the board, because his
turret forces enemies to break cover in a predictable direction and your tracking punishes
exactly that. **Symmetra (53.1%)** gives teleporter access to off-angles her 19 m grapple
can't reach.

**Supports**: **Brigitte + Juno** is the pairing Kajor identifies: sustain to hold a
mid-range angle plus speed to take it, letting Sierra burn a low-armor tank early the way
Cassidy does with headshots. **Mercy** is a strong pocket precisely because your DPS is
sustained rather than burst: 185 base becomes 240+ boosted, and with Locked In that's a
full second cut off every 250 HP kill.

**Anti-synergy on your own team**: a second slow-projectile hero (Pharah is mechanically
a great partner but leaves you with zero hitscan on the team, so any enemy Pharah or Echo
goes unanswered) and **Sombra**, whose EMP will destroy your Trailblazer bombs if you ult
into it. Also: playing Sierra *with* a dive tank that abandons the mid-range fight leaves
you alone on an off-angle with no cover partner.

### Maps

**Best (counterwatch, all ranks):** Midtown **50.8%**, Circuit Royal 50.7%,
Blizzard World 50.7%, Numbani 50.7%, Route 66 50.4%.
**Worst:** Aatlis **46.5%**, Busan 48.2%, New Junk City 48.5%.
**By mode:** Escort 49.9% > Hybrid 49.8% > Push 49.5% > Control 48.6% > Flashpoint 48.1%.

There's an apparent contradiction worth resolving: Kajor's Amadou footage argues she
thrives on tight maps like Suravasa and Aatlis, but Aatlis is statistically her worst
map. Both are right about different things. Her **fight geometry** wants tight interiors;
her **map geometry** problem is the long, open, coverless rotations *between* Flashpoint
points, where she walks at 5.5 m/s and gets picked by anything hitscan. Blizzard World is
the cleanest expression of the same rule at a smaller scale. Amadou's own breakdown is
that she struggles in the long open approach and comes online once the fight is inside
the pyramid building.

Concrete geometry: **Blizzard World** second point: the interior balconies around the
Hearthstone building are 16 m drone hops from the ground floor, so you can hold a
high-ground angle, dart, and grapple down through the roof gap when dived. **Circuit
Royal**: grapple the elevator-shaft ledges on second point for an off-angle onto the
payload without exposing yourself to the long first-point sightline, which is Widowmaker
territory you should never contest. **Route 66**: the diner interior and the overpass
beams are both within a single deploy; Tremor Charge down the narrow bridge approach hits
the full 60° cone because the walls prevent spread-out. **King's Row**: first-point
alley and the interior of the second-point building are both ideal; the open statue
courtyard is not. **Control** is her worst mode for a structural reason: capture points
are open rings with high ground on all sides, which is exactly the fight where her
travel-time projectile and 5.5 m/s body are worst. On Busan Sanctuary and Nepal Sanctum,
strongly consider a different hero.

**Push** (New Queen Street, Colosseo, Esperança, Runasapi): take Full Flight and use the
side buildings; the robot's fixed path means Trailblazer down the barrier line is
reliable zoning. **Flashpoint**: play the interiors, use every rotation to leapfrog with
the drone, and do not contest open ground.

### Tricks & tech

- **Grapple-jump launch**: jump during the grapple to cancel it early and keep momentum.
  more distance than the grapple, less predictable arc.
- **Free-ammo cycling**: dart at low ammo, fire the whole 3 s window (no ammo consumed),
  and you emerge with a full 80. mL7 demonstrated the practical version: body-shot a
  Winston to empty, dart, and finish without ever reloading.
- **Look-away tracking**: within ~90° of your crosshair the stream still curves to the
  mark. Track a marked target while watching a flank.
- **Drone as bait**: a 125 HP drone in an obvious spot pulls a Widowmaker shot or a Hanzo
  arrow. There's no destruction penalty, so a drone spent as bait costs you nothing but
  the 11 s you were already paying.
- **Mark cancel**: re-press secondary to strip your own mark and immediately re-dart a
  better target: the cooldown is already running either way.
- **Audio**: her fire volume was reduced 12 May 2026, so she is quieter than she was at
  release. Conversely, the drone deploy is loud and telegraphs your angle: deploy it
  during your team's ult or the tank's engage.
- **Ult angling**: the drone flies at least 2 m above ground and travels diagonally if
  you over-angle it. Aim slightly upward to widen the bomb grid, flat to tighten it.
  Bombs begin ~8 m in front of you and reach ~30 m.
- **Ult denial to know about**: Defense Matrix, Kinetic Grasp and Sombra's EMP all
  neutralise Trailblazer. Check for a D.Va or Sigma before committing 2350.

### Ult usage

Trailblazer is a **1 s-fused, 23-bomb carpet along a fixed line**. Treat it as area
denial that sometimes kills, not as a kill ult that sometimes zones.

Hold it for: (a) enemies locked into a fixed area: **Mauga's Cage Fight is the textbook
case**, since nobody inside the circle can walk out of the bomb line; (b) chokes and
corridors on Suravasa, Aatlis interiors, King's Row alley, Route 66 bridge; (c) breaking
a stalled defensive hold where you need a scatter rather than a pick. Combo it with
**Tremor Charge thrown first**: the knockup lands them back inside the 1 s fuse: and
with Earthshatter or Graviton, where the fuse timing is forgiving enough that you can ult
*after* the CC lands and still catch everyone.

It loses value the moment the enemy has open ground behind them (they simply walk out of
a 1 s fuse), or a Defense Matrix. Bait it out of the enemy's hands by forcing a fight in
a doorway; bait *theirs* by pre-deploying your drone so they see a grapple exit and
hesitate. Charge economy: at 2350 with a 40% tank-damage penalty, the fastest honest route
is darting supports on off-angles, not farming the tank.

### Learning path

Drill in this order:

1. **Spread management.** In the practice range, fire continuously and learn what 0.44 s
   (Tight Grip) feels like. The habit to build: start the stream *before* you peek.
2. **Dart-on-empty.** Train the reflex to press secondary at ~5 ammo instead of R. Until
   this is automatic you are playing at roughly 70% of her output.
3. **Tremor leading.** 40 m/s, 12 m, 1.75 m tall. Throw in front of moving targets, at
   stationary ones at chokes.
4. **Drone pre-deploy and grapple-jump.** Two charges, deploy before the fight starts.

Measurable benchmarks:
- **Weapon accuracy ≥45%** over a session (she's a two-projectile spray hero; below 40%
  you are firing at range you shouldn't be).
- **Tracking Shot hit rate ≥55%** and **≥6 uses per 10 minutes**: under-use is as common
  a failure as missing.
- **Deaths ≤8.0 per 10 minutes** (the tracked damage-role average is 7.8; Sierra's own
  average is 8.0). If you're above 9, you're pushing through chokes without a grapple
  charge.

The plateau is almost universal and almost always the same thing: players who learn her
gun stall at the point where **good opponents simply use cover**. Her win rate falls
from 50.1% in Bronze to 47.5% in Master for exactly this reason. Tracking Shot's 3 s
window and 0.7 s cast are trivially beaten by a half-second of wall. Breaking through
means changing what you're aiming for: stop hunting darts on healthy targets across open
ground, and start using the dart as an **execute on a committed target inside 15 m**,
with the drone already placed for the exit. That is the whole difference between a
metal-rank stomper and a Champion-rank Sierra.

## Sojourn

**Sharpshooter · Poke · effective band 15–40 m.** Counterwatch currently records a 45.7% win rate across 124,091 community-tracked all-ranks matches; owherostats reports 45.63% win rate and 12.3% pick rate. Her win rate climbs with rank (44.5% in Silver → 48.9% in GM+, pick rate 8.9% → 18.2%). Sojourn is a two-step killer: build charge with primary fire, then convert it with a rail before the target is healed or saved.

### Kit — exact numbers

| Element | Numbers | Non-obvious rules |
|---|---|---|
| **Railgun (primary)** | 9 dmg, ×2 crit (18), 16 shots/s, 45 ammo, 1.2 s reload, 150 m/s projectile, 0.175 m radius, **no falloff**. Spread max 1.6° vertical / 0.64° horizontal, reached after 12 shots. 144 DPS firing, ~100.9 with reload. | Projectile — **eaten by Defense Matrix / Kinetic Grasp, reflected by Deflect and Javelin Spin**, blocked by barriers. Energy: **5 per hero hit, 10 per crit, 1 per object/deployable**. Energy gain is **unaffected by damage modifiers** — armour, Mercy boost, Amp Matrix all change damage, never charge. |
| **Charged Shot (secondary)** | Damage = **20 + stored energy**, linear. 1 energy → 21; 100 energy → 120. **Crit ×1.5** (max 180). Falloff **40–60 m** (50% at 60 m). Recovery **0.64 s**, no cast-up. Hitscan, 0.14 m radius, zero spread. **Pierces enemy heroes** (no longer needs Overclock). | Hitscan, but **still eaten by Defense Matrix and Kinetic Grasp, reflected by Deflect and blocked by Javelin Spin** (hitscan is not immune to them), and blocked by barriers. Crit is "lesser critical": ×1.5 and it **ignores Bruiser critical-damage resistance**. |
| **Energy economy** | Max 100 (150 with Overcharged during Overclock). Decay starts **9 s after your last energy gain**, then **15/s** — a full 100 empties in 6.67 s. | Any hit marker refreshes the 9 s timer, including barriers and deployables (1 energy each). Disruptor Shot has **not** generated energy since 16 Dec 2024. |
| **Power Slide** | **7 s** cooldown, 1 s duration, 13 m slide / 11.7 m jump, jump vertical 17 m/s. Speed +160% ground slide, +280% air slide, +273% jump horizontal. | **Evasive** — passes through enemy bodies. You can shoot and use abilities throughout. Slide can start mid-air; the **jump cancel only fires off a walkable surface**. It is a *movement ability*: **ended by Displace, EMP hack, Hinder, Sleep, Stun** (Ram vortex, Orisa javelin, Ana dart all kill it). Speed buff ignores the global speed cap. Breaks fences while sliding on ground, not while leaping. |
| **Disruptor Shot** | **15 s** cooldown, 90 DPS, **315 total** over 3.5 s, 4 m radius, 30 m max range, 40 m/s projectile. **No crits.** | **Armour-piercing — full damage to armour.** The projectile is destroyed by Defense Matrix, Kinetic Grasp, Javelin Spin, Power Matrix and Kekkai Sanctuary, and *reflected* by Deflect, but only before it lands. It collides with barriers and then **the AoE pierces barriers and heroes**. The orb's centre needs line of sight. Damage is **"fixed": Amplification Matrix does not amp it**. No self-damage, no self-slow. |
| **Overclock (ult)** | **2300** charge. 100 energy/s regen, 8 s, cast 0 + 0.74 s. **Instantly reloads.** 120 DPS firing at max charge, 130.5 DPS firing on every recovery. | **"Transformation" — not ended by Displace, EMP hack, Sleep or Stun.** You can ult through a Sombra EMP and finish it asleep. Charge cycle at base = max(0.64 s recovery, 1.0 s to refill) ⇒ ~**8 max-charge shots**; with Overcharged the refill is 1.5 s ⇒ ~**5 shots**. |
| **Sharpshooter passive** | Crits cut movement-ability cooldown by 0.75% of damage: **Railgun 0.135 s**, **Charged Shot 1.35 s**, **Overcharged 1.9125 s**. | Partial-charge rail crits scale proportionally (a 90-damage crit = 0.675 s). This is the worst version of the passive in the sub-role: you need **~52 primary headshots** to refresh Power Slide from zero. Treat it as a rounding error on primary and a genuine 1.35 s rebate on rails. |
| **Sojourn herself** | **225 HP**, no armour, no shields, no self-sustain. | 250 → 225 on 26 Aug 2025 in exchange for 15→16 shots/s and Power Slide 8→7 s. |

### Perks

**Minor: Overcharged (61% pick, owperks):** +50 max energy while Overclock is active. Max Charged Shot goes 120 → **170 body / 255 crit**. That 255 is the only number in the kit that one-shots a 250 HP hero.
**Minor: Deceleration Field (39%):** Disruptor Shot slows 25%, ends the instant the target leaves the zone.

Take **Overcharged** by default; it is what the pros take. Take **Deceleration Field** when the enemy has a hero whose escape is a straight line through your orb, Venture burrow-out, Doomfist walking out of the zone, a Lúcio/Tracer speed run at your angle, or on a map where you can only zone one choke and need people stuck inside it rather than dead.

Top-500 guide Shogattsu pushes back on the "always Overcharged" consensus: his current pick is **Deceleration Field**, on the logic that it strengthens the *neutral*: the extended slow-window on a landed orb turns an even poke exchange into an opening pick far more often than the games actually reach an ult-for-ult exchange where Overcharged's bigger crit matters. His framing: Overcharged is for ult fights, Deceleration Field is for every other fight, and most fights are the second kind. Treat this as a live disagreement between strong players rather than a settled call: on maps with a genuine dive threat, Deceleration Field earns its keep twice over.

**Major: Dual Thrusters (75%):** second Power Slide charge; jump height converts to lateral distance.
**Major: Friction Generators (25%):** Power Slide generates up to **75 energy** while sliding (buffed 50 → 75 on 16 Jun 2026).

**Dual Thrusters is the default.** Two charges on a 7 s cooldown let you enter an angle and leave it. Friction Generators is the alternative when you need charge before entering an angle: a full slide generates up to 75 energy, but trades the second escape for it.

### Damage breakpoints

Charged Shot headshot = 1.5 × (20 + E). Solve for what actually dies:

- **175 HP (Tracer):** needs **E ≥ 97**. A near-full rail one-taps Tracer. Nothing else in the game dies to one Charged Shot.
- **200, 225, 250 HP:** impossible. 1.5 × 120 = 180 is the hard ceiling. A max-charge headshot leaves a 225 HP target on **45** and a 250 HP target on **70**.
- **With Overcharged inside Overclock:** 255 crit / 170 body. 255 kills every 250 HP squishy outright and 170 body-shots leave 225 HP heroes on 55.
- **Amplification Matrix:** Baptiste window doubles Charged Shot. A **120 body shot becomes 240**: that is a body-shot kill on every 225 HP hero and a Mercy/Lúcio/Kiriko delete without needing the head. Call the window before you have 100 charge, not after.
- **Mercy damage boost** applies to Charged Shot: its current +25% raises a 180 max crit to 225, enough to kill a 225 HP hero without mitigation. It does **not** speed up your charging: energy ignores damage modifiers.

Follow-up arithmetic at 16 shots/s (0.0625 s per shot):
- 225 HP after a max crit: **45 left = 5 body shots (0.31 s) or 3 crits**.
- 250 HP after a max crit: **70 left = 8 body shots (0.50 s) or 4 crits**.
- 225 HP after a max **body** shot: 105 left = 12 body shots (0.75 s). This is the trade you lose: three quarters of a second of tracking is enough time for lamp, suzu, Petal, Life Grip or a corner.
- Disruptor Shot's **315 total** finishes any squishy you have railed, but over 3.5 s. Its real use is denial, not damage.

**Anti-heal:** the global passive (−30% healing received on non-tanks, −15% on tanks, non-stacking) is the reason the two-step kill works at all. One railgun tick applies it. Practically: chip the target *before* the rail, not after: your 45-HP leftover is being healed at 70% rate, which converts a lost duel into a won one against Ana/Baptiste-tier throughput.

**Tanks are energy, not targets.** Armour subtracts 7 per hit (50% floor below 14 damage), so primary body shots hit armour for **4.5** and crits for **11**. D.Va's 325 armour is **73 primary body shots** on its own. Meanwhile energy still pays 5/10 per hit, and the tank passive gives you **40% less ult and perk progress** off them. So: shoot the tank to fill the rail, shoot the tank with Disruptor Shot (armour-piercing, full 90/s), never shoot the tank expecting a kill, and never let tank damage be how you build Overclock.

### Macro playstyle

The correct mental model, and it is not the popular one: **Sojourn is not a high-ground hitscan. She is a mid-line poke hero who visits high ground when she has rail.** Nicky's framing is the right one: hold a static angle behind your tank, farm energy, and only *then* pay the mobility to take a deep angle, because an uncharged Sojourn on an off-angle is a 225 HP body with no gun.

Divide every fight into three phases. **Pre-fight:** stand where the fight is going to happen, one slide from cover, poking to build charge and to force cooldowns. **Mid-fight** begins the moment someone commits irreversibly (an ult drops, the tank walks in). That is your cue to spend Power Slide on a *new sightline*, not on escape: the enemy backline has already oriented to the old angle. The mechanism is the same one behind every off-angle in the game: a new sightline only forces the enemy to respond while your team is actively pressuring them at that same moment, so the trigger to take it is that commitment, not a fixed distance or a countdown you set yourself. **Post-fight:** push forward to deny cooldowns and stagger, then reset to the identical pre-fight spot.

Spilo's rule on the slide is the single highest-leverage macro habit: **if there is no dive threat, Power Slide is a grapple, not a panic button.** Widowmaker players who hoard grapple against a brawl comp are throwing, and so are you. Use it off cooldown to open sightlines the enemy has already positioned to avoid: but time it to a teammate's pressure elsewhere, so the enemy cannot put five resources on your angle.

**Cooldown trading is your entry permission.** Kajor's dive rule: push forward the moment the enemy dive has spent its engage. Ball after Piledriver, Winston after Bubble, Doomfist after Block. Baiting means applying pressure and *leaving immediately*, forcing Kitsune/lamp/beat and then taking the angle once it is gone. The test before you commit to any position: *do I mind being pushed or dove here?* If the answer is yes, the position is wrong.

**Reading ult exchanges.** Shogattsu's framing extends the cooldown-trading rule to full ultimates: when the enemy answers your team's engage ult with their own defensive/counter ult (their Overclock neutralizing your Genji's Dragonblade, for instance), do not immediately trade your Overclock back: watch their ult timer run out first. An enemy who has already spent Overclock to survive has nothing left to contest your next commitment, so your own OC lands practically uncontested. The sequence to look for is: they ult defensively → their ult timer expires → *then* you commit, not the reverse.

**Ult economy:** 2300, with 40% reduction off tanks. Overclock is worth pressing to deny setup, not only to kill: an early Overclock that forces the enemy Tracer off her angle and makes two supports burn ultimates is a two-for-one you survive. Hold it when the enemy has a live Suzu/Lamp/Beat *and* you have no angle; spend it when your team commits or when the enemy has to walk through a fixed doorway.

**Discipline:** you have no sustain and 225 HP. If you died holding 80 energy, your positioning was bad, not your aim. Respawning with a dead rail on a 12-second walk is the worst state in the kit: on rotation-heavy modes, hit anything (barrier, turret, mine) to keep the decay timer alive.

### Micro playstyle

- **Rebind.** Shogattsu recommends putting the projectile SMG on right-click and the hitscan rail on left-click, so the precision flick uses the usual primary-fire input.
- **Rail patience beats rail spam.** Shogattsu recommends building above 50 charge when no good rail is available: a higher-charge shot is a larger threat, and a visibly full-charge Sojourn can deny peeks before firing.
- **OC micro: bank the charge first.** Immediately before pressing Overclock, dump your current rail charge into a target (ideally a confirmed hit), *then* activate. Overclock instantly refills to full, so you get one "free" charged shot at the start of the ult window instead of losing that charge to the cast. Against a support about to pop their own ult (a Lúcio with Sound Barrier up), a full-charge shot followed immediately by Overclock can kill them before they get to press their button.
- **Two aim modes, one transition.** Primary is a 150 m/s projectile that you lead; Charged Shot is instant. What separates top Sojourns is the speed of the switch from leading a moving target to a static-crosshair flick on the same target. Drill that transition specifically, not aim in general.
- **Burst in nines.** Spread reaches maximum after 12 shots. At range, fire ~9-shot bursts and pause to reset; inside 20 m just hold it down.
- **Don't rush the rail.** The most common high-ELO fix: take a fraction of a second of stillness before firing. Missing a rail costs you the whole fight's charge.
- **Slide mechanics.** Slide → jump = the standard escape. **Jump → slide → jump** gains extra height at the cost of horizontal distance; use it to reach ledges from directly underneath. Mid-air slide recovers a boop. Slide passes through enemy bodies, so you can escape *through* a Reinhardt.
- **Disruptor Shot at your own feet** costs you nothing and is the correct anti-dive answer: Genji dash, Winston jump, Reaper TP: orb on your feet, pre-aim the head, slide out.
- **Bait Deflect with the glow.** A charged rail visibly glows; facing a Genji with 100 energy often makes him press Deflect first. Then fire.
- **Reload discipline:** never reload with energy you can spend; Overclock reloads for free, so mag-dumping into a barrier before ulting is free charge and free ammo.
- **Overclock micro:** keep firing the SMG between charged shots. Players freeze up lining the rail and lose 8 seconds of 144 DPS. The SMG hits also feed nothing during Overclock: but the damage is real and the anti-heal is real.

### What to DO

- Spend Power Slide on a new sightline the moment your team commits, not before: the angle only forces a response while your team is actively pressuring the enemy.
- Farm energy on the enemy tank and on barriers, kill with it somewhere else.
- Enter angles on your team's timing; leave them on your own.
- Pre-place Disruptor Shot on the corner a Roadhog/Sigma must peek from, on the lane a support must cross, or on a staircase: 30 m range, and remember the orb's centre needs LOS.
- **Deny lateral entry, not just damage.** BKAir's habit: throw Disruptor Shot into the doorway or gap an enemy needs to flank through, not onto their body. A zone they cannot walk into for free is worth as much as a zone that hurts them: it protects a support standing behind you as reliably as it punishes a target standing in it.
- **Angle from where you deny the backline, not from where you can see the most.** Shogattsu's angling rule: the correct sightline is the one from which *you* can reach the enemy backline if they overextend, while they *cannot* reach yours without walking into your rail first. Compare the angle before taking it: if swinging to reach your backline exposes them to a straight walk-up, that is the wrong side of the choke to hold.
- Combo a naturally built rail into Overclock for back-to-back kills, so the first kill happens before the enemy knows you ulted.
- Against dive tanks, check where they are *before* you take the angle, and leave before they arrive rather than after.
- Use teammate hitboxes as cover when low: a Bastion or Reinhardt body eats a lot of poke.

### What to AVOID

- **Sitting on high ground with no charge.** This is the single most common losing pattern and the popular advice ("Sojourn is a high-ground hitscan") is what causes it.
- **Hoarding Power Slide against comps that cannot dive you.** You are refusing free sightlines for an escape from a threat that does not exist.
- **Shooting armour for damage.** 4.5 per body shot into D.Va while your supports fight 5v4 is the definition of throwing.
- **Firing low-charge rails.** A 40-energy rail is 60 damage for your entire fight's economy. Fire a rail below ~60 energy only to finish a confirmed kill.
- **Premature Disruptor Shot.** The most-repeated pro critique: the orb gets thrown 3 seconds before the fight starts and is off cooldown-value when the choke actually matters.
- **Feeding Disruptor Shot to charge-based heroes**. Zarya bubble and Doomfist Power Block both eat it and convert it into their win condition.
- **Ego-peeking Widowmaker.** You have 225 HP and she has a one-shot. Change the sightline; do not contest it.

### Matchups

**DPS you beat:** Reaper and Torbjörn are Sojourn-favoured. Reaper's teleport is telegraphed: orb his feet, pre-fire the head, then slide. Torbjörn is a large hitbox with a destructible turret that refreshes your decay timer. **Tracer is contested:** Kajor says she "can be difficult to deal with" because she dodges Disruptor Shot, the rail and even the SMG. High ground gives you a slide exit; on flat maps force her down narrow lanes where her pathing is predictable.

**DPS you lose to:** **Genji (+3.6)**. Deflect eats your projectile primary and he closes distance you cannot escape vertically. **Venture (+3.0)**: burrow bypasses high ground and the drill-dash combo one-shots you at 225. **Vendetta (+2.8)**, **Hanzo (+2.8)**, **Anran (+2.8)**. Against Hanzo keep sightlines short; his Storm Bow beats you at range, you beat him inside 25 m. Ashe is a favourable duel, big hitbox, slowed while scoped, as long as you do not eat Dynamite.

**Tanks:** Wrecking Ball is the hardest tank matchup; D.Va, Winston and Hazard also punish you once Power Slide is spent. Doomfist is contested: Kajor's default is to force out the 525 HP, no-armour, big-hitbox tank, so he is dangerous while Power Block and his other cooldowns are up. Against Ball, actively track him rather than autopiloting; against Winston, orb your feet and shoot his face; against Ram, slide early or slide and jump out of Vortex at the last moment. D.Va's Matrix eats your rail, so slide away, keep spraying until she must drop Matrix, then rail. Sigma is an overrated counter: rotate around his static Experimental Barrier. Mauga and Roadhog remain farm targets, but spend the rail on someone else.

**Supports who ruin you:** **Mercy (+4.3, a counterwatch rating built almost entirely on saves; no creator calls her a counter)**: a pocket denies every follow-up breakpoint and Resurrect undoes the pick you spent a full rail on. **Lifeweaver (+4.2)**. Petal removes your target vertically and Life Grip removes it laterally; your orb does not pass through a Petal, so shoot the platform's edge instead. **Kiriko (+1.5)**: tiny hitbox, and Suzu times perfectly against a two-step kill. Baptiste lamp is the specific button that converts your rail into zero value.

### Synergies

**Best duos (counterwatch):** Torbjörn (51.5%), D.Mon (50.4%) and Venture (50.1%). Forward pressure creates the commitment moment you need to reposition onto a new sightline; Torbjörn's turret can also force enemies from cover into your rail line.

**Best supports:** **Baptiste** for the window one-shot (120 body → 240 through Amp Matrix) and for lamp covering your angle. **Lúcio** speed is how Sojourn out-rotates a Sigma shield: without it she cannot beat static barrier repositioning, where Freja simply flies over it. **Brigitte + Kiriko** is the pro-play pocket pattern: Brig's packs and short-range denial let you take and hold an aggressive angle that would otherwise be a death sentence, and Kiriko's teleport covers the retreat.

**Anti-synergies on your team:** a second long-range poke hero who wants the same angles (Widowmaker, Ashe): you are then two heroes with no space-making and one of you is redundant. Sojourn plus a fully passive brawl tank is the worst case: no commitment moment ever arrives, and you spend the game holding charge you never spend.

### Maps

**Best (counterwatch):** Suravasa 47.6%, Antarctic Peninsula 46.9%, Esperança and Circuit Royal 46.8%, then Lijiang Tower 46.8%. **Worst:** Aatlis 45.1%, Dorado 44.7% and Hollywood 44.6%. These live figures move, so use them as map context rather than a reason to force a hero.

- **Escort:** Circuit Royal is the archetype: long flat lanes suit a horizontal escape, and second point's open stretch lets you hold 35–40 m rails at the edge of falloff. Havana's balconies give you charge on the walk-up. Watchpoint: Gibraltar is your worst map because first point is a pure Widowmaker/Ashe sightline you cannot contest, and the interior segments are too tight for 40 m angles.
- **Hybrid:** King's Row first point: do not fight in the hotel choke where Junkrat and brawl own the space; swing wide and take the high ground. Blizzard World second point: do not duel up the stairs; slide to the high ground beyond them, which opens the whole room. Hollywood's short sightlines and vertical ambushes are why it sits near the bottom.
- **Control:** Busan Downtown and Sanctuary give layered high ground you can rotate between on one slide charge; Nepal Sanctum is a farm zone against Roadhog-type tanks. Ilios Lighthouse and Ruins have the well-known max-range Disruptor Shot arcs that clear the lip and land on the point from outside LOS of the defenders.
- **Push:** New Queen Street is long, flat and open: the exact geometry where Sojourn's lateral escape beats Freja's verticality. Esperança's high grounds are accessible but contested by flyers.
- **Flashpoint:** Suravasa is currently her best map (47.6%). Flashpoint punishes dead energy: rotations exceed the 9 s decay delay, so tag anything on the way. Aatlis and New Junk City reward pre-placing Disruptor Shot on the single approach lane each objective has.

### Tricks & tech

- **Slide-jump ledge climbs:** jump → slide → jump reaches heights a plain slide-jump cannot; you must start near the edge of the target ledge since you trade horizontal range for it.
- **Mid-air slide** recovers from boops and Rocket Punch knockback; the jump cancel then needs a walkable surface, so slide first and jump the instant you touch anything.
- **Decay-timer refresh:** one bullet into a barrier, a Torbjörn turret, a Junkrat mine or a Widowmaker Venom Mine resets the 9 s clock and pays 1 energy. Use it during rotations and during long holds.
- **Orb through barrier:** Disruptor Shot detonates *on* a barrier but the AoE **pierces it**: you can zone the space behind a Reinhardt shield without breaking it.
- **Collateral rails:** Charged Shot pierces heroes. Lined-up enemies in a hallway are a double kill; it is worth deliberately creating the hallway (Nicky's "hallway" habit: bait enemies into single-file lanes and align your crosshair along the lane).
- **Overclock through CC:** Overclock is a transformation, so an EMP hack, Sleep, Stun and Displace do not cancel it. If you are going to get slept, ult first.
- **Audio:** Overclock's activation is loud and the charged rail glows. Both are baits: pop Overclock from behind cover to pull a defensive ult, or hold a glowing rail on a Genji to draw Deflect.

### Ult usage

Overclock costs 2300 and your cheapest charge source (the enemy tank) pays 40% less. That means your ult economy is gated on hitting squishies, which is the same thing your win condition is gated on. Sojourn does not get "free" ults by farming.

Three legitimate uses, in order of frequency: (1) **open the fight** to deny the enemy their angle setup, which is worth doing even if you get zero kills, forcing a Tracer or a flanker off their angle wins the fight from the front; (2) **bait ultimates**, if pressing Q makes the enemy spend Beat plus a defensive ult, you took a two-for-one and can retreat; (3) **finish** a fight where the enemy is positionally committed and cannot walk away.

Combo it with your own natural rail: fire a full-charge shot, *then* press Overclock, so the follow-up lands before anyone reacts. Pair it with Baptiste window (the amp applies to every charged shot in the 8 seconds) or with a Lúcio beat that lets you walk onto a sightline. Take **Overcharged** and you are hunting 255-damage one-shots on 250 HP heroes at five shots per ult; skip it and you are pumping eight 120s. Against squishy-light, armour-heavy comps the eight-shot version is better; against a Mercy/Ana/Ashe backline the 255 breakpoint is the whole reason to press the button.

It loses value when: the enemy has lamp/suzu/Petal up and grouped, when you use it from a position with only one target visible, or when you use it because it was available rather than because someone is trapped.

### Learning path

**Drill first:** the projectile-to-hitscan transition. Not aim in general: specifically leading a strafing target with the SMG and then flicking a static-crosshair rail onto the same head. Everything else on this hero is downstream of that one motion.

**Three measurable benchmarks:**
1. **Charged Shot accuracy ≥ 55%** over a session (scoreboard secondary-fire accuracy). Below that, your rails are being rushed, not mis-aimed.
2. **Average energy at death < 40.** Dying with a charged rail means you held an angle you had no business holding. Track it by reviewing your own death replays: if there is stored energy on the bar, the death is a positioning error.
3. **Deaths ≤ 7.8 per 10 minutes**: the damage-role average (counterwatch). Sojourn sits exactly at it despite 225 HP; being above it means you are entering angles on your own timing rather than your team's.

**The plateau:** it arrives when your aim is fine and your win rate is not. The cause is almost always one of two habits: standing on high ground without charge, or saving Power Slide for a dive that never comes. Both are fixed by the same rule: spend the slide to change sightlines while your team creates the commitment, and spend the rail immediately when you have it.

## Soldier: 76

**Specialist** sub-role · **Brawl/Poke jack-of-all-trades** · effective band **10–30 m**, hard falloff past 30 m · 250 HP · **49.5% win rate, C tier, 14% pick rate** at all ranks (counterwatch.gg, 2 Oct 2026 snapshot).

Soldier is the baseline against which every other Damage hero is measured. He has no burst mobility, no vertical movement, no CC, no one-shot, and no i-frames. What he has instead is the most unconditional kit in the role: hitscan with no spread, a 6-second burst ability, an infinite-uptime run button, a self-heal, and a free-aim ultimate. Nothing in his kit fails because of a bad matchup: it fails because *you* mispositioned. That is exactly why he is a permanent C-tier: in ranked he is the third-most-picked hitscan in Diamond because you can rely on him when you cannot rely on your team, and in pro play he is nearly unpickable because burst, burst damage and burst mobility, is the currency at that level and he has neither (Kajor, "Why Is Soldier 76 NEVER Meta?"). Learn him to learn the game's fundamentals; the hero teaches uptime, off-angles, target priority, cover, distance and rotations with no gimmick to hide behind.

### Kit — exact numbers

| | Value | Non-obvious rules |
|---|---|---|
| **Specialist passive** | Elim → reload **1.5× faster** (1.5 s → **1.0 s**) for 3 s, refreshed by further elims; indicator right of crosshair | Only reload speed. Sustained DPS with reloads goes 117.9 → **131.5**. Start the reload *immediately* on the kill — the window is 3 s, not 3 s after you finish panicking |
| **Global passive (all heroes)** | Damaging an enemy: **−30% healing received** on non-tanks, −15% on tanks | Not "your" DPS passive any more. Doesn't stack. Self-damage doesn't apply it. **It applies to your Biotic Field and Stim Pack too** when an enemy has tagged you |
| **Heavy Pulse Rifle** | **19** dmg/shot, **×2** headshot (38), **9 rounds/s** (171 DPS firing, 117.9 with reloads), 30 ammo, **1.5 s** reload, projectile radius 0.04 m (0.07 before 6 Oct 2026), hitscan | **Spread: none.** Bullet spread was removed in Oct 2020 and replaced with deterministic vertical recoil — each shot moves your facing +0.098°, max recoil is reached at shot **6** (raised from 4 in Feb 2023, recoil itself cut 12%). Blocked by barriers and Deflect, eaten by Defense Matrix / Kinetic Grasp |
| **Falloff** | **30 m → 50 m**, 19 → **5.7** (30% at max) | Falloff is *not* disabled during Tactical Visor (that was removed in 2022). |
| **Helix Rockets** | **40** direct-hit bonus + **80–40** splash = **120** on a direct hit; **40–20** self-damage; **6 s** cooldown; cast **0.1 + 0.4 s**; radius **1 m → 3 m** falloff; projectile speed **50 m/s**, radius 0.32 m; knockback 7.2 m/s | No headshot. The *projectile* is destroyed by Defense Matrix, Kinetic Grasp, Javelin Spin, Power Matrix and Kekkai Sanctuary and reflected by Deflect — **the explosion is not blocked**, so a rocket that detonates on geometry next to a Matrix still deals splash. Amplification Matrix doubles it only if the projectile passes through; splash alone crossing the window is not amplified |
| **Sprint** | **+50%** move speed (5.5 → **8.25 m/s**), no cast time, infinite duration, no cooldown | Channel + movement keyword: cancelled by Displace, EMP hack, Sleep, Stun and silenced by Hinder (Cassidy's Flashbang). **0.3 s firing lockout after cancelling.** Does not count against the global move-speed cap, so Lúcio speed stacks on top. Since 14 Apr 2026 you **can reload while sprinting**, at the cost of −50% of the sprint bonus, diminishing over the reload; there is a hero setting to make Sprint cancel the reload instead |
| **Biotic Field** | **40 HP/s for 5 s** (200 total), **5 m** radius, **15 s** cooldown, cast **0 + 0.6 s** | Indestructible, one at a time, heals through enemy barriers but needs line of sight from the emitter. Attaches to payloads and moving platforms, and can ride Lifeweaver's Petal Platform. The 0.6 s cast **interrupts a reload** — sequence it before or after. Anti-heal drops it to 140 total |
| **Tactical Visor** | **2750** ult cost, **6 s**, cast **0 + 1.2 s**, **45 m** range, **45°** cone, reload cut to **0.5 s**, instant full reload on activation | Transformation: **not cancelled by EMP hack, Sleep, Stun or Displace.** Locks to the enemy *nearest your reticle* whose **centre of mass** is visible and not behind an enemy barrier. Can target B.O.B., RIP-Tire and Immortality Field; other deployables only when no valid hero target exists. **Headshots only land if the shot would have hit the head anyway** — the lock aims at body. **Auto-aim does not apply to Helix Rockets.** Activation cancels the recovery of Quick Melee, Helix, Biotic Field and Stim Pack |

**What Visor does and does not solve.** It does track a blinking Tracer, a dashing Genji, a Pharah boosting across the skybox and a Ball rolling: that is its entire reason to exist, and it is why the airborne and the evasive are its best targets. It does **not** give you damage, range or falloff relief; it does not punch through Reinhardt's barrier, Zarya's bubble, Sigma's shield, Symmetra's Photon Barrier, Lúcio's Sound Barrier or Transcendence; it does not stop a target from simply walking behind a wall; and because the lock is centre-of-mass, using it on a Winston or a D.Va is strictly worse than aiming manually at their oversized heads. Against a fast airborne target your Helix is still a 50 m/s projectile you must lead by hand. Visor gives you the tracking, not the rocket.

### Perks

**Minor: Helix Propulsion (80% pick, owperks.com):** Helix projectile speed 50 → **75 m/s**. At 20 m that cuts flight time from 0.40 s to 0.27 s, which is the difference between a direct on a strafing support and a splash. Default pick.
**Minor: Tactical Salvo (20%):** during Visor, Helix cooldown 6 s → **1.2 s** *and* firing it no longer interrupts primary fire. Applies instantly if Helix is on cooldown when you press Q, and the reduced cooldown holds as long as the rocket is fired before Visor ends. That is up to **4 extra rockets inside one ult** (480 damage if they all hit direct) on top of uninterrupted rifle fire.
*Rule:* Propulsion by default, because 90% of your value is outside the ult. Take Salvo when you expect to Visor into a clumped brawl (Flashpoint scrambles, Push chokes, Reinhardt/Mauga frontlines) or when your team runs an ult you combo with. Salvo is the only perk that raises Visor's ceiling, and pros who pick Soldier take it for exactly that reason.

**Major: Stim Pack (81% pick):** replaces Biotic Field. **30 HP/s + 20% attack speed for 5 s**, cast **0 + 0.15 s**, **10 s** cooldown *starting when the effect ends*. 150 self-healing (105 under anti-heal) versus the Field's 200/140, but you keep it while moving and it turns your rifle into 205 DPS, emptying a mag in 2.78 s.
**Major: Full Stride (19%):** Sprint's bonus ramps **+50% → +75% over 2 s** (8.25 → **9.625 m/s**).
*Rule:* Stim Pack is correct in the vast majority of games, and the reason is mobility-shaped, not healing-shaped: the Field nails you to a 5 m circle at the exact moment a dive wants you stationary, while Stim heals you *while you reposition* and wins the duel you are already in. Take Full Stride when (a) you are playing long, open flank routes where rotation time is the bottleneck, New Queen Street, Flashpoint, Circuit Royal, or (b) the enemy has repeat chase threats (Tracer, Genji, Doomfist, Ball) and living is worth more than the 20% fire rate. Do **not** take Full Stride if you already have a Lúcio: the speeds stack but you are buying a stat you're being given. Note Awkward's honest framing: you cannot go wrong with either major; the choice is a preference between escaping and killing.

### Damage breakpoints

Everything below is 5v5 numbers, inside 30 m, no anti-heal, no armour.

- **175 HP (Tracer):** 10 body, or 5 head. **Direct Helix leaves her on 55**: two body shots (0.11 s of fire) or one head. Splash-only leaves 95: five body.
- **200 HP:** 11 body / 6 head. Direct Helix + **3 head**, or 5 body.
- **225 HP (Sojourn, Widowmaker, Pharah, Sombra, Freja, Kiriko, Lúcio, Mercy, Moira, Juno, Echo):** 12 body / 6 head. Direct Helix + **3 head** (0.22 s) or 6 body. **Splash-only + 4 head** also kills.
- **250 HP (Ana, Ashe, Cassidy, Genji, Hanzo, Illari, Baptiste, Zenyatta, Venture, Emre, Sierra, Anran, Shion, mirror Soldier):** 14 body / 7 head. Direct Helix + **4 head**, or 3 head + 1 body, or 7 body.
- **275 HP (Reaper, Vendetta with armour):** 15 body / 8 head; Vendetta's 75 armour reduces each rifle bullet by 7, so it takes **17 body shots** through her armour and health. Do not take the close trade without Helix landed first.
- **300 HP (Mei):** 16 body; Helix direct + 5 head.

**What leaves people alive:** a *splash* Helix on a 250 HP target still needs 9 body shots: a full second of uninterrupted tracking, which is the lifetime of most peeks. This is the single most common way a Soldier "wins" a duel and gets nothing: the target walks behind cover at 30 HP and regenerates. Correspondingly, **the −30% global anti-heal converts a lot of near-kills into kills**: a 250 HP support out of your reach who would have been topped back up at 60 HP/s is now taking 42, so your chip damage keeps them below the next breakpoint for ~2 s longer. It also cuts your own Field from 200 to 140 and your Stim from 150 to 105 the moment anyone tags you: that is the honest reason Soldier "heal pad means nothing" against a committed dive.

**Into tanks (5v5 Role Queue HP, armour taking 7 off each 19-damage bullet):** Junker Queen 28 body shots, Doomfist 28, Zarya 29, Ramattra 31, Sigma 32, Roadhog 40, Winston 40, Mauga 41, Orisa 41, Hazard 42, Wrecking Ball 43, D.Va 46, D.Mon 46, Reinhardt 47. You carry 30. **Only Doomfist, Junker Queen and Zarya die inside one full magazine; every other tank survives it**: and the tank role passive means damage into them gives you 40% less ult charge and perk progress. 2750 ult cost = ~4.8 magazines into squishies, ~8.0 magazines into a tank. Shooting the tank to "build ult" is the slowest route to Visor in the game; shoot it only to force the tank off an angle or to enable your own tank's push. In 6v6 the tanks lack the +150 role-queue health and use separate 6v6 base values, so every tank number above shrinks.

### Macro playstyle

Your job in the formation is **the second point of pressure**. Kajor's framing is the correct one: Soldier is a hybrid between the static hitscans (Ashe, Cassidy) and the flankers (Tracer, and Sombra before she moved to support on 6 Oct 2026). Sprint buys you angles Cassidy cannot reach, and your range lets you hold them longer than Tracer can.

The loop, which is the same at every rank and is what GM Soldiers actually do (Awkward, Jamasaurus):

1. **Start main with the team.** You do not know where the enemy back line is yet. Shoot the tank and whatever else peeks: not to kill, but to force the enemy to back off and to give your tank the confidence to step forward.
2. **Your tank/flanker makes contact.** Every enemy crosshair rotates onto them. *That* is the cue: the moment your team starts shooting is what makes the off-angle you're about to take a real threat instead of a free kill, because it forces the enemy to choose between answering the frontal pressure and answering you.
3. **Sprint to an off-angle and open fire on the target that is now facing away from you.** Helix first (see Micro), then track. The entire hero is this timing. Going early, before your team applies pressure, gets your angle cleared before anyone's attention is split: that's a **Positional advantage** you tried to bank before you'd actually earned it. Going late means you arrive at a fight that is already lost.
4. **They turn on you → leave.** Not "trade", not "ego-duel". Sprint back to the cover checkpoint you identified before you took the angle.

Escalate in **levels** rather than jumping straight to flanks (Jamasaurus's framework, and it is the best mental model published for this hero): *level 0* stacked with team (opening only: you eat spam damage for nothing); *level 1* a few steps off, team can still heal you, but the enemy must move their crosshair to answer you; *level 2* an aggressive angle within a 4-second rotation back to the team: this is where Soldier lives; *level 3* a true flank with no support, used when level 2 is not winning fights. Ramp up one level at a time.

**Reading your tank's space, not a fixed distance.** BKAir's framing of off-angling adds the piece the level-0-to-3 ladder doesn't spell out: your distance from the team should scale directly with how much space your tank is actively winning, moment to moment: not a fixed "level 2" you sit at all fight. When the tank pushes forward, follow that pressure outward and take a wider angle; when the tank dies or gets shut down, you have zero space left to work with and must fall straight back to the team, because there's nothing left drawing crosshairs away from you. Off-angle discipline is dynamic tethering to your tank's success, re-evaluated every few seconds, not a position you pick once per fight.

**Cooldown and ult economy.** Helix is your only burst and it is on a 6 s cycle: if you're not using it every cycle you are playing a strictly worse Cassidy. Biotic Field/Stim is the cooldown that buys angle *duration*: spend it when you commit to an angle, not when a Moira orb tickles you. Visor costs 2750 and charges fast off squishies; use it mid-fight, not to open, and never as a coin-flip 1v5 on an empty sightline.

**Won vs lost fights.** Won: push immediately. Enemies backing off with the anti-heal debuff and no cooldowns are free ult charge and free stagger kills: a 3-second chase with Sprint is cheaper for you than for anyone else. Lost: leave *early*, at the first death, from the side you rotated in on. Soldier's death is cheap for the enemy (he has no bomb to force out, no ult to deny), so dying in a lost fight is pure stagger. The one exception is Kajor's "expensive death": against a Cat/Bastion-style comp where you are getting no help, deliberately playing far enough back that the enemy Tracer and D.Va must spend Recall, Pulse Bomb and 12 seconds of chase to kill you is a winning trade: as long as your team actually converts the 4v3 elsewhere.

**How your pick dictates teammates' positioning:** you are self-sufficient (Field/Stim + no cooldown mobility), so your supports do not have to hold sightline to you. Tell them so. The corollary is that you are the only DPS who can hold an angle *alone*, and that means you are also the one the enemy dive will pick as the isolated target: when your team stacks main, you are not "free", you are bait.

**VOD-review refinement.** Soldier's specific advantage is adaptive angling: every kill, lost cover piece or enemy rotation is a cue to ask where the next angle is, then Sprint [no cooldown] there. Do not abandon an angle after one contest if it still forces attention; leave only when cover, target access, team reach or the exit actually fails (Spilo Coaching, 2025).

### Micro playstyle

- **Trigger discipline is the mechanical skill of this hero.** Your recoil is deterministic and your spread is zero, so the first ~6 shots of any burst are pinpoint; past shot 6 you are fighting a fixed vertical climb you can pull down. At long range, tap 3–4-shot bursts and let the recoil reset. When your crosshair leaves the target, **stop firing**: every wasted bullet is 19 damage you will need after the reload. Jamasaurus: "don't just spray and pray: when you notice your crosshair goes off someone, stop shooting, realign, continue." Kajor's mega-guide (guest commentary, credited as Jayne) frames the same failure more vividly: firing before you're on target, briefly catching it, then drifting off while still holding the trigger is "pulling a Texas Sharpshooter: you're drawing his outline," not landing a burst.
- **Recoil-reset burst pattern, concretely.** Because the climb is a fixed +0.098° per shot capping at shot 6, the efficient cadence at range is not "hold the trigger": it's fire 3–4, release for the recoil to bleed off, reacquire, fire again. Wrecked HQ's VOD-review channel makes the companion point from the failure side: reviewing a Plat/Diamond-level Soldier, the single most repeated correction across an entire game was not aim but **target discipline mid-burst**: tagging a support for one weak burst, moving on, then never returning to finish them once they were already broken. The lesson generalizes past pure aim: once you commit a burst to a target, stay on that target until they die, disengage, or become unreachable: don't spray whoever's nearest and call it pressure.
- **Helix first, always: with two exceptions.** The first instance of damage you apply should be the rocket, because the moment you tap them with the rifle they start strafing, and a 50 m/s projectile against an alerted target is a coin flip. Aim at **feet** (or at the wall/ceiling beside an airborne target): a direct is 120, a miss is still 80. The exceptions are Genji (Deflect returns 120 into your face) and Tracer with Blinks up: bait the cooldown, then fire. Also skip the "Helix first" rule when the target is a tank that won't die; save it and rotate to a killable target instead.
- **Reload discipline.** Never reload on the angle; reload behind cover or mid-rotation. After a kill, reload **immediately**: the Specialist window is 3 s and the reload is 1.0 s inside it. Since April 2026 you can reload while sprinting; the −50% sprint bonus makes that a *rotation* tool, not an escape tool. If you are being chased, bind Sprint-cancels-reload and keep the full 8.25 m/s.
- **Animation cancels.** Firing → Sprint cancels the tail of the reload as soon as the mag seats. **Visor cancels both the reload and the Biotic Field/Stim cast**: empty the mag, press Field and Q together, and you skip two animations into a full magazine. The premium version (from Kajor's guide, credited to Jayne): end the mag at 1 bullet, reload during the last second of Visor, and you exit the ult with a fresh 30.
- **Movement.** Counter-strafe rather than AD-spam; mix in crouches to break a Widowmaker's head-height prediction; **do not jump**: an airborne Soldier is a predictable parabola with no mid-air control. Zigzag only while sprinting away, and irregularly.
- **Peeking.** Get *off* the corner before you swing it: standing flush means a nade or sleep lands before you can react. Swing wide only when the punish is zero: e.g. immediately after the enemy Ana has spent Biotic Grenade.
- **Helix jump.** Rocket at your own feet + jump + Sprint gives you a small boost with 20–40 self-damage. Niche, map-specific, and worth 20 minutes in a custom game on your two most-played maps to find the spots.

### What to DO

- Time your off-angle to your team's contact, not to a clock: the trigger is the moment your team starts shooting, which is what forces the enemy to split attention and turns the angle into pressure instead of a free kill.
- Use Helix every 6 seconds. Build the habit in a custom lobby with instant-cooldowns turned **off** (workshop code `BACKSTAR`) so the 6 s timer is real while you warm up.
- Place the Field/Stim when you *commit*, ideally by a corner so retreating drags you through the healing.
- Track one target until they're unkillable or out of sight: don't flick between three half-health enemies.
- Shoot the person *healing* the immovable tank instead of the tank.
- Play on the edges of maps (outside the point ring, off the payload track) where cover density is highest, and keep both the enemy and your next cover piece on screen at the same time.
- Stat targets as a self-diagnostic (Jamasaurus, GM): **≤6 deaths/10 min, ≥10,000 damage/10 min**, then push elims. Deaths are a cover/distance/rotation problem; damage is an uptime/off-angle/target-priority problem.

### What to AVOID

- **Sitting main shooting the tank all game.** It charges Visor at 60% rate, trains no aim, and creates zero pressure.
- **Ego-duelling on the angle after you've been spotted.** You have no burst; a mutual full-health 1v1 you did not open with Helix is a coin flip you don't need.
- **"Biotic Field wins duels."** It gives 40 HP/s while you stand still inside a 5 m disc against a hero who is closing distance: and anti-heal cuts it to 28. It buys *angle uptime*, not fights. OWPerks shows **81%** of its sampled players choosing Stim Pack.
- **Visor into a barrier, into grav, or across an empty sightline.** Visor cannot headshot, so on a Graviton you deal strictly *less* damage than aiming manually and waste an ult. Pop it after you've already burned half a mag into enemies who are in open space and in contact with your team.
- **Chasing Tracer/Sombra/Ball off the map.** Out of sight, not out of mind: keep shooting whoever's still in the fight.
- **Jumping in duels** and **spamming AD**: both make you easier to hit than standing still.
- **Fighting inside enclosed rooms** where your 30 m band collapses and every close-range hero beats you.
- **Abandoning won high ground.** Wrecked HQ's VOD-coaching channel flags this as the single most repeatable Plat–Diamond leak on this hero: dropping down off a safe high-ground perch mid-fight "because adrenaline," even when you still have targets visible and safe from up top. If nobody is actively pressuring you off the high ground, staying there is strictly better than descending: you keep the safety and lose nothing on damage output. Only come down once you've lost sightline on every target from above.
- **Pre-placing Biotic Field/Stim the instant you peek, out of habit.** The same VOD review calls this out as a repeated pattern: throwing the heal down before any damage has been taken, so it's half-expired or fully gone by the time you actually need it later in the fight. Place it when you commit to holding the angle through incoming damage, not reflexively on arrival.

### Matchups

**Conditional edges:** **Pharah** and **Echo** (hitscan into a slow airborne target; Visor is the clean answer to a boosted Pharah or a Valk'd Mercy), though both are contested: KarQ calls Soldier-counters-Pharah "a popular misconception" because falloff leaves about six damage per bullet against a Pharah playing at distance, so you win only when she plays close, and qrxu (champion Echo) says "even a soldier doesn't really matter that much" because Flight gets her out first. **Widowmaker** on narrow maps (on broad maps Spilo and The WatchOver say she outranges you): not by out-sniping her but by refusing her sightlines and flanking late; when she peeks she must clear every angle while you only have to hold the grapple exit (Kajor's "corner theory"). **Junkrat, Torbjörn, Mei** at range: all of them lose to a hitscan that outranges them, provided you never let the fight compress. **Bastion** out of Sentry, and a fat Helix direct on his hitbox. **Sojourn**, if and only if you hold ≥20 m: her rail one-shot needs charge and her spread grew, so your range band is the whole matchup. **Juno** also belongs here and was previously missing from this list entirely: she is countered by essentially every hitscan hero in the game, Cassidy and Soldier especially, because her evasive kit doesn't out-damage sustained hitscan fire at range (Aspen, top-500 Juno).

**Correction: Symmetra is not a clean range win.** She was previously grouped with Junkrat/Torbjörn/Mei above; that only holds against her turret-and-beam build. Against a **Hovering Barrier build specifically**, her shield blocks all of your rifle and Helix damage outright, and her shield-dancing neutralises Tactical Visor by simply eating the tracked shots: check her build before assuming the outrange win (NerdBrain).

**You lose:** **Doomfist** (+6.5 counter rating, the hardest counter on counterwatch.gg): he crosses your band instantly and displaces you out of your own Field. **Genji** (+4.9): Deflect eats both your rifle *and* your Helix, and his dash closes the gap you rely on. **Vendetta** (+5.6). **Cassidy** at short range only, and contested: Awkward in his Soldier U2GM says that when the enemy swapped to Cassidy, "we do really good". Flashbang **Hinders**, which silences Sprint; he has the edge inside 20 m; stay at 20 m or farther (Kajor), and past 25 m his falloff starts before yours. **Tracer**, whenever she actually reaches you: her DPS exceeds your healing, and a stick ends you with no burst mobility to slide out of it. **Reaper** up close.

**Tanks.** **D.Va** can force you off an angle: Defense Matrix eats your rifle, your rocket and your ult, and Boosters both reach your angle and shove you out of your Field: fight or flee, do not dither. **Winston** and **Ball** can dive an isolated Soldier, but both matchups depend on their entry and your escape route. **Sigma** eats Helix with Kinetic Grasp, and **Orisa** only eats one fired head-on into Javelin Spin: Kajor calls her "terrible against angles", which is why you hard-flank her. Open with the rocket against Sigma specifically, since holding it just feeds Grasp (iddqd, via Kajor). **Zarya** punishes lazy trigger discipline: stop firing the instant a bubble goes up or you are charging the hero who kills you. **Roadhog** wins fights that start inside hook range and out-sustains Visor with Take a Breather (provisional: pre-rework source; the 6 Oct 2026 rework made the hook less lethal). His new Trash Compactor (10s, lasts 2s) absorbs projectiles in front of him, so fire Helix after it ends, not into it. **Sigma**'s barrier makes Visor worthless, so check for it before pressing Q. **Reinhardt** is overrated as a counter: Awkward says Soldier is "all good against Reinhardt", and the wiki says your output can break Barrier Field or you can Sprint behind it before you Visor.

**Supports who ruin you.** **Ana**: Biotic Grenade zeroes your Field/Stim and Sleep Dart is the one CC that beats the pre-cast of your ult (Visor itself survives sleep, but you will not survive being asleep). **Kiriko** is not a sourced counter: Protection Suzu shows up in sources only as something that saves Soldiers. **Lúcio**: Sound Barrier eats an ult, and Soundwave boops you off your own angle. **Zenyatta** is overrated here: Awkward tells Zen players they "fare pretty well" against you in a 1v1, and both he and KarQ say not to waste Transcendence on Visor because people can break line of sight from it; the danger is Discord on you when you flank a Zen who is alone. **Baptiste**: Immortality Field can at least be shot by Visor (it is a valid lock target).

### Synergies

- **Ana → Nano-Visor.** The classic: Nano Boost's damage amp applies to Visor's tracked shots, converting the ult from "consistent chip" to "actually lethal", and Nano's damage reduction compensates for Visor announcing your position to the whole lobby.
- **Mercy damage boost + Visor**: same logic, permanent rather than once per ult, and she can pocket you on the off-angle your supports otherwise can't see.
- **Lúcio.** Speed stacks on Sprint (Sprint bypasses the global move-speed cap), which is how a pro Soldier gets to a flank before the enemy can rotate. If you have a Lúcio, take Stim Pack, not Full Stride.
- **Dive tanks: Winston, Doomfist, Wrecking Ball, Hazard.** Counterwatch's current top listed tank duos are Hazard (+0.8%), Doomfist (+0.4%) and Ramattra (+0.3%). The mechanism is simple: they generate the aggro spike that makes your off-angle free. You need a teammate whose engagement rotates enemy crosshairs; without one, your entire playstyle has no trigger.
- **Tracer and Genji** are the top DPS duos (+1.9% / +1.4% above expected) for the same reason, plus they punish the enemies your chip damage has already pushed under the anti-heal debuff.
- **Illari, Kiriko, Wuyang** as supports: all three can heal without holding sightline to you, which matches a hero who is deliberately standing somewhere his team cannot see.
- **Anti-synergy on your own team:** a second static poke hitscan (Ashe, Widowmaker, Cassidy) sitting main with you means nobody is generating contact and you never get your cue. Also avoid pairing with a tank who never commits. Orisa/Mauga turtling down main leaves Soldier with no aggro window and reduces him to a worse Ashe.

### Maps

**Best: New Queen Street (Push).** The map pros actually pick Soldier on, and the reason is geometry: few high grounds (so Sojourn's and Pharah's verticality matters less), wide open flanks, and enough distance that a Tracer or Ball has to cross an enormous gap to reach you. Sprint between the two mega-adjacent angles either side of the bot lane; you can beam heads down the long lane and rotate before their DPS can answer.

**Best. Flashpoint (Suravasa, New Junk City, Aatlis).** Long rotations between five sub-points reward infinite-uptime movement more than any other mode; Soldier arrives at the next flashpoint first and gets free damage on a half-assembled enemy team. Suravasa has been his historic home.

**Strong: Route 66, Havana, Oasis.** Route 66: the gas-station high ground and the cave/Lori routes give you level-2 angles onto the back line on both first and third points; Oasis (esp. City Center/University) has long lanes plus lots of corner-to-corner cover for the push/pull cycle. On Escort generally, remember Biotic Field rides the payload.

**Worst. King's Row, Eichenwalde, and enclosed first points.** Flanks are narrow, the high grounds are numerous and vertical, and every route funnels through a room where your 30 m band cannot exist. Hanzo or Ashe is the better pick.
**Worst. Circuit Royal, Havana defense, and other sniper maps** if the enemy takes Widowmaker: you can flank her, but the default sightline is hers, not yours, and one headshot ends you at 250 HP.
**Careful: Paraíso.** Pushing for a deeper angle here shortens your sightline into Cassidy's grenade range; this is the canonical example of aggression that looks right and gets you killed.

**Per mode:** *Control*: first fights decide the point; open main, take the level-1 angle, and use Sprint to contest the second high ground rather than the point itself. *Escort/Hybrid*: attack from off-angles parallel to the payload, defend from the far side so a lost fight doesn't stagger; drop the Field on the cart so it rides forward. *Push*: the barrier robot creates a permanent frontline, which is exactly the "enemies busy in one direction" condition your off-angle needs. *Flashpoint*: pre-rotate before the point flips; being first to the next objective with full HP and Helix off cooldown is worth more than the last 10 seconds of the previous fight. *6v6*: the extra tank means more bodies looking your way and less isolation for the enemy back line: play flatter, closer to level 1, and expect tank breakpoints ~8 bullets lower (no +150 role-queue health).

### Tricks & tech

- **Field + Visor double cancel** (above): the single highest-value input sequence he has.
- **Visor cancels Quick Melee recovery**: melee (40) into Q is a legitimate panic button at point-blank, and the melee itself is a breakpoint tool: melee + 5 head kills a 250.
- **Sprint-cancel timing:** 0.3 s firing lockout after you stop. If you are rounding a corner into a known enemy, cancel Sprint *before* the corner, not on it.
- **Helix on geometry beats Helix on a Matrix.** If D.Va is Matrixing, put the rocket into the floor or wall beside her; the projectile dies to Matrix but an explosion that happens outside it still applies.
- **Amplification Matrix rule:** the *projectile* must pass through the window. Standing behind Bapt's window and shooting a rocket through it doubles everything; shooting from in front and letting splash reach through does nothing.
- **Visor target selection is reticle-nearest.** You can steer the lock by keeping your crosshair on the target you want; it will snap away the instant something closer to your reticle appears. Against a Junkrat ult or B.O.B., that snap is a feature.
- **Audio cues:** your own reload is loud and distinctive to enemies at close range; so is Sprint's footstep cadence. Reload behind cover, and rotate at a walk when you want to arrive unannounced. Conversely, listen for enemy support cooldown callouts (Illari's pylon, Ana's nade) to know when your burst will actually stick.
- **Field on the Petal Platform** and on payloads/moving platforms: deploy the platform first, then the Field, and it rides.
- **Helix + melee nearly executes Tracer.** A direct Helix (120) plus a quick-melee (40) is 160, leaving her on 15 HP; one rifle shot finishes her, and it lands faster than tracking her erratic strafe with the rifle. If you're already at point-blank on a Tracer with Helix up, take the melee route over trying to out-aim her movement.
- **Instant hero lock** (quality of life): select Soldier during the ban phase, then press Space the instant the load-in sound plays and your cursor appears.

### Ult usage

2750 charge, built at ~4.8 magazines of body shots into squishies and ~8.0 into a tank: the 40% tank reduction is the whole reason your Visor comes up late when you play main. Pop it **mid-fight, after you've already spent half a mag, with enemies in open space and in contact with your team**. It is an ult you should use nearly on cooldown; the only reasons to hold are that the fight is already decisively won or already lost.

Three legitimate uses beyond "kill things": (1) **combo target**. Nano-Visor, Mercy boost, or Visor onto a Graviton *only if* you have Tactical Salvo, since rockets are the one thing that still scales in that scenario (plain Visor into grav is strictly worse than manual headshots); (2) **zoning**: a Visor pointed at a high ground makes the enemy DPS play passive for 6 seconds and hands that ground to your mobile teammates, a Walmart High Noon; (3) **forcing responses**: the value is often the Kitsune or Beat you make them spend, not the kills. Bait it out of the enemy the same way: Ana/Kiriko/Lúcio holding for your Visor means every fight where you *don't* use it is a fight where their defensive ult sits idle.

Visor loses value against: any barrier hero, Zenyatta's Transcendence, Lúcio's Sound Barrier, Mei's Ice Wall cutting line of sight, Sombra's EMP on your team (Visor itself survives EMP, your escape doesn't), and distance: you cannot headshot, and falloff still applies, so at 40 m you are aimbotting for 9 damage a bullet.

### Learning path

**Drill first, in order:** (1) **Helix cadence**: custom lobby, instant cooldowns OFF, fire Helix the instant it is available while doing normal tracking warm-up, until the 6 s rhythm is subconscious. (2) **Trigger discipline**: bursts of 3–6 in a deathmatch (workshop FFA codes such as *Try Hard FFA* or *Seta 1v1*, which shoot back; bot-only ranges do not build this). (3) **Off-angle levels**: for one week, consciously label every angle you take 0/1/2/3 and escalate one level at a time when nothing is dying.

**Three measurable benchmarks:** ≤**6.0 deaths per 10 minutes**; ≥**10,000 damage per 10 minutes**; **Helix uses per 10 minutes ≥ 45** (i.e. one roughly every 8 s of live time, allowing for respawns: you have it every 6). Hit the first two before chasing elims.

**The common plateau:** you have decent aim, good damage numbers and you still lose. Two causes, in this order. First, damage without meaning: 10k into a tank that never dies. Fix with target priority: killable (low, isolated, no cooldowns, in open space) or dangerous (lethal pressure on you or your team), and nothing else. Second, and the one that separates Masters from GM: **not being aggressive enough at the right moment**. Good stats plus a slow climb almost always means the off-angles are happening too late or not at all. The hero's ceiling is not mechanical: it is the balancing act of flanking hard enough to be a real threat but not so hard that you pull aggro your team cannot convert, and knowing the maps and comps where you should simply *not* flank at all.

## Symmetra

**Specialist Damage · Brawl/Poke hybrid · 0–12 m primary band with an unlimited-range secondary · S tier, 53.8% win rate (counterwatch.gg, 37,056 tracked 5v5 matches, updated 2 Oct 2026).**

She is S tier right now, and the reason is not her gun. She owns two of the best utility pieces in the game on a damage slot: a 12-second teleporter that moves a whole team through walls, and a 4000 HP map-wide barrier that functions as a third support ultimate in your ult rotation. Her damage per 10 minutes is *below* the DPS average (7,289 vs 8,131) while her assists are triple it (5.3 vs 1.6). You are a utility hero who happens to delete shield tanks.

**8 September 2026 nerf:** Teleporter placement range 30 → 25 m, reuse cooldown 1 → 1.25 s per player. Both target coordinated five-stack repositioning. The range cut costs you roughly one geometry feature per map flip; the reuse cooldown makes TP *dancing*: hopping back and forth to kite a Winston leap or a Dragonblade dash: 25% slower, so a 10 s teleporter now buys ~8 round trips instead of 10. Real nerf to ping-pong kiting and pro rotations, near-zero to turret bombs, bait TPs and solo escapes.

Per-rank: **54.2% Silver, 53.0% Platinum, 52.3% Master, 51.4% GM+** (82 GM+ matches, low confidence). She's best where enemies don't punish a 275 HP body on an off-angle; her win rate slides as rank rises, and GM+ is the lowest cell on a small sample.

### Kit — exact numbers

| Thing | Numbers | Non-obvious rules |
|---|---|---|
| **Health** | 125 health + 150 shields = **275** | Shields regenerate normally; the beam's leech and Shield Battery refill *shields only*, never the 125 white health |
| **Photon Projector, primary (beam)** | **60/120/180 DPS** at level 1/2/3 (11.52/23.04/34.56 per 0.192 s tick) · range **12 m** · beam radius 0.25 m · ammo 100, drain 10/s · reload 1.5 s animation (ammo restored at 1.088 s) · **no headshots** | Charge level rises after **0.9 s** of contact with an enemy hero *or deployable* (barrier, turret, mine, ice wall). Decay: **2 s** grace, then **1.7 s per level** — L3→L1 takes 5.4 s of no contact. Deals **30% less to armor** (L3 = 126 DPS on armor). **Ignores** Defense Matrix, Kinetic Grasp, Deflect, Javelin Spin. **Not amplified** by Amplification Matrix. **Blocked by barriers** — which is the point |
| **Beam leech** | Damaging barrier or shield health: **+10 ammo/s** and **+10/20/30 shields/s** by level | Ammo drain is 10/s, so beaming a barrier is **net-zero ammo — infinite uptime**. At L3 you refill 150 shields in 5 s off a Rein shield |
| **Photon Projector, alt (orb)** | **5–100 direct** (min–max charge) · splash 2.5–50 at 0.5 m, 2.5–12.5 at max radius (0.5–2.0 m) · **50 m/s**, no falloff · projectile radius 0.125–**0.475 m** · 1 s to full charge, auto-fires 1 s later · ammo 1–10 · 3.9 shots/s uncharged, 0.8 shots/s charged (80 DPS while firing, 71.4 with reload) | **As long as you have ≥1 ammo you can still fire a full-charge orb** — never reload before your last orb. Charge is cancelled (and ammo eaten) by *any* ability input, including just opening the TP interface. Destroyable mid-air by Defense Matrix / Kinetic Grasp / Javelin Spin / Power Matrix, **reflectable by Deflect — but the explosion still happens**. Amp Matrix boosts it only if the *projectile* passes through, not the splash. If the projectile's centre doesn't touch a wall it won't detonate on it — you can shave corners |
| **Sentry Turret** | **30 DPS** each · **40 HP** · beam range 10 m · **−15% move speed per turret** (5.5 → 4.675 / 3.85 / 3.025 m/s for 1/2/3) · **10 s cooldown, 3 charges** · throw 0.22 s + 0.28 s recovery, ~1 s to deploy · travels at 20 m/s | Projectile until it hits a wall — it **passes through enemies, barriers and objects in flight**, so you can throw a nest *through* a Rein shield. Airborne turrets can't shoot but can be shot. **Strong reveal**: marks its target through walls for allies while firing and 1 s after. Cannot auto-target Sombra while she is stealthed, and she can hack a turret with Hotfix from stealth (disabled 10 s), which briefly reveals her. Interrupted throws don't consume the charge. 30% less to armor. Ignores DM/Deflect and **is not damage-boostable** |
| **Teleporter** | **100 health + 200 shields = 300** · cast **1 s + 0.72 s deploy** · **10 s** duration · **12 s** cooldown · **25 m** placement range (was 30) · 1.5 m interact radius | Auto-destroys if the pads end up **>40 m apart**. Allies press Interact; **non-player entities travel automatically** — your turrets, a self-destructing D.Va MEKA. **1.25 s per-player reuse cooldown** (was 1 s). You can **destroy it manually by re-pressing the ability, including while dead**. Can't be placed from inside spawn. Holding Interact before it finishes deploying teleports you the instant it exists. Destroys fences and breakables in its path |
| **Photon Barrier (ult)** | **4000 HP** · **12 s** · placeable within 25 m but **484 m wide × 50 m tall** — it cuts the whole map · cost **2025 points** | 1 s after cast you can't shoot. Placeable from literally anywhere including spawn. Press ult again to **rotate** (horizontal ↔ vertical), with a hero setting for your default. **Deleted outright by Sombra's EMP** |
| **Specialist passive** | Elim → reload **1.5× faster** (1.5 s → 1.0 s) for 3 s, refreshed on further elims | Nearly dead weight on Symmetra — beaming a barrier already refunds ammo faster than you spend it. Treat it as a rounding error, not a resource |

Perk XP thresholds: **1595** for minor, **3835** for major. Perk progress and ult charge are both cut **40% on tank damage**.

### Perks

**Minor: Sentry Capacity** (4th turret charge *and* 4 simultaneously active) vs **Perfect Alignment** (beam 12 → **14.4 m**).
Pick rate: **Perfect Alignment 81% / Sentry Capacity 19%** (owperks.com): mostly default-picking. Kajor's default is Perfect Alignment for its consistent value, with Sentry Capacity only on dive maps against a dive comp on defense; Nerdbrain dissents and pairs Sentry Capacity with turret-bomb and choke-poke play.

Perfect Alignment is correct in *push* mode, beaming a barrier tank with your own tank beside you, because there you never pause the beam to throw turrets anyway and 2.4 m is a few extra ticks as someone retreats. It's also defensive: at 14 m you eat fewer pellets from Junker Queen / Roadhog / Reaper / D.Va, though it isn't far enough to trigger most falloff.

Sentry Capacity is correct whenever turret bombs or choke-holds are your win condition, and the arithmetic is decisive: 3 turrets = 90 DPS, 4 = **120 DPS**, cutting a turret-bomb TTK on 225 HP from ~1.4 s to ~1.04 s. It also lets you keep three deployed while holding one charge to **block** a hook/rock/Deadeye. Skip it against Pharah, Junkrat, Venture, Winston: piercing and explosive damage clears nests for free.

**Major: Hovering Barrier** (600 HP, 6 s, 5.5 m/s forward, second press slows it to ~1 m/s; **shares the 12 s Teleporter cooldown**) vs **Shield Battery** (20 shields/s within 10 m of your teleporter). Pick rate: **Shield Battery 83% / Hovering Barrier 17%**. Kajor defaults to Shield Battery (he "can't think of a situation" for Hovering Barrier while it shares the Teleporter cooldown); Nerdbrain dissents and builds Hovering Barrier into choke-lock and push play alongside barrier or bruiser tanks, strong into long-range hitscan (Cassidy, Soldier, Emre, Bastion).

Here the herd is right for a reason most players can't state: Hovering Barrier doesn't cost a cooldown, it costs *the teleporter*. Every barrier locks you out of a flank for 12 s, so if flanking is the plan the perk is worth zero half the time. Shield Battery has no such tension, and it requires **line of sight to a pad**: a barrier between you and the pad shuts it off while the visual tether keeps drawing.

Take Hovering Barrier in barrier standoffs and choke fights. It's the short-cooldown tool in your kit that blocks Earthshatter, Junker Queen's ult AoE, Lúcio Sound Barrier / Transcendence *applications*, and Death Blossom (cutting his lifesteal, not just damage). Weave it down the choke off cooldown so your Sigma/Reinhardt can drop their shield to regenerate. Dead button against Winston, Brigitte, Moira, mirror Symmetra. Don't cast it near a wall: it shatters on geometry and eats the cooldown.

**Decision rule:** vs barrier/beam-food tanks (Sigma, Rein, D.Va) and hitscan poke → Perfect Alignment + Hovering Barrier. Against Zarya, use the barrier build only for a fast team run-over, not a slow beam duel into bubbles. vs immobile backlines you intend to bomb (Ana, Zenyatta, Widowmaker, Hanzo, Baptiste) → Sentry Capacity + Shield Battery. vs dive, flyers and piercing damage → Perfect Alignment + Shield Battery, the generalist build.

### Damage breakpoints

**Beam from zero charge.** Ramping costs 1.8 s and deals 162 on the way (54 at L1, 108 at L2). Cold-beam kill times: **175 HP ≈ 1.87 s · 200 ≈ 2.01 s · 225 ≈ 2.15 s · 250 ≈ 2.29 s · 275 ≈ 2.43 s**. From a pre-charged L3 beam: **0.97 / 1.11 / 1.25 / 1.39 / 1.53 s**. That ~1 s gap is the entire argument for charging on a barrier or tank first: arriving at a fight at L3 is worth more than any burst combo in your kit.

**Orb math.** A direct is exactly 100. Two directs = 200: kills 175s and 200s, leaves a 250 alive at 50. That is the most common Symmetra death: two orbs land, they live, you have nothing at range. Always bring a third source: orb + 1.4 s of L1 beam, orb + one turret for 1.7 s, or orb + melee (40) + orb = 240, which still fails on 250s without chip.

**Turret bomb.** 3 stacked turrets = 90 DPS and −45% move speed; 4 = **120 DPS** and −60%. Orb-then-bomb TTK with 3: 175 ≈ 0.83 s · 200 ≈ 1.11 s · 225 ≈ 1.39 s · 250 ≈ 1.67 s. With 4: 0.63 / 0.83 / 1.04 / 1.25 s. Stacking is why the bomb works: spread turrets are chip, three on one target is an execution.

**Tanks at sustained L3** (180 on health/shields, 126 on armor; Role Queue HP, tank passive's +150 included): Zarya 325+225 ≈ **3.1 s** · Sigma 250+350 ≈ **3.3 s** · Winston 200 armor+425 ≈ **3.9 s** · D.Va mech 325 armor+325 ≈ **4.4 s** · Reinhardt 300 armor+400 ≈ **4.6 s**. Add 0.9 s if cold. Armor is why "Symmetra melts tanks" is only true for shield tanks.

**Anti-heal.** The global −30% healing reduction (−15% on tanks) applies from *every* damage instance, turrets included. Your beam ticks every 0.192 s, so on-target uptime is 100%: no other hero applies it that reliably. A support healing 70 HPS into your beam target heals 49. A stacked nest keeps a backline anti-healed while you do something else. Even a tank you can't kill is a tank sustaining 15% worse.

**Ult economy.** 2025 points ≈ **21 full orbs** or ~11 s of L3 beam on non-tanks. Tank damage is worth 40% less, so a tank-only diet costs ~3375 damage. Charged orbs at anything squishy between fights are the cheapest charge in your kit.

### Macro playstyle

Two distinct modes; your job is to pick a point on the scale between them, per fight (Kajor, top-7 EU).

**Brawl mode**: play with your team, charge the beam off the enemy tank or their barrier, never stop beaming. Turret and TP placement barely matter; mechanics and aggression min-maxing do. Use against Reinhardt, Sigma, D.Va and Orisa; against Zarya, only as a fast team run-over.

**Spam mode**: play away from your team, in a side room or deep off-angle, turrets stacked on yourself. The goal isn't damage, it's being a problem they must solve. This only works while your team is pressuring elsewhere: a spam angle nobody has to answer yet is just an exposed hero waiting to be walked down. The trigger to commit to it is the same as any off-angle, the moment your team's frontal pressure starts drawing attention, not a fixed distance or a good-looking room. On a god angle their supports must walk past, they *have* to push you out: and pushing you out means walking into three stacked turrets at knife range, the one fight Symmetra wins. You take a bad matchup and manufacture a good one. Use against Pharah/Winston/dive, where brawling is suicide.

**Read your own comp, not just theirs** (slow3 commentary). The brawl/spam call isn't purely a function of what the enemy is playing: it's whether *your own team* supplies the sustain a 275 HP hero needs to front-line safely. A Junker Queen / Ana / Kiriko team gives you heals, shout and peel to play the fight from the front line more safely. Re-run the brawl↔spam read at the start of every fight against *both* comps, not just theirs.

**Teleporter taxonomy** (Ocie's OWCS breakdown): *rotation* TPs (whole team, poke phase, flipping which side plays "defender": defender geometry is usually stronger), *attack* TPs (challenge one space or clear one hitscan angle; someone stays to hold the old angle), *defensive* TPs (kite out of Kitsune, Grav, Blade, Beat), *bait* TPs (thrown behind them with no intent to use: they almost have to shoot it, because a live pad mid-fight is too much of a threat to ignore). On attack, skew to rotation and attack TPs; on defense you already own the geometry, so skew hard to bait.

**First fight:** TP out of spawn to skip geometry and reach the strong side early, then spam charged orbs down the lane for ult. Before you commit that first TP, hold a beat outside spawn if the enemy has a live poke ultimate or cooldown window up (slow3 waits out an active Sojourn Railgun charge specifically). TPing in early just to eat free poke and hand them ult charge is a bad trade for a position you can take one second later for free. **Won fight:** don't chase into their respawn corridor at 275 HP; rebuild TP and the nest where the *next* fight is. **Lost fight:** a backward defensive TP is the best stagger-prevention in the game. Symmetra teams should almost never stagger.

**Turret-cycling for passive ult charge** (slow3). Don't hoard charges for the "real" engage: place turrets early and often, including in lulls where they'll probably just get shot down for chip. A turret that dies for nothing still returns a couple of percent ult charge and, more importantly, starts its cooldown *now* instead of when you actually need it. By the time the real fight starts, all three charges are free to redeploy instead of sitting on a fresh cooldown from a reactive throw.

**Your pick dictates teammates' positioning.** Calling "TP up" is not optional; most players never press Interact on a pad they weren't told about. Grav, Annihilation, Cage Fight, Hazard ult are all escapable through TP and all kill your team anyway if nobody knows. You don't have to be caught yourself: drop the pad *inside* the Grav and call it.

**VOD-review refinement.** Build the room before you occupy it: turrets plus a pad first, then treat anyone who walks in as a forced kill rather than defending a room you happen to be standing in (slow3). Ocie's OWCS breakdown adds two uses of the pad the taxonomy above implies but does not state: a Teleporter can reposition an ally mid-channel, so a Cassidy walks through it during Deadeye and dodges the incoming fire without breaking the cast, and in a Zarya plus Venture draft the bubble exists to let Venture burrow in for free, so track Burrow [8s] rather than Zarya's health bar. nerdbrain supplies the perk mechanics the pick rates do not: Shield Battery needs line of sight to at least one pad, a barrier between you and the pad cuts it, it never stacks between the two pads, and the blue tether is cosmetic; Hovering Barrier refuses to cast where it would shatter immediately, erasing its own prompt text without starting the cooldown, and adjusts its height on slopes rather than clipping into the ground. Three matchup lines worth keeping: pause the beam the instant Protection Suzu [14s] triggers and charge an orb instead, because the beam neither gains nor holds charge on an intangible target; against Dragonblade, teleport away when Genji targets you and teleport back when he dashes, repeating until the blade expires; and beam D.Va directly, since Defense Matrix does nothing to it. Against Freja, the pad's 1s build is unaffected by Bolshot's Hindered slow but the bolt still detonates in 1.2s, so start it during the bolt's travel or keep one pre-built (nerdbrain, Ocie, slow3, 2026).

### Micro playstyle

**Aim.** No headshots ever, so aim at the largest hitbox: torso for most heroes, **legs** for Tracer. Beam is pure tracking; orbs are leading at 50 m/s with a 0.475 m radius considerably more forgiving than the visual. Full charge only; uncharged spam is 5 damage and exists to finish a target at 4 HP.

**Sequencing.** Pre-cook the orb *before* you teleport, not after: but any ability input cancels a held charge and eats the ammo, so: charge orb → hold → take TP → release on arrival → beam. The canonical solo engage is **turrets stacked on the ground → TP on top of them → orb on arrival → beam**; turrets travel automatically, so you don't throw them through.

**Turret placement rule** (Spilo): a turret goes either on cover where it's annoying to break, or *behind* the target so they must turn away from you to clear it. Height beats both. The corollary people get wrong: turrets either complement your beam where you already fight, or cover space your beam **cannot reach**: never sit redundantly beside you in an open lane where they die for free.

**Cover discipline.** 12 m of range, no dash. Every angle needs a cover piece and a TP escape plan. Standing on main with turrets spent and TP burned is the modal Masters death: choose a side and commit to it.

**Reload discipline.** You almost never reload deliberately; beam a barrier for a second instead (net-positive ammo, plus charge, plus shields). Never reload before a final orb: 1 ammo still buys a full-charge 100.

**Orbs are the main weapon, beam is the closer.** slow3’s own accounting: at high level you spend the large majority of a match, informally around 80% of your time firing, on orbs, not beam. Orbs threaten from further out, don't tie you to one ramping spot, and a landed one forces peel and attention on their own; the beam is what you finish with once you're already close or already at L3, not your default tool. Players who default to beam-first are giving up range and mobility for no reason.

**TP-dancing while spamming a lane** (Demoshreds' Top-500 framing). Hold right-click and lob charged orbs down a hallway or lane; when you land one, TP in to press the advantage, then TP back out the moment it's contested, and repeat. The point isn't a clean kill every cycle: it's raw, repeated annoyance that keeps forcing reactions out of whoever's on the other end.

**Turret as a distraction, not just a nest** (Demoshreds). A lone turret thrown right into an enemy's face makes most players stop and shoot it on reflex: that's a guaranteed second or two where they aren't shooting you, which is exactly the window you need to finish charging the beam or line up a clean orb.

**Teleporter micro.** Hold Interact while the pad deploys to travel the frame it exists. Re-press the ability to destroy your own pad, including while dead, denying the enemy a free teleport. Against Widowmaker, **crouch while taking the teleport** for a lower head hitbox.

### What to DO

- Time spam mode and turret bombs to when your team is already pressuring elsewhere: an off-angle nobody has to answer yet is a wasted position, not free chip.
- Open every engagement by charging the beam on whatever is safely available: an enemy barrier, shield, turret, ice wall or Petal Platform. Arriving at L3 is worth a full second of TTK on every squishy.
- Stack your turrets. Three on one target is a kill; three spread out is a rumour.
- Throw turrets *through* barriers: they don't collide in flight.
- Use turrets as a shot-blocker for Hook, Accretion, Deadeye, a Widowmaker shot. With Sentry Capacity, deliberately hold the 4th charge for exactly this.
- Tell your team when a TP is down. Out loud. Every time.
- Press the enemy spawn between fights with orbs to farm ult; it is 2025 points and orbs are 100 a pop with no falloff.
- Against Kiriko: the instant Suzu goes out, stop beaming (the target is intangible and your charge neither gains nor holds), charge an orb, and release the moment it ends.
- Against D.Va: never orb near her; beam her allies so Defense Matrix cannot save them, and beam *her* because DM cannot stop it either.
- Keep an eye on the ult-rotation ledger. Your wall means your team effectively has three "support ultimates"; you can afford to trade wall for Kitsune/Beat and still be ahead.

### What to AVOID

- **Do not TP-bomb into mobile backlines.** Lúcio/Kiriko/Moira just leave, and you are a 275 HP body standing in their team. Bomb immobile ones: Ana, Zenyatta, Widowmaker, Hanzo, Baptiste, Juno, Lifeweaver.
- **Do not treat TP bombs as the hero's identity.** Spilo's "TP bomb addict" is a real ranked archetype: teleporting into a Cassidy with hinder and roll available is throwing. The bomb is for targets you *want* to be close to.
- **Do not use your ultimate into Sombra.** EMP deletes the wall instantly, and good Sombras hold EMP specifically for it (EMP costs 3100 since 6 Oct 2026, so it comes round less often, but it still destroys every barrier). Simply not ulting is a win for you: EMP is a far better ultimate than yours, and a trade where neither is used favours your team. If you must, bait the EMP, then wall the moment it fires.
- **Do not spend the teleporter on a rotation that doesn't gain anything.** A TP that leaves you in the same spot is a burned 12 s cooldown. If you are not getting value from TP, you should be playing a different hero.
- **Don't hold an orb while you intend to use an ability**: the charge dies and the ammo is gone.
- **Don't chase with the beam past 12 m** (14.4 with Perfect Alignment). You will walk into their team to deal 0 damage.
- Popular-but-wrong: *"Symmetra counters Winston because she melts barriers."* Winston's Tesla Cannon pierces, tracks you without aim, and deletes a nest in seconds. Take Shield Battery, keep a TP pre-built, and teleport away *before* he lands; do not stand and beam-duel him from full.
- Popular-but-wrong: *"Perfect Alignment is just the better minor perk."* Its 81% pick rate is not a verdict; it is a default. If your win condition is turret bombs or a choke hold, the 4th turret is a 33% damage increase on the thing you are actually doing.

### Matchups

**DPS you can punish.** Genji is nearly free. Deflect is a matrix ability your beam ignores entirely, so he's a fat stationary target mid-blade. Bastion, Cassidy, Soldier: 76, Hanzo, Widowmaker are immobile or perch-bound, prime turret-bomb targets, with ultimates your barriers block. Reaper is favourable specifically because Hovering Barrier cuts Death Blossom's lifesteal, not just its damage. Torbjörn's turret dies to no-falloff orbs from an off-angle. **Tracer** is also a soft matchup once you connect: a damage-boosted direct orb plus a melee hit one-shots her outright, and even unboosted she has no answer to your beam once you're already in range (Sierra).

**DPS matchups that need conditions.** **Widowmaker is contested (+9.7 counter rating, counterwatch.gg, her highest)**: she kills a 275 HP hero at a range where you cannot respond, but creators treat it as a matchup you attack. Nerdbrain says "turret bombs are your best friend against Widow", and Kajor shows a Widow who chases a flanking Symmetra losing in close quarters; she only holds while she has a perch with no flank route and someone watching her back. **Ashe (+6.0)** is a counterwatch rating only, with more uptime and Dynamite to clear nests; Kajor counts an immobile Ashe who flanks into you as a duel you win, so she only works holding a long sightline with Coach Gun ready. **Venture** is the pro-play answer to Symmetra comps: burst that beats your ramp in a duel, Drill Dash displacement that can deny an entire team's TP by booping five people off a ledge, and Burrow as a free escape. This reads as a genuine, high-level correction rather than settled ladder wisdom: a separate creator (Sierra) frames Symmetra as a *soft counter* to exactly this bracket of close-range flankers (Tracer, Genji, Venture among them), on the logic that her optimal range is where they want to fight anyway. Trust the pro-play framing (Ocie, backed by T1's OWCS strategy) over the informal one: it's built on an actual counter-pick decision at the top level, not a general "she's fine against flankers" impression. **Pharah** is a structural problem and **Echo** a contested one (Awkward on Echo calls Symmetra "a counter for Echo straight up" because high turrets catch her flight path): flying outranges your beam, ignores turrets, and Pharah's splash pops nests around corners and knocks your team off a teleport. Against a live Pharah, a Rank-1 answer (slow3) is to bunker inside an enclosed room rather than try to out-position her in the open: she can still push you out, but every time she does you have a TP ready to relocate to the *next* room rather than being forced into open ground with no escape. The tactic collapses on maps without multiple enclosed rooms to rotate between (open, bridge-heavy layouts are the worst case): there, expect to just eat the matchup and look for pick opportunities on her supports instead.

**Tanks.** Counterwatch rates **Zarya (+14.6), Sigma (+14.3), Mauga (+12.4), Domina (+10.3), Wrecking Ball (+10.1)** as her best matchups, but Zarya is conditional: use a fast TP run-over with the team, not a slow beam duel into bubbles. Sigma’s barrier feeds charge, ammo and shields; block Accretion with a turret or Hovering Barrier to make the duel favourable. Reinhardt is a shield buffet who one-shots you if you close. Two turret beams slow Ball below fireball threshold, trapping him. Orisa is a charge battery, not a kill: ramp on her, then switch. **Winston is the dangerous one, and D.Va is contested**: Tesla pierces and tracks without aim, though Kajor shows Winston can't out-brawl Symmetra and Brigitte played together. D.Va has burst and mobility, but Defense Matrix does nothing to your beam, and Nerdbrain and The WatchOver treat Symmetra as a D.Va counter, so she only works hit-and-run, leaving before the beam reaches level 3. A concrete answer for Winston specifically (Demoshreds): the instant he drops his bubble, beam it: it's a deployable like any other, so you arrive at the engage already at L3 instead of cold.

**Freja.** Not currently in the matchup list, and per Freja's own guide (Asydix) she rates Symmetra as a hero she "doesn't really struggle against": the caveat is TP strats: existing TP-bomb/rotation tech works on her the same as any other backline target, so treat her as a soft matchup you can bomb rather than one requiring special beam positioning. Nothing about her kit specifically punishes you the way it punishes ground-bound hitscan.

**Mirror matchup.** Against a fellow Symmetra, remember you counter your own kit exactly as hard as she counters yours (Nerdbrain): beam ignores beam's leech target the same way, orbs trade evenly, and neither wall out-values the other. The match is usually decided by TP discipline and turret-bomb execution rather than the kit itself, so lean harder on your macro fundamentals (charge-first engages, stacked turrets, named TP intent) than on any matchup-specific trick.

**Supports who ruin you.** **Moira (+5.4)** self-heals while damaging, so it's effectively three consecutive orbs, and her damage pierces barriers making Hovering Barrier dead. Throw turrets around her: each takes ~half a second to clear, interrupting her self-heal, and the chip makes two orbs enough. **Ana (+4.8)** anti-nades your ramp and sleeps you out of your own bomb, though she's also a prime bomb target and a *fake* TP next to her often burns the nade. **Kiriko (+4.0)** Suzu makes the target intangible, which **pauses your beam charge**, and her TP escapes every bomb. **Wuyang (+5.7)**. Conversely a **Mercy pocket** is the best thing that can happen to you: her healing can't be blocked by barriers or hitboxes, exactly what a low-mobility beam hero needs, and a boosted L3 beam is 234 DPS.

### Synergies

**Torbjörn (61.8% combined win rate: her best duo by a wide margin).** Two area-denial Specialists means a choke nothing walks through, and you can **teleport his turret** to reposition it mid-fight or reach spots he can't.

**Brawl tanks. Junker Queen (58.3%), D.Mon (57.8%), Reinhardt (57.7%).** Reinhardt is the classic: stand behind the shield, and when he swings you already have L3. Universal rule with every speed source (Lúcio Amp It Up, Juno Hyper Ring, Kiriko Kitsune, Junker Queen Shout): **charge first, then speed**: a speed boost on a level-1 beam is wasted.

**Ult combos through the teleporter.** Non-player entities travel automatically, so a self-destructing D.Va MEKA dropped on an entry pad can reposition the bomb behind the enemy line. Creators report the same for Orisa's Terra Surge (she must press Interact herself), Earthshatter behind an enemy barrier, RIP-Tire, repositioning Ashe's B.O.B. mid-ult, and Illari's pylon. Treat the non-automatic ones as coordination-dependent plays, not defaults.

**Lúcio is close to mandatory at the top level.** T1 banning Lúcio against Twisted Minds' Symmetra comp at the 2025 World Finals broke it outright: ambient speed is what makes a TP rotation arrive as a group rather than a trickle, and Juno's ring speed is a poor positional substitute.

**Anti-synergies.** Sombra's EMP and your wall want the same moments. Tracer needs nothing you provide and outruns your TP. Symmetra + Bastion + Torbjörn produces a comp with no way to contest flying or diving enemies at all. Don't throw turrets next to a target your Ana wants to sleep: turret damage wakes it.

### Maps

Mode win rates (counterwatch.gg): **Control 55.4% · Flashpoint 54.8% · Hybrid 54.4% · Escort 51.8% · Push 48.0%.**

**Best:** Lijiang Tower **56.2%**, Nepal **55.1%**, Eichenwalde **55.0%**, Antarctic Peninsula **55.0%**, Midtown **54.6%**. Control is her best mode structurally: small maps, tight rooms, short rotations a 25 m TP still covers, and point geometry with multiple enclosed approaches for nests. On Lijiang, hold the point entrance with a turret gate, put one turret on the side path purely as a flank alarm (they reveal through walls), keep the third on your supports for peel: then TP straight onto an isolated Ana or Baptiste, force nade/lamp, TP back. Eichenwalde gives both things at once: a barrier tank to farm and a side room to be annoying from.

**Worst:** Colosseo **46.5%**, New Queen Street **48.7%**, Esperança **48.8%**. Push is her weakest mode by 3.8 points: long, wide, open maps where sightlines belong to hitscan and there is no defender-side geometry to flip, because neither team is the defender.

Shambali is one of the strongest Symmetra *pro* maps, flat, brawl-friendly, with a mega room to flip the map, because its value comes from five-man rotation TPs. Soloqueue: judge whether your team can execute those rotations before committing to the pick.

**Per-mode.** Escort/Hybrid attack: the first TP of each round should be a geometry skip out of spawn to reach the strong side before they set up (you cannot cast from inside spawn). On defense the map already favours you, so bias to bait TPs and choke nests over aggressive flips. Push: hold the bot with turrets and let the objective work: out-pressuring the objective beats winning fights, and a team contesting with turret slow can lose three fights and still win the map. Flashpoint (New Junk City, Suravasa, Aatlis): long rotations make the TP a travel tool: build one on the rotation path the moment a point is about to flip.

### Tricks & tech

- **Turret blocking.** A turret's hitbox intercepts a shot. Block Hook, Accretion, a Widowmaker/Hanzo shot, or a Deadeye bullet by throwing one at the caster's centre mass. 40 HP and a tiny hitbox make it unreliable, Hovering Barrier does the same job far better, but with the 4th charge held in reserve it is free insurance.
- **Barrier as ammo.** Any enemy barrier in your 12 m is infinite beam uptime plus 30 shields/s at L3. In a Reinhardt standoff you should essentially never stop firing.
- **Deflect is not a threat.** Your beam passes through it; your *orb* does not. Genji will send it back, though the explosion still resolves where it lands.
- **Charge off anything.** Ice walls, Petal Platforms, Torbjörn turrets, enemy Symmetra turrets, deployed mines: all count as deployables for the 0.9 s per-level ramp.
- **Teleporter placement on other people's geometry.** Pads can be built on Mei's ice wall, Hazard's Jagged Wall and Lifeweaver's Petal Platform, which reaches spots the 25 m placement rule otherwise forbids: including directly above an objective.
- **Corner shaving.** If the orb's centre circle doesn't touch the wall, it won't detonate on it. You can thread orbs past cover edges onto targets hugging corners.
- **Audio/visual tells.** Your beam's charge level has distinct audio and a visual step: communicate it to an Ana before nano, or a Lúcio before Amp It Up, so the buff lands on 180 DPS rather than 60.
- **Reveal as recon.** Turrets mark their target through walls for your whole team while firing and for 1 s afterward. One turret on a flank route is a tripwire, not just chip.
- **Teleporter-bomb bounce** (Demoshreds' Top-500 framing). Non-player entities travel the pad automatically, so throwing turrets into an active teleporter lands them already deployed on the far side: you can seed a nest in the enemy's backline before you personally commit to walking there, then follow up yourself once it's paying off.
- **Turret-flank into beam pressure** (Demoshreds). Send a turret through the TP onto an isolated target first, then take the TP yourself and open with the beam: the turret is already chipping and applying anti-heal by the time you arrive, so the target is softened before your ramp even starts.
- **Wall+turret sandwich** (Demoshreds). After placing Photon Barrier so the enemy is boxed on one side, stack turrets along the seam on *your* side of the wall regardless of which edge: the barrier means they physically cannot reach the turrets without crossing to your side first, so anyone trying to clear them walks into your beam and the rest of your nest at point-blank range the whole way there.
- **Self-destructing your own pad** (ability key, even while dead) denies the enemy a free teleport and cleans up a bait that is about to backfire.
- **Crouch-teleport** against snipers.
- **Junkrat's RIP-Tire** is destroyed by exactly one direct orb: 100 damage, no falloff. When you hear the ult, that is your only job.

### Ult usage

2025 points, 1:1 on squishies and 0.6:1 on tanks. Farm it with charged orbs between and at the start of fights. **Photon Barrier generates no perk XP while active, and neither does damage dealt through it**: ulting stalls perk progress for 12 s, so front-load your perk levels before you start walling every fight.

Two orientations. **Vertical** is the aggressive wall: it splits the map lengthwise so your team walks into their position while their far-side players are cut off. **Horizontal** is reactive: cut Deadeye, a Baptiste window, a sniper sightline, an incoming Self-Destruct. Frozen? Walk straight at them and wall: guaranteed value. The higher-level version is to wall on a *corner* so the T-shape creates four or five pockets for your team to play in, and to angle it toward where they'll retreat so you can chase, not so you seal them into safety.

**Hold it** when they have Sombra, and be willing to never use it. **Hold it** for a specific ult: B.O.B., Configuration: Artillery, Deadeye, Amplification Matrix, Earthshatter, Illari's captive sun (blocking the initial projectile stops it applying at all). **Bait it out of them** by walling from long range so their Sombra spends EMP on it and your Lúcio Beat follows into an EMP-less fight: a documented OWCS sequence. **It loses value** against dive, which jumps over or around it, and against full-team focus: 4000 HP is a lot for one hero and nothing for five. A Rank-1 self-critique worth internalising (slow3): orient the wall for the fight you're actually in, not on reflex: a vertical wall thrown to "help" a push that was really a defensive hold wasted the enable; check whether the moment calls for splitting their team or sealing an escape route *before* you press it, not after.

### Learning path

Drill in order. **Beam ramp discipline**: find the free charge source before you look for a kill, and never let a level decay because you repositioned with 2 s of grace unused. **Orb consistency at full charge only**: custom game, moving bots at 20–30 m; the hitbox is more forgiving than the visual, so most misses are impatience, not aim. **TP intent**: before every teleport, name which of the four kinds it is. If you can't name it, don't press it.

Benchmarks: (1) **≥70% of your kills on squishies begin with a beam already at L3**; (2) **teleporter uptime above 80%**, with no TP that leaves you where you started; (3) **turret-bomb conversion ≥50%**: half of committed bombs produce a kill or force two-plus cooldowns.

The plateau is always the same: learning one playstyle and forcing it into matchups that punish it. Brawl-only Symmetras die to Winston-Pharah; spam-only Symmetras throw away free tank damage in a Reinhardt mirror. The measurable escape is being able to state, before the first fight, which end of the brawl↔spam scale this comp puts you on: and then moving along it when they swap.

## Torbjörn

**Sub-role:** Specialist (Brawl/Poke, area denial). **Range band:** 8–25 m: a mid-range spam hero with a shotgun panic button, no vertical mobility, and 300 effective HP before cooldowns. **Standing:** per counterwatch.gg (2 Oct 2026, 5v5, all ranks, 68,964 tracked matches) Torbjörn is **S-tier at 55.8% win rate**: their "Best Damage one trick."

That number is real, and it is also the most misread statistic in the game. Read the per-rank split before you believe it:

| Division | Win rate | Pick rate | Matches |
|---|---|---|---|
| Bronze | 53.9% | 5.5% | 1,951 |
| Silver | 55.3% | 5.9% | 9,389 |
| Gold | 55.9% | 5.7% | 14,236 |
| Platinum | **56.0%** | 5.2% | 15,106 |
| Emerald | 54.7% | 4.5% | 6,370 |
| Diamond | 52.9% | 3.9% | 2,828 |
| Master | 52.0% | 3.8% | 756 |
| Grandmaster+ | **50.3%** | 3.6% | 114 (low confidence) |

Five things generate that curve, and none of them is "Torbjörn is the best DPS in Overwatch":

1. **The aggregate is a Silver–Plat aggregate.** 38,731 of 68,964 matches (56%) sit in Silver/Gold/Plat. The all-rank figure is mostly a statement about those ranks. Master and GM+ are much smaller samples, with GM+ only 114 games.
2. **He does not out-kill anyone; he out-survives everyone.** Per 10 minutes: 16.3 kills (Damage-role average: 16.3), **6.7 deaths (average 7.8)** and 9,422 damage (average 8,131). Identical kill output and more than one fewer death per 10 are the useful signals. At ranks where fights are decided by who staggers first, "dies least" *is* the win condition. 75 base armor blunts the low-damage-per-instance weapons (SMGs, shotguns, Tracer) that dominate below Diamond, and Overload is a one-button 400-HP-pool panic response with no aim requirement.
3. **Guaranteed, aim-free output.** A turret is 48 DPS and applies the global healing reduction while it damages a target: −30% received on non-tanks, −15% on tanks. No other Damage hero converts *zero mechanical execution* into that much throughput.
4. **Selection bias on a 5% pick rate.** Nobody is auto-filled onto Torbjörn. He gets picked deliberately: as a defensive anchor, an anti-dive counterpick, or by a one-trick with 400 hours against opponents with 4 hours of practice at killing him.
5. **His counters are coordination-dependent.** Illari, Emre and Wuyang are his hardest Counterwatch matchups (+12.0 / +11.0 / +8.9). Counterwatch's ratings are estimates from duel and teamfight outcomes, not a substitute for matchup context.

The honest claim: **Torbjörn is strong across the large lower-rank samples, while Master and GM+ are much smaller samples near the low 50s.** The 55.8% tells you he's worth learning, not that he's overpowered.

**Sept 8 2026 changes:** Rivet Gun secondary spread 4.5° → 4° (real close-range buff: the pellet cone radius at 10 m drops from 0.79 m to 0.70 m, ~21% less cone area, so pellet density on a human-sized target rises meaningfully). Anchor Bolts' throw-range bonus 50% → 25% (15 → 18.75 m, down from 22.5 m). The perk is still an 83% pick because the wall/ceiling attachment, not the range, was always the point.

### Kit — exact numbers

| Thing | Numbers | Non-obvious rules |
|---|---|---|
| **Rivet Gun (primary)** | 70 dmg, **2× headshot (140)**, **no falloff**, 1.96 shots/s (0.51 s recovery), 18 ammo (1/shot), 2 s reload, 137.25 DPS firing / 112.7 with reload. Projectile **70 m/s**, radius 0.18 m, **arcing** | Travel-time projectile: eaten by Defense Matrix / Kinetic Grasp, reflected by Deflect / Javelin Spin, blocked by barriers. **Hitting an enemy with primary fire re-targets your turret onto them** — secondary fire does not |
| **Rivet Gun (secondary)** | 12.5→3.75 per pellet, **125→37.5 per blast**, 10 pellets, 2 ammo/blast, 2× headshot (25/pellet, 250 max), falloff **10→20 m**, 1.43 shots/s (0.7 s), **4° spread**, 178.57 DPS firing. Projectile 120 m/s, radius 0.05 m | Each pellet is its own damage instance, so **armor halves it** (see breakpoints). At 20 m+ a full blast is 37.5 — it is a sub-10 m tool, full stop |
| **Forge Hammer** | 70 dmg, no headshot, **50 healing per swing to your own turret**, ~1 swing/0.7 s (**71.4 HP/s repair**), hitbox live 0.192 s, 2.5 m range, 100 DPS. Swap time 0.4 s | **Holding the hammer for 2 s fully reloads the Rivet Gun** — never press R next to your turret. No quick melee while equipped (it swings instead). Melee pierces barriers. Can only repair *your* turret |
| **Deploy Turret** | **225 HP**, 12 dmg/shot, 4 shots/s = **48 DPS**, hitscan, no headshot, **40 m attack range**, 15 m throw (ground), throw projectile 17 m/s, **2.5 s build**, 0.51 s recovery. CD **5 s base / 12 s in combat** | Targets the **closest** enemy in LOS and holds that target until it dies or breaks LOS — redirect with primary fire. **Cannot redeploy within 3 s of the turret dealing or taking damage**; destroying it inside that window incurs a longer cooldown. Interact = instant self-destruct (10,000 dmg), usable **while dead**, not while building. The *thrown projectile* is immune to DM/KG/Deflect/Javelin; the *turret's bullets* are not — Genji deflects them back into you. Can sit on Lifeweaver's Petal Platform; breaks fences in flight |
| **Overload** | **+100 overhealth**, **6 s**, 10 s CD, 0.68 s cast, **+30% move speed** (exempt from the global speed cap), primary 2.5 shots/s (+37.5%), secondary 2 shots/s (+40%), hammer 1.67 swings/s (+35%, −0.11 s initial swing), reload 1.4 s, **+6 ammo**. 175 / 250 / ~135 DPS | **Transformation:** not cancelled by Displace, EMP hack, Sleep or Stun. Overhealth vanishes the instant it expires, and enemies get **50% less ult charge** for damage into it. Reload *before* pressing it — the fire-rate bonus is worth more than the reload bonus |
| **Molten Core (Ult)** | **2350 charge**. 25 impact dmg, **190 DPS pools**, **290 DPS vs armor**, 10 ammo, 0.592 s cast, **5.5 s** to deploy, **10 s** pool life, 2.4 m radius, projectile 40 m/s. **1 ammo/0.144 s held, 1 ammo/0.016 s clicked** | **Pools do not stack** — overlapping = wasted. Orbs bounce off walls. DoT is **armor-piercing and cleansable** (Suzu removes it), and **cannot be damage-boosted** (only the 25 impact can). Orbs in flight are eaten by DM / Kinetic Grasp / Javelin Spin / Power Matrix / Kekkai Sanctuary and reflected by Deflect; **pools are immune once landed**. Refills Rivet Gun on cast |
| **Passive (Specialist)** | Elimination → reload 1.5× faster for 3 s, refreshed by further elims | Indicator right of the crosshair. Marginal on Torbjörn — the hammer already reloads you for free |
| **Body** | 225 health + **75 armor = 300**. 5.5 m/s base | Shortest model, one of the largest hitboxes in the role. No mobility ability whatsoever |

### Perks

**Minor: Pre-Heated (60% pick, owperks.com):** Molten Core activates Overload. **Minor: Hammer Time (40%):** +20% move speed with the hammer out, additive with other bonuses.

The 5.5 s you spend lobbing Molten Core orbs is the single most vulnerable window in the kit: stationary, committed, no gun. Pre-Heated pays 100 overhealth and +30% speed exactly there, and it does it without spending your own Overload press first. **Default to Pre-Heated** (KarQ; Kajor also passed on the popular Hammer Time, though his pick was the since-removed Fully Loaded). Spilo dissents mildly: Hammer Time is "fine, good for rotations". Hammer Time is a rotation perk: 6.6 m/s hammer-walking, 8.25 m/s stacked with Overload (faster than a Flanker's 6.0), worth ~1.2 s off a 40 m respawn walk. Take it on maps where you lose games to travel time and turret re-setup rather than to fights: New Queen Street, Junkertown, Circuit Royal, Colosseo. Note that Cheeseburger's widely-quoted "always take the ammo-refund minor" is **dead advice**. Fully Loaded was removed on 10 Feb 2026 and replaced by Pre-Heated; baseline Overload still returns 6 ammo.

**Major: Anchor Bolts (83%):** throw range 15 → 18.75 m, turret attaches to walls and ceilings (not breakables). **Major: Overloaded Turret (17%):** Overload gives the turret +150 HP (225 → 375) and a 3-missile burst every 1.5 s at 30 each, for 5 s.

Anchor Bolts is correct in almost every game (Kajor: 99% of the time; KarQ: "almost always") and the pick rate is not herd behaviour. Overloaded Turret's fine print kills it: **the turret has a 2 s upgrade delay during which it cannot fire, and the 5 s is counted from Overload activation: real upgraded uptime is 3 seconds.** Three seconds is 12 base shots (144) plus two missile bursts (180) = ~324 damage *if it holds line of sight the whole time*, and it must already be deployed before you press E. Anchor Bolts instead changes where the turret can exist at all: ceilings above doorways, high walls facing an off-angle, spots with no ground footprint and no easy sightline. Take Overloaded Turret only in a specific case: a static long hold where the turret has a guaranteed 40 m lane onto a choke that you will defend for the whole fight (Eichenwalde first-point gate, Suravasa Temple interiors) and the enemy has no Pharah/Widowmaker to snipe it. Kajor's one exception is overtime defense into a dive comp, where the bulkier turret is better.

### Damage breakpoints

Primary fire is the arithmetic that matters. Vs **health**, each rivet is 70 / headshot 140. Armor subtracts 7 per damage instance (capped at 50%), so a rivet into armor is 63 and a headshot 133: a 10% tax. **Each shotgun pellet is a separate instance at 12.5, which is under 14, so armor halves it to 6.25.** That single fact rewrites how you shoot tanks.

**Squishies (primary):**
- **175 (Tracer):** headshot + body = 210. 3 body = 210. Two bodies (140) leaves her alive at 35.
- **225 (Pharah, Widowmaker, Sombra, Sojourn, Freja, Kiriko, Lúcio, Mercy, Moira, Wuyang):** **2 headshots = 280**, or head + 2 body = 280, or 4 body. Head + body = 210 and **leaves 15 HP**: the most common Torbjörn tragedy. The −30% global anti-heal (which your turret applies for free, continuously) is what stops that 15 from being healed back before your third shot lands.
- **250 (Cassidy, Ashe, Ana, Soldier, Genji, Junkrat, Emre, Anran, Sierra, Shion, Venture):** 4 body / 2 head / head + 2 body.
- **275 (Reaper):** 4 body = 280. **300 (Mei, mirror Torbjörn):** 5 body / 3 head.

**Secondary:** at ≤10 m, 125 per blast: 2 blasts (4 ammo) kill anything up to 250. Beyond 10 m it decays to 37.5 at 20 m; the 4° cone is 0.70 m radius at 10 m, which is wider than Tracer or Genji. **So: shotgun the big and the slow, rivet the small and the fast**: inside ~5 m the cone is 0.35 m and even Tracer eats a near-full blast; past that, primary fire is strictly better against small hitboxes.

**Tanks: body rivets to kill:** at Role Queue HP (the +150 included, armor taking 63 per rivet), tanks take roughly 8 body rivets (Zarya, Ramattra, Doomfist, Junker Queen) up to 11 (Reinhardt, Roadhog, Mauga, Wrecking Ball, D.Mon), so one 18-round magazine covers any tank with rounds to spare. **Damage into tanks gives 40% less ult charge and perk progress**, so those numbers are a survival budget, not a farming plan.

**The correction that matters:** "use the shotgun on tanks because every pellet lands" is the most repeated piece of Torbjörn advice and it is wrong against armor. Into an armored tank, primary = 63 per ammo and 123.5 DPS; secondary = 31.25 per ammo and 89.4 DPS. **Primary out-damages *and* doubles the ammo efficiency of secondary against every armored tank** (Reinhardt, Orisa, D.Va, D.Mon, Winston, Ramattra, Mauga, Hazard, Wrecking Ball). Secondary only wins against pure-health tanks (Roadhog, Junker Queen, Doomfist), against shields, or once the armor layer is stripped. Same reason your turret is nearly worthless into armor: 12 → 6, i.e. **24 DPS into a Reinhardt**. Point the turret at squishies.

**The duel that defines him:** Kajor's guide states the concrete version: pop Overload against a Cassidy and he now needs **six** Peacekeeper shots to kill you instead of five, because 100 overhealth stacks on top of 225 health + 75 armor. One extra shot is roughly half a second of his time, and during it your own cadence goes from 0.51 s to 0.4 s: four body rivets in 1.2 s of shooting. You win that duel on fire rate and one extra bullet of buffer, not on raw HP: which means you have to hit four of four while leading a 70 m/s projectile.

### Macro playstyle

You are the second anchor, not a flanker. The best Torbjörn in the West (Cheeseburger, via Kajor's Nov 2025 breakdown) plays him **as a second frontline anchor**: holding the room opposite his own tank, drawing aggro, and lifting enemy pushes with Overload. That's the correct mental model: he's the only ranged DPS with the sustain to juggle aggro like Reaper does, and the reason his deaths/10 is the lowest in the role.

**First-fight setup, in order:** scout, then turret, then angle. Spilo's repeated correction to a Masters Torbjörn was exactly this: "scout first, then turret," because a turret thrown before you know where the enemy is holding is a turret thrown into the wrong lane. Budget the tempo honestly: 0.51 s recovery + ~1 s of 17 m/s arcing flight + 2.5 s build ≈ **3.5 s from keypress to first bullet.** Turrets must be placed ~4 s before you need them, which means before the fight, not during it.

**Three turret jobs, choose by enemy comp:**
- **Off-angle pressure**: behind or beside their push, in a position nobody expects to be held. This only works while your team is pressuring the fight in front: an off-angle turret with no pressure behind it just draws a free peel. The turret earns its keep the moment your team starts shooting and the enemy has to choose between answering that and turning to clear you, a Positional advantage you didn't have to aim for. Take this vs poke (Widowmaker / Hanzo / Pharah / Ashe).
- **Burglar alarm**: mark the flank they'll actually use, with cover so it isn't free to break. Take this vs Tracer / Sombra / Wrecking Ball / Venture (the turret can't fire on Sombra while she is stealthed).
- **Meat shield**: thrown at your own feet before a peek, as a distraction and physical cover that also eats a grenade. Strictly the worst of the three, and still better than holding the cooldown.

Even a turret Kiriko instantly deletes has done its job: the 1–2 s she spends looking at it is 1–2 s of her tank not being healed. That is the whole value proposition: not kills.

**Overload as a 6-second cycle, not a panic button.** First 3–4 s aggressive, last 2 s to disengage and walk the cooldown back. Using it *early* for spam pressure is correct if and only if you can create distance afterwards; if your tank flies back and you get walked down with Overload on cooldown, you've thrown the fight. On won fights, push with it and re-place the turret forward. On lost fights, use the second half to leave: 7.15 m/s (8.25 with Hammer Time) is the only escape in the kit, and a Torbjörn who dies after his team has already lost turns a 10 s reset into a 25 s one on a hero who needs 4 s of turret setup before he's at full strength.

Your pick dictates that your tank gets a permanent second pressure source on one flank, so your tank can commit the other way. Tell them which angle the turret holds.

### Micro playstyle

- **Crosshair at head height, always.** With a 70 m/s arcing projectile you cannot flick-correct: at 20 m the flight time is 0.29 s and a strafing target moves ~1.6 m; at 30 m it's 0.43 s and ~2.4 m. Every shot is a pre-aim plus a lead. Spilo's entire coaching thesis on this hero was that crosshair placement matters more for Torbjörn than for hitscan, because you cannot recover a badly-placed crosshair mid-shot.
- **Park the crosshair on the corner, not on the enemy.** Cheeseburger's Tracer headshots come from holding the crosshair *pinned* to the corner she must re-enter cover through, so she walks into the shot.
- **Slow down under Overload.** +37.5% fire rate makes people spray. 2.5 shots/s with 0.18 m projectiles against a strafing target is a miss machine. Deliberately fire at *base* cadence into moving targets and use the extra rate only on tanks and barriers.
- **Never press R next to your turret.** Swap to hammer (0.4 s), repair for 2 s, and the Rivet Gun reloads itself while you heal 100+ HP onto the turret. Free 2 s reload, done twice per fight.
- **Repair math:** 71.4 HP/s (83.5 under Overload); 225 HP from near-dead is ~5 swings / ~3 s. You out-repair chip below ~70 DPS and you lose to everything above it: hammering a turret under real focus fire is how you die holding a repair animation while a Junkrat splashes both of you.
- **Retarget your turret with primary fire.** The turret locks the *closest* enemy; tag the actual threat with one rivet and 48 DPS plus the anti-heal transfers onto them.
- **Weapon-swap discipline:** 0.4 s each way. Do not have the hammer out when a corner is about to be peeked.
- **Molten Core: click, don't hold.** Held, orbs leave at one per 0.144 s (1.44 s to dump 10). Manually clicked, one per 0.016 s: **the whole ult can be airborne in under 0.2 s.** That's the difference between a D.Va eating your ultimate and her eating one orb.
- **Overload survives CC.** Hacked by EMP, slept, stunned, booped: the buff persists. Pop it *while* being hooked or charged; it's already paid for.
- **Self-destruct while dead** (Interact) to start the cooldown early, so a turret is available the instant you respawn.

### What to DO

- Throw the turret before contact, from cover, aimed at an off-angle behind or beside their push: it only forces a response once your team is pressuring the fight, so time the throw to arrive with that pressure, and accept it breaking. Re-throw immediately: the base cooldown is 5 s out of combat.
- Hold the room opposite your tank. Bait a dive onto yourself, pop Overload, and lift the push.
- Use primary fire into all armored tanks; save the shotgun for Roadhog/Junker Queen/Doomfist, sub-10 m panic, and scoped Widowmakers.
- Reload via hammer, always, next to your turret.
- Pick Pre-Heated + Anchor Bolts unless you have a stated reason not to.
- Park your turret's fire on enemy supports so the −30% anti-heal is permanently applied to the healer, not the tank.
- Move the turret if it isn't being shot at *or* shooting. A turret that goes ignored in mid-fight is a wasted cooldown.
- Click Molten Core out in one burst, aimed at retreat paths, corners and high ground: not at the enemy's feet.

### What to AVOID

- **Babysitting the turret.** The single most game-losing Torbjörn habit: standing next to it hammering while a Junkrat or Pharah splashes you both. You are worth 137 DPS with a gun and 71 HP/s with a hammer; pick the gun.
- **Front-lining the turret.** If it's the first thing they see when they turn the corner, it's a 5 s cooldown donated.
- **Using the shotgun on armored tanks.** Halved pellets, half the ammo efficiency, worse DPS than primary. See the breakpoints.
- **Saving Overload as a pure panic button.** Holding a 10 s cooldown for a dive that never comes is 6 s of missing offensive pressure every rotation. Kajor's own earlier guides advised late usage; the #1 Torbjörn's actual pattern is early-and-often *with an escape plan*.
- **Spamming the fire rate during Overload.** More shots, fewer hits.
- **Overlapping Molten Core pools.** They do not stack. Ten pools in one puddle is one pool.
- **Casting Molten Core against a live Defense Matrix, Kinetic Grasp, Javelin Spin or Genji Deflect.** Wait it out or click the whole ult in 0.2 s.
- **Taking hard flanks.** 5.5 m/s and no escape. Soft off-angles with a retreat lane, or nothing.
- **Chasing Nano Boost.** Your damage isn't accurate or bursty enough to deserve it, and the pools can't be amped at all.
- **Building your ult off the tank.** 40% less charge; 2350 is a long way at 943 damage/min.

### Matchups

**Damage you beat:** **Vendetta** is a favorable Counterwatch matchup, and **Tracer** is an overrated answer when you keep a turret and Overload available, and your 75 armor halves her 5.75-damage bullets. **Genji** and **Wrecking Ball** are also common reasons players pick Torbjörn. **Widowmaker / Hanzo** flip on short sightlines, where one 140 headshot can force a peek back.

**Damage you lose to:** **Emre (+11.0, his hardest DPS counter on Counterwatch, though no creator or Reddit thread discusses it)** is a stat-only read. **Pharah** is Cheeseburger's first ban: an aerial target your turret handles only if it covers airspace, while her direct hits delete both you and it. **Ashe / Cassidy at range**, **Junkrat when he's the one on the angle**, and **Widowmaker on an open sightline** also exploit a static turret or your shorter effective range.

**Tanks:** **D.Mon (+28.2)** is Counterwatch's highest Torbjörn-favored matchup; an off-angle turret can bypass her frontal barrier. **Reinhardt (+11.3), Roadhog (+8.5)** and **Winston (+8.4)** are also listed among his easiest matchups (Roadhog's rating predates his 6 Oct 2026 rework; his Trash Compactor (10s, lasts 2s) now absorbs rivets fired into his front, so shoot him after it ends). **D.Va is your worst tank matchup**: Defense Matrix lets her reach and gun down the turret, and can negate Molten Core in flight. **Zarya** can gain energy from turret damage; **Sigma** can eat airborne orbs with Kinetic Grasp.

**Supports who ruin you:** **Illari (+12.0)** is Counterwatch's hardest matchup. **Wuyang (+8.9)** can boop you off an angle, and **Kiriko (+8.9, 27% pick rate)** is the highest-impact ban; Suzu cleanses Molten Core's burn and Swift Step bypasses zones. **Mercy (+7.2)** boosts whoever is deleting your turret and can heal through its chip. **Ana (+3.0)** can interrupt a Molten Core cast with Sleep Dart; **Lifeweaver (+6.3)** can pull targets out of pools.

### Synergies

**Symmetra: 61.8% combined win rate, the strongest current duo for him.** Two independent deployable damage sources means the enemy has two things to turn away from; her Photon Barrier can shield your turret through a poke window; and her Teleporter (placement range now 25 m, 1.25 s reuse) is a genuine mobility solution for a 5.5 m/s hero with no dash: it lets you re-place turrets on angles you could never walk to in time.

**D.Mon: 60.5%.** Her 650 frontal barrier shelters a turret placed behind her, her Propulsors make her the aggro magnet while you hold a static off-angle, and Surging Strike's damage amplification multiplies your rivets (though not your pools).

**Zenyatta: 58.8%.** Discord on your target turns 70 into a real breakpoint (head + body starts killing 250s) and covers your worst weakness: burst. Note the limit: Discord and Mercy beam **do not amplify Molten Core's pools**, only the 25 impact.

Best tanks generally: **Reinhardt, Orisa or Sigma**: a barrier tank that protects turret placements and forces the slow, grouped fights where 48 DPS of free chip and a 10 s zoning ult compound. **Domina (59.2%)** works for the same reason.

**Anti-synergies on your own team:** **Mercy pocketing you** is a waste: your damage doesn't scale with amp the way a Pharah's or Ashe's does, and half your kit output (pools, turret when amp is applied to you) is amp-immune by design. **Ana Nano Boost on Torbjörn** is a meme, not a play; give it to someone whose damage is accurate. **A second slow, static hero** (Bastion, Mei) on a Push or Flashpoint map produces a comp that cannot rotate and loses to any dive that ignores the turret. **Lifeweaver pulling you** mid-Overload throws away the only 6 s you had.

### Maps

Per counterwatch.gg on 2 Oct 2026, **Hybrid 56.7% > Control 55.6% > Escort 55.2% > Flashpoint 54.1% > Push 53.3%**. He wants a fixed objective with defined chokes and re-usable off-angles; he hates maps that ask him to walk.

**Best maps:** **Eichenwalde (57.5%)**: the gate choke, the bridge, and the castle interior are all short-sightline, cover-dense geometry where a wall-mounted turret above a doorway (Anchor Bolts) covers the only entry and 4° shotgun blasts land on tanks squeezing through. **Paraíso (56.8%)** and **Numbani (56.1%)**: layered high grounds behind the enemy push, exactly Kajor's Blizzard World example: turret on the high ground *behind* where they're pushing, so killing it means turning their backs on your team. **Midtown (56.0%)** and **Neon Junction**: indoor/outdoor transitions with rooftop and interior angles that give the turret cover and you a 20 m sightline you can retreat from.

**Worst maps:** **New Junk City (51.1%)**. Flashpoint's five-point rotations mean your turret dies with the fight and you walk 40 m to the next point at 5.5 m/s; this is the map to take Hammer Time on, and often the map to not pick Torbjörn on. **New Queen Street (52.3%)** and **Junkertown (52.5%)**: long open lanes where hitscan out-trades a 70 m/s arcing projectile and there's nothing to hide a turret behind.

**Per-mode notes:**
- **Control:** turret pre-placed off the point, not on it. Both teams funnel through the same two entries every fight, so one good wall spot pays for the whole map. Overload early on the first contest: you get it back before the second.
- **Escort:** turret on the payload is the classic mobile-turret trick and it's fine on attack (it advances for free) but it's a front-line turret, so expect it to break; prefer the flank lane next to the cart. Defensively, pre-build on the final choke during setup.
- **Hybrid:** his best mode. Point A defense with a wall turret covering the door plus you on a covered mid sightline is the strongest thing he does.
- **Push:** worst mode. The robot walks, you don't. Hammer Time, and expect to re-place the turret every 20 s.
- **Flashpoint:** pick him only if you're playing the defensive point-hold pattern; treat his 5 s base turret cooldown as your only tempo tool between rotations.
- **6v6:** turrets die faster to an extra body but off-angle turrets are worth more, because two barrier tanks mean the front line is unkillable and your only real damage is the angle nobody's covering.

### Tricks & tech

- **Hammer auto-reload** (2 s with hammer equipped): the single highest-value habit on the hero.
- **Turret retarget with primary fire**: a one-rivet tag moves 48 DPS and the anti-heal onto the target you care about.
- **Pre-peek turret as cover**: the thrown turret is a physical object that blocks projectiles; throwing it before a duel splits attention and can body-block an incoming grenade.
- **Wall/ceiling spots (Anchor Bolts):** above doorways, on high interior walls, on ledges with no ground footprint. Clowner's spot logic generalises: the good ones set up a genuine crossfire that guarantees damage, are hard to kill without the enemy spending resources, and can be placed quickly from a position close to your own team; if a spot fails any of those three tests, it isn't a good spot no matter how clever it looks. Concrete examples in that vein. Junkertown's cliff-edge gap on the main straight; the Dorado ledge covering main choke; the Hollywood second-point spot behind the wagon that peeks over it; Numbani second point, turret at Coast-side mega rather than on the green bus, because the bus is the first thing they see. Klenzer's dedicated map guides extend the same logic in depth on **Eichenwalde**: a bush turret on first point covering the archway and back line simultaneously, a wall-lodge spot wedged between two roof floors on the site brawl, and third-point turrets split by role (support/DPS-behind-cart, tall-tank, flanker-covering, point-holding) rather than one generic placement: and on **Blizzard World**, where the throughline is holding first-choke turrets from the hay bale and box high ground, then re-placing per point specifically to protect the bridge into second-point high ground and to punish flankers on the notoriously open third point.
- **Self-destruct while dead** to start the cooldown during your respawn walk.
- **Molten Core rapid-click** (0.016 s/ammo) to dump the entire ult before a Matrix can react.
- **Molten Core bounce**: orbs bounce off walls, so you can seed pools around a corner you can't see or get sightline on.
- **Overload through CC**: a transformation, not a buff; hooks, charges, boops and sleeps don't remove it.
- **Petal Platform turret**. Lifeweaver's platform carries your turret to height, in either placement order.
- **Audio cues:** the turret build-up, the turret's firing chirp, and the turret-destroyed callout are your free radar. A turret that starts firing on a flank is a positional read, not just damage: and enemies hear your turret too, so a burglar-alarm turret sometimes deters a flank it never shoots.

### Ult usage

2350 charge, and **damage into tanks contributes at 60%**: so a Torbjörn who spends the fight pelting a Reinhardt's armor charges Molten Core roughly 40% slower than one who chips squishies. A turret that holds an off-angle for a full 10 s fight is ~480 damage ≈ 20% of your ultimate, which is the strongest argument for the covered off-angle turret over the meat shield. Kajor adds that an angled turret is more likely to hit health than shields, and he says that is what builds ult charge.

**Use it mid-fight, always.** Both Kajor's guides and Spilo agree, and the mechanics explain why: 0.592 s cast, 5.5 s of committed deployment, 10 s pool life, and no way to force anyone into the pools. Pressed at "3-2-1 go," it's kited around for free. Pressed once bodies are committed and the enemy is already engaged at a choke, the 190/290 DPS lands. The three best uses, in order:

1. **Zone the retreat, not the target.** Orbs land *behind* their front line so your team's push forces them backwards into pools. Corners and retreat paths, not feet.
2. **Deny power positions.** Pool the high ground or the flank they need, and their Genji/Echo/Pharah can't take it: or a Brigitte holding it has to split off and reroute. This is the use most people miss.
3. **Anti-dive self-zone.** Pool the floor around yourself so Winston/Genji/Tracer can't stand on you. Stack with Overload (free via Pre-Heated) and the turret and you become genuinely unpushable for 10 s.

**Hold it** when the enemy has a live D.Va Matrix, Sigma Grasp, Orisa Javelin Spin, Genji Deflect or Doomfist Power Matrix looking at you: or a Kiriko with Suzu, who cleanses the burn off whoever matters. **Bait it out of the enemy** by making the turret and yourself look like an easy dive: they commit, then you pool the floor. **It loses value** against mobile comps (everything just leaves), against Zenyatta's Transcendence (out-heals 190 DPS outright), and anywhere with two exits from the pooled area. Combo it with anything that pins: Zarya's Graviton, Sigma's Gravitic Flux, Reinhardt's Earthshatter, Ramattra's Annihilation, Mei's Blizzard: a rooted target in a 290-DPS armor-piercing pool dies with no further input from you.

### Learning path

**Drill first, in this order:** (1) Rivet Gun leading at 15–25 m in the aim trainer: this is the only hard mechanic in the kit and everything else is decision-making. Pre-aim at head height, lead 1.5 m at 20 m, fire at base cadence. (2) The hammer-reload habit until it's automatic. (3) Turret placement as a pre-fight routine: scout, then throw, ~4 s before contact, from cover, facing an off-angle.

**Three measurable benchmarks:**
1. **Deaths per 10 minutes under 6.7.** That is the current Counterwatch figure for the hero. If you're above it, review whether you're baby-sitting turrets or flanking.
2. **Primary-fire accuracy and damage split:** review whether you are relying on the shotgun outside close range.
3. **Turret uptime:** it should be alive and firing for the majority of every fight. Count re-places in a VOD rather than holding a turret that is doing nothing.

**The plateau** is Diamond, and it's the same wall twice. First, the hero stops carrying: opponents start banning or picking Pharah/Emre/Illari, and a 70 m/s projectile against players who strafe on reaction becomes a real accuracy problem rather than a free 70 damage. Second, the habits that won you Plat games, turret in a lane everyone knows, Overload as a reactive panic press, hammering a burning turret, get punished instantly. Breaking through means treating Torbjörn as a positional second anchor whose gun happens to matter: unusual turret angles, Overload spent proactively on a 6 s cycle with an exit, and honest recognition of the games where the correct Torbjörn play is to not play Torbjörn.

## Tracer

**Flanker · Dive · 0–10 m kill band.** B-tier, **50.7% win rate over 87,922 tracked matches** (Counterwatch, updated 2 Oct 2026). The rank curve is the interesting part: pick rate climbs 4.2% (Bronze) → 18.8% (GM+) while win rate falls 51.8% (Diamond) → 50.3% (Master) → 49.5% (GM+). She is played most where she wins least. Her per-10 line, 16.2 kills, 7.3 deaths, **0.0 assists, 6,061 damage vs the 8,131 damage-role average**, tells you what the hero actually is: she gets kills without padding the damage number. Chasing the damage number is the single most common way to play her badly.

### Kit — exact numbers

| | Value | Mechanical rules |
|---|---|---|
| **Health** | 175 (no armor/shields) | Lowest in the game. The critical-health gasp triggers at 70 HP, not 25% — you and pilot D.Va are the exceptions. Global regen: 10 HP/s + 5% max HP/s (= **18.75 HP/s**) after 6 s undamaged. |
| **Flanker passive** | Small packs **125** (not 75), large **300** | Tracer gets no benefit from the large-pack increase (she caps out). She does get **6.0 m/s base move speed** instead of 5.5 — +9.1% on every rotation, ~2.5 s saved over a 165 m walk. Pack overheal is scored but grants **no ult charge**. |
| **Pulse Pistols** | 5.75/bullet, 2 bullets/shot = **11.5/shot**, 20 shots/s, **230 DPS**, 40 ammo, 1.0 s reload | Hitscan, ×2 head, 0.02 m bullet radius (0.04 before 6 Oct 2026), 3.5° max spread **reached after 3 shots**, ~0.22 s spread recovery on pause. 40 ammo ÷ 2 = 20 shots = exactly **1.0 s per magazine**, so with the 1.0 s reload overall DPS is 115 (230 per magazine over 2.0 s; the wiki infobox still lists a stale 120). Barriers block it; Defense Matrix / Kinetic Grasp / Javelin Spin do not (hitscan). **Genji's Deflect returns it.** |
| **Falloff** | 10 m → 20 m, 100% → **30%** | At 15 m a bullet is 3.74; a flawless magazine is 149.5 and cannot kill a 225. Past 20 m a full magazine is **69 damage**. |
| **Blink** | 7.5 m, **3 charges, 3 s each**, 0.1 s reuse recovery | Teleports in your **movement-input direction, not your look direction** — this is the whole hero. Instant (no travel), so it breaks tracking mid-burst. Triple-blink = 22.5 m in ~0.2 s. Does not clear debuffs. Silenced by Hinder, disabled by an EMP hack. Blinking *over* a Steel Trap avoids it; blinking cannot free you from one already triggered. |
| **Recall** | **12 s** CD (13→12 on 11 Aug 2026), rewinds 3 s, **0.9 s invulnerable** | Restores position, look direction, **ammo (full reload)** and health to the *highest* value in the last 3 s. Phased: immune to all damage, untargetable, and **removes a stuck Pulse Bomb**. Lesser cleanse — it will not save you from Stun, Knockdown, Displace or an EMP hack. Does **not** grant overhealth, but overhealth you already have survives the rewind. On moving platforms/payload it returns you to the platform's *current* position, not a point in mid-air. |
| **Pulse Bomb** | **1375** charge. 5 stick + **350** explosion (falloff to 70), self-damage **175–35** | 15 m/s projectile, 0.22 m radius, 1 s fuse, 2 m → 4 m blast falloff, cast 0.144 s + 0.192 s recovery, no headshot. Stick + blast = **355**. The projectile is eaten by Defense Matrix, Kinetic Grasp, Javelin Spin, Power Matrix and Kekkai Sanctuary, and **reflected by Deflect** — but once stuck, the stick and explosion are untouchable by all of them. Suzu and Life Grip still delete a landed stick (both phase the target). Stick and explosion are **separate damage instances**, so armor shaves each one. Self-damage at the epicentre is exactly 175: **your own bomb kills you from full health.** |
| **Quick melee** | 40 damage, 1 s CD, 2.5 m, 0.128 s active | Relevant only because of Kinetic Reload. |

### Perks

Two of the old options are gone: **Chronal Dash** (+20% blink distance) was removed 11 Aug 2026 and **Flashback** on 10 Feb 2026: guides recorded before August still discuss both; ignore that advice.

**Minor: Temporal Regen (57% pick, owperks.com):** passive health regeneration triggers 100% faster. Use the shorter out-of-combat gap to heal behind cover between dives; do not treat it as in-combat sustain.

**Minor: Kinetic Reload (43%):** melee hits grant **12 ammo** (nerfed from 20 on 16 Jun 2026), triggering per enemy hit. 12 ammo = 6 shots = 69 more body damage, plus the 40 from the melee itself: **109 extra damage without paying the 1 s reload.**

*Rule:* Temporal Regen by default (57% pick; KarQ's Season 4 perk review, recorded while Temporal Regen was still 50%, still takes Kinetic Reload at the highest level for the extra ammo): it converts cover time into health, and cover time is something you take anyway. Take Kinetic Reload only when the enemy comp forces you into sub-3 m brawls you can't disengage from (Reinhardt/Mauga/Junker Queen fronts, tight Hybrid first points) where you'd be in melee range regardless and the 1 s reload is the thing killing you.

**Major: Quantum Entanglement (72%):** Recall grants **50 overhealth + 20 ammo, decaying over 6 s**. The overhealth is +28.6% effective HP on a 175 HP body, the 20 ammo is 10 shots (115 body damage) on top of the free reload, and overhealth gives the enemy **50% less ult charge** for the damage they chew through it. It fires every 12 s, on the button you press most.

**Major: Blink Packs (28%):** health packs restore 1 Blink charge. Combined with the Flanker passive a small pack is now 125 HP **and** a blink: a ~4.5 s cooldown skip stapled to a heal.

*Rule:* Quantum Entanglement unless the map hands you packs on your actual flank route. KarQ and Spilo dissent: KarQ sees most Tracers on Blink Packs now, and Spilo rates Blink Packs slightly more consistent for the average player. Kajor's analysis of the Extinction–Disguised series is a clean natural experiment: Ryan and Yonjun ran Blink Packs on Lijiang, where the pack near the flank path repeatedly handed Ryan a fourth blink mid-chase, while Rocket and most EU/Saudi Tracers default to the Recall perk. Blink Packs on Busan, Lijiang, New Junk City and any map where you're being mirrored by another flanker (the packs become a chase-breaker); Quantum Entanglement everywhere else, and always when you're the one being dived.

### Damage breakpoints

Everything below assumes point-blank (inside 10 m). Solve `5.75·body + 11.5·head ≥ HP`.

- **175 (mirror Tracer, pilot D.Va):** 31 body bullets (178.25), or 16 crit bullets (184), or any mix where `body + 2·head ≥ 31`. Sixteen shots: 0.8 s.
- **225 (Widowmaker, Sojourn, Pharah, Kiriko, Lúcio, Mercy, Moira, Sombra, Freja, Jetpack Cat, Wuyang):** a **flawless 40-bullet magazine is exactly 230**: five damage of margin. One missed shot (two bullets) and they live at 6.5 HP. This is the reason "I one-clipped and they survived" is the defining Gold experience.
- **250 (Ana, Cassidy, Ashe, Soldier, Hanzo, Genji, Junkrat, Shion, Sierra, Emre, Anran, Venture, Mizuki, Illari, Baptiste, Lifeweaver, Brigitte, Zenyatta):** a perfect body-only magazine leaves them at 20. You need **4 crit bullets out of 40, with zero misses** (230 + 23 = 253). Practically: assume every 250 needs a magazine *and* a follow-up, so plan the corner before you open fire.
- **275 (Reaper, Vendetta 200+75):** unreachable in one magazine without ~9 crit bullets. Don't start these fights at full enemy health.
- **Global −30% anti-heal:** at 20 shots/s you refresh the debuff continuously. Tracer is the best healing-suppression hero in the game simply by holding M1. This is what makes a "pointless" 80-damage trade into a support worth taking: for the next three seconds their pocket heals for 70% while your tank is hitting them.
- **Pulse Bomb, direct stick (355):** kills every squishy outright, kills Mei (300) and Torbjörn (300). **Bastion survives at ~4.5 HP**: armor halves the 5 stick to 2.5 and shaves 7 off the 350, giving 345.5 into a 350 pool. Old guides claiming "pulse always kills Bastion" are wrong at current numbers.
- **Stick + one full magazine (585):** at Role Queue HP (tank passive's +150 included) it kills Doomfist and Junker Queen (525), Zarya (550), and Ramattra (525) if the bomb lands before the magazine chews his armor. **Sigma (600) survives on ~15; Orisa, Winston, Hazard, Domina and D.Va (600 to 675) and everything at 700+ survive outright.**
- **Into tanks generally:** a magazine is 230 raw but worth 40% less ult charge and perk progress. To bank a 1375 ult purely off a tank you must deal ~67% more damage than you would off squishies. Tank chip is filler between real engagements, never the plan.

### Macro playstyle

**Avoid even duels.** Spilo's coaching thesis: *every character in the game will beat Tracer in a stat check* if the fight is fair, so take a free trade before the duel starts. Her 175 HP and 10 m falloff mean an even fight is a losing fight. What she does instead is take **free trades**: arrive at a target who is looking at something else, deliver one magazine, and leave before the model turns. A free trade that costs you damage was not a free trade.

**Duel selection, concretely.** Kajor's framing on who you're even allowed to fight: standing in front of the enemy team is always wrong, full stop: you want to be **beside** them (forcing a turn) or **behind** them, never in their frontal cone. Standing in front means you get poked out by an ability you never saw coming; standing beside or behind means you're already firing while they're still turning to face you, which is most of your effective-damage advantage right there. Awkward's rule for when a duel is even worth entering: **kill likelihood, not opportunity**. An open angle isn't a green light by itself: go in when your tank has already committed, when cooldowns are visibly down, or when a target is already low. Going in "because the angle was open" and eating three people's attention is not a duel you were supposed to take, and Awkward is explicit that this, not bad tracking, is the single most common way Tracer players burn Recall too early: forced Recalls come from bad angle selection, not enemy skill.

The loop: **surprise → one magazine → drop aggro → wait 2–3 s → re-emerge from a different angle.** Dropping aggro means breaking line of sight and exploiting object permanence: the enemy has to decide whether to keep watching a corner you may have left. When you hear them commit to something else (a reload, an ability, their tank taking damage), you re-emerge and take the same trade again on a target now at 150 HP with a suppressed healer. Three of these in a fight is a dead support without you ever having been in a 1v1.

**Cooldown economy is the actual skill.** Blink costs 3 s; forcing a Suzu costs the enemy 14 s. That is a 4.6:1 trade, and you can make it four times a fight. The discipline is refusing the trades that run the other way: a 12 s Recall spent on an engagement that produced nothing is a straight 12-second loss of presence, and Tracer's value *is* presence in the enemy half. Recall when a committed dive has already banked a kill or a free trade, or when you're eating a burst you can't rewind out of later: not because someone looked at you.

**Blink economy over Recall economy.** Awkward's phrasing of the same rule from the movement side rather than the cooldown side: use as few blinks as possible to both engage *and* disengage, so you always have a blink in reserve to do the other half of the loop. Walk into range, spend one or two blinks only for the actual duel, and if the enemy gives chase, retreat the same way, a little distance, a beat, a little more, rather than triple-blinking away in one burst. A Tracer who blinks out with nothing left is a Tracer who cannot re-engage the moment the enemy turns defensive, which is exactly the moment a second free trade is sitting there for the taking.

**Blink floor.** Contenders coach Sword's rule, relayed by Kajor: keep **1.5 blinks at all times**. Three charges at 3 s each means a full dump costs 9 s of helplessness. Holding at 1.5 means you always have an exit and are never more than 4.5 s from a full kit. Corollary, and the largest single difference between GM and Gold: **if you spent a blink to *reach* a target, you made a mistake ~90% of the time.** Blinks are for surviving an engagement you walked into, not for arriving.

**First fight and timing.** Engage roughly **one second after your tank commits**, not on a fixed distance or because the angle looks open: that's the moment the enemy backline's attention locks forward and stops watching for you, turning your flank into a real threat instead of a free kill for whoever's on cooldown. The more lethal your engage (you have bomb, their backline is Baptiste/Zenyatta), the *later* you time it. If you can't kill anything, go early instead and bait attention to buy your team the opening: that's a Numbers advantage even without a kill, since every enemy watching your flank is one who isn't shooting your team.

**Won vs lost fights.** Won: don't chase kills into their spawn; rotate to the next fight's angle or contest the pack the enemy flanker wants. Lost: you are the stall. Blink the outskirts, force touches, buy your team the respawn: but never die 2 seconds before them. A staggered Tracer hands the enemy a fight where nobody has to watch their back, which is worth more than your body was.

**Your pick dictates positioning.** When you hold a flank, the enemy Widowmaker can't hold her perch and their Ana can't stand still. Say it in comms: your tank should take the aggressive angle the moment you commit, and your hitscan should take the sightline the enemy sniper just abandoned. When you have point control you also get the inverse for free: the enemy flanker must spend blinks touching, which is a free layup for you.

### Micro playstyle

**Aim.** Pure tracking, no flicking, no leading. At 230 DPS and a 1.0 s magazine, crosshair placement is chest-height and you climb to the head as the target's strafe stabilises.

**Spray vs burst: resolved.** Max spread (3.5°) arrives after **3 shots**, and pausing recovers it in ~0.22 s. So: inside ~5 m, against a target you have pinned or who is reacting, **spray the full magazine**: spread is irrelevant when the hitbox fills your screen, and 230 DPS is the whole point. At 7–12 m against a strafing target, **burst in 3-shot taps with a beat between them**: you lose theoretical DPS but you convert far more bullets, and the alternative is Kajor's example of a Tracer spending three magazines to kill one Cassidy. The tell you're doing it wrong is mashing M1 while your reticle lags the target: stop firing, re-acquire, resume.

**Blink-strafing.** Because Blink reads your movement keys, you can hold A or D, blink laterally 7.5 m, and never move your crosshair off the target. Duelling technique: strafe → blink perpendicular to their aim → keep firing through the teleport. Never blink along your view axis in a fight; that closes distance, telegraphs your landing spot, and wastes the charge. Blink *backwards* (S) is the underused one: it breaks tracking and opens falloff-safe distance simultaneously.

**Reload discipline.** One second of reload is one second as a stationary 175 HP target. Never reload in the second before you plan to Recall. Recall reloads free. If you're down to a few bullets with Recall up, dump them and Recall rather than paying 1 s. Use corners to reload: the same corner buys you a reload, a blink charge, and Temporal Regen ticks simultaneously.

**Animation cancels and sequencing.**

- **Pulse Bomb → Blink on the next frame** cancels the 0.192 s throw recovery and lets you 180 instantly. This is what makes "blink in, bomb, blink out" a ~0.5 s sequence instead of a second of standing still.
- **Recall's animation is thinking time.** You're invulnerable for 0.9 s inside it and you already know where you'll land: use it to pick the blink direction instead of emerging into the open.

**Cover and peeking.** Every engagement should be built around a specific piece of terrain you can be behind in one blink or less. Kajor's terrain point is the whole game: a Tracer playing corners holds 1.5+ blinks through a 35-second fight; a Tracer swinging wide in the open burns three in ten seconds and then has to Recall, which is 12 s of nothing.

### What to DO

- Bank your engage until ~1 s after your tank's commit, not on a fixed distance or a good-looking angle: that's the moment the enemy backline stops watching for you and your flank turns into a real threat instead of a free kill.
- Open on targets who are **not looking at you**, every time. If they're already tracking you, the trade is gone: leave and come back.
- Keep 1.5 blinks. Count them out loud in VOD review.
- Break line of sight after **one** magazine. Two magazines on the same aware target is the mistake.
- Use packs as a rotation node: a small pack is 125 HP (and a blink with the perk): plan flanks that pass one.
- Suppress healing on the support your team is shooting even when you can't kill them. −30% for three seconds, refreshed continuously, wins fights you never appear in.
- Mirror the enemy flanker when your backline is Ana/Zenyatta-shaped. Shepherding their Tracer back to her team is worth more than a coinflip 1v1 in their spawn.
- Pre-commit your pulse ritual: two blinks banked, blink → stick → blink out, the same way every time.
- Fight from beside or behind the enemy's frontal cone, never from the front. Awkward's clock-face rule. You take less chip and land more of your own damage before they can turn.

### What to AVOID

- **Don't blink to reach a target.** Walk there at 6.0 m/s and spend the blinks on the fight.
- **Don't Recall after landing a Pulse Bomb.** The 3–4 s after detonation is your highest-value window in the entire game: everyone is panicking, cooldowns are flying, and nobody is tracking you. Stick, blink aside, and unload; 355 + 230 is 585: in Role Queue that kills Doomfist, Junker Queen and Zarya (Ramattra only if the bomb pops first), while Sigma and every bigger tank survive, so finish those with your team.
- **Don't Recall because you got scared.** Recall reacts to *damage you cannot rewind*, not to being looked at.
- **Don't fight past 12 m.** A flawless magazine at 15 m is 149.5: it doesn't kill a 225. You are donating ult charge.
- **Don't chase your damage number.** 6,061 per 10 is Tracer's current tracked figure, 2,070 below the damage-role average; the kills-per-damage ratio is the stat that matters.
- **Popular-but-wrong:** "triple-blink in, bomb, Recall out." It looks great and it costs you 9 s of blinks plus 12 s of Recall to buy one kill you'd have gotten from a two-blink ritual: and it throws away the post-detonation window.
- **Popular-but-wrong:** "always stick the tank because they're easy to hit." Sticking a squishy who isn't looking at you is a guaranteed kill and an instant 5v4; pro attach rates run above 60% (Kajor). The tank stick is the fallback when nobody is surprisable, and it is only correct if you commit the follow-up magazine.
- **Don't bomb into a live Suzu, Life Grip, or Kekkai Sanctuary.** Counterwatch lists Kiriko at a 27% pick rate. Count her 14 s.
- **Don't take a duel just because the angle is open.** Awkward's rule: kill likelihood decides whether you engage, not "nobody's looking yet." Wait for the tank's commit, a visible missing cooldown, or a target already low: an angle with no kill behind it just burns your Recall early and removes your aggression for the rest of the fight.

### Matchups

**DPS you lose to.** **Junkrat (+8.6 counter rating, her hardest)**: a direct frag is 45+80 = 125, leaving you at 50; Concussion Mine is up to 120 on a 7 s cooldown (8→7 on 8 Sep 2026); **Steel Trap is 100 damage plus a 2.5 s root, which is simply death** because your entire escape kit is a horizontal ground movement ability. You can blink *over* an untriggered trap but never out of one. His pre-detonation audio cue comes with a 0.3 s freeze during which nothing stops the explosion. **Cassidy (+8.2)**: 70/140 with no spread and falloff that doesn't start until 25 m; he cannot one-shot you, but at 2 shots/s two hits (0.5 s apart) do. Eat the first shot and you have 500 ms to be somewhere else. **Hanzo (+5.8)**: a full-charge headshot is 250 and he only needs a ~0.50 s draw to lethal you; body shots leave you at 50. **Shion (+5.3)**: 35 per hitscan shot, falloff starting at 20 m, plus a 140-damage X-volley; he out-ranges and out-stat-checks you in every symmetric fight. **Roadhog (+5.5, mixed; rating predates his 6 Oct 2026 rework)**: one hook used to be one death; the hook now stuns 0.3 s and leaves you 4.5 m from him, which Blizzard says dampens the combo's lethality. Still respect hook range (provisional: pre-rework source). **Sierra**: the newest hitscan can hold high ground you simply cannot contest; only a Lúcio beat or chip damage that pokes you down near half HP lets anyone else close the distance safely, so treat her sightline as a no-go zone rather than a duel (Kajor). **Symmetra**: a genuine soft-counter pick, and multiple creators independently land on her for the same reason: her optimal range is exactly the close band flankers want to fight in, so if she's up, expect turret and beam pressure the instant you commit (Abby's Sierra guide). **Venture**: a hard counter on narrow or enclosed maps (Kajor), where one direct hit is half your HP, the splash denies cover and Drill Dash stops your blink-melee. Kajor says it is not a "magical" counter on open maps, where you can blink around the splash, and Spilo agrees it is map situational. Hanzo's minor perk hacks nearby health packs for 30 s, aimed squarely at pack-dependent flankers: check a pack is actually live before you route a flank through it (Kajor).

**DPS you beat.** **Bastion (+6.5)**: immobile in Assault configuration, and while a bare stick leaves him at ~4.5 HP, a stick plus two bullets ends him. **Pharah**: you can't reach her, but she can't meaningfully threaten your ground plane either; ignore, don't chase. **Widowmaker**, map permitting (Kajor: it worked on Ilios, but on Junkertown the Widow got three kills before Tracer arrived): she needs distance and a perch; you invalidate both, and her SMG loses point-blank.

**Tanks.** **D.Va / D.Mon**. Defense Matrix eats the bomb *projectile*, never the stick; bomb only after Matrix is spent. Mech at 675 (Role Queue) survives stick + clip; the pilot at 175 does not, and a stick right as she ejects is free. **Winston**: he matches your range but not your burst; stand and fight only with full ammo and blinks, otherwise you lose to Barrier dancing. **Zarya**: stop firing the instant a bubble goes up; your fire rate feeds energy faster than any other hero's. **Orisa / Doomfist**. Javelin Spin and Power Matrix eat the bomb in flight; these are the two tanks Spilo flags as genuinely pulse-resistant. **Junker Queen (525)**: stick + one magazine (about 585) kills her outright; she is the correct fallback ult target. **Reinhardt / Mauga (700)** survive stick + one magazine in Role Queue, so bomb them only when your team's damage is already on them. **Wrecking Ball (725)**: the combo falls short of his pool, and Adaptive Shields can bank bonus shield off recent crowd control right before you land it; confirm his shield bar is actually down before you commit the bomb (Redeznt). **Roadhog (750)**: survives the combo and hooks you; do not go near him without a reason.

**Supports that ruin you.** **Kiriko (27% pick rate)**. Suzu is 14 s, 4 m radius, 0.5 s invulnerability, and phasing **removes your stuck bomb entirely**. **Mizuki (+4.1, 14% pick)**. Kekkai Sanctuary eats the bomb in flight, and her aura healing outpaces chip. **Lifeweaver**: Counterwatch rates him Tracer's *easiest* matchup (+8.4) because he loses every duel, and that is a trap: Life Grip pulls a stuck target out and cleanses the bomb, a complaint that shows up repeatedly on r/Competitiveoverwatch. His own technique for surviving you without winning the duel: pre-place a Life Grip pod *before* you're even on him, so when you engage he already has two pods' worth of healing and escape banked rather than reacting cold (LUSH). **Ana (+3.6 in your favour)**: the received wisdom that Ana hard-counters Tracer is out of date at these numbers: Sleep Dart is 60 m/s with a 0.24+0.75 s cast and her nade is a 30 m/s lob, both of which you dodge by moving unpredictably, and Recall cleanses the nade. Ana punishes *predictable* Tracers, not Tracers. **Sombra (support since 6 Oct 2026)**: Hack is gone, but her Cyberspace (12s, zone lasts 3s) weakens anyone in its 5 m zone, halving your damage and healing; Questron, playing the rework at BlizzCon, put Tracer first among the close-range heroes that "get cooked" by it. Step out of the zone before you shoot (provisional: pre-launch build).

**Supports you actually beat.** **Juno**: dive DPS is one of her hardest matchups on paper; her small hitbox takes the edge off but not enough, and by her own top-500 coach's own admission you remain one of her biggest problems in a game (Aspen, Kajor). **Baptiste**: his Exo Boots jump is a real out, since a vertical hop clears your ground-plane Blink chase, but it only works if he uses it *before* you're already on him; catch him grounded and he has nothing (Karq).

### Synergies

**D.Mon (56.4% combined win rate, current top duo).** The mechanism is her ultimate: a 20 m barrier-piercing slash that applies **+50% damage taken for 5 s**. Inside that window your 230-damage magazine becomes 345: every 225 and 250 HP hero becomes a **pure body-shot one-clip** with room to spare. Her deep dives also pull backline attention forward, which is exactly the "one second after the tank commits" trigger you're waiting for.

**Zenyatta (54.3%).** Discord amplifies your entire magazine, and Zenyatta is the support most likely to be isolated on an off-angle where he can keep the orb on your target. Transcendence also doesn't save anyone from you: 355 exceeds every non-tank pool, so you can delete a Trans'd squishy even though Zenyatta himself is invulnerable.

**Torbjörn (56.1%) and Symmetra (54.5%).** Both are area-denial heroes that punish the enemy flanker for mirroring you: the turret holds the flank you just left, so your dive isn't answered by a symmetric one.



**Anti-synergies on your own team.** A second Dive DPS (Genji) means two people asking the same enemy backline to look away, and neither gets the surprise. A Widowmaker/Hanzo poke core means your team is fighting at 30 m while you can only work at 10: you get zero cover fire and every trade you take is a solo one. Mercy pocketing a poke hitscan is the worst case: no one is watching the flank you keep re-entering from.

### Maps

Mode win rates (Counterwatch, 2 Oct 2026): **Push 53.1%**, Control 51.4%, Flashpoint 51.2%, Escort 49.4%, **Hybrid 49.2%**.

**Best. Runasapi 53.6%, Colosseo 53.4%, New Queen Street 52.8% (all Push).** Push geometry is symmetric, side-lane heavy, with no fixed defensive choke and a barricade that resets the fight forward. Every 1v1 you win in a side lane converts directly into robot progress, and because respawn distances move with the barricade, punishing a stagger is worth more than on any other mode. Take the parallel lane, not the main corridor, and use the barricade itself as the cover you blink behind.



**Worst. King's Row 47.9%, Blizzard World 48.3%, Circuit Royal 48.6%.** The pattern is defender high ground over a narrow attacker choke: on King's Row first point the approach lanes are exactly where Junkrat, Torbjörn and Bastion want you, there is no wide angle that isn't covered, and the attacker walk after death is long enough that one greedy blink costs the whole fight. On these maps play closer to your team, mirror the enemy flanker, and treat yourself as a support-killer of opportunity rather than the primary plan.

**Hybrid (49.2%)** is her lowest current mode. **Escort (49.4%)** can still be difficult for the same structural reason: the payload gives the defence a fixed, healed anchor to cluster around, and Circuit Royal and Junkertown have long sightlines that can give enemy hitscan stronger, more repeatable angles. Control (51.4%) is her best archetype outside Push. Ilios, Lijiang and Nepal are compact, multi-level, and pack-dense. On Ilios Well, note that Recall rewinds *position*: a boop into the pit is survivable if you press it before the kill plane.

### Tricks & tech

- **The 175 gasp.** Your own critical-health audio cue fires at 70 HP, not 25%. When you hear it, you are exactly one Cassidy body shot from dead.
- **Pulse Bomb → Blink on the next frame** cancels the throw recovery. Practise it in a workshop lobby with a timer; it's the difference between a 0.5 s and a 1.0 s exposure.
- **Melee → Recall** cancels melee recovery, and with Kinetic Reload the melee also pays you 12 ammo before the Recall reloads anyway.
- **Recall remembers your view angle.** Line your crosshair up on the spot you'll be rewinding *to* isn't possible: but knowing it snaps back means you should plan the 0.9 s of invulnerability as aiming time, not as panic time.
- **Pulse Bomb on moving targets:** throw into the *safe* strafe direction, not at the model. Kajor's framing from Ryan's pro pulses: work out which way it is safer for the target to move a full second before you throw, and arc the bomb along that line.
- **Recall is loud.** The enemy hears it and the voice line; they now know you have no Recall for 12 s and will push. Budget for that, or bait it deliberately with a fake commit.
- **Enemy reloads are your blink savings account.** Most reloads in the game are 1.5 s: engaging *during* one means you don't spend charges dodging.
- **Blink over traps.** Junkrat's Steel Trap has a 0.75 s arming time and a 1 m radius; a blink that passes over it does not trigger it.
- **Stadium is a different hero.** Sub-role passives don't exist there: no 6.0 m/s, no 125 HP small packs, and Chronal Crux gives her **35% less** health/armor/shields from items and cash. Do not carry Stadium habits into standard play or vice versa.
- **Positioning shorthand from Awkward:** picture the enemy team as a clock face. Standing at 12 (directly in front) is always the worst angle available to you: you take chip damage from things you never saw thrown. Standing at 3/9 (their side) or 6 (behind) means you're already shooting while they're still turning, which is most of the DPS advantage you actually have over a "fair" gunfight.
- **Recall as thinking time, not panic time (Awkward's framing).** The moment you press Recall you already know where you'll rewind to: use the 0.9 s of invulnerability to plan the next blink or target, not to freeze. A Recall that ends in the same bad position you started in wasted the tool's real value.

### Ult usage

Pulse Bomb costs **1375**. Damage into tanks is worth 40% less charge, so a tank-farming Tracer needs roughly 67% more total damage to reach the same bomb. Health-pack overheal from your Flanker passive contributes **nothing**. Your charge comes from magazines into squishies, which is one more reason free trades beat duels: they are also the fastest ult economy in the role.

**The ritual (Spilo).** The moment the bomb is up, bank **two blinks** and stop improvising. Blink → stick → blink off, the same sequence every time, so it survives adrenaline. Target selection: someone who is **not** looking at you. If a target has already turned their attention onto you, you're no longer allowed to bomb them: drop aggro first, come back, and bomb them in the surprise window.

**Then don't leave.** The three to four seconds after detonation are the most chaotic of the fight: the enemy is spending Suzu, lamp, Trans and defensive cooldowns on the corpse you just made. Stick, blink aside, unload. Stick plus one magazine is 585: in Role Queue it kills Doomfist, Junker Queen and Zarya (Ramattra only if the bomb pops before the magazine reaches his armor); Sigma (600) and every bigger tank survive, D.Va's 675 mech on ~100.

**Holding it.** Hold when Kiriko has Suzu up and her target is inside 4 m of her, when D.Va's Matrix is charged, or when Orisa/Doomfist are the only reachable targets. Bait Suzu with a committed dive on a support first: trading a 3 s blink to strip a 14 s cooldown makes the next bomb free. The bomb loses value most when you throw it as a finisher on something already dying (Spilo: it's not a finishing move, it's the free trade you were going to take anyway, upgraded) and when you throw it at range: 15 m/s travel over 10 m is 0.67 s of flight, which is enough for anyone paying attention to walk out.

**Combo ults.** Graviton Surge is still the cleanest: clustered, immobile, and 355 in a 4 m radius. D.Mon's slash (+50% damage taken, 5 s) is the modern one: bomb into the amp window and the splash alone deletes the cluster.

### Learning path

**Drill in this order.**
1. **Blink economy before anything else.** In custom games and then in VOD review, count your blinks at the end of every engagement. Target: ≥1.5 remaining, ≥90% of the time, and zero engagements where you spent a blink purely to *reach* the target.
2. **Trigger discipline.** Workshop a strafing bot at 8–10 m and practise 3-shot bursts with aim resets, then contrast it with full-magazine sprays inside 4 m. You should be able to feel the range at which mashing M1 stops paying.
3. **The pulse ritual.** Two blinks banked, blink → stick → blink off, on a timer, until it's motor memory rather than a decision.

**Three measurable benchmarks.**
- **Pulse attach rate ≥60%**. Kajor cites pro stick rates above that line. Count sticks vs throws over 20 games.
- **Deaths per 10 minutes below 7.3**. Tracer's tracked average on counterwatch.gg (the damage-role average is 7.8). If you're above it you are duelling, not trading.
- **Zero "reach blinks"** in a reviewed game, and at least three engagements that end in a break of line of sight rather than a Recall.

**The plateau.** Almost everyone stalls at the same place: you're getting eliminations but you're bottom of the damage chart, or you're farming damage and nothing dies. Both are the same error: you are reacting to *damage taken* instead of to *attention given*. By the time bullets have hit you, the free trade has already gone negative and the rest of the engagement is spent losing. The fix is to retrain the trigger: disengage when the enemy model turns toward you and their crosshair starts to track, not when your health bar moves. That single substitution is most of the distance between a Gold Tracer and a GM one.

## Vendetta

Flanker sub-role, Dive archetype, melee range band (4.3–6.8 m weapon reach, up to 15 m ability mobility). Hero 45, an Italian gladiatrix and the central antagonist of the Reign of Talon arc, released Season 20 (9 Dec 2025). Current standing: **53.3% win rate, S tier ("Very high" confidence), 67,368 tracked matches** per counterwatch.gg (data as of 2 Oct 2026); pick rate holds around 5% across Bronze–Diamond and drops to 3.6% at Grandmaster+, where her win rate also dips to 51.3%: though counterwatch flags that GM+ sample (116 matches) as low confidence.

She is the game's first dedicated melee-only Damage hero: a "hard light" greatsword duelist built around a three-hit swing cycle that ends in a heavy overhead, a frontal block that eats melee attacks outright, and two mobility abilities that double as burst tools. As a Flanker she is one of only three heroes (with Reaper and Venture-with-Explorer's-Resolve) who actually benefit from the large-health-pack increase (250→300), which matters for her sustain loop since she has no self-heal outside the Siphoning Strike perk.

### Kit — exact numbers

| Component | Value | Notes |
|---|---|---|
| Health pool | 200 HP + 75 Armor = 275 total | Total is 275, the same as at launch: health went 150→175→200 and armor 125→100→75 across 2026 patches (briefly 250 between the 14 and 23 Apr 2026 patches); armor cuts each damage instance by 7 (max 50%) and beams by 30% |
| Base move speed | 5.5 m/s | No Flanker speed bonus (that's Anran/Genji/Tracer only) |
| **Palatine Fang** (weapon) | 45 dmg (swing 1 & 2), 120 dmg (overhead, ability-critical) | 3-swing cycle: swing–swing–overhead. Melee; ignores barriers entirely. No headshot multiplier. The overhead's bonus damage is an "ability critical": only Bruisers (Mauga, Orisa, Roadhog, Zarya) take 25% less ordinary critical damage, and ability criticals bypass that resistance |
| Swing timing | 1st: 0.4s startup + 0.28s recovery. 2nd: 0.2s + 0.3s. Overhead: 0.64s + 0.74s | ~1.63 swings/s average at 0 Onslaught stacks on the current wiki, after the 8 Sept 2026 patch (initial swing delay 0.3→0.15s, horizontal swing 0.25→0.2s, combo link window 0.75→0.9s); the startup/recovery split shown here is older frame data, which gave ~1.18; all non-melee abilities cancel recovery |
| Palatine Fang range | 4.3 m (swings), 6.8 m (overhead, +2.5 m bonus lunge from July 2026 buff) | Side-to-side hitbox on swings 1–2 can be extended by turning mid-swing to cleave multiple targets |
| **Warding Stance** (block) | −75% frontal damage, 106.3° angle, −30% move speed while held | 0.5s cooldown, no cast time, min duration 0.34s |
| Energy | Costs 40% of incoming raw damage (pre-mitigation); regens 9%/s after 0.75s delay; need ≥30% to start blocking (can drop below while already active); caps around 250 damage blocked before empty | Fully **nulls** melee-type attacks (100% reduction) instead of the 75% ranged reduction — critical vs Reinhardt swings, Genji Dragonblade, Junker Queen Carnage, Brig, mirror Vendettas |
| **Projected Edge** | 70 dmg, pierces heroes (not barriers unless only outer radius clips) | Costs 30% energy, cast 0.43+0.45s, projectile speed 37 m/s, only usable while Warding Stance is active (drops block for ~1.1s) |
| **Whirlwind Dash** | 70→35 dmg falloff over 3.5–6.5 m, 6.5 m radius / 4 m height | 10s cooldown, cast 0.1+0.75s, +280% move speed (uncapped, doesn't count toward the global +75% speed cap), pure horizontal, no gravity. Has the **Collide** keyword: clashing with Rocket Punch, Shield Bash, charging B.O.B., Reinhardt Charge, or another Vendetta's dash knocks both down for 1.7s |
| **Soaring Slice** | 50 dmg, 15 m max range, 50 m/s projectile | 7s cooldown (respawns with a 3s CD), cast 0.3+0.1s. Throws the sword and flies to it; primes an automatic Overhead Strike on your next attack before landing — this is her core engage tool. Jump-cancelable for a free extra hop |
| **Sundering Blade** (ult) | Stage 1: 100/50 direct/indirect · Stage 2: 200/100 · Stage 3: 400/200 | 2050 charge. Charges 1 stage/second up to stage 3 (auto-fires at 4s). Cast 0.38s startup; the 8 Sept 2026 patch raised its recovery from 0.2 to 0.5s and stopped fully locking camera pitch during the slash. Range 8/16/24 m by stage, radius 2.1/2.8/3.2 m (2.5 m on direct hit). Pierces barriers and heroes, **Sunders**: ignores damage reduction, destroys overhealth before dealing damage, deals full damage through Zarya/Wrecking Ball bubbles if the bubble pops. −50% move speed on the ground, only 2.5 m/s max if airborne; −60% knockback received while channeling |

### Perks

| Slot | Option A | Option B | Pick rate (owperks.com, community votes, fetched 2 Oct 2026) |
|---|---|---|---|
| Minor (lvl 2) | **Raging Storm** — Whirlwind Dash spins 3 more times for 30 dmg each in a wide area (first hit 0.3s delay, then 0.45s each; hits grant Onslaught stacks) | **Extra Edge** — Projected Edge costs 25% less energy | Raging Storm 64% / Extra Edge 36% |
| Major (lvl 3) | **Relentless** — Onslaught stacks 3 more times (8 total), +5% attack speed / +3% move speed per stack | **Siphoning Strike** — Overhead Strikes gain 40% lifesteal (a clean overhead heals 48 HP; a stage-3 Sundering Blade heals 80 to 160, and the wiki says this healing is not reduced by the global healing-reduction passive) | Siphoning Strike 69% / Relentless 31% |

Decision rule: take **Raging Storm** by default (Spilo rates it slightly above Extra Edge; Kajor's "for most players" Raging Storm pick dates from when it was a major competing with Swift Vengeance, removed 10 Feb 2026): it converts your existing dash into a second damage source and feeds Onslaught, and it's strictly better than Extra Edge unless you're playing a poke-and-chip pattern that leans hard on Projected Edge against a comp you can't safely dash into (e.g., heavy hitscan lineups where you're mostly finishing from range). KarQ dissents: most Vendettas he sees take Extra Edge and poke, because every extra spin is time locked on one axis for the enemy to answer. For the major, **Siphoning Strike is the safer, more-picked option** (69% on owperks) (Kajor's consistency pick, best into tanks you can out-brawl such as D.Va, Hazard and Junker Queen; KarQ sees almost every Vendetta take it): it turns every clean trade into sustain, and Kajor says lifesteal makes sense where you can't proc Onslaught much or can't stay in the fight for long enough to profit from Relentless's extra attack-speed stacks. Take **Relentless** (Kajor's max-potential pick) instead when you're snowballing an extended mid-fight against squishies (dive comps, backline-focused matches) where the fight already lasts long enough to reach 5+ stacks and the extra 15% attack speed / 9% move speed compounds your kill speed: the attack-speed swing is up to ~12% noticeable DPS over a long engagement. Never take Relentless into comps with heavy CC (Ana's Sleep Dart, Cassidy's Flashbang hinder, Mizuki's Binding Chain hinder) where you're dying before stacks matter.

### Damage breakpoints

- **Standard 3-swing cycle**: 45 + 45 + 120 = 210 raw damage per full cycle (~1.9s uninterrupted with 0 Onslaught stacks). This alone kills any 200-HP-or-under target if it lands clean.
- **Soaring Slice engage combo**: 50 (throw) + automatic 120 (primed overhead) = 170 damage. It leaves a 200-HP target at 30 HP and a 250-HP target (Widowmaker, Genji, Ashe) at 80 HP, which takes a swing (45) plus a quick melee (40) to finish.
- **Full burst kill on a 250 HP squishy**: Soaring Slice (170) → swing (45) = 215, then quick melee (40) closes it: four inputs, not three. The exact total time depends on travel distance and the target's response.
- **Whirlwind Dash finisher**: 70 damage at point-blank falloff range is enough to convert almost any low-health pick you've already chipped; use it as the "confirm" rather than the opener since its straight-line path is easy to sidestep if telegraphed early.
- **Sundering Blade stage 3** (400 direct) ignores overhealth and damage reduction: it one-shots essentially any non-tank hero outright and answers Zarya bubbles, Lúcio Sound Barrier, and Ana Nano Boost by dealing full damage regardless of the mitigation they grant. Stage 2 (200) kills no support from full, the lowest support health pool is 225, so it is a finisher, not a pick.
- **Against armor/tank targets**: the Overhead's ability-critical status bypasses Bruisers' 25% ordinary crit resistance, so your overhead is the single highest DPS action you have into a tank, but her total damage-per-cycle (210/1.9s ≈ 110 DPS) is still slow against 400+ HP tank pools, so plan on 2–3 full cycles minimum and expect to be doing this alongside a teammate.
- The global **−30% healing-received** debuff applies to anyone you've hit recently (non-tanks; −15% on tanks): this is what turns a "should-have-survived" trade into a kill when a healer tries to top someone off mid-duel; always assume your last target is under-healed for a few seconds after you disengage and consider re-engaging them first on your next entry.

### Macro playstyle

Vendetta is a **secondary dive threat**, not a primary tank-diver: she wants the enemy team's attention split by a frontline engage (your tank or a Whirlwind-Dash-collide bait) before she commits to the backline. Her ideal role in a team shape is "the finisher who arrives once space is already contested," per counterwatch.gg's composition lean data she's 100% Dive-weighted with an 80% secondary lean into Rush comps: she flexes into brawlier shapes when the team needs an extra frontline threat rather than a pure flank.

First-fight setup: soft-engage rather than commit. Throw a Soaring Slice or Projected Edge from max range to scout a target and build Onslaught before the real engage; if the read is bad (three sightlines on you, a support with Sleep Dart or a hook-tank staring you down), dash out and reset instead of forcing the trade. This is off-angle theory applied to a melee kit: probing forward only forces the enemy to react while your team is already pressuring elsewhere, and the trigger to commit the real dive is the moment that pressure starts, not a timer or a distance you've closed. Vendetta dies in the open faster than she kills, and a Vendetta who trades 1-for-0 every fight is not doing her job even if the box score looks aggressive. Kajor's Rocket review repeatedly shows the same patience-over-commitment lesson: he soft-engages, then leaves when multiple enemies gain sightlines instead of tunneling on a kill.

Target priority is supports first, DPS second, tanks last (the tank passive reduces ultimate charge from damage or healing dealt to tank targets by 40%, so farming tanks is slower for ultimate progression). Because her mobility tools have real cooldowns (Whirlwind Dash 10s, Soaring Slice 7s) and Warding Stance energy takes ~11s to fully regenerate, she cannot indefinitely re-engage: treat every dash as a resource to spend once you're fairly confident of a kill or a forced cooldown, not a scouting tool.

Playing a won fight: keep pressuring the backline when it is safe, rather than automatically disengaging after one pick. Playing a lost fight: disengage the second two teammates are down; a lone Vendetta pushing into a 4v2 disadvantage almost always dies for nothing because her sustain (Warding Stance) is designed to survive single-target pressure, not a full team's crossfire. Respawn discipline: use your free 3-second Soaring Slice cooldown on respawn to immediately regroup toward the frontline rather than walking: don't solo-flank back in on cooldown-less abilities against a team that just won a fight.

Her pick pressures her own team's shape: because her follow-up potential on grouped enemies is so high (Sundering Blade especially), coordinate grouping ultimates such as Graviton Surge or Terra Surge around its timing.

### Micro playstyle

Aim is mostly positional, not tracking. Palatine Fang has generous hitbox width on the first two swings (extend it by rotating mid-swing to catch multiple targets), and the overhead's forward lunge means precise crosshair placement matters less than timing the overhead itself. Soaring Slice and Projected Edge are the only components requiring real leading: Projected Edge travels at 37 m/s, so lead moving targets at range the way you would a slow rocket.

Sequencing: pre-fight, land a few Projected Edge pokes or land a Soaring Slice on a wall/floor near the fight to bank Onslaught stacks before the real engage. Onslaught triggers off any damage source including quick melee and environmental kills, but not deployables (turrets, B.O.B.), so don't waste time farming a Torbjörn turret for stacks; kill it fast instead if it's damaging you. Mid-cycle, cancel recovery frames with any non-melee ability if you need to bail: every ability except quick melee cancels the swing recovery animation, including using Warding Stance to cancel an overhead windup entirely while still getting the airborne leap.

Movement tech: jumping (even a frame before landing) before your third swing always triggers the forward-lunge Overhead regardless of your facing direction: this can save you from falling off ledges and is also your primary gap-closer when Soaring Slice and Whirlwind Dash are both down. Bunny-hopping after a Soaring Slice landing, cancelled with quick melee, retains the primed overhead for one or two extra hops: useful for closing the last few meters onto a backpedaling target without wasting the dash. On elevated ground, you can slash and drop off immediately to dodge Sleep Dart the way Hazard players bait sleep into terrain.

Reload discipline doesn't apply (melee weapon), but energy discipline does: never Projected Edge into a barrier: it doesn't pierce shields and just burns Warding Stance resource you'll need in the actual exchange.

### What to DO

- Soft-engage from max range with Soaring Slice or Projected Edge before committing your dash: the probe only forces a real response once your team is already pressuring the fight, so time the actual commit to that moment, not to how open the flank looks.
- Prioritize supports, especially immobile ones (Ana, Zenyatta): they die to a single Soaring Slice → Overhead combo and can't escape.
- Hold Warding Stance the instant you see multiple sightlines converge on you ("visual aggro") rather than greeding another swing.
- Use the Overhead's ability-critical status deliberately against tanks: against Bruisers it bypasses their 25% ordinary crit resistance.
- Path unpredictably: throw Soaring Slice over walls/high ground so the enemy backline never sees where you're coming from until it's too late to react.
- Disengage the instant a read goes bad: a Vendetta who backs off from three enemies and re-engages a moment later out-produces one who feeds the trade every time.

### What to AVOID

- Don't front-line-brawl squishy tanks expecting fast kills: her DPS-per-cycle is real but not fast enough to solo most tank pools; you need a partner or you're just feeding ult charge (at 40% reduction, badly).
- Don't use Projected Edge on cooldown to "poke" through a barrier: it's blocked by shields and just burns your only defensive resource.
- Don't dash predictably in a straight line into a stacked enemy team. Whirlwind Dash's path is visible and easy to sidestep or punish once telegraphed; popular-but-wrong advice treats the dash as a safe disengage when overextended: it is not, since the "collide" interaction can knock you down into exactly the crowd you were escaping.
- Don't ult in the open without cover or without a grouping effect already active. Sundering Blade's movement penalty and channel time make her the easiest kill in the game to a Sleep Dart or hook mid-cast.
- Don't chase mobile tanks (Wrecking Ball, Doomfist) with your cooldowns: you cannot out-sustain their engagement and you're better used peeling them off your backline reactively.
- Don't take Relentless into a lobby full of hard stuns: you will not live long enough to stack it.

### Matchups

**DPS duels.** You beat **Genji** mechanically. Palatine Fang is melee, so it bypasses Deflect entirely, letting you freely damage him even mid-Dragonblade (Warding Stance also nulls his Dragonblade swings on block). **Widowmaker** is a flank-and-kill target, not a counter: Vendetta tip videos say to come at her from off angles for an easy kill, and only an open straightaway where she keeps distance makes it hard, since your only ranged tool (Projected Edge) drains your only defensive resource. **Cassidy** is your hardest DPS matchup: Flashbang completely voids your ability-reliant momentum, and if he lands it mid-Whirlwind-Dash you're free real estate for his Peacekeeper: bait the Flashbang with Projected Edge pokes before committing. **Pharah** is a permanent headache since she can kite a grounded melee hero indefinitely; your one counter-tech is throwing Soaring Slice into the skybox to trigger the airborne Overhead, whose gravity-slam effect drags her out of the air: high-risk, high-reward, not reliable enough to be your primary plan. Mirror **Vendetta** matchups are a stalemate-breaker: whoever commits Whirlwind Dash first usually loses to the other's Warding Stance punishing the recovery, so bait with Projected Edge and circle rather than dash-in first.

**Tanks.** **Reinhardt** is contested: Ants called him your biggest counter and he wins an all-out 1v1 when you commit at full HP (Filqtwo), but the wiki rates the brawl in your favour, because Warding Stance nulls his melee swings and Fire Strikes outright, and Palatine Fang cleaves straight through his Barrier Field. Counter-charge his Charge with your own Whirlwind Dash for a mutual knockdown when it favors your team's follow-up. **Wrecking Ball** is a poor hero to chase (too mobile, too armored) but you're excellent at peeling him off your backline reactively, and his Piledriver recovery is a free full Palatine Fang combo window. **Roadhog** counters you hardest (+9.6 on counterwatch, and Vendetta players say to ban him): Chain Hook goes straight through Warding Stance and his point-blank burst outpaces your sustain, so avoid isolated duels and only engage him alongside a teammate. **Junker Queen** is not a counter despite her top-5 rating: Warding Stance nulls Carnage, and Kajor says you out-brawl armorless tanks like her. **Torbjörn**, **Pharah**, and **Doomfist** round out your hardest counters overall (Torbjörn's turret and Rivet Gun punish melee approach, armor mitigates your swings; Doomfist trades mobility-for-mobility in your worst possible even-fight scenario given his bigger health pool and team peel).

**Supports that ruin you.** **Ana**'s Sleep Dart and Biotic Grenade (which blocks all healing including Siphoning Strike lifesteal) are the two most dangerous cooldowns in the game against you: but she has zero mobility, so a clean Soaring Slice punishes her hard if you can dodge the sleep first. **Mizuki**'s Binding Chain can hinder you mid-dash and snap your momentum entirely; block the follow-up projectiles with Warding Stance. **Lifeweaver**, by contrast, is among your easiest matchups (top of counterwatch's "easiest matchups" list) since he has no hard CC that beats your engage timing. **Kiriko** shares that stat line but is contested: Joystick says Swift Step and Protection Suzu undo your engage, while Kajor rates movement supports like her as your biggest worry but not a large one; she loses once Swift Step is burned.

### Synergies

**Best tank pairing: D.Mon / Junker Queen / Zarya** (Zarya bubble lets you commit to a bad-looking engage risk-free; Junker Queen's Carnage pulls enemies into your cleave range). **Best damage pairing: Torbjörn**: counterwatch's highest-win-rate duo (59.7%), likely because his turret zones exactly the mid-range space Vendetta can't cover herself, letting her focus pure flank pressure while he holds an angle. **Support pairing: Zenyatta** (56.5% duo win rate). Discord Orb plus your Overhead ability-critical is enormous burst, and his own aggression matches her pace. **Ult combos**: Sundering Blade into or immediately after Zarya's Graviton Surge or Orisa's Terra Surge is close to a guaranteed multi-kill, since the Sunder effect ignores any Sound Barrier or Nano Boost thrown to save the grouped target. **Anti-synergy**: Pharah/Mercy-pocket compositions share little tempo overlap with Vendetta: the wiki says Vendetta and Pharah "operate in completely different spheres of the map."

### Maps

**Best maps** (counterwatch, 2 Oct 2026): Colosseo (54.7% win rate), Nepal (54.7%), Ilios (54.4%), Aatlis (54.3%) and Hollywood (53.9%). **Worst maps**: Numbani (50.8%), Rialto (51.0%) and Watchpoint: Gibraltar (51.2%). The rankings are current counterwatch data, not a proof that map geometry alone causes each result.

Per mode: on **Control** maps (Ilios, Nepal, Antarctic Peninsula) her cleanest value comes from contesting the point's high ground directly, since Sundering Blade fired from above a choke is nearly unavoidable. On **Escort/Hybrid**, she struggles on long open straightaways (first point Route 66, Havana) but excels once the payload enters tighter interior sections (King's Row, Eichenwalde courtyard) where flank routes are short. On **Push**, Colosseo's multi-tier arena layout gives her constant off-angle rooftops to throw Soaring Slice from. On **Flashpoint** (New Junk City, Suravasa, Aatlis. Neon Junction is Hybrid, not Flashpoint), the frequent map-control resets favor her mobility to contest an objective early before the enemy team fully rotates. **Do not treat Clash as standard Competitive or Quick Play**: it was removed from Competitive in Season 15 and Quick Play in Reign of Talon Season 1, but remains playable in other modes. Stadium also has altered Clash maps; it uses role passives instead of sub-roles, and its global healing reduction does not apply.

### Tricks & tech

- The overhead's forward lunge triggers off simply being airborne when the third swing lands: pressing jump right before it guarantees the lunge regardless of movement direction, which can save you from falling off a ledge with zero cooldowns available.
- Warding Stance cancels an overhead windup entirely while still granting the airborne leap component: use this to reposition mid-animation without committing to the actual swing.
- Whirlwind Dash's Collide property can be used offensively: colliding with an enemy Reinhardt Charge, Doomfist Rocket Punch, or a charging B.O.B. knocks both parties down for 1.7s: useful only when your team can capitalize on the stun, since you're equally vulnerable during it.
- Onslaught persists through death timing edge cases: it doesn't reset to 0 on death and Mercy Resurrect restores accrued stacks with remaining duration: rare, but relevant in coordinated Resurrect setups.
- Audio cue: Warding Stance's block sound is distinct and loud enough that opponents learn to bait it out before committing their own cooldown: vary your block timing rather than reflexively holding it on cooldown.
- On Onslaught-stack terrain abuse: firing Projected Edge, using quick melee, or hitting deployables' owners (not the deployable itself) all build stacks: pre-stack before a real engage using safe long-range pokes.

### Ult usage

Charge economy: 2050 charge cost, and remember the 40% ult-charge reduction on tank damage means farming a tank's health bar for Sundering Blade progress is nearly always the wrong choice: build charge off supports and DPS trades instead. Combo it with any grouping ultimate (Graviton Surge, Terra Surge, Earthshatter follow-up) since the Sunder keyword ignores every defensive ultimate an enemy support might throw to save the group (Sound Barrier, Nano Boost, Immortality Field's target still takes the damage even if it can't die from it outright: but a full stage-3 hit still deletes their health bar for the next source). Hold it rather than force a bad angle: a poorly-aimed Sundering Blade (its hitbox is long but thin) whiffs against spread-out targets, so wait for either a forced choke point or an enemy grouping ultimate before committing. It loses value fast if baited out: enemies with high mobility or displacement (Lúcio boop, Brigitte Shield Bash, Mei Wall) can end your channel or block the volume of targets you'd otherwise hit, so consider using Soaring Slice mid-channel to reposition into the air for a better angle rather than channeling from a predictable ground position.

### Learning path

1. **Drill the 3-swing cycle timing and overhead-lunge jump tech** in the practice range until landing overheads on a moving bot feels automatic: this is central to her damage output.
2. **Drill Soaring Slice → automatic Overhead** as a single input pattern against practice bots at varying ranges, then apply it live only against isolated targets.
3. **Benchmarks**: (a) land the Soaring Slice → Overhead combo for a kill in 1 out of every 3 uses against an unaware target; (b) survive 3 separate ganks per match by disengaging via Warding Stance + dash rather than dying; (c) keep your deaths-per-10 under 8 in Competitive (the hero's average sits near 9.7 per counterwatch: beating that average is a sign you've internalized the "back off" discipline).

The common plateau: players get stuck overcommitting on soft-engages, converting every scouting dash into an all-in trade, and end up with high kill participation but a death count that negates it: the fix is entirely about restraint, not mechanics. The second plateau, once restraint is solved, is perk and cooldown-bait literacy: knowing when the enemy support's Sleep Dart or Biotic Grenade is on cooldown before committing separates a good Vendetta from a great one.

## Venture

Flanker sub-role, Dive archetype, close-range brawl/assassination hybrid (effective band 0-16m, real threat inside 10m). Standing: **A-tier, 52.5% win rate**, "Very high" confidence (counterwatch.gg, Season 4 2026 tier list). Venture is a combo-reliant burst hero whose value is inseparable from the *threat* of a one-shot on backline targets: even whiffed engagements are winning trades because of the attention and cooldowns they force.

### Kit — exact numbers

| Ability | Damage | Headshot | Cooldown / cast | Ammo / reload | Range | Notes |
|---|---|---|---|---|---|---|
| **Smart Excavator** (primary) | 35 direct bonus + 40→12 falloff explosion (75 max) | No | 1.67 shots/s, 1.75s reload | 8 ammo | 16m max, 2m explosion radius, 50 m/s projectile | 125 DPS firing, 95.24 DPS w/ reload. No self-damage but causes knockback. Destroyed mid-air by D.Va Defense Matrix, Sigma Kinetic Grasp, Orisa Javelin Spin, Doomfist Power Matrix, Mizuki Kekkai Sanctuary; reflected by Genji Deflect — but the explosion still detonates regardless of reflection. Baptiste Amplification Matrix boosts it only if the projectile itself passes through (splash alone does not get amped). |
| **Clobber** (quick melee, passive replacement) | 30 impact + 40 over time = 70 total | No | 1.2s (buffed from 1.6s, 14 Jul 2026) | — | 3m | ~0.2s active window for the impact hit, then DoT over the rest of a 0.7s duration. Cancellable at any time into Drill Dash, Burrow, or Tectonic Shock. Armor reduction applies only to the initial hit. Does **not** trigger Explorer's Resolve unless you have Covered in Dirt. Not reflected by Deflect. |
| **Drill Dash** | 30 first hit + 60 over 0.4s (90 total); 5 while Burrowed | No | 8s from activation; **90% accelerated** while Burrow is active | Reloads on hit? No — resets via Burrow | 10m unburrowed / 15m burrowed | Pierces barriers. Ignores DM/Kinetic Grasp. Not reflected by Deflect (Genji still gets knocked back). Interruptible by Burrow enter/exit or Tectonic Shock. Armor reduction only on first instance. 0.3s recovery after landing. |
| **Burrow** | 110→75 (max charge, 2-7m falloff), 55→37.5 (min charge, 1-3.5m falloff) | No | 8s from cast **finish** | Fully reloads weapon on entry | 4s duration underground | 0.7s enter / 0.6s emerge cast. +40% move speed underground, -25% while casting in. True invulnerability underground (cannot be targeted by anyone) except a brief exposed window when dropping off ledges. 0.2s grace period after duration ends to still charge the emerge. Lesser cleanse on entry (can't remove Stun/Knockdown/Displace or a hack from EMP). Blocked from passing through Mei Ice Wall, Lifeweaver Tree of Life, Mei Cryo-Freeze. Graviton Surge/Gravitic Flux/Cage Fight can't hit you underground but can prevent activation if you're already caught, and can interrupt you if exposed on a ledge drop. |
| **Tectonic Shock** (ultimate) | 130/wave | No | 1794 cost | 4 charges, 1.11 shots/s | 25m, 23° cone, 2.5m wave height | 0.8s+0.3s cast, 7s duration, 35 m/s wave speed. Uninterruptible by CC or EMP hack. Can still Drill Dash/Burrow during it; **cannot Clobber or fire normal primary** during it. Instantly refills Smart Excavator ammo (usable only once the ult ends). Shockwaves travel along ground, climb/drop up to **1.8m** (a separate, smaller figure than the 2.5m wave height), cannot cross gaps, blocked by barriers. |
| **Explorer's Resolve** (passive) | 25 shield per ability use, 75 for Tectonic Shock | — | 3s duration, decays 30/s after, regens 19/s after 1.1s of no damage | — | — | Capped at 75 total. Granted on ability *start* (e.g. on Burrow entry, not exit). Not blocked by anti-heal. Decay timer pauses while burrowed or ulting. Clobber does not proc it without Covered in Dirt. |
| **Flanker passive** | +50/+50 healthpack bonus | — | — | — | — | Small packs 75→125, large 250→300 — but Venture only gets the **large**-pack bonus while Explorer's Resolve is active; otherwise treat large packs as normal 250. No ult charge from the bonus healing. |

HP pool: 250 flat (no separate armor/shield baseline beyond Explorer's Resolve).

### Perks

- **Minor: Deep Burrow**: Drill Dash while burrowed goes from 15m to 26.25m (+75%, buffed from the original +50%), duration scales 0.9s→1.575s. Turns Burrow-into-Dash into a near-full-screen repositioning tool, not just a poke option.
- **Minor: Excavation Exhilaration**: cooldowns tick 4x (+300%) while Tectonic Shock is active. During the ~7s ult window this can cycle Drill Dash roughly 3-4 times and Burrow at least once, letting you dash/burrow-cancel repeatedly to reposition and chain damage mid-ult.
- **Decision rule (minor)**: take Excavation Exhilaration almost by default (Kajor calls it "so bloody broke"): it makes your ult double as a mobility/disengage tool and synergizes with any playstyle. Take Deep Burrow specifically on long, open maps (New Queen Street, Circuit Royal, Havana; Kajor names Junkertown too) where you need burrow-dash to close huge gaps or escape after a bad read; it's close to dead weight on tight interior maps like Hanaoka-style corridors or King's Row Point B.
- **Major: Smart Extender**: hold to empower Excavator, doubling range 16m→32m for 4s, 12s cooldown starting when the effect *ends*. Triggers Explorer's Resolve and fully reloads on activation. KarQ's community-perk breakdown (owperks.com data) calls Smart Extender the must-pick; Kajor says, "just pick Smart Extender": it turns Venture into a legitimate poke threat outside brawl range and the free reload/shield make it low-risk to use on cooldown.
- **Major: Covered in Dirt**: Clobber hits grant up to 40 shields (6.667 per hit tick), doesn't work through Deflect/Javelin Spin/Warding Stance. The community consensus (KarQ) is this is weaker on paper because Explorer's Resolve is capped at 75 anyway, so 40 extra shield from one Clobber use already covers over half the cap: diminishing returns unless the shield cap itself gets buffed. Take it only when you're deliberately building a brawl/close-quarters Clobber-spam style against low-range enemies (Reaper, Sombra, other melee-adjacent heroes) where you're guaranteed to land Clobber hits repeatedly; otherwise Smart Extender wins on maps with any poke distance at all.

### Damage breakpoints

Core one-shot combo: **shoot (35+splash) → Drill Dash (90) → shoot (35+splash) → Clobber (70)** ≈ up to 310 damage if every component fully connects. Add a Burrow max-charge hit (110) beforehand or interleaved and the ceiling rises to roughly 420: comfortably lethal for anything at 250 HP or under, i.e. every support and every DPS in the roster except the odd shielded outlier.

- 250 HP kill: **land the Drill Dash** and the rest of the combo (shoot-dash-shoot-melee) reliably finishes it; if Drill Dash whiffs, you're relying on two direct shots + explosion + Clobber, which is tighter but still lethal on most 250 HP targets from point-blank.
- 200-225 HP targets die to the same combo with margin to spare even losing a component (e.g., missed melee).
- 175 HP heroes (Tracer, etc.) die to as little as two direct shots (35+splash ≈ 55-75 each) plus Drill Dash (90): you don't need to land every hit, which is why Kajor notes Tracer duels favor Venture even at partial accuracy.
- The global -30% anti-heal on non-tanks (applied by your own damage) means once you tag a target with any hit, healers trying to top them off for the next trade are 30% less effective for the duration: factor this into whether to fully commit to a kill or peel off for the guaranteed heal-reduction value alone.
- Tanks (40% ult-charge tax applies here: don't farm them for ult): shots-to-kill on direct hits (Role Queue HP). D.Va/Reinhardt/Roadhog/Mauga 10, Zarya/Sigma 8, Junker Queen/Doomfist 7. This means brawling a low-HP dive tank (Doomfist, Zarya) is actually efficient DPS; Roadhog is a waste of ammo unless you're finishing.

### Macro playstyle

Venture occupies three frames depending on matchup and map, per Kajor's analysis: **Frontline** (posturing like a poke DPS off short angles, spamming Excavator into a held position), **Fringe** (soft-angle spam similar to how you'd play Sojourn but at half the range), and **Flanker-backline** (deep dive on isolated supports/DPS). A fourth non-engage state exists: **Burrow-as-staging**, where you burrow *past* the enemy team not to fight but to relocate to a strong off-angle behind them, then decide separately whether to engage. Kajor stresses this is underused; most guides only talk about Burrow as engage or disengage.

Engage-tool selection follows a firm rule set (Spilo, Kajor converge here): use **Burrow first** when you are far from the target or facing immobile/ranged comps (soldiers, sojourns, hitscan backlines with no gap-closer): burrow the distance, drill-dash out of it for the reduced-cooldown finisher. Use **Drill Dash first** when you're already close or facing mobile heroes (Sombra, Tracer, Lúcio, Kiriko): burrowing telegraphs and is too slow against blink/wall-ride escapes.

Ants' pro-tournament VOD (coached scrim footage) reinforces the same discipline from a pro-play angle: repeated callouts like "I'm digging" (Burrow) and "one, one, one" (marking a single visible target) show a high-level Venture narrating backline presence to the team in real time: the value is announced, not assumed, so a teammate can fire a follow-up cooldown the instant the target is isolated. The coach's post-fight note in that footage singles out **synchronizing rotations and communicating from the backline** as the standout habit, separate from mechanical execution: Venture's threat is a shared team resource, not a solo play.

First-fight setup: never engage on your own initiative in a vacuum. Time your dive roughly half a second *after* your tank or another diver commits, so their target is looking at the tank/Winston/Doomfist instead of you: this lets you walk in for free rather than eating a sleep/hinder pre-emptively. The same rule governs the frontline/fringe off-angle spam Excavator play: an off-angle only forces the enemy to peel while your team is actively pressuring them, and the trigger to push it is the moment your team's pressure starts, not a distance or a timer. Play won fights by continuing to isolate: Venture's mere presence in the backline splits enemy attention and denies heals even without securing the kill (Venture OTP: "just by existing in their back I'm splitting their team, denying the heals"). Play lost fights by disengaging on cooldown discipline, not on greed. Spilo's stated failure mode is spending every cooldown on one dive and having nothing left to survive the read.

Your pick pulls your team toward committing when you commit: because Venture's value is entirely about forcing cooldowns and creating a numbers advantage elsewhere, your team should punish the moment you draw attention rather than waiting for you to solo the kill.

### Micro playstyle

Aiming is projectile-lead, not hitscan-track: Excavator travels at 50 m/s over a 16m max range, so at range you are leading movement, but inside the 5-10m brawl window (where you actually live) it is near-instant and functionally a spam weapon: hold an angle and hose. The core execution skill is the **Deep Dash cycle** (Spilo): Burrow → immediately Drill Dash out of it (this is what grants the 90% cooldown acceleration) → hold to fully recharge Burrow's charge window → Drill Dash out again. Timed correctly this lets you thread in, deal damage, and disengage using only the natural cooldown windows: it is Venture's signature movement tech and the first thing to drill in the practice range.

Sequencing rule for the kill combo: shoot → Drill Dash → shoot → Clobber, cancelling Clobber into whichever escape (Dash/Burrow) is available. Land within 5-10m so the Dash actually connects: beyond that the timing gets unforgiving and the shot travel time misses. Drill someone into a wall or corner whenever possible; it guarantees the follow-up hits land since they can't scatter off-axis. You can also drill enemies out of line-of-sight from their own team, or knock them off ledges (`Pitfall` achievement exists for exactly this).

Animation-cancel notes: you do not have to hold Burrow's emerge for full charge if you need to buy time for a cooldown or a teammate's engage: a partial charge still deals reduced but real damage and gets you out faster. Jump right at the very end of a grounded Drill Dash to retain extra momentum and travel slightly farther (wiki-verified tech). Reload discipline matters because Excavator only has 8 shots at 1.67/s: firing to empty mid-engage before you have committed to Burrow (which auto-refills) leaves you defenseless for the 1.75s manual reload.

### What to DO

- Peek in half a second after your tank or another diver engages so attention is on them, not you: your off-angle or dive only forces a response once your team is already pressuring the fight, not on a fixed distance or how open it looks.
- Hold off-angles at 16m or less and treat the enclosed rooms/corners on a map as your actual "sightlines," not open lanes. Kajor's central framing is play like a Junkrat/Reaper, not a Soldier/Sojourn.
- Always have a named disengage tool loaded before you commit: entering on Dash means Burrow is your exit, entering on Burrow means Dash is your exit.
- Drill Dash opponents into walls/corners to guarantee your follow-up combo connects.
- Use Burrow-as-staging to relocate to safe off-angles behind the enemy line without immediately fighting.
- Track enemy CC cooldowns (Ana sleep, Cassidy hinder, Orisa javelin) before committing Burrow near them; hold it until those are spent.

### What to AVOID

- Don't drill-dash into Cassidy/Ana/Orisa without cover: their CC cancels Burrow outright and denies your escape, and you can't land the one-shot combo on Cassidy in the first place because of his own mobility/combat magnetism counters.
- Don't spend every cooldown on a single dive attempt; Spilo's stated plateau is exactly this: greedy all-in engages that leave you with nothing to survive the read and no threat for the rest of the fight.
- Don't try to chase or duel Pharah/Echo: you cannot reach them consistently; ignore them and go after isolated, reachable targets instead.
- Don't walk Excavator range like Soldier: 76 or Sojourn in open lanes: the projectile travel time and 16m cap punish that positioning hard.
- Don't take Covered in Dirt by default; Explorer's Resolve's 75 cap makes it redundant against Smart Extender in most compositions.
- Don't farm the enemy tank for ult charge: the 40% tank reduction makes it the slowest possible charge path; prioritize supports and squishy DPS instead.

### Matchups

**DPS you beat**: Tracer, especially in narrow/enclosed maps: a single direct shot is roughly half her HP, splash damage denies her cover options, and Drill Dash disrupts her blink-melee combo (Kajor's Specs-vs-WhoAreYou breakdown: forced recalls, denied recoil resets). Reaper and other short-range/no-escape DPS lose the spam war because they can't force your cooldowns from range. **DPS you lose to**: Pharah and Echo: unreachable flight, they poke you down from angles you cannot punish; Ashe at genuine long range, where Kajor says her range can make your life hell because Dynamite and dinks land before you arrive (Widowmaker is not a real concern: Spilo's 2026 coaching says a Venture doesn't "care that much about Widow", and Kajor says her lower HP makes her easy to chase once Grappling Hook is spent); ranged hitscan generally beat you if you're forced to approach across open ground without cover.

**Tanks**: Doomfist, Zarya and Junker Queen die fast to direct combos (7-8 shots) and reward aggressive brawling: force their cooldowns first (Doomfist's punch, Zarya's bubbles) then punish. **Sigma** is not a brawl target: Kajor calls him a pretty underrated hero into Venture, since he out-ranges you, Kinetic Grasp deletes the Excavator projectile and Accretion knocks you out of Burrow, so avoid him. Mauga synergizes offensively when he's your own tank (see Synergies) but as an enemy tank his sustained damage output punishes your lack of range. Roadhog, Reinhardt, D.Va, Mauga are inefficient kills (10 shots): don't waste your combo on them when squishies are available. Roadhog's Trash Compactor (10s, lasts 2s) also absorbs Excavator shots fired into his front. Hard counters: **D.Va** above all, whom Specs bans every game (via Kajor) and Spilo's 2026 coaching calls a Venture player's main concern, because Boosters fly her onto you mid-combo; then, by CC-cancel, Orisa (Javelin Spin also eats your projectile), Doomfist (Power Matrix eats your projectile and his punch interrupts Burrow), Roadhog (hook denies you outright).

**Supports who ruin you**: Ana (sleep cancels Burrow and sets up a follow-up kill on you), Kiriko (cleanse + mobility to escape your combo and counter-engage), Zenyatta (Discord amplifies the burst damage you take while committed), Sombra (support since 6 Oct 2026: Cyberspace (12s, zone lasts 3s) halves your damage and healing inside its 5 m zone, and Questron named Venture among the close-range heroes that "get cooked" by it; provisional: pre-launch build). Baptiste is not one: Kajor calls him "a really nice support for Venture" (big hitbox, no escape, no CC), so boop him out of his lamp with Drill Dash.

### Synergies

- **Mauga**: stack your Burrow emerge damage with his Cage Fight/Stomp windows: landing on top of him during Cardiac Overdrive gives you free sustain while he traps targets in place for your combo. This Mauga-Venture-Lúcio comp has seen professional play specifically for this reason (Kajor).
- **Doomfist / Winston / other divers**: they draw first attention in the engage, letting you walk in a half-second later uncontested for the actual kill (see Macro).
- **Lúcio**: speed boost extends your Deep Dash cycle's effective range and lets you catch up to backline targets you couldn't otherwise reach on foot.
- **Anti-synergy**: heavy-shield/poke comps built around you (double sniper, static Symmetra) waste your dive pressure since you have nothing to punish from range and no one else applying simultaneous pressure to split attention.

### Maps

Best: enclosed, corridor-heavy maps that reward off-angle spam and short Drill Dash lines. Junkertown, Eichenwalde's castle interior, Blizzard World (Kajor cites third-point attack and first-point defense specifically for burrow-to-highground setups), Midtown first point (borrow straight to high ground behind the point for a safe off-angle). Worst: long sightline maps with big open flanks and minimal cover. New Queen Street, Circuit Royal, Havana, where hitscan/sniper comps can punish your approach before you're in Excavator range; on these maps lean on Deep Burrow (perk) just to cross the distance safely.

Per-mode notes: on **Escort/Hybrid** payload maps, use the payload itself as cover to deny enemy sightlines while forcing cooldowns (Venture OTP explicitly plays this way on attack). On **Control** points with verticality (Ilios, Antarctic Peninsula), Burrow-as-staging to elevated off-angles works especially well since spawn-to-point routes are short and repeatable. On **Push**, your dive pressure on the enemy's forward player is high-value because losing map control there stalls their barricade progress. On **Flashpoint** maps (New Junk City, Suravasa, Aatlis), the wide-open central plazas are some of your worst real estate: stick to the tighter side routes and buildings between capture points.

### Tricks & tech

- Jump at the exact end of a grounded Drill Dash to carry extra momentum farther (wiki-confirmed).
- Fastest respawn-to-frontline rotation: Burrow → Drill Dash → exit Burrow → Drill Dash again, chaining the accelerated cooldown the whole way.
- Emerge damage destroys mines/traps in your landing radius without hurting you: safe way to clear Junkrat traps or similar.
- You retain a Zenyatta Orb of Harmony while burrowed until you break line of sight, but Orb of Discord and Mercy's beam drop off shortly after you go underground: useful info for baiting healer resource allocation.
- Underground, you can pick up health packs and contest (not capture) objectives, useful for overtime stalls.
- A burrowed Lifeweaver player standing on Petal Platform can force-cancel your emerge-charge if they cancel the platform under you: rare but real counter-tech to know about.
- Drilling an enemy off a ledge to their death is a dedicated achievement (Pitfall) and a legitimate kill condition on maps with environmental hazards.
- **Crouch-drill combo (Ants).** Crouching and angling Drill Dash upward performs a spinning variant that covers more vertical distance than a flat dash: useful for reaching ledges a standard dash cannot, the melee-adjacent equivalent of Doomfist's Seismic Slam-into-Punch height tech.
- **Double-charge Burrow distance (Ants).** From Burrow, hold jump through the emerge, then immediately spend the second Burrow charge: chaining the two nets meaningfully more horizontal distance than using either charge alone, useful for crossing a full lane of open ground no single Burrow reaches.
- **Burrow "slide spots" (Ants).** Certain terrain seams let you burrow into a slide rather than a stop, carrying momentum out of the ground: spend the charge in the last second underground so you emerge already sprinting with your gun ready, rather than emerging stationary and exposed.

### Ult usage

Tectonic Shock costs 1794 charge and, per the global tank rule, damage to tanks generates 40% less of it: prioritize hitting squishies to charge faster. Because Excavation Exhilaration quadruples cooldown regen during the ult's 7s window, you can weave 3-4 Drill Dashes and at least one Burrow cycle into a single ult use, turning it into a mobile area-denial tool rather than a static "hold click" ability: this is the highest-value use case, not just the raw 130-per-wave shockwave damage. Combo it after your team's frontline commits (Graviton Surge, Cage Fight, or similar grouping ults) to punish a clustered enemy team with repeated waves; the vertical knock-up disrupts their positioning further. Hold it if the enemy has an obvious answer in-hand (Kiriko's Protection Suzu, a fresh Immortality Field) since the ult is interruptible by nothing but can simply be healed/denied through. It loses value fast if used reactively without a follow-up dive: the shockwave alone rarely secures kills on full-HP targets without your team collapsing behind it.

### Learning path

Drill first: the Deep Dash cycle (Burrow → Dash immediately → hold-charge → Dash out) until it's reflexive: this is the foundation of both engage and disengage. Second: land the shoot-Dash-shoot-Clobber combo consistently against a bot or in customs at 5-10m, since range miscalculation is the single most common reason the one-shot fails. Third: practice Burrow-as-staging on 2-3 specific maps to build off-angle positioning without immediately fighting.

Three measurable benchmarks: (1) land the full 4-part kill combo on a moving target without missing the Drill Dash at least 7/10 attempts; (2) survive Deep Dash engagements against a CC hero (Cassidy/Ana bot) by recognizing when to abort before committing Burrow; (3) track and note enemy CC cooldowns in a full match without dying to a Burrow-cancel more than once.

Common plateau: all-in greed. Players stuck in low-Diamond/Masters typically spend every cooldown on a single kill attempt and have nothing left when the read is wrong: the fix is internalizing that the *threat* of the dive, not the kill itself, is the primary source of value (Spilo's central thesis), and that disciplined disengagement wins more games than aggression.

## Widowmaker

**Sharpshooter · Poke · 20–60 m (dead below 10 m) · 47.7% win rate, 7% pick rate across all heroes: D-tier DPS alongside Cassidy** (counterwatch.gg Season 4 tier list, all ranks, updated 2 Oct 2026; K/10 13.6, D/10 7.1, A/10 2.9, "very high" confidence).

She is the only hero in the game whose damage output is a step function. Every other DPS converts partial accuracy into partial value; Widowmaker converts a miss into zero and a hit into a deleted teammate. That single property explains both the D-tier average and the fact that a Top-500 Widowmaker one-trick is one of the hardest things in Overwatch to play against.

### Kit — exact numbers

| | Numbers | Non-obvious rules |
|---|---|---|
| **Sharpshooter passive** | Crits refund **0.75% of damage dealt** as movement-ability cooldown. Widow: hipfire crit **0.21 s**, scoped crit **2.25 s** | Body shots refund **nothing**. Only Grappling Hook is affected (it is her only movement ability) |
| **Widow's Kiss — hipfire** | 14 dmg, falloff 20→40 m (down to 4.2), **×2 crit**, 10 shots/s = 140 DPS (98 w/ reload), 35 ammo, 1.5 s reload, 0.04 m projectile radius (0.07 before 6 Oct 2026), 3° max spread reached after 11 shots | Hitscan. Blocked by barriers; reflected by Deflect; **not** absorbed by Defense Matrix or Kinetic Grasp (those only eat projectiles) |
| **Widow's Kiss — ADS** | 12→120 body / 30→300 crit (**×2.5**), falloff **50→70 m** to 50%, **0.9 s** charge, **0.32 s** zoom in and out, 0.5 s recovery, **5 ammo/shot** (7 scoped shots per mag), −65% move speed while scoped (≈1.93 m/s from a 5.5 m/s base) | Damage = **12 + 1.08 × power%**, perfectly linear. No spread, no projectile radius. Jumping or using any ability interrupts ADS **and** the charge — but you can re-enter ADS immediately, including mid-air |
| **Grappling Hook** | 20 m range, 20 m/s travel, **10 s** cooldown | If the hook hits nothing solid it returns and **does not go on cooldown** — probing is free. Jump-cancellable mid-pull, retaining momentum. Attaches to Lifeweaver's Petal Platform and Tree of Life. Routes around breakables, or smashes them. Silenced by Hinder; ends early on Displace/EMP hack/Hinder/Sleep/Stun |
| **Venom Mine** | 15 s CD, 0 + **0.9 s** cast, 20 m/s arcing projectile (0.2 m radius), **1.4 s** arming, 3 m trigger / 4 m blast, **25 dps for 5 s = 125 total**, 1 HP | Armour-piercing (hits armour as if it were health). No headshots. Cleansable (Suzu). Reveals whoever triggers it through walls. **Removed instantly by a health pack.** Won't stick to players, barriers or deployables. Interrupting the 0.9 s cast refunds the cooldown. Eaten by Defense Matrix / Kinetic Grasp / Javelin Spin / Power Matrix / Kekkai Sanctuary; Deflect reflects it, but a reflected mine is inert and deals no damage |
| **Infra-Sight (ult)** | **1400** cost, 0.64 s cast, **15 s**, global radius | Wallhack + enemy health bars **for the whole team**. Classed as a *transformation*: EMP hack, Sleep, Stun and Displace **do not** end it. Only your death or the timer stops it |

**The passive is the biggest thing that happened to her in 2026, and it is not obvious why.** Until Reign of Talon Season 1 she had a *major perk*, Escape Plan, that shaved up to 4 s off Grappling Hook per scoped hit. That perk was deleted: and the Sharpshooter sub-role handed her 2.25 s per scoped **critical** for free, in every game, with no perk slot spent. The arithmetic: 0.0075 × 300 = 2.25 s, i.e. **22.5% of her only escape tool refunded per headshot**. Two heads in a fight is 4.5 s: a grapple every ~5.5 s instead of every 10. Four heads and you have literally refunded the whole cooldown.

The behavioural consequence is what matters. Her survival tool is now *funded by her kill condition*. A Widowmaker who is hitting heads can grapple off an angle, re-peek a different one, and still have the hook up when the Winston jumps. A Widowmaker who is body-shotting gets **zero** cooldown back and is playing the 2024 hero on a 10 s timer. Grapple discipline and aim stop being independent skills. With Widowmaker's Bite the refund on a 125% headshot rises to 0.0075 × 375 = 2.81 s (derived from the stated 0.75% rule; the in-game figure is unlisted on the wiki). Hipfire is almost irrelevant here: 0.21 s per SMG crit means a heroic eight-headshot close-range clip buys you 1.7 s.

### Perks

**Minor: Scoped Efficiency** (77% pick rate, owperks.com, statistics calculated 2 Apr 2026): scoped shots cost **3 ammo instead of 5**, so 11 scoped shots per magazine instead of 7. Reload is 1.5 s of total helplessness; this perk removes roughly one reload every two fights.

**Minor: Sniper's Instinct** (23%): scoped shots charge **100% faster for 2 s after Grappling Hook**: full charge in 0.45 s instead of 0.9, and 125% in 0.5625 s instead of 1.125.

The decision rule: **Sniper's Instinct lasts 2 s after Grappling Hook.** Its short window makes it a grapple-shot perk rather than an escape perk. Sniper's Instinct is only worth a slot if you grapple *short* (5–8 m, ~0.3 s) to snap onto an off-angle and fire. If your grapple usage is long escape hooks, take Scoped Efficiency. On maps where you repeat the same vertical hop onto a perch, Junkertown, Circuit Royal, New Queen Street, Instinct is the pick. Kajor is stricter: Scoped Efficiency by default, Sniper's Instinct only in a Widowmaker mirror on Circuit Royal.

**Major: Widowmaker's Bite** (91%): scoped shots charge to **125%**, dealing **150 body / 375 crit**, charge time 0.9 → 1.125 s, and **fully-charged shots pierce enemies**.

**Major: Seeker Mine** (9%): Venom Mine fires poison darts at enemies within **10 m** and survives its trigger, re-arming over **8.2 s**. Damage drops to 10/s for 75 total, one dart per enemy in radius, cannot target through barriers, poisoned targets are revealed.

Take Widowmaker's Bite by default (KarQ: "everyone just takes Widow's Bite"; Spilo calls Seeker Mine "really bad") and understand *why* 91% is correct rather than herd behaviour: 375 crosses three breakpoints that 300 cannot. It one-shots Bastion (350 HP incl. 100 armour) at ≥121% charge; it takes almost every tank from a three-shot to a two-shot; and the pierce turns a Reinhardt-shield-hugging cluster into a two-for-one. Seeker Mine is a real pick in exactly one situation: a Sombra/Tracer/Genji comp on a map with one reachable approach to your nest, where a permanently-armed 10 m alarm that keeps re-revealing the flanker is worth more than a damage breakpoint you can't use because you keep dying. That's roughly the 9%, and it matches Kajor's view that Seeker Mine has a use when you sit in one spot.

Note the meta-problem: perk progress comes from damage, reduced 40% off tanks. A Widowmaker who is missing reaches level 3 late, which means the hero's best perk arrives last for the players who most need it.

### Damage breakpoints

Charge is linear: **power% = t / 0.009**, damage = 12 + 1.08 × power. Minimum charge for a one-shot headshot inside 50 m:

| Target HP | Power | Charge time | Who |
|---|---|---|---|
| 175 | 54% | 0.486 s | Tracer |
| 200 | 63% | 0.567 s | — |
| 225 | 73% | **0.657 s** | Widow, Sojourn, Pharah, Sombra, Freja, Echo, Mercy, Kiriko, Lúcio, Moira, Juno, Wuyang, Jetpack Cat |
| 250 | 82% | **0.738 s** | Ashe, Cassidy, Genji, Hanzo, Soldier, Venture, Anran, Emre, Shion, Sierra, Junkrat, Ana, Bap, Illari, Mizuki, Lifeweaver, Zenyatta |
| 275 | 91% | 0.819 s | Reaper, Symmetra, Vendetta |
| 300 | 100% | 0.9 s | Mei, Torbjörn |
| 350 | ~121% | 1.09 s | Bastion — **Widow's Bite only**, and only in the last 0.035 s of the charge |

**Stop fully charging.** The 250 HP tier, which is most of the DPS and support roster, dies at 0.738 s. Firing at 82% instead of 100% saves 0.162 s per shot, an 18% faster peek-shoot-unpeek cycle and 18% less time at 1.93 m/s in the open. Against 225 HP targets you only need 0.657 s. Charging past the breakpoint is a pure gift to the enemy.

**Body shots and the anti-heal.** 120 (150 with Bite) puts the global −30% healing-received passive on any non-tank you clip. Two body shots kill 225. Two body shots on a 250 HP hero deal 240 and **leave them alive on 10 HP**: the single most common way a Widowmaker loses a won trade. With Widowmaker's Bite, 2 × 150 = 300 kills every squishy up to 300 HP, except Torbjörn, who survives two Bite body shots on exactly 7 HP because his 75 armour eats 7 off the first instance. One body shot puts Tracer on 55 (25 with Bite), which forces Recall every time.

**Tanks** (5v5 role-queue HP, armour's flat −7 applied once per damage instance):

| Tank | Total | 300 crits | 375 crits |
|---|---|---|---|
| Roadhog | 750 | 4 | **3** (Bruiser: −25% crit damage, so 281 per Bite headshot) |
| D.Va | 675 | 3 | 2 (325 armor: the first Bite headshot leaves her mech on 307) |
| Wrecking Ball | 725 | 3 | 2 |
| Reinhardt / D.Mon | 700 | 3 | 2 |
| Mauga | 700 | 4 | 3 (Bruiser) |
| Winston | 625 | 3 | 2 |
| Hazard / Domina | 650 | 3 | 2 |
| Sigma | 600 | 2 | 2 |
| Orisa | 600 | 3 | 3 (Bruiser) |
| Zarya | 550 | 3 | 2 (Bruiser) |
| Ramattra / Doomfist / Junker Queen | 525 | 2 | 2 |

Two shots into a tank is 1.5 s of exposure for ~750 damage that their support undoes in three seconds: and it yields **40% less ult charge and perk progress** than the same damage into a squishy. Shoot tanks to break a Zarya bubble cycle, to finish a focused tank, or when there is genuinely nothing else in your lane. Never as a plan.

**Ult economy.** 1400 charge, accrued from damage actually dealt: overkill is discarded. A 300-damage headshot on a 225 HP Mercy credits ~225, not 300, which means the cleanest one-shots are the *least* ult-efficient shots you take. Chip body shots into full-HP targets and mine damage charge Infra-Sight faster per point of value than perfect executions do. Tank damage needs ~2333 raw to produce 1400 of charge.

### Macro playstyle

You are not a flanker with a sniper rifle. You are the reason the enemy team cannot use half the map, and that zoning exists whether or not you are shooting. Kajor's framing is the right one: the hard part of Widowmaker is *timing*, not aim: which angle, and how late you peek it.

**Formation.** Sit one layer behind your supports with a wide line of sight and a piece of cover you can be behind within 0.32 s (the unscope time). Kajor's four positional tests, in order: (1) cover within one step; (2) a **wide** sightline, not a clever narrow one: "you could find this crazy little sightline, but if nobody walks through it, what does it matter"; (3) distance from flank entrances so you have reaction time; (4) a rotation out that doesn't cross the enemy's lane.

Like any off-angle, that perch only forces the enemy to answer while your own team is pressuring them somewhere else: a sightline held with no pressure behind it just tells the enemy where to send one flanker. The moment your team starts shooting is the trigger to actually take the aggressive version of the angle, not a fixed distance or a quiet map. Denying the enemy that half of the map for even a few seconds is a Positional advantage that shows up as space your team can walk into, whether or not you land a shot.

**First fight.** Take your angle *before* the enemy commits, take one shot, then leave. Your tracer is a permanent laser pointer back to your face; the first shot of a map burns the position. Pre-place Venom Mine on the flank route on the way in, not after you've been jumped.

**Angle discipline.** Never peek the same angle twice against a hero who can punish it, and understand the corner asymmetry Kajor lifts from CS/Siege: **the player nearer the corner chooses when the duel starts; the player further from the corner wins the duel.** Standing flush against your corner means the enemy Widowmaker only has to park one crosshair and wait. Play 5–10 m back from the corner so the number of angles she must cover multiplies: or use the near-corner position for what it is actually good at: declining the duel entirely and rotating.

**Against dive vs poke.** Versus low-mobility poke comps, greedy flanks are free: nobody can mark you, so take the aggressive back high ground (Kajor's Rialto first-point coast-side route). Versus dive, collapse: stay inside your supports' line of sight, take soft pressure on whoever peeks including the tank, and grapple to your team the moment you're engaged. "Should I play closer or further from my team?" is the wrong question (Spilo): the right one is *anticipate the engage* and pre-empt it with mine placement and a position swap that makes their setup awkward.

**Uptime vs downtime** is the real macro skill and where most Widows lose. Spilo's diagnosis of a Masters Widowmaker applies to almost everyone: you get a pick, then you sprint backwards and contribute nothing for the next fifteen seconds, turning your team's 5v4 into a 4v4. Position adjustment is *fluid throughout the fight*, not a decision made once at the start. When your team is up a body, walk forward into a position that can actually finish the fight: as long as your grapple is up, a Winston reaching you from that far is a win for you even if you die, because his team cannot follow.

**Won vs lost fights.** Won: push your angle forward to deny the retreat, because a staggered enemy respawn is worth more than a safe fourth kill. Lost: do not trade. Widowmaker's respawn walk is a grapple-less crawl; dying with the fight already lost costs you the *next* fight's angle, which is the one you would have won. Leave early, reset to a different nest, and let them wonder where you went.

### Micro playstyle

**Aim.** Widowmaker is a crosshair-placement hero pretending to be a flick hero. Luna Webcore (multiple-time Top 500 one-trick) is blunt about it: keep the crosshair at head height along the lane and let people walk into it; the montage flicks are survivorship bias. TheRealKenzo's taxonomy is the useful one: **tracking** when the target doesn't know you're there (line up, but fire early, because they will move); **flicking** at close-to-mid range and against erratic movement, from the same side every time so the muscle memory is one direction; **predictive** aim into a strafe lane against spammers and straight-line runners; **drag-scoping**: staying scoped and sweeping target to target: only when nobody is focusing you.

**Quickscoping.** The white scope outline appears a few frames *before* the zoom completes; fire a few frames after it appears. This minimises your time at 1.93 m/s and the FOV tunnel. It is mandatory at mid range and against anything that can shoot back.

**Sequencing with timings.**
- *Standard peek*: pre-aim head height behind cover → ADS (0.32 s) → charge to the target's breakpoint (0.657–0.738 s) → fire → unscope (0.32 s) → cover. Roughly 1.3 s of exposure. Miss it and you are committed to a 0.5 s recovery before the next shot.
- *Grapple-shot*: grapple → jump-cancel at the apex → re-ADS mid-air. Charging restarts instantly in the air. Your body is moving on a curve while your crosshair is static; the enemy has to track upward while you have already pre-aimed where she is. This is the single best way to win a mirror duel on a map with few angles.
- *Instinct combo*: short grapple (≤8 m) → 100% charge in 0.45 s inside the remaining window.
- *Close-range panic*: Venom Mine at their feet (125 armour-piercing damage) → switch to hipfire. 140 DPS beats a 300-damage lottery ticket. Kajor is explicit that GM and pro Widows *can* hit the close headshot and choose not to: the expected value of a guaranteed trade beats the variance of the flick when you die to the follow-up either way.

**Cover and crouch.** Crouch on the *draw* of an enemy sniper's shot and then stop. Luna's warning is right and counterintuitive: habitual crouching lowers your head into a smaller, more predictable arc and makes you easier to hit, not harder. It works exactly once, as a reaction.

**Reload discipline.** Reload after *every* successful pick while behind cover, never mid-peek. 1.5 s at 1.93 m/s with no weapon is how Widows die to flankers they already heard.

**Settings that are mechanics.** *Grappling Hook sensitivity* (default 100%) narrows the max view angle for target acquisition as you lower it: set it to ~40–60% to stop the hook snapping to a ledge you weren't aiming at. *Relative aim sensitivity while zoomed* defaults to 30%; the widely-parroted 37.89 "1:1" value is contested because the scope zoom isn't exactly 2× at 103 FOV on 16:9 (see the r/Competitiveoverwatch thread in Sources): measure your own cm/360 rather than copying a number. *Toggle zoom off* is required for quickscoping.

### What to DO

- Take the aggressive version of your angle when your team is already pressuring the fight, not on a fixed distance or a quiet-looking map: that pressure is what forces the enemy to answer you instead of sending one flanker to punish an empty perch.
- Fire at the target's breakpoint charge, not at 100%.
- Place Venom Mine **before** the fight, on the flank route, and treat the HUD trigger as a command to grapple, not a prompt to duel.
- Recount your grapple: 2.25 s back per scoped head means a headshot is also a repositioning budget. Spend it moving, not hoarding.
- Kill the enemy Widowmaker first, always, then Mercy/Zenyatta/Ana, then Pharah/Echo in the air, then everything else. Tanks last.
- Move after every pick. Two kills from one window is greedy; three is a death.
- Call flanker positions. You have the best map view on your team and 3.0 assists per 10 minutes says most Widows never use it.
- Pre-aim the corner during Infra-Sight rather than hunting silhouettes.
- Shoot Rip-Tire, Torbjörn's turret (two shots), Illari's pylon, and Echo's Duplicate (capped at 300 HP, so always one-shottable: it cancels her ult outright).
- One-shot D.Va during the re-mech animation; she is stationary.

### What to AVOID

- **Full-charging everything.** The most common mechanical leak in the hero.
- **Body-shotting a 250 HP hero twice and walking away.** 240 ≠ 250.
- **The "hold the perfect sightline" plan.** A sightline nobody walks through is worth zero. Width beats cleverness.
- **Hugging your corner in a mirror duel.** It hands the enemy Widowmaker a single crosshair placement.
- **Grappling for nothing.** Spilo: "please do not use your grapple for nothing: in fact your silence [position] was worse than if you'd just sat on the floor."
- **Throwing Venom Mine into the enemy team.** It is a tripwire, not a grenade.
- **Popping Infra-Sight and then walking to your angle.** Half the duration is gone before you can use it. Pop it *as you peek*.
- **Shooting into Power Block, Nemesis Form, or a lit Amplification Matrix.** The first two feed a punch; the third kills you.
- **The "aggressive Widowmaker" meme taken past its source.** Kenzo's aggressive/defensive split is real, but flanking is a licence to be in a *different* safe position, not to be in the enemy backline at 10 m.
- **Refusing to swap.** Widowmaker is the most map- and comp-dependent hero in the game. Twenty minutes of zero-impact sniping loses games that a Cassidy pick wins.

### Matchups

**DPS you beat.** Ashe: you out-range her (her falloff starts at 30 m, yours at 50) and she cannot one-shot 225; a well-coached Ashe won't out-duel this straight up. Kajor's Ashe guide teaches denying you your favoured long sightline instead, drawing you into shorter ranges where the falloff gap narrows, or using high ground to force your grapple and punish the repositioning window rather than trading head-on. Pharah and Echo: slow, predictable flight paths and 225 HP; two body shots or one 73% head. Symmetra, Torbjörn, Junkrat, Mei at range: big hitboxes, short effective range, and you delete their deployables; treat a turret-bomb Symmetra as the exception, since her own community explicitly builds around "turret bombs are your best friend against Widowmaker": a thrown, exploding turret is a real ranged threat that breaks the "big hitbox, no answer" assumption, so don't get complacent if she's lobbing turrets at your perch instead of walking up (Nerdbrain). Soldier: 76: out-ranged, though Helix and Sprint make him a real threat if he closes. Bastion: only with Widowmaker's Bite, and remember his crit spot in Assault Configuration is on his **back**; don't assume you're safe at range either way, since his hitscan Recon configuration has effectively no falloff and is explicitly played to snipe stationary targets "across the map" the same way you would (Xryoto): an alert Bastion in Recon can trade with you rather than just being a Bite-breakpoint kill. Counterwatch's duel data agrees: Widowmaker punishes Ashe, Symmetra and Pharah hardest.

**DPS you lose to.** Genji: Deflect turns your own 300 into your obituary once he is on you, though Kajor says he is not a reliable counter because Swift Strike lacks the mobility to close the gap on long maps; the counterplay is to scope his head and **not shoot**, which baits Deflect nearly every time, after which he is free. Tracer: a body shot forces Recall, but if she reaches you she one-clips you. Vendetta (+7.2) and Venture (+6.9) both win the duel by closing to a range where your rifle is a liability. The mirror is the most important matchup on the board: whoever peeks with an advantage stacked, high ground, Infra-Sight, a distracted opponent, a grapple-shot trajectory, wins, and it is rarely raw aim.

**Tanks.** Winston (+16.6), Wrecking Ball (+15.9) and Doomfist (+12.9) are her three hardest counters by duel data, and the mechanism is identical: burst mobility that crosses 20 m faster than your grapple resets. Against all three, survival is positional: be within your supports' LOS and grapple *toward* them, never into open space. Ball is the worst of the three because his HP pool makes self-defence arithmetically impossible (Kajor calls him "incredibly slept on" into Widow); Winston is beatable only through bubble-cycle timing, and Primal Rage ignores your grapple entirely, so hide or ask for peel. Doomfist pays for the hunt: Kajor notes he can't hold space while he's off chasing you. Roadhog (+9.4) kills you on any hook connection (provisional: pre-rework source; the 6 Oct 2026 rework made the hook less lethal) but is the fattest free target on the field when he isn't looking. D.Mon (+8.1): since her 17 Sep 2026 armor cut (325 to 275) two Widowmaker's Bite headshots kill her, and D.Va (325 armor, 675) dies to two as well; the tanks that survive two are the Bruisers Roadhog, Mauga and Orisa (see the table). D.Va's Defense Matrix does **not** eat your bullets, only your mine. Reinhardt, Orisa, Sigma and Zarya are non-threats at range: use them to bait Kinetic Grasp, Fortify and bubbles rather than to farm.

**Supports who ruin you.** Kiriko pressures you: Suzu cleanses Venom Mine's poison and can undo the kill entirely, while Swift Step lets **Kiriko** teleport to an ally; she's small and mobile; the practical form this takes in coordinated play is the deep flank: a Kiriko on a sniper-heavy, low-mobility enemy comp is coached to go "really deep flanks looking to twoshot someone like a Widowmaker before teleporting back to your team" (Kajor), i.e. you specifically are the priority target of that flank pattern, not an incidental kill. Juno is not a threat at matchup level: Kajor names her as one of the heroes Widow does well into, even though her mobility looks like it should reach you; the Juno-side tip (take short-sightline high ground and avoid your sightlines) is advice for the Juno player, not a reason to fear her. Lifeweaver's Life Grip pulls a targeted ally to its cast location and protects them during the pull. Baptiste denies picks with Immortality Field, reaches your angles with Exo Boots, and his Amplification Matrix out-trades any peek you take. Lúcio's Amp It Up speed and wall-riding make head tracking miserable, and Soundwave boops you off your perch. Moira Fades out of the arc. Mercy is the exception: hard to hit mid-Guardian Angel, but the highest-value target on the field, and she stalls to a predictable speed at the end of GA and stands still to resurrect. **Sombra (support since 6 Oct 2026)** was your hardest DPS counter (+4.8; Spilo: "about as hard a counter as you can have in the game"), but that rested on Hack and Virus, both removed. Questron, playing the rework at BlizzCon, saw a Widowmaker, tried the old translocate-and-stealth walk-up and "could not do that actually". Still pre-mine her approach: stealth now lasts 6.5 s but takes 0.75 s to enter, and Translocator reaches only 12.25 m (provisional: pre-launch build).

### Synergies

**Tanks.** Reinhardt is counterwatch's best Widowmaker tank duo (+1.2% above expected), and the reason is structural, not statistical: he holds a static front line at a fixed distance in a long lane, clusters the enemy in front of his shield at a predictable range, and never asks you to follow him through a flank. Zarya (+0.7%) and D.Mon (+0.6%) follow. The anti-synergy is the dive tank you'd instinctively want. Winston, Ball and Doomfist leave you with no front line to hide behind, which is precisely the condition under which you die to the enemy's dive.

**Supports.** Baptiste's Amplification Matrix doubles scoped damage: through it, a 600 headshot one-shots every non-tank, and a Widowmaker's Bite headshot (750) one-shots every tank except the Bruisers Roadhog, Mauga and Orisa (Role Queue HP). Ask him to place it in your nest, not on the payload. Ana's Nano Boost pushes a Widowmaker's Bite headshot (375 → 562) to one-shot range on the 525 HP tanks (Ramattra, Doomfist, Junker Queen), though she should usually give it to someone else. Zenyatta (+1.3%) is the natural partner: Discord multiplies your breakpoints downward, and he wants exactly the same long, static sightlines you do. Brigitte (+1.1%) is the practical one. Rally armour shaves 7 off every instance you take, and she's the best flanker-peel in the game, which is the resource you actually lack.

**Anti-synergies on your own team.** A second sniper competes for your nest and your enemies' attention. Symmetra's teleporter drags your team off the lane you're covering. Mei is statistically your best DPS duo (+1.9%) because she stalls the front so you don't get dived: but her Ice Wall will also blind your sightline at the worst moment; ping before she builds. And your own Winston/Ball leaves you alone when the enemy Genji arrives.

### Maps

**Best: Escort, by a distance.** Circuit Royal is the benchmark: the boulevard from attacker spawn to first point is one straight, open, cover-poor lane with defender balconies over it, and the car-showroom third point has the same geometry again. Junkertown is close behind. Kajor's point is that first-point defence lets you see "the majority of the map due to the lack of flanks, cover and long sight lines," and the attacker approach is a long walk with nowhere to hide. Havana's first-point defence from the distillery balcony, the long street into second, and the bridge, are all yours. Dorado's third-point street and Rialto's canal crossing (grapple the coast-side route for the back high ground) round it out. Watchpoint: Gibraltar's first-point approach and catwalks are strong on both sides.

**Good: Hybrid first points and open Push.** Blizzard World's first-point defence and the long open street into second (Kajor uses second point as his worked example of a wide sightline). Numbani's first-point bridge. New Queen Street and Colosseo are Push maps built around a single long boulevard, which is exactly your geometry: and on Push there is no respawn asymmetry, so a pick before the barrier contest is worth a full push cycle.

**Open Control points.** Ilios Ruins, Lijiang Night Market and Oasis City Center have the lanes. The mode itself is mediocre for you: rounds reset, you can't hold one nest for a whole match, and the point is a small enclosed space you contribute nothing inside.

**Worst: Flashpoint and tight Hybrid.** New Junk City, Suravasa and Aatlis are structurally hostile: five rotating objectives, long walks, and you are the slowest rotator on the team with a 20 m grapple. Stagger is fatal. Paraíso, Eichenwalde's castle, Hollywood's interiors, Runasapi, Antarctic Peninsula's Sublevel and Icebreaker, and Busan's Sanctuary and MEKA Base are all short-lane, high-cover, multi-route maps where your rifle is a worse Cassidy. King's Row and Midtown are attack-first-point-only maps for her: the interior push is a swap.

**Mode notes.** In 6v6 playlists she is better than her 5v5 numbers: there is a second tank to hide behind and the extra body dilutes dive pressure: but there is also an extra pair of eyes marking your angle, so repositioning discipline matters more, not less.

### Tricks & tech

- **Free grapple probing.** A hook that connects with nothing costs no cooldown. Test perch routes and awkward ledges at zero risk.
- **Grapple-jump.** Cancel the pull with jump at the apex and you keep the momentum: this reaches ledges further than the 20 m rope and gets you off the wall faster after arrival.
- **Mid-air re-scope.** ADS breaks on any ability or jump but restarts instantly, including airborne. Grapple → cancel → scope is the mirror-duel winner.
- **Mine on the teleporter.** If Symmetra drops a TP near your nest, don't shoot it: mine it and leave.
- **Mine as head cover.** The deployed mine's hitbox can be used to obscure your head in a static scoped duel. Extremely niche and map-specific, but real.
- **Mine cooldown refund.** Interrupting the 0.9 s cast before it finishes doesn't consume the cooldown.
- **Flight ignores mines.** Pharah and Echo never trigger them; don't waste it as anti-air.
- **Audio/visual tells.** Shots fired below 50% charge make a softer sound and leave a smaller trail: when you hear that from an enemy Widowmaker, she is panic-firing and is a free kill. Conversely, your own under-charged misses advertise the same thing.
- **Reaper's Shrouded Step** puts him at a known destination: hold head height there.
- **Brigitte's Barrier Shield** takes three scoped shots before it breaks.
- **Zarya's self-bubbles** cost you multiple shots and feed her energy. Wait until both are spent.
- **Jump-spam is a free headshot.** GameLeap's coaching point applies to every aim hero but especially to Widowmaker: most players below Top 500 jump reflexively and needlessly, and at the apex of any jump arc the target's vertical velocity is near zero for a few frames. Pre-aim head height and click the moment you see someone leave the ground: it is a far higher-percentage shot than tracking a strafe.
- **High ground doesn't just give sightlines, it gives bigger heads.** The geometric reason a headshot is easier from above: a hitbox viewed from above-and-behind presents more of the head's surface area to your crosshair than the same hitbox viewed level. Compounding elevation with the passive width-of-sightline rule (see Macro playstyle) is why the same perch is good for two independent reasons.
- **Bait dashes before you grapple.** Against a Genji or Winston closing on you, holding Grappling Hook until *after* they burn their gap-closer (Dash, Leap): rather than pre-emptively escaping: leaves you both safely elevated **and** out of their now-spent effective range, converting what would have been a trade into a free kill.

### Ult usage

1400 charge, and the 40% tank reduction means farming the tank is the slowest possible route to it. Pop Infra-Sight **as you peek**, not while you're walking. The value is not "I can see them": it's that for 15 seconds you get to take an aggressive angle *knowing* the flank is clear, and that the enemy Widowmaker and Ashe are functionally removed from the map because peeking a wallhacked sniper is suicide. Kajor's framing of the mirror: either she peeks and you kill her with peeker's advantage plus wallhack advantage, or she doesn't peek and both enemy snipers are deleted for the duration. That is worth more than any montage clip.

Hold it for: a defensive hold against a Sombra/Tracer comp where the information is worth more than the kills; the moment after you cap a point, to read their rotation; a coordinated push where your team can use the health bars. Do **not** pop it after your team has died: picks made on a dead team are free real estate for the enemy. EMP hack, Sleep, Stun and Displace do not cancel it, so you can ult while contested; only dying does. It combos with nothing directly, but it makes every other ult on your team more precise: it is a setup tool for a Graviton, a Rip-Tire, or a Death Blossom, not a damage ult.

### Learning path

**Drill order.** (1) Crosshair placement at head height along the lane: not flicks. (2) Breakpoint charge discipline: 0.657 s for 225, 0.738 s for 250; use the range to feel the timing rather than watching the meter. (3) The peek cycle, ADS, charge, fire, unscope, cover, until 1.3 s is automatic. (4) Venom Mine placement as a pre-fight routine. (5) Grapple routes on your three best maps, probed for free. (6) Only then, mid-air grapple shots.

**Three measurable benchmarks**, all anchored to the hero's live averages (counterwatch.gg, all ranks):
1. **Deaths per 10 min under 7.1**: the Widowmaker average. This is the one that actually gates climbing, and it is a positioning stat, not an aim stat.
2. **Kills per 10 min above 13.6** while holding benchmark 1. Either alone is easy; both together is the hero.
3. **Grapple available at the start of ≥90% of fights**: track it in VOD review. If it isn't, you are either grappling for nothing or not converting headshots into repositioning.

**The plateau** is aim-shaped and isn't an aim problem. Players stall in Diamond/Masters with perfectly adequate mechanics because their uptime/downtime cycle is broken: too far back to contribute, then too far forward when the kill window opens, so they spend the decisive ten seconds of every fight running. Spilo's fix is the only one that works: treat position as something you adjust continuously as the fight's advantage shifts, and measure yourself by whether you were *able to shoot* during the moment that decided the fight, not by your accuracy percentage.
