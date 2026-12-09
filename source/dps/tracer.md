## Tracer

**Flanker · Dive · 0–10 m kill band.** B-tier, **50.7% win rate over 87,922 tracked matches** (Counterwatch, updated 2 Oct 2026). The rank curve is the interesting part: pick rate climbs 4.2% (Bronze) → 18.8% (GM+) while win rate falls 51.8% (Diamond) → 50.3% (Master) → 49.5% (GM+). She is played most where she wins least. Her per-10 line — 16.2 kills, 7.3 deaths, **0.0 assists, 6,061 damage vs the 8,131 damage-role average** — tells you what the hero actually is: she gets kills without padding the damage number. Chasing the damage number is the single most common way to play her badly.

### Kit — exact numbers

| | Value | Mechanical rules |
|---|---|---|
| **Health** | 175 (no armor/shields) | Lowest in the game. The critical-health gasp triggers at 70 HP, not 25% — you and pilot D.Va are the exceptions. Global regen: 10 HP/s + 5% max HP/s (= **18.75 HP/s**) after 6 s undamaged. |
| **Flanker passive** | Small packs **125** (not 75), large **300** | Tracer gets no benefit from the large-pack increase (she caps out). She does get **6.0 m/s base move speed** instead of 5.5 — +9.1% on every rotation, ~2.5 s saved over a 165 m walk. Pack overheal is scored but grants **no ult charge**. |
| **Pulse Pistols** | 5.75/bullet, 2 bullets/shot = **11.5/shot**, 20 shots/s, **230 DPS**, 40 ammo, 1.0 s reload | Hitscan, ×2 head, 0.02 m bullet radius (0.04 before 6 Oct 2026), 3.5° max spread **reached after 3 shots**, ~0.22 s spread recovery on pause. 40 ammo ÷ 2 = 20 shots = exactly **1.0 s per magazine**, so with the 1.0 s reload overall DPS is 115 (230 per magazine over 2.0 s; the wiki infobox still lists a stale 120). Barriers block it; Defense Matrix / Kinetic Grasp / Javelin Spin do not (hitscan). **Genji's Deflect returns it.** |
| **Falloff** | 10 m → 20 m, 100% → **30%** | At 15 m a bullet is 3.74; a flawless magazine is 149.5 and cannot kill a 225. Past 20 m a full magazine is **69 damage**. |
| **Blink** | 7.5 m, **3 charges, 3 s each**, 0.1 s reuse recovery | Teleports in your **movement-input direction, not your look direction** — this is the whole hero. Instant (no travel), so it breaks tracking mid-burst. Triple-blink = 22.5 m in ~0.2 s. Does not clear debuffs. Silenced by Hinder, disabled by EMP hack. Blinking *over* a Steel Trap avoids it; blinking cannot free you from one already triggered. |
| **Recall** | **12 s** CD (13→12 on 11 Aug 2026), rewinds 3 s, **0.9 s invulnerable** | Restores position, look direction, **ammo (full reload)** and health to the *highest* value in the last 3 s. Phased: immune to all damage, untargetable, and **removes a stuck Pulse Bomb**. Lesser cleanse — it will not save you from Stun, Knockdown, Displace or EMP hack. Does **not** grant overhealth, but overhealth you already have survives the rewind. On moving platforms/payload it returns you to the platform's *current* position, not a point in mid-air. |
| **Pulse Bomb** | **1375** charge. 5 stick + **350** explosion (falloff to 70), self-damage **175–35** | 15 m/s projectile, 0.22 m radius, 1 s fuse, 2 m → 4 m blast falloff, cast 0.144 s + 0.192 s recovery, no headshot. Stick + blast = **355**. The projectile is eaten by Defense Matrix, Kinetic Grasp, Javelin Spin, Power Matrix and Kekkai Sanctuary, and **reflected by Deflect** — but once stuck, the stick and explosion are untouchable by all of them. Suzu and Life Grip still delete a landed stick (both phase the target). Stick and explosion are **separate damage instances**, so armor shaves each one. Self-damage at the epicentre is exactly 175: **your own bomb kills you from full health.** |
| **Quick melee** | 40 damage, 1 s CD, 2.5 m, 0.128 s active | Relevant only because of Kinetic Reload. |

### Perks

Two of the old options are gone: **Chronal Dash** (+20% blink distance) was removed 11 Aug 2026 and **Flashback** on 10 Feb 2026 — guides recorded before August still discuss both; ignore that advice.

