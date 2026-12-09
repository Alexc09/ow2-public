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

Projectile radius on both hitscan tools is 0.04 m (global cut from 0.07 m on 6 Oct 2026) — Execution's was 0.17 m until the 25 June 2026 hotfix cut it to match her primary. Knockback on any bike hit is a fixed **10 m/s speed**, not a distance, so a target counter-strafing into it barely moves.

Non-obvious rules that decide fights:

- **Execution's charge only tightens spread. Damage is identical at 0 s and 2.0 s.** Minimum spread lands at 0.7 s; the charge auto-fires 1.3 s later. Charging at contact range is pure exposure for zero gain.
- **Evade does not interrupt an Execution charge, and can be used while reloading.** This is the hero's central combo primitive.
- **Quick melee, Joyride, Satsuriku Spree, EMP hack, stun and sleep all interrupt the charge and eat the 5 s cooldown.** Melee cannot *start* a dash but can be used immediately after one starts.
- **Both hitscan tools are blocked by barriers, Defense Matrix / Kinetic Grasp, and Deflect.** The bike is a *strong projectile*: barriers stop it, matrices and Deflect do not.
- **Joyride's explosion is `fixed`** — unaffected by Amplification Matrix, though the impact portion still takes damage boosts.
- **Intercepting Joyride does not delete the bike, it launches it.** Stun, sleep, hinder and displace dismount Shion and send the bike forward anyway. **An EMP hack removes the bike outright.** Life Grip dismounts on the ground and *deletes* the bike if you are airborne.
- **While riding, the bike is part of her hitbox** — a straight-line ride is a free Ana sleep.
- **Ulting while riding launches the bike along the ground for free. Ulting during aerial targeting deletes it.** Never do the second one.
- **Satsuriku Spree is a transformation**: displace, EMP hack, sleep and stun do not end it. A hack from EMP temporarily disables both burst inputs. **Hinder downgrades Rush-Burst to stationary Burst**, stripping the repositioning that is the entire point.
- **The ult is not true AoE.** Each burst fires 4 damage instances over 0.4 s at every *player and deployable* in line of sight; a body in front blocks shots aimed at targets behind it. Barriers block the shots but do not prevent target acquisition. Each instance is armor-reduced individually.
- Primary fire, melee and all other abilities are disabled for the ult's full duration, with a −50% move speed penalty during each burst. She has zero mitigation for six seconds.

### Perks

**Minor — X Machina (90% pick, owperks.com):** Execution deals +20% to targets below half health — 140 → **168**, or 280 → **336** on a full crit. It re-evaluates mid-volley: pellets that drop the target under 50% cause later pellets in the same volley to land amplified. **Minor — Survival Instinct (new 6 Oct 2026, replaced Rapid Reload; no pick data yet):** Evade's overhealth lasts 1 s longer.

Take X Machina by default: its +28 lands precisely on the finishing input in every duel you win (the 90% pick was measured against the replaced Rapid Reload). Survival Instinct is the survivability pick Blizzard aimed at aggressive play: Evade's 75 overhealth normally lasts 1.2 s in total, so the extra second more than doubles how long it covers you after a dash-in.

**Major — Faces of Death (69%):** grants Recon (3.5 s reveal on sub-half targets you damage), Specialist (1.5× reload for 3 s after an elim), and Sharpshooter (crits reduce **movement** cooldowns by 0.75% of damage dealt). Confirmed to apply to **both Evade and Joyride**. Values: Kira Pistols headshot **0.525 s**, Execution **0.15 s per pellet**, **2.1 s** for a full 14-pellet crit volley. **Major — Refuel (31%):** Joyride instantly restores 50 HP and 20 HP/s while riding — up to ~130 over a full 4 s ride, plus roughly 30 more from an aerial launch. Refuel's self-heal **generates ultimate charge**; the Flanker health-pack bonus explicitly does not.

