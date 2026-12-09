## Illari

**Sub-role:** Survivor. **Archetype:** poke — a hitscan damage-dealer with outsourced healing. **Healing profile:** conditional and bimodal — a passive 50 HPS drone that does the bulk of the work, plus a 115 HPS burst beam that can only run for three seconds at a time. **Standing:** 50.1% win rate across 66,780 tracked 5v5 matches, all ranks, tier B, last updated 2 Oct 2026 (Counterwatch). Per 10 minutes she posts 4,288 damage against a 3,702 support average and 7,538 healing against a 7,906 average.

### Kit — exact numbers

| Ability | Numbers | Mechanical rules that matter |
|---|---|---|
| **Survivor passive** | Global regen starts immediately after a movement ability; minimum 0.25 s | Base regen is 10 HP/s + 5% max HP = **22.5 HP/s** at Illari's 250 HP. The old support role passive is gone, so everyone else waits the full **6 s** after last damage. Outburst deletes that 6 s timer. |
| **Solar Rifle (primary)** | 75 max charge / 25 min; ×1.5 headshot (112.5); falloff **30 → 50 m**, decaying to 22.5 (max) / 7.5 (min); 0.65 s charge + 0.25 s recovery = 1.11 shots/s; 14 ammo; 1.5 s reload; projectile radius 0.04 m since 6 Oct 2026, 0.07 before (global hitscan bonus only — base size was cut to 0 on 12 May 2026); DPS 77.7 firing, 68 with reload | Hitscan, so Defense Matrix / Kinetic Grasp absorb it and Deflect returns it; barriers block it. "Lesser critical" — it ignores the Bruiser crit-damage resistance. Charge **continues through** secondary fire, quick melee, abilities and Captive Sun (patch-confirmed Jan 2024 / Mar 2025); only reloading costs you a cycle. Spam-firing at min charge is a DPS *loss*: 40 DPS vs 77.7. |
| **Solar Rifle (secondary)** | **115 healing/s**, 20 m range, no headshots; cost 33.3%/s, regen 35%/s after a **0.6 s** delay; ~**3 s** of continuous beam per full bar; full recharge ≈ 2.9 s of regen (the wiki's legacy "2.3 s" predates the 43 → 35 regen nerf of 10 Feb 2026) | Beam keyword: ignores projectile-negation, cannot crit. Channel — ends on Displace / EMP hack / Sleep / Stun. **Overheat penalty:** empty the bar and you eat an extra 0.4 s before regen even starts *and* cannot use it again until 100% full — roughly a **3.9 s** dead window versus ~0.6 s if you release with a sliver left. Captive Sun instantly refills it and clears overheat. |
| **Healing Pylon (E)** | **75 HP + 50 shields = 125 effective**; 40 healing per 0.45 s pulse to allies (**50 HPS**), 20 per pulse to Illari (25 HPS); 1.25 pulses/s; 15 m heal radius; 15 m throw range, 25 m/s arcing projectile; 0.08 + 0.8 s cast, **1.3 s build**; cooldown **7 s** on manual recall, **14 s** if destroyed after taking damage | Auto-targets the **lowest-HP-percentage** ally in range, so it chases squishies, not full tanks. Cooldown starts on activation, so you can hot-swap a healthy pylon for free after 7 s without destroying it. **The 3-second rule:** once it takes any damage you cannot redeploy for 3 s, and destroying it inside that window (enemy *or* your own Interact) triggers the 14 s cooldown, timed from destruction. The 50 shields regen 30/s after 3 s undamaged — chip damage that doesn't kill it heals back. Its *deployment* projectile ignores barriers, DM, Kinetic Grasp, Javelin Spin, Power Matrix, Kekkai Sanctuary and Deflect; the **healing projectiles it fires do not** — they need line of sight and can be eaten or blocked. Sombra's Hotfix disables it for 10 s (damaging her during the cast cancels it). Torbjörn turret, Symmetra turret and B.O.B. will target it. It has hero collision and blocks bullets. Mei's Ice Wall/Cryo-Freeze/Blizzard freeze it; a payload or Push barricade crushes it; Symmetra's Teleporter moves it. If it dies while Illari is dead, the 14 s resets on respawn — **but not if Mercy resurrects you.** |
| **Outburst (Shift)** | 25 damage, 8 m radius, **8 s** cooldown; 0.2 + 0.9 s cast; 18.4 m/s with directional input uncharged, 13.5 m/s vertical-biased when charged with no input; 8 m knockback at 18.7 m/s | Evasive — passes through enemy heroes. Ignores barriers for the knockback, so it displaces a shielding Rein or Sigma. Silenced by Hinder, cancelled by Displace/EMP hack/Sleep/Stun. Max height = jump, release WASD, then **hold** Shift before the jump apex; tapping gives you distance instead. |
| **Captive Sun (Q)** | **2,975** ult cost. 5 direct / 50 splash / **160 → 120** Sunstruck explosion (25% falloff from 1 m to 5 m). Launch 0 + 1.2 s, then 4 s to fire the ball (auto-fires at timeout); flight 5.2 s, +45% move speed, −50% knockback taken. Projectile 30 m/s, 0.45 m radius, 10 m impact radius. Slow −40% decaying to 0 over 6 s; Sunstruck mark 6 s; explosion delay 0.8 s | **Sunstruck threshold: 90 damage after reductions**, or a kill. Captive Sun's own direct/splash does *not* count toward it — but another player's Sunstruck explosion does, which is the entire chain mechanic. The ball pierces heroes and only detonates on shields, terrain or terrain-like objects (its environment collision size is 0 m — the *centre* must hit geometry). Channel: stun, EMP or knockdown during the cast eats the ult entirely. Rooted/Hindered grounds the flight without cancelling it. The projectile is eaten by DM, Kinetic Grasp, Javelin Spin, Power Matrix, Kekkai Sanctuary and reflected by Deflect — splash and the Sunstruck explosion are not. Amp Matrix boosts the direct/splash only. The mark is stripped by Suzu, Zarya bubble, Transcendence, Call Mech and phase-outs, **but once Sunstruck has actually triggered the explosion happens regardless** — and Kiriko/Sombra who teleport out carry the bomb to their destination. |

### Perks

**Minor — Rapid Construction (28% pick; 23% at Master):** build time 1.3 s → 0.33 s, cooldown 7 → 5 s and 14 → 12 s. **Summer Solstice (72%; 77% at Master):** +3 s flight (8.2 s total), +20% flight speed (+65% move), +20% attack speed during Captive Sun — max-charge DPS 77.7 → 93.24.

**Major — Sunburn (88%; 93% at Master):** Outburst ignites for 50 over 3 s (16.67/s). **Solar Flare (12%; 7%):** primary-fire while beaming heals every ally in a 40° / 20 m / ±3 m cone for a flat 100, on a 10 s cooldown, no longer costing resource (10 Feb 2026) — it only requires *any* energy remaining.

**Decision rules.** Summer Solstice is the default and the pick rate is correct: her ult's failure mode is "I fired it and nobody took the 90", and +20% attack speed plus three extra seconds airborne means you convert your own marks. Take Rapid Construction instead when the pylon is dying every fight anyway — enemy Junkrat/Pharah/Torb turret/Sombra, or a mobile comp where you relocate constantly; a 5 s cooldown plus near-instant build turns the pylon from a placement commitment into a per-duel consumable. Sunburn is close to mandatory: 50 armor-ignoring DoT welded onto your self-peel button converts "I escaped" into "I won", and it turns a body shot into a 125-damage combo. Take Solar Flare only into genuinely stacked brawl (Rein/Ram/Mauga ball of five) where a 100-HP cone heal on 10 s beats 50 chip damage, or when the enemy has no flankers at all and Sunburn has nothing to bite.

### Healing & damage math

Raw ceiling is 115 (beam) + 50 (pylon) = **165 HPS**. Under the global anti-heal that is **115.5 HPS on a non-tank being shot** and **140 HPS on a tank being shot** — and that only holds for three seconds. A full beam bar is **345 raw healing / ~241 into a shot squishy / ~293 into a shot tank**, and then you have a ~3.9 s hole if you overheat it, ~0.6 s if you feather it. Concretely: you cannot sustain a focused tank. You can undo one burst on them and you must then let your co-support carry the next four seconds. The pylon alone is 35 effective HPS on a squishy under anti-heal — that is not "healing", it is attrition insurance that lets flankers and off-anglers stay out without walking home.

Damage breakpoints, all at ≤30 m and full charge (0.9 s per shot):
- Head + head = **225** — not lethal into 250; add quick melee (40) or a Sunburn tick.
- Head + body = 187.5. Body ×3 = 225 (2.7 s).
- **With Sunburn:** body + burn = 125, head + burn = 162.5, head + head + burn = 275 — the two-shot kill on a 250 HP squishy, and the burn ignores armor.
- Sunstruck arming: one headshot (112.5) arms it; one body shot (75) does **not**. Two body shots do. Captive Sun splash (50) + any headshot = arm + explosion = 50 + 112.5 + 160 = **322.5**.
- Beyond falloff the hero stops existing offensively: at 50 m a full-charge headshot is 33.75. Three of them is 101 damage over 2.7 s. On Junkertown or Circuit Royal long lanes you are a healer with a rifle, not a threat.

**Duel philosophy — "break their armor."** Paz's framing, borrowed explicitly from battle-royale language: you don't need to kill a squishy outright to win the exchange. A single headshot into a 175 HP Tracer forces a recall or a disengage even without a kill — she's out of the fight for several seconds either way, which is functionally the same value as a pick without the risk of chasing a low-HP target into her team. The mistake this corrects is chasing kill confirmations for the scoreboard pop: land the burst, take the disengage as a win, and rotate onto the next angle instead of committing further for a guaranteed kill you don't structurally need.

Ult economy: 2,975, and healing tanks generates **40% less** ult charge. Damage is your fastest charge path, which is not a personality trait, it is arithmetic. Survivors do **not** get the Tactician overflow rule — excess charge past 100% is simply lost, so hold Captive Sun with intent, not forever.

### Macro playstyle

Illari's job is to hold an off-angle, not to stand behind the tank. The reason is structural: the pylon covers a 15 m sphere of automated healing, and your beam only matters in three-second emergencies, so being within beam range of your tank at all times buys almost nothing while costing you every crossfire angle in the map. Place the pylon where your team is, then stand somewhere else that looks at the same fight from a second axis. That is the whole hero.

**Paz's framing (top-500 Illari, comprehensive guide): "a DPS that happens to heal, rather than a support that happens to DPS."** The practical rule that falls out of it: your rifle should almost never touch an enemy barrier. Unlike Zenyatta, Illari's output is not consistent chip damage over the whole fight — it is short bursts of high-value damage — so main-tank shield poke is close to the worst possible use of a charged shot. Redirect every charge onto a better target: a backline support, a DPS mid-duel, or even an immortality field, Torbjörn turret, or enemy pylon, which are all more valuable uses of a headshot than a barrier that just regenerates the damage away. This is also why she pairs poorly with Rush-style dive comps (Reaper, Lúcio-led pushes): she needs time on an angle to be effective, and a comp that wants to crash forward immediately denies her that time.

Position by four checks before you commit: cover you can reach in under one Outburst, line of sight to both the enemy and your own team, enough distance from flank entrances to react, and a pre-planned rotation to the next position when the fight moves. Your rifle wants 15–30 m — inside falloff, outside dive range.

How aggressive you go is a function of your co-support, and it resolves cleanly. With Ana or Baptiste — supports who hold ground and heal on demand but cannot peel — you can take the deep angle; they cover the tank. With Zenyatta, Mercy, Kiriko, Lifeweaver or Lúcio — supports whose value is enabling *other* people's angles — you are the anchor, so play closer and let your damage come from crossfire on the main choke instead of a flank. Hard flanks are not automatically troll, but they need three conditions: late in the fight (attention committed to the front line), against a low-mobility enemy comp (no Tracer/Sombra/Doomfist to collapse on you), and with the pylon left behind for your team so you can throw a fresh one for yourself when you arrive.

First fight: pylon goes down *before* the engage, in a spot the enemy has to walk through the choke to even see. Won fights: reposition the pylon forward as your team takes space — a pylon on the old position is dead value. Lost fights: recall it manually (7 s) before it gets shot, then leave. Staggering yourself on Illari is uniquely expensive because you respawn with no pylon and no angle.

**Win-condition framing.** Paz's macro point: a "win condition" is the specific mechanism by which your team actually wins a given fight, and Illari's is almost always pre-fight pressure — landing damage on the enemy core *before* the fight officially breaks out so your team's frontline already has the advantage when it engages. This is harder on tight-sightline maps (King's Row) than open ones (New Queen Street, Circuit Royal), which is part of why her win rate skews toward open-map compositions where she gets more pre-fight reps on a target. Ranking up on Illari specifically means learning to identify, before every fight, which enemy your poke should be chipping in the ten seconds before contact — not just holding an angle passively and waiting for the fight to come to you.

