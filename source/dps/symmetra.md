## Symmetra

**Specialist Damage · Brawl/Poke hybrid · 0–12 m primary band with an unlimited-range secondary · S tier, 53.8% win rate (counterwatch.gg, 37,056 tracked 5v5 matches, updated 2 Oct 2026).**

She is S tier right now, and the reason is not her gun. She owns two of the best utility pieces in the game on a damage slot: a 12-second teleporter that moves a whole team through walls, and a 4000 HP map-wide barrier that functions as a third support ultimate in your ult rotation. Her damage per 10 minutes is *below* the DPS average (7,289 vs 8,131) while her assists are triple it (5.3 vs 1.6). You are a utility hero who happens to delete shield tanks.

**8 September 2026 nerf:** Teleporter placement range 30 → 25 m, reuse cooldown 1 → 1.25 s per player. Both target coordinated five-stack repositioning. The range cut costs you roughly one geometry feature per map flip; the reuse cooldown makes TP *dancing* — hopping back and forth to kite a Winston leap or a Dragonblade dash — 25% slower, so a 10 s teleporter now buys ~8 round trips instead of 10. Real nerf to ping-pong kiting and pro rotations, near-zero to turret bombs, bait TPs and solo escapes.

Per-rank: **54.2% Silver, 53.0% Platinum, 52.3% Master, 51.4% GM+** (82 GM+ matches, low confidence). She's best where enemies don't punish a 275 HP body on an off-angle; her win rate slides as rank rises, and GM+ is the lowest cell on a small sample.

### Kit — exact numbers

| Thing | Numbers | Non-obvious rules |
|---|---|---|
| **Health** | 125 health + 150 shields = **275** | Shields regenerate normally; the beam's leech and Shield Battery refill *shields only*, never the 125 white health |
| **Photon Projector, primary (beam)** | **60/120/180 DPS** at level 1/2/3 (11.52/23.04/34.56 per 0.192 s tick) · range **12 m** · beam radius 0.25 m · ammo 100, drain 10/s · reload 1.5 s animation (ammo restored at 1.088 s) · **no headshots** | Charge level rises after **0.9 s** of contact with an enemy hero *or deployable* (barrier, turret, mine, ice wall). Decay: **2 s** grace, then **1.7 s per level** — L3→L1 takes 5.4 s of no contact. Deals **30% less to armor** (L3 = 126 DPS on armor). **Ignores** Defense Matrix, Kinetic Grasp, Deflect, Javelin Spin. **Not amplified** by Amplification Matrix. **Blocked by barriers** — which is the point |
| **Beam leech** | Damaging barrier or shield health: **+10 ammo/s** and **+10/20/30 shields/s** by level | Ammo drain is 10/s, so beaming a barrier is **net-zero ammo — infinite uptime**. At L3 you refill 150 shields in 5 s off a Rein shield |
| **Photon Projector, alt (orb)** | **5–100 direct** (min–max charge) · splash 2.5–50 at 0.5 m, 2.5–12.5 at max radius (0.5–2.0 m) · **50 m/s**, no falloff · projectile radius 0.125–**0.475 m** · 1 s to full charge, auto-fires 1 s later · ammo 1–10 · 3.9 shots/s uncharged, 0.8 shots/s charged (80 DPS while firing, 71.4 with reload) | **As long as you have ≥1 ammo you can still fire a full-charge orb** — never reload before your last orb. Charge is cancelled (and ammo eaten) by *any* ability input, including just opening the TP interface. Destroyable mid-air by Defense Matrix / Kinetic Grasp / Javelin Spin / Power Matrix, **reflectable by Deflect — but the explosion still happens**. Amp Matrix boosts it only if the *projectile* passes through, not the splash. If the projectile's centre doesn't touch a wall it won't detonate on it — you can shave corners |
| **Sentry Turret** | **30 DPS** each · **40 HP** · beam range 10 m · **−15% move speed per turret** (5.5 → 4.675 / 3.85 / 3.025 m/s for 1/2/3) · **10 s cooldown, 3 charges** · throw 0.22 s + 0.28 s recovery, ~1 s to deploy · travels at 20 m/s | Projectile until it hits a wall — it **passes through enemies, barriers and objects in flight**, so you can throw a nest *through* a Rein shield. Airborne turrets can't shoot but can be shot. **Strong reveal**: marks its target through walls for allies while firing and 1 s after. Detects Sombra hacking from Stealth in range (provisional: pre-rework source; her Hotfix now reveals her briefly anyway). Interrupted throws don't consume the charge. 30% less to armor. Ignores DM/Deflect and **is not damage-boostable** |
| **Teleporter** | **100 health + 200 shields = 300** · cast **1 s + 0.72 s deploy** · **10 s** duration · **12 s** cooldown · **25 m** placement range (was 30) · 1.5 m interact radius | Auto-destroys if the pads end up **>40 m apart**. Allies press Interact; **non-player entities travel automatically** — your turrets, a self-destructing D.Va MEKA. **1.25 s per-player reuse cooldown** (was 1 s). You can **destroy it manually by re-pressing the ability, including while dead**. Can't be placed from inside spawn. Holding Interact before it finishes deploying teleports you the instant it exists. Destroys fences and breakables in its path |
| **Photon Barrier (ult)** | **4000 HP** · **12 s** · placeable within 25 m but **484 m wide × 50 m tall** — it cuts the whole map · cost **2025 points** | 1 s after cast you can't shoot. Placeable from literally anywhere including spawn. Press ult again to **rotate** (horizontal ↔ vertical), with a hero setting for your default. **Deleted outright by Sombra's EMP** |
| **Specialist passive** | Elim → reload **1.5× faster** (1.5 s → 1.0 s) for 3 s, refreshed on further elims | Nearly dead weight on Symmetra — beaming a barrier already refunds ammo faster than you spend it. Treat it as a rounding error, not a resource |

