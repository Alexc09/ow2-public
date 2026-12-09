## Venture

Flanker sub-role, Dive archetype, close-range brawl/assassination hybrid (effective band 0-16m, real threat inside 10m). Standing: **A-tier, 52.5% win rate**, "Very high" confidence (counterwatch.gg, Season 4 2026 tier list). Venture is a combo-reliant burst hero whose value is inseparable from the *threat* of a one-shot on backline targets — even whiffed engagements are winning trades because of the attention and cooldowns they force.

### Kit — exact numbers

| Ability | Damage | Headshot | Cooldown / cast | Ammo / reload | Range | Notes |
|---|---|---|---|---|---|---|
| **Smart Excavator** (primary) | 35 direct bonus + 40→12 falloff explosion (75 max) | No | 1.67 shots/s, 1.75s reload | 8 ammo | 16m max, 2m explosion radius, 50 m/s projectile | 125 DPS firing, 95.24 DPS w/ reload. No self-damage but causes knockback. Destroyed mid-air by D.Va Defense Matrix, Sigma Kinetic Grasp, Orisa Javelin Spin, Doomfist Power Matrix, Mizuki Kekkai Sanctuary; reflected by Genji Deflect — but the explosion still detonates regardless of reflection. Baptiste Amplification Matrix boosts it only if the projectile itself passes through (splash alone does not get amped). |
| **Clobber** (quick melee, passive replacement) | 30 impact + 40 over time = 70 total | No | 1.2s (buffed from 1.6s, 14 Jul 2026) | — | 3m | ~0.2s active window for the impact hit, then DoT over the rest of a 0.7s duration. Cancellable at any time into Drill Dash, Burrow, or Tectonic Shock. Armor reduction applies only to the initial hit. Does **not** trigger Explorer's Resolve unless you have Covered in Dirt. Not reflected by Deflect. |
| **Drill Dash** | 30 first hit + 60 over 0.4s (90 total); 5 while Burrowed | No | 8s from activation; **90% accelerated** while Burrow is active | Reloads on hit? No — resets via Burrow | 10m unburrowed / 15m burrowed | Pierces barriers. Ignores DM/Kinetic Grasp. Not reflected by Deflect (Genji still gets knocked back). Interruptible by Burrow enter/exit or Tectonic Shock. Armor reduction only on first instance. 0.3s recovery after landing. |
| **Burrow** | 110→75 (max charge, 2-7m falloff), 55→37.5 (min charge, 1-3.5m falloff) | No | 8s from cast **finish** | Fully reloads weapon on entry | 4s duration underground | 0.7s enter / 0.6s emerge cast. +40% move speed underground, -25% while casting in. True invulnerability underground (cannot be targeted by anyone) except a brief exposed window when dropping off ledges. 0.2s grace period after duration ends to still charge the emerge. Lesser cleanse on entry (can't remove Stun/Knockdown/Displace/EMP hacked). Blocked from passing through Mei Ice Wall, Lifeweaver Tree of Life, Mei Cryo-Freeze. Graviton Surge/Gravitic Flux/Cage Fight can't hit you underground but can prevent activation if you're already caught, and can interrupt you if exposed on a ledge drop. |
| **Tectonic Shock** (ultimate) | 130/wave | No | 1794 cost | 4 charges, 1.11 shots/s | 25m, 23° cone, 2.5m wave height | 0.8s+0.3s cast, 7s duration, 35 m/s wave speed. Uninterruptible by CC or EMP hack. Can still Drill Dash/Burrow during it; **cannot Clobber or fire normal primary** during it. Instantly refills Smart Excavator ammo (usable only once the ult ends). Shockwaves travel along ground, climb/drop up to **1.8m** (a separate, smaller figure than the 2.5m wave height), cannot cross gaps, blocked by barriers. |
| **Explorer's Resolve** (passive) | 25 shield per ability use, 75 for Tectonic Shock | — | 3s duration, decays 30/s after, regens 19/s after 1.1s of no damage | — | — | Capped at 75 total. Granted on ability *start* (e.g. on Burrow entry, not exit). Not blocked by anti-heal. Decay timer pauses while burrowed or ulting. Clobber does not proc it without Covered in Dirt. |
| **Flanker passive** | +50/+50 healthpack bonus | — | — | — | — | Small packs 75→125, large 250→300 — but Venture only gets the **large**-pack bonus while Explorer's Resolve is active; otherwise treat large packs as normal 250. No ult charge from the bonus healing. |

HP pool: 250 flat (no separate armor/shield baseline beyond Explorer's Resolve).

### Perks

- **Minor — Deep Burrow**: Drill Dash while burrowed goes from 15m to 26.25m (+75%, buffed from the original +50%), duration scales 0.9s→1.575s. Turns Burrow-into-Dash into a near-full-screen repositioning tool, not just a poke option.
- **Minor — Excavation Exhilaration**: cooldowns tick 4x (+300%) while Tectonic Shock is active. During the ~7s ult window this can cycle Drill Dash roughly 3-4 times and Burrow at least once, letting you dash/burrow-cancel repeatedly to reposition and chain damage mid-ult.
- **Decision rule (minor)**: take Excavation Exhilaration almost by default (Kajor calls it "so bloody broke") — it makes your ult double as a mobility/disengage tool and synergizes with any playstyle. Take Deep Burrow specifically on long, open maps (New Queen Street, Circuit Royal, Havana; Kajor names Junkertown too) where you need burrow-dash to close huge gaps or escape after a bad read; it's close to dead weight on tight interior maps like Hanaoka-style corridors or King's Row Point B.
- **Major — Smart Extender**: hold to empower Excavator, doubling range 16m→32m for 4s, 12s cooldown starting when the effect *ends*. Triggers Explorer's Resolve and fully reloads on activation. KarQ's community-perk breakdown (owperks.com data) calls Smart Extender the must-pick; Kajor says, "just pick Smart Extender" — it turns Venture into a legitimate poke threat outside brawl range and the free reload/shield make it low-risk to use on cooldown.
- **Major — Covered in Dirt**: Clobber hits grant up to 40 shields (6.667 per hit tick), doesn't work through Deflect/Javelin Spin/Warding Stance. The community consensus (KarQ) is this is weaker on paper because Explorer's Resolve is capped at 75 anyway, so 40 extra shield from one Clobber use already covers over half the cap — diminishing returns unless the shield cap itself gets buffed. Take it only when you're deliberately building a brawl/close-quarters Clobber-spam style against low-range enemies (Reaper, Sombra, other melee-adjacent heroes) where you're guaranteed to land Clobber hits repeatedly; otherwise Smart Extender wins on maps with any poke distance at all.

### Damage breakpoints

Core one-shot combo: **shoot (35+splash) → Drill Dash (90) → shoot (35+splash) → Clobber (70)** ≈ up to 310 damage if every component fully connects. Add a Burrow max-charge hit (110) beforehand or interleaved and the ceiling rises to roughly 420 — comfortably lethal for anything at 250 HP or under, i.e. every support and every DPS in the roster except the odd shielded outlier.

- 250 HP kill: **land the Drill Dash** and the rest of the combo (shoot-dash-shoot-melee) reliably finishes it; if Drill Dash whiffs, you're relying on two direct shots + explosion + Clobber, which is tighter but still lethal on most 250 HP targets from point-blank.
- 200-225 HP targets die to the same combo with margin to spare even losing a component (e.g., missed melee).
- 175 HP heroes (Tracer, etc.) die to as little as two direct shots (35+splash ≈ 55-75 each) plus Drill Dash (90) — you don't need to land every hit, which is why Kajor notes Tracer duels favor Venture even at partial accuracy.
- The global -30% anti-heal on non-tanks (applied by your own damage) means once you tag a target with any hit, healers trying to top them off for the next trade are 30% less effective for the duration — factor this into whether to fully commit to a kill or peel off for the guaranteed heal-reduction value alone.
- Tanks (40% ult-charge tax applies here — don't farm them for ult): shots-to-kill on direct hits at Role Queue HP (armor's −7 per hit included) — Roadhog/Reinhardt/Mauga/D.Va 10, Zarya/Sigma 8, Junker Queen/Doomfist 7. This means brawling a low-HP dive tank (Doomfist, Zarya) is actually efficient DPS; Roadhog is a waste of ammo unless you're finishing.

### Macro playstyle

Venture occupies three frames depending on matchup and map, per Kajor's analysis: **Frontline** (posturing like a poke DPS off short angles, spamming Excavator into a held position), **Fringe** (soft-angle spam similar to how you'd play Sojourn but at half the range), and **Flanker-backline** (deep dive on isolated supports/DPS). A fourth non-engage state exists: **Burrow-as-staging**, where you burrow *past* the enemy team not to fight but to relocate to a strong off-angle behind them, then decide separately whether to engage — Kajor stresses this is underused; most guides only talk about Burrow as engage or disengage.

Engage-tool selection follows a firm rule set (Spilo, Kajor converge here): use **Burrow first** when you are far from the target or facing immobile/ranged comps (soldiers, sojourns, hitscan backlines with no gap-closer) — burrow the distance, drill-dash out of it for the reduced-cooldown finisher. Use **Drill Dash first** when you're already close or facing mobile heroes (Sombra, Tracer, Lúcio, Kiriko) — burrowing telegraphs and is too slow against blink/wall-ride escapes.

Ants' pro-tournament VOD (coached scrim footage) reinforces the same discipline from a pro-play angle: repeated callouts like "I'm digging" (Burrow) and "one, one, one" (marking a single visible target) show a high-level Venture narrating backline presence to the team in real time — the value is announced, not assumed, so a teammate can fire a follow-up cooldown the instant the target is isolated. The coach's post-fight note in that footage singles out **synchronizing rotations and communicating from the backline** as the standout habit, separate from mechanical execution: Venture's threat is a shared team resource, not a solo play.

First-fight setup: never engage on your own initiative in a vacuum. Time your dive roughly half a second *after* your tank or another diver commits, so their target is looking at the tank/Winston/Doomfist instead of you — this lets you walk in for free rather than eating a sleep/hinder pre-emptively. Play won fights by continuing to isolate: Venture's mere presence in the backline splits enemy attention and denies heals even without securing the kill (Venture OTP: "just by existing in their back I'm splitting their team, denying the heals"). Play lost fights by disengaging on cooldown discipline, not on greed — Spilo's stated failure mode is spending every cooldown on one dive and having nothing left to survive the read.

Your pick pulls your team toward committing when you commit: because Venture's value is entirely about forcing cooldowns and creating a numbers advantage elsewhere, your team should punish the moment you draw attention rather than waiting for you to solo the kill.

### Micro playstyle

Aiming is projectile-lead, not hitscan-track: Excavator travels at 50 m/s over a 16m max range, so at range you are leading movement, but inside the 5-10m brawl window (where you actually live) it is near-instant and functionally a spam weapon — hold an angle and hose. The core execution skill is the **Deep Dash cycle** (Spilo): Burrow → immediately Drill Dash out of it (this is what grants the 90% cooldown acceleration) → hold to fully recharge Burrow's charge window → Drill Dash out again. Timed correctly this lets you thread in, deal damage, and disengage using only the natural cooldown windows — it is Venture's signature movement tech and the first thing to drill in the practice range.

Sequencing rule for the kill combo: shoot → Drill Dash → shoot → Clobber, cancelling Clobber into whichever escape (Dash/Burrow) is available. Land within 5-10m so the Dash actually connects — beyond that the timing gets unforgiving and the shot travel time misses. Drill someone into a wall or corner whenever possible; it guarantees the follow-up hits land since they can't scatter off-axis. You can also drill enemies out of line-of-sight from their own team, or knock them off ledges (`Pitfall` achievement exists for exactly this).

Animation-cancel notes: you do not have to hold Burrow's emerge for full charge if you need to buy time for a cooldown or a teammate's engage — a partial charge still deals reduced but real damage and gets you out faster. Jump right at the very end of a grounded Drill Dash to retain extra momentum and travel slightly farther (wiki-verified tech). Reload discipline matters because Excavator only has 8 shots at 1.67/s — firing to empty mid-engage before you have committed to Burrow (which auto-refills) leaves you defenseless for the 1.75s manual reload.

### What to DO

- Hold off-angles at 16m or less and treat the enclosed rooms/corners on a map as your actual "sightlines," not open lanes — Kajor's central framing is play like a Junkrat/Reaper, not a Soldier/Sojourn.
- Always have a named disengage tool loaded before you commit: entering on Dash means Burrow is your exit, entering on Burrow means Dash is your exit.
- Drill Dash opponents into walls/corners to guarantee your follow-up combo connects.
- Use Burrow-as-staging to relocate to safe off-angles behind the enemy line without immediately fighting.
- Peek in half a second after your tank or another diver engages so attention is on them, not you.
- Track enemy CC cooldowns (Ana sleep, Cassidy hinder, Orisa javelin) before committing Burrow near them; hold it until those are spent.

### What to AVOID

- Don't drill-dash into Cassidy/Ana/Orisa without cover — their CC cancels Burrow outright and denies your escape, and you can't land the one-shot combo on Cassidy in the first place because of his own mobility/combat magnetism counters.
- Don't spend every cooldown on a single dive attempt; Spilo's stated plateau is exactly this — greedy all-in engages that leave you with nothing to survive the read and no threat for the rest of the fight.
- Don't try to chase or duel Pharah/Echo — you cannot reach them consistently; ignore them and go after isolated, reachable targets instead.
- Don't walk Excavator range like Soldier: 76 or Sojourn in open lanes — the projectile travel time and 16m cap punish that positioning hard.
- Don't take Covered in Dirt by default; Explorer's Resolve's 75 cap makes it redundant against Smart Extender in most compositions.
- Don't farm the enemy tank for ult charge — the 40% tank reduction makes it the slowest possible charge path; prioritize supports and squishy DPS instead.

### Matchups

**DPS you beat**: Tracer, especially in narrow/enclosed maps — a single direct shot is roughly half her HP, splash damage denies her cover options, and Drill Dash disrupts her blink-melee combo (Kajor's Specs-vs-WhoAreYou breakdown: forced recalls, denied recoil resets). Reaper and other short-range/no-escape DPS lose the spam war because they can't force your cooldowns from range. **Sombra** is a support since 6 Oct 2026 and lost Hack, so Kajor's warning about her stopping you mid-combo no longer applies; DizzyLizzy's read that Venture counters her is a pre-rework source. **DPS you lose to**: Pharah and Echo — unreachable flight, they poke you down from angles you cannot punish; Ashe at genuine long range, where Kajor says her range can make your life hell because Dynamite and dinks land before you arrive (Widowmaker is not a real concern: Spilo's 2026 coaching says a Venture doesn't "care that much about Widow", and Kajor says her lower HP makes her easy to chase once Grappling Hook is spent); ranged hitscan generally beat you if you're forced to approach across open ground without cover.

**Tanks**: Doomfist, Zarya and Junker Queen die fast to direct combos (7-8 shots) and reward aggressive brawling — force their cooldowns first (Doomfist's punch, Zarya's bubbles) then punish. **Sigma** is not a brawl target: Kajor calls him a pretty underrated hero into Venture, since he out-ranges you, Kinetic Grasp deletes the Excavator projectile and Accretion knocks you out of Burrow, so avoid him. Mauga synergizes offensively when he's your own tank (see Synergies) but as an enemy tank his sustained damage output punishes your lack of range. Roadhog, Reinhardt, D.Va, Mauga are inefficient kills (10 shots) — don't waste your combo on them when squishies are available. Hard counters: **D.Va** above all, whom Specs bans every game (via Kajor) and Spilo's 2026 coaching calls a Venture player's main concern, because Boosters fly her onto you mid-combo; then, by CC-cancel, Orisa (Javelin Spin also eats your projectile), Doomfist (Power Matrix eats your projectile and his punch interrupts Burrow), Roadhog (hook denies you outright, and Trash Compactor (10s, lasts 2s) absorbs Excavator shots fired into his front).

**Supports who ruin you**: Ana (sleep cancels Burrow and sets up a follow-up kill on you), Kiriko (cleanse + mobility to escape your combo and counter-engage), Zenyatta (Discord amplifies the burst damage you take while committed). Baptiste is not one: Kajor calls him "a really nice support for Venture" (big hitbox, no escape, no CC), so boop him out of his lamp with Drill Dash.

### Synergies

- **Mauga**: stack your Burrow emerge damage with his Cage Fight/Stomp windows — landing on top of him during Cardiac Overdrive gives you free sustain while he traps targets in place for your combo. This Mauga-Venture-Lúcio comp has seen professional play specifically for this reason (Kajor).
- **Doomfist / Winston / other divers**: they draw first attention in the engage, letting you walk in a half-second later uncontested for the actual kill (see Macro).
- **Lúcio**: speed boost extends your Deep Dash cycle's effective range and lets you catch up to backline targets you couldn't otherwise reach on foot.
- **Anti-synergy**: heavy-shield/poke comps built around you (double sniper, static Symmetra) waste your dive pressure since you have nothing to punish from range and no one else applying simultaneous pressure to split attention.

### Maps

Best: enclosed, corridor-heavy maps that reward off-angle spam and short Drill Dash lines — Junkertown, Eichenwalde's castle interior, Blizzard World (Kajor cites third-point attack and first-point defense specifically for burrow-to-highground setups), Midtown first point (borrow straight to high ground behind the point for a safe off-angle). Worst: long sightline maps with big open flanks and minimal cover — New Queen Street, Circuit Royal, Havana, where hitscan/sniper comps can punish your approach before you're in Excavator range; on these maps lean on Deep Burrow (perk) just to cross the distance safely.

Per-mode notes: on **Escort/Hybrid** payload maps, use the payload itself as cover to deny enemy sightlines while forcing cooldowns (Venture OTP explicitly plays this way on attack). On **Control** points with verticality (Ilios, Antarctic Peninsula), Burrow-as-staging to elevated off-angles works especially well since spawn-to-point routes are short and repeatable. On **Push**, your dive pressure on the enemy's forward player is high-value because losing map control there stalls their barricade progress. On **Flashpoint** maps (New Junk City, Suravasa, Aatlis), the wide-open central plazas are some of your worst real estate — stick to the tighter side routes and buildings between capture points.

### Tricks & tech

- Jump at the exact end of a grounded Drill Dash to carry extra momentum farther (wiki-confirmed).
- Fastest respawn-to-frontline rotation: Burrow → Drill Dash → exit Burrow → Drill Dash again, chaining the accelerated cooldown the whole way.
- Emerge damage destroys mines/traps in your landing radius without hurting you — safe way to clear Junkrat traps or similar.
- You retain a Zenyatta Orb of Harmony while burrowed until you break line of sight, but Orb of Discord and Mercy's beam drop off shortly after you go underground — useful info for baiting healer resource allocation.
- Underground, you can pick up health packs and contest (not capture) objectives, useful for overtime stalls.
- A burrowed Lifeweaver player standing on Petal Platform can force-cancel your emerge-charge if they cancel the platform under you — rare but real counter-tech to know about.
- Drilling an enemy off a ledge to their death is a dedicated achievement (Pitfall) and a legitimate kill condition on maps with environmental hazards.
- **Crouch-drill combo (Ants).** Crouching and angling Drill Dash upward performs a spinning variant that covers more vertical distance than a flat dash — useful for reaching ledges a standard dash cannot, the melee-adjacent equivalent of Doomfist's Seismic Slam-into-Punch height tech.
- **Double-charge Burrow distance (Ants).** From Burrow, hold jump through the emerge, then immediately spend the second Burrow charge — chaining the two nets meaningfully more horizontal distance than using either charge alone, useful for crossing a full lane of open ground no single Burrow reaches.
- **Burrow "slide spots" (Ants).** Certain terrain seams let you burrow into a slide rather than a stop, carrying momentum out of the ground — spend the charge in the last second underground so you emerge already sprinting with your gun ready, rather than emerging stationary and exposed.

### Ult usage

Tectonic Shock costs 1794 charge and, per the global tank rule, damage to tanks generates 40% less of it — prioritize hitting squishies to charge faster. Because Excavation Exhilaration quadruples cooldown regen during the ult's 7s window, you can weave 3-4 Drill Dashes and at least one Burrow cycle into a single ult use, turning it into a mobile area-denial tool rather than a static "hold click" ability — this is the highest-value use case, not just the raw 130-per-wave shockwave damage. Combo it after your team's frontline commits (Graviton Surge, Cage Fight, or similar grouping ults) to punish a clustered enemy team with repeated waves; the vertical knock-up disrupts their positioning further. Hold it if the enemy has an obvious answer in-hand (Kiriko's Protection Suzu, a fresh Immortality Field) since the ult is interruptible by nothing but can simply be healed/denied through. It loses value fast if used reactively without a follow-up dive — the shockwave alone rarely secures kills on full-HP targets without your team collapsing behind it.

### Learning path

Drill first: the Deep Dash cycle (Burrow → Dash immediately → hold-charge → Dash out) until it's reflexive — this is the foundation of both engage and disengage. Second: land the shoot-Dash-shoot-Clobber combo consistently against a bot or in customs at 5-10m, since range miscalculation is the single most common reason the one-shot fails. Third: practice Burrow-as-staging on 2-3 specific maps to build off-angle positioning without immediately fighting.

Three measurable benchmarks: (1) land the full 4-part kill combo on a moving target without missing the Drill Dash at least 7/10 attempts; (2) survive Deep Dash engagements against a CC hero (Cassidy/Ana bot) by recognizing when to abort before committing Burrow; (3) track and note enemy CC cooldowns in a full match without dying to a Burrow-cancel more than once.

Common plateau: all-in greed. Players stuck in low-Diamond/Masters typically spend every cooldown on a single kill attempt and have nothing left when the read is wrong — the fix is internalizing that the *threat* of the dive, not the kill itself, is the primary source of value (Spilo's central thesis), and that disciplined disengagement wins more games than aggression.

### Sources

- Overwatch Fandom Wiki, Venture: https://overwatch.fandom.com/wiki/Venture (kit numbers, perks, balance change log)
- counterwatch.gg tier list: https://www.counterwatch.gg/stats/overwatch/tier-list and hero page https://www.counterwatch.gg/stats/overwatch/heroes/venture (52.5-52.6% winrate, A-tier)
- counterwatch.gg counters page: https://www.counterwatch.gg/stats/overwatch/counters/venture
- YouTube — Kajor, "Venture Guide | The BEST VENTURE Guide In Overwatch 2" (https://youtu.be/_HUE-CMiMvs)
- YouTube — Spilo, "The Hero Overwatch 2 Needed: the Complete Venture Guide" (https://youtu.be/vrCF1jX8eHE)
- YouTube — KarQ Archives, "Which Season 4 perks are best in Overwatch?" (https://youtu.be/Tp27x4dz24w) — perk pick-rate commentary (owlperks.com data)
- YouTube — Venture OTP, "How to Isolate the Enemy with Venture" (https://youtu.be/ZdOVch-l5Yg)
- YouTube — Venture OTP, "Educational Top 500 Venture Gameplay with Tips & Explanations" (https://youtu.be/ZxeAVZ-N_Vg)
- YouTube — Ants, "How the #1 Venture plays in a PRO tournament" (https://youtu.be/CMkKo7DQVL0) — coached scrim VOD, backline callout discipline, synchronizing rotations with a follow-up support
- YouTube — Ants, "Venture Tech.EXE" (https://youtu.be/Bto9c0mg6nA) — crouch-drill spin combo, double-charge Burrow distance, Burrow slide-spot tech, one-shot combo order
- YouTube — Kajor, "How Did THIS Venture Player BEAT The Koreans?! | Venture Guide" (https://youtu.be/u52kCNEOMfI)
- YouTube — Kajor, "1 VENTURE TIP for EVERY HERO Ft. Not KarQ | Venture Guide" (https://youtu.be/gNjiV_nDtK8)