### Micro playstyle

Target priority under pressure is enemy supports and DPS, in that order, and tanks only when they are the only thing you can hit or they are already Sunstruck. Your damage-per-cooldown into a tank is poor.

Cooldown sequencing when dove:
- **Winston:** Outburst *after* he lands and starts beaming — the knockback drags him out of his 5 m bubble, and the Survivor regen kicks on instantly. Do not pre-burst; his leap tracks.
- **Genji/Tracer/Doomfist:** hold Outburst until **after** the dash/blink/slam, or you just teleport yourself into their follow-up. Against Doomfist specifically the Outburst-after-Slam line both disrupts his Hand Cannon confirm and starts your 22.5 HP/s.
- **Junker Queen shout / Orisa Terra Surge / Doomfist Meteor:** save Outburst as a dodge, not an escape.

Aim technique: the 0.9 s cycle rewards rhythm, not flicking. Park the crosshair at head height and steer with A/D, firing when the target crosses it — micro-adjustments with strafe keys are more consistent than mouse flicks at 25 m+. Standing still while nobody is looking at you is correct. Scoped Ana/Widow/Ashe are the easiest headshots in the game for this weapon because they are stationary by design.

Beam discipline is an audio skill: the pitch of the healing hum rises as the meter drains — release on the pitch change, not on the visual bar. Tap-heal in 0.3–0.5 s pulses to top allies rather than holding.

