## Ana

**Sub-role:** Tactician. **Archetype:** debuffer / skill-support. **Healing profile:** high sustained single-target healing gated behind aim, plus one 12-second burst-and-amplify cooldown. Zero mobility, zero self-heal from her weapon, 250 HP.

**Current standing:** 49.0% win rate across 373,446 tracked 5v5 matches (Counterwatch, 2 Oct 2026) — Tier C. Grandmaster+ is 49.8% at 41.3% pick rate. The rank split is narrow, so do not read it as proof that cooldown discipline or survival alone explains performance.

### Kit — exact numbers

| | Value | Non-obvious rules |
|---|---|---|
| **Biotic Rifle (hipfire)** | 75 heal/damage over 0.59s, 1.25 shots/s, 15 ammo, 1.5s reload, 125 m/s projectile, 0.15m radius, no spread, no falloff | **93.75 HPS while firing; 83.33 HPS including reload.** Ignores armor damage reduction entirely. Applies a DoT/HoT — **health packs cleanse the damage-over-time**. **Shots pass through full-HP allies without affecting them** (shoot through your own tank). Blocked by barriers; eaten by Defense Matrix / Kinetic Grasp / Deflect. Cannot headshot by default. |
| **Biotic Rifle (scoped)** | Same damage/healing/ROF. Hitscan. 0.24s scope-in, 0.16s scope-out, **−65% move speed** | **Projectile radius flips: 0.04m vs enemies (0.07m before 6 Oct 2026), 0.30m vs allies.** Scoping makes you *much* better at healing and slightly *worse* at hitting enemies. Leaves a visible tracer revealing your position. |
| **Sleep Dart** | 14s CD, 5 damage, 0.24 + 0.75s cast, 60 m/s, 0.2m radius. **5s max vs non-tanks, 3.5s max vs tanks**, 0.5s minimum, 0.5s wakeup on damage | Cleansable (Kiriko Suzu, Venture Burrow). Orisa Fortify = immune. Slept airborne targets keep momentum → environmental kills. You can steer the flight path during the 0.75s cast; there is a further 0.08s where the shot is locked in but not yet fired. *In 6v6 it is 12s CD with no tank duration reduction.* |
| **Biotic Grenade** | 12s CD, **90 damage / 90 healing**, 4m radius, 3s duration, 30 m/s arcing projectile, 0.69s recovery | **+50% healing received (allies), −100% healing received (enemies).** Passes through full-HP allies. Affects health packs and **shield regeneration** (stops enemy Sigma/Zarya/Domina shields refilling). **No effect on overhealth** — it does not stop Lúcio's Sound Barrier. The projectile is destroyed by Defense Matrix / Kinetic Grasp / Javelin Spin / Power Matrix / Kekkai Sanctuary and **reflected by Genji's Deflect**, but the explosion itself is unaffected once it detonates. Kills Wrecking Ball's Minefield mines outright. |
| **Nano Boost** | **2300 ult cost**, 8s duration, 40m range, 0.128s cast + 0.6s recovery. **+50% damage dealt, −50% damage taken, 250 instant heal** | Ignores barriers and bodies; cannot miss; cannot be Deflected or Matrixed. **But if the target dies before the projectile lands, it is consumed and wasted.** Damage reduction is capped at 50% total with other reduction sources (Nano on Bastion's Ironclad = still 50%). +50% is an "Amp Out" — **it never boosts deployable damage** (Ball's mines, turrets, B.O.B. is a hero and *is* boosted). The 250 heal is blocked entirely if the target is anti-healed. |
| **Tactician passive** | Store up to **25% of your next ultimate past 100%** (≈575 charge). Overflow accrues at a **25% reduced rate** and gains **no passive charge** | See *Ult usage*. |

### The anti-heal interaction (the number everyone gets wrong)

Biotic Grenade's +50% **stacks additively with the global −30% / −15% healing-received reduction**, not multiplicatively. Concretely, on an ally who is actively being shot:

- Squishy, naded, under fire: `1 + 0.50 − 0.30 = ×1.20` → your rifle heals **112.5 HPS**, not 140.6.
- Tank, naded, under fire: `1 + 0.50 − 0.15 = ×1.35` → **126.6 HPS**.
- Naded, *not* under fire: ×1.50 → **140.6 HPS**.
- Under fire, no nade: ×0.70 → **65.6 HPS** on a squishy. This is the real number for most of a teamfight.

