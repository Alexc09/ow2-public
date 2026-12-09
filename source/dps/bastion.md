## Bastion

Specialist sub-role, Brawl/Poke archetype (the wiki files him under jack-of-all-trades alongside Soldier: 76). Effective range band is mid — his Recon weapon has real falloff-adjusted reach and his Assault cannon is spread-limited past 30m, so he is neither a poke sniper nor a true brawler. Current standing: **48.5% win rate, Tier D**, 161,569 tracked 5v5 matches (counterwatch.gg, updated 2 Oct 2026, so before the 6 Oct 2026 cut to Assault's duration). He leans **Rush 100% / Poke 60% / Dive 0%** in that dataset. Pick rate falls from 16.6% in Bronze to 6.8% in GM+, while win rate remains between 47.9% and 48.9% across the listed ranks — he is picked as a "free win" button in low ranks far more than he actually performs like one.

### Kit — exact numbers

| Component | Values |
|---|---|
| **Configuration: Recon** (default, hitscan) | 23 dmg (7.5 at falloff), falloff 30–50m, headshot ×2, 6 shots/s, 25 ammo, reload 1.2s, no spread, DPS 138 while firing (103.4 sustained w/reload) |
| **Configuration: Assault** (toggle, hitscan) | 12 dmg (3.6 at falloff), falloff 30–50m, **no headshot**, 30 shots/s, infinite ammo, 2° spread, **−35% move speed**, DPS 360 while firing. Cannot crouch. Lasts up to 5s (cut from 6s on 6 Oct 2026; you can toggle back early); the 12s Reconfigure cooldown is the throttle |
| **Reconfigure** (ability 1) | 12s cooldown, Assault lasts 5s; cast ≈1s into Assault, ≈0.5s back to Recon. Usable mid-air. Recon ammo auto-refills ~1.5s after returning to Recon |
| **A-36 Tactical Grenade** (secondary fire, either form) | 8s cooldown; direct hit 115 total, splash to enemies 100→50, splash self-damage 50→25; radius 2–4m falloff; 0.37s explosion delay after impact; projectile speed 40 m/s; bounces once off a wall, **not** off the ground; sticks to enemies/barriers |
| **Configuration: Artillery (ultimate)** | 2050-point cost; 3 shots, top-down aim camera (secondary fire toggles it); 550 center damage, 250→50 AoE falloff, radius 1–6m; 1.25s impact delay per shot, 0.18s minimum between shots, 8s max total targeting window; no headshot; immobile and stunnable out of it |
| **Ironclad (passive)** | −20% damage taken while fully transformed into Assault or Artillery, applied before armor is factored, capped at −50% total when stacked with other reduction-cap effects |
| **Specialist passive** | Eliminating an enemy grants 1.5× reload speed for 3s, refreshed on further kills |
| **Health pool** | 250 health + 100 armor = 350 total. Armor applies a flat −7 reduction per hit ≥14 damage (halves hits under 14) before health is touched |

Non-obvious rules: the grenade is **partially** blocked by Defense Matrix, Kinetic Grasp, Power Matrix, Javelin Spin, and Kekkai Sanctuary — they can destroy the airborne projectile, but if it has already impacted, the explosion still applies. Genji's Deflect reflects the live projectile back at you. Artillery shells are interactable only on the way down: the upward launch animation is purely cosmetic and cannot be blocked, but the descending shells can be intercepted by barriers, Defense Matrix, Javelin Spin, Kinetic Grasp, Power Matrix, Kekkai Sanctuary, or Deflected by Genji. Amplification Matrix boosts grenade damage only if the projectile itself passes through it — splash alone passing through gets nothing.

### Perks

| Slot | Perk | Effect | Pick rate |
|---|---|---|---|
| Minor | **Smart Bomb** | Grenade self-knockback +25%, no longer self-damages you | 29% |
| Minor | **Configuration Reload** | A-36 cooldown −4s when changing configs. Assault refreshes it on both entering *and* leaving; Artillery only on leaving | 71% |
| Major | **Lindholm Explosives** | Assault's weapon fires slow explosive shells instead of the rotary cannon: 50 direct-hit (140 total with splash), splash to enemies 90→27, splash self 36→10.8, radius 3.5m, 1.33 shots/s, DPS 186.2 (roughly half raw Assault DPS), projectile speed 100 m/s, no falloff or spread | 26% |
| Major | **Self-Repair** | Press ability 2 to heal 90/s; resource meter (3.3s max duration from full, needs ~20% charge to activate, regens starting 1s after release, full recharge 6.7s); usable in Assault, **not** in Artillery; interrupted by firing, other abilities, stun, knockdown, or EMP hack | 74% |

Decision rule — **Configuration Reload almost always** (71% adoption is not herd behavior, it's correct: more grenade uptime is more kill pressure and lets you refresh mobility via nade-jumps more often). Take Smart Bomb only on maps where you lean on the grenade for vertical repositioning and the self-damage was costing you HP you needed. For majors: **Self-Repair is the default (74%)** because it turns Bastion from a hero who dies to chip damage into one who can hold an angle through poke — take it versus dive, versus long engagements, and on maps with room to disengage and heal. Take **Lindholm Explosives** specifically versus sniper-heavy comps (Widowmaker, Hanzo, Ashe) and on long-sightline maps, because it converts Assault into a burst-damage, zero-falloff poke tool that can two-tap squishies and trades range advantage back to you — Spilo's numbers: nade + explosive shell back-to-back does 255 raw burst, enough to delete most non-tanks outright.

### Damage breakpoints

- **Lindholm Explosives one-shot math**: grenade (115) + explosive direct hit (140) = 255 in under a second — kills every 250 HP hero outright and nearly every 225 HP hero even after the global −30% anti-heal reduces their sustain mid-trade.
- **Assault cannon TTK on 200 HP**: 200/360 ≈ 0.56s of sustained fire at point-blank (ignoring spread falloff at range) — this is why Bastion out-damages almost every hitscan hero in a stand-and-shoot duel, and why enemies must never let him complete the transform uncontested.
- **Tank shredding**: Assault's 360 DPS makes tanks respect the window, but armor and mitigation substantially reduce its raw damage. Tank damage feeds your ult 40% slower, though, so don't farm tank HP as your primary ult-charge plan.
- **The verified Bastion breakpoint**: a full Tracer Pulse Bomb stick deals 355 damage. Bastion's 350 total HP (250 health + 100 armor) looks like it should die — it does **not**. Armor's flat damage reduction (the 5 stick halves to 2.5, the 350 explosion loses 7) leaves him at roughly **4.5 HP** in Recon, and full Assault has Ironclad on top. This is a genuinely useful number: if you're Bastion and you eat a Tracer bomb stick at full HP, do not panic-cancel your form — you almost certainly live and can still fire back once, and if you're playing against Bastion, that means Pulse Bomb alone is not a guaranteed pick unless he's already taken chip damage first.
- **Recon vs squishies**: 138 DPS while firing means a clean, uninterrupted 25-round clip (no headshots) deals 575 — enough to kill any 250 HP-and-under hero without ever transforming, assuming you land every shot, which is why Recon mode is not "just the mode you travel in."

### Macro playstyle

Bastion has two viable playstyles that both cycle around the same resource — your Assault window — and you pick one per game based on comp, not per fight:

- **Ballbuster**: classic shield-into-barrier setup, sit behind a Reinhardt/Sigma/Orisa and clonk Assault into whatever is exposed. Works in poke-brawl comps where the enemy runs a frontline tank you can punish for standing still.
- **Flanker**: take short-to-medium off-angles, time your Assault burst to catch backline squishies, and disengage before the enemy regroups. Works better in poke and dive-adjacent comps where there's no shield to hide behind.

Both styles run on the same discipline: **have cover, have line of sight on the enemy, have distance from flank routes, and have a rotation option both aggressive and defensive.** The critical macro rule from both Spilo and Kajor's guide: time your Assault activation to roughly half a second *after* your tank's engage, not simultaneously with it — this is the "pickpocket at the fireworks show" principle. If you pop turret the instant your Winston lands, the enemy sees both threats at once and reacts to both; if you wait half a second, their attention is locked on the loud threat (your tank) and you get a free burst window on their backline. The deeper your flank and the higher the enemy's skill, the more that half-second matters — coordinated teams punish premature transforms instantly.

Target priority in Assault: prioritize whoever is **both dangerous and currently unable to mitigate** — a fortified Orisa is a bad target even though tanks look tempting, because her cooldown negates your burst; an exposed Soldier: 76 standing in the open with no cover is the correct target even though "kill the tank" is the reflexive read. Bastion rewards reading defensive cooldowns, not reflexively focusing the biggest hitbox.

**Reconfigure timing is a half-second discipline, not a reflex.** Both Kajor's and Spilo's coaching converge on the same principle from different angles: transform *after* your tank's engagement has already drawn attention, not simultaneously with it. Popping Assault the instant your tank lands is announcing two threats at once and the enemy team splits attention evenly between them; waiting even half a second means their crosshairs and cooldowns are already spent reacting to the loud threat, and your burst window opens against people who aren't looking at you yet. The deeper the flank and the higher the rank, the more that half-second of patience matters — it is the single highest-leverage timing decision in the kit, ahead of aim.

On lost fights, disengage into Recon immediately — you have zero comeback tools once your Assault and grenade are both down, so staggering respawns as Bastion is unusually costly; you contribute nothing to a fight you can't burst.

### Micro playstyle

Aim in Recon is straight hitscan tracking with a tight, no-spread beam — treat it like a Soldier: 76 rifle with slightly less range and DPS but perfect accuracy; land headshots, since Recon is your only form that critical-hits. In Assault, aim is closer to "point it at the largest part of the target and hold" given the 2° spread and lack of headshot multiplier — precision matters far less than positioning and not getting flanked mid-burst.

Grenade sequencing: lead it, don't chase — arc it slightly ahead of a moving target and walk into the explosion timing, don't try to track with it. The bomb-jump tech (fire the grenade at your own feet, jump exactly as it detonates) is a genuine mobility tool for reaching otherwise-unreachable high ground, and stacking it with a Reconfigure cast (fire nade → immediately start transforming → jump right as it explodes) overlaps your transformation downtime with the jump's air time, giving you a burst of speed the enemy will not expect. Use this sparingly and only when your team has map control — you lose your Assault window for 12 seconds if you burn it on traversal instead of a fight.

**Grenade-into-Assault as a lockdown combo, not just for damage.** Awkward's framing: firing the sticky at a target right before transforming knocks them airborne, and an airborne target has no ground to strafe on — it's the closest thing Bastion has to a hard CC lockdown, and it's what lets the follow-up Assault burst actually connect instead of chasing a strafing hitbox. Use it specifically when you want to guarantee the burst lands, not just when the grenade is off cooldown.

**"Surprise," concretely.** Awkward's single organizing rule for the difference between a Plat and a Champion Bastion is not mechanical, it's timing discipline around visibility: the moment the enemy *sees* you begin transforming, your value has already been spent, because they can simply back off and wait out the 5-second window. The fix is to disappear from view for a beat — break line of sight, let their attention fully land on your team's engagement — and only then pop Assault, so the first thing they register is already 360 DPS in their face. Popping the instant it's off cooldown, in the open, in full view, is the single biggest habit separating low-rank from high-rank Bastion play, ahead of aim or turret placement.

Never hold left-click through a miss — trigger discipline matters because both weapons are precise enough that spraying blind wastes ammo and gives away your position. Reload during the 3-second Specialist passive window after a kill whenever possible; it's a free 1.5× reload speed you should be chaining kills around, not an afterthought.

### What to DO

- Treat Recon as a real mid-range weapon, not just a travel mode — use it to apply accurate pressure while staying out of open sniper sightlines.
- Cycle Assault around your team's engage timing, roughly half a second late.
- Use the grenade constantly — it's your highest-value cooldown for both burst damage and mobility, and it's up nearly every engagement (8s base, faster with Configuration Reload).
- Cancel Assault the instant you don't get value — the 12s cooldown restarts the moment you leave the form, so bailing early costs you nothing extra.
- Play off-angles with real rotation options, not a single committed hard flank.

### What to AVOID

- Don't jam your face into close range assuming Ironclad and armor make you a brawler — your hitbox is enormous and any competent close-range hero (Genji, Reaper, Junkrat, Venture, Torbjörn with Overload) wins that fight.
- Don't pre-fire Assault the moment it's up; a visible, early transform lets the enemy simply wait you out and then walk through you once it's down.
- Don't focus a defensively-cooled tank (Fortify Orisa, Barrier Sigma) just because it's the biggest target in front of you — that's the single most common low-rank misplay and it wastes your entire burst window.
- Don't treat him as a pure "pick this to bully tanks" hero — several tanks (Sigma, Orisa with cooldowns up, situational Roadhog/Doomfist/D.Va) actively beat Bastion 1v1, and assuming an easy matchup is how low-rank Bastions lose their turret for nothing.
- Don't overstay a flank window — the higher the rank, the smaller and more punished your flank timing becomes; if you're spotted, disengage rather than commit further.
- **Don't mistake 350 effective HP for invincibility.** Awkward's specific warning, repeated across a full VOD: Bastion's size and health pool create a false sense of safety that leads to walking into obvious shooting lanes ("very difficult to miss me, if I'm being honest") — the hitbox and lack of mobility mean every point of that HP still gets spent fast against focus fire, and greedy over-extensions off a flank are punished at every rank, not just high ones.

### Matchups

**DPS matchup**: Echo can be forced into face-to-face fights with Bastion on layouts that are hard to flank, where his hitscan pressure matters. King of the Hill and Flashpoint are the opposite case: their flank routes give Echo more ways to go around you. At close range, Junkrat is dangerous rather than free, and Genji, Venture, Reaper and other brawlers punish an overextended Bastion. Cassidy is the DPS you do beat in Assault: Ironclad blunts Peacekeeper (Counterwatch +1.7 for Bastion).

**DPS that beat you**: **Genji** (counter rating +7.6 vs you — Deflect eats your burst and his mobility escapes your Assault penalty), **Tracer** (+6.5 — her Pulse Bomb nearly kills you outright and her mobility means she dictates the engage), **Hanzo** (+5.1 — one-shot potential on your oversized hitbox from range you can't easily close). Snipers generally are a bad matchup band for you, not just Hanzo — Spilo is explicit that "Bastion's matchup versus snipers is not good," so treat **Widowmaker** the same way even though she isn't in the counter-rating dataset: her one-shot headshot threatens your oversized hitbox from a range neither Recon nor Assault closes safely, and Ironclad's flat reduction does little against a single huge hit. A **Symmetra** running the Hovering Barrier build is also a real check on you specifically: her perk build is explicitly tuned to counter "long-range hitscan DPS with high burst damage that is impeded by barriers," naming Bastion alongside Cassidy and Soldier: 76 — the barrier denies your Assault burst line of sight outright (Nerdbrain).

**Tanks you beat**: Winston is punishable while Reconfigure is available, and Reinhardt’s barrier melts to Assault. Wrecking Ball is conditional: Bastion catches him in compressed chokes, but Ball can bait the turret and leave on maps with room to roll. **Zarya** is a burst counter after her bubbles are spent, but congested maps let her reach you. Roadhog is favourable on the stats (Counterwatch +10.8, pre-rework data) but not a free shred: Hook can pull you out of the angle, so keep Assault ready for his commitment.

**Tanks that beat you**: Sigma is "terrible" for Bastion per Spilo — Accretion plus a barrier to hide behind lets Sigma out-trade you before your burst lands. Orisa with cooldowns available (Fortify + Javelin Spin) denies your entire burst window. Roadhog's hook, situational Doomfist, D.Va, and map-dependent Wrecking Ball or congested-map Zarya can all flip the 1v1. This is the core reason his win rate stays mediocre: **he does not automatically counter tanks anymore**, and high-rank play means respecting these matchups rather than reflexively clonking into Assault.

**Supports that ruin you**: **Ana** (top ban target, +4.2 rating, 28% pick rate — Sleep Dart cancels your Assault and forces you back to a defenseless Recon state, Biotic Grenade cripples your burst and healing), **Kiriko** (+3.8, 27% pick rate — Suzu can save a target you thought was dead), **Illari** (+5.1), **Mercy** (+2.8 — enables her whole team to outheal your Recon poke while she's nearly unkillable herself if she plays safe).

### Synergies

**Best tank pairing: Reinhardt or Sigma** — a barrier gives you a safe reconfigure window and lets you commit to Assault without exposing yourself mid-transform; Counterwatch’s current duo data has D.Mon as a top-3 partner (52.4% combined win rate) for the same shield-cover reason. **Best DPS pairing: Torbjörn (53.9% combined) and Symmetra (53.7%)** — both hold the same backline turret-adjacent real estate as you, reinforcing chokepoints rather than competing for space, and Torbjörn's Overload/turret damage stacks target pressure onto whoever you're focusing.

**Support synergy**: a friendly Mercy's damage boost on your Assault burst is devastating (menacing firepower, per the wiki strategy notes), and Ana's Nano Boost is best timed to land *during* your transform animation rather than before it, so you don't waste its duration on the cast time.

**Anti-synergy on your own team**: heavy-dive comps (Winston/Ball/Doomfist engage) leave you completely unsupported — you cannot keep pace with dive tempo and end up isolated on the backline exactly like the enemy team wants. Bastion wants a comp that holds ground, not one that constantly relocates.

### Maps

**Best**: Circuit Royal (50.6%), Shambali Monastery (49.8%), Blizzard World (49.5%) and Antarctic Peninsula (49.4%). **Worst**: Ilios (46.8%), Suravasa (47.1%) and New Queen Street (47.4%). These maps reward or punish his ability to hold a mid-range angle with cover to retreat into.

**By mode** (win rate): Escort 48.8%, Hybrid 48.7%, Control 47.9%, Push 47.7%, Flashpoint 47.4% — he performs best on Escort/Hybrid where a payload gives a natural chokepoint to hold Assault behind, and worst on Flashpoint where the constantly-shifting frontline denies him a stable angle to set up rotational options from.

**Push specifically**: the grenade-into-Reconfigure high-ground tech (fire nade at feet, start transforming, jump as it detonates) has above-average value here because defenders naturally hold more high ground as attackers push — use it to contest ground you otherwise couldn't reach, but only when your team isn't mid-fight and needs your Assault cooldown available.

### Tricks & tech

- **Nade-jump**: fire A-36 at your feet, walk onto it, jump exactly as it detonates for a large vertical boost — the highest consistent height is achievable on flat ground with a direct hit under your feet.
- **Nade + Reconfigure overlap**: chain the nade-jump with an immediate Reconfigure cast so the cast's downtime overlaps the jump's airtime, giving you a burst of movement speed mid-transform that looks like nothing the enemy has seen from Bastion before.
- **Cancel discipline**: exiting Assault the moment it stops earning value restarts the 12s cooldown immediately — there's no penalty for bailing early, so never force a bad Assault window to completion.
- **Audio/positional cue**: because Recon has no back-weakspot but Assault does (behind the model), rotate your idle facing in Assault toward the most likely flank angle, not toward your primary target, whenever you're not actively bursting.
- **Grenade through Deflect**: firing the grenade at the ground near a Deflecting Genji still lands the AoE explosion even though the direct-hit projectile is reflected — useful for chip damage without eating a reflected bomb yourself, at the cost of near-zero direct damage.

### Ult usage

Artillery costs 2050 points and, remember, damage dealt to tanks charges it 40% slower — farming a shielded Reinhardt is a slow way to your ult compared to trading with squishies. Use it two ways: **to secure a pick** (pre-fight or mid-fight on a single clustered, low-mobility target — Zenyatta, a scoped Widowmaker, anyone who can't dash away between your 1.25s-delay shots) or **to zone space** (cover a high-ground angle the enemy controls, timed so it lands exactly as they're forced to react to something else, like a teammate's own ultimate or an aggressive push). The single biggest execution error is firing all three shots in a predictable rhythm (1-2-3 evenly spaced); instead fire shot one to force movement, read the strafe direction, then fire two and three faster to actually connect — or front-load 1-2 quickly and finish with a read on 3. Stationary or slow targets can be deleted outright by a full 3-shot hit: the 550 center damage totals 1,650 if all three land, but that requires the target to remain predictable. Hold it when the enemy has no clustered, slow, or predictable targets available — a wasted Artillery on a scattering enemy team produces almost nothing.

**Against a genuinely grouped enemy team, prioritize covering surface area over sequencing shots on one body.** Awkward's correction to the "read the strafe, fire faster" default: when multiple enemies are stacked together (not one isolated target), fire all three shots to hit as much of the cluster as close to simultaneously as possible rather than chaining them onto a single strafe read — the value of a grouped-target Artillery comes from denying the whole group room to stand, not from perfecting the kill on one hero. Pick the sequencing rule that matches what's actually in front of you: single mobile target → read-and-chase: a grouped team → spread for coverage.

### Learning path

1. **Drill Recon accuracy first** — spend time in the range hitting moving-target headshots with the submachine gun before ever touching Assault; it's your only crit-capable weapon and most new Bastions never learn to use it as a real gun.
2. **Benchmark 1: land the nade-jump consistently** on a stationary target before trying it in a real match — if you can't hit the ground under your own feet reliably, you'll waste the grenade cooldown in games.
3. **Benchmark 2: track your Assault "wasted window" rate** — count how often you transform and get zero kills/meaningful damage versus how often you cancel early; champion-level Bastions cancel far more than they force.
4. **Benchmark 3: identify target priority correctly** in VOD review — pause every time you enter Assault and ask whether the target you focused was actually the most vulnerable, not just the most obvious.
5. **The common plateau**: mid-rank Bastions get stuck treating him as "the hero that beats tanks by holding left-click," never learning that his real value is burst-timing and target discrimination — this caps them hard once they face any coordinated team, because the read-and-react layer (half-second-late engages, canceling bad windows, respecting tank cooldowns) is where all of his actual skill expression lives.

### Sources

- https://overwatch.fandom.com/wiki/Bastion (weapon/ability/perk numbers, balance change log, health/armor infobox via action=raw)
- https://www.counterwatch.gg/stats/overwatch/heroes/bastion (win rate, tier, rank-by-rank table, counters, duos, maps, mode splits)
- https://www.counterwatch.gg/stats/overwatch/tier-list (cross-hero tier context)
- https://owperks.com/en/damages/bastion (perk pick rates)
- Reddit context via web search (site:reddit.com), r/Overwatch and r/overwatch2 threads on the Pulse Bomb/armor breakpoint and general rework reception — anonymous Reddit API was rate-limited, so this used search snippets rather than full thread pulls, consistent with the fallback allowed for this task.
- YouTube — Kajor, "How Bastion Broke The Pros…AGAIN?! | Bastion Guide" (channel: Kajor, transcript saved as `bastion-kajor-broke-pros.txt` is embedded within the existing shared mega-guide transcript `mercy-kajor-megaguide-full.txt`, lines ~5147–5518, which contains Kajor's dedicated Bastion segment)
- YouTube — Spilo Coaching, "The Complete Bastion Guide (Bronze to Champion)" (2026-02-20), transcript saved as `transcripts/bastion-spilo-complete.txt`
- YouTube — Awkward, "Most Players Don't Play Bastion Correctly" (2026-05-09), transcript saved as `transcripts/bastion-awkward-mostplayers.txt` — the "surprise, don't telegraph" Reconfigure principle, grenade-into-Assault as an air-lockdown combo, simultaneous-vs-sequenced Artillery targeting, and the 350-HP false-safety warning.
- YouTube — xRyoto, "Bastion 101 | xRyoto's Guide To Bastion" — kit fundamentals from a 350-hour Bastion player, cross-checked against and confirming the wiki's ability numbers (some older values, e.g. "armored artillery" and 55-damage hammer, are superseded by the Kit table above). https://youtu.be/b3JMB6x1mzo
- YouTube — Kajor, "How to Play EVERY DPS In Overwatch 2" (mega-guide), Bastion section — ballbuster-vs-flanker taxonomy, the pickpocket-at-the-fireworks-show timing analogy, four positional guidelines, tank-vs-poke-vs-dive comp breakdown. https://youtu.be/GhecOC7GkAM
