# Ultimates: Reference and Combos

## Contents

1. [1. The Six Ult Categories](#1-the-six-ult-categories)
2. [2. The Combo Table](#2-the-combo-table)
3. [3. Denial: the Most Useful Table Here](#3-denial-the-most-useful-table-here)
4. [4. When to Hold vs. Spend, Per Category](#4-when-to-hold-vs-spend-per-category)
5. [5. Ult Tracking Without a HUD](#5-ult-tracking-without-a-hud)
6. [6. Common Ult Mistakes](#6-common-ult-mistakes)

This chapter is the practical layer the rest of the project doesn't cover: not how charge accrues (see the master guide's "Ult Charge: Generating, Denying and Tracking It" chapter) but what to actually *do* with a charged ultimate. What category it belongs to, what it combos with, what stops it cold, and how to guess the enemy's meters without a HUD. All costs, durations and effects below are pulled from this project's own patch-verified hero chapters; nothing here is invented.

## 1. The Six Ult Categories

Every ultimate in the game does one of six jobs. Most heroes have exactly one; a few do two at once, noted below.

| Category | Job | Representative ults |
|---|---|---|
| **Engage / Initiation** | Starts a fight on your terms, commits the enemy to a bad position | Earthshatter (Reinhardt, 1960), Graviton Surge (Zarya, 2500), Gravitic Flux (Sigma, 2300), Terra Surge (Orisa, 2150), Rampage (Junker Queen, 2700), Meteor Strike (Doomfist, 1975), Dragonblade (Genji, 2000, 100 per swing), Soaring Slice→Sundering Blade setup (Vendetta, 2050), Satsuriku Spree (Shion, 2400) |
| **Damage / Execute** | Converts a window into kills, often single-target or burst | Tactical Visor (Soldier: 76, 2750), Deadeye (Cassidy, 1800), Configuration: Artillery (Bastion, 2050), Pulse Bomb (Tracer, 1375), Infra-Sight-adjacent picks via Widowmaker's team, Whole Hog (Roadhog, 2700, doubles as zoning; the Here, Piggy Piggy perk cuts Chain Hook's cooldown 80% while it runs), Death Blossom (Reaper, 2050), Vermillion Ascent (Anran, 2000) |
| **Denial / Defensive** | No-sells or blanks an incoming threat; exists to answer, not initiate | Transcendence (Zenyatta, 2500), Sound Barrier (Lúcio, 2900, lasts 6s), Kekkai Sanctuary (Mizuki, 3100), EMP (Sombra, now a support, 3100, also offensive), Photon Barrier (Symmetra, 2025) |
| **Zoning / Area** | Denies space or a lane rather than aiming for a kill | Dragonstrike (Hanzo, 1700), Blizzard (Mei, 1925), RIP-Tire (Junkrat, 2100), Molten Core (Torbjörn, 2350), Trailblazer (Sierra, 2350), Downpour (Hazard, 2300), Annihilation (Ramattra, 2300), B.O.B. (Ashe, 2450) |
| **Sustain / Enable** | Extends your team's ability to keep fighting, or multiplies a teammate's output | Nano Boost (Ana, 2300), Valkyrie (Mercy, 2150), Amplification Matrix (Baptiste, 2550), Coalescence (Moira, 2700), Orbital Ray (Juno, 2900), Rally (Brigitte, 2700), Tree of Life (Lifeweaver, 2400), Tidal Blast (Wuyang, 2800), Captive Sun (Illari, 2975, also an execute), Deliverance (Doctrine, 2800 per the wiki, raised 8% at launch with the new figure unpublished; also cuts enemy max HP; thin day-1 info) |
| **Mobility / Reset** | Buys a second life, repositions, or copies/removes a body from the fight | Self-Destruct (D.Va, 1700) + Call Mech (280), Primal Rage (Winston, 2375), Minefield (Wrecking Ball, 1850), Duplicate (Echo, 1850), Catnapper (Jetpack Cat, 2575), Limit Break (D.Mon, 2000) |

A few ults straddle two rows on purpose: Whole Hog is zoning that also executes anyone caught at point-blank, Captive Sun is a sustain-adjacent support ult that plays as an execute, D.Mon's Limit Break stacks overhealth (sustain) onto a damage cleave (execute). Don't force a single label where the kit doesn't have one; know both jobs and pick the one the moment calls for.

## 2. The Combo Table

The core pattern across every real combo in this game is **grouping ult into damage ult**: something that removes an enemy team's ability to walk away, followed by something that punishes standing still. Chaining two ultimates into one decisive result beats using either alone, and a coordinated one-for-two trade, where your ult forces their ult, which forces more of their cooldowns, is the real prize, not just the kill count.

| Setup ult | Follow-up ult | Why it works |
|---|---|---|
| **Graviton Surge** (Zarya) | Dragonstrike, Barrage, Death Blossom, RIP-Tire, Rampage, Molten Core | Grav's 4s hold means nobody can walk out of an AoE that would otherwise be dodged; this is the single most reliable combo shell in the game and most tank/DPS players should hold their AoE ult specifically for a grouping ult rather than firing blind |
| **Earthshatter** (Reinhardt) | Immediate Fire Strike, or a teammate's Deadeye/Dragonblade/high-burst AoE | The knockdown removes strafe entirely for the stun window; Reinhardt's own combo (swing, swing, crouch, Fire Strike) is the single-player version, teammate ults are the team version |
| **Terra Surge** (Orisa) | Any grouping-payoff AoE from a teammate | The pull physically drags bodies together before the follow-up lands; ramps to real damage only past ~2.7s (210% charge), so don't release early expecting the pull alone to kill |
| **Blizzard** (Mei) | Any teammate ult, or as the answer *to* an enemy power-play ult | Freezing a grouped target and removing their escape direction with a wall turns "catch one or two" into a guaranteed follow-up; defensively, throwing Blizzard on top of an enemy's own cast (Transcendence, Coalescence, Sound Barrier, a Nano'd hero) both freezes them and denies the value of what they just spent |
| **Cage Fight** (Mauga) | Any burst ult, or simply your team's guns | Trapped targets can't disengage; even a zero-kill cage that bait-forces 2-3 enemy ults out is a good trade because it buys the next fight an ult-economy edge |
| **Nano Boost** (Ana) | Whatever the Nano'd hero's own burst is (Rocket Punch, Dragonblade, headshots) | +50% damage / -50% damage taken turns a normal engage into one the target usually wins outright; the target's *own* ultimate benefits too, as in Nano-Whole Hog or Nano-Visor |
| **Amplification Matrix** (Baptiste) | Any teammate's projectile or hitscan ult fired through the 9×5m plane | Doubles damage **and** healing for anything that passes through; it does not amplify Repair Pack, Orb of Harmony/Discord, or melee-type tether abilities (Chain Hook, Whip Shot, Binding Chain) |
| **Duplicate** (Echo) | Whatever tank ult the copy generates | While duplicated, Echo generates charge at 5.5×; copying Zarya (225-damage barriers, then Graviton) or D.Va (Matrix/Boosters/Missiles at full value, then a 1700-cost Self-Destruct) both fields a second engage AND a second ultimate in the same 15 seconds |
| **Discord/Sunder-type effects** | Sundering Blade (Vendetta), any true-damage ult | Sunder ignores damage reduction and destroys overhealth before dealing damage, so it beats a defensive ult that would otherwise save the target: it "ignores every defensive ultimate an enemy support might throw to save the group" |
| **Sombra's EMP** | A teammate's ult that needs the enemy defenseless | EMP (3100) cancels or destroys genuinely channelled ults mid-cast (Barrage, Coalescence) and destroys the deployed Amplification Matrix / Photon Barrier as objects, plus hacks everyone standing behind a barrier at the same instant it deletes it (3s ability lockout, 20% of current health in 15m). Since Season 5 EMP is the only way Sombra hacks a hero: the Hack ability was removed. **Whole Hog does NOT belong on this list**: it's a transformation-type ultimate the live wiki says "cannot be manually canceled" and isn't ended by negative status effects, so EMP won't stop it once it's live |

The shell repeats: **hold-in-place effect, then high-value AoE.** Once you can name the grouping ults (Graviton, Terra Surge, Cage Fight, Blizzard) and the AoE payoffs (Dragonstrike, Barrage, Death Blossom, RIP-Tire, Rampage, Molten Core), you can predict coordinated team wipes before they happen, from either side.

## 3. Denial: the Most Useful Table Here

Denial ultimates exist to answer a specific *class* of threat, not threats in general, and every one of them has real gaps. Knowing exactly what a denial tool does and does not stop is worth more than knowing its cast time.

| Denial tool | What it fully stops | What it does NOT stop |
|---|---|---|
| **Protection Suzu** (Kiriko, ability not ult but the reference point for the category) | Anti-heal, DoT, stuns/freeze, Sleep Dart, EMP hack, Discord, Sunstruck, sticky projectiles, movement slows. It hard-counters Self-Destruct and Rocket Punch, cleanses Meteor Strike's slow, and prevents Earthshatter's knockdown only if it is already active when the shockwave lands. Dragonstrike has no root: Suzu only blanks its damage for the 0.5s window | Knockdowns (Earthshatter), knockback/knockup, Steel Trap, Reinhardt's Charge and Roadhog's hook once already applied: Suzu prevents them only while active and cannot undo them, and it is fully unaffected by Gravitic Flux, Graviton Surge, or Cage Fight: those ults' core effect goes through regardless. **Whole Hog is also a gap**: the live wiki is explicit that Suzu's 0.5s invulnerability window is too short to outlast Whole Hog's sustained knockback/burst, "Protection Suzu may not save anyone from Whole Hog because of the temporary duration." Don't bank on Suzu denying a channelled Whole Hog. |
| **Transcendence** (Zenyatta, 2500) | 400 HP/s team heal for 6s, cleanses DoT/anti-heal/EMP hack off Zenyatta himself, immune to slow/stun/knockdown while active | Knockback and displacement: you can be flung clean out of your own aura or off the map and still die to the pit; enemies capping the point; any single burst larger than an ally's max HP (Pulse Bomb, RIP-Tire); and it does nothing for allies under full anti-heal (Ana's nade, Rampage's wound) |
| **Sound Barrier** (Lúcio, 2900, lasts 6s) | 625 overhealth per ally, genuinely strong against burst that would otherwise one-shot, and it is unaffected by anti-heal because overhealth isn't healing | It is not sustained; heavy continuous AoE (Blizzard, sustained beam damage) burns through 625 overhealth faster than it regenerates, and it does nothing to cleanse a status effect already applied |
| **Kekkai Sanctuary** (Mizuki, 3100) | Hard-counters burst-projectile ultimates that must physically cross the zone, reactive, no aim requirement once placed | It's "probably the worst ultimate amongst the support cast" specifically because it only answers what the enemy does; it has no proactive engage value the way Nano, Amp Matrix or Rally do, and it's dead value cast into empty space |
| **Immortality Field** (Baptiste, ability) | Locks allies at a 25% HP floor; cannot die to damage or environment while inside | Does not cleanse anti-heal, stuns, EMP hack, or DoT already ticking, and displacement (Reinhardt Charge, Roadhog hook, a Lúcio boop) can physically pull a target out of the 6m radius, removing the protection entirely |
| **Sombra's EMP** (3100) | Cancels or destroys any genuinely channelled ultimate mid-cast, Barrage (Pharah), Coalescence (Moira), Death Blossom (Reaper), plus destroys the deployed Amplification Matrix and Photon Barrier as objects, and hacks everyone behind a barrier at the same instant it deletes it. Sound Barrier can also be denied by landing EMP on Lúcio during its ~0.8s cast window, before the overhealth actually applies (provisional: pre-rework source; the corpus only confirms Hack cancelling the cast, and Hack was removed in Season 5, but EMP applies the same hacked status) | **Whole Hog is NOT on this list**: the live wiki is explicit that Whole Hog is a *transformation*-type ultimate ("does not end when hit by negative status effects... cannot be manually canceled"), not a channel, so EMP/stun does **not** interrupt it once it's live. Nothing works once a genuinely channelled ult has already resolved; it does not touch transformation-type ults already active past their cast window (Whole Hog, Nemesis Form, Overclock) |
| **Defense Matrix / Kinetic Grasp / Javelin Spin** (abilities, not ults, but the standing denial layer) | Eat or convert most projectile-type ults in flight: Trailblazer's bombs, Suzu's own projectile, Bastion's descending Artillery shells | Beams (Zarya, Symmetra's beam, Moira) and true "Sunder"/barrier-piercing effects (Sundering Blade, Terra Surge's pull) go through or around them entirely |

The generalizable rule: **projectile and channel-based ults have a real counterplay window** (Matrix, Deflect, a barrier, a phase). **Transformation ults and instant-pull effects** (Graviton Surge, Cage Fight, Gravitic Flux, Terra Surge's pull) **mostly don't.** Suzu explicitly does not remove those; it can only block the initial damage tick.

## 4. When to Hold vs. Spend, Per Category

The coaching consensus across this project's sources is counter-intuitive and worth stating plainly: **a mediocre ultimate used decisively now usually beats a theoretically perfect ultimate held indefinitely.** Using an ult first is proactive value even before it lands, because firing first forces the enemy to answer with more than just their own ultimate; they burn cooldowns reacting, turning a one-for-one trade into a one-for-two. The common failure mode below high rank isn't overspending, it's hoarding a full bar waiting for a setup that never arrives, then getting forced into a genuinely desperate spend later with worse odds.

That rule inverts by category:

- **Engage / Initiation**: spend on a reasonable window, don't wait for perfect. Reinhardt is told explicitly to hunt an early, even imperfect Earthshatter rather than let the enemy stack an ult-economy lead; a proactive Terra Surge on a slightly-imperfect angle still ramps to a real kill past 2.7s. Holding these too long is the single most common wasted-ult pattern in pub play.
- **Damage / Execute**: spend once the enemy's obvious interrupts are gone. Cassidy's Deadeye is a mid-fight ult after Matrix, bubble or Sleep Dart is spent; Soldier: 76's Visor is used nearly on cooldown when the fight is live. Both lose value when a fresh, alert enemy can shut them down for free.
- **Denial / Defensive, the exception.** This is the one category where holding is correct. Suzu, Transcendence, Immortality Field and Sound Barrier exist to no-sell a specific incoming commitment, and firing early "because it felt like the moment" while the enemy's real engage ult is still banked is spending your answer before the question has been asked. Track what threat each one counters and hold until that threat is live.
- **Zoning / Area**: spend mid-fight once bodies are already committed, not as an opener. RIP-Tire pulled before both teams are engaged nets a minor pick instead of the multi-kill or space it's capable of; Molten Core and Blizzard follow the identical logic, an uncommitted enemy has every cooldown free to answer for nothing.
- **Sustain / Enable**: spend to swing an already-favorable engage or to answer a fight your team is already standing in; don't panic-dump the instant it reaches 100%. Ana and Baptiste both bank overflow (up to 25% past 100%, at a reduced rate) specifically so holding for the right fight rarely costs the charge outright.
- **Mobility / Reset**: hold as insurance through most of a fight, spend proactively only when you have no better information. D.Va's Self-Destruct is the textbook "second life," detonated when the mech is dying anyway; Winston's Primal Rage is described as reactive far more than proactive.

The macro-level version of this, per the master guide: ask "what's the minimum number of ultimates this fight actually requires" before committing more. Winning a close fight with one ultimate leaves you ahead into the next; winning the same fight with three sets up a loss on the following exchange even though the kill feed looked identical.

## 5. Ult Tracking Without a HUD

There's no on-screen enemy meter, so this is manual bookkeeping, the same discipline as cooldown tracking, done continuously rather than in a single check.

- **Voice-line thresholds are real, audible information, for your own team.** Heroes announce charge state at set bands out loud: a "charging" line under 90%, an "almost ready" line at 90-99%, a "ready" line at 100%+. Only teammates hear them; the enemy's status lines are silent to you, so enemy charge has to be read from fights, damage and behaviour, below.
- **Count fights since last use.** If a hero hasn't ulted in two full fight cycles and has clearly been dealing damage or getting healed the whole time, assume it's close and shape positioning around that before it lands, not after.
- **Track who's been uncontested.** A flanker who farmed your backline unanswered for thirty seconds, or a support who healed through a long poke exchange, has built real charge; damage and healing you personally watched happen are a better signal than any guess.
- **Watch for the aggression tell.** Teams sitting on a strong combo ultimate often play marginally more aggressively in the seconds before using it, since the ult is standing by to bail the aggression out if it goes wrong.
- **Ult differential is a decision-changer, not trivia.** Being down two or three ultimates to zero is sufficient reason to decline a fight, the same way "we have no cooldowns" is reason to disengage; being ahead is when you should be forcing engagements before mechanical execution even enters it.

None of this needs to be precise. A team playing around "they probably have grav" makes systematically better decisions than a team playing around nothing, even on the misses.

## 6. Common Ult Mistakes
Ranked by how often each one actually costs a fight.

1. **Hoarding a "perfect" ultimate instead of spending a good-enough one.** The single most repeated correction across this project's hero chapters: Illari, Juno, Zenyatta and Reinhardt's own guides all explicitly warn against waiting for a setup that may never come.
2. **Farming the enemy tank for ult charge.** Every hero in the game generates 40% less charge from damage dealt to a tank (Role Queue 5v5, no hero exceptions); chipping a shielded Reinhardt all fight is the slowest possible route to your own ultimate, on top of being the least efficient use of your bullets.
3. **Firing a grouping ult with no follow-up ready.** Graviton Surge, Cage Fight and Terra Surge all lose most of their value solo against any barrier or defensive cooldown (Immortality Field, Kekkai Sanctuary, Defense Matrix, Transcendence, Sound Barrier can fully or partially neuter a solo grab); hold until a payoff ult is actually banked on your team.
4. **Opening a fight with a channel-type ult before the enemy has committed cooldowns.** An early Death Blossom, B.O.B., or Deadeye gets slept, EMP'd, bubbled or focused down before it produces value; the same ult fired once the enemy's interrupts are already spent is close to unstoppable.
5. **Casting into obvious counterplay.** Firing Trailblazer or Blizzard into a fight where Defense Matrix, Kinetic Grasp or Sombra's EMP is visibly available and unspent gets it deleted for nothing; check for the specific denial tool before committing.
6. **Using a denial ult reactively on reflex instead of holding it for the threat it counters.** Popping Transcendence the instant an enemy ult voice line plays, while their real engage ult is still up, spends the answer before the real question arrives.
7. **Winning a fight with three ultimates and walking into the next with none.** A close fight won with the minimum ultimates needed leaves you ahead on the following exchange; over-spending to guarantee a fight you'd have won anyway borrows against the next one.
8. **Not tracking your own team's ult economy, only the enemy's.** Differential is two-sided: if your team is about to be out-ulted 2-to-5, playing passively into that fight loses on macro terms before a single shot is fired, and the correct response, proactively forcing an earlier, worse fight, is advanced but decisive.
9. **Ignoring the voice-line and cast-tell layer entirely.** Every ultimate in the game has an audible activation cue and most have a visible cast animation; treating "I didn't see it coming" as bad luck rather than a tracking failure is a fixable habit, not a mechanical skill gap.