Decision rule: **Faces of Death by default**, and it is not close in a realistic duel. Three pistol crits plus a tightened Execution landing 6 crit pellets is 1.575 + 0.9 = **2.475 s off both movement cooldowns**, turning a 6 s Evade into ~3.5 s and clipping a sixth off the bike. A full 18-round magazine of headshots is 9.45 s — more than Evade's entire cooldown twice over. **Switch to Refuel when the crits aren't there**: enemy D.Va (Defense Matrix eats the bullets that would pay the cooldown), armor-stacked or shield comps (Sharpshooter reduction on an armored tank headshot falls to roughly a third of a second), Torbjörn/Symmetra deployable clutter, or when you are flanking far enough out that no support can reach you and 130 HP per bike is the only healing you will see.

### Damage breakpoints

Kira Pistols: **5 body shots = 175 exactly. 6 = 210. 7 = 245 (leaves a 250 alive at 5).** 8 body shots = 280 and takes 1.75 s. Headshot lanes: 2 crits + 1 body = 175; 3 crits = 210; 3 crits + 2 body = 280.

Execution finishes:
- **140 + 2 body (70) = 210** → kills 200. Total time ≈ 0.4 s cast + 0.5 s.
- **140 + 3 body = 245** → kills 225, leaves a 250 at 5 HP. The single most common Shion misplay.
- **140 + 4 body (140) = 280**, or **140 + 2 crits = 280** → kills 250 in two pistol shots.
- **X Machina 168 + 3 body = 273** → kills 250. **168 + 1 body = 203** → kills 200.
- **Full-crit Execution = 280 (336 with X Machina)** one-shots any 250 HP hero. Only realistic inside ~5 m with a tightened volley on a stationary or stunned target.

Bike combos — note the **14 July 2026** nerf dropped ride impact 60 → 30, so the widely repeated "bump + launch = 190" is stale:
- **Bump (30) + ground launch (130) = 160**; + Execution (140) = **300**; or + 3 body = **265**. Both kill 250 through chip healing.
- **Ground launch alone (130) puts a 250 HP hero under half**, arming X Machina: **130 + 168 = 298.**

The global −30% anti-heal on non-tanks does most of its work on the trades you *don't* immediately win: a Kiriko healing a 250 target off your 245 gets 70% of her output, so the two extra pistol shots you need arrive before she closes the gap. It applies from any damage instance, including the bike's explosion — clipping a retreating target with the bike before you disengage is worth doing purely to tax their reset.

Into tanks, express it as **~2.9 body shots per 100 HP, ~1.4 crits per 100**. Do not open on armor with Execution: 14 separate 10-damage instances means armor taxes every single one, which is why the volley's effective damage collapses against armored tanks while the pistols lose far less. Same arithmetic kills the ult into armor — 4 instances per burst, each reduced. And remember tank damage returns **40% less ult and perk progress**; farming the tank is the slowest possible route to 2400.

### Macro playstyle

The consensus advice — "she's a flanker, so flank" — is wrong as a default, and pro footage says so directly. Shion is one of very few flankers whose guns hold a genuine mid-range angle, so her position is a function of team shape, not of her sub-role:

- **No other ranged damage on your team → hold the front/side angle and be the damage.** You are the main DPS by default.
- **A real hitscan on your team (Freja, Ashe, Cassidy) → flank.** They hold the sightline; you convert the split.
- **Your side-lane support decides how deep you can go.** Kiriko is far better than Lúcio for this: a Swift Step into your 1v1 flips it outright, and Suzu cleanses the sleep/EMP hack that would otherwise delete your bike. If both supports are glued to the tank, your off-angle is a 1v2 and you should be frontlining.

**Only flank a punishable backline.** Open space, large hitboxes and no instant-cast peel (Bastion, Torbjörn) is punishable. A clumped backline in a tight room with a stun available is not — and matching the enemy Flanker on the front line there is the higher-EV play even though it feels passive.

**Time the flank to your tank's engage, never before it.** Taking the angle early lets the enemy support and enemy flanker clear you out; when your tank finally commits, the fight is 5v4 in their favour. This is the single most common reason a Shion with good aim loses games.

