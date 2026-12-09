## Sojourn

**Sharpshooter · Poke · effective band 15–40 m.** Counterwatch currently records a 45.7% win rate across 124,091 community-tracked all-ranks matches; owherostats reports 45.63% win rate and 12.3% pick rate. Her win rate climbs with rank (44.5% in Silver → 48.9% in GM+, pick rate 8.9% → 18.2%). Sojourn is a two-step killer: build charge with primary fire, then convert it with a rail before the target is healed or saved.

### Kit — exact numbers

| Element | Numbers | Non-obvious rules |
|---|---|---|
| **Railgun (primary)** | 9 dmg, ×2 crit (18), 16 shots/s, 45 ammo, 1.2 s reload, 150 m/s projectile, 0.175 m radius, **no falloff**. Spread max 1.6° vertical / 0.64° horizontal, reached after 12 shots. 144 DPS firing, ~100.9 with reload. | Projectile — **eaten by Defense Matrix / Kinetic Grasp, reflected by Deflect and Javelin Spin**, blocked by barriers. Energy: **5 per hero hit, 10 per crit, 1 per object/deployable**. Energy gain is **unaffected by damage modifiers** — armour, Mercy boost, Amp Matrix all change damage, never charge. |
| **Charged Shot (secondary)** | Damage = **20 + stored energy**, linear. 1 energy → 21; 100 energy → 120. **Crit ×1.5** (max 180). Falloff **40–60 m** (50% at 60 m). Recovery **0.64 s**, no cast-up. Hitscan, 0.14 m radius, zero spread. **Pierces enemy heroes** (no longer needs Overclock). | Hitscan, but still **eaten by Defense Matrix and Kinetic Grasp, reflected by Deflect and blocked by Javelin Spin**. Also blocked by barriers. Crit is "lesser critical": ×1.5 and it **ignores Bruiser critical-damage resistance**. |
| **Energy economy** | Max 100 (150 with Overcharged during Overclock). Decay starts **9 s after your last energy gain**, then **15/s** — a full 100 empties in 6.67 s. | Any hit marker refreshes the 9 s timer, including barriers and deployables (1 energy each). Disruptor Shot has **not** generated energy since 16 Dec 2024. |
| **Power Slide** | **7 s** cooldown, 1 s duration, 13 m slide / 11.7 m jump, jump vertical 17 m/s. Speed +160% ground slide, +280% air slide, +273% jump horizontal. | **Evasive** — passes through enemy bodies. You can shoot and use abilities throughout. Slide can start mid-air; the **jump cancel only fires off a walkable surface**. It is a *movement ability*: **ended by Displace, EMP hack, Hinder, Sleep, Stun** (Ram vortex, Orisa javelin, Ana dart all kill it). Speed buff ignores the global speed cap. Breaks fences while sliding on ground, not while leaping. |
| **Disruptor Shot** | **15 s** cooldown, 90 DPS, **315 total** over 3.5 s, 4 m radius, 30 m max range, 40 m/s projectile. **No crits.** | **Armour-piercing — full damage to armour.** The projectile is destroyed by Defense Matrix, Kinetic Grasp, Javelin Spin, Power Matrix and Kekkai Sanctuary, and *reflected* by Deflect, but only before it lands. It collides with barriers and then **the AoE pierces barriers and heroes**. The orb's centre needs line of sight. Damage is **"fixed": Amplification Matrix does not amp it**. No self-damage, no self-slow. |
| **Overclock (ult)** | **2300** charge. 100 energy/s regen, 8 s, cast 0 + 0.74 s. **Instantly reloads.** 120 DPS firing at max charge, 130.5 DPS firing on every recovery. | **"Transformation" — not ended by Displace, EMP hack, Sleep or Stun.** You can ult through a Sombra EMP and finish it asleep. Charge cycle at base = max(0.64 s recovery, 1.0 s to refill) ⇒ ~**8 max-charge shots**; with Overcharged the refill is 1.5 s ⇒ ~**5 shots**. |
| **Sharpshooter passive** | Crits cut movement-ability cooldown by 0.75% of damage: **Railgun 0.135 s**, **Charged Shot 1.35 s**, **Overcharged 1.9125 s**. | Partial-charge rail crits scale proportionally (a 90-damage crit = 0.675 s). This is the worst version of the passive in the sub-role: you need **~52 primary headshots** to refresh Power Slide from zero. Treat it as a rounding error on primary and a genuine 1.35 s rebate on rails. |
| **Sojourn herself** | **225 HP**, no armour, no shields, no self-sustain. | 250 → 225 on 26 Aug 2025 in exchange for 15→16 shots/s and Power Slide 8→7 s. |

