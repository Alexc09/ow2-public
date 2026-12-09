## Hanzo

**Sharpshooter / Poke, 10–30 m effective band, 250 HP.** He is the only non-hitscan Sharpshooter: every other hero in the sub-role (Ashe, Cassidy, Sojourn, Widowmaker) resolves shots instantly, Hanzo throws a 0.125 m arcing ball at 110 m/s. That single fact drives everything — his kill range is *shorter* than Widow's despite a bigger one-shot pool, and his angles must be chosen so the enemy's movement is constrained rather than free. Counterwatch has him at **50.2% winrate, 8% pickrate, B tier, K/10 15.4 · D/10 7.5 · A/10 4.2** across community-tracked Season 4 (2026) matches (counterwatch.gg tier list, updated 2 Oct 2026). That is the signature of a hero who is never wrong and never a priority: he converts individual skill into picks, but does not warp comps.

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

Quick melee is 40 damage, 2.5 m, 1 s cooldown — it is a real breakpoint tool, not filler.

### Perks

**Minor — Sonic Disruption (72% pick, owperks.com, data from 2 Apr 2026):** Sonic Arrow hacks nearby health packs for 30 s. Hacked packs respawn 4× faster, are visible through walls, are unusable by the enemy, and grant you no ult charge when allies use them. It also overrides a Sombra pack hack (now done with Hotfix; provisional: pre-rework source).
**Minor — Dragon Fury (28%):** after hitting an enemy with primary fire, **+20% attack speed for 1.5 s**, refreshed by further hits, not stacking. Moved from Major to Minor on 10 Feb 2026 (was 25%/2 s).

Decision rule: **Dragon Fury is the damage perk, Sonic Disruption is the map-control perk.** Sonic Disruption is the default (Kajor: "just pick it"; KarQ calls it "almost always" right and finds Dragon Fury unreliable); Spilo dissents and rates Dragon Fury the better perk. Dragon Fury turns your 1.22 s full-charge cycle into ~1.02 s and pushes Storm Arrows from 4 to 4.8 shots/s — take it when you expect sustained two-shot trading and shield/brawl poke, which is most poke mirrors. Take Sonic Disruption where a specific pack decides the fight — Lijiang stairway mini and spawn mega, King's Row hotel, Dorado's side packs — or against pack-dependent enemies (Tracer, Genji, Sombra, Ball, Venture, Reaper), who lose a chunk of their sustain loop while you already had Sonic up for other reasons.

**Major — Frost Arrow (65%):** press Reload to ready an explosive frost arrow, **4 m explosion for 60 at max charge / 20 at min**, **35% slow for 2 s** (the 10 Feb 2026 patch note said 3 s; the current perk text says 2 s), **14 s cooldown starting when fired**. It works with Storm Arrows (the next ricochet applies the effect) but **cannot be equipped while Sonic Arrow is equipped**. Note the control tax: with this perk, Reload no longer undraws — only secondary fire does.
**Major — Scatter Arrows (35%):** on first ricochet Storm Arrows split into **5 shots at 33% damage (25 each)** and bounce one extra time; 500 DPS if all five land, but **split arrows cannot crit**.

Decision rule: **Frost by default** (Spilo ranks it above Scatter; KarQ dissents: one missed Frost arrow is wasted, and he sees most Hanzos on Scatter). Everything that beats Hanzo is mobile (Ball, Doomfist, Genji, Vendetta, Tracer), and a 35% slow converts a missed one-shot into a second attempt while simultaneously fixing your lead. Take Scatter only when your value is chokes and geometry rather than duels — Junkertown/Havana chokes, payload-hugging defense, brawl comps with big hitboxes and no dive — and accept that you have traded crit damage for area spam. Frost's real cost is the Sonic lockout: you must un-equip Frost to throw a Sonic, so plan the Sonic first, then arm Frost.

### Damage breakpoints