**Ants' framing is useful for the "is she a Tracer clone" question**: she isn't. Tracer's game plan is harassment — poke and reposition until the enemy makes a mistake. Shion's kit is built around **one continuous combo with almost zero room for hesitation**: dash in, pistol burst, Execution, finish, bike out, repeat. Commit correctly and it snowballs; commit with a gap in your mechanics and you die mid-animation with no bail-out, unlike Tracer who can always just Blink away between pokes. The practical takeaway matches the corner-timing rule above: she rewards constant close-to-mid engagements chained together, not long-range holding-an-angle play — Ants is explicit that treating her like Soldier (standing in the open, taking long fights) throws away her entire identity.

**Play off the corner, not on it.** Standing on the corner means one enemy rotation clears your angle. Standing a beat behind it means they have to commit to find you, and Evade covers the retreat.

**Ult economy:** 2400, charged fastest off supports and DPS. Evade's 75 overhealth also gives enemies **50% less ult charge** for damage absorbed into it — dashing *into* predictable incoming chip is a real defensive economy play, not just a mobility one.

**Stagger discipline:** Joyride's +263.4% move speed makes her the fastest DPS in the game back to a lost fight, which makes staggering more tempting, not less. Rule: if you still have Joyride after a lost fight, take a health pack (125 small / 300 large as a Flanker) and reset with the team. If Joyride *and* Evade are gone, walk to spawn — you have 250 HP and no way out.

### Micro playstyle

**Aim:** 4 shots/s is a 0.25 s cadence. That is a flicking weapon, not a tracking weapon — closer to a double-speed Cassidy than to Soldier. Reset the crosshair onto the head between shots rather than dragging it across the target.

**The core sequence — charge-dash-release:** hold Execution → Evade through the doorway or around the corner → release on arrival. Evade does not interrupt the charge, so you cross 8 m at 20 m/s with a tightened volley already loaded and arrive with 75 overhealth. This is the only reliable way to land a point-blank tightened Execution on a mobile target.

**Bike entry:** dismount-launch is faster to get your gun back out and safer; jump-launch is slower but you aim the bike, so it is more accurate at range. In enclosed space, dismount. For high ground, hold the aerial launch — the jump gains extra height and you can drift laterally at walking speed for up to 1.5 s.

**Reload discipline:** never reload standing. Joyride reloads you after 1.5 s of riding (aerial targeting time does *not* count toward it), the ult reloads instantly on activation, and Evade covers a manual reload. With 18 rounds and 140 DPS you run dry in 4.5 s of continuous fire — plan the refill around the bike, not around a lull.

**Hero settings worth changing:** *Toggle Execution* (default off, fires on release) — switch to On if you want to hold a charge while repositioning without keeping a finger down; leave off for reactive taps. *Relative steering sensitivity during Joyride* (0–200%) — lower it if you over-rotate on entry. The Execution crosshair displays live spread while charging; use it in the practice range to internalise where 0.7 s is.

### What to DO

- Open long flanks with Joyride, short ones with Execution. Distance decides, not habit.
- Hold Execution for 0.7 s at 8–15 m. Tap it uncharged at contact range and into large hitboxes.
- Use the bike as a 130-damage projectile with knockback and a free reload, not just as a taxi.
- Bike into a target to drop them below half, *then* Execution with X Machina for 298.
- Dash into unavoidable chip damage to eat it on overhealth and deny ult charge.
- Announce which side you are taking so your supports can hold a position that sees it.
- Line enemies up before each ult burst so the front body absorbs the shots meant for the people behind.

### What to AVOID

- **Flanking on cooldown.** Flank when the backline is punishable and when your tank is committing — otherwise hold the front.
- **Opening a tank fight with Execution.** Fourteen 10-damage instances is the worst possible shape against armor.
- **The 190 bike combo.** It has been 160 since 14 July 2026.
- **Charging Execution at point blank.** The 0.7 s buys spread you don't need and exposure you can't afford.
- **Greeding the third ult rush for damage.** Use it to leave. Disciplined Shions end Satsuriku Spree by dashing out; undisciplined ones die with 0.5 s left on the bar.
- **Ulting into a Reinhardt shield or a turret nest.** Barriers block the shots without preventing lock-on, and every deployable in range soaks a share of them.
- **Ulting out of an aerial bike launch.** It deletes the bike.
- **Duelling inside Defense Matrix.** Both of your hitscan tools are eaten and Faces of Death stops paying out.

