## Brigitte

**Sub-role:** Survivor · **Archetype:** Brawl · **Healing profile:** conditional sustained (an aura you must earn by hitting things) plus a charge-limited burst on Repair Pack.

Brigitte is the anti-dive bodyguard of the support roster: a 175 HP / 75 armor brawler whose output is gated on standing close enough to hit an enemy, and whose actual job is to make the enemy's flankers decide the dive isn't worth it. Her stat line says this out loud. Counterwatch's community tracking (5v5, all ranks, 66,685 matches, updated 2 Oct 2026) has her at **52.2% win rate, A tier, 5% pick rate** — second only to Zenyatta (53.6%) among supports — while she *heals below the support average* (6,968 per 10 min vs. 7,906) and *dies more than any other support* (7.7 deaths/10 min vs. 6.2 average), with above-average damage (3,964 vs. 3,702). She wins games while losing the healing scoreboard. Note her win rate is broadly flat with rank (52.4% Bronze → 50.4% GM+) while pick rate rises from 4.2% to 8.7%: at the top she is a deliberate counter-pick, not a default.

One classification note: since 6 Oct 2026 there are six Survivors (Brigitte, Doctrine, Illari, Juno, Mizuki, Wuyang); Doctrine is the new one, so the wiki's old "6 Survivor heroes" line now matches its list.

### Kit — exact numbers