### Perks

**Minor — Overcharged (61% pick, owperks):** +50 max energy while Overclock is active. Max Charged Shot goes 120 → **170 body / 255 crit**. That 255 is the only number in the kit that one-shots a 250 HP hero.
**Minor — Deceleration Field (39%):** Disruptor Shot slows 25%, ends the instant the target leaves the zone.

Take **Overcharged** by default; it is what the pros take. Take **Deceleration Field** when the enemy has a hero whose escape is a straight line through your orb — Venture burrow-out, Doomfist walking out of the zone, a Lúcio/Tracer speed run at your angle — or on a map where you can only zone one choke and need people stuck inside it rather than dead.

Top-500 guide Shogattsu pushes back on the "always Overcharged" consensus: his current pick is **Deceleration Field**, on the logic that it strengthens the *neutral* — the extended slow-window on a landed orb turns an even poke exchange into an opening pick far more often than the games actually reach an ult-for-ult exchange where Overcharged's bigger crit matters. His framing: Overcharged is for ult fights, Deceleration Field is for every other fight, and most fights are the second kind. Treat this as a live disagreement between strong players rather than a settled call — on maps with a genuine dive threat, Deceleration Field earns its keep twice over.

**Major — Dual Thrusters (75%):** second Power Slide charge; jump height converts to lateral distance.
**Major — Friction Generators (25%):** Power Slide generates up to **75 energy** while sliding (buffed 50 → 75 on 16 Jun 2026).

**Dual Thrusters is the default.** Two charges on a 7 s cooldown let you enter an angle and leave it. Friction Generators is the alternative when you need charge before entering an angle: a full slide generates up to 75 energy, but trades the second escape for it.

### Damage breakpoints

Charged Shot headshot = 1.5 × (20 + E). Solve for what actually dies:

- **175 HP (Tracer):** needs **E ≥ 97**. A near-full rail one-taps Tracer. Nothing else in the game dies to one Charged Shot.
- **200, 225, 250 HP:** impossible. 1.5 × 120 = 180 is the hard ceiling. A max-charge headshot leaves a 225 HP target on **45** and a 250 HP target on **70**.
- **With Overcharged inside Overclock:** 255 crit / 170 body. 255 kills every 250 HP squishy outright and 170 body-shots leave 225 HP heroes on 55.
- **Amplification Matrix:** Bap window doubles Charged Shot. A **120 body shot becomes 240** — that is a body-shot kill on every 225 HP hero and a Mercy/Lúcio/Kiriko delete without needing the head. Call the window before you have 100 charge, not after.
- **Mercy damage boost** applies to Charged Shot: its current +25% raises a 180 max crit to 225, enough to kill a 225 HP hero without mitigation. It does **not** speed up your charging — energy ignores damage modifiers.

Follow-up arithmetic at 16 shots/s (0.0625 s per shot):
- 225 HP after a max crit: **45 left = 5 body shots (0.31 s) or 3 crits**.
- 250 HP after a max crit: **70 left = 8 body shots (0.50 s) or 4 crits**.
- 225 HP after a max **body** shot: 105 left = 12 body shots (0.75 s). This is the trade you lose — three quarters of a second of tracking is enough time for lamp, suzu, Petal, Life Grip or a corner.
- Disruptor Shot's **315 total** finishes any squishy you have railed, but over 3.5 s. Its real use is denial, not damage.

