## Freja

Recon Damage. Poke-first hybrid with dive-grade verticality — a projectile sniper who buys her angles with movement instead of with a scope. Effective band is roughly 15–40 m: close enough that a 125 m/s bolt leads cleanly, far enough that hitscan has to work for the trade. Current standing in Counterwatch data, refreshed 1 Oct 2026: **48.3% win rate over 88,962 tracked 5v5 matches, 7% pick, Tier D**, peaking at 49.3% in Diamond and dipping to 47.6% in GM+. She no longer two-shots a 225 HP target with two body bolts.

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

**Minor — Relentless Barrage (77% pick):** direct Take Aim hits refund **5** auto bolts (was 8 before 8 Sept). **Momentum Boost (23%):** Quick Dash distance +20% → 23.3 m/s horizontal, 12.3 m/s vertical.

The 77/23 split is current community data. Barrage still gives an infinite loop — bolt, five crossbow shots, bolt — but the nerf capped that loop at exactly 5 shots per landed direct, and the loop only pays against bodies big enough to hit reliably, i.e. tanks, which return **40% less ult and perk progress**. Momentum Boost is unconditional: +3.3 m/s on *both* dash charges is more escape range, more reachable roofs, and a wider dash-peek. Take Barrage only when the enemy tank is Roadhog/Mauga/Winston/Wrecking Ball and you expect a sustained poke lane; take Momentum Boost into dive, on flat maps (Flashpoint, Push), and any time your dashes are being spent as escapes.

*(Note: yeatle's "Ultimate Freja Guide" and Nicky's video both reference an older perk set — Frostbolts/Tracking Instinct as the minor pair and Ready to Hunt as a major option — that predates the current Relentless Barrage/Momentum Boost + Aerial Recovery/Rising Winds structure. Per sourcing policy those retired perk names are not carried into this chapter; their *technique* content — positioning, dash sequencing, angle selection — is used below where it doesn't depend on the old kit.)

**Major — Aerial Recovery (72%):** 30 HP/s from Updraft until you land. **Rising Winds (28%):** Updraft gains a second charge; since 12 May 2026 it **no longer costs height**.

Aerial Recovery is correct by default: a well-hovered Updraft keeps you airborne 3–5 s, which is 90–150 HP on a 225 pool with no other self-sustain, and it converts chip into free resets against poke. Rising Winds is the dive/verticality answer and its 28% share pairs a second escape with a second angle — a second Updraft is a second escape *and* a second angle on maps with two distinct roof lanes (Gibraltar, Shambali, Rialto). Rule: hitscan mirror or long poke → Aerial Recovery. Winston/D.Va/Genji/Tracer on the enemy team, or a map where you rotate between two high grounds → Rising Winds.

### Damage breakpoints

One full Take Aim on a body = **110** (35 + 75 centered). One with a headshot direct = **145**.

- **225 HP** (Sojourn, Widow, Sombra, Pharah, Echo, Mercy, Kiriko, Lúcio, Moira, Juno, Wuyang, Jetpack Cat, the mirror): two body bolts = **220. Leaves 5 HP.** This is the nerf. You need one crossbow tick (248), or one headshot direct (255).
- **250 HP** (Cassidy, Ashe, Soldier, Genji, Hanzo, Ana, Bap, Zen, Mizuki, Illari, Venture, Anran, Sierra, Shion, Emre, Lifeweaver): two bolts + **two** crossbows = 276. Two bolts + one crossbow is 248 and leaves them alive. One headshot direct fixes it in one input (255).
- **175 HP Tracer:** one bolt (110) + three crossbows (194). Two crossbows leaves 9.
- **Crossbow-only, post-nerf:** 8 body shots = 224 — one short of 225. 4 headshots = 224 — also one short. At 30 damage both of those killed. Count to **nine body / five head** on a 225, nine body on a 250 (252); five headshots deal 280.
- **Global −30% anti-heal** doesn't change your arithmetic, it changes the clock: a 225 target left at 5 HP by a double-bolt now needs ~1.4× the healing time to get back over your breakpoint, which is exactly the window your crossbow spam or a teammate's follow-up closes. Land the bolts, then keep tapping — do not disengage on a "failed" combo.
- **Tanks** (5v5 HP): a full 15-round magazine is **420** to unarmored health. Roadhog (750) is two magazines; Junker Queen/Doomfist (525) is one magazine plus five. Armor subtracts 7 per damage instance: a crossbow bolt becomes **21**, and because Take Aim's impact and its 0.8 s-delayed explosion land as separate instances, a direct bolt into armor is roughly 28 + 68 = **96** rather than 110. A Relentless Barrage cycle (bolt + 5 crossbows) is **250** into a soft body, ~**201** into armor.

### Macro playstyle

Freja is the lone-wolf angle in a poke formation: Counterwatch lists Poke as her best fit, and Kajor describes a three-pronged setup — tank down main, dive DPS wide, Freja alone on a vertical angle within line-of-sight of one support but not inside the clump. Her whole macro thesis is that she can take *both* the Cassidy angle and the Genji angle on the same map, so pick the angle from enemy positions, not from habit: list where the enemy hitscan and the enemy dive are before the fight starts, then commit.

Nicky's three-rule framework is the cleanest summary of the above and worth internalizing as a checklist: **(1) fly high and stay alive** — use Updraft to float into angles the enemy team is not physically looking at (they are watching your tank at ground level; height alone breaks their tracking reps even when you're technically inside their FOV), and abuse cover the way a ground hitscan would. **(2) play the dash for cooldowns, not kills** — every landed bolt that doesn't secure a pick is still forcing the enemy to disengage or burn a resource, and that pressure compounds into the pick a fight or two later. **(3) a greedy tank is a free punish** — Freja's burst is high enough that any tank stepping even slightly out of position (before their shield/block/bubble is up again) eats a combo that a slower hero could not land in time.