### Matchups

**You beat** (Counterwatch counter score in your favour): **Reaper +5.3** — he has to close to shotgun range through 140 DPS of hitscan, and Evade's 8 m at 20 m/s outruns his Shadow Step commitment. **Tracer +5.3** — 175 HP against Execution + one body shot, or a bike launch plus a pistol shot; she cannot trade with a hero who has a 140-burst on a 5 s cooldown. **Mercy +4.6** and **Pharah +5.0 / Echo +5.0** — hitscan with a ×2 crit multiplier, plus a bike that reaches high ground they thought was safe.

**You lose to: D.Va (+12.0 against you — by far her hardest matchup).** Defense Matrix eats Kira Pistols *and* Execution, which simultaneously deletes your damage and starves Faces of Death of the crits that pay your cooldowns; Micro Missiles plus boosters burst 250 HP faster than you can burst her 675. **Illari (+5.7, a counterwatch rating only; no creator or player thread discusses it)**: pylon sustain outlasts your burst window, Outburst breaks your dash-in timing, and her hitscan wins past your 20 m falloff. **Cassidy**: Shion players rank him top 3, because he out-ranges you and Flashbang knocks you off the bike for a two-tap; duel him only once Flashbang is spent (counterwatch has it even at −0.3). **Torbjörn (+3.6)** — the turret tracks you through Evade and, worse, your ult's lock-on wastes shots on it as a valid deployable target. **Vendetta (+5.8)** and **Anran (+4.4)** are counterwatch ratings only: Kajor's pro footage shows Shion punishing the Vendetta engage with a 130-damage bike hit into Execution, and Salty Phish beats Anran by waiting out Inferno Rush and then landing Execution.

**Tanks generally:** most dive tanks are fine to ignore, since they leave and your damage on them is 40% devalued for ult charge anyway. The exceptions Shion players name: **Roadhog**, whose Chain Hook pulls you off the bike mid-ride so you are "very easy to one shot" on landing (Cyx; provisional: pre-rework source, the hook now stuns 0.3 s and leaves you 4.5 m away), and **Winston** and **Sigma**, which players report as among the hardest to play into (a champion Shion on Sigma: "won't give me any space to work with"). Barrier tanks (Reinhardt, Sigma, Ramattra) blank both hitscan tools but not the bike, so the bike becomes your only reliable way through a held shield. Armor-heavy tanks tax Execution disproportionately; shoot them with pistols or don't.

**Supports who ruin you:** Illari (above); Ana, because a sleep on a straight-line bike ride is free and her anti-nade turns your 245 into a non-kill; Kiriko is not a counter: Kajor shows a Satsuriku Spree forcing Suzu and still winning the fight, and counterwatch has her at −4.5. Brigitte is a counterwatch rating only (+2.6), and stuns do not end Satsuriku Spree.

### Synergies

**Tank — Doomfist (+0.9%, best-rated partner).** Both dive on omnidirectional mobility, and a Rocket Punch wall-slam is the one reliable setup for a full-crit tightened Execution on a stationary target: 280, or 336 with X Machina. **Winston (+0.6%)** and **D.Va (+0.7%)** both give you the single thing you lack — cover during Satsuriku Spree's six seconds with zero mitigation.

**Damage — Echo (+0.8%).** Recon reveal plus her own flight covers your off-angle, and Duplicate off your kit is a real ult option. **Cassidy (+0.6%)** and any Sharpshooter is the structurally correct partner: they hold the long angle so you are free to split.

**Support — Brigitte (+0.7%, best-rated).** Repair Pack and Inspire refill the 250 HP you spend on every entry; Rally overhealth patches the ult hole. **Lúcio (+0.4%)** — you are stuck at base 5.5 m/s and Amp It Up is the closest thing to a defensive cooldown during your ult. **Ana** is the premium ult combo (Nano + Spree one-shots most non-tanks and supplies damage reduction); **Wuyang's Tidal Blast** does the same job and is trivially delivered by the three rushes. **Kiriko** is the best *positional* support: Swift Step into your duel converts a 1v1 into a 2v1 without her committing early.