Perk XP thresholds: **1595** for minor, **3835** for major. Perk progress and ult charge are both cut **40% on tank damage**.

### Perks

**Minor — Sentry Capacity** (4th turret charge *and* 4 simultaneously active) vs **Perfect Alignment** (beam 12 → **14.4 m**).
Pick rate: **Perfect Alignment 81% / Sentry Capacity 19%** (owperks.com) — mostly default-picking. Kajor's default is Perfect Alignment for its consistent value, with Sentry Capacity only on dive maps against a dive comp on defense; Nerdbrain dissents and pairs Sentry Capacity with turret-bomb and choke-poke play.

Perfect Alignment is correct in *push* mode, beaming a barrier tank with your own tank beside you, because there you never pause the beam to throw turrets anyway and 2.4 m is a few extra ticks as someone retreats. It's also defensive: at 14 m you eat fewer pellets from Junker Queen / Roadhog / Reaper / D.Va, though it isn't far enough to trigger most falloff.

Sentry Capacity is correct whenever turret bombs or choke-holds are your win condition, and the arithmetic is decisive: 3 turrets = 90 DPS, 4 = **120 DPS**, cutting a turret-bomb TTK on 225 HP from ~1.4 s to ~1.04 s. It also lets you keep three deployed while holding one charge to **block** a hook/rock/Deadeye. Skip it against Pharah, Junkrat, Venture, Winston — piercing and explosive damage clears nests for free.

**Major — Hovering Barrier** (600 HP, 6 s, 5.5 m/s forward, second press slows it to ~1 m/s; **shares the 12 s Teleporter cooldown**) vs **Shield Battery** (20 shields/s within 10 m of your teleporter). Pick rate: **Shield Battery 83% / Hovering Barrier 17%**. Kajor defaults to Shield Battery (he "can't think of a situation" for Hovering Barrier while it shares the Teleporter cooldown); Nerdbrain dissents and builds Hovering Barrier into choke-lock and push play alongside barrier or bruiser tanks, strong into long-range hitscan (Cassidy, Soldier, Emre, Bastion).

Here the herd is right for a reason most players can't state: Hovering Barrier doesn't cost a cooldown, it costs *the teleporter*. Every barrier locks you out of a flank for 12 s, so if flanking is the plan the perk is worth zero half the time. Shield Battery has no such tension, and it requires **line of sight to a pad** — a barrier between you and the pad shuts it off while the visual tether keeps drawing.

Take Hovering Barrier in barrier standoffs and choke fights. It's the short-cooldown tool in your kit that blocks Earthshatter, Junker Queen's ult AoE, Lúcio Sound Barrier / Transcendence *applications*, and Death Blossom (cutting his lifesteal, not just damage). Weave it down the choke off cooldown so your Sigma/Rein can drop their shield to regenerate. Dead button against Winston, Brigitte, Moira, mirror Symmetra. Don't cast it near a wall — it shatters on geometry and eats the cooldown.

**Decision rule:** vs barrier/beam-food tanks (Sigma, Rein, D.Va) and hitscan poke → Perfect Alignment + Hovering Barrier. Against Zarya, use the barrier build only for a fast team run-over, not a slow beam duel into bubbles. vs immobile backlines you intend to bomb (Ana, Zen, Widow, Hanzo, Bap) → Sentry Capacity + Shield Battery. vs dive, flyers and piercing damage → Perfect Alignment + Shield Battery, the generalist build.

### Damage breakpoints