Movement tech (Get Quaked On): true bunny-hop by holding jump through the landing to keep Outburst momentum; **stair burst** — Outburst into an incline makes her hug the geometry for a fast, low, hard-to-track slide; **head burst** — clip your head on a ceiling mid-Outburst to enter the same floor-hug, and you can buffer jump during the animation to carry the momentum out. These matter because an Outburst arc in the open is a *predictable* arc, and predictable is how Illari dies.

### What to DO

- Throw the pylon where the enemy must commit bodies through a choke to see it: high on walls, on ceilings above doorways, inside crate gaps, in foliage, flush against overhangs. Verified specialist spots: Watchpoint Gibraltar high-ground crate gap (unshootable except from the throwing angle); Eichenwalde point bush and the flush building placement; Havana third-line beam over the choke; Circuit Royal behind the corner banner (*not touching* the banner); the end-of-map chandelier on Eichenwalde covering high ground and choke; King's Row hotel corner high placement. **Think from the enemy's angle, not yours** — Paz's coaching point: a pylon that looks tucked behind two walls from where you threw it can still be a trivial hitscan shot from the direction the enemy will actually push. Favour a spot that looks *more* exposed from your own perspective but forces a hitscan to swing wide off their natural approach line over a spot that looks safe only because you haven't checked their sightline.
- Rotate the pylon to whichever co-support needs it, not just to your own position. If your Baptiste or Moira has already burned their self-sustain early in a fight, sending your pylon toward them instead of keeping it near yourself covers the exact hole they just created — Paz calls this out as a distinct, underused use case from simply keeping the pylon on your own flank.
- Recall the pylon manually (Interact) when the fight moves or when it is about to be focused — 7 s versus 14 s is the single biggest lever on your HPS.
- Fully charge every shot. Min-charge spam is a 48% DPS cut.
- Use Outburst *offensively* to reach high ground pre-fight, so the escape value is banked for later and the Survivor regen is running while you reposition.
- Shoot pylons, turrets and deployables from range; you are hitscan and they are stationary.
- Hold Captive Sun until DM / Suzu / bubble / Kinetic Grasp are spent, then fire from the air with a wall or floor behind the target so the ball actually detonates.

