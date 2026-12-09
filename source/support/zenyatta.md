## Zenyatta

**Sub-role:** Tactician. **Archetype:** poke debuffer — Counterwatch's shape model reads him 100% poke / 80% dive-flex / 0% rush. **Healing profile:** low, sustained, and entirely conditional on line of sight; he has no burst heal outside his ultimate. His damage rivals top DPS output when he is landing shots, but Harmony Orb drops off its target if terrain blocks line of sight for more than 3 seconds (barriers do not count), so reposition to keep it.

**Current standing:** 53.5% win rate across 150,212 tracked 5v5 matches, Tier S on Counterwatch (updated 1 Oct 2026). That number is a trap if you read it flat: 53.2% in Silver, 52.9% in Diamond, 52.1% in Master, **49.6% Grandmaster+**. His per-10 profile is 13.0 kills (support average 10.3), 5,521 damage (average 3,702), 6,398 healing (average 7,910) and 6.9 deaths (average 6.2).

### Kit — exact numbers

| | Value | Non-obvious rules |
|---|---|---|
| **Health** | 75 health + 175 shields = 250 | No armor. 70% of his pool is shields, which self-regenerate. Global out-of-combat regen (10 HP/s + 5% max HP/s = 22.5 HP/s for Zen) starts after **6 seconds** undamaged. |
| **Orb of Destruction** (M1) | 50 body / 100 head (×2 crit), 2.5 shots/s, 125 DPS (108.7 with reloads), 25 ammo, 1.5s reload (ammo restored at 1.182s), 90 m/s projectile, 0.225 m radius, **no spread, no falloff** | **Blocked by barriers. Eaten by Defense Matrix / Kinetic Grasp. Deflectable by Genji and Javelin Spin.** Affected by damage boost and Amplification Matrix. |
| **Orb of Destruction alt-fire** | 50 per orb, up to 5 orbs = **250 per volley** (500 all-head). Charge 1 orb / 0.524s (5 orbs ≈ 2.62s), fires 1 orb / 0.144s, **0.6s recovery**. Costs up to 5 ammo → 5 volleys per magazine | Same barrier/Matrix/Deflect vulnerabilities. Zero spread means at a stationary target every orb lands. Snap Kick cancels the charge. |
| **Orb of Harmony** (Shift) | **35 HP/s**, 40 m max range, 90 m/s projectile, one orb at a time, **falls off after 3s out of LOS** (was 5s until 8 Sept 2026) | Ignores barriers for both targeting *and* LOS maintenance. Ignores Defense Matrix, Deflect, damage boost, Amp Matrix. "Strong projectile" — cannot be Negated. No re-application lockout. |
| **Orb of Discord** (E) | **+30% damage taken** (25% in 6v6), 40 m range, 90 m/s, one target, **falls off after 1.5s out of LOS**, **6s lockout on that target after it drops for any reason** | Barriers *prevent application* but do **not** break LOS on an already-attached orb. Cleansable — Suzu strips it and starts the 6s lockout. Amp-in: additive with other amp-in, multiplicative with damage boost. |
| **Snap Kick** (passive melee) | **60 damage**, 15.8 m/s knockback, ~7 m on flat ground | Pierces barriers and ignores Defense Matrix, but Genji's Deflect blocks it. Not damage-boostable, but **is** amplified by Discord (78 on a discorded target). Vertical knockback shrinks with distance. |
| **Transcendence** (Q) | **2,500 ult cost**, 400 HP/s, 6s, **10 m spherical radius**, +100% move speed (11 m/s, exempt from the global speed cap) | Invulnerable; immune to slow, stun, knockdown. Cleanses DoT, anti-heal and the EMP hack **off Zenyatta only**. Fully reloads your magazine on activation. Cannot shoot or use abilities. Does **not** heal through walls or barriers. Contests objectives but cannot capture. |

**What Transcendence does not stop:** knockback and displacement (Hog hook, boops, Doomfist punch — you can be flung out of your own aura, or off the map, and you still die to the pit); enemies capping the point; burst larger than an ally's max HP in one instance (Pulse Bomb, RIP-Tire); and it will not heal allies under full anti-heal (Ana's Biotic Grenade, Junker Queen's Rampage). It cannot be interrupted by stun, sleep, EMP or displacement — it is a transformation.

### Perks