**Beam from zero charge.** Ramping costs 1.8 s and deals 162 on the way (54 at L1, 108 at L2). Cold-beam kill times: **175 HP ≈ 1.87 s · 200 ≈ 2.01 s · 225 ≈ 2.15 s · 250 ≈ 2.29 s · 275 ≈ 2.43 s**. From a pre-charged L3 beam: **0.97 / 1.11 / 1.25 / 1.39 / 1.53 s**. That ~1 s gap is the entire argument for charging on a barrier or tank first — arriving at a fight at L3 is worth more than any burst combo in your kit.

**Orb math.** A direct is exactly 100. Two directs = 200: kills 175s and 200s, leaves a 250 alive at 50. That is the most common Symmetra death — two orbs land, they live, you have nothing at range. Always bring a third source: orb + 1.4 s of L1 beam, orb + one turret for 1.7 s, or orb + melee (40) + orb = 240, which still fails on 250s without chip.

**Turret bomb.** 3 stacked turrets = 90 DPS and −45% move speed; 4 = **120 DPS** and −60%. Orb-then-bomb TTK with 3: 175 ≈ 0.83 s · 200 ≈ 1.11 s · 225 ≈ 1.39 s · 250 ≈ 1.67 s. With 4: 0.63 / 0.83 / 1.04 / 1.25 s. Stacking is why the bomb works — spread turrets are chip, three on one target is an execution.