- **Max-charge headshot = 250.** Kills every 250-or-less non-tank outright. Does **not** kill Reaper (275), Mei (300), Symmetra (125+150 shields), Vendetta (200+75 armor), Torbjörn (225+75), Bastion (250+100). Armor's flat −7 is applied in proportion to the armor absorbed, so **Brigitte (175+75 = 250) survives a headshot at ≈2 HP** — the most common "how did that not kill" moment in the kit.
- **Draw time is a breakpoint, not a habit.** Headshot lethality by draw: 150 HP at ~0.43 s, 175 at ~0.50 s, 200 at ~0.58 s, **225 at ~0.65 s**, 250 at 0.72 s. Against Widow/Sojourn/Kiriko/Mercy/Juno/Pharah/Sombra/Freja (225) you can release **0.07 s early**; against Tracer, 0.22 s early. That is a meaningful shrink of your exposure window in a peek duel.
- **Two full bodyshots = 250** in 1.22 s — exact, so any healing at all saves a 250 target. Body + one Storm Arrow body = 200; body + Storm Arrow **head** = 275 (kills 250s, kills Reaper/Vendetta/Symmetra).
- **Storm Arrows alone:** 75/150. 225 HP dies to **head + body** or **3 bodies** (exactly 225). 250 HP needs **4 bodies (300)**, **2 heads**, or head + 2 bodies. Tracer (175) dies to **head + melee (190)** or 3 bodies. Full clip = 375 body / 750 all-head in ~1.0–1.25 s.
- **Global −30% healing reduction (non-tanks):** your job is to keep a target under the healing curve, not to out-DPS it. After one bodyshot a 250 support needs ~180 raw healing to refill, so the **body → body → Storm Arrow** chain creates a demanding heal check. It also means a body-shot-and-leave has real value if a teammate is anywhere near that target.
- **Tanks (5v5, with the +150 role passive), max-charge bodyshots:** Zarya 550 → 5; Sigma 600 → 5; Orisa 600 → 5 (armor tax makes it exactly 5); Doomfist/JQ/Ramattra 525 → 5; Reinhardt 700 → 6; D.Va 675 → 6; Winston 625 → 6; Roadhog 750 → 6; Wrecking Ball 725 → 6. Each 125 arrow loses 7 to armor (−5.6%), each 150 Storm Arrow crit loses 7 (−4.7%). Remember the tank passive: **damage into tanks gives you 40% less ult and perk progress.** Six arrows into Reinhardt's face is the slowest possible route to a 1700 ult. Shoot tanks to break a push or to punish a mismanaged cooldown, not to farm.

### Macro playstyle

You are the team's off-angle pressure and its wallhack. The formation you want: tank engaging and holding attention, your second DPS and supports on the main line, **you one lateral angle off that line, close enough to be traded for and far enough that the enemy must turn to answer you**. Take the angle *before* contact with an arrow already drawn — arriving and then charging for 0.72 s wastes the only moment the enemy is looking elsewhere.

First-fight setup: lob a **min-charge Sonic almost straight up so it lands in ~6 s** — the cooldown is already 6 s along when it lands, so the next one is ready as the first expires, giving **continuous 12 s reveal** with none of the tell of an arrow thudding next to someone. Use that information to decide the angle, not to decide the shot: no Sonic on the flank means play the flank conservatively; a clean Sonic means you may hold a wide angle you otherwise could not.

Trade cooldowns, not HP. Lunge is your only escape and Sharpshooter crits shorten its cooldown, so land a crit before you take the more aggressive angle, and take it only with a route back to your team. Against dive you do the opposite of the textbook flank: **you group**. You cannot slide to high ground like Sojourn or roll away like Cassidy; against dive, play an angle that makes the Tracer's route unprofitable. Kajor's framing on the current #1 Hanzo is the right one: on a sniper you will die, and the question is only how expensive you made it — drawing three enemies to your angle and trading one is a won exchange.

On won fights, push the angle immediately and hunt the stagger; on lost fights, back out early — with no mobility beyond Lunge, a staggered Hanzo is worth less than any other DPS on the map. Your picks dictate teammates' positioning: call the Sonic, and call the target you have put to half health, because the −30% anti-heal makes that target the correct focus for the next 4–5 s.