Two follow-ons. First, the grenade's own 90 healing is **not** amplified by heal-amp but **is** reduced by heal-reduction — so a nade on a squishy who's being shot heals 63, not 90. Second, your nade's −100% is absolute denial: once anti'd, a target cannot be healed for 3 seconds, and the global passive is redundant on them.

Also note the +50% obeys a **heal amp cap**: it does not stack with Wuyang's Guardian Wave.

### Perks

| Perk | Effect | Verdict |
|---|---|---|
| **Local Anesthetic** (minor) | Sleep Dart explodes on impact, slowing nearby enemies and dealing **45 damage over 3s** | New on 6 Oct 2026; Groggy was replaced. No pick rate or creator verdict yet. |
| **Speed Serum** (minor) | Nano grants **+30% move speed to Ana and the target** (nerfed from 40% on 16 Jun 2026) | Pick rate **82%** (owperks.com, before Groggy was replaced). Default (Kajor). The overlooked half is *"and Ana"*: it is your only movement ability. |
| **Headhunter** (major) | Biotic Rifle can crit, **×2** (buffed from 1.5x on 14 Oct 2025) | Pick rate **75%**. 150 per headshot: **two headshots kill any 250 or 275 HP hero** (300 damage). Take this on open maps, into Pharah/Echo/Widow, and any time you are the one contesting a sightline. |
| **Biotic Bounce** (major) | Grenade bounces and explodes a second time for **60 damage and healing** | Pick rate 25%. Total 150 nade damage; 150 + two shots = 300, which kills 275 HP. Take it into brawl/grouped comps (Mauga, Rein, Reaper) where the second detonation reliably catches the same cluster, and when you're the sole burst-heal on a Rein/Mauga tank. |

**Decision rule:** Speed Serum is the normal minor and Headhunter the normal major. The old dive-comp minor (Groggy, per Kajor, Fapelele and KarQ) was removed on 6 Oct 2026, and nobody has judged Local Anesthetic yet. Kajor takes Biotic Bounce into clumped comps on short-sightline maps without Kiriko.

### Healing & damage math

**Topping up tanks from critical (no incoming damage, no nade):** Roadhog 750 HP = 8.0s of firing (10 shots, one reload). Reinhardt or Mauga 700 = 7.5s. D.Mon 700 = 7.5s. D.Va 675 = 7.2s. Hazard / Domina 650 = 6.9s. Winston 625 = 6.7s. Sigma / Orisa 600 = 6.4s. Zarya 550 = 5.9s. Ramattra / Doomfist / Junker Queen 525 = 5.6s. Nade first and the same Reinhardt takes 4.3s (90 instant, then 610 at 140.6 HPS). **That difference — three full seconds of your life spent looking at a tank — supports using nade defensively when burst healing decides the fight.**

If that tank is being shot, the honest figure is 79.7 HPS, which means ~8.8 seconds. You cannot out-heal focused fire on a tank. Use nade when it buys survival or a conversion window, then get back to damage.

**Your damage breakpoints (0.8s between shots, 1.25 shots/s):**
- 175 HP (Tracer): 3 shots, 1.6s.
- 225 HP (Sombra, Wuyang): 3 shots, 1.6s.
- 250 HP (most DPS and Supports, including the mirror Ana): **4 shots, 2.4s** — or nade (90) + 3 shots = 315, or **2 Headhunter headshots**.
- 275 HP (Reaper): 4 shots, or Biotic Bounce nade (150) + 2 shots = 300.

The takeaway: without perks you need 2.4 seconds of uninterrupted line of sight to kill a 250 HP hero who isn't being healed. Every diver in the game kills *you* in under 1.5. You do not win duels with the rifle. You win them with sleep, nade, and a corner.

**"Enough healing" numerically:** Ana averages 6,604 healing per 10 minutes versus a 7,906 Support average, and 3,548 damage versus 3,702. Those scoreboard figures do not include the healing denied by nade or uptime denied by sleep.

### Macro playstyle

**The single organizing rule** (Spilo, *Ana vs. Dive*): *whoever is actively fighting you is your problem, and nobody else is.* Not "dive heroes are my problem." If the Tracer is across the map harassing your front line, she is not your problem and giving her your attention is throughput you're donating. If a Ball is on you, do not look back at your tank — that micro-adjustment is exactly what costs you the pre-slam sleep.