### What to AVOID

- **"Always heal the tank."** Beaming a tank is your worst ult-charge rate (−40%) and your worst damage-per-second trade, and the pylon's lowest-HP-percentage targeting means it prefers squishies anyway. Beam the tank to undo a burst, then go back to work.
- **Emptying the beam.** The overheat lockout is a ~3.9 s window in which your entire manual healing output is zero. Never bottom the bar unless the alternative is a death.
- **Pylon on the floor in the open.** 125 effective HP dies to incidental splash. Also do not tuck it so tight to a corner that it protrudes — it visually clips past cover and gets sniped from safety (Lijiang is the classic offender).
- **Placing it and forgetting it.** High uptime with a pylon healing nobody is a worse stat than 60% uptime on pylons that were always in the fight.
- Outbursting *before* the enemy's gap-closer.
- Ulting into a full-strength defensive suite, or firing it at a target with open sky behind them — the ball needs geometry to explode against.
- Sitting on main with your team. If your only firing lane is the tank, you have no angle, and no amount of aim fixes that.

### Matchups

**Who deletes you:** Winston, Hazard and Venture are creator-backed pressure picks, Genji and Sombra hunt your pylon, and D.Va is the hard answer to Captive Sun. Counterwatch also rates Anran (+7.4) and Kiriko (+6.7) at the top, but Anran is stat-only and Kiriko only has that edge while Suzu is ready. Winston is the archetype: he kills the pylon incidentally and wins once Outburst is spent. Survive dive by pre-placing the pylon somewhere the diver cannot also hit, keeping Outburst for post-commitment, and taking Sunburn so the DoT + a body shot (125) plus regen flips the duel. Against Sombra, place the pylon *inside* your team's coverage — a pylon disabled by her Hotfix is a 10 s zero.