**Pro-level comp framing:** YourOverwatch's breakdown of pro VODs (Libero, Mendokusaii, Taimou, flower) identifies the **"protect the president"** triple-tank structure as Hanzo's highest-value team shape — a 3-2-1 lineup where Hanzo replaces the second hitscan slot (typically where a Soldier: 76 would sit) behind two brawl-oriented tanks, with Roadhog/Zarya as the recurring pairing. The tanks absorb the engagement and hold enemy attention at close range, which frees Hanzo to sit behind the action and pepper damage rather than duel — a body shot or two into a headshot or Storm Arrows becomes the team's primary finishing tool instead of Hanzo playing sustained chip DPS. The stated tradeoff is explicit: you lose the sustained damage a Soldier provides but gain a much higher burst ceiling, worth it as long as the Hanzo is actually landing shots. This is a structural argument for playing tucked behind your tank line on brawl-heavy attack comps specifically, distinct from the lateral off-angle framing above — it changes what your team drafts around you, not just where you stand.

### Micro playstyle

**Leading:** at 110 m/s, lead ≈ `distance × (target speed / 110)`. A 5.5 m/s strafing squishy needs ~0.5 m of lead at 10 m, **1.0 m at 20 m, 1.5 m at 30 m, 2.0 m at 40 m** — roughly one body width per 10 m. Min-charge arrows at 25 m/s need 4.4× that, which is why uncharged spam past 15 m is a coin flip.

**Arc:** the bow is an arcing projectile. A min-charge arrow fired straight up lands in ~6 s. Practically: inside 20 m aim flat and ignore arc; at 30 m aim at the hairline to hit the head; past 40 m aim above the head entirely and expect body damage. This is the mechanical reason Hanzo's "sniper" range is a trap — you are stacking a lead error and a drop error on a 0.125 m projectile.

**Dodging:** movement is aim. Random A-D spam desynchronises your own crosshair from your own movement; pick a direction, commit, and shoot *through* it. Against a target who knows you are charging, shoot where they *aren't* going — expecting players reverse direction at the moment they think you release; unaware players continue what they were doing.

**Peek discipline:** un-peek between every shot. It denies return fire, it breaks the rhythm read on your release, and below Top 500 people simply forget you exist after two seconds out of sight. Add a variable 1–2 s pause between peeks.

**Sequencing with timings:**
- Pre-charge → Wall Climb (charge is preserved) → mantle → release at the top. You arrive with a 250 already loaded, and the climb itself skews the enemy's crosshair downward.
- Charge in the gap between jump and wall-climb so no draw time is spent after arriving.
- Body → instantly Storm Arrows to finish (125 + 75 or 125 + 150).
- Hold primary through the **0.94 s Dragonstrike cast**: the arrow looks 0% charged when it comes out but is fully charged — a free 250 immediately after the ult.
- Jump, then Lunge during the ult cast so you are never stationary for that 0.94 s.
- Cancel Storm Arrows with leftover arrows the moment the target is dead: the 8 s cooldown only starts when the ability ends.

**Hitbox manipulation:** against hitscan, look up-and-right while not aiming to tuck your head hitbox; against pinpoint projectiles (a mirror Hanzo), turn to one side and look down to displace the head laterally. PC-relevant, largely irrelevant on controller.

### What to DO

- Open every fight with a lobbed Sonic and a drawn arrow. Target your reveals at the corner the enemy will round, not at the enemy you can already see.
- Hold angles where the enemy's escape is one direction only, then suppress that direction. Predictable enemy movement beats a better crosshair.
- Take high ground on a *lateral* axis. High ground above the enemy adds a second dimension to your lead error; high ground off to the side removes one from theirs.
- Save Storm Arrows for duels and for anti-dive (300+ damage checks a committed Winston/Doom/Ball), not for shield chip.
- Keep Lunge charged whenever you take an off-angle, and pay for the angle with crits (1.875 s back each).
- Bounce arrows deliberately: off the floor under the payload or a parked car, off the back wall of the room your target is fleeing into, around a corner to plant a Sonic without peeking.
- On Dragonstrike, hide behind a wall first — the dragons pass through it, you don't need line of sight.

### What to AVOID