**Minor — Discordant Repair** (15% lifesteal on Discord targets: 9.75/body orb, 19.5/head orb, 11.7/Snap Kick) **vs Ascendance** (hold double-jump to hover up to 3s, ~1.27 m altitude).

Take **Ascendance, essentially always.** The lifesteal is reduced by the enemy anti-heal passive and generates no ult charge; a full 5-orb discorded body volley returns 48.75 HP, and it only pays out when you are already winning the duel. Ascendance is the only mobility Zenyatta has ever had. It breaks Doomfist's Seismic Slam and Rocket Punch tracking, reduces Meteor Strike damage (radius is measured from the ground), makes your peek height unpredictable, and lets you cut rotations between high grounds directly instead of walking the ramp. The rank-1 and rank-2 Zenyatta players do not take Discordant Repair; take it only if you physically cannot bind hover comfortably. Awkward — a self-described minority pick on this perk relative to the broader playerbase — makes the same case from a different angle: hover lets you take genuinely creative angles no ground-locked Zenyatta can reach, and gives you a real disengage tool when a fight turns, which for a hero with no dash or blink is close to load-bearing rather than optional.

**Major — Focused Destruction** (secondary charges 20% faster, 0.42s/orb, and stores a 6th orb: **300 per volley**, 390 discorded, 4 volleys per magazine) **vs Dual Harmony** (second Harmony Orb, both heal at 70% → 24.5 HP/s each, 49 combined).

The decision rule is mechanical, not preferential. **Focused Destruction if you can reliably land 4+ orbs of a volley**; it is more damage in *less* time (6 orbs in 2.52s vs 5 in 2.62s) and it moves your one-volley kill ceiling from 250 to 300 raw. **Dual Harmony if the enemy comp denies volley value** — D.Va eating orbs, a backline too mobile to burst — or if you are running two flex-DPS who both need passive sustain. Note the 8 Sept patch quietly nerfed Dual Harmony harder than anything else: **each orb checks line of sight and times out independently**, so with a 3s clock you now need two separate LOS relationships alive simultaneously. The 30% penalty applies even when only one orb is out, so every second of single-orb uptime is a pure 10.5 HP/s loss.

### Healing & damage math

**Healing.** 35 HP/s is your entire non-ultimate output. Against the global passive it is 24.5 HP/s on a non-tank being shot, 29.75 HP/s on a tank being shot. Time to heal a 700 HP Reinhardt from 50%: 10 seconds clean, 11.8 seconds under fire — longer than most fights. **You cannot heal a tank and you should stop trying.** Healing a tank also generates 40% less ult charge, which makes pocket-healing the tank the single slowest possible route to Transcendence. Harmony's correct home is a squishy: a 250 HP DPS goes from 50% to full in 3.6 seconds clean, 5.1 anti-healed. "Enough healing" on Zenyatta means the orb is parked on whoever is currently absorbing attention and you are never below ~85% Harmony uptime.

**Damage.** No falloff at any range, so a 40 m body shot is still 50. Discorded body = 65, discorded head = 130.

- **Tracer (175):** 1 discorded head + 1 discorded body = 195. Two clean headshots (200) also kill.
- **225 HP (Kiriko, Mercy, Juno, Widow, Sojourn, Sombra, Pharah, Lúcio, Moira, Wuyang, Jetpack Cat):** **two clean headshots do not kill** (200). Discorded they do (260). Clean: 5 body shots (250) or head + 3 body.
- **250 HP (Zen himself, Ana, Bap, Illari, Mizuki, Doctrine, Cassidy, Genji, Ashe, Soldier, Hanzo, Shion, Anran, Venture):** 5 clean body shots is *exactly* lethal — 1.6 seconds of perfect tracking. Discorded: 4 body or 2 heads.
- **Volley:** a clean 5-orb volley (250) deletes any 225-or-below hero and exactly kills a 250. Discorded (325) kills every non-armored non-tank hero in the game from full. With Focused Destruction, 300/390.
- **Armor** subtracts 7 *per damage instance*, and every orb is a separate instance — so volleys are disproportionately blunted by Bastion, Brigitte, Torbjörn and Vendetta. A discorded body orb into armor is 58, not 65.

The under-appreciated point: even when you do not kill, your orbs apply the −30% healing-received passive at 40 m through a support's entire pocket. Spamming a sightline is healing denial, not "wasted" damage.