**Who you out-value:** Torbjörn (+12.0), Freja (+9.4), Jetpack Cat (+8.8), Pharah (+7.0), D.Mon (+26.4). Among supports you beat Zenyatta (+3.7) on raw duel outcomes: he is immobile, his orbs have travel time, and he loses the long-range exchange to a hitscan 112.5 (Awkward calls you "a very dangerous match-up" for him). Ana is roughly even: no creator rates the duel, so treat it as a skill matchup. You are a hitscan answer to aerial heroes, especially Pharah and Jetpack Cat.

**Why Illari rates as Torbjörn's hardest counter on counterwatch (+12.0, ≈ +11% swing; a stat-backed read, since no creator discusses the duel itself).** It is a turret war Illari wins on four separate mechanics. (1) His turret is 225 HP and stationary; your fully charged rifle removes it in three shots (~2.7 s) from up to 30 m — the turret's attack range is 40 m but it deals 48 DPS with no crits, which your pylon's 25 self-HPS partly offsets while you shoot it. (2) He is a 70-damage *projectile* at 70 m/s with no mobility; you are hitscan with a 0.9 s cycle and an 8 m displacement. Off-angles he cannot answer are free. (3) Sunburn's 50 damage over 3 s is damage-over-time, which **ignores armor** — and armor is part of Torbjörn's baseline pool, so the perk bypasses the exact defense that makes him hard for most chip damage to kill. (4) Overload (+100 overhealth, +30% speed, 6 s) is his commit button for close range, and Outburst's 8 m knockback ignores barriers and shoves him out of Rivet-Gun secondary / Forge Hammer range for most of its duration. The counter-flow runs the other way too: his turret is the cleanest pylon-killer in the game, so the matchup is decided by whether your pylon is placed outside the turret's line of sight. Kill the turret first, every time, then him.