Time engagements to a teammate's commitment specifically: Nicky times his engagement to a teammate's commitment, on the logic that the enemy's attention is provably on the ground threat at that exact moment, which is when a vertical angle is most invisible. The same discipline applies in reverse when your team is not ready — "sometimes doing nothing is better" than floating in for a marginal poke, since a whiffed Updraft with both dashes down is a guaranteed death to any coordinated punish.

Cooldown economy is the golden rule from Kajor's pro breakdown: **first dash for damage, second dash for escape.** Two charges on a 4.5 s cooldown means the third bolt in a chain is almost always paid for with your life insurance. Break the rule only when you're unscouted or so far out that nothing can reach you.

Ult economy is her structural edge. 1750 charge plus Bounty Hunting's 33% per three final blows means Kajor observed **5–6 Bolas in a ten-minute game where most DPS get 3–4** — only Tracer matches her. That means Bola is a resource you spend to *start* fights, not to save them. Farm it on squishies: tanks pay 40% less, so a Roadhog you're chipping for 2,500 damage yields less charge than 1,750 into backline bodies, and tank final blows into a three-stack are often not available anyway.

First fight: take height before the doors open (Updraft into a spawn-door sightline is 15–20% free charge on several maps), then fall back to a repeatable angle. Won fights: don't chase — re-hover and hold the re-entry choke; your reveal is what stops the enemy regroup from being invisible. Lost fights: your dash pair gives you a strong disengage, so preserve it for a lost fight. Stagger discipline matters more than for most DPS because Bounty Hunting's progress survives death but your angle does not — rejoin with your team so the first Bola lands into a set fight.

### Micro playstyle

The base combo is **hold Take Aim → fire → dash → fire**, one held input plus two taps. Holding scope through the dash re-applies the 1 s slow and the −90% gravity, which is what lets you hang in the air and aim. Dash *without* directional input to vault straight up — many small ledges are reachable without spending Updraft at all.

**Play the hero like a "Far Echo," not a duelist (yeatle).** Keep range, control the sides of the map, and treat a fair grounded 1v1 as a last resort rather than your win condition — her strength is peek-a-boo, not a stand-and-trade fight. Shoot and hide until the skill shot lands, then clean up rather than committing to a prolonged exchange.