**Anti-synergies on your own team:** a second pure Flanker with no hitscan means nobody holds the mid-range angle and your team plays the front 3v5. **Mercy** is a bad pocket — you leave her line of sight every 6 s via Evade and every 15 s via Joyride. **Lifeweaver** is actively dangerous: a well-meaning Life Grip dismounts your bike on the ground, **deletes it outright if you are airborne**, and its grace period downgrades Rush-Burst into a stationary Burst mid-ultimate.

### Maps

By mode: **Flashpoint 50.4%**, **Push 50.4%**, **Control 49.9%**, **Escort 49.2%**, **Hybrid 48.8%**. The pattern is map size and route count. Large multi-objective maps let Joyride convert distance into tempo and give her losing fights that don't cost the whole map; choke-gated attack maps make her walk 250 HP into a held sightline.

**Best: Oasis (51.2%).** Three stages of wide rooftops, parallel side buildings and dense health packs that the Flanker passive upgrades to 125/300 — City Center's rooftop ring and University's side balconies are bike-accessible via aerial launch and give off-angles that don't cross the enemy's main sightline. **Esperança (51.1%)**, **Suravasa (50.9%)**, **New Queen Street (50.4%)** and **Colosseo (50.2%)** reward the same thing: long rotations between objectives where a 4 s bike ride beats everyone else's reset.

**Worst: Eichenwalde (48.3%), Rialto (48.2%), King's Row (48.1%).** All three are tight, choke-first Escort/Hybrid maps where the flank routes are long, narrow and well-covered, and where the defender's high ground looks directly down the only approach. On King's Row first point especially, the only real flank is the left alley and every competent defence watches it — frontline with the team and use the bike laterally between the two statue-side angles instead.

**Control** rewards her most in one specific way: environmental kills. The bike's fixed 10 m/s knockback plus the ult's rush displacement make Lijiang Night Market and Control Center, Ilios Well and Nepal Village genuine bike-boop maps — 130 damage *and* a ledge is a free pick. **Push** wants you on the catwalks and side buildings flanking the robot, using Joyride for the long walk-back after a bad trade. **Flashpoint** is the mode where staggering is least punishing and rotation speed matters most, which is exactly her profile.

### Tricks & tech

- **Charge-and-dash** is the whole hero: hold Execution → Evade → release at contact. Dash does not interrupt the charge, and also covers a reload.
- **Aerial bike launch as a jump** — the launch grants extra upward travel, reaching high grounds otherwise inaccessible without a boost.
- **Getting stunned still launches your bike.** Stun, sleep, hinder and displace during Joyride dismount you *and send the bike forward* — bait it deliberately when you were going to launch anyway. An EMP hack is the exception and removes the bike entirely.
- **Ult-while-riding** is a free ground launch on top of activation — you keep the bike's damage and get the reload. **Ult-into-Evade** cancels the dash midway but **you keep the 75 overhealth**.
- **Body-blocking with the ult's lock-on:** align yourself so an enemy stands between you and their teammates; shots aimed at rear targets hit the front one instead. This is how a single burst kills a non-tank outright.
- **Bike separation:** the 10 m/s knockback interrupts a Roadhog hook chain or a Reinhardt charge — a bike into a charging Rein can loop him into a wall.
- **The bike is her setup, not just her damage.** Ants' point: most DPS heroes need a teammate's engage or a specific angle to "get in" on a backline; Shion carries her own gap-closer, so she can appear from a direction the enemy wasn't watching and repeatedly change which angle she pressures faster than the enemy can rotate to answer.
- Bind quick melee away from anything you mash: it silently cancels an Execution charge and burns the cooldown.

### Ult usage

2400 charge, earned off non-tanks — tank damage returns 40% less. It is a **push-an-advantage** ultimate, not an engage. The correct triggers are: you are already a body up; the enemy's defensive ultimate has just been spent (or you want to force it); or the enemy backline is caught in open space. The wrong trigger is "it's up and the fight started."