**Tanks who threaten you:** Winston and Hazard by pressure (Domina only on counterwatch); D.Va by eating Captive Sun with Defense Matrix and chasing you down with Boosters after Outburst; Sigma (+3.9) and Orisa (+3.0) by eating Captive Sun with Kinetic Grasp and Javelin Spin. Reinhardt only threatens you when you stand alone (Awkward); with your team around you, counterwatch has him losing (-4.2). Zarya (+3.3) stripping the Sunstruck mark with bubbles is a wiki and stat claim that no creator discusses, so rank her low.

### Synergies

**Best co-supports.** Ana is the strongest pairing: she covers the sustained single-target healing you structurally lack, her Nade is the 90-damage-plus-amp button that detonates every Sunstruck mark, and neither of you needs babysitting. Kiriko is the flexible answer when you need cleanse and mobility to cover your zero utility. Baptiste fits poke-brawl hybrids and frees you completely — his Amp Matrix even boosts Captive Sun's direct and splash (not the Sunstruck explosion). Brigitte is the anti-dive pairing when Winston/Tracer are eating you alive. Zenyatta is a statistical top duo (54.0% combined win rate) and mechanically sound in poke, but two immobile-ish backliners against dive is a losing structure. Paz's independent read matches the stats here: he singles out **Baptiste as the single best Illari co-support** in the current meta, whether that's genuine synergy or simply Baptiste being individually strong right now — either way, his AoE-light but consistently punchy kit patches the exact hole Illari's bursty, off-angle-dependent healing leaves open.

**Anti-synergies:** Lúcio (rush comps need a Lúcio, and Illari has neither the AoE healing nor the utility to run rush), Mercy (both of you want to be somewhere other than the tank, and neither covers a dove backline), and anything that makes you the *only* answer to a dive. Two supports with no cleanse plus an enemy Sombra (her EMP hack is cleansable) or Kiriko is a bad time.

**Tanks:** D.Va and Doomfist — mobile initiators who create the messy mid-fights where Captive Sun is easiest to land. Winston works for the same reason and the "you slam, I ult" callout is a real combo. Paz's specific tank read: **Sigma** is currently her best pairing among tanks because he's self-sufficient enough to hold an angle and poke on his own, letting Illari take her own separate angle instead of needing to babysit a diving tank's engage — Wrecking Ball and Roadhog comps share the same "take angles, ignore shields" identity and would suit her the same way if they return to relevance. **Ult combos:** Graviton Surge is the cleanest (grouped, immobile, guaranteed 90-damage follow-up), Terra Surge second; any AoE burst — Dynamite, Junkrat Tire fragments, a Bap window amping team fire — turns one mark into a chain.

**Statistical duos** (Counterwatch): Torbjörn 56.8%, Symmetra 55.3%, D.Mon 54.9%, Zenyatta 54.0% — i.e. she scores best next to heroes that also hold static space with deployables, which is exactly the bunker/poke shape her pylon wants.

### Maps

Best by win rate: Shambali Monastery 51.4%, Watchpoint: Gibraltar 51.3%, Antarctic Peninsula 51.2%, New Junk City 51.2%, Blizzard World 51.1%. Worst: Ilios 48.2%, Havana 48.6%, Paraíso 48.7%. By mode: Flashpoint 50.3%, Hybrid 50.2%, Push 50.2%, Escort 50.1%, Control 49.5%.

The pattern is legible. She wants **tight verticality with hard cover** — Eichenwalde's castle interiors, Shambali's layered platforms, King's Row hotel, New Queen Street's flanking side rooms — because ceilings and overhangs give pylons that survive whole fights and high ground gives 15–30 m sightlines she can retreat from in one Outburst. She struggles on **open round arenas** (Ilios Well, Samoa, Oasis-adjacent open Control points are the exception that proves the rule via their high-ground rings): nowhere to hide a pylon, long sightlines that push you past 30 m into falloff, and exposed flanks on every side.