### Macro playstyle

Zenyatta's entire macro problem is that he pays for value in survival currency he does not have. Everything below flows from that.

**Position off two clocks, not one.** Discord dies after 1.5s of broken LOS and then locks you out of that target for 6 seconds; Harmony dies after 3s and re-applies freely. The asymmetry dictates your movement: **break line of sight in the direction of your Harmony target, never your Discord target.** Losing 1.6 seconds of sight on a discorded Ramattra costs you 7.5 seconds of amp. Losing 3 seconds of sight on your Harmony DPS costs you 105 HP and a button press.

**The four-rule position check** (cover, sightlines onto both teams, distance from flank angles, rotation options) is non-negotiable for Zenyatta specifically because he has no ability that buys time. You need a corner you can be behind inside one strafe, and you need enough distance from the flank entrance that a Tracer arriving costs her 1.5+ seconds of travel — that is your reaction window, and it is the only one you get.

**Rotate on your tank's attention, not on the clock.** Every Zenyatta angle is bought with someone else's aggression. Move when Reinhardt charges, when the D.Mon commits, when Winston jumps — not before, not two seconds after.

**Awkward's "no downtime" rule** (his personal all-time-highest-win-rate support, 63% career average across 570 games, including a 69% champion-1 season): treat your two inputs — left-click and right-click — as a single continuous resource with no gap between them. You are either shooting or charging a volley, never neither. He plays this out concretely: walk around a corner charging a volley, release on the peek, and if the volley doesn't land a kill it still did meaningful damage, so there is no such thing as a "wasted" charge as long as you kept moving. The corollary is that standing at maximum range and picking off shots is *not* the strong version of Zenyatta — his highest-value habit is constant repositioning between angles to stay unpredictable, which conveniently also solves his projectile-accuracy problem: the closer you fight, the easier your own orbs are to land, so mid-range aggression is both safer and more accurate than hanging back. His stated reason Zenyatta out-performs his "meta tier": his damage converts to *kills* the way a DPS's does, unlike Moira, whose comparable raw damage is DoT that rarely closes out a duel by itself.

**Discord your tank's opponent, always.** Awkward's framing is that Zenyatta's core value proposition isn't his own kills, it's that Discord makes your tank win *his* 1v1 almost automatically — whoever your tank is fighting, discord them, full stop, and let the front line collapse into your team's favour before you worry about anything else.

**The guard-dog model.** Korea's World Cup Zenyatta (Simple) worked against dive because the comp — D.Va, Jetpack Cat, Shion — held three separate angles onto the approach lanes; a flanker could not reach Zenyatta without eating two of them. When the D.Va ban landed, Korea stopped playing the hero entirely. Read that honestly: **Zenyatta is a pick you make when your team can deny the dive, not a hero who survives it.** If your tank is a Roadhog off doing his own thing and your co-support is Moira, you are not a Zenyatta, you are a free ult charge.

**Ult economy.** 2,500 points. Harmony at full uptime generates 35 points/s at best, 21/s off a tank, and nothing at all when it overheals — so *damage is your ult battery*, not healing. As a Tactician you bank up to 25% (625 points) of the next Transcendence past 100%; that overflow accrues at a 25% reduced rate (≈833 points of raw value to fill it) and passive charge does not contribute. Practical consequence: once you hit 100%, keep shooting — holding an ult on Zenyatta is no longer pure waste.

**Won vs lost fights.** With a won fight, do not chase; re-establish your sightline on the next choke, because your value is a function of standing somewhere before the fight starts, and you walk at 5.5 m/s. With a lost fight, leave *first*. Zenyatta has the worst disengage in the role; a stagger costs you ~15 seconds of walking and the entire next fight's setup.

### Micro playstyle

**Discord priority: discord the aggressor.** Not the tank, not the biggest health bar — whoever is currently aggressing or being aggressed on. A Ramattra parked on point who nobody is shooting gains you nothing; the Ashe taking an off-angle or the Kiriko your team is collapsing on converts immediately. Because of the 6s lockout, **wait until the target is committed in the open** rather than throwing it at someone about to round a corner.

**Discord and shoot different targets when it pays.** Keeping Discord on the enemy tank so your tank wins the duel, while your orbs pressure a backline squishy, is a real and underused line. It demands you accept lower personal kill conversion in exchange for a won front line.