**Anti-heal:** the global passive (−30% healing received on non-tanks, −15% on tanks, non-stacking) is the reason the two-step kill works at all. One railgun tick applies it. Practically: chip the target *before* the rail, not after — your 45-HP leftover is being healed at 70% rate, which converts a lost duel into a won one against Ana/Bap-tier throughput.

**Tanks are energy, not targets.** Armour subtracts 7 per hit (50% floor below 14 damage), so primary body shots hit armour for **4.5** and crits for **11**. D.Va's 325 armour is **73 primary body shots** on its own. Meanwhile energy still pays 5/10 per hit, and the tank passive gives you **40% less ult and perk progress** off them. So: shoot the tank to fill the rail, shoot the tank with Disruptor Shot (armour-piercing, full 90/s), never shoot the tank expecting a kill, and never let tank damage be how you build Overclock.

### Macro playstyle

The correct mental model, and it is not the popular one: **Sojourn is not a high-ground hitscan. She is a mid-line poke hero who visits high ground when she has rail.** Nicky's framing is the right one — hold a static angle behind your tank, farm energy, and only *then* pay the mobility to take a deep angle, because an uncharged Sojourn on an off-angle is a 225 HP body with no gun.

Divide every fight into three phases. **Pre-fight:** stand where the fight is going to happen, one slide from cover, poking to build charge and to force cooldowns. **Mid-fight** begins the moment someone commits irreversibly (an ult drops, the tank walks in). That is your cue to spend Power Slide on a *new sightline*, not on escape — the enemy backline has already oriented to the old angle. **Post-fight:** push forward to deny cooldowns and stagger, then reset to the identical pre-fight spot.

Spilo's rule on the slide is the single highest-leverage macro habit: **if there is no dive threat, Power Slide is a grapple, not a panic button.** Widowmaker players who hoard grapple against a brawl comp are throwing, and so are you. Use it off cooldown to open sightlines the enemy has already positioned to avoid — but time it to a teammate's pressure elsewhere, so the enemy cannot put five resources on your angle.

**Cooldown trading is your entry permission.** Kajor's dive rule: push forward the moment the enemy dive has spent its engage — Ball after Piledriver, Winston after Bubble, Doomfist after Block. Baiting means applying pressure and *leaving immediately*, forcing Kitsune/lamp/beat and then taking the angle once it is gone. The test before you commit to any position: *do I mind being pushed or dove here?* If the answer is yes, the position is wrong.