Per mode: on **Control**, pre-place the pylon on the point's high-ground ring, not the point itself, and expect to replace it every fight — the churn is why Control is her weakest mode alongside Push. On **Escort/Hybrid**, the pylon sticks to the payload — and note it is *destroyed* if the payload or a Push barricade runs it over, so re-throw it forward, not against the cart's path. On **Push**, it will not stick to the TS-1 robot, so you are always placing on static geometry a rotation ahead of the barricade. On **Flashpoint**, the constant rotations favour Rapid Construction: five points of resetting means the 5 s pylon cooldown is worth more than ult power. Long-lane Escort maps (Junkertown, Circuit Royal, Havana) are where falloff hurts most — play the side buildings, not the lane.

### Tricks & tech

- **Free pylon relocation:** after 7 s of uptime with no damage taken, deploying a new pylon destroys the old one at no cooldown cost. Relocate on rotation rather than waiting to be forced.
- **The 3-second lockout:** the instant your pylon is shot, a 3 s window opens in which recalling it costs you 14 s. If you hear it take chip damage, either wait 3 s and then recall cleanly, or accept the long cooldown — do not reflexively press Interact.
- **Shield regen:** 50 of its 125 HP is shields that regen 30/s after 3 s undamaged. A pylon that survived a grazing is a full pylon three seconds later.
- **Pylon as cover:** it has hero collision and blocks bullets. Deploy it between you and a hitscan in a duel.
- **Dead-Illari reset:** if the pylon is destroyed while you are dead, the 14 s cooldown resets on respawn — so if you die with a doomed pylon, break it yourself. This does **not** apply if Mercy resurrects you; a rez keeps the full 14 s.
- **Charge-through:** secondary fire, melee, abilities and Captive Sun all keep the rifle charging. Beam an ally for 0.4 s and your next shot is still full.
- **Ult tech:** Captive Sun's projectile only collides on its centre point. Fire at a floor or wall *behind* the group rather than at a body. Its launch refills your beam and clears overheat, so an overheated bar is never a reason to delay the ult. It also gives you 5.2 s (8.2 s with Summer Solstice) of free repositioning — use it to relocate to an angle you couldn't otherwise take, and keep Outburst banked for the escape.
- **Audio cues:** the rising pitch on the healing beam is your overheat warning; a "Destroyed" UI prompt fires when the pylon dies, which is also your cue that your effective HPS just fell by 30%.

### Ult usage

Charge comes fastest from damage, slowest from tank healing (−40%). There is no overflow storage on Survivors, so 100% is a hard cap — bank means waste.

**Use it often, not just when it's guaranteed.** Paz's specific correction to new Illari players: don't hoard Captive Sun waiting for the "perfect" full-team wipe setup. If you play the hero efficiently — landing damage, holding angles, keeping the pylon rotated — you should be generating an ultimate roughly every two fights, similar cadence to a Baptiste Amplification Matrix. That cadence only holds if you actually spend it on the legitimate uses below rather than sitting on it; a hoarded ult that eventually gets blocked or wasted is worse than a slightly-early one that banks a guaranteed pick.

Three legitimate uses, in descending consistency. **(1) Mid-fight cleanup:** fire it once shields are broken and DM/Suzu are spent; messy fights are where 90 damage lands on its own. **(2) Guaranteed solo pick:** one kill justifies the ult. If a Cassidy or Hanzo is pressuring your angle, ult, secure, leave — Summer Solstice's +20% attack speed exists precisely so you can detonate your own marks. **(3) Zoning:** firing into a defended backline that immediately hides converts the fight into a 5v3 for several seconds; unglamorous, extremely effective, and the correct answer against Rush comps you cannot out-heal, since the slow shreds a clumped Rein/Winston charge.

Hold it when D.Va, Sigma, Orisa, Doomfist or Mizuki still have their absorb up, when Kiriko has Suzu, when Zarya has bubbles, or when there is no geometry behind your target. Counter-ults that beat yours outright: Transcendence and Kekkai Sanctuary erase it; Mercy Valkyrie out-heals the Sunstruck threshold across a spread team. Your own biggest risk is the channel — a Sombra EMP, Ana sleep or any stun during the 1.2 s launch consumes the ultimate with zero output, so activate from cover.