**Volley discipline.** Never release a 1–2 orb volley; that is strictly worse than holding M1. Charge **behind cover**, step out, release, step back — the charge has a visible tell and a 0.6s recovery you do not want to be caught in. The pre-charged corner peek (charge, then round the corner and release into a target who has not seen you) is Zenyatta's highest-value single action.

**Animation cancels and settings.** Snap Kick cancels a charging alt-fire — that is your escape when a Genji sits in your face waiting to Deflect your volley (kick him 7 m away, then shoot). Orb application cancels reload by default; the hero-specific option lets you set this to Harmony-only, Discord-only or Off, which matters if you keep accidentally aborting reloads to re-orb. **Lower the Orb of Harmony / Orb of Discord sensitivity below 100%** to shrink the acquisition cone if you keep snapping the orb onto the wrong body.

**Duelling flankers.** Do not run — you cannot. Turn, Discord, strafe unpredictably, and fire at head level. One or two discorded orbs force Recall, Deflect or Translocate, which is a win even without the kill. Count Tracer's blinks. When you hear a Doomfist charging Rocket Punch, break the corner he is charging through *immediately* — that sound is your only warning and you die to it at 250 HP.

**Use bodies as cover.** Standing so your Zarya or Reinhardt is between you and the enemy Hanzo is real mitigation against projectiles, and costs nothing.

### What to DO

- Keep Discord alive on whoever is fighting; treat uptime as your primary stat.
- Park Harmony on the teammate about to take aggression, not the teammate who is already low in safety.
- Peek your Harmony target at least once every 3 seconds; peek your Discord target once every 1.5.
- Charge volleys behind cover and release on the peek.
- Shoot head level constantly. Zenyatta with 5,500 damage per 10 minutes is doing his job; Zenyatta with 3,000 is playing a worse Lifeweaver.
- Take Ascendance and use it in fights, not just for rotations.
- Pre-apply Discord *before* you press Transcendence — you cannot use abilities during it.
- Swap off. If a Doomfist or Tracer has killed you three times, they will hard-focus you for the rest of the match; either fundamentally change your default position or pick a hero with an escape button.

### What to AVOID

- **"Always heal the tank."** Wrong here more than on any other support: 35 HP/s cannot save a 700 HP tank, and it generates 40% less ult charge while you do it.
- **"Never damage as support."** Zenyatta's damage *is* his healing — it denies 30% of the enemy's healing output and it is the only way he charges Transcendence at a reasonable rate.
- Throwing Discord at a target who is about to break LOS. A 1.6-second sight break costs you a 6-second lockout.
- Holding Transcendence for a Dragonblade that may never come. Assess whether anyone actually dies; popping it because you heard a voice line is how Zenyattas die with 100% ult.
- Stacking Transcendence with Sound Barrier, or with a defensive ult that already covers the same damage window.
- Walking a long, open rotation alone. You have no dash, no fade, no TP; a 3-second exposed rotation against a Widow is a coinflip you lose at 250 HP.
- Standing still to shoot. Your hitbox is large, your movement is slow, and strafing is your entire defensive kit.

### Matchups

**DPS who delete you.** Doomfist is contested: Kajor and Muneeb rate him a real threat, but Awkward says "contrary to popular belief" he is fairly simple, because cover plus the Ascendance hover dodges his whole kit. The threat is Rocket Punch through a wall you are peeking, Seismic Slam for the confirm, and Meteor Strike targeted specifically at you. Answer: hover (Ascendance reduces slam and Meteor damage), break the corner on the punch charge sound, and never hold an angle he has a straight line into. Tracer and Sombra punish any isolated angle — hold your volley for the moment they commit, and remember a discorded head + body kills Tracer outright. Against Sombra specifically, KarQ's advice is blunter than a positioning fix: switch off Zenyatta the instant you see one, because you become her number one target after every EMP, which takes 25% of your current health and locks your abilities for 3s; if you insist on staying, hold Transcendence reactively for the unstealth or translocator throw rather than after the EMP has already landed. Widowmaker and Hanzo threaten your 250 HP from outside your comfortable engagement range; your counter is that your orbs have no falloff and a clean 5-orb volley (250) removes Widow from full, but don't duel her: pick her while she is scoped on someone else and from off-angles she cannot hear, which is why Awkward says "contrary to popular belief" Zen fares well against her, while KarQ calls peeking a good Widow for volleys "extremely risky". Reaper is "one of your most difficult match-ups" (Awkward): hard to kill 1v1 and unlikely to miss your hitbox, so poke him before Shadow Step brings him in and fight around cover. Genji Deflects your primary *and* your volley — bait it with a charge, melee-cancel the charge, then shoot after it ends. **Symmetra** is a threat the counter-rating tables miss: her Sentry Capacity turret-bomb build is explicitly tuned to punish low-mobility, squishy heroes, and Zenyatta is named alongside Ana, Widowmaker, Hanzo, Lifeweaver and Juno as one of her go-to targets — a turret trio dropped on your angle is a bigger threat than the turrets' raw DPS suggests, because you can't jump away from the slow the way a mobile hero can.