- Long sightlines into hitscan. You lose the Widow/Ashe/Sojourn duel at 40 m by pure mechanics; find the short flank instead or Sonic her and take the angle she is not watching.
- Uncharged spam into open space. 25 damage at 25 m/s builds enemy Zarya/Ana charge and tells the enemy exactly where you are.
- Farming the tank. 40% reduced ult and perk progress off tank damage makes the enemy Orisa the worst object on the map to shoot.
- **The "Hanzo is a spam hero, use Storm Arrows to chip shields" advice is obsolete.** Storm Arrows' 8 s cooldown is the only thing standing between you and a dive; burning it at range is how you die to the Genji you'd otherwise have beaten (300 damage in 1 s wins that duel).
- Sitting in a corner waiting for the enemy to walk into your crosshair. Damage before the fight is what creates picks; an AFK "angled" Hanzo is a 4v5.
- Dragonstriking in the open, or within 10 m of a D.Va/Sigma/Genji — the initial arrow is the only eatable part, so never give them it.
- Tunnelling on a mirror Hanzo. Two Hanzos trading peeks is a fight neither wins while your actual targets are unshot.

### Matchups

**You beat:** Ashe (−5.7 counter rating vs you, i.e. she loses), Tracer (−5.8), Bastion (−4.9), Reaper (−3.6), Sierra (−3.5), Sojourn (−2.9), Widowmaker (−2.5) — all counterwatch.gg duel data. Ashe and Cassidy have large head hitboxes and no way to close on you profitably at 15–25 m; you out-burst both at every range you should be fighting at. Bastion and Torb are static objects with no answer to an off-angle. Tracer dies to one Storm Arrow crit plus melee, and Sonic removes her ambush — though the honest read on that matchup is a correction, not a compliment: most Tracer deaths to Hanzo are self-inflicted, she blinks into a crosshair you had already aimed rather than being out-aimed, so the discipline is to hold the crosshair and let her come to you rather than chase the blink (Awkward). Pharah does not belong on this list; she is contested at best. Spilo bans flyers for Hanzo on maps that suit them, Kajor's #1 Hanzo cannot walk forward while "the far will dive him", and The WatchOver calls Pharah and Echo "fantastic counters"; Awkward dissents that they are "challenging not counters", and on low-ceiling maps a good Hanzo can hit a Pharah who hovers in open sky.

**You lose to:** Zarya (+6.8), Wrecking Ball (+6.5), Doomfist (+6.5), Genji (+5.7), Vendetta (+5.8), Sigma (+5.7), Venture (+4.7), Winston (+2.8, contested: The WatchOver says "Hanzo is pretty decent into Winston" because Storm Arrows burst Barrier Projector, so he is only a threat once Storm Arrows are on cooldown), Hazard (+2.9). The mechanism is identical in almost every case: high burst into a barrier/bubble feeds charge or does nothing (Zarya, Sigma), and anything that reaches you inside 8 m kills you before five Storm Arrows resolve. Against Genji, bait Deflect with a drawn-but-unfired bow — he reflects a projectile you never released. Against Zarya, stop shooting bubbles entirely; her charge is your problem, not her HP. Against D.Va, never open Storm Arrows into an up Defense Matrix; bait it with normal arrows and hit the cockpit. Three more habits worth knowing before they cost you a fight: an enemy Sombra will deliberately engage from slightly elevated ground, not because the position is objectively strong but because it specifically beats the eye-level flick most Hanzos default to (Questron; provisional: pre-rework source, she is a support since 6 Oct 2026); an enemy Freja beats your crosshair prediction by peeking with Updraft rather than the ground-strafe your reads are tuned for (Asydix); and an unexplained teleporter appearing near your angle is the tell for a Symmetra burst combo — TP, sentry turrets and a charged orb converging on you specifically, not a stray building (NerdBrain).

**Supports who ruin you:** Mercy (+6.0) — Resurrect can erase your pick; Lifeweaver (+4.5) — Life Grip yanks the body out of your second arrow, so kill in one input or don't start; Juno (+4.0) — Glide and speed ring destroy your lead; Kiriko — Suzu's invulnerability eats a landed 250. Against all four the answer is the same: kill the enabler first, or kill with a single instance of damage rather than a two-part combo.

