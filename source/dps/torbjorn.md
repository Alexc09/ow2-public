## Torbjörn

**Sub-role:** Specialist (Brawl/Poke, area denial). **Range band:** 8–25 m — a mid-range spam hero with a shotgun panic button, no vertical mobility, and 300 effective HP before cooldowns. **Standing:** per counterwatch.gg (2 Oct 2026, 5v5, all ranks, 68,964 tracked matches) Torbjörn is **S-tier at 55.8% win rate** — their "Best Damage one trick."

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
4. **Selection bias on a 5% pick rate.** Nobody is auto-filled onto Torbjörn. He gets picked deliberately — as a defensive anchor, an anti-dive counterpick, or by a one-trick with 400 hours against opponents with 4 hours of practice at killing him.
5. **His counters are coordination-dependent.** Illari, Emre and Wuyang are his hardest Counterwatch matchups (+12.0 / +11.0 / +8.9). Counterwatch's ratings are estimates from duel and teamfight outcomes, not a substitute for matchup context.

The honest claim: **Torbjörn is strong across the large lower-rank samples, while Master and GM+ are much smaller samples near the low 50s.** The 55.8% tells you he's worth learning, not that he's overpowered.

**Sept 8 2026 changes:** Rivet Gun secondary spread 4.5° → 4° (real close-range buff — the pellet cone radius at 10 m drops from 0.79 m to 0.70 m, ~21% less cone area, so pellet density on a human-sized target rises meaningfully). Anchor Bolts' throw-range bonus 50% → 25% (15 → 18.75 m, down from 22.5 m). The perk is still an 83% pick because the wall/ceiling attachment, not the range, was always the point.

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

**Minor — Pre-Heated (60% pick, owperks.com):** Molten Core activates Overload. **Minor — Hammer Time (40%):** +20% move speed with the hammer out, additive with other bonuses.