**Position from cooldowns, not from distance to your team.** The sequence is: pick the angle → confirm you have a sightline that pressures something → *then* decide whether your cooldowns are for offence or self-preservation. Ana players lose games by inverting this and hugging their tank, which produces the worst possible outcome: no sightline to pressure with, and a position the enemy can collapse on anyway because you're stacked with four other bodies.

**Awkward's distance rule.** Awkward's framing (rank-1 Ana, multiple seasons): you are not choosing between "far" and "close," you're choosing the *one spot* just outside the danger zone of whoever can punish you — outside Hog's hook range, outside Zarya's beam, outside Ashe's falloff — while staying close enough that your nade and sleep still land with a useful travel time and you can follow up on the kill if the target rounds a corner. Standing at max rifle range solves the damage problem and creates a worse one: your projectiles take so long to arrive that any strafing target simply walks out from under them. His second rule is the "hypnosis test" applied to positioning: stand where a stray shot at your tank does not also clip you, and where a Reinhardt's shield doesn't block your own sightline — never plant directly behind your team, always take a slight off angle so the enemy's attention is split between two things instead of stacked onto one.

**Heal to "not dying," not to full.** Awkward's single biggest efficiency claim: most Ana players heal every 10–20 HP of chip damage out of habit, and that habit is the entire gap between a support who heals a lot and a support who *wins*. The rule he plays by — heal when a teammate is about to die, not when they've lost health — freed up enough of his attention in his own benchmark games to run 10k+ damage and 10k+ healing in the same 10-minute match while posting the lowest death count on the server. A 300 HP tank does not die to a Moira's DPS in the next five seconds; shoot the Moira instead and heal the tank once she's dead. This is the same "damage denies more than healing restores" logic as the anti-heal math above, just applied to your decision-making cadence rather than to nade math.

**Your advantage versus dive is range, and range is a cost you impose.** Anything can reach you. The question is whether reaching you costs the enemy a resource and 3 seconds. Take angles where a Winston has to burn Jump Pack and land in the open, not angles where he arrives with cooldowns up. Do not ask your team for peel in comms — take the angle, and if peel arrives it's a bonus.

**Do not play for backline nades against dive.** Kajor's framing is exactly right: against Sombra/Tracer/Winston you are not fishing for nades in the enemy backline, you are moving between covered positions with sightlines back to your team, holding both cooldowns, and punishing the moment they spend resources elsewhere. Against static/poke comps the script inverts — you become the aggressor, rotate to off-angles, and fish for five-man antis.

**Nade timing is team-state timing, not enemy-state timing.** A perfect five-man anti with no follow-up is worth zero. Throw when your tank swings, when your Winston dives, when your DPS ults — both because your team can convert, and because nobody is looking at you while the tanks are drawing attention. The counter-mistake is equally common: using nade on a full-HP diver at the start of a duel you could have won with your gun, leaving you with no self-heal and no anti for the next 12 seconds.

**Retreat discipline.** You have no escape. That means the decision to leave is made *one rotation early*, at the moment you lose your cooldowns, not at 80 HP. The rule: no cooldowns = play a covered position with a health pack behind you. Both cooldowns = you have earned the right to walk forward.

### Micro playstyle

**Quickscope.** Hold ADS and watch for the white scope outline — it appears a few frames before the zoom completes. Fire immediately after it. You get hitscan healing without staying scoped in a narrow FOV. Do not stay scoped for more than four or five shots unless the angle is safe.

**KarQ's three-shot breakdown.** KarQ's practical-guide framing splits Ana's aim into three distinct tools, not two: unscoped (~25% of shots — point-blank tanks and true 1v1s where you need full strafe speed), fully scoped (~60% — anything past roughly 20m, and his rule of thumb is "if in doubt, scope"), and quickscope (~15% — repositioning between cover or dueling a mobile flanker like Genji where hard-scoping the whole fight gets you punished for standing still). The failure mode he calls out explicitly: quickscoping too fast re-triggers the zoom-in animation before you've fired, and you get stuck re-scoping with no shot out — there is always a small delay after the tap, respect it rather than mashing.

**Scope to heal, hipfire to fight.** The ally hitbox is 0.30m scoped versus 0.04m for enemies (0.07m before 6 Oct 2026). Past roughly 21 metres, scoping is a straight throughput gain on allies. Close in, hipfire and keep your movement and peripheral vision.

**Shoot through your own tank.** Full-HP allies don't block darts. A full-HP Reinhardt in front of you is a free firing lane onto whatever is behind him.