It loses value against barriers (shots blocked, targets still acquired), armor (4 reduced instances per burst), deployable clutter (turrets and traps soak lock-ons), and hinder (Rush-Burst becomes a stationary Burst, and you are a −50% move speed target with no abilities). An EMP hack disables the inputs but does not end it — wait it out rather than panicking into a wall.

**The discipline rule: spend the third rush on the exit.** Two bursts of value and a clean disengage beats three bursts and a death every time, because dying with the ult spent hands the enemy the next fight on top of this one.

### Learning path

Drill, in order: (1) Execution's 0.7 s minimum-spread point using the live spread crosshair in the practice range, until you release at 0.7 s reflexively rather than holding to the 2.0 s auto-fire. (2) The charge-dash-release sequence against a moving bot, until the release lands within 0.2 s of dash arrival. (3) The bike chain — bump 30 → dismount launch 130 → Execution 140 = 300 — as one motor sequence.

Three measurable benchmarks:
1. **Kira Pistols critical hit rate ≥ 35%** across a session. At 35% on a full magazine you bank 6.3 crits = 3.3 s of Faces of Death cooldown reduction per reload cycle, which is what makes the perk mathematically correct.
2. **Deaths per 10 minutes ≤ 7.8** — the DPS role average. Shion's population sits at 8.1; beating the role average on the hero with the worst average is the real skill gate.
3. **Kills per 10 ≥ 18 while damage per 10 stays near 8,000.** The failure mode is inflating damage with chip you never convert.

The plateau is almost always the same: mechanically capable players who flank on cooldown, take the angle before their tank commits, get cleared, and hand the enemy a 5v4. The fix is not aim. It is asking two questions before every entry — *is their backline actually punishable right now, and is my tank already committing?* — and frontlining when either answer is no.

### Sources

- Overwatch Wiki — Shion: https://overwatch.fandom.com/wiki/Shion (all kit numbers, perk values, interaction rules, balance log for 25 Jun and 14 Jul 2026); Sub-Roles: https://overwatch.fandom.com/wiki/Sub-Roles
- Counterwatch.gg — Shion hero page (win rate, tier, per-10 stats, rank/mode/map splits, counters): https://www.counterwatch.gg/stats/overwatch/heroes/shion · best duos: https://www.counterwatch.gg/stats/overwatch/best-duos/shion · S4 tier list: https://www.counterwatch.gg/stats/overwatch/tier-list
- owperks.com — Shion perk pick rates: https://owperks.com/en/damages/shion
- YouTube — **"How Pros Are Abusing SHION…(It's Bad.)"**, channel **Kajor** (@kajor1), video `z7vh8Oxwu-U` — pro VOD analysis (Proper, Probe, Chronic, Zer, Stalker, Zomba); flank-vs-frontline decision framework, perk consensus, ult discipline, angle-clearing timing.
- YouTube — **"Overwatch - EVERY SHION ABILITY | Full Breakdown Guide & Tips"**, channel **KarQ**, video `KFITVde39Y0` — ability breakdown, mythbusting on barrier/matrix/Deflect interactions, bike hitbox, Faces of Death confirmation on both movement abilities.
- YouTube — **"I Tried Overwatch's NEWEST Hero Shion"**, channel **Flats**, video `SYe63zr28nE` — day-one hands-on: bike launch inputs, ult stationary-vs-rush behaviour, Nano combo, Rein charge interrupt.
- YouTube — **"The BEST Shion Guide to Improve Your Rank | A Top 500's Guide"**, channel **Ants**, video `abv0X0STqeI` — Top-500 specialist guide; Tracer-comparison framing (harassment vs. one continuous zero-hesitation combo), bike-as-self-sufficient-engage thesis, corridor/isolated-fight strength, range-dependency weakness. *Note: this video's auto-captions mislabel Shion as "Sombra" throughout — content is unambiguously about Shion (motorbike, Execution, momentum-hero framing match no other hero); used only for the substance, cross-checked against the wiki/KarQ breakdown.*
- r/Competitiveoverwatch via the reddit-reading skill — "Shion's Execution projectile size nerf visualised at max spread", "Shion hero settings is quite useful" (dynamic Execution crosshair), "Does Shion not just hard counter Tracer?", "Why has Shion's winrate plummeted?".