**Minor — Temporal Regen (57% pick, owperks.com):** passive health regeneration triggers 100% faster. Use the shorter out-of-combat gap to heal behind cover between dives; do not treat it as in-combat sustain.

**Minor — Kinetic Reload (43%):** melee hits grant **12 ammo** (nerfed from 20 on 16 Jun 2026), triggering per enemy hit. 12 ammo = 6 shots = 69 more body damage, plus the 40 from the melee itself: **109 extra damage without paying the 1 s reload.**

*Rule:* Temporal Regen by default (57% pick; KarQ's Season 4 perk review, recorded while Temporal Regen was still 50%, still takes Kinetic Reload at the highest level for the extra ammo) — it converts cover time into health, and cover time is something you take anyway. Take Kinetic Reload only when the enemy comp forces you into sub-3 m brawls you can't disengage from (Reinhardt/Mauga/Junker Queen fronts, tight Hybrid first points) where you'd be in melee range regardless and the 1 s reload is the thing killing you.

**Major — Quantum Entanglement (72%):** Recall grants **50 overhealth + 20 ammo, decaying over 6 s**. The overhealth is +28.6% effective HP on a 175 HP body, the 20 ammo is 10 shots (115 body damage) on top of the free reload, and overhealth gives the enemy **50% less ult charge** for the damage they chew through it. It fires every 12 s, on the button you press most.

**Major — Blink Packs (28%):** health packs restore 1 Blink charge. Combined with the Flanker passive a small pack is now 125 HP **and** a blink — a ~4.5 s cooldown skip stapled to a heal.

*Rule:* Quantum Entanglement unless the map hands you packs on your actual flank route. KarQ and Spilo dissent: KarQ sees most Tracers on Blink Packs now, and Spilo rates Blink Packs slightly more consistent for the average player. Kajor's analysis of the Extinction–Disguised series is a clean natural experiment: Ryan and Yonjun ran Blink Packs on Lijiang, where the pack near the flank path repeatedly handed Ryan a fourth blink mid-chase, while Rocket and most EU/Saudi Tracers default to the Recall perk. Blink Packs on Busan, Lijiang, New Junk City and any map where you're being mirrored by another flanker (the packs become a chase-breaker); Quantum Entanglement everywhere else, and always when you're the one being dived.

### Damage breakpoints

Everything below assumes point-blank (inside 10 m). Solve `5.75·body + 11.5·head ≥ HP`.

- **175 (mirror Tracer, pilot D.Va):** 31 body bullets (178.25), or 16 crit bullets (184), or any mix where `body + 2·head ≥ 31`. Sixteen shots — 0.8 s.
- **225 (Widow, Sojourn, Pharah, Kiriko, Lúcio, Mercy, Moira, Sombra, Freja, Jetpack Cat, Wuyang):** a **flawless 40-bullet magazine is exactly 230** — five damage of margin. One missed shot (two bullets) and they live at 6.5 HP. This is the reason "I one-clipped and they survived" is the defining Gold experience.
- **250 (Ana, Cassidy, Ashe, Soldier, Hanzo, Genji, Junkrat, Shion, Sierra, Emre, Anran, Venture, Mizuki, Illari, Baptiste, Lifeweaver, Brigitte, Zenyatta):** a perfect body-only magazine leaves them at 20. You need **4 crit bullets out of 40, with zero misses** (230 + 23 = 253). Practically: assume every 250 needs a magazine *and* a follow-up, so plan the corner before you open fire.
- **275 (Reaper, Vendetta 200+75):** unreachable in one magazine without ~9 crit bullets. Don't start these fights at full enemy health.
- **Global −30% anti-heal:** at 20 shots/s you refresh the debuff continuously — Tracer is the best healing-suppression hero in the game simply by holding M1. This is what makes a "pointless" 80-damage trade into a support worth taking: for the next three seconds their pocket heals for 70% while your tank is hitting them.
- **Pulse Bomb, direct stick (355):** kills every squishy outright, kills Mei (300) and Torbjörn (300). **Bastion survives at ~4.5 HP** — armor halves the 5 stick to 2.5 and shaves 7 off the 350, giving 345.5 into a 350 pool. Old guides claiming "pulse always kills Bastion" are wrong at current numbers.
- **Stick + one full magazine (585):** at Role Queue HP (tank passive's +150 included) it kills Doomfist and Junker Queen (525), Zarya (550), and Ramattra (525) if the bomb lands before the magazine chews his armor. **Sigma (600) survives on ~15; Orisa, Winston, Hazard and Domina (600 to 650), D.Va (675, on ~100 even with the bomb first) and everything at 700+ survive outright.**
- **Into tanks generally:** a magazine is 230 raw but worth 40% less ult charge and perk progress. To bank a 1375 ult purely off a tank you must deal ~67% more damage than you would off squishies. Tank chip is filler between real engagements, never the plan.

### Macro playstyle

**Avoid even duels.** Spilo's coaching thesis: *every character in the game will beat Tracer in a stat check* if the fight is fair, so take a free trade before the duel starts. Her 175 HP and 10 m falloff mean an even fight is a losing fight. What she does instead is take **free trades** — arrive at a target who is looking at something else, deliver one magazine, and leave before the model turns. A free trade that costs you damage was not a free trade.

**Duel selection, concretely.** Kajor's framing on who you're even allowed to fight: standing in front of the enemy team is always wrong, full stop — you want to be **beside** them (forcing a turn) or **behind** them, never in their frontal cone. Standing in front means you get poked out by an ability you never saw coming; standing beside or behind means you're already firing while they're still turning to face you, which is most of your effective-damage advantage right there. Awkward's rule for when a duel is even worth entering: **kill likelihood, not opportunity**. An open angle isn't a green light by itself — go in when your tank has already committed, when cooldowns are visibly down, or when a target is already low. Going in "because the angle was open" and eating three people's attention is not a duel you were supposed to take, and Awkward is explicit that this — not bad tracking — is the single most common way Tracer players burn Recall too early: forced Recalls come from bad angle selection, not enemy skill.

The loop: **surprise → one magazine → drop aggro → wait 2–3 s → re-emerge from a different angle.** Dropping aggro means breaking line of sight and exploiting object permanence — the enemy has to decide whether to keep watching a corner you may have left. When you hear them commit to something else (a reload, an ability, their tank taking damage), you re-emerge and take the same trade again on a target now at 150 HP with a suppressed healer. Three of these in a fight is a dead support without you ever having been in a 1v1.

**Cooldown economy is the actual skill.** Blink costs 3 s; forcing a Suzu costs the enemy 14 s. That is a 4.6:1 trade, and you can make it four times a fight. The discipline is refusing the trades that run the other way: a 12 s Recall spent on an engagement that produced nothing is a straight 12-second loss of presence, and Tracer's value *is* presence in the enemy half. Recall when a committed dive has already banked a kill or a free trade, or when you're eating a burst you can't rewind out of later — not because someone looked at you.

**Blink economy over Recall economy.** Awkward's phrasing of the same rule from the movement side rather than the cooldown side: use as few blinks as possible to both engage *and* disengage, so you always have a blink in reserve to do the other half of the loop. Walk into range, spend one or two blinks only for the actual duel, and if the enemy gives chase, retreat the same way — a little distance, a beat, a little more — rather than triple-blinking away in one burst. A Tracer who blinks out with nothing left is a Tracer who cannot re-engage the moment the enemy turns defensive, which is exactly the moment a second free trade is sitting there for the taking.

**Blink floor.** Contenders coach Sword's rule, relayed by Kajor: keep **1.5 blinks at all times**. Three charges at 3 s each means a full dump costs 9 s of helplessness. Holding at 1.5 means you always have an exit and are never more than 4.5 s from a full kit. Corollary, and the largest single difference between GM and Gold: **if you spent a blink to *reach* a target, you made a mistake ~90% of the time.** Blinks are for surviving an engagement you walked into, not for arriving.

**First fight and timing.** Engage roughly **one second after your tank commits** — the enemy backline's attention locks forward on the tank, and that second is when the surprise exists. The more lethal your engage (you have bomb, their backline is Bap/Zen), the *later* you time it. If you can't kill anything, go early instead and bait attention to buy your team the opening.

**Won vs lost fights.** Won: don't chase kills into their spawn; rotate to the next fight's angle or contest the pack the enemy flanker wants. Lost: you are the stall. Blink the outskirts, force touches, buy your team the respawn — but never die 2 seconds before them. A staggered Tracer hands the enemy a fight where nobody has to watch their back, which is worth more than your body was.

**Your pick dictates positioning.** When you hold a flank, the enemy Widow can't hold her perch and their Ana can't stand still. Say it in comms — your tank should take the aggressive angle the moment you commit, and your hitscan should take the sightline the enemy sniper just abandoned. When you have point control you also get the inverse for free: the enemy flanker must spend blinks touching, which is a free layup for you.

### Micro playstyle

**Aim.** Pure tracking, no flicking, no leading. At 230 DPS and a 1.0 s magazine, crosshair placement is chest-height and you climb to the head as the target's strafe stabilises.

**Spray vs burst — resolved.** Max spread (3.5°) arrives after **3 shots**, and pausing recovers it in ~0.22 s. So: inside ~5 m, against a target you have pinned or who is reacting, **spray the full magazine** — spread is irrelevant when the hitbox fills your screen, and 230 DPS is the whole point. At 7–12 m against a strafing target, **burst in 3-shot taps with a beat between them**: you lose theoretical DPS but you convert far more bullets, and the alternative is Kajor's example of a Tracer spending three magazines to kill one Cassidy. The tell you're doing it wrong is mashing M1 while your reticle lags the target — stop firing, re-acquire, resume.

**Blink-strafing.** Because Blink reads your movement keys, you can hold A or D, blink laterally 7.5 m, and never move your crosshair off the target. Duelling technique: strafe → blink perpendicular to their aim → keep firing through the teleport. Never blink along your view axis in a fight; that closes distance, telegraphs your landing spot, and wastes the charge. Blink *backwards* (S) is the underused one — it breaks tracking and opens falloff-safe distance simultaneously.

**Reload discipline.** One second of reload is one second as a stationary 175 HP target. Never reload in the second before you plan to Recall — Recall reloads free. If you're down to a few bullets with Recall up, dump them and Recall rather than paying 1 s. Use corners to reload: the same corner buys you a reload, a blink charge, and Temporal Regen ticks simultaneously.

**Animation cancels and sequencing.**

- **Pulse Bomb → Blink on the next frame** cancels the 0.192 s throw recovery and lets you 180 instantly. This is what makes "blink in, bomb, blink out" a ~0.5 s sequence instead of a second of standing still.
- **Recall's animation is thinking time.** You're invulnerable for 0.9 s inside it and you already know where you'll land — use it to pick the blink direction instead of emerging into the open.

**Cover and peeking.** Every engagement should be built around a specific piece of terrain you can be behind in one blink or less. Kajor's terrain point is the whole game: a Tracer playing corners holds 1.5+ blinks through a 35-second fight; a Tracer swinging wide in the open burns three in ten seconds and then has to Recall, which is 12 s of nothing.

### What to DO

- Open on targets who are **not looking at you**, every time. If they're already tracking you, the trade is gone — leave and come back.
- Bank your engage until ~1 s after your tank's commit.
- Keep 1.5 blinks. Count them out loud in VOD review.
- Break line of sight after **one** magazine. Two magazines on the same aware target is the mistake.
- Use packs as a rotation node: a small pack is 125 HP (and a blink with the perk) — plan flanks that pass one.
- Suppress healing on the support your team is shooting even when you can't kill them. −30% for three seconds, refreshed continuously, wins fights you never appear in.
- Mirror the enemy flanker when your backline is Ana/Zen-shaped. Shepherding their Tracer back to her team is worth more than a coinflip 1v1 in their spawn.
- Pre-commit your pulse ritual: two blinks banked, blink → stick → blink out, the same way every time.
- Fight from beside or behind the enemy's frontal cone, never from the front — Awkward's clock-face rule. You take less chip and land more of your own damage before they can turn.

### What to AVOID

- **Don't blink to reach a target.** Walk there at 6.0 m/s and spend the blinks on the fight.
- **Don't Recall after landing a Pulse Bomb.** The 3–4 s after detonation is your highest-value window in the entire game — everyone is panicking, cooldowns are flying, and nobody is tracking you. Stick, blink aside, and unload; 355 + 230 is 585: in Role Queue that kills Doomfist, Junker Queen and Zarya (Ramattra only if the bomb pops first), while Sigma and every bigger tank survive, so finish those with your team.
- **Don't Recall because you got scared.** Recall reacts to *damage you cannot rewind*, not to being looked at.
- **Don't fight past 12 m.** A flawless magazine at 15 m is 149.5 — it doesn't kill a 225. You are donating ult charge.
- **Don't chase your damage number.** 6,061 per 10 is Tracer's current tracked figure, 2,070 below the damage-role average; the kills-per-damage ratio is the stat that matters.
- **Popular-but-wrong:** "triple-blink in, bomb, Recall out." It looks great and it costs you 9 s of blinks plus 12 s of Recall to buy one kill you'd have gotten from a two-blink ritual — and it throws away the post-detonation window.
- **Popular-but-wrong:** "always stick the tank because they're easy to hit." Sticking a squishy who isn't looking at you is a guaranteed kill and an instant 5v4; pro attach rates run above 60% (Kajor). The tank stick is the fallback when nobody is surprisable, and it is only correct if you commit the follow-up magazine.
- **Don't bomb into a live Suzu, Life Grip, or Kekkai Sanctuary.** Counterwatch lists Kiriko at a 27% pick rate. Count her 14 s.
- **Don't take a duel just because the angle is open.** Awkward's rule: kill likelihood decides whether you engage, not "nobody's looking yet." Wait for the tank's commit, a visible missing cooldown, or a target already low — an angle with no kill behind it just burns your Recall early and removes your aggression for the rest of the fight.

### Matchups

**DPS you lose to.** **Junkrat (+8.6 counter rating, her hardest)** — a direct frag is 45+80 = 125, leaving you at 50; Concussion Mine is up to 120 on a 7 s cooldown (8→7 on 8 Sep 2026); **Steel Trap is 100 damage plus a 2.5 s root, which is simply death** because your entire escape kit is a horizontal ground movement ability. You can blink *over* an untriggered trap but never out of one. His pre-detonation audio cue comes with a 0.3 s freeze during which nothing stops the explosion. **Cassidy (+8.2)** — 70/140 with no spread and falloff that doesn't start until 25 m; he cannot one-shot you, but at 2 shots/s two hits (0.5 s apart) do. Eat the first shot and you have 500 ms to be somewhere else. **Hanzo (+5.8)** — a full-charge headshot is 250 and he only needs a ~0.50 s draw to lethal you; body shots leave you at 50. **Shion (+5.3)** — 35 per hitscan shot, falloff starting at 20 m, plus a 140-damage X-volley; he out-ranges and out-stat-checks you in every symmetric fight. **Roadhog (+5.5, mixed, pre-rework rating)** — a hook still pulls you into his Scrap Gun; the 6 Oct 2026 rework cut the stun to 0.3 s and leaves you 4.5 m away, so it is no longer an automatic death, but keep Recall for it. **Sierra** — the newest hitscan can hold high ground you simply cannot contest; only a Lúcio beat or chip damage that pokes you down near half HP lets anyone else close the distance safely, so treat her sightline as a no-go zone rather than a duel (Kajor). **Symmetra** — a genuine soft-counter pick, and multiple creators independently land on her for the same reason: her optimal range is exactly the close band flankers want to fight in, so if she's up, expect turret and beam pressure the instant you commit (Abby's Sierra guide). **Venture**: a hard counter on narrow or enclosed maps (Kajor), where one direct hit is half your HP, the splash denies cover and Drill Dash stops your blink-melee. Kajor says it is not a "magical" counter on open maps, where you can blink around the splash, and Spilo agrees it is map situational. Hanzo's minor perk hacks nearby health packs for 30 s, aimed squarely at pack-dependent flankers — check a pack is actually live before you route a flank through it (Kajor).

**DPS you beat.** **Bastion (+6.5)** — immobile in Assault configuration, and while a bare stick leaves him at ~4.5 HP, a stick plus two bullets ends him. **Pharah** — you can't reach her, but she can't meaningfully threaten your ground plane either; ignore, don't chase. **Widowmaker**, map permitting (Kajor: it worked on Ilios, but on Junkertown the Widow got three kills before Tracer arrived): she needs distance and a perch; you invalidate both, and her SMG loses point-blank. **Sombra** — a support since 6 Oct 2026 with no Hack, so she can no longer lock you out in a duel; you win the gunfight on a 225 HP target (provisional: pre-rework source). Her EMP still removes Blink *and* Recall for 3 s, so blink out of its 15 m before it lands.

**Tanks.** **D.Va / D.Mon** — Defense Matrix eats the bomb *projectile*, never the stick; bomb only after Matrix is spent. The mech survives stick + clip; the pilot at 175 does not, and a stick right as she ejects is free. **Winston** — he matches your range but not your burst; stand and fight only with full ammo and blinks, otherwise you lose to Barrier dancing. **Zarya** — stop firing the instant a bubble goes up; your fire rate feeds energy faster than any other hero's. **Orisa / Doomfist** — Javelin Spin and Power Matrix eat the bomb in flight; these are the two tanks Spilo flags as genuinely pulse-resistant. **Junker Queen (525)** — stick + one magazine kills her outright; she is the correct fallback ult target. **Reinhardt / Mauga (700)**: the same combo leaves them on roughly 125–240, so it needs a second magazine or a teammate. **Wrecking Ball (725)** — survives the combo even before Adaptive Shields, which can bank bonus shield off recent crowd control right before you land it; confirm his shield bar is actually down before you commit the bomb (Redeznt). **Roadhog (750)** — survives the combo and hooks you; do not go near him without a reason.

**Supports that ruin you.** **Kiriko (27% pick rate)** — Suzu is 14 s, 4 m radius, 0.5 s invulnerability, and phasing **removes your stuck bomb entirely**. **Mizuki (+4.1, 14% pick)** — Kekkai Sanctuary eats the bomb in flight, and her aura healing outpaces chip. **Lifeweaver** — Counterwatch rates him Tracer's *easiest* matchup (+8.4) because he loses every duel, and that is a trap: Life Grip pulls a stuck target out and cleanses the bomb, a complaint that shows up repeatedly on r/Competitiveoverwatch. His own technique for surviving you without winning the duel: pre-place a Life Grip pod *before* you're even on him, so when you engage he already has two pods' worth of healing and escape banked rather than reacting cold (LUSH). **Ana (+3.6 in your favour)** — the received wisdom that Ana hard-counters Tracer is out of date at these numbers: Sleep Dart is 60 m/s with a 0.24+0.75 s cast and her nade is a 30 m/s lob, both of which you dodge by moving unpredictably, and Recall cleanses the nade. Ana punishes *predictable* Tracers, not Tracers.

**Supports you actually beat.** **Juno** — dive DPS is one of her hardest matchups on paper; her small hitbox takes the edge off but not enough, and by her own top-500 coach's own admission you remain one of her biggest problems in a game (Aspen, Kajor). **Baptiste** — his Exo Boots jump is a real out, since a vertical hop clears your ground-plane Blink chase, but it only works if he uses it *before* you're already on him; catch him grounded and he has nothing (Karq).

### Synergies

**D.Mon (56.4% combined win rate, current top duo).** The mechanism is her ultimate: a 20 m barrier-piercing slash that applies **+50% damage taken for 5 s**. Inside that window your 230-damage magazine becomes 345 — every 225 and 250 HP hero becomes a **pure body-shot one-clip** with room to spare. Her deep dives also pull backline attention forward, which is exactly the "one second after the tank commits" trigger you're waiting for.

**Zenyatta (54.3%).** Discord amplifies your entire magazine, and Zen is the support most likely to be isolated on an off-angle where he can keep the orb on your target. Transcendence also doesn't save anyone from you: 355 exceeds every non-tank pool, so you can delete a Trans'd squishy even though Zen himself is invulnerable.

**Torbjörn (56.1%) and Symmetra (54.5%).** Both are area-denial heroes that punish the enemy flanker for mirroring you — the turret holds the flank you just left, so your dive isn't answered by a symmetric one.



**Anti-synergies on your own team.** A second Dive DPS (Genji) means two people asking the same enemy backline to look away, and neither gets the surprise. A Widow/Hanzo poke core means your team is fighting at 30 m while you can only work at 10 — you get zero cover fire and every trade you take is a solo one. Mercy pocketing a poke hitscan is the worst case: no one is watching the flank you keep re-entering from.

### Maps

Mode win rates (Counterwatch, 2 Oct 2026): **Push 53.1%**, Control 51.4%, Flashpoint 51.2%, Escort 49.4%, **Hybrid 49.2%**.

**Best — Runasapi 53.6%, Colosseo 53.4%, New Queen Street 52.8% (all Push).** Push geometry is symmetric, side-lane heavy, with no fixed defensive choke and a barricade that resets the fight forward. Every 1v1 you win in a side lane converts directly into robot progress, and because respawn distances move with the barricade, punishing a stagger is worth more than on any other mode. Take the parallel lane, not the main corridor, and use the barricade itself as the cover you blink behind.



**Worst — King's Row 47.9%, Blizzard World 48.3%, Circuit Royal 48.6%.** The pattern is defender high ground over a narrow attacker choke: on King's Row first point the approach lanes are exactly where Junkrat, Torbjörn and Bastion want you, there is no wide angle that isn't covered, and the attacker walk after death is long enough that one greedy blink costs the whole fight. On these maps play closer to your team, mirror the enemy flanker, and treat yourself as a support-killer of opportunity rather than the primary plan.

**Hybrid (49.2%)** is her lowest current mode. **Escort (49.4%)** can still be difficult for the same structural reason: the payload gives the defence a fixed, healed anchor to cluster around, and Circuit Royal and Junkertown have long sightlines that can give enemy hitscan stronger, more repeatable angles. Control (51.4%) is her best archetype outside Push — Ilios, Lijiang and Nepal are compact, multi-level, and pack-dense. On Ilios Well, note that Recall rewinds *position*: a boop into the pit is survivable if you press it before the kill plane.

### Tricks & tech

- **The 175 gasp.** Your own critical-health audio cue fires at 70 HP, not 25%. When you hear it, you are exactly one Cassidy body shot from dead.
- **Pulse Bomb → Blink on the next frame** cancels the throw recovery. Practise it in a workshop lobby with a timer; it's the difference between a 0.5 s and a 1.0 s exposure.
- **Melee → Recall** cancels melee recovery, and with Kinetic Reload the melee also pays you 12 ammo before the Recall reloads anyway.
- **Recall remembers your view angle.** Line your crosshair up on the spot you'll be rewinding *to* isn't possible — but knowing it snaps back means you should plan the 0.9 s of invulnerability as aiming time, not as panic time.
- **Pulse Bomb on moving targets:** throw into the *safe* strafe direction, not at the model. Kajor's framing from Ryan's pro pulses — work out which way it is safer for the target to move a full second before you throw, and arc the bomb along that line.
- **Recall is loud.** The enemy hears it and the voice line; they now know you have no Recall for 12 s and will push. Budget for that, or bait it deliberately with a fake commit.
- **Enemy reloads are your blink savings account.** Most reloads in the game are 1.5 s — engaging *during* one means you don't spend charges dodging.
- **Blink over traps.** Junkrat's Steel Trap has a 0.75 s arming time and a 1 m radius; a blink that passes over it does not trigger it.
- **Stadium is a different hero.** Sub-role passives don't exist there: no 6.0 m/s, no 125 HP small packs, and Chronal Crux gives her **35% less** health/armor/shields from items and cash. Do not carry Stadium habits into standard play or vice versa.
- **Positioning shorthand from Awkward:** picture the enemy team as a clock face. Standing at 12 (directly in front) is always the worst angle available to you — you take chip damage from things you never saw thrown. Standing at 3/9 (their side) or 6 (behind) means you're already shooting while they're still turning, which is most of the DPS advantage you actually have over a "fair" gunfight.
- **Recall as thinking time, not panic time (Awkward's framing).** The moment you press Recall you already know where you'll rewind to — use the 0.9 s of invulnerability to plan the next blink or target, not to freeze. A Recall that ends in the same bad position you started in wasted the tool's real value.

### Ult usage

Pulse Bomb costs **1375**. Damage into tanks is worth 40% less charge, so a tank-farming Tracer needs roughly 67% more total damage to reach the same bomb. Health-pack overheal from your Flanker passive contributes **nothing**. Your charge comes from magazines into squishies, which is one more reason free trades beat duels: they are also the fastest ult economy in the role.

**The ritual (Spilo).** The moment the bomb is up, bank **two blinks** and stop improvising. Blink → stick → blink off, the same sequence every time, so it survives adrenaline. Target selection: someone who is **not** looking at you. If a target has already turned their attention onto you, you're no longer allowed to bomb them — drop aggro first, come back, and bomb them in the surprise window.

**Then don't leave.** The three to four seconds after detonation are the most chaotic of the fight: the enemy is spending Suzu, lamp, Trans and defensive cooldowns on the corpse you just made. Stick, blink aside, unload. Stick plus one magazine is 585: in Role Queue it kills Doomfist, Junker Queen and Zarya (Ramattra only if the bomb pops before the magazine reaches his armor); Sigma (600) and every bigger tank survive, D.Va's 675 mech on ~100.

**Holding it.** Hold when Kiriko has Suzu up and her target is inside 4 m of her, when D.Va's Matrix is charged, or when Orisa/Doomfist are the only reachable targets. Bait Suzu with a committed dive on a support first — trading a 3 s blink to strip a 14 s cooldown makes the next bomb free. The bomb loses value most when you throw it as a finisher on something already dying (Spilo: it's not a finishing move, it's the free trade you were going to take anyway, upgraded) and when you throw it at range — 15 m/s travel over 10 m is 0.67 s of flight, which is enough for anyone paying attention to walk out.

**Combo ults.** Graviton Surge is still the cleanest: clustered, immobile, and 355 in a 4 m radius. D.Mon's slash (+50% damage taken, 5 s) is the modern one — bomb into the amp window and the splash alone deletes the cluster.

### Learning path

**Drill in this order.**
1. **Blink economy before anything else.** In custom games and then in VOD review, count your blinks at the end of every engagement. Target: ≥1.5 remaining, ≥90% of the time, and zero engagements where you spent a blink purely to *reach* the target.
2. **Trigger discipline.** Workshop a strafing bot at 8–10 m and practise 3-shot bursts with aim resets, then contrast it with full-magazine sprays inside 4 m. You should be able to feel the range at which mashing M1 stops paying.
3. **The pulse ritual.** Two blinks banked, blink → stick → blink off, on a timer, until it's motor memory rather than a decision.

**Three measurable benchmarks.**
- **Pulse attach rate ≥60%** — Kajor cites pro stick rates above that line. Count sticks vs throws over 20 games.
- **Deaths per 10 minutes below 7.3** — Tracer's tracked average on counterwatch.gg (the damage-role average is 7.8). If you're above it you are duelling, not trading.
- **Zero "reach blinks"** in a reviewed game, and at least three engagements that end in a break of line of sight rather than a Recall.

**The plateau.** Almost everyone stalls at the same place: you're getting eliminations but you're bottom of the damage chart, or you're farming damage and nothing dies. Both are the same error — you are reacting to *damage taken* instead of to *attention given*. By the time bullets have hit you, the free trade has already gone negative and the rest of the engagement is spent losing. The fix is to retrain the trigger: disengage when the enemy model turns toward you and their crosshair starts to track, not when your health bar moves. That single substitution is most of the distance between a Gold Tracer and a GM one.

### Sources

- Overwatch Wiki — Tracer: https://overwatch.fandom.com/wiki/Tracer (kit numbers, perks, balance change log through 11 Aug 2026)
- Overwatch Wiki — Hit points: https://overwatch.fandom.com/wiki/Hit_points (hero health pools, armor rules, regen passive)
- Overwatch Wiki — Health pack: https://overwatch.fandom.com/wiki/Health_pack
- Overwatch Wiki — Melee: https://overwatch.fandom.com/wiki/Melee
- Overwatch Wiki — Cassidy, Hanzo, Junkrat, Shion, Ana, Mizuki, D.Mon, Protection Suzu (matchup numbers)
- counterwatch.gg — Tracer hero page: https://www.counterwatch.gg/stats/overwatch/heroes/tracer (winrate, rank/mode/map splits, counter and duo ratings, per-10 stats; data as of 20 Sep 2026)
- counterwatch.gg — tier list: https://www.counterwatch.gg/stats/overwatch/tier-list
- owperks.com — Tracer: https://owperks.com/en/damages/tracer (perk pick rates; minor perks from 12 Sep 2026)
- r/Competitiveoverwatch — search via the anonymous Reddit feed backend; relevant thread: "Lifeweaver pull should not be able to cleanse" (https://www.reddit.com/r/Competitiveoverwatch/comments/1whe62n/lifeweaver_pull_should_not_be_able_to_cleanse/)

**YouTube transcripts pulled:**
- *"The Best Tracer You've Never Heard Of"* — **Kajor** (@kajor1), https://youtube.com/watch?v=IxYvAYMMAN0
- *"How to Play EVERY Hero in Overwatch 2 (ADVANCED Guide)"* — **Kajor**, Tracer section, https://youtube.com/watch?v=GhecOC7GkAM
- *"How To Play EVERY DPS In Overwatch 2"* — **Kajor**, Tracer section (duel-selection clock-face framing, blink-economy discipline), https://youtu.be/Px8NX9e1p40
- *"Diamond Tracer Coaching (Making Tracer Easy)"* — **Spilo Coaching**, https://youtube.com/watch?v=PcU0fTs3iiE
- *"The most important skill on Tracer | Rank 1 Tracer gameplay"* — **PutterOW**, https://youtube.com/watch?v=PzxeeMToWn0
- *"Give me 15 minutes, I will teach you how to play Tracer"* — **Awkward**, https://youtu.be/SRGJ7xZoZZ0
