## Anran

**Flanker · Dive/Brawl · 0–10 m effective band (hard-capped by her secondary) · 250 HP · A tier, 51.8% winrate over 129,078 tracked matches, 10% pickrate** (counterwatch.gg, 5V5, all ranks, 2 Oct 2026). Released 10 Feb 2026 in Season 1: Conquest as the 46th hero.

Her Counterwatch statline is the whole hero in four numbers: 16.3 kills/10min against a 16.3 damage-role average, 8.8 deaths against 7.8, 0.6 assists against 1.6, and 7,335 damage against 8,131. She kills at exactly the rate of an average DPS, dies noticeably more, and does substantially *less* damage doing it. That is not a flaw to fix — it is the shape of a hero whose damage is all delivered inside 10 metres onto one isolated target and whose escape button is a coin flip. Anran does not build a damage graph. She removes a person and leaves.

She leans Rush (80%) and Dive (80%) and scores 30% on Poke. Winrate holds flat across the ladder — 50.7% Bronze, 52.0% Gold, 51.2% Diamond, 50.8% Master — while pickrate falls from 11.1% to 6.1%. She is not a rank-gated hero; she is a hero whose ceiling is not much above her floor.

### Kit — exact numbers

| Ability | Damage | Crit | Cooldown / cost | Cast & duration | Ammo / reload | Speed & range | Rules that matter |
|---|---|---|---|---|---|---|---|
| **Ignition** (passive) | 10/s base, **20/s while Fan the Flames is refreshing it** | ✕ | — | 3 s burn | — | — | Fills a per-target meter; 100% = ignite. Meter decays to 0 after **4 s** without an igniting hit. Burning **ignores armor**, is **cleansable**. Hits deployables (turrets, Tree of Life), not barriers. |
| **Zhuque Fans** (M1) | 22/shot, **44/volley** (2 projectiles) | **✓ ×2** → 88/volley | — | 1.667 volleys/s (0.6 s) | 20 ammo, 2/volley, 1.5 s | 90 m/s, 0.225 m radius, **no falloff** | Keyword *Travel Time* → **can be negated**: Defense Matrix, Kinetic Grasp and Deflect all eat it, barriers block it. 25% ignition per hit (17% on tanks) — 4 hits / 2 volleys to ignite, 6 hits / 3 volleys on tanks. **Ignition gain scales with headshots**, so 2 headshots ignite instantly. 73.3 DPS firing, 83.3 while burning. |
| **Fan the Flames** (M2) | 6/pellet × 6 = **36**, **72 if target is burning** | ✕ (the ×2 is an *Ability Critical* on burning, not a headshot) | — | 1.667 shots/s | 10 ammo, 1/shot, 1.5 s | 90 m/s, 0.4 m radius, **hard 10 m max range** | *Strong Projectile* + *Beam✱*: **cannot be negated** — goes through Defense Matrix, Kinetic Grasp, Deflect and Javelin Spin. **Pierces heroes, not barriers.** 30% reduced vs armor. Amplifies burn 10→20/s for 2 s, refreshed on every hit. 25% ignition per successful shot (17% on tanks). **60 DPS cold, 140 DPS on a burning target.** Uniquely for a beam, **it can be amplified by Amplification Matrix**. |
| **Inferno Rush** (Shift) | 30 impact | ✕ | **8 s, 2 charges** (starts counting on activation) | 0.3 s cast + 0.1 s recovery, 1.3 s duration | — | 18 m/s burst, +110% move speed (partial cap +75%) | 50% ignition (33% tanks). *Evasive* — passes through enemies. *Movement* — **ends instantly on Displace, EMP hack, Hinder, Sleep or Stun**. Auto-climbs small ledges, +20% jump height. Locks you out of strafing. **Cancellable with quick melee.** Knockback 8.5 m/s. |
| **Dancing Blaze** (E) | 50 | ✕ | 8 s | 0.2 s cast + 0.1 s recovery, **0.8 s + 0.16 s per extra target** | — | 8 m radius, **2.25 m of movement** | 50% ignition (33% tanks). **Invulnerable + Phased** — all damage passes through, strips sticky abilities. Heals **50 on first target, 25 on each subsequent**, and this healing is **not reduced by the global −30% anti-heal**. Tagged *Melee*: **pierces barriers and Negate Projectile, but is fully blocked by Ignore Melee** (Genji Deflect, Orisa Javelin Spin, Vendetta's block). No longer cleanses — that was removed. |
| **Vermillion Ascent** (Q, **2000**) | **165 → 90** by radius | ✕ | 2000 charge | ~1.2 s cast, 3 s targeting window | Reloads you | 40 m max range; 2.5 → 10 m blast; 40 m/s charge | **100% ignition on everyone hit.** *Barrier Piercing* — pierces barriers **and heroes**. Knocks targets *toward* impact (6.1–10.8 m/s). Auto-snaps the landing zone under a targeted player. Out of range = travels max distance and detonates. Any hinder/stun/phase during the ascent wastes it. |
| **Vermillion Revival** (Q **while dead**, 2000) | **55 → 30** AoE + 10 DoT | ✕ | Same 2000 charge | **2.5 s** (was 3 s before 8 Sep 2026); 2.3 s explosion, 0.7 s animation | Reloads you | 2.5 → 7 m | Castable up to **5 s after death**. 100% ignition. *Armor Piercing* — treats armor as health — but **does not pierce barriers**. Invulnerable/Phased during the channel. 0.048 s before you can shoot. **Cooldowns do not refresh.** Can be Nano'd, Mercy-beamed, Harmony-orbed, Tidal Blasted, and benefits from Sound Barrier mid-revive. **Mercy's Resurrect and Vermillion Revival are mutually exclusive — whoever pressed first wins.** |

The single most misunderstood point: **these are not two ultimates you choose between at 2000.** It is one charge with two forms, and the form is decided by whether you are alive or dead when you press Q. Die with ult up and a flame appears over your corpse — **visible to both teams** — announcing the window. Every decision below flows from that.

The 8 Sep 2026 patch removed the enemy-visible clones from Dancing Blaze. Blizzard framed it as clarity; read it as a nerf. Those clones were the reason your 0.8 s of invulnerability also hid *where you came out*. Combined with the fact that Dancing Blaze returns you to almost exactly where you started — Kajor's comparison to Tracer's Recall is the right one — your exit is now a pre-aimable point in space. Play it as a damage-dodge, not a disappearing act.

### Perks

**Minor — Smoulder (67% pick):** burn duration 3 → 4.5 s. It explicitly **does not extend the critical burn from Fan the Flames**, so the extra 1.5 s ticks at the base 10/s. That is **15 damage**. Sixty-seven percent of the playerbase is paying a perk slot for 15 damage.

**Minor — Heat Shield (33%):** +50 overhealth on ult activation, +50 per enemy ignited by it, decaying 4 s after you become actionable. Works with **both** ult forms. On Ascent into a three-stack that is +200 overhealth arriving exactly when four people turn on you; on Revival it is the difference between resurrecting into a trade and resurrecting into a free kill for them.

**Decision rule:** take Heat Shield. The only case for Smoulder is the tank-pressure game — tanks need 6 hits to ignite and the longer tail is what forces the reposition — and even then the swing is smaller than 200 overhealth on the one play per fight that decides it. EU rank-1 Faxell runs Heat Shield. Take Smoulder only on maps where you genuinely cannot reach the backline and your job is chip pressure on the tank (Numbani, Circuit Royal).

**Major — Short Fuse (40%):** each enemy impacted by Inferno Rush cuts 1.5 s off its cooldown; all five = 7.5 s, leaving a **1 second** cooldown. Whether re-tagging the *same* target inside one rush double-triggers it is *unverified* — the ignition re-tag definitely works, the cooldown refund is unconfirmed.

**Major — Hungering Blaze (60%):** Dancing Blaze's subsequent strikes heal 50 instead of 25. Five targets = 50 + 4×50 = **250, a full heal from zero**, and none of it is cut by the anti-heal passive.

**Decision rule:** Hungering Blaze into brawl and grouped comps (Rein/JQ/Zarya mirrors, Flashpoint, enclosed Control points) where 3+ bodies inside 8 m is normal. Short Fuse into dive and spread comps where you will only ever clip one or two people with Blaze, and where a near-permanent Inferno Rush is a mobility engine rather than a damage one. The pros Kajor reviewed mostly took the Blaze perk; Faxell takes Short Fuse. Both are correct for their comp — the tell is how many enemies you can put inside an 8 m sphere.

### Damage breakpoints

Everything keys off the 140 DPS you get from Fan the Flames on a burning target versus 60 on a cold one. **Getting the ignite up is the entire game.**

**Ignition thresholds (non-tank):** 4 body shots · 2 headshots · Inferno Rush + Dancing Blaze · Inferno Rush tagging the same target twice in one rush (tag early, loop, re-tag at the end). **Tank:** 6 body shots (3 volleys), or Rush + Blaze (66%) + one primary volley.

**Fan the Flames itself grants 25% ignition.** You do not wait for the meter to fill. At 75% you start fanning and the third quarter triggers the ignite itself — you skip a full 0.6 s of primary fire on every engagement.

**The opener, 250 HP target:** Inferno Rush (30) → Dancing Blaze (50) → ignited at 80 damage in ~0.7 s of cast time. Three Fan volleys at 72 = 216, plus ~24 of 20/s burn across those 1.2 s. **Total ≈ 320 on a 250 pool; the kill lands on the third fan at roughly 2.0 s from contact.** Two fans leaves them at ~10–25 HP — that is the single most common way Anran players lose a won duel.

**On 175/200/225 pools:** Rush+Blaze (80) plus two fans (144) plus burn is ~236 and kills everything up to 225 on the second fan. A 175 dies to Rush+Blaze+two fans, like every pool up to 225.

**The counterintuitive one:** burning primary fire with headshots is 88/volley × 1.667 = 146.7 DPS **plus** 10/s burn ≈ **157 DPS — higher than Fan the Flames' 140.** Body-shot primary is 83 and loses badly. This is precisely why Kajor's footage shows a pro weaving primary shots between fans and why Ants tells you to "rotate the fan between headshots": if your aim is landing, primary out-damages your secondary even on a lit target, and it preserves the fan magazine so you never reload mid-kill. If your aim is not landing, hold M2 and never think about it again. Community technique is to hold both inputs to alternate with near-zero downtime; Kajor's practice-range test measured the mixed rotation about **0.5 s faster to a kill**. The exact interleave cadence is *unverified*.

**The global −30% anti-heal is your best stat and you never press a button for it.** Ignition is a continuous damage source, so it keeps the debuff applied for the full burn duration on a target you are no longer looking at, through walls, with no line of sight. Tagging a support and leaving costs their team 30% of every heal landing on that target for 3 seconds. This is why "burn and disengage" is not a consolation prize — it is a real teamfight contribution that the scoreboard will never show you, and it is the actual reason her assist number (0.6/10min) is so misleadingly low.

**Into tanks:** 44/volley body is 22.7 volleys per 1000 effective HP; a burning tank under sustained Fan the Flames dies at 140 DPS, i.e. **~7.1 s per 1000 HP** — and armor cuts Fan the Flames by 30% while the burn itself ignores armor entirely. Now apply the tank passive: **all of that damage gives you 40% less ult charge and perk progress.** Farming the tank is the slowest possible route to 2000. Burn them to force a reposition or to deny their healing, then leave.

### Macro playstyle

You are the team's second point of contact, not the first. Anran has **no poke** — Awkward is blunt about it after a full ranked session: "you will lose every poke battle." Her primary is a 90 m/s projectile with a 0.225 m radius and her real weapon stops at 10 metres. Standing on the team's sightline contributing 44s is worse than doing nothing, because you are also not in position.

**First-fight setup:** leave before contact. The flank has to be walked while the enemy is still looking at your team's approach, not after they have already engaged. Kajor's sharpest point about the pro footage is that the cycle everyone clips is trivial — the hard part was *arriving there unseen*. Your 6.0 m/s base speed (one of three heroes in the game with it, alongside Genji and Tracer) exists so that this walk costs you less tempo than it costs anyone else.

**The cycle, and it is not negotiable:** first Inferno Rush to engage and proc the burn → Dancing Blaze to cleave and heal → **second Inferno Rush to leave**. One full cycle on a squishy is worth roughly 25% ult charge. The failure mode that defines bad Anran play is spending *both* dashes on the entry to force the ignite, which leaves you standing in their backline with an 8 s cooldown and a Blaze that returns you to the same square metre. Kajor's footage catches a pro doing exactly this and then burning a self-res to undo it.

**Where you exit to matters as much as that you exit.** Dash out to an angle that is hard to reach, still contributes damage, and is visible to your supports. Dashing out into a corner your Kiriko cannot see is a delayed death.

**Team tempo is the masters-and-above skill.** Faxell's climb hinged on it: if you enter their backline while your tank is still 5 metres off the choke, you die and your team then fights 4v5 waiting on your respawn. Go when your tank goes. Below Diamond, invert this — play aggressively enough to find the mechanical limits of the kit, because your teammates will not follow a well-timed dive anyway and you learn more from overextending than from waiting.

**Target priority is disruption, not kill-ability.** Ants' formulation is the right one: go for whoever is easiest to *disrupt*. A support forced off their angle, a DPS who has to turn around, a tank who has to walk back for a health pack — all of these are worth more than a greedy 1v1 you win at 40 HP. Anran is, in ZBRA's words, a 1v1 demon: if you can force an isolated duel you are heavily favoured. If you cannot, force a reposition and take the free 30% anti-heal.

**Won fights:** push the advantage. **Lost fights:** you have the cleanest disengage in the role and no excuse for staggering. If you are going to die anyway and your ult is up, die *near their team* and hold Q.

**Respawn discipline:** the flame over your corpse is visible to the enemy. If you are not going to use Revival, you have still telegraphed to them that you might, which buys your team a couple of seconds of hesitation. If you *are* going to use it, do not announce it by hovering.

### Micro playstyle

**Aim:** two-projectile volleys at 90 m/s with a 0.225 m radius. Lead moderately; do not treat it as hitscan. Fan the Flames is a 0.4 m-radius projectile inside 10 m and does not need aim so much as it needs *range discipline* — the difference between 9.5 m and 10.5 m is 140 DPS and zero.

**Sequencing with timings:** Inferno Rush is 0.3 s cast + 0.1 s recovery (recovery was cut from 0.3 s on 16 Jun 2026); Dancing Blaze is 0.2 s + 0.1 s (also cut from 0.2 s). Those two reductions are why the Rush→Blaze chain now feels continuous. The full combo — Rush → Blaze → fan — costs about 0.7 s of animation for 80 damage and a guaranteed ignite. **Only run it when the target is isolated and you are certain you survive**, because it spends a dash and a Blaze simultaneously and leaves exactly one escape charge.

**Movement tech.** Inferno Rush gives an initial high-speed burst in your look direction for roughly half a second, then soft-locks you to horizontal travel. So: **activate it, cancel it immediately with quick melee, then fire the second charge** — two launches in quick succession reach ground you cannot otherwise touch (Faxell uses it for the King's Row high flank). Turn on **"Hold to use Inferno Rush"** in Options → Hero & HUD if the double-tap timing is awkward; it converts the cancel into a release.

**The re-tag.** Inferno Rush applies 50% ignition on impact. Tag a target at the start of the rush, curve around them, and clip them again before the 1.3 s expires: guaranteed ignition on any non-tank from one charge, for 60 damage, without spending Blaze.

**Animation cancel.** Cancelling the tail of a Fan the Flames volley with your second Inferno Rush is the standard exit — you sneak the last volley in and are already gone during what would have been recovery.

**Cover and reload discipline.** Both weapons reload in 1.5 s. Ten primary volleys or ten fans per magazine — and a mixed rotation stretches both. **Both ultimates fully reload you**, so a magazine is a resource you can spend to zero before pressing Q. Never reload standing in their line of sight; the Blaze invulnerability window is not a reload window, it is 0.8 s and you need it for the burst you are about to eat.

**Blaze as a dodge, with a timing.** 0.8 s of invulnerability, +0.16 s per extra target, castable in 0.2 s. It eats Ana's Sleep Dart, Roadhog's Hook, Ashe's Dynamite, D.Va's Self-Destruct, and Vendetta's heavy swing. It strips sticky abilities. It does **not** cleanse — that was removed — so it cannot save you from something already ticking. And because it is tagged *Melee*, **Genji's Deflect, Orisa's Javelin Spin and Vendetta's block null the damage entirely** while you stand there invulnerable doing nothing.

### What to DO

- Walk the flank before contact, not after. Set up, then wait for your team to engage.
- Ignite with the cheapest available threshold. Two headshots is cheaper than any ability.
- Start fanning at 75% ignition, not 100%.
- Weave primary between fans when your aim is landing; pure-fan when it isn't.
- Keep one Inferno Rush charge as an escape at all times. Treat this as a hard rule.
- Exit to an angle your supports can see and you can still shoot from.
- Burn the enemy tank on the way past — the anti-heal is free and the reposition is often better than a kill.
- Break line of sight to reset the 4 s ignition-meter clock in your favour before re-engaging.
- Use Ascent in enclosed geometry where the 2.5 m centre matters and the knockback pins people together.

### What to AVOID

- **Do not take Smoulder by default.** It is the 68% pick and it buys you 15 damage, because it does not extend the Fan the Flames critical burn.
- **Do not spend both dashes on entry.** The single most common death on this hero.
- **Do not treat Dancing Blaze as an escape.** It returns you to almost your starting position, and since 8 Sep 2026 the enemy no longer even has the clone clutter to lose you in. It is a damage-dodge with a heal attached.
- **Do not poke.** Time spent on your team's sightline is time not spent walking the angle.
- **Do not chase the ult with tank damage.** 40% less charge and 40% less perk progress.
- **Do not press Q at low HP when you could die and press it anyway.** Ascent from 70 HP into a live team is a donated ultimate; Revival from that same position is a trade.
- **Do not ult into an uncleared Suzu, Immortality Field, or Fade.** All three erase it.
- **Do not chain Rush+Blaze into a group.** It ignites everyone and leaves you with one charge among five people.

### Matchups

**DPS you beat.** **Genji is her single best matchup (−8.4 counter rating, i.e. strongly in Anran's favour)** and the mechanism is precise: Deflect eats her primary and *fully blocks* Dancing Blaze, but **Fan the Flames is a Strong Projectile and goes straight through Deflect**. Inside 10 m, Deflect is a dead button against 140 DPS. The same range-based logic favours her into **Soldier: 76 (−4.7)**, **Shion (−4.4)**, **Ashe (−4.2)**, **Hanzo (−4.0)**, **Widowmaker (−3.4)** and **Sierra (−3.4)** — every hero whose defensive answer is range, because she closes it at 6.0 m/s with two 18 m/s dashes.

**DPS you lose to.** **Cassidy** is the most-named DPS counter even though counterwatch has it neutral (+0.1): Awkward, The WatchOver, Faxell and KirbZM all name him, because Flashbang (12s, lasts 1.2s) saved for the Dancing Blaze exit stops her; he loses if he throws it first. **Junkrat (+7.0, stat-led)** — his damage is AoE and unaimed, so her evasion does nothing, and his mine and trap punish the fixed flank routes and the predictable Blaze exit point. **Venture (+6.7)** — Burrow's invulnerability resets her burst and Drill Dash out-trades at her range. **Pharah (+6.5)** — 90 m/s projectiles and a 10 m secondary cannot answer the skybox; **Echo** is the same problem only while she can stay airborne. **Mei (+3.2)** — Ice Wall severs the flank route and the escape lane, and Cryo-Freeze resets the trade she was losing.

**Tanks.** **Winston (+9.5) is counterwatch's top tank counter, but no named creator discusses it, so treat it as stat-led.** Tesla Cannon auto-locks, so her movement speed is worth nothing defensively; his barrier blocks *both* her primary and Fan the Flames; the barrier denies her the 10 m window entirely; tanks take 17% ignition per hit so she needs 6 to light him; and Primal Rage displaces her out of fan range. **Wrecking Ball (+9.4)** wins by never being inside 10 m and by generating adaptive overhealth faster than a 10/s burn removes it; Piledriver ends Inferno Rush outright (Stun cancels *Movement* abilities). **D.Mon (+8.9)** is a stat-led top counter; **Domina (+1.5)** is near-neutral. **Reinhardt (+7.3)** is the creator-backed tank read (Awkward on Anran leaves rather than take his 1v1): he blocks her entire loop with one barrier and hard-stops her dash with Shatter or Charge. **Hazard (+5.8)** and **Doomfist (+4.8)** convert her approach into a 1v1 she is not built to win. **Zarya (+1.6)** answers her through the bubble, which cleanses the burn if thrown after she has spent her dashes (The WatchOver). **Roadhog (+3.5)** is contested on Reddit (unkillable for her vs "she ignites and farms him"); he works only when Chain Hook is saved for the Dancing Blaze exit. **She is favoured into Sigma (−2.1), D.Va (−2.8) and Mauga (−3.7)** — D.Va because Defense Matrix eats her primary but is helpless against Fan the Flames, and Mauga because his own incendiary burn lights targets for her ×2 before she has fired a shot.

**Supports who ruin you.** **Moira (+8.3) is the hardest support matchup on the list.** Fade cleanses Ignition entirely, erasing the meter you spent two volleys building, and dodges Ascent cleanly. **Brigitte (+5.1)**: armor cuts Fan the Flames by 30%, Inspire out-heals a 10/s burn outright, and Shield Bash or Whip Shot end Inferno Rush mid-flight. **Jetpack Cat (+2.4)** is simply unreachable — ignore her, kill the grounded support. **Illari** and **Lúcio** blunt her by out-healing the burn (Pylon, Crossfade) and by knocking her out of Inferno Rush (Outburst, Soundwave). **Mizuki**'s Binding Chain hinders and grounds her mid-dash, and Kekkai Sanctuary eats her primary from outside — though Fan the Flames still works through it.

**Kiriko is contested; Baptiste is stat-favourable.** Counterwatch has both at −5.1 in Anran's favour, but Kiriko's Protection Suzu cleanses the burn and Vermillion Ascent blast if she holds it until you commit. Bait Suzu with a cheap ignite, then commit; Faxell still bans Kiriko first. Baptiste's Immortality Field negates the burst, but counters.md has no creator-backed verdict beyond Counterwatch's stat read, so force Lamp rather than call the matchup a nightmare.

**Her two easiest targets** are Zenyatta (immobile, wide hitbox, and your #3 duo at 55.3%) and Lifeweaver (largest support hitbox in the game — 100% ignition from mid-range in two volleys, and you can dash *up* onto his Petal Platform by looking skyward).

### Synergies

**Anything that applies burn is a force multiplier, because Fan the Flames crits on a burning target regardless of who lit it.** Torbjörn's Molten Core, Ashe's Dynamite, Illari's Outburst with the Sunburn perk, and Mauga all flip you from 60 DPS to 140 DPS instantly, with no build-up. **Torbjörn is her #1 duo at 57.3%** and this is exactly why. The caveat from the wiki: Fan the Flames *amplifies* ally-applied burn damage but **does not refresh its duration**.

**Baptiste's Amplification Matrix is the specialist pick.** Beams normally cannot be amplified — Fan the Flames is explicitly listed as the exception. A burning target under Amp Matrix is taking doubled 140 DPS. There is no better 2 s window in her kit.

**Ana's Nano Boost turns Vermillion Ascent into a genuine one-shot on squishies** (Awkward confirms it on camera, with no counterplay once it lands), and Nano can also be applied to Revival mid-channel. **Lúcio** closes the 10 m gap with Speed and his **Sound Barrier explicitly benefits Vermillion Revival during the channel**. **Zarya**'s bubble is the cleanest way to buy the 2 extra seconds she needs inside fan range.

**Tanks: D.Mon (56.7%) and Junker Queen (55.2%)** top the duo list — both brawl archetypes that create the clumped, enclosed fights where Dancing Blaze hits three bodies and Ascent's 2.5 m centre lands. **Symmetra (55.2%)** is the sleeper: her Teleporter gives repeatable flank access without spending a single Inferno Rush charge, which means you arrive at the angle with both escapes intact.

**Anti-synergies on your own team.** **Mercy is a hard mechanical conflict** — her Resurrect and your Vermillion Revival cannot both be used on your corpse; whichever fires first locks the other out, so a Mercy who doesn't know the interaction will waste her cooldown and delete your ultimate. Long-sightline poke comps (Widow/Hanzo/Ashe holding an angle) want map control Anran cannot use and cannot contest. Barrier tanks who plant at a choke leave you no route to the 10 m band. And a second Flanker with no frontline presence means your tank fights alone twice.

### Maps

**Best (Counterwatch winrates):** Colosseo 53.6%, Esperança 53.4%, Samoa 53.3%, Aatlis 52.9%, New Junk City 52.8%. **Worst:** Numbani 49.3%, Blizzard World 50.0%, Circuit Royal 50.2%.

**By mode:** Push 53.3% and Flashpoint 52.8% are her best; Control 51.5%, Escort 51.5%, Hybrid 51.4%. The pattern is exact — modes where the fight has no fixed defensive anchor reward the hero who arrives from an unexpected angle at 6.0 m/s.

**Esperança** and **Colosseo** are Push maps with heavy verticality and multi-level side buildings flanking a central lane; the Rush-cancel-Rush double launch puts you on roofs and balconies that overlook the robot, and Push's back-and-forth means your travel speed is a compounding advantage on every retake. **New Junk City** is her archetype map: enclosed interiors, catwalks and short sightlines mean nearly every fight happens inside 10 m and Dancing Blaze routinely clips three people — take Hungering Blaze here without thinking. Kajor notes pros played her with Zarya and Domina specifically on New Junk City for this reason. **Samoa**'s Control points have tight interiors and flanking stairwells on every stage. **Route 66** gives you the indoor diner and the underpass — two enclosed pockets adjacent to the payload where the enemy backline has nowhere to retreat that isn't also inside your fan range.

**Numbani** is her worst map and the reason is geometry, not matchup: the first-point approach and the long payload street are wide open with sightlines she cannot cross. **Circuit Royal** is the same problem harder — it is built for Widowmaker and Ashe angles, and Anran spends the fight walking. **Blizzard World**'s long first-point approach has the same issue before it opens up. On all three, consider Smoulder, play closer to your team, and accept that your job is tank pressure and burn chip rather than backline assassination. If you can swap, swap.

### Tricks & tech

- **Rush-cancel-Rush** for height: launch, quick-melee cancel during the vertical burst, immediately launch the second charge. Reaches ledges nothing else on the DPS roster can.
- **The single-rush double-tag**: clip a target at the start of Inferno Rush, loop, clip them again before 1.3 s expires = free ignition for 60 damage.
- **Fan-cancel exit**: cancel the recovery of your last Fan volley with Inferno Rush. Free damage, no exposure.
- **Start fanning at 75% ignition** — the fan's own 25% completes the meter.
- **Ascent snaps to a targeted player** and follows them for the whole 3 s targeting window; shoulder-swap for the camera angle.
- **Ascent pierces barriers and heroes** — Revival does not, but Revival treats armor as health.
- **Ascent as a chase tool**: after an enemy has burned their Teleport and Suzu, Ascent is an un-dodgeable 40 m closer.
- **Ascent as a map split**: committing it to one side forces their team to answer, so your team takes a 5v4 through the other entrance. Announce it.
- **Audio/visual cue you give away**: the flame over your corpse is visible to the enemy team. So is the Ascent telegraph. Plan around being seen.
- **Audio cue you should listen for**: every one of her abilities has a distinct musical sound signature, so good enemies track your cooldowns by ear. Vary your rhythm.
- **Cooldowns do not refresh on Revival.** If you intend to die with ult up, bank your dashes first — Kajor's footage shows a pro deliberately holding cooldowns before baiting his own death.
- **Any hinder, stun, EMP hack, sleep or displace ends Inferno Rush and wastes Ascent.** Bait those before committing either.

### Ult usage

**2000 charge, and the tank passive means damage into tanks pays 40% less toward it.** One full cycle on a squishy — Rush, Blaze, three fans — is worth roughly 25% charge, so **four clean backline cycles is an ultimate.** That is the fastest available route and it is not close. Farming the enemy tank for 7 seconds is not.

**Ascent or Revival?** Resolve it this way rather than hedging:

- **Enemy is already damaged, and Suzu/Lamp/Fade are spent → Ascent.** 165 at the centre, 100% ignition on everyone hit, knockback pulling them inward, a free reload, and +50/enemy overhealth if you took Heat Shield. Best in enclosed geometry where the 2.5 m core lands on more than one person.
- **Enemy is at full health with cooldowns up, and you are low → hold it, die, and press Q.** Vermillion Revival's 55–30 blast is a rounding error; you are not paying 2000 charge for damage. You are paying it for a body that reappears where they did not plan for one, at the moment their cooldowns are already spent on killing you.

**Revival is a bait, not a second life.** The play Kajor identifies in pro footage: position deep, deliberately draw two or three people, do damage, die, and revive *while your team pushes in* — the whole value is in the trade-up kills your team gets because the enemy spent the fight on you. Revival without a team following up is a donated ultimate and a second death. The 8 Sep cut from 3 s to 2.5 s shortens the window they have to walk away or pre-aim the corpse, which meaningfully improves the solo case, but it does not change the logic.

**How it loses value:** Suzu cleanses the ignite from either ult. Immortality Field blanks the whole blast. Fade dodges Ascent outright. Sojourn can hold her slide through it. Any hinder or stun during the 1.2 s ascent wastes the entire thing. And a Mercy on your team can lock you out of Revival by pressing Resurrect first.

**Baiting theirs:** against an enemy Anran, the flame over her corpse is your cue. Either clear the area for 5 seconds or stand ready to burst the 2.5 s channel's exit — she is invulnerable during the channel but has 0.048 s of helplessness after it and no refreshed cooldowns.

### Learning path

**Drill first, in this order:** (1) the ignite thresholds until you stop over-committing to reach 100% — 2 headshots, 4 body, Rush+Blaze, single-rush double-tag; (2) the Rush-cancel-Rush height gain on three maps until it is muscle memory; (3) the escape-charge rule, which is a discipline drill, not a mechanical one.

**Three measurable benchmarks:**
1. **Time-to-kill in the practice range**: a 250 HP bot from first contact to death in **under 2.2 s** using Rush → Blaze → three fans. If you're over 2.5 s you are waiting for the ignite meter instead of fanning at 75%.
2. **Deaths per 10 minutes under 8.8** while holding kills per 10 at or above **16.4**. Those are the community averages for this hero; beating the death rate at equal kill rate *is* the skill expression.
3. **Escape audit**: review ten of your own fights and count how many you ended with at least one Inferno Rush charge remaining. Target 9 of 10.

**The plateau** is the two-dash death spiral: you need the ignite, the ignite is not up, you spend the second charge to force it, you get the kill, and you die to the trade. It feels like a mechanical problem and is actually a sequencing problem — the answer is to ignite with your *weapons* on the approach and save both dashes for movement. The second plateau, which arrives around Diamond, is tempo: Faxell's specific climb lever was going in when his tank went in rather than when his cooldowns came up.

### Sources

- Overwatch Wiki — Anran: https://overwatch.fandom.com/wiki/Anran (abilities, exact damage/cooldown/cast/radius values, keywords, perks, full balance change log through 16 Jun 2026)
- Blizzard official patch notes: https://overwatch.blizzard.com/en-us/news/patch-notes/ (Overwatch Retail Patch Notes – September 8, 2026: Dancing Blaze enemy VFX reduction, Vermillion Revival cast 3 s → 2.5 s, with developer comments)
- Counterwatch — Anran hero page: https://www.counterwatch.gg/stats/overwatch/heroes/anran (51.9% WR, 126,608 matches, per-10 stats, rank curve, mode and map winrates, duos)
- Counterwatch — counters to Anran: https://www.counterwatch.gg/stats/overwatch/counters/anran (full counter-rating table, all roles)
- Counterwatch — hero tier list: https://www.counterwatch.gg/stats/overwatch/tier-list (A tier, 51.7%, 10% pickrate)
- OWPerks — Anran: https://owperks.com/en/damages/anran (Smoulder 68% / Heat Shield 32%; Short Fuse 38% / Hungering Blaze 62%)
- r/Anran_mains — "I made it to Masters playing only Anran": https://www.reddit.com/r/Anran_mains/comments/1udro11/ (hold-both-buttons alternating fire; the Smoulder = 15 damage argument)
- r/Competitiveoverwatch — Overwatch Retail Patch Notes, September 8, 2026: https://www.reddit.com/r/Competitiveoverwatch/comments/1waw3mw/

**YouTube transcripts pulled** (saved to `transcripts/`):
- **Kajor** — "How The PROS Are Playing Anran..." (@kajor1, 11 Feb 2026) — pro scrim/POV review: the dash-in/Blaze/dash-out cycle, the two-dash failure mode, Blaze returning to the same position, primary-fan weaving measured ~0.5 s faster, self-res as a bait, Ascent map-split usage
- **KarQ** — "Overwatch - EVERY ANRAN ABILITY | Full Breakdown Guide & Tips" (12 Feb 2026) — Rush cancel for height, the single-rush double-tag, Fan the Flames vs Defense Matrix/Kinetic Grasp, Dancing Blaze as a *Melee* tag blocked by Deflect/Javelin Spin, ally-burn synergy list
- **Awkward** — "A Complete Anran Guide" (6 Feb 2026, rank-1 player, 207k views) — no-poke thesis, fanning at 75% ignition, Blaze dodge list, the ult decision rule, Nano + Ascent one-shot
- **Ants** — "The BEST Anran Guide to Improve Your Rank | A Top 500's Guide" (23 Apr 2026) — ignite thresholds, rotating fan between headshots, "easiest to disrupt, not easiest to kill", burst-window discipline
- **Faxell** — "EU rank 1 guide to Anran" (21 Aug 2026) — Heat Shield + Short Fuse, vertical dash-cancel-dash flanks, cleanse-ability threat list, team-tempo rule, ban priority
- **ZBRA Too** — "71% Winrate Rank 1 Anran" (22 Jul 2026) — Kiriko lockout, the 1v1-demon framing, Blaze exit punishment, cooldowns not refreshing on revive