**Enemy supports you pressure at range.** Ana, Baptiste, Mercy pocketing a static DPS and Moira in the open all give you a projectile lane. Your Discord accelerates focus fire, but take the lane from cover rather than assuming the duel is free. Counterwatch's duel model rates Mercy (+7.2), Lúcio (+7.2), Juno (+6.5), Jetpack Cat (+6.4) and Lifeweaver (+6.2) as your hardest matchups. Counters.md treats Mercy as an overrated pick and Juno as contested: Awkward says there is not much Mercy can do once Guardian Angel is spent, and that you win the Juno 1v1 almost every time if you dodge her torpedoes around cover. Kiriko is a utility counter when Suzu cleanses Discord and starts the 6s lockout. The list also misses Illari, whom Awkward calls "a very dangerous match-up" because her burst rarely misses your hitbox. The Lúcio matchup has a specific failure mode worth naming: his own guide flags booping you *during Transcendence* as a deliberate play, since it can knock you away from the teammates you're trying to save without breaking the ult's invulnerability — pre-position so a boop throws you toward your team, not away from them, the same rule that applies to any displacement during Trans.

**Tanks.** You eat the slow ones: Ramattra (+10.8 in your favour), Reinhardt (+9.4), Roadhog (+8.6), Hazard, Mauga. Big bodies, no LOS breaks, discorded headshots landing every 0.4s. Hog's number predates his 6 Oct 2026 rework: his Trash Compactor (10s, lasts 2s) now absorbs projectiles in front of him, and pre-release players say every projectile can be absorbed, so stop firing volleys into his front while it is up and shoot him once it is spent (provisional: pre-rework source). You lose to anything that reaches you — Winston, D.Va, Ball, and a Doomfist who catches you in the open — and Zarya is a specific problem because her bubbles block Discord *application* (though not maintenance on an already-attached orb). D.Va is the worst of the divers: Awkward calls her "Zenyatta's biggest nightmare" because Defense Matrix eats your orbs and volley, so hold Discord until she has spent Matrix and Boosters. Sigma is miserable: barrier denies your orbs entirely, and Accretion into a rock-plus-melee sequence kills you outright. **Wrecking Ball deserves its own line, not a footnote in that list**: Ball vs Zenyatta is named as one of Ball's single most favourable tank matchups in the game — the framing from Ball's own advanced guide is that if the Zen "has no idea what he's doing, the fight feels like an MMA champion versus a two-year-old baby," because Ball's whole kit is built to invest in squishies rather than trade with tanks, and Zenyatta's complete lack of an escape ability means a piledriver commitment on you almost always pays off regardless of skill gap. Treat any Ball on the enemy team as a standing reason to keep your rotation short and your corner closer than usual, not just another dive tank on the list.

### Synergies

**Tanks.** D.Mon is one of your best partners at 58.3% combined win rate, and D.Va's Defense Matrix is the single ability that most directly covers your weakness, because it eats the dive tools aimed at you, and Discord converts her burst windows into kills. Junker Queen (57.1%) and Reinhardt (56.3%) are also top current duos. Torbjörn is the top listed partner at 58.8%; Discord also amplifies deployable damage.

**Co-supports, ranked by what they cover.** **Kiriko** — Suzu peel, TP back to you, and enough burst healing to carry the tank you cannot; underrated and probably the best pairing in ranked. **Brigitte** — on paper the strongest anti-dive backline in the game; she owns the flank you cannot defend. **Juno** — her speed ring partly launders your immobility and her healing scales where yours doesn't. **Lúcio** — speed and Beat cover your rotations and your worst ult windows, but between you there is almost no raw healing; only on comps that intend to close distance, and **never stack Beat with Trans**. **Baptiste / Mercy** — two glass cannons on long-sightline maps (Junkertown, Circuit Royale); enormous poke, zero peel, dies to a single competent dive. **Moira** — the classic trap: she covers your sustain and you cover her utility, and then one Winston ends the fight because neither of you can peel.