**Tanks at sustained L3** (180 on health/shields, 126 on armor; Role Queue HP, tank passive's +150 included): Zarya 325+225 ≈ **3.1 s** · Sigma 250+350 ≈ **3.3 s** · Winston 200 armor+425 ≈ **3.9 s** · D.Va mech 325 armor+325 ≈ **4.4 s** · Reinhardt 300 armor+400 ≈ **4.6 s**. Add 0.9 s if cold. Armor is why "Sym melts tanks" is only true for shield tanks.

**Anti-heal.** The global −30% healing reduction (−15% on tanks) applies from *every* damage instance, turrets included. Your beam ticks every 0.192 s, so on-target uptime is 100% — no other hero applies it that reliably. A support healing 70 HPS into your beam target heals 49. A stacked nest keeps a backline anti-healed while you do something else. Even a tank you can't kill is a tank sustaining 15% worse.

**Ult economy.** 2025 points ≈ **21 full orbs** or ~11 s of L3 beam on non-tanks. Tank damage is worth 40% less, so a tank-only diet costs ~3375 damage. Charged orbs at anything squishy between fights are the cheapest charge in your kit.

### Macro playstyle

Two distinct modes; your job is to pick a point on the scale between them, per fight (Kajor, top-7 EU).

**Brawl mode** — play with your team, charge the beam off the enemy tank or their barrier, never stop beaming. Turret and TP placement barely matter; mechanics and aggression min-maxing do. Use against Rein, Sigma, D.Va and Orisa; against Zarya, only as a fast team run-over.

**Spam mode** — play away from your team, in a side room or deep off-angle, turrets stacked on yourself. The goal isn't damage, it's being a problem they must solve. On a god angle their supports must walk past, they *have* to push you out — and pushing you out means walking into three stacked turrets at knife range, the one fight Symmetra wins. You take a bad matchup and manufacture a good one. Use against Pharah/Winston/dive, where brawling is suicide.

**Read your own comp, not just theirs** (slow3 commentary). The brawl/spam call isn't purely a function of what the enemy is playing — it's whether *your own team* supplies the sustain a 275 HP hero needs to front-line safely. A Junker Queen / Ana / Kiriko team gives you heals, shout and peel to play the fight from the front line more safely. Re-run the brawl↔spam read at the start of every fight against *both* comps, not just theirs.

**Teleporter taxonomy** (Ocie's OWCS breakdown): *rotation* TPs (whole team, poke phase, flipping which side plays "defender" — defender geometry is usually stronger), *attack* TPs (challenge one space or clear one hitscan angle; someone stays to hold the old angle), *defensive* TPs (kite out of Kitsune, Grav, Blade, Beat), *bait* TPs (thrown behind them with no intent to use — they almost have to shoot it, because a live pad mid-fight is too much of a threat to ignore). On attack, skew to rotation and attack TPs; on defense you already own the geometry, so skew hard to bait.

**First fight:** TP out of spawn to skip geometry and reach the strong side early, then spam charged orbs down the lane for ult. Before you commit that first TP, hold a beat outside spawn if the enemy has a live poke ultimate or cooldown window up (slow3 waits out an active Sojourn Railgun charge specifically) — TPing in early just to eat free poke and hand them ult charge is a bad trade for a position you can take one second later for free. **Won fight:** don't chase into their respawn corridor at 275 HP; rebuild TP and the nest where the *next* fight is. **Lost fight:** a backward defensive TP is the best stagger-prevention in the game — Symmetra teams should almost never stagger.

**Turret-cycling for passive ult charge** (slow3). Don't hoard charges for the "real" engage — place turrets early and often, including in lulls where they'll probably just get shot down for chip. A turret that dies for nothing still returns a couple of percent ult charge and, more importantly, starts its cooldown *now* instead of when you actually need it. By the time the real fight starts, all three charges are free to redeploy instead of sitting on a fresh cooldown from a reactive throw.

**Your pick dictates teammates' positioning.** Calling "TP up" is not optional; most players never press Interact on a pad they weren't told about. Grav, Annihilation, Cage Fight, Hazard ult are all escapable through TP and all kill your team anyway if nobody knows. You don't have to be caught yourself — drop the pad *inside* the Grav and call it.

### Micro playstyle

**Aim.** No headshots ever, so aim at the largest hitbox — torso for most heroes, **legs** for Tracer. Beam is pure tracking; orbs are leading at 50 m/s with a 0.475 m radius considerably more forgiving than the visual. Full charge only; uncharged spam is 5 damage and exists to finish a target at 4 HP.

**Sequencing.** Pre-cook the orb *before* you teleport, not after — but any ability input cancels a held charge and eats the ammo, so: charge orb → hold → take TP → release on arrival → beam. The canonical solo engage is **turrets stacked on the ground → TP on top of them → orb on arrival → beam**; turrets travel automatically, so you don't throw them through.

**Turret placement rule** (Spilo): a turret goes either on cover where it's annoying to break, or *behind* the target so they must turn away from you to clear it. Height beats both. The corollary people get wrong: turrets either complement your beam where you already fight, or cover space your beam **cannot reach** — never sit redundantly beside you in an open lane where they die for free.

**Cover discipline.** 12 m of range, no dash. Every angle needs a cover piece and a TP escape plan. Standing on main with turrets spent and TP burned is the modal Masters death — choose a side and commit to it.

**Reload discipline.** You almost never reload deliberately; beam a barrier for a second instead (net-positive ammo, plus charge, plus shields). Never reload before a final orb — 1 ammo still buys a full-charge 100.

**Orbs are the main weapon, beam is the closer.** slow3’s own accounting: at high level you spend the large majority of a match — informally around 80% of your time firing — on orbs, not beam. Orbs threaten from further out, don't tie you to one ramping spot, and a landed one forces peel and attention on their own; the beam is what you finish with once you're already close or already at L3, not your default tool. Players who default to beam-first are giving up range and mobility for no reason.

**TP-dancing while spamming a lane** (Demoshreds' Top-500 framing). Hold right-click and lob charged orbs down a hallway or lane; when you land one, TP in to press the advantage, then TP back out the moment it's contested, and repeat. The point isn't a clean kill every cycle — it's raw, repeated annoyance that keeps forcing reactions out of whoever's on the other end.

**Turret as a distraction, not just a nest** (Demoshreds). A lone turret thrown right into an enemy's face makes most players stop and shoot it on reflex — that's a guaranteed second or two where they aren't shooting you, which is exactly the window you need to finish charging the beam or line up a clean orb.

**Teleporter micro.** Hold Interact while the pad deploys to travel the frame it exists. Re-press the ability to destroy your own pad — including while dead — denying the enemy a free teleport. Against Widowmaker, **crouch while taking the teleport** for a lower head hitbox.

### What to DO

- Open every engagement by charging the beam on whatever is safely available: an enemy barrier, shield, turret, ice wall or Petal Platform. Arriving at L3 is worth a full second of TTK on every squishy.
- Stack your turrets. Three on one target is a kill; three spread out is a rumour.
- Throw turrets *through* barriers — they don't collide in flight.
- Use turrets as a shot-blocker for Hook, Accretion, Deadeye, a Widow shot. With Sentry Capacity, deliberately hold the 4th charge for exactly this.
- Tell your team when a TP is down. Out loud. Every time.
- Press the enemy spawn between fights with orbs to farm ult; it is 2025 points and orbs are 100 a pop with no falloff.
- Against Kiriko: the instant Suzu goes out, stop beaming (the target is intangible and your charge neither gains nor holds), charge an orb, and release the moment it ends.
- Against D.Va: never orb near her; beam her allies so Defense Matrix cannot save them, and beam *her* because DM cannot stop it either.
- Keep an eye on the ult-rotation ledger. Your wall means your team effectively has three "support ultimates"; you can afford to trade wall for Kitsune/Beat and still be ahead.

### What to AVOID

- **Do not TP-bomb into mobile backlines.** Lúcio/Kiriko/Moira just leave, and you are a 275 HP body standing in their team. Bomb immobile ones: Ana, Zen, Widow, Hanzo, Bap, Juno, Lifeweaver.
- **Do not treat TP bombs as the hero's identity.** Spilo's "TP bomb addict" is a real ranked archetype — teleporting into a Cassidy with hinder and roll available is throwing. The bomb is for targets you *want* to be close to.
- **Do not use your ultimate into Sombra.** EMP deletes the wall instantly, and good Sombras hold EMP specifically for it (she is a support since 6 Oct 2026 and EMP costs 3100, so it is up less often). Simply not ulting is a win for you: EMP is a far better ultimate than yours, and a trade where neither is used favours your team. If you must, bait the EMP, then wall the moment it fires.
- **Do not spend the teleporter on a rotation that doesn't gain anything.** A TP that leaves you in the same spot is a burned 12 s cooldown. If you are not getting value from TP, you should be playing a different hero.
- **Don't hold an orb while you intend to use an ability** — the charge dies and the ammo is gone.
- **Don't chase with the beam past 12 m** (14.4 with Perfect Alignment). You will walk into their team to deal 0 damage.
- Popular-but-wrong: *"Symmetra counters Winston because she melts barriers."* Winston's Tesla Cannon pierces, tracks you without aim, and deletes a nest in seconds. Take Shield Battery, keep a TP pre-built, and teleport away *before* he lands; do not stand and beam-duel him from full.
- Popular-but-wrong: *"Perfect Alignment is just the better minor perk."* Its 81% pick rate is not a verdict; it is a default. If your win condition is turret bombs or a choke hold, the 4th turret is a 33% damage increase on the thing you are actually doing.

### Matchups

**DPS you can punish.** Genji is nearly free — Deflect is a matrix ability your beam ignores entirely, so he's a fat stationary target mid-blade. Bastion, Cassidy, Soldier: 76, Hanzo, Widowmaker are immobile or perch-bound, prime turret-bomb targets, with ultimates your barriers block. Reaper is favourable specifically because Hovering Barrier cuts Death Blossom's lifesteal, not just its damage. Torbjörn's turret dies to no-falloff orbs from an off-angle. **Tracer** is also a soft matchup once you connect: a damage-boosted direct orb plus a melee hit one-shots her outright, and even unboosted she has no answer to your beam once you're already in range (Sierra).

**DPS matchups that need conditions.** **Widowmaker is contested (+9.7 counter rating, counterwatch.gg, her highest)**: she kills a 275 HP hero at a range where you cannot respond, but creators treat it as a matchup you attack. Nerdbrain says "turret bombs are your best friend against Widow", and Kajor shows a Widow who chases a flanking Symmetra losing in close quarters; she only holds while she has a perch with no flank route and someone watching her back. **Ashe (+6.0)** is a counterwatch rating only, with more uptime and Dynamite to clear nests; Kajor counts an immobile Ashe who flanks into you as a duel you win, so she only works holding a long sightline with Coach Gun ready. **Venture** is the pro-play answer to Symmetra comps: burst that beats your ramp in a duel, Drill Dash displacement that can deny an entire team's TP by booping five people off a ledge, and Burrow as a free escape. This reads as a genuine, high-level correction rather than settled ladder wisdom — a separate creator (Sierra) frames Symmetra as a *soft counter* to exactly this bracket of close-range flankers (Tracer, Genji, Venture among them), on the logic that her optimal range is where they want to fight anyway. Trust the pro-play framing (Ocie, backed by T1's OWCS strategy) over the informal one: it's built on an actual counter-pick decision at the top level, not a general "she's fine against flankers" impression. **Pharah** is a structural problem and **Echo** a contested one (Awkward on Echo calls Symmetra "a counter for Echo straight up" because high turrets catch her flight path) — flying outranges your beam, ignores turrets, and Pharah's splash pops nests around corners and knocks your team off a teleport. Against a live Pharah, a Rank-1 answer (slow3) is to bunker inside an enclosed room rather than try to out-position her in the open — she can still push you out, but every time she does you have a TP ready to relocate to the *next* room rather than being forced into open ground with no escape. The tactic collapses on maps without multiple enclosed rooms to rotate between (open, bridge-heavy layouts are the worst case) — there, expect to just eat the matchup and look for pick opportunities on her supports instead.

**Tanks.** Counterwatch rates **Zarya (+14.6), Sigma (+14.3), Mauga (+12.4), Domina (+10.3), Wrecking Ball (+10.1)** as her best matchups, but Zarya is conditional: use a fast TP run-over with the team, not a slow beam duel into bubbles. Sigma’s barrier feeds charge, ammo and shields; block Accretion with a turret or Hovering Barrier to make the duel favourable. Reinhardt is a shield buffet who one-shots you if you close. Two turret beams slow Ball below fireball threshold, trapping him. Orisa is a charge battery, not a kill — ramp on her, then switch. **Winston is the dangerous one, and D.Va is contested**: Tesla pierces and tracks without aim, though Kajor shows Winston can't out-brawl Symmetra and Brigitte played together. D.Va has burst and mobility, but Defense Matrix does nothing to your beam, and Nerdbrain and The WatchOver treat Symmetra as a D.Va counter, so she only works hit-and-run, leaving before the beam reaches level 3. A concrete answer for Winston specifically (Demoshreds): the instant he drops his bubble, beam it — it's a deployable like any other, so you arrive at the engage already at L3 instead of cold.

**Freja.** Not currently in the matchup list, and per Freja's own guide (Asydix) she rates Symmetra as a hero she "doesn't really struggle against" — the caveat is TP strats: existing TP-bomb/rotation tech works on her the same as any other backline target, so treat her as a soft matchup you can bomb rather than one requiring special beam positioning. Nothing about her kit specifically punishes you the way it punishes ground-bound hitscan.

**Mirror matchup.** Against a fellow Symmetra, remember you counter your own kit exactly as hard as she counters yours (Nerdbrain) — beam ignores beam's leech target the same way, orbs trade evenly, and neither wall out-values the other. The match is usually decided by TP discipline and turret-bomb execution rather than the kit itself, so lean harder on your macro fundamentals (charge-first engages, stacked turrets, named TP intent) than on any matchup-specific trick.

**Supports who ruin you.** **Moira (+5.4)** self-heals while damaging, so it's effectively three consecutive orbs, and her damage pierces barriers making Hovering Barrier dead. Throw turrets around her — each takes ~half a second to clear, interrupting her self-heal, and the chip makes two orbs enough. **Ana (+4.8)** anti-nades your ramp and sleeps you out of your own bomb, though she's also a prime bomb target and a *fake* TP next to her often burns the nade. **Kiriko (+4.0)** Suzu makes the target intangible, which **pauses your beam charge**, and her TP escapes every bomb. **Wuyang (+5.7)**. Conversely a **Mercy pocket** is the best thing that can happen to you — her healing can't be blocked by barriers or hitboxes, exactly what a low-mobility beam hero needs, and a boosted L3 beam is 234 DPS.

### Synergies

**Torbjörn (61.8% combined win rate — her best duo by a wide margin).** Two area-denial Specialists means a choke nothing walks through, and you can **teleport his turret** to reposition it mid-fight or reach spots he can't.

**Brawl tanks — Junker Queen (58.3%), D.Mon (57.8%), Reinhardt (57.7%).** Rein is the classic: stand behind the shield, and when he swings you already have L3. Universal rule with every speed source (Lúcio Amp It Up, Juno Hyper Ring, Kiriko Kitsune, JQ Shout): **charge first, then speed** — a speed boost on a level-1 beam is wasted.

**Ult combos through the teleporter.** Non-player entities travel automatically, so a self-destructing D.Va MEKA dropped on an entry pad can reposition the bomb behind the enemy line. Creators report the same for Orisa's Terra Surge (she must press Interact herself), Earthshatter behind an enemy barrier, RIP-Tire, repositioning Ashe's B.O.B. mid-ult, and Illari's pylon. Treat the non-automatic ones as coordination-dependent plays, not defaults.

**Lúcio is close to mandatory at the top level.** T1 banning Lúcio against Twisted Minds' Symmetra comp at the 2025 World Finals broke it outright — ambient speed is what makes a TP rotation arrive as a group rather than a trickle, and Juno's ring speed is a poor positional substitute.

**Anti-synergies.** Sombra's EMP and your wall want the same moments. Tracer needs nothing you provide and outruns your TP. Symmetra + Bastion + Torb produces a comp with no way to contest flying or diving enemies at all. Don't throw turrets next to a target your Ana wants to sleep — turret damage wakes it.

### Maps

Mode win rates (counterwatch.gg): **Control 55.4% · Flashpoint 54.8% · Hybrid 54.4% · Escort 51.8% · Push 48.0%.**

**Best:** Lijiang Tower **56.2%**, Nepal **55.1%**, Eichenwalde **55.0%**, Antarctic Peninsula **55.0%**, Midtown **54.6%**. Control is her best mode structurally: small maps, tight rooms, short rotations a 25 m TP still covers, and point geometry with multiple enclosed approaches for nests. On Lijiang, hold the point entrance with a turret gate, put one turret on the side path purely as a flank alarm (they reveal through walls), keep the third on your supports for peel — then TP straight onto an isolated Ana or Baptiste, force nade/lamp, TP back. Eichenwalde gives both things at once: a barrier tank to farm and a side room to be annoying from.

**Worst:** Colosseo **46.5%**, New Queen Street **48.7%**, Esperança **48.8%**. Push is her weakest mode, 3.8 points below Escort and 7.4 below Control — long, wide, open maps where sightlines belong to hitscan and there is no defender-side geometry to flip, because neither team is the defender.

Shambali is one of the strongest Symmetra *pro* maps — flat, brawl-friendly, with a mega room to flip the map — because its value comes from five-man rotation TPs. Soloqueue: judge whether your team can execute those rotations before committing to the pick.

**Per-mode.** Escort/Hybrid attack: the first TP of each round should be a geometry skip out of spawn to reach the strong side before they set up (you cannot cast from inside spawn). On defense the map already favours you, so bias to bait TPs and choke nests over aggressive flips. Push: hold the bot with turrets and let the objective work — out-pressuring the objective beats winning fights, and a team contesting with turret slow can lose three fights and still win the map. Flashpoint (New Junk City, Suravasa, Aatlis): long rotations make the TP a travel tool — build one on the rotation path the moment a point is about to flip.

### Tricks & tech

- **Turret blocking.** A turret's hitbox intercepts a shot. Block Hook, Accretion, a Widow/Hanzo shot, or a Deadeye bullet by throwing one at the caster's centre mass. 40 HP and a tiny hitbox make it unreliable — Hovering Barrier does the same job far better — but with the 4th charge held in reserve it is free insurance.
- **Barrier as ammo.** Any enemy barrier in your 12 m is infinite beam uptime plus 30 shields/s at L3. In a Rein standoff you should essentially never stop firing.
- **Deflect is not a threat.** Your beam passes through it; your *orb* does not — Genji will send it back, though the explosion still resolves where it lands.
- **Charge off anything.** Ice walls, Petal Platforms, Torb turrets, enemy Symmetra turrets, deployed mines — all count as deployables for the 0.9 s per-level ramp.
- **Teleporter placement on other people's geometry.** Pads can be built on Mei's ice wall, Hazard's Jagged Wall and Lifeweaver's Petal Platform, which reaches spots the 25 m placement rule otherwise forbids — including directly above an objective.
- **Corner shaving.** If the orb's centre circle doesn't touch the wall, it won't detonate on it. You can thread orbs past cover edges onto targets hugging corners.
- **Audio/visual tells.** Your beam's charge level has distinct audio and a visual step — communicate it to an Ana before nano, or a Lúcio before Amp It Up, so the buff lands on 180 DPS rather than 60.
- **Reveal as recon.** Turrets mark their target through walls for your whole team while firing and for 1 s afterward. One turret on a flank route is a tripwire, not just chip.
- **Teleporter-bomb bounce** (Demoshreds' Top-500 framing). Non-player entities travel the pad automatically, so throwing turrets into an active teleporter lands them already deployed on the far side — you can seed a nest in the enemy's backline before you personally commit to walking there, then follow up yourself once it's paying off.
- **Turret-flank into beam pressure** (Demoshreds). Send a turret through the TP onto an isolated target first, then take the TP yourself and open with the beam — the turret is already chipping and applying anti-heal by the time you arrive, so the target is softened before your ramp even starts.
- **Wall+turret sandwich** (Demoshreds). After placing Photon Barrier so the enemy is boxed on one side, stack turrets along the seam on *your* side of the wall regardless of which edge — the barrier means they physically cannot reach the turrets without crossing to your side first, so anyone trying to clear them walks into your beam and the rest of your nest at point-blank range the whole way there.
- **Self-destructing your own pad** (ability key, even while dead) denies the enemy a free teleport and cleans up a bait that is about to backfire.
- **Crouch-teleport** against snipers.
- **Junkrat's RIP-Tire** is destroyed by exactly one direct orb — 100 damage, no falloff. When you hear the ult, that is your only job.

### Ult usage

2025 points, 1:1 on squishies and 0.6:1 on tanks. Farm it with charged orbs between and at the start of fights. **Photon Barrier generates no perk XP while active, and neither does damage dealt through it** — ulting stalls perk progress for 12 s, so front-load your perk levels before you start walling every fight.

Two orientations. **Vertical** is the aggressive wall: it splits the map lengthwise so your team walks into their position while their far-side players are cut off. **Horizontal** is reactive: cut Deadeye, a Bap window, a sniper sightline, an incoming Self-Destruct. Frozen? Walk straight at them and wall — guaranteed value. The higher-level version is to wall on a *corner* so the T-shape creates four or five pockets for your team to play in, and to angle it toward where they'll retreat so you can chase, not so you seal them into safety.

**Hold it** when they have Sombra, and be willing to never use it. **Hold it** for a specific ult: B.O.B., Configuration: Artillery, Deadeye, Amplification Matrix, Earthshatter, Illari's captive sun (blocking the initial projectile stops it applying at all). **Bait it out of them** by walling from long range so their Sombra spends EMP on it and your Lúcio Beat follows into an EMP-less fight — a documented OWCS sequence. **It loses value** against dive, which jumps over or around it, and against full-team focus: 4000 HP is a lot for one hero and nothing for five. A Rank-1 self-critique worth internalising (slow3): orient the wall for the fight you're actually in, not on reflex — a vertical wall thrown to "help" a push that was really a defensive hold wasted the enable; check whether the moment calls for splitting their team or sealing an escape route *before* you press it, not after.

### Learning path

Drill in order. **Beam ramp discipline** — find the free charge source before you look for a kill, and never let a level decay because you repositioned with 2 s of grace unused. **Orb consistency at full charge only** — custom game, moving bots at 20–30 m; the hitbox is more forgiving than the visual, so most misses are impatience, not aim. **TP intent** — before every teleport, name which of the four kinds it is. If you can't name it, don't press it.

Benchmarks: (1) **≥70% of your kills on squishies begin with a beam already at L3**; (2) **teleporter uptime above 80%**, with no TP that leaves you where you started; (3) **turret-bomb conversion ≥50%** — half of committed bombs produce a kill or force two-plus cooldowns.

The plateau is always the same: learning one playstyle and forcing it into matchups that punish it. Brawl-only Symmetras die to Winston-Pharah; spam-only Symmetras throw away free tank damage in a Rein mirror. The measurable escape is being able to state, before the first fight, which end of the brawl↔spam scale this comp puts you on — and then moving along it when they swap.

### Sources

**Official wiki**
- https://overwatch.fandom.com/wiki/Symmetra (and `?action=raw` for exact ability template values and the balance change log)
- https://overwatch.fandom.com/wiki/D.Va · /Reinhardt · /Sigma · /Winston · /Zarya (`?action=raw`, tank health/armor/shield pools for breakpoints)

**Stats / tier data**
- https://www.counterwatch.gg/stats/overwatch/heroes/symmetra — 54.0% WR, S tier, 37,087 matches, per-rank and per-mode splits, counters, duos, map list (updated 20 Sep 2026)
- https://www.counterwatch.gg/stats/overwatch/tier-list/dps — 54.4% DPS-tier-list figure
- https://owperks.com/en/damages/symmetra — perk pick rates (Perfect Alignment 81% / Sentry Capacity 19%; Shield Battery 83% / Hovering Barrier 17%)
- https://overwatch.blizzard.com/en-gb/news/patch-notes/ and https://www.ign.com/wikis/overwatch-2026/Overwatch_September_8_2026_Patch_Notes — 8 Sep 2026 Teleporter changes

**YouTube transcripts pulled** (saved under `transcripts/`)
- **Kajor** (@kajor1) — *How to Play EVERY Hero in Overwatch 2 (ADVANCED Guide)*, id `GhecOC7GkAM`, Symmetra section ≈5:25:00–5:46:00 → `symmetra-kajor-megaguide.txt`
- **Kajor** — *The BEST SYMMETRA Guide In Overwatch 2 Ft. @meta1ow* (with top-7 EU Symmetra meta1ow) → `symmetra-kajor-best-guide.txt`
- **Ocie** — *Why Symmetra is the Strongest DPS Hero in Overwatch* (Feb 2026, OWCS 2025 World Finals analysis: Twisted Minds' Ube vs T1) → `symmetra-ocie-strongest-dps.txt`
- **Spilo Coaching** — *The Complete Symmetra Guide (Gold to Pro)* → `symmetra-spilo-complete.txt`
- **Nerdbrain** — *Symmetra Perks Guide* (May 2026) → `symmetra-nerdbrain-perks.txt`
- **Nerdbrain** — *1 Symmetra Tip With & Against Every Hero* → `symmetra-nerdbrain-matchups.txt`
- **Levin** — *The Concept Of Symmetra In 2026* → `symmetra-levin-concept-2026.txt`
- **Demoshreds** — Top-500 Symmetra guide (DPS series finale) — teleporter-bomb turret bounce, turret-flanking combined with beam pressure, the wall+turret sandwich, TP-dancing while spamming a lane, orb-vs-beam time split → `symmetra-demoshreds-top500.txt`
- **slow3** — Rank-1 Symmetra ranked commentary — reading your own comp (not just theirs) for brawl vs. spam, room-bunkering against Pharah, turret-cycling for passive ult charge, holding TPs out against live enemy ults, ult-orientation discipline → `symmetra-slow3-rank1.txt`

**Reddit** — the anonymous feed backend returned HTTP 429 and was not retried; community context was taken via `web_search` with `site:reddit.com` instead (r/Competitiveoverwatch patch-notes thread for 8 Sep 2026; r/Competitiveoverwatch "So... What happened to Symmetra?" and "Can we stop pretending like Symm is only good in Pro Play?" on the high-winrate/low-pickrate map-dependency problem).