The 5.5 s you spend lobbing Molten Core orbs is the single most vulnerable window in the kit: stationary, committed, no gun. Pre-Heated pays 100 overhealth and +30% speed exactly there, and it does it without spending your own Overload press first. **Default to Pre-Heated** (KarQ; Kajor also passed on the popular Hammer Time, though his pick was the since-removed Fully Loaded). Spilo dissents mildly: Hammer Time is "fine, good for rotations". Hammer Time is a rotation perk — 6.6 m/s hammer-walking, 8.25 m/s stacked with Overload (faster than a Flanker's 6.0), worth ~1.2 s off a 40 m respawn walk. Take it on maps where you lose games to travel time and turret re-setup rather than to fights: New Queen Street, Junkertown, Circuit Royal, Colosseo. Note that Cheeseburger's widely-quoted "always take the ammo-refund minor" is **dead advice** — Fully Loaded was removed on 10 Feb 2026 and replaced by Pre-Heated; baseline Overload still returns 6 ammo.

**Major — Anchor Bolts (83%):** throw range 15 → 18.75 m, turret attaches to walls and ceilings (not breakables). **Major — Overloaded Turret (17%):** Overload gives the turret +150 HP (225 → 375) and a 3-missile burst every 1.5 s at 30 each, for 5 s.

Anchor Bolts is correct in almost every game (Kajor: 99% of the time; KarQ: "almost always") and the pick rate is not herd behaviour. Overloaded Turret's fine print kills it: **the turret has a 2 s upgrade delay during which it cannot fire, and the 5 s is counted from Overload activation — real upgraded uptime is 3 seconds.** Three seconds is 12 base shots (144) plus two missile bursts (180) = ~324 damage *if it holds line of sight the whole time*, and it must already be deployed before you press E. Anchor Bolts instead changes where the turret can exist at all: ceilings above doorways, high walls facing an off-angle, spots with no ground footprint and no easy sightline. Take Overloaded Turret only in a specific case — a static long hold where the turret has a guaranteed 40 m lane onto a choke that you will defend for the whole fight (Eichenwalde first-point gate, Suravasa Temple interiors) and the enemy has no Pharah/Widow to snipe it. Kajor's one exception is overtime defense into a dive comp, where the bulkier turret is better.

### Damage breakpoints

Primary fire is the arithmetic that matters. Vs **health**, each rivet is 70 / headshot 140. Armor subtracts 7 per damage instance (capped at 50%), so a rivet into armor is 63 and a headshot 133 — a 10% tax. **Each shotgun pellet is a separate instance at 12.5, which is under 14, so armor halves it to 6.25.** That single fact rewrites how you shoot tanks.

**Squishies (primary):**
- **175 (Tracer):** headshot + body = 210. 3 body = 210. Two bodies (140) leaves her alive at 35.
- **225 (Pharah, Widow, Sombra, Sojourn, Freja, Kiriko, Lúcio, Mercy, Moira, Wuyang):** **2 headshots = 280**, or head + 2 body = 280, or 4 body. Head + body = 210 and **leaves 15 HP** — the most common Torbjörn tragedy. The −30% global anti-heal (which your turret applies for free, continuously) is what stops that 15 from being healed back before your third shot lands.
- **250 (Cassidy, Ashe, Ana, Soldier, Genji, Junkrat, Emre, Anran, Sierra, Shion, Venture):** 4 body / 2 head / head + 2 body.
- **275 (Reaper):** 4 body = 280. **300 (Mei, mirror Torbjörn):** 5 body / 3 head.

**Secondary:** at ≤10 m, 125 per blast — 2 blasts (4 ammo) kill anything up to 250. Beyond 10 m it decays to 37.5 at 20 m; the 4° cone is 0.70 m radius at 10 m, which is wider than Tracer or Genji. **So: shotgun the big and the slow, rivet the small and the fast** — inside ~5 m the cone is 0.35 m and even Tracer eats a near-full blast; past that, primary fire is strictly better against small hitboxes.

**Tanks — body rivets to kill**, at role-queue HP (the tank passive's +150 included) with armor resolved layer-by-layer: Zarya 8 · Ramattra 8 · Doomfist 8 · Junker Queen 8 · Sigma 9 · Orisa 10 · Winston 10 · Hazard 10 · Domina 10 · D.Va 10 · Reinhardt 11 · Roadhog 11 · Mauga 11 · Wrecking Ball 11 · D.Mon 11. One 18-round magazine covers any tank in the game with rounds to spare, and **damage into tanks gives 40% less ult charge and perk progress**, so those numbers are a survival budget, not a farming plan.

**The correction that matters:** "use the shotgun on tanks because every pellet lands" is the most repeated piece of Torbjörn advice and it is wrong against armor. Into an armored tank, primary = 63 per ammo and 123.5 DPS; secondary = 31.25 per ammo and 89.4 DPS. **Primary out-damages *and* doubles the ammo efficiency of secondary against every armored tank** (Reinhardt, Orisa, D.Va, D.Mon, Winston, Ramattra, Mauga, Hazard, Wrecking Ball). Secondary only wins against pure-health tanks (Roadhog, Junker Queen, Doomfist), against shields, or once the armor layer is stripped. Same reason your turret is nearly worthless into armor: 12 → 6, i.e. **24 damage per second into a Reinhardt**. Point the turret at squishies.

**The duel that defines him:** Kajor's guide states the concrete version — pop Overload against a Cassidy and he now needs **six** Peacekeeper shots to kill you instead of five, because 100 overhealth stacks on top of 225 health + 75 armor. One extra shot is roughly half a second of his time, and during it your own cadence goes from 0.51 s to 0.4 s: four body rivets in 1.2 s of shooting. You win that duel on fire rate and one extra bullet of buffer, not on raw HP — which means you have to hit four of four while leading a 70 m/s projectile.

### Macro playstyle

You are the second anchor, not a flanker. The best Torbjörn in the West (Cheeseburger, via Kajor's Nov 2025 breakdown) plays him **as a second frontline anchor**: holding the room opposite his own tank, drawing aggro, and lifting enemy pushes with Overload. That's the correct mental model — he's the only ranged DPS with the sustain to juggle aggro like Reaper does, and the reason his deaths/10 is the lowest in the role.

**First-fight setup, in order:** scout, then turret, then angle. Spilo's repeated correction to a Masters Torbjörn was exactly this — "scout first, then turret," because a turret thrown before you know where the enemy is holding is a turret thrown into the wrong lane. Budget the tempo honestly: 0.51 s recovery + ~1 s of 17 m/s arcing flight + 2.5 s build ≈ **3.5 s from keypress to first bullet.** Turrets must be placed ~4 s before you need them, which means before the fight, not during it.

**Three turret jobs, choose by enemy comp:**
- **Burglar alarm** — mark the flank they'll actually use, with cover so it isn't free to break. Take this vs Tracer / Sombra / Wrecking Ball / Venture.
- **Off-angle pressure** — behind or beside their push, in a position nobody expects to be held. The enemy must *turn away from your team* to kill it, and while they do, your team is shooting them uncontested. Take this vs poke (Widow / Hanzo / Pharah / Ashe).
- **Meat shield** — thrown at your own feet before a peek, as a distraction and physical cover that also eats a grenade. Strictly the worst of the three, and still better than holding the cooldown.

Even a turret Kiriko instantly deletes has done its job: the 1–2 s she spends looking at it is 1–2 s of her tank not being healed. That is the whole value proposition — not kills.

**Overload as a 6-second cycle, not a panic button.** First 3–4 s aggressive, last 2 s to disengage and walk the cooldown back. Using it *early* for spam pressure is correct if and only if you can create distance afterwards; if your tank flies back and you get walked down with Overload on cooldown, you've thrown the fight. On won fights, push with it and re-place the turret forward. On lost fights, use the second half to leave — 7.15 m/s (8.25 with Hammer Time) is the only escape in the kit, and a Torbjörn who dies after his team has already lost turns a 10 s reset into a 25 s one on a hero who needs 4 s of turret setup before he's at full strength.

Your pick dictates that your tank gets a permanent second pressure source on one flank, so your tank can commit the other way. Tell them which angle the turret holds.

### Micro playstyle

- **Crosshair at head height, always.** With a 70 m/s arcing projectile you cannot flick-correct: at 20 m the flight time is 0.29 s and a strafing target moves ~1.6 m; at 30 m it's 0.43 s and ~2.4 m. Every shot is a pre-aim plus a lead. Spilo's entire coaching thesis on this hero was that crosshair placement matters more for Torbjörn than for hitscan, because you cannot recover a badly-placed crosshair mid-shot.
- **Park the crosshair on the corner, not on the enemy.** Cheeseburger's Tracer headshots come from holding the crosshair *pinned* to the corner she must re-enter cover through, so she walks into the shot.
- **Slow down under Overload.** +37.5% fire rate makes people spray. 2.5 shots/s with 0.18 m projectiles against a strafing target is a miss machine. Deliberately fire at *base* cadence into moving targets and use the extra rate only on tanks and barriers.
- **Never press R next to your turret.** Swap to hammer (0.4 s), repair for 2 s, and the Rivet Gun reloads itself while you heal 100+ HP onto the turret. Free 2 s reload, done twice per fight.
- **Repair math:** 71.4 HP/s (83.5 under Overload); 225 HP from near-dead is ~5 swings / ~3 s. You out-repair chip below ~70 DPS and you lose to everything above it — hammering a turret under real focus fire is how you die holding a repair animation while a Junkrat splashes both of you.
- **Retarget your turret with primary fire.** The turret locks the *closest* enemy; tag the actual threat with one rivet and 48 DPS plus the anti-heal transfers onto them.
- **Weapon-swap discipline:** 0.4 s each way. Do not have the hammer out when a corner is about to be peeked.
- **Molten Core: click, don't hold.** Held, orbs leave at one per 0.144 s (1.44 s to dump 10). Manually clicked, one per 0.016 s — **the whole ult can be airborne in under 0.2 s.** That's the difference between a D.Va eating your ultimate and her eating one orb.
- **Overload survives CC.** Hacked by EMP, slept, stunned, booped — the buff persists. Pop it *while* being hooked or charged; it's already paid for.
- **Self-destruct while dead** (Interact) to start the cooldown early, so a turret is available the instant you respawn.

### What to DO

- Throw the turret before contact, from cover, aimed at an off-angle — and accept it breaking. Re-throw immediately: the base cooldown is 5 s out of combat.
- Hold the room opposite your tank. Bait a dive onto yourself, pop Overload, and lift the push.
- Use primary fire into all armored tanks; save the shotgun for Roadhog/Junker Queen/Doomfist, sub-10 m panic, and scoped Widowmakers.
- Reload via hammer, always, next to your turret.
- Pick Pre-Heated + Anchor Bolts unless you have a stated reason not to.
- Park your turret's fire on enemy supports so the −30% anti-heal is permanently applied to the healer, not the tank.
- Move the turret if it isn't being shot at *or* shooting. A turret that goes ignored in mid-fight is a wasted cooldown.
- Click Molten Core out in one burst, aimed at retreat paths, corners and high ground — not at the enemy's feet.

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

**Tanks:** **D.Mon (+28.2)** is Counterwatch's highest Torbjörn-favored matchup; an off-angle turret can bypass her frontal barrier. **Reinhardt (+11.3), Roadhog (+8.5, pre-rework rating)** and **Winston (+8.4)** are also listed among his easiest matchups; don't fire rivets into Roadhog's front while Trash Compactor (10s, lasts 2s) is absorbing projectiles. **D.Va is your worst tank matchup**: Defense Matrix lets her reach and gun down the turret, and can negate Molten Core in flight. **Zarya** can gain energy from turret damage; **Sigma** can eat airborne orbs with Kinetic Grasp.

**Supports who ruin you:** **Illari (+12.0)** is Counterwatch's hardest matchup. **Wuyang (+8.9)** can boop you off an angle, and **Kiriko (+8.9, 27% pick rate)** is the highest-impact ban; Suzu cleanses Molten Core's burn and Swift Step bypasses zones. **Mercy (+7.2)** boosts whoever is deleting your turret and can heal through its chip. **Ana (+3.0)** can interrupt a Molten Core cast with Sleep Dart; **Lifeweaver (+6.3)** can pull targets out of pools.

### Synergies

**Symmetra — 61.8% combined win rate, the strongest current duo for him.** Two independent deployable damage sources means the enemy has two things to turn away from; her Photon Barrier can shield your turret through a poke window; and her Teleporter (placement range now 25 m, 1.25 s reuse) is a genuine mobility solution for a 5.5 m/s hero with no dash — it lets you re-place turrets on angles you could never walk to in time.

**D.Mon — 60.5%.** Her 650 frontal barrier shelters a turret placed behind her, her Propulsors make her the aggro magnet while you hold a static off-angle, and Surging Strike's damage amplification multiplies your rivets (though not your pools).

**Zenyatta — 58.8%.** Discord on your target turns 70 into a real breakpoint (head + body starts killing 250s) and covers your worst weakness — burst. Note the limit: Discord and Mercy beam **do not amplify Molten Core's pools**, only the 25 impact.

Best tanks generally: **Reinhardt, Orisa or Sigma** — a barrier tank that protects turret placements and forces the slow, grouped fights where 48 DPS of free chip and a 10 s zoning ult compound. **Domina (59.2%)** works for the same reason.

**Anti-synergies on your own team:** **Mercy pocketing you** is a waste — your damage doesn't scale with amp the way a Pharah's or Ashe's does, and half your kit output (pools, turret when amp is applied to you) is amp-immune by design. **Ana Nano Boost on Torbjörn** is a meme, not a play; give it to someone whose damage is accurate. **A second slow, static hero** (Bastion, Mei) on a Push or Flashpoint map produces a comp that cannot rotate and loses to any dive that ignores the turret. **Lifeweaver pulling you** mid-Overload throws away the only 6 s you had.

### Maps

Per counterwatch.gg on 2 Oct 2026, **Hybrid 56.7% > Control 55.6% > Escort 55.2% > Flashpoint 54.1% > Push 53.3%**. He wants a fixed objective with defined chokes and re-usable off-angles; he hates maps that ask him to walk.

**Best maps:** **Eichenwalde (57.5%)**, **Paraíso (56.8%)**, **Numbani (56.1%)**, **Nepal (56.1%)** and **Midtown (56.0%)** are the current leading map results. The gate choke, bridge and castle interior on Eichenwalde are short-sightline, cover-dense geometry where a wall-mounted turret above a doorway (Anchor Bolts) can cover an entry.

**Worst maps:** **New Junk City (51.6%)**, **Colosseo (51.9%)** and **New Queen Street (52.4%)** are the current bottom results. Flashpoint's rotations mean your turret dies with the fight and you must walk to the next point; this is where Hammer Time has a real rotation case.

**Per-mode notes:**
- **Control:** turret pre-placed off the point, not on it. Both teams funnel through the same two entries every fight, so one good wall spot pays for the whole map. Overload early on the first contest — you get it back before the second.
- **Escort:** turret on the payload is the classic mobile-turret trick and it's fine on attack (it advances for free) but it's a front-line turret, so expect it to break; prefer the flank lane next to the cart. Defensively, pre-build on the final choke during setup.
- **Hybrid:** his best mode. Point A defense with a wall turret covering the door plus you on a covered mid sightline is the strongest thing he does.
- **Push:** worst mode. The robot walks, you don't. Hammer Time, and expect to re-place the turret every 20 s.
- **Flashpoint:** pick him only if you're playing the defensive point-hold pattern; treat his 5 s base turret cooldown as your only tempo tool between rotations.
- **6v6:** turrets die faster to an extra body but off-angle turrets are worth more, because two barrier tanks mean the front line is unkillable and your only real damage is the angle nobody's covering.

### Tricks & tech

- **Hammer auto-reload** (2 s with hammer equipped) — the single highest-value habit on the hero.
- **Turret retarget with primary fire** — a one-rivet tag moves 48 DPS and the anti-heal onto the target you care about.
- **Pre-peek turret as cover** — the thrown turret is a physical object that blocks projectiles; throwing it before a duel splits attention and can body-block an incoming grenade.
- **Wall/ceiling spots (Anchor Bolts):** above doorways, on high interior walls, on ledges with no ground footprint. Clowner's spot logic generalises — the good ones set up a genuine crossfire that guarantees damage, are hard to kill without the enemy spending resources, and can be placed quickly from a position close to your own team; if a spot fails any of those three tests, it isn't a good spot no matter how clever it looks. Concrete examples in that vein — Junkertown's cliff-edge gap on the main straight; the Dorado ledge covering main choke; the Hollywood second-point spot behind the wagon that peeks over it; Numbani second point, turret at Coast-side mega rather than on the green bus, because the bus is the first thing they see. Klenzer's dedicated map guides extend the same logic in depth on **Eichenwalde** — a bush turret on first point covering the archway and back line simultaneously, a wall-lodge spot wedged between two roof floors on the site brawl, and third-point turrets split by role (support/DPS-behind-cart, tall-tank, flanker-covering, point-holding) rather than one generic placement — and on **Blizzard World**, where the throughline is holding first-choke turrets from the hay bale and box high ground, then re-placing per point specifically to protect the bridge into second-point high ground and to punish flankers on the notoriously open third point.
- **Self-destruct while dead** to start the cooldown during your respawn walk.
- **Molten Core rapid-click** (0.016 s/ammo) to dump the entire ult before a Matrix can react.
- **Molten Core bounce** — orbs bounce off walls, so you can seed pools around a corner you can't see or get sightline on.
- **Overload through CC** — a transformation, not a buff; hooks, charges, boops and sleeps don't remove it.
- **Petal Platform turret** — Lifeweaver's platform carries your turret to height, in either placement order.
- **Audio cues:** the turret build-up, the turret's firing chirp, and the turret-destroyed callout are your free radar. A turret that starts firing on a flank is a positional read, not just damage — and enemies hear your turret too, so a burglar-alarm turret sometimes deters a flank it never shoots.

### Ult usage

2350 charge, and **damage into tanks contributes at 60%** (the same 40% tank tax every hero pays, not a Torbjörn exception) — so a Torbjörn who spends the fight pelting a Reinhardt's armor charges Molten Core roughly 40% slower than one who chips squishies. A turret that holds an off-angle for a full 10 s fight is ~480 damage ≈ 20% of your ultimate, which is the strongest argument for the covered off-angle turret over the meat shield. Kajor adds that an angled turret is more likely to hit health than shields, and he says that is what builds ult charge.

**Use it mid-fight, always.** Both Kajor's guides and Spilo agree, and the mechanics explain why: 0.592 s cast, 5.5 s of committed deployment, 10 s pool life, and no way to force anyone into the pools. Pressed at "3-2-1 go," it's kited around for free. Pressed once bodies are committed and the enemy is already engaged at a choke, the 190/290 DPS lands. The three best uses, in order:

1. **Zone the retreat, not the target.** Orbs land *behind* their front line so your team's push forces them backwards into pools. Corners and retreat paths, not feet.
2. **Deny power positions.** Pool the high ground or the flank they need, and their Genji/Echo/Pharah can't take it — or a Brigitte holding it has to split off and reroute. This is the use most people miss.
3. **Anti-dive self-zone.** Pool the floor around yourself so Winston/Genji/Tracer can't stand on you. Stack with Overload (free via Pre-Heated) and the turret and you become genuinely unpushable for 10 s.

**Hold it** when the enemy has a live D.Va Matrix, Sigma Grasp, Orisa Javelin Spin, Genji Deflect or Doomfist Power Matrix looking at you — or a Kiriko with Suzu, who cleanses the burn off whoever matters. **Bait it out of the enemy** by making the turret and yourself look like an easy dive: they commit, then you pool the floor. **It loses value** against mobile comps (everything just leaves), against Zenyatta's Transcendence (out-heals 190 DPS outright), and anywhere with two exits from the pooled area. Combo it with anything that pins: Zarya's Graviton, Sigma's Gravitic Flux, Reinhardt's Earthshatter, Ramattra's Annihilation, Mei's Blizzard — a rooted target in a 290-DPS armor-piercing pool dies with no further input from you.

### Learning path

**Drill first, in this order:** (1) Rivet Gun leading at 15–25 m in the aim trainer — this is the only hard mechanic in the kit and everything else is decision-making. Pre-aim at head height, lead 1.5 m at 20 m, fire at base cadence. (2) The hammer-reload habit until it's automatic. (3) Turret placement as a pre-fight routine: scout, then throw, ~4 s before contact, from cover, facing an off-angle.

**Three measurable benchmarks:**
1. **Deaths per 10 minutes under 6.7.** That is the current Counterwatch figure for the hero. If you're above it, review whether you're baby-sitting turrets or flanking.
2. **Primary-fire accuracy and damage split:** review whether you are relying on the shotgun outside close range.
3. **Turret uptime:** it should be alive and firing for the majority of every fight. Count re-places in a VOD rather than holding a turret that is doing nothing.

**The plateau** is Diamond, and it's the same wall twice. First, the hero stops carrying: opponents start banning or picking Pharah/Emre/Illari, and a 70 m/s projectile against players who strafe on reaction becomes a real accuracy problem rather than a free 70 damage. Second, the habits that won you Plat games — turret in a lane everyone knows, Overload as a reactive panic press, hammering a burning turret — get punished instantly. Breaking through means treating Torbjörn as a positional second anchor whose gun happens to matter: unusual turret angles, Overload spent proactively on a 6 s cycle with an exit, and honest recognition of the games where the correct Torbjörn play is to not play Torbjörn.

### Sources

- Overwatch Wiki — Torbjörn (abilities, exact stats, perks, hero options, full balance change log): https://overwatch.fandom.com/wiki/Torbj%C3%B6rn
- Overwatch Wiki — Hit points / Armor (armor's −7 per instance / 50% cap rule, hero HP table): https://overwatch.fandom.com/wiki/Hit_points
- Overwatch Wiki — D.Mon, Emre, Wuyang (matchup mechanics): https://overwatch.fandom.com/wiki/D.Mon · https://overwatch.fandom.com/wiki/Emre · https://overwatch.fandom.com/wiki/Wuyang
- counterwatch.gg — Torbjörn hero page (55.7% WR, 66,397 matches, per-rank and per-mode splits, counter ratings, duos, map win rates; retrieved 20 Sep 2026): https://www.counterwatch.gg/stats/overwatch/heroes/torbjorn
- counterwatch.gg — DPS tier list: https://www.counterwatch.gg/stats/overwatch/tier-list/dps · best one-tricks: https://www.counterwatch.gg/stats/overwatch/best-onetricks
- owperks.com — Torbjörn perk pick rates (Hammer Time 40% / Pre-Heated 60%; Anchor Bolts 83% / Overloaded Turret 17%): https://owperks.com/en/damages/torbjorn
- r/Competitiveoverwatch search via the anonymous Reddit feed backend (one call; historical threads only — nothing current enough to cite for the 2026 patch state)

**YouTube transcripts pulled** (saved under `transcripts/`):
- *Is Torb BETTER Than The Hitscans? | #1 Torb Guide* — **Kajor** (@kajor1), 5 Nov 2025 — breakdown of Cheeseburger, the highest-ranked Torbjörn one-trick in the West: early Overload, off-tank aggro model, turret-placement realism, crosshair-on-corner, ban priority. https://youtu.be/8lIH6afntNQ
- *TORB Guide | The BEST TORBJÖRN Guide In Overwatch 2* — **Kajor** — range-flexibility framing, three turret uses, Molten Core zoning, with guest input from Spilo and Top-500 Torbjörn main SeaGoblin. https://youtu.be/IIfC7zpGKhw
- *How to Play EVERY Hero in Overwatch 2 (ADVANCED Guide)* — **Kajor**, Torbjörn section — same material in its mega-guide form. https://youtu.be/GhecOC7GkAM
- *Masters Torbjorn Coaching (ANGLE MAX)* — **Spilo Coaching**, 16 Jul 2025 — crosshair at head height, "scout first then turret," slowing fire rate under Overload, the three turret archetypes. https://youtu.be/Fy6n5gvYTjY
- *I Spent 50 Hours Learning Torbjörn To Prove He's The EASIEST Hero in Overwatch 2* — **yeatle**, 7 Feb 2025 — proactive vs reactive Overload, armor/damage-reduction reasoning, hammer usage. https://youtu.be/-eAPkujhyQg
- *EDUCATIONAL Unranked to GM TORBJORN Overwatch 2 GUIDE* — **ChoiceOW** — hammer auto-reload tech, turret-spot decision commentary, anti-dive placement. https://youtu.be/ekFbcsjXFy8
- *9 Broken Torbjörn Turret Spots! (Overwatch 2)* — **Clowner** — concrete per-map turret geometry. https://youtu.be/M4f31SK5ZyM
- Torbjörn turret-spot guide, Eichenwalde — **Klenzer** — bush turret on first point covering the archway and back line, the wall-lodge spot wedged between two roof floors on the site brawl, and per-role third-point turret placements (support/DPS-behind-cart, tall-tank, flanker-covering, point-holding). Saved as `torbjorn-klenzer-eichenwalde.txt`.
- Torbjörn turret-spot guide, Blizzard World — **Klenzer** — first-choke high-ground turrets from the hay bale and box, per-point re-placement to protect the bridge into second-point high ground, and turret positioning to punish flankers on the open third point. Saved as `torbjorn-klenzer-blizzardworld.txt`.

Creator numbers quoted from the older guides (turret 3 s build / 10 s flat cooldown, hammer 55 damage, Molten Core 160/250 DPS, Overload 5 s, the removed Fully Loaded ammo perk) are **superseded** by the current values in the Kit table above; where they conflict, the wiki values and the Sept 2026 patch state govern.