### Synergies

Anything that freezes bodies in a line turns Dragonstrike from zoning into a wipe: **Zarya Graviton Surge**, **Reinhardt Earthshatter**, **Orisa Terra Surge**, **Mei Blizzard**, **Sigma Gravitic Flux**. The dragons ignore armor and barriers, so they do not care what the trapped team is standing behind — but they are **unaffected by damage boost**, so do not waste a Mercy pocket on the ult.

For your primary, a **Mercy** boost (+25%) makes a headshot 312 — that one-shots Reaper, Symmetra, Vendetta, Mei and Torbjörn, everything except Bastion. **Zenyatta's Discord** (+30% taken) does the same at 325. Both also let a *bodyshot* (156/162) plus one Storm Arrow head close a fight instantly. **Ana** is a strong fit overall: her Nano on a tank creates the bait you angle around, and her anti-heal grenade amplifies the pressure from your burst. Nano Boost aimed at you directly is its own case worth knowing by name: a Nano'd Hanzo headshot deals 375 before armor and other reductions. A friendly Pharah gets value from you too — a Sonic Arrow reveal feeds her pre-fire targeting before she commits to a dive, so treat her as a reason to keep Sonic up even when your own angle doesn't need it.

Tank pairing: a space-making brawl tank (Reinhardt, Junker Queen, Mauga, Hazard) that draws the whole enemy team's attention while you hold a side angle. Dive tanks (Winston/Ball) leave you alone on an angle with no cover for your escape, which is the single worst state for a 250 HP hero with a 4 s dash. At the pro level (YourOverwatch), Sonic Arrow doubles as target-painting for a **Roadhog**: revealing a flanker's position through a wall gives your Hog the read he needs to land a blind hook, and the two kits compound — Hanzo's pick pressure plus Roadhog's hook removal (provisional: pre-rework source; the 6 Oct 2026 rework made the hook less lethal) is a common source of the "first pick wins the fight" snowball pro teams chase, especially inside King's Row/Hollywood-style tight corridors.

Anti-synergies on your own team: a second immobile poke DPS (Widow, Ashe) — nobody creates space and the enemy simply dives the pair; and Lifeweaver, whose Grip can pull you out of an angle mid-draw.

### Maps

**Best.** *Lijiang Tower* (Control) — tight rooms, climbable walls everywhere, two packs Sonic Disruption can own, and almost no sightline longer than 25 m. *King's Row* (Hybrid) — hotel high ground gives short sightlines onto the choke; wall-climb rotations between hotel, statue and the side alleys are faster than anyone else's. *Dorado* (Escort) — the map is built for wall-climb roll-outs: the slide up to first-point high ground without a climb, the roof route over to the bridge, the second-point roof slides into the enemy backline, the C-point roof flank. *Route 66* (Escort) — third-point high ground on attack is the textbook angle; Storm Arrows win the close duels indoors. *Busan MEKA Base* and *Oasis University* (Control) — hard, long splits work because the enemy cannot chase. *Midtown* (Hybrid) — Sonic the first choke and pre-fire head level as they walk through. *Blizzard World* — Sonic to the left check against flankers while holding the main line.

**Worst.** *Circuit Royal*, *Havana*, *Junkertown* — long, open, hitscan-owned lanes. Do not contest the Widow at range; on Junkertown take the short right-side flank where your burst wins, or Sonic her and play the angle she isn't holding. Push maps (*Colosseo, New Queen Street, Esperança, Runasapi*) are the other weak class: the robot lane is a long open corridor with slow rotations, so play the side buildings and treat the lane itself as bait.

**Per mode.** Control: the first Sonic of every round is free information about the enemy's mid approach — lob it during setup. Escort: the payload is a moving wall, a shooting platform and a bounce surface (arrows pass under it, since vehicles float); also the anchor that keeps enemies in predictable lanes. Hybrid: first point favours your poke on defense, the back half favours your climbing on attack. Push: hold off-lane geometry and let the robot create the funnel. Flashpoint (New Junk City, Suravasa, Aatlis): huge multi-level terrain that rewards Wall Climb, but rotations are brutal — dying at a flipped point costs you the next fight, so stagger discipline matters more here than anywhere.