Movement tech, in order of value:

1. **Scope-cancel momentum stacking.** Tap Take Aim in the first ~0.3 s of a jump, dash, or Updraft animation and the height gained increases substantially; it chains (jump → dash → scope → dash → scope). Late taps do nothing.
2. **Never let the 1 s slow expire.** Letting it run out puts scope on an internal lockout and you drop. Pulse it — scope, unscope, scope — to hold altitude for 4–5 s.
3. **S-key dashing.** Backward movement is slower in Overwatch, so dashing with the S key (or stick pulled back) produces far less crosshair displacement than W or strafe dashes. Use it whenever you want three tight bolts rather than an evasive pattern.
4. **Corner Updrafts.** Updraft is loud and telegraphed. Drift behind a wall, Updraft there, hover, then crest. It reduces the warning before you crest and you arrive already looking at a player whose crosshair is at head height on the ground.
5. **Dash-peek.** At close range, spend the dash purely as a Tracer-style reposition after a quick-scope: scope, fire, dash sideways, crossbow, repeat. Standing still in scope at 20% move speed in front of a Cassidy is death.
6. **Bunny-hop the dash landing (yeatle).** Hold the jump input as you land out of a Quick Dash and you preserve horizontal momentum into the next input instead of losing it to ground friction — small individually, but it stacks across a fight and is the difference between reaching cover a half-second sooner or eating the finishing shot.

Aim: this is projectile leading at 125 m/s plus a 0.8 s fuse, so you are predicting *two* things — where they'll be at impact and whether they can leave the 2.5 m blast before it goes off. Deliberately aimed bolts beat flicked ones at every rank; the explosion punishes a missed lead anyway, and it forces a predictable strafe you can pre-aim the next bolt into. Learn strafe animations individually (Baptiste's jump arc, Juno's glide, Lúcio's wall-ride rise, Sojourn's diagonal slide). Against Tracer specifically, yeatle's rule is to hipfire rather than committing scope: a hit doesn't come close to a kill on her low HP pool at range, so the goal of the exchange is to force her Recall, not to land the bolt — and a vertical dash-hop mid-chase is enough to break her tracking and buy the flick. Reload discipline: 15 rounds, 1.6 s — top off in cover during Take Aim's reload, never mid-hover.

### What to DO

- Open every duel with verticality. Peeking flat is throwing: the enemy has thousands of reps tracking horizontally and very few tracking a target that appears 6 m above eye level.
- Bolt the floor at their feet when you can't get the body — splash still damages, still applies your reveal if they're under half, and dictates their next strafe.
- Shoot Reinhardt's and Brigitte's shields when they're walking toward you: the bolt sticks to the barrier, and if it drops (Fire Strike, Whip Shot) the explosion lands on them.
- Solo-Bola. It's a 200-damage single-target ult you get 5–6 times a game — using it on one walking support is correct, not greedy. Bola also instantly reloads Take Aim, so ult → immediate bolt is a real combo.
- Use Bola on the immobile and the committed: a bubble-less Winston, a post-slam Wrecking Ball (pair it with a teammate hinder, Cassidy's nade or Mizuki's chain), a burrowing Venture at the emergence point, a Doomfist or Hazard already blocking.
- Bait first, commit second. One bolt makes Genji deflect, Reaper wraith, Moira fade, Kiriko TP/Suzu, Zen pop Trans. Spend one bolt, watch the cooldown burn, then dump everything.
- Ping revealed targets. Recon's 3.5 s reveal is only yours visually, so a ping shares the callout.
- **Use vision to pre-shape the fight, not just to shoot (Nicky).** With a reveal or a wallhack view of the enemy's low-health targets, you already know roughly where their supports are routing to protect them — swing to the side that creates a "hallway": a narrow gap between two pieces of cover that forces the enemy to funnel single-file. A bolt lined up on a hallway threatens two targets at once instead of one.
- **Take height before the door opens.** Nicky's round-start habit: the instant Updraft is off cooldown at the start of a fight, go straight to the highest reachable point on the map, even if it means giving up ground-level poke for a few seconds — most teams are looking down at the tank, not up, so the opening angle is nearly always free damage.