**Anti-synergies:** two immobile supports (Zen + Ana) against any dive comp; Zen + Moira or Zen + Mercy into Winston/D.Va/Tracer; any pairing where nobody on the team can contest the flank entrance nearest your default position.

**Ult combos:** Discord + any focus ultimate is the obvious one and it is still the highest-value thing you do. The modern, less obvious usage is **Transcendence as an engage enabler** — pre-discord the enemy support, pop Trans, and walk your tank and DPS through a choke they otherwise could not cross. That is how Korea beat the USA and Saudi Arabia at the World Cup: aggressive trans, not reactive trans.

### Maps

Counterwatch mode splits, 1 Oct 2026: **Escort 54.2% · Hybrid 54.0% · Push 53.3% · Flashpoint 53.1% · Control 51.9%.** Best maps: Junkertown 54.8%, Havana 54.7%, Blizzard World 54.4%, Hollywood 54.3%, King's Row 54.2%. Toughest listed: Runasapi 51.1%, Lijiang Tower 51.0%, Ilios 50.8%.

The pattern is exact. Zenyatta wants **long defended sightlines with a corner at his shoulder and a second level to rotate between**: King's Row second-point balcony, Hollywood's defender high ground over the main street, Junkertown's long first-point approach, Havana's constrained payload corridors. Escort and Hybrid give him a fixed attacking direction to hold, which is the only way an immobile hero can pre-position. Control is his worst mode because fights come from multiple directions, rotations are short and exposed, and the flank entrances on Ilios Ruins, Lijiang Garden and Samoa's lower levels can open directly onto the backline. On Push and Flashpoint, the bot/objective drags the fight into ground you did not choose; play Push around the fixed barriers and accept that Flashpoint's rotations will repeatedly cost you your angle. On a flat map with no high ground — Suravasa, New Junk City — Ascendance still earns its slot by making your peek height unpredictable.

Counter-intuitive but real: against a bunker/burst comp you may need to **play close to your team in tight geometry** rather than long, because a building that breaks their sightline to you is worth more than 15 extra metres of range. Against a poke comp, do the opposite — get far enough that their burst does not reach, and your no-falloff orbs still do.

### Tricks & tech

- **Snap Kick cancels a charging alt-fire.** The escape hatch against Genji's Deflect bait and anyone standing in your face.
- **Snap Kick pierces barriers and Defense Matrix, but Deflect blocks it,** and is amplified by Discord to 78. Against a tank running you down with no escape: Discord, two orbs, kick to cancel the recovery and create ~7 m.
- **Transcendence fully reloads your magazine.** Ult on an empty mag, not before the reload.
- **The Discord reticle is a wallhack.** An attached orb is visible through geometry — use it to pre-aim a charged volley at a corner your target is about to round.
- **Harmony ignores barriers completely** — you can apply and maintain it on someone standing behind a Reinhardt shield or inside a Sigma barrier. Discord cannot be applied through a barrier but survives one dropping in front of an already-marked target.
- **Orb sensitivity sliders** (10–100%, both orbs, independently) narrow the acquisition cone so a crowded teamfight stops stealing your orb target.
- **Transcendence can be displaced.** Position so an incoming boop throws you *into* a wall or corner, not away from your team.
- **Audio:** Doomfist's punch charge, Tracer's blink count, Genji's dash. These are your only early-warning systems; Zenyatta has no ability that rescues a late read.
- *Stadium only:* a Zenyatta item allows Transcendence to be cancelled early, refunding up to 65% of the ultimate charge. Sub-role passives, including Tactician overflow, do **not** apply in Stadium.

### Ult usage

Charge Transcendence with damage, not healing — 125 DPS beats 35 HP/s, and tank healing is taxed 40%. Once at 100%, keep generating value to fill the Tactician bank (625 points at a 25% reduced rate).