**Recoil quirk.** After each shot the camera raises ~2 units and settles back. Unlike Cassidy, Ana cannot fire again until it has settled — fighting the reset with your mouse does not let you fire faster. Leave "Recoil recovery aim compensation" on and let it resolve.

**Settings:** turn **"Nano Boost requires target confirmation" ON** (the prompt lasts 3 seconds, 1 second if LOS is broken, cancellable with right-click) and lower **"Nano Boost sensitivity"** if you want a smaller maximum acquisition angle.

**Self-peel sequencing against a committed diver:** sleep first if you can hit it, and if you hit it, *leave them asleep and walk away* unless your team is present — you cannot solo-kill a slept 250+ HP hero before the 0.5s wakeup chain saves them. If you miss the sleep, nade yourself (90 heal, and it denies their healing if they're in the 4m radius), back to a corner, and win slowly. The duel is not one you can win; it is one you can lose very slowly, and every second is a second the enemy diver isn't contributing to the fight.

### What to DO

- Use cooldowns. Both of them. Constantly. The most common losing Ana profile at every rank is a player with 90% sleep uptime and a full nade sitting on cooldown-ready doing nothing.
- Nade offensively by default; defensively when you or a tank is about to die. Kajor's rule — sleep defensively, nade offensively — is still the right prior.
- Prioritise targets by *danger × ease of hitting*, not by health bar. A hovering Pharah is both. A 50-HP-missing Reinhardt is neither.
- Throw the nade at a **hero**, not at a spot. A nade aimed at geometry misses; a nade aimed at the Soldier either antis the Soldier or forces a Suzu.
- Nade the ground *near* Genji, never at him — Deflect turns it around.
- Against Reinhardt's barrier, nade the wall behind him; the splash goes around.
- Bank the overflow. Keep healing and shooting at 100% ult.

### What to AVOID

- **"Always heal the tank."** Healing tanks generates **40% less ultimate charge and perk progress**. That makes tank chip-healing a slower route to Nano and perks than healing non-tanks or damaging enemies. Heal the tank when the tank is dying, not when the tank is at 80%.
- **"Never damage as a Support."** You have no falloff, no spread, and 93.75 DPS. On a 250 HP target that is a 4-shot kill. Against Pharah you are one of the listed hitscan answers (KarQ: shoot her "the second she is spotted"); Echo is not a listed Ana matchup.
- Standing still. In current Overwatch a static Ana is a dead Ana; she is scouted, locked down, and deleted.
- Nading a full-HP target as a defensive reflex, then having nothing when you're at 100 HP.
- Holding sleep "for the ult" when a Ball is rolling at you. Sleep the engage.
- Taking an angle with no sightline. If you can't see anything, you are not playing the game — you are standing in a corridor waiting to be found.
- Waking your own sleep with a stray rifle shot. Any damage wakes them in 0.5s.

### Matchups

**DPS who delete you.** *Tracer* — 175 HP means 3 shots; Recall undoes your anti entirely, so anti her *after* Recall. *Genji* — Deflect eats both cooldowns; aim nade at the floor, and hold sleep for the blade (a slept Genji wastes Dragonblade). Good Genjis know this and will wait to activate Swift Strike/phase out of the sleep's short cast window rather than trade — KarQ's advice against a Genji who has shown he understands the matchup is to not throw the dart on reaction to his approach, but on the read of his dash, since a skilled Genji will bait the cast and dodge it on cooldown. *Widowmaker* — she needs one headshot, you need four shots; only counter-snipe from behind cover or a barrier, and remember your scoped tracer tells her exactly where you are. *Reaper* — loud, huge hitbox, easy sleep, and your nade shuts off The Reaping.

**Supports you out-value.** *Moira* can dive and kill an Ana after forcing her cooldowns: Counterwatch rates her +4.9, and Fade is her answer to nade. *Mercy* becomes a damage-boost bot under anti. *Lifeweaver* loses his healing entirely. *Zenyatta* is a genuine skill-versus-skill duel rather than an automatic win. *Juno* is contested: Aspen names Ana alongside D.Va as a match-up she is weak into, while counters.md does not list Ana as a settled Juno counter. *Kiriko* is the exception: Suzu cleanses your anti **and** your sleep, so bait it with one cooldown before committing the other.

**Supports who threaten you.** *Sombra* (a support since 6 Oct 2026, still a flanker: Questron calls her the most damage-focused support) — no audio cue on approach. Hack is gone, so she can no longer lock out your Sleep Dart before she shoots; only EMP does that now (3s). Her Cyberspace (12s, zone lasts 3s) halves your damage and healing while you stand in it, so step out of the zone before you trade. The counter is still positioning where she must cross open ground (provisional: pre-rework source).

**Tanks who threaten you.** *Winston* is Ana's clearest tank counter (+5.4). Inside his bubble, sleep him or back out of the dome so he has to follow. *Wrecking Ball* is harassment more than a kill threat unless you stand isolated from your team (counterwatch -1.7); sleep him before the slam, which requires giving him your attention *in advance*. Redeznt tells Ball players not to waste bans on personal counters like Ana because they are outplayable. *Doomfist* is contested: Kajor says saving Sleep Dart for the moment he Power Blocks makes his combo "a lot more difficult", and he becomes viable after Sleep Dart is spent. *D.Va* can eat Sleep Dart and Biotic Grenade with Defense Matrix; wait for it to end. Conversely Ana counters *Roadhog* (+9.4, a pre-rework stat: since 6 Oct 2026 his Trash Compactor (10s, lasts 2s) absorbs projectiles in front of him, and pre-release players say that includes your Sleep Dart and nade, so throw both while it is on cooldown or from his side; provisional: pre-rework source), *Reinhardt* (+7.0), *Ramattra* (+6.1, until Sleep Dart is spent) and *Domina* (+8.6, a stat read only; no creator discusses it).

### Synergies

**Co-supports.** *Kiriko* is the standard: Swift Step and Suzu cover the two things Ana structurally cannot do (reposition, cleanse), and Suzu removes an enemy Ana's anti from you. *Brigitte* is the correct answer to hard dive — she is a bodyguard who Whip Shots divers off your high ground, and the pairing is at its best when you hold elevation together. *Lúcio* is the mobility fix: speed lets you rotate aggressively between angles instead of committing to one, which is the whole macro game. *Juno* (Survivor) covers your multi-target healing gap and brings the AoE amp you don't have.

**KarQ's tank-priority list.** KarQ's practical guide picks Ana *from the tank*, not the other way round: best with D.Va and Winston (both benefit hugely from Speed Serum's mobility window and a life-saving Nano at the moment they commit), fine with Junker Queen, and only a poke-map pick with Sigma — where he says he'd rather run Baptiste, Zenyatta or Wuyang for the extra range. His support-pairing take is looser: Ana is "not a bad pairing for anybody" except when the enemy comp makes staying scoped-in impossible (heavy dive), in which case pair with something that can physically protect her (Brigitte, Mizuki) rather than swapping heroes outright.

**Anti-synergies.** *Ana + Zenyatta* and *Ana + Baptiste* are both two-Tactician pairings with zero mobility and zero peel — they win poke maps and evaporate to any dive. *Ana + Moira* leaves you with a co-support who is mechanically incapable of peeling and whose Medic self-sustain means she has no reason to come back for you. *Ana + Mercy* means Mercy pockets a DPS and you are the sole healer for three other bodies while also being the enemy's first target.

**Tanks.** *Reinhardt* is a strong partner: huge easy-to-heal hitbox, a barrier that protects your sightline, and Nano+Shatter. *Junker Queen* and *Mauga* both convert your nade amp directly into extra self-sustain via lifesteal/Berserker. Counterwatch's current top Ana duos are Torbjörn (54.7%), D.Mon (53.9%), Reinhardt (52.8%), Zenyatta (52.6%) and Vendetta (52.6%).

**Ult combos.** Nano-blade (Genji) remains the highest-ceiling combo because +50% damage indirectly accelerates his Dash resets. Nano-visor (Soldier: 76) is the reliable version. Nano + Death Blossom, Nano + Shatter, Nano + Rampage, Nano + a high-energy Zarya (her weapon scaling multiplies against the flat Amp Out), Nano'd B.O.B. (he's a hero, not a deployable — 1000 HP at −50% taken).

### Maps

**Best (Counterwatch win rate):** King's Row 50.1%, Havana 49.8%, Junkertown 49.8%, Midtown 49.7%, Route 66 49.6%. The pattern is long, layered Escort/Hybrid lanes with elevated side platforms that have two exits — King's Row first-point high ground, Route 66's diner roof. You want a perch with a retreat, not a perch.

**Worst:** New Junk City 46.9%, Lijiang Tower 47.8%, Aatlis 48.0%. **By mode: Hybrid 49.5% > Escort 49.2% > Control 48.4% > Push 48.3% > Flashpoint 47.6%.** Flashpoint is difficult for Ana: five rotating objectives mean the fight relocates before you can walk there, and the open Aatlis/New Junk City geometry offers sightlines without cover behind them. Push also punishes a hero who cannot reposition quickly.

On Control, Lijiang's Garden and Control Center are the archetypal good Ana positions — cover, sightline onto point *and* onto the enemy rotation, distance from flanks, and multiple exits. Lijiang Night Market is the opposite: compressed, few sightlines, and you have to walk forward to make one. When a map doesn't give you a sightline, you must *manufacture* one by walking forward to a corner — which is only safe when both cooldowns are up.

### Tricks & tech

- **Nade through Defense Matrix:** if it has already detonated, DM cannot remove the effect. Only the in-flight projectile is eatable.
- **Nade destroys Minefield** — one grenade clears a chunk of Ball's mines outright.
- **Nade stops shield regeneration** on Sigma, Zarya and Domina, and speeds your Zen's.
- **Nade does not stop Sound Barrier** (overhealth, not healing) but *does* stop Transcendence (healing).
- **Health packs cleanse your rifle DoT** — an enemy grabbing a pack drops your pending tick.
- **Sleeping a target mid-air preserves momentum** — the cleanest environmental-kill setup in the game.
- **Sleep fully cancels Gravitic Flux** and wastes Primal Rage's duration if you then leave Winston alone.
- **Set nades:** fixed crosshair reference points that land a grenade on a known choke every time. Worth building three or four for the maps in your rotation.
- **Audio:** you can hear Tracer. You cannot hear Sombra. Treat unaccounted-for Sombra as permanently present and Tracer as absent until you hear her.
- Hipfire shots are nearly invisible; scoped shots leave a tracer. Against an enemy sniper, hipfire until you commit.

### Ult usage

Nano costs **2300**. The Tactician passive changes how you should think about holding it more than any other fact in this chapter.

Conventionally you use an ult near 100% because charge past 100% is destroyed. **That is not true for Ana.** You bank up to 25% (≈575 charge) of your next Nano while sitting at full. So holding Nano is *free* — up to a limit. The limit is reachable: the overflow accrues at a 25% reduced rate and receives **no passive trickle**, so filling all 575 requires roughly 767 charge worth of actual healing and damage. At Ana's tracked rate of ~10,200 combined healing+damage per 10 minutes (≈17/s of active output), **that's on the order of 45 seconds of real fighting** — approximately one teamfight. *(Rate estimate derived from Counterwatch per-10-minute figures, not an in-game readout.)*

The practical rules that fall out:

1. **Hold Nano through the end of one fight. Do not hold it across two.** Once the orange overflow bar above your ult icon is full, every point of healing and damage you generate is being thrown in the bin. That is the moment to force a Nano even on a mediocre target.
2. **Stop heal-botting your tank when you're near ult.** Tank healing generates 40% less charge *and* 40% less perk progress. If you want Nano before the enemy's, your charge comes from damage and from healing squishies.
3. Never Nano into a live Zenyatta Transcendence or a Kiriko with Suzu up — Trans neutralises the damage and Suzu cleanses your setup. Bait or kill them first.
4. Never Nano a target already below the damage-reduction cap with another source; it's wasted.
5. Watch the enemy Ana's ult. Sleep Dart is the definitive counter to a Nano'd hero, and a Nano is worth 2300 charge to throw away on a 0.75s dart cast.

**Best Nano targets across the 15-tank roster:** Reinhardt (Shatter follow-up, trivially healable), Junker Queen (Rampage anti-heal plus lifesteal that scales with her boosted damage), Mauga (sustained DPS and Berserker temp health both scale), Ramattra (Nemesis punches and Annihilation), Zarya at high energy, Doomfist and Hazard (their mobility means all 8 seconds get used), D.Mon (Limit Break).

Both Awkward and KarQ converge on the same three-tier priority when the "one obvious kill combo" isn't there: **(1) team-wipe potential** — a hero about to land a fight-ending ultimate (Dragonblade, a big cooldown chain) is always the first look; **(2) tempo on a tank who's about to commit** — nanoing a Winston or Reinhardt *before* he jumps/charges, purely to swing map control, is a legitimate default when nothing flashier is on the table, and both creators describe using it reactively the instant a tank starts pushing into space rather than holding for a "perfect" target; **(3) a save** — the 250 instant heal plus 50% damage reduction on a teammate who is about to die can singlehandedly flip a duel, and is worth spending 2300 charge on even with no follow-up kill. The common beginner error both call out: holding Nano for a flashy combo that never arrives while your tank slowly loses a fight you could have swung with a tempo Nano two seconds earlier.

**Worst:** **Wrecking Ball** — Minefield is a deployable and receives *no* damage boost, so you're paying 2300 for a fatter Ball. **Orisa** — Fortify and Terra Surge already give her damage reduction, so half your ult is redundant. **Sigma** — Gravitic Flux value is positional, not damage-scaled, and he doesn't want to brawl. **Winston** — Primal Rage's damage is low enough that +50% of it is small, and he's rarely in your line of sight to sustain anyway. **D.Va** — Self-Destruct doesn't benefit and her ranged DPS is negligible.

**When to Nano a Support:** only to save a life or revert pressure. A Nano'd Zenyatta or Baptiste being focused can survive and turn a duel; that is a legitimate use of 2300 charge when the alternative is losing a support and the fight.

### Learning path

**Drill first, in order:** (1) quickscope healing on moving allies in a custom game until the white-outline timing is automatic; (2) the 0.75s sleep dart lead at 20–30m on a strafing bot; (3) three set-nade reference points on your two most-played maps.

**Three measurable benchmarks:**
1. **Nade uptime.** Your grenade is on a 12s cooldown. Over a full match, count how long it sits available. Target: under 20% of fight time idle.
2. **Sleep hit rate on engages, not on fishing.** Track separately. Target 50%+ on divers committing to you; fishing sleeps at range should be near zero of your total attempts against dive comps.
3. **Deaths per 10 minutes.** Ana's average is 6.1. If you're above 7 and your damage is below 3,500/10min, you are dying for nothing — the problem is angle selection, not aim.

**The common plateau:** the Ana who has learned to hit shots but still positions relative to her tank. Symptoms — high healing, low damage, death by flanker every third fight, nade always available and never thrown. The fix is not mechanical. It is the Spilo rule: pick an angle that pressures something, confirm what is actually fighting you, and spend your cooldowns on that and nothing else.

### Sources

**Wiki / official**
- https://overwatch.fandom.com/wiki/Ana (abilities, perks, hero-specific options, balance change log)
- https://overwatch.fandom.com/wiki/Hit_points (hero and tank health pools)
- https://overwatch.fandom.com/wiki/Roles (15-tank roster confirmation)
- https://overwatch.fandom.com/wiki/D.Mon · https://overwatch.fandom.com/wiki/Domina
- https://overwatch.blizzard.com/heroes · https://overwatch.blizzard.com/heroes/dmon

**Stats**
- https://www.counterwatch.gg/stats/overwatch/heroes/ana (win rate, pick rate, per-rank split, per-map and per-mode rates, counters, duos — data as of 20 Sep 2026)
- https://www.counterwatch.gg/stats/overwatch/tier-list
- https://owperks.com/en/supports/ana (perk pick rates)

**YouTube transcripts** (saved to `transcripts/`)
- Kajor — *"Ana Guide | The BEST Ana Guide In Overwatch 2"* → `ana-kajor-bestguide.txt`
- Kajor — *"How to Play EVERY Hero in Overwatch 2 (ADVANCED Guide)"*, Ana section 6:18:00–6:32:28 → `ana-kajor-megaguide.txt`
- Spilo (Spilo Clips / CoachSpilo) — *"Ana vs. Dive: the Complete Guide"* → `ana-spilo-vsdive.txt`
- BKAir — *"The ULTIMATE Ana Guide — Master Ana in Overwatch 2 (Positioning, Nades, Sleep & Pro Tips)"* (Jan 2026) → `ana-guide2.txt`
- Awkward — *"The Only Ana Guide You Need"* (rank-1 Ana, positioning/cooldown-economy fundamentals + two full VOD demonstrations) → `ana-awkward-onlyguide.txt`
- KarQ Archives — *"Practical Ana Guide (Tips, Tricks, Perks)"* (perk picks, three-aim-style breakdown, tank/support pairing priority, live VOD commentary) → `ana-karq-practical.txt`

**Community**
- r/AnaMains and r/OverwatchUniversity perk and one-trick threads, reached via web search (the Reddit API was not queried directly).