### What to AVOID

- Dumping both dashes into a tank's active mitigation (Hog's Take a Breather, Ram/Doom/Hazard block, Orisa Fortify, Zarya bubble, Sigma shield, DM). It feels productive, it isn't, and it charges nothing but Zarya.
- The popular "Freja is a tank-spam hero" framing. Tank damage pays 40% less ult and perk progress, and the Barrage loop exists to *punish over-extension*, not to farm. When Updraft is up, that window belongs to a squishy.
- Hovering without lateral cover in a hitscan matchup. You're a 225 HP kite. Updraft near a wall you can drop behind.
- Letting Take Aim's slow run to expiry mid-air, or Updrafting straight up into an open skybox — cancel the crest with a dash if you'd otherwise peak in a sightline.
- Assuming the old two-tap. Two body bolts on a 225 leaves 5 HP; commit the follow-up crossbow before you rotate off.
- Casting Bola in the open. 1.04 s of cast with a 90% self-slow at the end and no abilities available is a free kill for anything watching you.

### Matchups

**You beat:** Pharah and Echo — both are 225 HP; meet them in the air and get close so your lead shortens. Junkrat and Bastion (large, ground-bound targets). Hanzo from an Updraft angle. Widowmaker is conditional: the angle helps, but counters.md calls her a counter on flat sniper maps. Sojourn once her rail is spent. Brigitte and Zenyatta among supports, both of whom you outrange and neither of whom can contest height.

**You lose to:** Sombra is a major answer: Freja has no CC, and Translocator can escape the bolt fuse; Kajor says Sombra disappears from pro lobbies when Freja is banned (provisional: pre-rework source; she is a support since 6 Oct 2026 and Translocator range fell to 12.25 m). Ashe and Cassidy — hitscan that can punish your slowed scope; peek Ashe as if she always lands the head-body, i.e. only at full HP and only once per cooldown cycle. Tracer and Genji on flat maps where verticality doesn't exist. Emre is conditional: Asydix says Freja counters him during Override Protocol, but otherwise lists him among her hitscan threats.

**Tanks:** D.Va is her hardest tank matchup — Defense Matrix eats your bolts outright and Boosters close 20 m before your dash can pay for itself; hold your distance the way you would against a Hog hook. Winston is favourable when he is alone, because you burst his bubble fast; save Updraft against a Winston-led dive. Roadhog and Mauga are the Barrage farm, but don't peek Mauga into Cardiac Overdrive, and stop firing bolts into Roadhog's front while Trash Compactor (10s, lasts 2s) is up: it absorbs projectiles and fires them back as an explosive (75-200 damage). Zarya punishes undisciplined bolts; track her bubbles and burst in the gap. Ramattra's reworked Vortex catching you mid-air is dangerous — hold a dash for it. Orisa, Sigma, Reinhardt and Wrecking Ball are all shield/matrix walls for your bolt; shoot them only as filler.

**Supports who ruin you:** Illari is Counterwatch's largest stat-only counter rating (+9.5); no creator in the corpus names her as a Freja counter; the stat case is a pylon that out-sustains your chip plus a hitscan that contests your hover. Juno can regenerate through a double-bolt when Glide Boost triggers her passive regen, which is why "I hit both and she lived" happens. Kiriko's Suzu cleanses the stick and the Bola; spend one bolt to bait it. Mercy self-heals through the 5 HP gap. Ana's sniper perk shreds a 225 pool — check the scoreboard for it. Moira fades out of everything, including the ult.

### Synergies