### Learning path

Drill in this order: **(1) full-charge discipline** — the rhythm of 0.9 s cycles, in the practice range then in game; **(2) pylon placement and recall timing** on your three most-played maps, learning four spots per map and the 7 s vs 14 s decision; **(3) off-angle rotations** — forcing yourself to leave main and hold a second axis every fight.

Three measurable benchmarks: (a) **≥60% of eliminations involving a fully charged shot** — track by reviewing whether your rifle is ever fired below charge; (b) **pylon destroyed by the enemy fewer than 2 times per 10 minutes**, with the rest of your relocations manual; (c) **≥4,300 damage per 10 minutes** while keeping deaths at or below the 6.2 support average — the damage figure is the current all-ranks Illari mean, and beating it without dying more is the whole hero in one number.

The common plateau is the claustrophobia trap: players who know they should take angles freeze on main when the enemy tank has map control, then spend the fight chipping the tank. The fix is a rule, not a feeling — every time your only target is the enemy tank, you are in the wrong place; rotate before you shoot.

### Sources

- Overwatch Wiki — Illari: https://overwatch.fandom.com/wiki/Illari (kit numbers, perks, interactions, balance log through 16 Jun 2026)
- Overwatch Wiki — Torbjörn: https://overwatch.fandom.com/wiki/Torbj%C3%B6rn (turret 225 HP / 48 DPS / 40 m, Overload, Rivet Gun)
- Overwatch Wiki — Health: https://overwatch.fandom.com/wiki/Health (armor and shield rules, passive regen formula, Torbjörn armor)
- Overwatch Wiki — Heroes: https://overwatch.fandom.com/wiki/Heroes (10 HP/s + 5% regen, 6 s delay, quick melee 40)
- Counterwatch — Illari hero page: https://www.counterwatch.gg/stats/overwatch/heroes/illari (win rate, per-10 stats, maps, duos; updated 20 Sep 2026)
- Counterwatch — counters to Illari: https://www.counterwatch.gg/stats/overwatch/counters/illari (full counter-rating table)
- Counterwatch — Torbjörn hero page: https://www.counterwatch.gg/stats/overwatch/heroes/torbjorn (Illari +11.6 vs Torbjörn)
- owperks.com — Illari: https://owperks.com/en/supports/illari and /master (perk pick rates)
- Reddit — r/IllariMains, "Is 60% pylon uptime too low?": https://www.reddit.com/r/IllariMains/comments/1qflgw6/ (pylon value vs uptime, generous LOS)
- Reddit — r/Competitiveoverwatch, Illari prevalence thread: https://www.reddit.com/r/Competitiveoverwatch/comments/1sq6n98/

YouTube transcripts pulled and used:
- "Illari Guide | The BEST ILLARI Guide In Overwatch 2" — **Kajor** (pylon range/cover discipline, rotation rules, hard-flank conditions, co-support pairings)
- "The BEST Illari Guide: Advanced Tips, Tricks, & More!" — **Spilo** (resource management, self-sufficiency framing, VOD-review positioning)
- "The ULTIMATE Illari Guide" — **Eskay** (aim technique, pylon LOS sphere, matchup cooldown sequencing)
- "BEST ILLARI PYLON SPOTS FOR 2026" — **Serenity** (specific map placements: Gibraltar, Eichenwalde, Havana, Circuit Royal)
- "6 Illari Techs You Should Learn!" — **Get Quaked On** (stair burst, head burst, bunny-hop momentum, max-height input order)
- "Illari Guide | The Best Comprehensive Guide To ILLARI in Overwatch 2" — **Paz** (`QIWmLauqXtk`) → `transcripts/illari-paz-comprehensive.txt` — "DPS that happens to heal" framing, duel/"break their armor" philosophy, pylon perspective-checking, win-condition pre-fight pressure, ult-frequency guidance, Sigma/Baptiste synergy reads