In 6v6, two tanks and more barriers can make Storm Arrows and Dragonstrike's barrier pierce more valuable while your per-target ult economy gets worse (more of the HP in front of you is tank HP, at 40% less charge).

### Tricks & tech

- **Sonic lob loop:** min-charge Sonic almost straight up → ~6 s flight → the 12 s cooldown is ~half done when it lands → continuous reveal, and it is far quieter than an arrow landing next to the target.
- **Sonic through Storm Arrows** sticks only after one bounce — bank it around a corner and never expose yourself to plant it.
- **Charge-through-climb:** the bow keeps its draw across Wall Climb and Lunge. Every vertical rotation should end with a loaded arrow.
- **Lunge-jump:** climb to the top of the climb (8.8 m), then Lunge off it for ~10 m of height and a large horizontal gap — this reaches roofs and ledges no other DPS can take, and it is also the clean escape from a charging Reinhardt (climb, then Lunge over him).
- **Ult tech:** hold primary through the cast for a free fully-charged arrow that reads as 0% charge; jump+Lunge during the cast; fire into a wall against Defense Matrix/Deflect; you retain roughly **0.9 s of steering after release** (creator-reported, ping-dependent, *unverified*).
- **Bounce geometry:** aim slightly off-axis at the wall behind a dodging target so the ricochet meets them where they are going. Bounce under payloads and cars. Storm Arrows bounce once naturally, twice with Scatter Arrows.
- **Breakpoint finisher:** Storm Arrow headshot (150) + melee (40) = 190, which kills Tracer and finishes most chipped 225s.
- **Scatter-as-finisher (pro framing):** YourOverwatch's pro-VOD breakdown treats Scatter Arrows less as an AoE spam tool and more as a precision finisher at the highest level — bounce it off the ground in front of an already-damaged, distant target so the pellets arc upward into them for a surprise pickoff, or use it to clean up a winded opponent your team has already chipped. This sits alongside, not against, the chokepoint/brawl framing in the Perks section: the same perk pays off both as an AoE tool in close corridors and as a single well-placed bounce-shot finisher on an isolated target.
- **Audio:** the wall-climb scrape and the Sonic ping are both loud — use them as bait. Climbing next to an angle you do not intend to take makes the duelist turn the wrong way.
- **Cooldown baiting:** a drawn, unfired bow bait Deflect, Suzu, Fade and D.Va's matrix. You lose nothing but a draw.

### Ult usage

1700 charge, and 40% of it is denied to you if you farm tanks — so your ult economy is really "damage into squishies per minute". Dragonstrike is a **zoning and splitting** tool first, a damage ult second: fired into a contested space it forces the entire enemy team to make one decision at the same time, which usually splits front line from back line and lets your team push into the seam. Hold it when the enemy is already retreating or spread; use it when they are stacked in a corridor, when your team is about to engage, or on top of any lockdown ult.

Rules that matter: cast it from behind a wall (it passes through, you do not need line of sight, and you are helpless for 0.94 s); never cast it within 10 m of a matrix/deflect; do not stack it with your own damage boost (the AoE is fixed damage); combine it with a Sonic so you know the dragons are covering bodies rather than air. Against modern supports — Suzu, Fade, Lifeweaver, Kitsune-speed rotations — dragons alone rarely kill a healthy backline; its value is that it takes 40 m of the map away for the duration.

You bait the enemy's ults by being the expensive target: an off-angle Hanzo forcing a Pulse Bomb, a Grav or a Flux is a good trade at 250 HP.