Best tank is anything that forces the enemy to hold still where your 0.8 s fuse doesn't matter and your angle is protected. Current Counterwatch duos are **Torbjörn (54.0%)**, **Symmetra (53.2%)**, **Zenyatta (52.9%)** and **D.Mon (52.5%)**. Zenyatta is also the mechanical fit: Discord (+30% damage taken) turns two body bolts (220) into 286, closing the breakpoint the September nerf opened. Winston/Doomfist dives that commit the enemy backline into an open room are the cleanest Bola setups. Mizuki's chain and Cassidy's nade are the hinder setups that make Bola land on mobile targets. Hard anti-synergy: a second air-dependent hero (Pharah, Echo) who shares your skybox and your hitscan counter-pick, and any comp that wants you inside the 5-man clump — Freja on the tank's shoulder generates no angle and no reveal.

### Maps

Current Counterwatch map leaders are **Numbani 50.5%, Oasis 50.0%, Ilios 49.9%, Route 66 49.9%, Watchpoint: Gibraltar 49.8%.** Worst: **Runasapi 46.3%, Neon Junction 46.7%, Rialto 46.9%.** By mode: Escort 48.7%, Control 48.6%, Flashpoint 48.2%, Hybrid 48.0%, Push 47.6%.

- **Ilios (Control).** Ruins: the ledge above the point is standable without cooldowns — combo from there and you're outside the HUD's natural scan zone. Lighthouse: skip the obvious open high ground everyone contests; hold the side building and dash up one level to peek faster, breaking the barriers for line-of-sight. Well: three stacked roof levels — escalate one tier each time they adapt, and the top tier sees their high ground, their choke and their spawn exit.
- **Shambali / Rialto / Junkertown (Escort).** All three have roofs you can hold indefinitely with scope-pulsing while both dashes recharge (4.5 s each — count them). On Junkertown you can perch on the structure past the first choke with one dash and hold Bola for the door. Rialto's rooftops are the standard Widow answer: arrive from above and she never gets the flat duel she wants.
- **Circuit Royal (Escort).** On defense, hover-peek instead of body-peeking the long lane — showing 30% of your model to an Ashe is the difference between a trade and a death.
- **King's Row / Midtown / Eichenwalde / Paraíso (Hybrid).** Chokes are your best splash real estate — King's Row's first choke funnels bodies into 2.5 m blast radii. Midtown: the spawn-exit peek is free ult charge at round start. Paraíso: the tree-side high ground is quiet to reach and you can shoot through foliage gaps, which most players don't check.
- **Push / Flashpoint.** Neon Junction and Runasapi are her floor for the same reason: flat, tight, and full of forced frontal contests where 225 HP and a 1 s scope slow are liabilities. On New Junk City, the value comes from unreachable perimeter positions where the golden rule can be ignored — you can spend both dashes on damage because nothing can punish you.

### Tricks & tech

- Take Aim's −90% gravity means jumping *into* scope reaches heights a plain jump cannot; chain it with the non-directional dash to climb without Updraft.
- Bola reloads a spent Take Aim instantly — ult → bolt is faster than ult → wait 1.5 s.
- The bolt sticks to barriers; a Reinhardt walking forward carries his own explosion with him when the shield drops.
- Doomfist and Hazard: land the bolt on the tail end of their block and the 0.8 s fuse detonates after block expires.
- Mei's Cryo-Freeze is a fixed timer — stick the block late so she exits into the detonation.
- The bolt's impact VFX and audio panic players into cooldowns. Genji deflects on the first stick almost every time; spend one bolt, then commit.
- A stuck bolt is stripped by Phased — Sombra, Reaper and Moira genuinely escape the damage, so don't count it as dealt.
- Hunt invisible Sombras with crossbow taps rather than Take Aim or Bola, since taps don't lock you out of the weapon.
- Mizuki: hit him once in dash form, then pre-fire bolts onto his Katashiro doll — panicked Mizukis teleport back into your explosions.
- Counting dashes aloud (4.5 s each) is how roof-holders know when they're allowed to take the next peek.

### Ult usage