Hold it for: sustained-damage ultimates your team is standing in (Barrage, Death Blossom, Tactical Visor, Dragonstrike, Blizzard, Dragonblade), or a tank engage your team has to survive. Spend it for: an engage your team otherwise cannot make, with Discord already attached. Do not spend it: reactively on an ult announcement, when nobody is actually going to die, or stacked on top of another defensive ult.

It loses to anti-heal (Ana's nade, Junker Queen's Rampage), to single instances of burst greater than an ally's max HP, to walls and barriers cutting the aura, and to enemies simply retreating out of the 10 m radius and waiting six seconds. A Sombra EMP does not stop it — Trans cleanses the EMP hack off you — but against a full dive comp, holding it back rather than burning it into EMP is usually correct.

### Learning path

**Drill first:** volley discipline. In the practice range, hold every right-click to 4+ orbs, and practise the charge-behind-cover → peek → release → re-cover loop until it is automatic. Second: the LOS clock. Spend a session doing nothing but keeping Discord attached, counting to 1.5 whenever you break sight.

**Three measurable benchmarks** (against Counterwatch's per-10 role data):
1. **Damage ≥ 5,500 per 10 minutes.** Below ~4,000 you are playing a worse version of another support.
2. **Deaths ≤ 6.0 per 10 minutes.** The hero average is 6.9; getting below the *role* average of 6.2 on the role's most fragile hero is the actual skill test.
3. **Discord uptime.** Track it in the replay viewer over three full fights; if the orb is off a live target for more than a quarter of the fight, positioning — not aim — is your bottleneck.

**The common plateau** is the one Zenyatta players hit around Diamond and never leave: the aim is fine, the discord is fine, and they die 8–9 times a game to the same flanker because their default position never changes between fights. The fix is not mechanical. Pick your angle *before* the fight starts, with an escape corner and a covered rotation to the next one, and change it the moment somebody kills you twice from the same direction.

### Sources

- Overwatch Wiki — Zenyatta: https://overwatch.fandom.com/wiki/Zenyatta (abilities, perks, hero-specific options, balance change logs; raw wikitext via `?action=raw`)
- Overwatch Wiki — Hit points: https://overwatch.fandom.com/wiki/Health (hero health pools, armor/shield mechanics, out-of-combat regeneration)
- Counterwatch — Zenyatta hero page (win rate, rank splits, per-10 stats, map and mode splits, counters, duos; updated 20 Sep 2026): https://www.counterwatch.gg/stats/overwatch/heroes/zenyatta
- Counterwatch — Season 4 tier list: https://www.counterwatch.gg/stats/overwatch/tier-list
- owperks — Zenyatta perk pick rates: https://owperks.com/en/supports/zenyatta
- r/Competitiveoverwatch — community reaction to the Harmony line-of-sight nerf: https://www.reddit.com/r/Competitiveoverwatch/comments/1wb90vt/genuinely_why_did_they_do_this_other_than_simply/

**YouTube transcripts pulled (yt-dlp, saved under `transcripts/`):**
- "How Korea's Zen Has NO Counters…" — Kajor, 16 Sep 2026 (`zenyatta-kajor-korea-nocounters.txt`)
- "How Zenyatta COUNTERED The Cat Bastion Meta..." — Kajor, 17 May 2026 (`zenyatta-kajor-catbastion.txt`)
- "How to Play EVERY Hero in Overwatch 2 (ADVANCED Guide)" — Kajor, Zenyatta section (`zenyatta-kajor-megaguide-section.txt`)
- "Zen Guide | The BEST ZENYATTA Guide In Overwatch 2" — Kajor (`zenyatta-kajor-bestguide.txt`)
- "How To CARRY with ZENYATTA Against DIVE in Overwatch [EDUCATIONAL]" — Muneeb Plays, 18 Apr 2026 (`zenyatta-muneeb-vsdive.txt`)
- "How To Dominate Champion Lobbies On Zenyatta" — Awkward, 10 Jul 2026 (`zenyatta-awkward-champion.txt`)
- "How To Play Zenyatta (Highest Winrate Support)" — Awkward (career 63% win rate / 570 games, "no downtime" and discord-the-tank's-opponent framing) (`zenyatta-awkward-highestwr.txt`)
- "Zenyatta guide from a top500 Zen" — OhDough (`zenyatta-top500.txt`)
- "1 ZENYATTA TIP for EVERY HERO" — KarQ (`zenyatta-karq-1tip.txt`)