Executing the **dual-dragon** (Graviton Surge + Dragonstrike) wombo: per YourOverwatch's pro-VOD breakdown, account for dragon travel time before committing — pressing Q too late relative to the Graviton's grab lets the enemy start to scatter clear before the dragons arrive, so read the Zarya's cast and time your own slightly ahead of "now," not after. Aim for the center of the grab, or better, an angle where the pull traps the group against a wall or corridor geometry (King's Row has several), since even a partial connect leaves the cluster bunched for cleanup headshots after. Watch for a defensive Transcendence or Sound Barrier absorbing the burst — pro framing notes there is a real damage threshold where the dragons out-DPS what Transcendence can heal through, or simply outlast what Sound Barrier's shield can soak, if they connect fully, so a visible defensive ult going up isn't automatically a reason to hold the combo.

### Learning path

Drill in this order: **(1)** min-charge Sonic lobs until the 12 s loop is automatic from four or five standard spots per map you play; **(2)** the two-shot rhythm — body, un-peek, body — with the 1.22 s cycle internalised so you never stand still through it; **(3)** lead and drop tables at 20/30/40 m in the practice range, then the pre-charge → climb → release combo.

Three measurable benchmarks against the community baseline (counterwatch.gg: K/10 15.5, D/10 7.5, A/10 4.3):
1. **Deaths per 10 minutes under 7.0** while keeping kills at or above 15.5 — the whole hero is the ratio between angle aggression and survival.
2. **Storm Bow critical hits ≥ 20% of arrows that hit** over a session. Below that you are body-shotting at range, which means your sightlines are too long.
3. **Sonic Arrows thrown ≥ 4 per 10-minute map** (the cooldown allows far more) — under-use of Sonic is the most common competence gap in the hero.

The plateau is the **spam plateau**: comfortable damage numbers from one long sightline, decent accuracy, no picks, and a hero-damage graph dominated by the enemy tank. The way through it is not aim training. It is moving 15 m closer along a lateral axis, trading one long sightline for two short ones, and accepting that you will die more while killing far more.

### Sources

- Overwatch Wiki (Fandom): https://overwatch.fandom.com/wiki/Hanzo — kit values, perks, balance change log
- https://overwatch.fandom.com/wiki/Hit_points — hero HP table, armor/shield mechanics
- https://overwatch.fandom.com/wiki/Projectile — projectile speeds and radii
- https://overwatch.fandom.com/wiki/Melee — quick melee 40 damage / 2.5 m
- https://overwatch.fandom.com/wiki/Mercy and https://overwatch.fandom.com/wiki/Zenyatta — damage amplification values (+25% / +30%)
- https://www.counterwatch.gg/stats/overwatch/tier-list and https://www.counterwatch.gg/stats/overwatch/counters/hanzo — winrate, pickrate, K/D/A per 10, counter ratings (20 Sep 2026)
- https://owperks.com/en/damages/hanzo — perk pick rates (data from 19 Mar 2026)
- Reddit (via web search, direct API rate-limited): r/HanzoMain "frost arrow doesn't one shot 225hp+ heroes", "Im new to hanzo, wanted to know what perks you guys take" — perk sentiment
- YouTube — "Can Hanzo EVER Be Meta? | #1 Hanzo Guide", **Kajor** (@kajor1), 14 Dec 2025
- YouTube — "How to Play EVERY Hero in Overwatch 2 (ADVANCED Guide)", **Kajor** (@kajor1), Hanzo section
- YouTube — "Hanzo guide: The tips and tricks you NEED to know", **Arrge** (Top-500 Hanzo)
- YouTube — "How to Attack and Defend correctly | TOP 500 Hanzo Educational Commentary", **Arrge**
- YouTube — "you need to exploit these GAME CHANGING Hanzo spots", **Arrge**
- YouTube — "Educational Unranked To GM HANZO (95% Winrate)", **Awkward**
- YouTube — "The SECRETS of MASTERING Hanzo in Overwatch 2! The Ultimate Hanzo Guide", **Samito**
- YouTube — "Pro Hanzo Guide: Team Comp, Positioning & WOMBO Combos", **YourOverwatch** — "protect the president" triple-tank comp framing, pro-level Sonic Arrow usage (Roadhog target-painting synergy), Scatter Arrow as a precision finisher, and Graviton/Dragonstrike wombo-combo timing, drawn from pro VODs of Libero, Mendokusaii, Taimou and flower