1750 charge, ~1 damage per point, −40% off tanks — so roughly 1,750 damage into squishies or ~2,900 into a tank buys one Bola, and three final blows shortcut 33% of it. Hold Bola for one of four setups: a support who has just walked up to save their tank (the catch-22 Kajor identifies — they walk and eat Bola, or they don't and their tank dies); a mobility hero whose escape you've already baited; an immobile target (Ana, Widow, Bastion, Torb) at a range where the 70 m/s projectile still arrives; or a flank where you appear from an angle they haven't scanned. It loses value against Suzu, Fade, Wraith, translocate, Lifeweaver Grip, Defense Matrix, Sigma's kit, and any reasonable spread — the pull only reaches 5 m. Bait it out of relevance by forcing Suzu/Grip with a single bolt first. Because you get it back so fast, a Bola spent on one confirmed pick beats a Bola held for a team-wipe that never materialises.

### Learning path

Drill in order: (1) hold-scope shoot-dash-shoot until it's one motion, against a moving bot, not a static one; (2) scope-cancel height stacking — jump, dash, Updraft, all with the early tap; (3) hover maintenance without letting the slow expire; (4) strafe-read reps in a Pharah-only or Vaxta-style custom, since Freja's misses generate nearly zero value.

Benchmarks: **hold altitude for ≥4 s** off a single Updraft while firing two bolts; **≥45% Take Aim direct-hit rate** over a session (the explosion carries misses, so this is the honest number); **deaths ≤7.4 per 10 minutes** — the current tracked average for the hero, below the DPS role average of 7.8 — while keeping 5+ Bolas per ten-minute game.

The plateau is the tank-spam trap: players lock into the Barrage loop because the damage number goes up, stop taking squishy angles, and stall because 40% of that damage never becomes ult or perk progress. The fix is a rule, not a feeling — when Updraft is available, it is spent on a backline angle; the tank is what you shoot while it's on cooldown.

### Sources

- Overwatch Wiki — Freja: https://overwatch.fandom.com/wiki/Freja (all ability, perk, and balance-log values)
- Overwatch Wiki — Hit points: https://overwatch.fandom.com/wiki/Health (hero HP table, armor math)
- Counterwatch — Freja hero page: https://www.counterwatch.gg/stats/overwatch/heroes/freja (48.8% WR / 93,236 matches / rank, map and mode splits, counters, duos)
- Counterwatch — Hero tier list: https://www.counterwatch.gg/stats/overwatch/tier-list
- owperks.com — Freja perks: https://owperks.com/en/damages/freja (Relentless Barrage 76% / Momentum Boost 24%; Aerial Recovery 73% / Rising Winds 27%)
- r/FrejaMains — "Well, back to bad and no twotap": https://www.reddit.com/r/FrejaMains/comments/1waw302/well_back_to_bad_and_no_twotap/ (player testing of the 8 Sept breakpoint and Barrage loop)
- YouTube — "Why Freja Is INSANELY BROKEN…", **Kajor** (pro-play angle structure, dash golden rule, ult frequency, Sombra counter)
- YouTube — "The Ultimate Freja Guide from a Champion Freja", **Asydix** (combo mechanics, map rollouts, per-hero micro)
- YouTube — "1 Freja Tip for EVERY Hero in Overwatch", **Asydix** (matchup-by-matchup cooldown baits)
- YouTube — "The only Freja Guide you will EVER need", **Spilo** (verticality doctrine, scope-momentum stacking, S-key dash tech, tank-spam discipline)
- YouTube — "Freja Might Be Too Strong Again...", **Awkward** (post-buff feel of the faster fuse)
- YouTube — "The Ultimate FREJA Guide | Beginner to Top 500 in Overwatch 2", **yeatle** (`fCaAGw2ZcL0`) — "Far Echo" macro identity, bunny-hop dash tech, Tracer-matchup hipfire rule, GM VOD commentary (references a pre-patch perk set; technique-only usage, perk names not carried into this chapter)
- YouTube — "3 Simple Rules to Master Freja in Overwatch 2", **Nicky** (`9eGtavrkgG0`) — fly-high/CD-pressure/greedy-tank framework, engagement timing off teammate commitment, hallway positioning, high-ground-first round starts (same pre-patch-perk caveat as above)