| Ability | Numbers | Mechanical rules that actually matter |
|---|---|---|
| **Survivor passive** | Movement abilities start passive health regen immediately; minimum **0.25s** if you take damage after | Shield Bash is her only movement ability. Base regen is 10 HP/s + 5% max HP/s = **22.5 HP/s** for her. The value isn't the 0.25s floor (~5 HP) — it's skipping the normal 6-second out-of-combat delay. Bash into cover and you are already regenerating when you land. |
| **Inspire** (passive) | **12 instant + 45 over 4s** (11.25 HP/s) · radius **20 m** · triggers off Rocket Flail, Whip Shot, Shield Bash | **1.25s internal cooldown for Flail only**; Whip Shot and Shield Bash bypass it. Two flail swings take 1.2s, just under the CD — so mindless swinging on one target procs roughly **every third swing**. Ignores barriers/DM/Deflect. The pulse is a **snapshot at the position where you dealt damage** and does not follow you; allies in LOS at that instant get the HoT and keep it after leaving the radius. No LOS = no proc for that ally. Doesn't stack — refreshes duration. Doesn't trigger off most deployables (Sym turrets), does trigger off B.O.B. and Ball's Minefield. |
| **Rocket Flail** | **45 dmg** · 1 swing / **0.6s** (75 DPS) · range **6 m** · hitbox active 0.24s · no headshots | **Pierces barriers** — you can proc Inspire through Reinhardt's shield and Sigma's barrier. Ignores Defense Matrix / Kinetic Grasp. Blocked but *not reflected* by Deflect. At 5–6 m the arc covers 3 m toward the swing side, 2 m on the other — flick your camera mid-swing to catch two bodies. She has no quick melee. |
| **Repair Pack** | **25 instant + 100 over 2s = 125** · **3 charges**, **5s** per charge · 0.5s between casts · range **25 m** · projectile **45 m/s** | Targeted at an ally; the cast is not blocked by barriers or bodies, and it is a **strong projectile** (cannot be Negated/eaten by DM). It still has **travel time**, so it is wastable: an ally who dies, gets pulled by Lifeweaver, teleports, or leaves range mid-flight eats your charge for nothing. Stacking multiple packs on one target **extends the duration by 2s each** rather than multiplying the rate. |
| **Whip Shot** | **70 dmg** · CD **4s** · range **20 m** · projectile **80 m/s** · cast 0.19 + 0.18s (<6 m) / 0.19 + **0.3s** (≥6 m) · **−50% move speed** during cast · knockback 25.18 m/s ≈ **8 m** on flat ground | "Extended melee": **blocked by barriers** (unlike the flail) and by Ignore-Melee effects, blocked-not-reflected by Deflect, ignores DM. Zero projectile radius — it is a true hitscan-feeling line you must actually aim. The long-range recovery is the single most dangerous animation in her kit; it cannot be cancelled with shield. |
| **Barrier Shield** | **300 HP** · **5s** CD only when destroyed · regen **85/s** after 2s retracted · no cast time · **−30% move speed** | Pierced by melee (Reinhardt's hammer, another Brig's flail, Doomfist punch). Blocks Javelin Spin damage but not its knockback. Holding it puts you in **third person** — a legitimate scouting tool around corners. Channel: broken by Displace/EMP hack/Sleep/Stun. |
| **Shield Bash** | **70 dmg** · CD **5s** · dash **8.5 m** · hitbox 1.4 m radius, 60° cone · cast 0.02 + **0.43s** · +400% move speed · knockback 6 m/s | Requires the barrier deployed. **Pierces barriers**, ignores DM *and* ignores Deflect/Javelin Spin — you can bash a deflecting Genji. Tagged **Movement**, so it feeds the Survivor passive and is **silenced by Hinder**, cancelled by Displace/EMP hack/Sleep/Stun. Colliding head-on with Rocket Punch, Rein Charge, a charging B.O.B., or another Bash **knocks down both** for 1.7s. |
| **Rally** (ult) | Cost **2700** · **100 armor** self (instant, healable, doesn't regen) · allies **15 overhealth / 0.5s up to 100** (30/s) · radius **8 m** · cast 0 + 0.7s · Rally lasts **10s**, overhealth lasts **30s** · **+15%** self move speed | Instantly **resets Shield Bash and restores the barrier even if it was broken**, and enlarges it (infobox: 750 HP; the details section on the same page says 700 — treat as ~700–750 and flag). During Rally, Bash hits **multiple** enemies and **stuns 0.75s**. Activating it interrupts whatever you were doing — it is a genuine panic button. Overhealth can't be healed, decays fast at 30s, and gives attackers **50% less ult charge**. |

### Perks

**Minor — Morale Boost** (Inspire lasts 3s longer off Whip Shot: 4 → 7s) vs. **Combat Medic** (each *enemy hero* hit by Rocket Flail refunds **0.75s** of Repair Pack cooldown; Whip Shot hits don't count; deployables don't count except B.O.B.).

Pick rates (owperks.com, from 19 Mar 2026): **Morale Boost 79% / Combat Medic 21%.** The community is right by default. Morale Boost turns a 4s-cooldown ability into 100% Inspire uptime from range: whip off cooldown and the aura literally never drops, even when you are not allowed near the fight. Combat Medic is the specialist pick and it is genuinely strong in true brawl: 0.75s refund per enemy per swing, at 0.6s per swing, means flailing a single tank body gives 1.25s of extra cooldown per second of swinging, pushing effective Repair Pack cooldown from 5s to roughly **2.2s**; hit two bodies and the three-charge bank refills quickly through a brawl. **Rule:** Morale Boost against dive, against poke, on any map where you'll be separated from bodies. Combat Medic only when the enemy comp guarantees you a large, permanent body in flail range (Mauga, Rein, Orisa, Ram brawl mirrors) *and* your co-support can't burst-heal.

**Major — Inspiring Strike** (Bash grants +30% move speed for 2s; Inspire's healing from Bash becomes **instant, 60 to everyone in radius**; bash no longer refreshes an active Inspire's duration) vs. **Whiplash** (wall-slam on Whip Shot knockback: **70 → 130** damage).

Pick rates: **Inspiring Strike 87% / Whiplash 13%**. Inspiring Strike is a survivability perk disguised as a healing perk — the speed boost after bashing is what actually converts your escape from "hopeful" to "clean," and the instant 60 is real burst in a kit that otherwise has none in the aura. Take Whiplash only on maps with tight geometry where knockback reliably finds a wall (Eichenwalde streets, King's Row, Nepal Village, Junkertown lanes) *and* when you are hunting a 225 HP flanker: Whiplash + Bash = 200, plus one flail = 245, i.e. a three-hit kill on 225 HP squishies. Note the trap in Inspiring Strike's fine print: with it selected, a Bash **won't refresh** an Inspire you already have running, so lead with Whip Shot and use Bash for the burst/escape, not as a duration top-up.

### Healing & damage math

Per Inspire proc each ally in LOS gets **57** (12 + 45). Under the global anti-heal passive that becomes **39.9** on a non-tank, **48.5** on a tank. With Morale Boost and a whip every 4 seconds, uptime is continuous: **11.25 HP/s + 3 HP/s** from the recurring instant ≈ **14.25 HP/s per ally**, or ~57 HP/s across a grouped four-body team — team-wide throughput comparable to a main healer, *conditional on line of sight at the moment of the proc*.

Repair Pack sustained throughput is 3 charges / 5s = **75 HP/s** of single-target healing on paper, and burst is what matters: dumping all three packs on one ally is 75 instant + 300 over ~6s = **375 healing** (262.5 after anti-heal). That is what "unkillable backline" means mechanically — a Zenyatta with two packs on him survives a full Tracer clip's worth of pressure.

Topping up a tank: a full-health-bar Reinhardt (700 in role queue) missing half needs ~350. Three packs (318 after the tank's −15%) plus one Inspire proc (48) covers it in about six seconds — and generates **40% less ult charge and perk progress** than the same healing on a DPS. Combined with the fact that most of her damage also lands on tank bodies (also taxed), Brigitte is one of the slowest ult-chargers in the role. At her average combined output (~3,964 damage + 6,968 healing per 10 min) the 2,700 cost lands near **2.5–3 minutes per Rally** before tank taxes; assume worse.

**Damage breakpoints** (no headshots at all, so these are exact):
- Bash 70 + Flail 45 + Whip 70 = **185** → kills a 175 HP Tracer outright.
- Flail 45 ×2 + Bash 70 + Whip 70 = **230** → kills 225 HP (Sombra, Widow, Sojourn, Pharah, Lúcio, Mercy, Moira, Kiriko, Jetpack Cat, Wuyang). Roughly 1.8s of committed animation.
- 250 HP targets (Ana, Bap, Ashe, Cassidy, Genji, Soldier, Mizuki, Illari, Zen, Doctrine) need three flails: 135 + 70 + 70 = **275**.
- With Whiplash into a wall: Whip 130 + Bash 70 + one flail 45 = **245**.

Sequencing matters more than the totals. Whip Shot's long-range recovery is the vulnerable frame, so **open with Flail, then Bash and Whip as the finisher** — the Bash-to-Whip cancel makes that close-range sequence fast. Skip the Whip entirely if it won't kill, because otherwise you boop your target to safety and lose the pick. Her armor is the reason these duels go her way: 75 armor subtracts 7 per damage instance and halves any instance under 14, which is why Tracer's pistols and Sombra's SMG chew through her far slower than their DPS suggests, and why Winston's beam (−30% into armor) loses to a flail trade.

### Macro playstyle

Your position is defined by four constraints simultaneously: **a corner or cover at your back; line of sight to your team at proc time; enough distance from flank entrances to land a Whip Shot before a diver is on top of you; and two rotation options, one forward to your DPS's angle and one back to safety.** If a spot fails any one of these, it is the wrong spot.

The single biggest macro mistake is gluing yourself to your co-support in the backline. You cannot proc Inspire from there, which means your team gets no AoE healing at all, which means you are a 250 HP body doing nothing. The correction is not "walk up alone" — it's **walk up together**. Rotate as a pair with your Zen/Ana, and call the rotation out loud, because if your dive tank isn't ready you've turned the fight into a 3v5.

**Coach Awkward's "bodyguard for whoever needs it" framing.** The common misread of Brigitte is that she bodyguards the backline support exclusively. Awkward's coaching line, repeated across a full rank-to-GM VOD: **"you're supposed to be a bodyguard for literally anyone at any given moment — sometimes your DPS, sometimes your tank, sometimes your support"** — read the fight and go to whoever is losing their duel or taking unanswered pressure, not to a fixed position near one teammate. On defense specifically, his second recurring line is **"time is on your side"**: you don't have to walk into the enemy or force anything, you can hold position, trigger Inspire on whatever's in range, and let the attacker's clock run out.

**Defense doubles as a farm.** Sitting on a defended angle and swinging into anything reachable — even when nothing productive happens — is still building Rally charge and forcing the enemy to burn cooldowns probing you. Awkward calls this out explicitly as good habit even on fights you're not trying to win outright: the chip damage and forced defensive cooldowns matter more than the individual swing landing.

Walk-up triggers are concrete: your tank is applying pressure and nobody's crosshair is on you; the enemy's key engage cooldown is spent (Mauga stomp, Winston jump, Rein charge, Zarya bubble); you have a numbers advantage from a pick; or your tank just committed an ult you can follow. The top-500 version of this is **aggro juggling** — pushing aggressively for short windows specifically to pull attention off your tank, then bashing back out the moment the tank's defensive resource (bubble, shield) is about to break. When you do walk, **swing wide around corners** rather than hugging them: distance is what buys you the reaction time to dodge a one-shot engage.

Playing won vs. lost fights: won fights, push and hold the space you took — Brigitte controls ground simply by existing on it, because you don't need to win a 1v1 to deny an angle, you only need to be able to boop someone off it. Lost fights, bash out early and leave; she has no disengage beyond one 5-second cooldown, and a staggered Brigitte is a fight her team starts down both healing *and* the anti-dive that made the comp work.

### Micro playstyle

Target priority under pressure is: (1) whoever is actively killing your co-support, (2) the enemy tank's hitbox if nothing else is reachable — a tank is a 100%-reliable Inspire generator, (3) squishies on your angle. Whip Shot priority inverts the usual logic: 70 damage into a 175 HP Tracer forces a recall; 70 into a 700 HP tank is a rounding error. Whip the low-HP diver, flail the tank.

Cooldown sequencing, with real timings: **Whip Shot is your metronome** — fire it every 4s regardless of whether you have a good target, because that's Inspire uptime, and with Morale Boost the aura never lapses. **Shield Bash is your escape card and should be spent as a finisher or an exit, not an opener** — the number of Brigitte deaths caused by bashing in and then having nothing to leave with is the hero's defining failure mode. Weave shield between flail swings so your armor and Inspire can heal the chip you take, but *save* the barrier wholesale for burst cooldowns (Helix, Accretion, hook, Deadeye, Earthshatter) rather than bleeding it to chip damage: a pushed-up Brigitte with a broken shield has no bash and is simply dead.

Movement tech worth drilling: bash-into-cover then immediate regen (Survivor passive) rather than bash-then-fight; using Bash to displace yourself out of Blizzard, Gravitic Flux, or a Dragonstrike line; countering Rocket Punch and Rein Charge with a head-on bash to knock both parties down and save a pinned ally; and flick-swinging mid-flail-animation to catch a second body for a Combat Medic double refund. You can cancel the long tail of a flail swing into Whip Shot to raise effective DPS.

**Greed discipline.** Awkward's VOD-reviewed failure pattern is not passivity, it's the opposite: after securing a pick with team advantage, extending one more step to force a second kill when nobody is left to punish you for it *this* second — except the enemy's next respawn or cooldown return does punish it. His stated rule after several self-identified overextensions in one match: **"you don't always have to be greedy — get the pick, then get out and wait for the next fight, because you already banked your advantage."** The same VOD shows the correct version of aggression: rallying and bashing in specifically when the enemy is already down a player or already disengaging, not when the fight is merely even.

### What to DO

- Whip Shot on cooldown, forever. It is Inspire uptime, 70 damage, an 8 m boop, and a 4-second cooldown all at once.
- Pack your mobile DPS *as they engage*, not after they're hurt. A pack on an Echo diving or a Tracer blinking in is worth three times the same healing dripped onto a full tank.
- Always keep one pack in reserve for peel. The pack you spend topping off a healthy ally is the pack your Ana dies without.
- Boop the engage, not the body: Winston mid-leap, Ball at the apex of Piledriver, Doomfist's slam, Genji post-dash, Junker Queen after Commanding Shout, Hog immediately after a hook lands (it shortens the shot and can save the hooked ally).
- Flail through enemy barriers to keep Inspire alive when you can't reach anyone else.
- Use the third-person shield view to scout a corner and ping before your team walks into it.
- Communicate rotations. "Rotating" from Brigitte is a real callout that keeps a dive from starting without its peel.

### What to AVOID

- **"Always heal the tank."** Pocketing a tank with packs is the single slowest way to charge Rally (−40%), is usually unnecessary, and deletes the peel you owe your co-support. Her healing profile is designed to heal the team passively via Inspire while her *cooldowns* go to squishies.
- **"Never damage as support."** Backwards on this hero. Damage *is* her healing. Emongg's recurring coaching line is exact: if you don't proc Inspire, you have no AoE healing, so players who "focus on healing" by spamming packs end up healing less than players who hit things.
- Spamming packs on autopilot the instant a health bar dips. Three charges is not many.
- Bashing in as an opener and dying with no escape.
- Whip-shotting a target who will survive it — you've just donated them a free escape.
- Letting the barrier break. Shield uptime is bash uptime.
- Sitting in the backline "protecting" a co-support who is behind cover anyway. You're a 250 HP body with no ranged output; from there you are not a support at all.
- Holding Rally for a perfect counter-ult. It is not Transcendence. One cancelled ultimate or one extra kill is already worth its cost, and you will charge another.
- Treating "not dying" as the goal. Awkward's counterpoint from coaching VODs: a Brigitte who never dies is usually a Brigitte who never contributed, because contesting space and forcing enemy cooldowns *will* cost you deaths sometimes. The actual target is dying less *while playing forward*, not dying less by playing safe.

### Matchups

**Who deletes you.** By Counterwatch counter rating: **Ramattra (+9.6), Pharah (+9.1), Junkrat (+7.2), D.Mon (+6.6), Freja (+5.6), Reinhardt (+5.2), Winston (+4.7)**. The pattern is heroes who ignore the terms of her engagement: Pharah is vertically untouchable and your only answer is Whip Shot to deny a hover approach — otherwise disengage and let your hitscan handle it; Junkrat's arcing spam eats a 300 HP barrier and your slow hitbox from behind cover; Ramattra's Nemesis punches out-range your flail and out-trade your armor; Reinhardt's hammer pierces your barrier and three-shots you, so trade flail-and-bash-out rather than standing in it. Winston (+4.7) is contested: Tesla beams through your shield and he wins until mid rank, but a whip on him mid-air flips it (Awkward, jeffyja). **Against dive specifically** she is the best-equipped support in the game, which is the paradox behind her counter list: whip the leap/jump *before* contact, keep the barrier up to eat the burst, bash out toward your team (not away from it) and let the Survivor passive start regen instantly, and keep one pack for yourself-adjacent allies. Sombra (+10.0 in your favor) and D.Va (+13.0) lose to you outright — your armor blunts their per-bullet damage and your bash ignores Defense Matrix.

**Enemy supports you out-value.** Baptiste most clearly: he is immobile and reliant on positioning, Whip Shot takes about half his lamp's health, and he cannot punish you back up close. Ana and Zenyatta are contested: Brig mains rate them their worst support matchups (sleep and anti-heal, Discord out-ranging you) and Awkward lists both as good into Brig, although counterwatch favours you (Zen -2.7, Ana -1.5). Both flip when you flash Barrier Shield into the dart or nade, or wait out Discord and break line of sight, then close. You out-sustain Moira in an extended 1v1 if you land flails (armor plus Inspire plus packs beats her drain). Mizuki is an alternative pick rather than a counter (Kajor; counterwatch +0.1), but you lose the value fight against him, since he covers the anti-dive niche with a chain that actually kills the diver and contributes poke damage you can't match — the reason competitive Brigitte play has thinned in 2026 (community consensus on r/Competitiveoverwatch, "Brigitte's death in 2026"), though the counter-argument in that same thread is sound: Mizuki's chain is a single 12s cooldown, so against a genuine multi-threat hyperdive (Winston + Genji + Tracer) Brigitte's repeatable deterrence is still better.

**Tanks who threaten you.** Mauga (contested, since counterwatch has him -4.8 into you and Rally flips it by letting a bash stun him out of Cage Fight; outside Rally his stomp can effectively one-shot you — keep distance and swing wide around corners), Reinhardt, Ramattra, Orisa (Fortify makes her immune to bash while her gun shreds you, per the wiki; KarQ calls it skill dependent and counterwatch rates her -4.3, so it flips once Fortify is spent and you close), Zarya (contested: HolyShiftKid calls her one of your biggest counters because bubbles eat Whip Shot and bash, but counterwatch rates her -8.1; dive her once both bubbles are down). Sigma is the easiest tank to contest alone: his barrier only stops Whip Shot, Kinetic Grasp does nothing to any part of your kit, and his fire rate lets you weave shield between swings.

### Synergies

**Best co-supports.** Counterwatch duo data: **Juno (+1.2% above expected), Baptiste (+0.9%), Ana (+0.8%)**. The mechanical logic is complementarity, not overlap — you want a partner with range and burst who cannot peel for themselves. **Ana–Brigitte** is the canonical pairing: she provides the range and anti-heal you lack, you provide the bodyguard she cannot be, and her Biotic Grenade amplifies Inspire's aura on everyone it touches. **Brig–Zenyatta** is the highest-ceiling, highest-variance version of the same idea, and it forces a positioning compromise — play close enough that your Zen can still be an active member of the fight, because a Zen played far back is a Zen you can never actually peel for. **Juno–Brig** works because Juno's mobility means she doesn't need constant babysitting, freeing you to hold an angle. **Brig–Moira** is the most self-sufficient anti-dive backline in the game. **Anti-synergies:** Brig–Mercy (two heroes with no utility, no anti-heal, no range control — you lose the fight in neutral), Brig–Lúcio (both auras, neither with meaningful burst or range; workable only in dedicated short-range brawl), and any pairing where you and your partner are both melee-locked.

**Tanks.** **Junker Queen (+1.5%)**, **Winston (+1.1%)**, **Mauga (+1.0%)**. Rally's overhealth scales with a big body next to you, and brawl tanks want exactly the grouped, close formation Inspire rewards. Zarya is an excellent partner in practice: bubble gives you permission to front-line for short windows and bait an engage, and Grav gives you a free aggressive window — engage about half a second *after* your tank so the enemy's eyes are still on them.

**Ult combos.** Rally into any committed melee ult (Reinhardt, Ramattra, Junker Queen) is just a 100-overhealth shield wall on the whole team. Rally into a Zarya Grav is a bash-stun onto multiple grouped bodies. The defensive combo is the more common one: Rally as a **counter-ult** to Death Blossom, Dragonblade, or Primal Rage, using the refreshed Bash's 0.75s multi-target stun to cancel a channel outright.

### Maps

Best by win rate (Counterwatch, all ranks, 2 Oct 2026): **Eichenwalde 54.2%, Nepal 53.4%, Lijiang Tower 53.4%, Route 66 53.0%, Samoa 52.7%.** Worst: **Circuit Royal 48.8%, Esperança 49.4%, King's Row 50.4%.** By mode: **Control 52.7%, Flashpoint 52.6%, Hybrid 52.0%, Escort 51.9%, Push 51.3%.**

The geometry explains all of it. Eichenwalde and Nepal are short-sightline, corner-dense, wall-adjacent maps — every fight happens inside 20 m so Inspire covers the whole team, you always have a corner to bash into, and Whiplash has walls to slam people against. Circuit Royal is the opposite in every respect: long open sightlines where a Widow or Ashe deletes you during a Whip Shot's −50% slow, and cover so sparse that your two rotation options don't exist. Blizzard World and Esperança punish you with long, exposed approach lanes into defended high ground.

Concrete spots: **Rialto first-point defense high ground** — hold it with a DPS; anything squishy that contests it eats bash-flail-whip. **Dorado first-point attack** — control the shop; **Dorado third** — push high ground with a DPS rather than trailing the tank. **Junkertown third** — Rally is the tool that either takes or holds that high ground. **Numbani / Dorado defense high ground** — do not jump down into the brawl just because Brigitte is a brawl hero; on defense the fight comes to you, and sitting on high ground both denies it to the enemy and keeps your co-support alive indefinitely. On Control, the short rotation distances and constant point proximity are why she posts her best mode number; on Push she's weakest because the fight stretches along a long lane and Inspire radius does not.

### Tricks & tech

- **The Inspire pulse is a location snapshot.** Damage an enemy from a forward position and the pulse fires *where you were*, so you can whip from an aggressive spot, immediately bash back, and your team still gets the HoT centred on the forward point.
- **Flail pierces barriers; Whip Shot does not.** Against a shielded Rein, your flail still procs Inspire through the shield — your whip won't.
- **Bash ignores Deflect and Defense Matrix.** A deflecting Genji is a free 70 damage and an Inspire proc.
- **Counter-bash.** Head-on Bash into Rocket Punch, Rein Charge, or a charging B.O.B. knocks down both for 1.7s — the cleanest way to save a pinned teammate, and it takes B.O.B. off the point.
- **Third-person scouting.** Holding the barrier around a corner shows you the enemy setup before you commit; ping from there.
- **Rally as a barrier reset.** It restores and enlarges a *destroyed* shield and refreshes Bash — if your shield just broke while you're pushed up, Rally is a survival cooldown, not just an ult.
- **Whip cancel.** Cancel the flail's long recovery into Whip Shot for higher burst.
- **Don't whip your own escape route.** Sometimes the correct Whip Shot is the one you don't take, because booping the target away ruins your team's kill.
- **Audio cues** are the whole peel game: Winston's jump, Ball's grapple wind-up, Doomfist's slam, Genji's "Ryūjin no ken wo kurae," Reaper's Death Blossom — each is a Whip Shot or a Rally cue, and Rally's 0.7s cast means you need to press it on the audio, not on the visual.
- Sombra's EMP disables your abilities for 3s but **Inspire still works**, so keep swinging.

### Ult usage

Rally costs 2,700 and you charge it slowly — the 40% reduction on healing and damage against tanks is punishing for a hero whose flail lives in tank hitboxes. That argues for *using* it, not hoarding it. The overhealth builds at 30/s and caps at 100 per ally, so popping it out of combat to "pre-shield" the team wastes roughly two thirds of its potential: it wants to run *during* the fight, replenishing overhealth as it's consumed. Thirty seconds of overhealth persistence means it survives your own death and the ally leaving the radius, so a Rally spent just before a push carries into the fight.

Use it to: take or hold a specific piece of space; absorb a dive; interrupt Death Blossom with the 0.75s multi-target Bash stun; disrupt Dragonblade or Primal Rage; or simply buy yourself a fresh shield and bash when you are caught. Hold it only when the enemy has an ult that invalidates it — Mei's Blizzard is the clean counter (it freezes you despite the armor), and heavy sustained AoE burns 100 overhealth faster than you regenerate it. It loses value when the fight is already over, when your team is scattered outside the 8 m radius, and when the enemy has the burst damage to chew straight through 100 non-healable HP.

### Learning path

**Drill first, in order:** (1) Whip Shot accuracy at 15–20 m on moving targets — this is the only aim in the kit and it gates Inspire uptime; (2) the hit-and-run loop: walk up behind your tank's pressure, land one flail or whip, bash out to cover before anyone reacts; (3) pack discipline — force yourself to always hold one charge.

**Three measurable benchmarks:**
1. **Inspire uptime above 70%** over a full game with Morale Boost (the in-game Inspire UI element under your crosshair is the counter — turn it on in Hero Options).
2. **Deaths per 10 minutes under 7.0.** Her role average is 7.7, the highest of any support; beating it means your bash is an escape, not an opener.
3. **At least two packs per fight landed on a non-tank ally within 2 seconds of them dropping below 50%,** with one charge still held at the fight's end.

**The common plateau** is the "circling" Brigitte — constantly moving, never settling, procking Inspire rarely, spamming packs at whoever's health bar moves. The fix is counter-intuitive: pick a position that satisfies all four positioning constraints and *stay in it*, letting the fight come to you, moving only on a trigger. The second plateau, one rank higher, is the opposite error: correctly walking up, but walking up alone.

### Sources

- Overwatch Wiki — Brigitte: https://overwatch.fandom.com/wiki/Brigitte (ability numbers, perk text, keyword rules, balance change log through 14 Jul 2026)
- Overwatch Wiki — Hit points: https://overwatch.fandom.com/wiki/Hit_points (175 HP + 75 armor = 250; armor damage-reduction rules; barrier HP table)
- Overwatch Wiki — Sub-Roles: https://overwatch.fandom.com/wiki/Sub-Roles (Survivor passive, Survivor hero list and the 6-vs-5 count discrepancy)
- Counterwatch — Brigitte hero page: https://www.counterwatch.gg/stats/overwatch/heroes/brigitte (51.9% WR, 63,767 matches, per-10-min stats, rank splits, map and mode win rates; updated 20 Sep 2026)
- Counterwatch — Support tier list: https://www.counterwatch.gg/stats/overwatch/tier-list/support
- Counterwatch — Brigitte counters: https://www.counterwatch.gg/stats/overwatch/counters/brigitte
- Counterwatch — Best duos for Brigitte: https://www.counterwatch.gg/stats/overwatch/best-duos/brigitte
- owperks.com — Brigitte perk pick rates: https://owperks.com/en/supports/brigitte
- r/Competitiveoverwatch — "Brigitte's death in 2026": https://www.reddit.com/r/Competitiveoverwatch/comments/1uoz77y/brigittes_death_in_2026/ (Mizuki-vs-Brigitte anti-dive discussion, pro-play context)

**Video transcripts pulled:**
- "How to Play EVERY Hero in Overwatch 2 (ADVANCED Guide)" — Kajor (Brigitte section; walk-up triggers, Whip Shot IDK framing, four positioning guidelines, backline synergy breakdown)
- "How This Brig OTP BROKE The Meta" — Kajor (Mace OTP VOD review; aggro juggling, engage-vs-bait, bash-as-escape discipline, pack prioritisation)
- "How to ACTUALLY Play Brigitte | A Top500's COMPLETE Guide" — JeffyJA (perk reasoning, Morale Boost case, shield-as-rotation-tool, hit-and-run loop)
- "They Said This Brigitte Didn't Heal Enough... What Really Happened?" — Emongg (coaching VOD; pack-spam correction, Inspire uptime as the source of AoE healing, "settle" positioning)
- "The Only Brigitte Guide YOU NEED" — Awkward (full rank-to-GM coaching VOD; "bodyguard for whoever needs it" framing, "time is on your side" defensive patience, greed/overextension self-correction, defense-as-charge-farm) → `transcripts/brigitte-awkward-onlyguide.txt`