**Reading ult exchanges.** Shogattsu's framing extends the cooldown-trading rule to full ultimates: when the enemy answers your team's engage ult with their own defensive/counter ult (their Overclock neutralizing your Genji's Dragonblade, for instance), do not immediately trade your Overclock back — watch their ult timer run out first. An enemy who has already spent Overclock to survive has nothing left to contest your next commitment, so your own OC lands practically uncontested. The sequence to look for is: they ult defensively → their ult timer expires → *then* you commit, not the reverse.

**Ult economy:** 2300, with 40% reduction off tanks. Overclock is worth pressing to deny setup, not only to kill — an early Overclock that forces the enemy Tracer off her angle and makes two supports burn ultimates is a two-for-one you survive. Hold it when the enemy has a live Suzu/Lamp/Beat *and* you have no angle; spend it when your team commits or when the enemy has to walk through a fixed doorway.

**Discipline:** you have no sustain and 225 HP. If you died holding 80 energy, your positioning was bad, not your aim. Respawning with a dead rail on a 12-second walk is the worst state in the kit — on rotation-heavy modes, hit anything (barrier, turret, mine) to keep the decay timer alive.

### Micro playstyle

- **Rebind.** Shogattsu recommends putting the projectile SMG on right-click and the hitscan rail on left-click, so the precision flick uses the usual primary-fire input.
- **Rail patience beats rail spam.** Shogattsu recommends building above 50 charge when no good rail is available: a higher-charge shot is a larger threat, and a visibly full-charge Sojourn can deny peeks before firing.
- **OC micro: bank the charge first.** Immediately before pressing Overclock, dump your current rail charge into a target (ideally a confirmed hit), *then* activate — Overclock instantly refills to full, so you get one "free" charged shot at the start of the ult window instead of losing that charge to the cast. Against a support about to pop their own ult (a Lúcio with Sound Barrier up), a full-charge shot followed immediately by Overclock can kill them before they get to press their button.
- **Two aim modes, one transition.** Primary is a 150 m/s projectile that you lead; Charged Shot is instant. What separates top Sojourns is the speed of the switch from leading a moving target to a static-crosshair flick on the same target. Drill that transition specifically, not aim in general.
- **Burst in nines.** Spread reaches maximum after 12 shots. At range, fire ~9-shot bursts and pause to reset; inside 20 m just hold it down.
- **Don't rush the rail.** The most common high-ELO fix: take a fraction of a second of stillness before firing. Missing a rail costs you the whole fight's charge.
- **Slide mechanics.** Slide → jump = the standard escape. **Jump → slide → jump** gains extra height at the cost of horizontal distance; use it to reach ledges from directly underneath. Mid-air slide recovers a boop. Slide passes through enemy bodies, so you can escape *through* a Reinhardt.
- **Disruptor Shot at your own feet** costs you nothing and is the correct anti-dive answer: Genji dash, Winston jump, Reaper TP — orb on your feet, pre-aim the head, slide out.
- **Bait Deflect with the glow.** A charged rail visibly glows; facing a Genji with 100 energy often makes him press Deflect first. Then fire.
- **Reload discipline:** never reload with energy you can spend; Overclock reloads for free, so mag-dumping into a barrier before ulting is free charge and free ammo.
- **Overclock micro:** keep firing the SMG between charged shots. Players freeze up lining the rail and lose 8 seconds of 144 DPS. The SMG hits also feed nothing during Overclock — but the damage is real and the anti-heal is real.

### What to DO

- Farm energy on the enemy tank and on barriers, kill with it somewhere else.
- Enter angles on your team's timing; leave them on your own.
- Pre-place Disruptor Shot on the corner a Roadhog/Sigma must peek from, on the lane a support must cross, or on a staircase — 30 m range, and remember the orb's centre needs LOS.
- **Deny lateral entry, not just damage.** BKAir's habit: throw Disruptor Shot into the doorway or gap an enemy needs to flank through, not onto their body. A zone they cannot walk into for free is worth as much as a zone that hurts them — it protects a support standing behind you as reliably as it punishes a target standing in it.
- **Angle from where you deny the backline, not from where you can see the most.** Shogattsu's angling rule: the correct sightline is the one from which *you* can reach the enemy backline if they overextend, while they *cannot* reach yours without walking into your rail first. Compare the angle before taking it — if swinging to reach your backline exposes them to a straight walk-up, that is the wrong side of the choke to hold.
- Combo a naturally built rail into Overclock for back-to-back kills, so the first kill happens before the enemy knows you ulted.
- Against dive tanks, check where they are *before* you take the angle, and leave before they arrive rather than after.
- Use teammate hitboxes as cover when low — a Bastion or Rein body eats a lot of poke.

### What to AVOID

- **Sitting on high ground with no charge.** This is the single most common losing pattern and the popular advice ("Sojourn is a high-ground hitscan") is what causes it.
- **Hoarding Power Slide against comps that cannot dive you.** You are refusing free sightlines for an escape from a threat that does not exist.
- **Shooting armour for damage.** 4.5 per body shot into D.Va while your supports fight 5v4 is the definition of throwing.
- **Firing low-charge rails.** A 40-energy rail is 60 damage for your entire fight's economy. Fire a rail below ~60 energy only to finish a confirmed kill.
- **Premature Disruptor Shot.** The most-repeated pro critique: the orb gets thrown 3 seconds before the fight starts and is off cooldown-value when the choke actually matters.
- **Feeding Disruptor Shot to charge-based heroes** — Zarya bubble and Doomfist Power Block both eat it and convert it into their win condition.
- **Ego-peeking Widowmaker.** You have 225 HP and she has a one-shot. Change the sightline; do not contest it.

### Matchups

**DPS you beat:** Reaper and Torbjörn are Sojourn-favoured. Reaper's teleport is telegraphed: orb his feet, pre-fire the head, then slide. Torbjörn is a large hitbox with a destructible turret that refreshes your decay timer. **Tracer is contested:** Kajor says she "can be difficult to deal with" because she dodges Disruptor Shot, the rail and even the SMG. High ground gives you a slide exit; on flat maps force her down narrow lanes where her pathing is predictable.

**DPS you lose to:** **Genji (+3.6)** — Deflect eats your projectile primary and he closes distance you cannot escape vertically. **Venture (+3.0)** — burrow bypasses high ground and the drill-dash combo one-shots you at 225. **Vendetta (+2.8)**, **Hanzo (+2.8)**, **Anran (+2.8)**. Against Hanzo keep sightlines short; his Storm Bow beats you at range, you beat him inside 25 m. Ashe is a favourable duel — big hitbox, slowed while scoped — as long as you do not eat Dynamite.

**Tanks:** Wrecking Ball is the hardest tank matchup; D.Va, Winston and Hazard also punish you once Power Slide is spent. Doomfist is contested: Kajor's default is to force out the 525 HP, no-armour, big-hitbox tank, so he is dangerous while Power Block and his other cooldowns are up. Against Ball, actively track him rather than autopiloting; against Winston, orb your feet and shoot his face; against Ram, slide early or slide and jump out of Vortex at the last moment. D.Va's Matrix eats your rail, so slide away, keep spraying until she must drop Matrix, then rail. Sigma is an overrated counter: rotate around his static Experimental Barrier. Mauga and Roadhog remain farm targets, but spend the rail on someone else.

**Supports who ruin you:** **Mercy (+4.3, a counterwatch rating built almost entirely on saves; no creator calls her a counter)**: a pocket denies every follow-up breakpoint and Resurrect undoes the pick you spent a full rail on. **Lifeweaver (+4.2)** — Petal removes your target vertically and Life Grip removes it laterally; your orb does not pass through a Petal, so shoot the platform's edge instead. **Kiriko (+1.5)** — tiny hitbox, and Suzu times perfectly against a two-step kill. Baptiste lamp is the specific button that converts your rail into zero value.

### Synergies

**Best duos (counterwatch):** Torbjörn (51.5%), D.Mon (50.4%) and Venture (50.1%). Forward pressure creates the commitment moment you need to reposition onto a new sightline; Torbjörn's turret can also force enemies from cover into your rail line.

**Best supports:** **Baptiste** for the window one-shot (120 body → 240 through Amp Matrix) and for lamp covering your angle. **Lúcio** speed is how Sojourn out-rotates a Sigma shield — without it she cannot beat static barrier repositioning, where Freja simply flies over it. **Brigitte + Kiriko** is the pro-play pocket pattern: Brig's packs and short-range denial let you take and hold an aggressive angle that would otherwise be a death sentence, and Kiriko's teleport covers the retreat.

**Anti-synergies on your team:** a second long-range poke hero who wants the same angles (Widow, Ashe) — you are then two heroes with no space-making and one of you is redundant. Sojourn plus a fully passive brawl tank is the worst case: no commitment moment ever arrives, and you spend the game holding charge you never spend.

### Maps

**Best (counterwatch):** Suravasa 47.6%, Antarctic Peninsula 46.9%, Esperança and Circuit Royal 46.8%, then Lijiang Tower 46.8%. **Worst:** Aatlis 45.1%, Dorado 44.7% and Hollywood 44.6%. These live figures move, so use them as map context rather than a reason to force a hero.

- **Escort:** Circuit Royal is the archetype — long flat lanes suit a horizontal escape, and second point's open stretch lets you hold 35–40 m rails at the edge of falloff. Havana's balconies give you charge on the walk-up. Watchpoint: Gibraltar is your worst map because first point is a pure Widow/Ashe sightline you cannot contest, and the interior segments are too tight for 40 m angles.
- **Hybrid:** King's Row first point — do not fight in the hotel choke where Junkrat and brawl own the space; swing wide and take the high ground. Blizzard World second point — do not duel up the stairs; slide to the high ground beyond them, which opens the whole room. Hollywood's short sightlines and vertical ambushes are why it sits near the bottom.
- **Control:** Busan Downtown and Sanctuary give layered high ground you can rotate between on one slide charge; Nepal Sanctum is a farm zone against Roadhog-type tanks. Ilios Lighthouse and Ruins have the well-known max-range Disruptor Shot arcs that clear the lip and land on the point from outside LOS of the defenders.
- **Push:** New Queen Street is long, flat and open — the exact geometry where Sojourn's lateral escape beats Freja's verticality. Esperança's high grounds are accessible but contested by flyers.
- **Flashpoint:** Suravasa is currently her best map (47.6%). Flashpoint punishes dead energy: rotations exceed the 9 s decay delay, so tag anything on the way. Aatlis and New Junk City reward pre-placing Disruptor Shot on the single approach lane each objective has.

### Tricks & tech

- **Slide-jump ledge climbs:** jump → slide → jump reaches heights a plain slide-jump cannot; you must start near the edge of the target ledge since you trade horizontal range for it.
- **Mid-air slide** recovers from boops and Rocket Punch knockback; the jump cancel then needs a walkable surface, so slide first and jump the instant you touch anything.
- **Decay-timer refresh:** one bullet into a barrier, a Torb turret, a Junkrat mine or a Widow Venom Mine resets the 9 s clock and pays 1 energy. Use it during rotations and during long holds.
- **Orb through barrier:** Disruptor Shot detonates *on* a barrier but the AoE **pierces it** — you can zone the space behind a Reinhardt shield without breaking it.
- **Collateral rails:** Charged Shot pierces heroes. Lined-up enemies in a hallway are a double kill; it is worth deliberately creating the hallway (Nicky's "hallway" habit — bait enemies into single-file lanes and align your crosshair along the lane).
- **Overclock through CC:** Overclock is a transformation, so EMP hack, Sleep, Stun and Displace do not cancel it. If you are going to get slept, ult first.
- **Audio:** Overclock's activation is loud and the charged rail glows. Both are baits — pop Overclock from behind cover to pull a defensive ult, or hold a glowing rail on a Genji to draw Deflect.

### Ult usage

Overclock costs 2300 and your cheapest charge source (the enemy tank) pays 40% less. That means your ult economy is gated on hitting squishies, which is the same thing your win condition is gated on — Sojourn does not get "free" ults by farming.

Three legitimate uses, in order of frequency: (1) **open the fight** to deny the enemy their angle setup, which is worth doing even if you get zero kills — forcing a Tracer or a flanker off their angle wins the fight from the front; (2) **bait ultimates** — if pressing Q makes the enemy spend Beat plus a defensive ult, you took a two-for-one and can retreat; (3) **finish** a fight where the enemy is positionally committed and cannot walk away.

Combo it with your own natural rail: fire a full-charge shot, *then* press Overclock, so the follow-up lands before anyone reacts. Pair it with Bap window (the amp applies to every charged shot in the 8 seconds) or with a Lúcio beat that lets you walk onto a sightline. Take **Overcharged** and you are hunting 255-damage one-shots on 250 HP heroes at five shots per ult; skip it and you are pumping eight 120s. Against squishy-light, armour-heavy comps the eight-shot version is better; against a Mercy/Ana/Ashe backline the 255 breakpoint is the whole reason to press the button.

It loses value when: the enemy has lamp/suzu/Petal up and grouped, when you use it from a position with only one target visible, or when you use it because it was available rather than because someone is trapped.

### Learning path

**Drill first:** the projectile-to-hitscan transition. Not aim in general — specifically leading a strafing target with the SMG and then flicking a static-crosshair rail onto the same head. Everything else on this hero is downstream of that one motion.

**Three measurable benchmarks:**
1. **Charged Shot accuracy ≥ 55%** over a session (scoreboard secondary-fire accuracy). Below that, your rails are being rushed, not mis-aimed.
2. **Average energy at death < 40.** Dying with a charged rail means you held an angle you had no business holding. Track it by reviewing your own death replays: if there is stored energy on the bar, the death is a positioning error.
3. **Deaths ≤ 7.8 per 10 minutes** — the damage-role average (counterwatch). Sojourn sits exactly at it despite 225 HP; being above it means you are entering angles on your own timing rather than your team's.

**The plateau:** it arrives when your aim is fine and your win rate is not. The cause is almost always one of two habits — standing on high ground without charge, or saving Power Slide for a dive that never comes. Both are fixed by the same rule: spend the slide to change sightlines while your team creates the commitment, and spend the rail immediately when you have it.

### Sources

- Overwatch Wiki — Sojourn (all kit numbers, perks, balance log): https://overwatch.fandom.com/wiki/Sojourn
- Overwatch Wiki — Hit points / armour behaviour and hero HP table: https://overwatch.fandom.com/wiki/Hit_points
- Counterwatch — Sojourn hero page (win rate, rank curve, maps, counters, duos): https://www.counterwatch.gg/stats/overwatch/heroes/sojourn
- Counterwatch — full counter list: https://www.counterwatch.gg/stats/overwatch/counters/sojourn
- Counterwatch — hero tier list: https://www.counterwatch.gg/stats/overwatch/tier-list
- owperks — Sojourn perk pick rates: https://owperks.com/en/damages/sojourn
- owherostats — Sojourn win/pick rate and per-map data: https://owherostats.com/heroes/sojourn
- Reddit context via web search (the anonymous reading backend returned HTTP 429 on both attempts, so Reddit was sourced through search result snippets rather than fetched threads): r/SojournMains "Why does Sojourn have the worst win rate?", r/Competitiveoverwatch "Suggestion patch to fix Sojourn", r/Competitiveoverwatch "We have ALMOST undone all the good post S9 has done"

**YouTube transcripts pulled** (saved under `transcripts/`):
- *Why Is Sojourn ALWAYS Meta?* — **Kajor** (`1ISSpK3Qvus`)
- *1 SOJOURN TIP for EVERY HERO | Sojourn Guide* — **Kajor** (`Ty8hIqTymj0`)
- *Is Emre BETTER Than Sojourn?* — **Kajor** (`Rhr3NkjEz0Y`)
- *SEEKER: The Hitscan WIZARD (Pro Sojourn Analysis)* — **Spilo** (`oZfbOEHheag`)
- *3 SOJOURN TIPS for EVERY ABILITY ft. Snowl* — **KarQ** (`gTFLoRztBJ8`)
- *The 3 Simple Stages of Sojourn Positioning* — **Nicky** (`4WF5cISdOhQ`)
- *Top 500 Sojourn Guide* — **Shogattsu** (`qzs9GYvH7ek`) — perk debate (Deceleration Field vs Overcharged), bind rationale, rail-charge patience, OC-charge-banking micro, tank-pressure/backline-angle macro loop, angling geometry, reading ult exchanges
- *Sojourn Guide: Positioning, Railgun & Game Sense Explained* — **BKAir** (`FTp2_zvSII8`) — Disruptor Shot as space-denial (not just damage), cover discipline while hitscanning, off-angle target-switching in live gameplay
