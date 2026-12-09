## Echo

Recon sub-role, Dive/Poke archetype, effective band 8–18 m (beam caps at 16 m; Tri-Shot has no falloff but its 75 m/s projectile makes 25 m+ a lottery). Currently **C tier at 48.8% win rate across 54,310 tracked matches, "Very high" confidence** (counterwatch.gg hero page, updated Oct 2 2026). The rank curve is the tell: 47.1% in Bronze rising to 52.4% in Master, then 49.2% in GM+ (171 matches, low confidence). Her floor is buried and her ceiling is real, but a 225-HP body must use cover and Flight well.

Two numbers most guides still get wrong: Focusing Beam's bonus is **2.33× at exactly ≤50% of maximum HP**, and Duplicate's charge boost is **5.5×, not 4.5×** (the patch note was ambiguous; the effect is +450% on top of the base 100%).

### Kit — exact numbers

Base durability: **150 health + 75 shields = 225 total**. Shields regenerate independently of the global out-of-combat regen, which is why disengaging for 6 s refills a third of your pool for free.

| Component | Numbers | Mechanical rules |
|---|---|---|
| **Tri-Shot** (primary) | 17 per pellet × 3 = **51/volley**, headshot ×2 (34/pellet, **102/volley**), 2.97 volleys/s, 12 ammo (1 per volley), 1.5 s reload, **75 m/s** projectile, 0.175 m radius, **1.1° spread**, 151.79 DPS firing / 110.63 with reload | Standard projectile: blocked by barriers, eaten by Defense Matrix / Kinetic Grasp, reflected by Deflect and Javelin Spin. Takes damage boosts and Amp Matrix. Full magazine = 612 body / 1224 all-crit. **Three separate damage instances** — see the armor note below. |
| **Sticky Bombs** (E) | 6 bombs/volley, **5 direct + 25 explosion = 30 per bomb**, **180 max single-target**, 12.5 self-damage per explosion, **6 s CD**, cast 0.05 + 0.3 s, **1 s fuse**, 2 m explosion radius, **50 m/s** projectile, 0.27 m radius, no headshot | In flight they are destroyed by Defense Matrix, Kinetic Grasp, Javelin Spin, Doomfist's Power Matrix perk and Mizuki's Kekkai Sanctuary, and reflected by Deflect. **Once stuck, the bomb and its detonation are immune to all of that.** Phased (Wraith Form, Fade) strips stuck bombs; Suzu's invulnerability nullifies the damage without removing them. Amp Matrix only boosts them if the *projectile* passed through the window — splash crossing it later is not amplified. |
| **Flight** (Shift) | **6 s CD**, no cast time, 0.2 s min / 3 s max duration, **28 m/s burst decaying to 8 m/s over ~0.5 s**, −50% knockback received, manual cancel on the ability key | Reveals enemy health bars without damaging them. Stun / knockdown / mobility-lock suspend flight but do not end it; **only a hack from Sombra's EMP fully interrupts it**. Vertical and horizontal speed share a budget — perfectly diagonal input gives 5.66/5.66, adding strafe gives 4 vertical / 6.93 horizontal. Nov 11 2025 patch doubled air acceleration when changing direction. |
| **Glide** (passive, hold jump) | 4 m/s descent, **+50% horizontal speed** | Does **not** count against the global movement-speed buff cap. Glide's horizontal speed is 0.25 m/s *faster* than Flight's — gliding down a long line is quicker than flying it. |
| **Focusing Beam** (secondary) | **75 DPS above half HP, 175 DPS at ≤50% max HP (2.33×)**, **8 s CD**, cast 0.14 + 0.26 s, 0.24 s min / **2 s max** duration → **350 max damage per channel**, **16 m** range, 0.25 m radius, no crits | Beam keyword: **ignores Defense Matrix, Kinetic Grasp, Deflect and Javelin Spin**, but is blocked by barriers and takes **−30% damage against armor**. Channelled: no weapon or ability use during it, cancelled by stun/knockdown/EMP hack. **Flight and Glide can be used freely while beaming and vice versa**; Duplicate cancels it. If it's interrupted before the cast finishes, **the cooldown never starts**. Overhealth counts as current HP but not max HP — overhealth can push a target above the 50% line and kill your bonus. |
| **Duplicate** (Q) | **1850 charge**, cast 0.34 + 0.9 s, **15 s** duration, 40 m range, 1.3 s invulnerability on cast + 1 s on revert | Copies the target's full base HP **capped at 350 combined**. Blocked by barriers (needs clear LOS). Cannot target another Echo. Since 14 Apr 2026, **can target allies**. Target is locked out of hero swap for 20 s. **You gain no perks.** **5.5× ultimate charge from all sources** while duplicated. On revert you return to your pre-ult HP, or 50% of max (112) if it was lower. Falling off the map while duplicated is an instant elimination, not a revert. Phased during both transitions — immune to damage and most status effects (Sierra's Tracking Shot survives it). |

**Recon passive:** damaging an enemy below half health reveals them for **3.5 s, counted from your last damage instance** while they remain below half. This is not a side-effect — it's the same 50% threshold Focusing Beam uses. The moment your beam flips into bonus mode, the target is also wallhacked for your whole team, and every tick refreshes the 3.5 s timer. A beam that doesn't kill still hands your hitscan a free target through smoke, corners and Mei walls.

**The armor tax nobody accounts for.** Armor subtracts 7 *per damage instance* (capped at 50% of the instance) and reduces beam damage by a flat 30%. Tri-Shot fires three 17-damage instances, so each pellet loses 7: **51 → 30 per volley against armor, a 41% loss.** Sticky Bombs bundle direct + splash into one instance, so 30 → 23 per bomb (180 → 138 for a full volley). Focusing Beam drops to 122.5 DPS in bonus mode. Against Orisa's 300 armor, Reinhardt's 300, D.Va's 325, Winston's 200 or Bastion's 100, your printed DPS is fiction. Shoot the health bar, not the orange.

### Perks

**Minor — Aerial Munitions: Echo has infinite ammo during Flight.**
**Minor — Partial Scan: Duplicate starts with 30% of its ultimate charge.** 30% of 1850 = 555 free charge; you only ever farm 1295.

owperks.com (statistics from 13 Aug 2026) shows **Partial Scan at 93%** of minor picks, against 7% Aerial Munitions. Partial Scan is the default when Duplicate is your fight-swinging resource; Aerial Munitions is for repeated Flight angles where reloads would cut the pressure.

**Major — Full Salvo: Sticky Bombs fires 2 additional projectiles (6 → 8), max single-target 180 → 240.**
**Major — Focused Rush: Focusing Beam range 16 → 24 m and +25% move speed while channelling.**

owperks lists Focused Rush at 55% of major picks and Full Salvo at 45%. Full Salvo is the breakpoint option: 8 sticks = 240 kills every 225-HP hero outright with no follow-up, and leaves 250-HP heroes at 10. Focused Rush is the range-and-movement option for targets that repeatedly escape the base 16 m beam.

### Damage breakpoints

Tri-Shot volleys to kill, body / all-crit: **175 (Tracer) 4/2 · 225 (Pharah, Sojourn, Widow, Sombra, Freja, Kiriko, Lúcio, Mercy, Moira, Juno) 5/3 · 250 (most DPS and supports) 5/3 · 275 (Reaper, Vendetta, Symmetra) 6/3 · 300 (Mei, Torbjörn) 6/3.** At 2.97 volleys/s a 5-volley body kill takes 1.35 s of uninterrupted tracking — long enough for any support to react, which is why raw Tri-Shot is a chip weapon, not an execute.

The combos that actually matter:

- **Tri-Shot → Sticky volley (base): 51 + 180 = 231.** Kills every 225-HP hero. Fire one volley *first*: Sticky Bombs cancel Tri-Shot's recovery animation, so the primary shot is free in tempo and lands in the same window as the 1 s fuse.
- **Full Salvo volley alone: 240.** Same 225 kill with no primary needed; leaves 250 HP at 10 and 275 HP at 35 — both trivially finished by one Tri-Shot or 0.25 s of beam.
- **Sticky → Beam on a 250-HP target:** 180 leaves 70 (28% of max) → bonus beam kills in **0.40 s**. This is the bread-and-butter execute and it beats every heal-over-time support in the game.
- **Sticky → Beam on a 225-HP target:** 180 leaves 45 (20%) → **0.26 s** of beam. Note the 0.24 s minimum channel deals 42 — one frame short. Don't tap; hold a beat.
- **Partial sticks:** 4 of 6 bombs (120) on a 250 leaves 130, i.e. 52% — *above* the threshold. One Tri-Shot volley (51) drops them to 79/250 and unlocks the 2.33×. Knowing which side of the line a partial stick left them on is the single highest-value piece of Echo arithmetic.
- **Mercy damage boost (+25%):** 6 sticks = 225 (one-shots 225), 8 sticks = 300 (one-shots Mei's 300), Tri-Shot volley = 63.75 so 4 volleys kill a 250. Never take Nano Boost intending to Duplicate — Duplicate ends Nano instantly and wastes it.
- **Global anti-heal (−30% on non-tanks, −15% on tanks):** the moment your first sticky lands, the target's support is healing them at 70% rate for the duration of the debuff. On a 250-HP hero left at 70, a Kiriko ofuda burst that would have cleared the threshold now doesn't — the target stays sub-50% and stays beam-food and stays revealed. Chip damage into a retreating target is not wasted; it's threshold maintenance.

**Into tanks** (5v5 role-queue totals), with the caveat that damage to tanks yields **40% less ult charge and perk progress** — the enemy tank is the worst Duplicate battery on the field:

| Tank | Total HP | Beam time from exactly half (no armor / with armor) |
|---|---|---|
| Sigma (350 + 250 shield) | 600 | 300 HP in **1.71 s** — a solo kill inside one channel |
| Orisa (300 + 300 armor) | 600 | at half the armor is already gone: 300 in **1.71 s** |
| Zarya (325 + 225 shield) | 550 | 275 in **1.57 s** |
| Winston (425 + 200 armor) | 625 | 312 in **1.78 s** |
| Reinhardt (400 + 300 armor) | 700 | 350 in exactly **2.00 s** — the maximum a single beam can deal |
| Roadhog (750) | 750 | 375 > 350 cap — **one beam cannot finish him**, plan the Tri-Shot tail |

Armor-heavy tanks flip these numbers badly: if any armor is left when the beam starts, that portion resolves at 122.5 DPS. The general rule is that Focusing Beam solo-kills a half-health tank only when their remaining pool is health or shields.

### Macro playstyle

Echo is the team's **second-wave threat**, not the opener. The loop every high-level source converges on — Awkward states it as the whole video's thesis, Kajor as the "five playstyles," Samito as the "Goldilocks zone" — is: **poke to enable → wait for the enemy's attention to commit forward → sneak an off-angle → sticky-beam one target → Flight out → back to poke.** The failure mode that defines C-tier Echo is getting stuck in step one and spraying Tri-Shot from 30 m all fight. Poking is what you do while you wait for the angle, not what you do instead of taking it.

**Flight is a disengage, not an engage.** This is the strongest single correction available. Walk or glide into your angle; spend Flight to leave. You take angles you can *exit*, which means angles with a high ground to land on. Kajor's framing: treat high ground as helipads — ending Flight on elevation means your next cycle starts higher and lasts longer, while ending it in a pit means each cycle strands you further down with fewer options.

**Samito's Goldilocks zone** is the positioning rule with real geometry behind it: be either inside 16 m (beam range, in their face with cover to drop behind) or far enough back to be in hitscan falloff. The kill box is the 17–25 m band — too far to beam, too close to escape, and a 20 m drop to cover while a Soldier tracks you. Because Flight caps at 8 m/s and Glide at 8.25, you cannot outrun a bullet; you can only be out of its damage band.

**Cooldown trading.** Your three cooldowns cost 6/6/8 s; the enemy's answers cost far more. Every Defense Matrix, Kinetic Grasp, Suzu, Fade or Recall you bait with a sticky volley trades 6 seconds against 10–20. Bait deliberately: throw stickies at a D.Va who is *looking at you* to burn Matrix, then commit the real volley 2 s later.

**Ult economy and first fight.** With Partial Scan you need 1295 of charge — roughly one poke phase of sticky spam into a choke plus a fight's worth of Tri-Shot. Spam pre-fight stickies at grouped bodies; it's free charge and it sets thresholds for your team's opening burst. Farm squishies, never the tank (40% reduction). Dying with Duplicate up throws away ~90 seconds of work, so your stagger discipline is stricter than most DPS: leave early, and note that the respawn walk doubles as a Flight reset — fly up on the way in, cancel, glide back with the cooldown already ticking.

**After a won fight**, don't chase — reposition to the high ground covering their re-entry and use the Recon reveal to call their regroup. **After a lost fight**, you're the least useful body on a retreat: burst damage, slow escape. Hold the far angle, spam stickies for charge, let the team reset.

**Your pick dictates teammates' positioning.** A high off-angle pulls one enemy's attention upward; that's only worth it if your team takes the freed space. Kajor's rule is blunt and correct: do not go aggressive into the backline while your own backline plays passive — their angle was never cleared, so you're the only thing to shoot. With Mercy plus an immobile second support, position relative to that support, not to the sky, or Mercy has to abandon a Zen to follow you.

**The assassination pattern in practice (KROW's breakdown of Yakat, a top Asia-region Echo one-trick):** the recurring shape of a winning Echo round is not "find one angle and hold it" — it's *rotate opposite your team's push*. When the Allies commit to one side of the map, Yakat deliberately routes the other way, which opens a second angle the enemy has to answer with split attention; if they instead group to defend that second angle, they hand your team's push a two-way crossfire for free. The corollary that matters most: **don't immediately reuse an angle you just killed from.** The moment the enemy knows your exact position (because you just took a pick from it), staying there converts your surprise angle into a predictable one they can now pre-aim; rotate to spawn, cross to the opposite flank, and come from a location they haven't updated their read on. A successful assassination is also a cue to commit forward immediately rather than resetting — following your own kill into the space it opened creates the crossfire described above, whereas resetting every time gives the enemy a free beat to regroup.

### Micro playstyle

**Aim.** Tri-Shot is projectile tracking with a lead: 75 m/s means at 15 m the shot lands in 0.2 s, so you aim where a strafing target will be, not where they are. The 1.1° spread (tightened from 1.4° in June 2025) makes the triangle tight enough that centred hits often land all three pellets — your practical damage is 51, not "somewhere between 17 and 51," and you should treat a 34-damage hit as a miss to correct for. Stickies at 50 m/s need roughly a full body-length of lead at 15 m.

**Sequencing with real timings.** Tri-Shot volley (0.34 s) → Sticky cast (0.35 s, animation-cancels the primary recovery) → 1 s fuse → beam cast (0.40 s) → kill. Total ≈ 2.1 s from first shot to corpse, of which you're exposed for about 1.5 s. Start the beam *during* the fuse if the sticks are already on: the fuse damage lands mid-channel and flips the threshold without wasting beam time at 75 DPS.

**The flight-boost cancel** (Samito's first setting, and the most important one): set *Hold to use Flight* to **On**. Tap-and-release gives you the 28 m/s burst and immediately starts the 6 s cooldown, so you bank the velocity and get the ability back in about half the time it takes to fly the same distance manually. Chain it with Glide — burst forward, release, hold jump — and you cover more ground, faster, with Flight already recharging.

**Vertical assassination.** Fly high and close to a wall (people don't check ceilings), glide to hold altitude while the cooldown ticks, then drop with stickies on the way down and beam on landing. Because the glide descent is 4 m/s, a high enough perch means **Flight is already back by the time you touch down** — the escape is paid for before the engage starts.

**Cover discipline in the air.** Vertical space has cover too: rooflines, awnings, ceiling beams, the far side of tall buildings. Every Echo who dies "in the open sky" was flying in the open sky by choice.

**Reload discipline.** 12 volleys, 1.5 s reload. Reload during Flight repositioning, during a glide, and always after a kill — Echo has no reload-speed passive (that's the Specialist sub-role, not yours). Never start a 2 s beam channel on 2 ammo, because the instant it ends you're a 225-HP target with an empty gun.

**Settings that change how playable the flight-cancel and Duplicate techniques feel (OCZSAVAGE, controller-focused but the underlying settings exist on PC too):** turn on **"Hold to use Flight"** in hero-specific options — without it, activating Flight requires looking up and holding the jump input in a fixed pattern, which makes burst-cancel timing inconsistent; with Hold to Use on, a quick tap-and-release gives the clean 28 m/s burst described above, with no extra input fuss. Separately, **Duplicate confirmation** (a second, distinct hero option) lets you lock in *which* enemy to copy while still behind cover, then confirm the actual cast a moment later once you've committed to your entry — this means the enemy never sees who you targeted until you're already round the corner shooting, denying them the "who did Echo just copy" read that normally lets a team instantly focus the duplicate.

**Cancel rules worth memorising:** cancel the beam the moment the target dies or rises above half — above 50% you deal 75 DPS, which is worse than Tri-Shot, and holding the channel delays an 8 s cooldown. If you're stunned during the beam's 0.40 s cast, the cooldown never starts — a free re-attempt.

### What to DO

- Open fights with sticky spam into chokes and grouped bodies for charge; open *kills* with Tri-Shot → sticky → beam.
- Track the 50% line on every enemy, not their absolute HP. Your entire kit is built around one threshold.
- Call your reveals. Recon paints a sub-half target for 3.5 s refreshed per hit — that's free target-calling for a hitscan teammate.
- Fly to scout before the first fight, then cancel and glide back so Flight is up for the engage.
- Duplicate proactively at ~60–70% HP while you still have 1.3 s of invulnerability to spend as a defensive reset, not at 30 HP under fire where the cast can be interrupted and the ult lost.
- Use cooldowns *before* Duplicating — 15 s of another hero refreshes everything for free on revert.
- Take D.Va's Defense Matrix seriously: throw stickies only when she's looking elsewhere or Matrix is spent; your beam ignores it entirely, so beam her instead.

### What to AVOID

- **"Echo is a poke hero."** She has no falloff, which tempts long-range spam, but 75 m/s projectiles at 30 m hit nobody who is moving. Awkward's whole thesis: poke is the filler between angles, not the gameplan.
- **Using Flight to enter.** Entering with Flight means exiting with nothing.
- **Beaming above 50%.** 75 DPS is worse than your primary and burns an 8 s cooldown to feel busy.
- **Beaming a target who just got overhealth.** Ball's Adaptive Shield, JQ's Commanding Shout and Rally push current HP above the 50% line. Zarya's bubble prevents sticky damage while it is up, but does not unstick bombs.
- **Farming the enemy tank.** 40% less charge and 40% less perk XP, and Tri-Shot's per-pellet armor tax makes it worse still.
- **Duplicating for durability.** The 350 cap means Roadhog's 750 HP, Mauga's bulk and JQ's 525 all evaporate. Samito's verdict is right and mechanically explainable: "hog is bad, he doesn't have enough health."
- **Ego-duelling in Duplicate.** You are not invulnerable in copy form. Dive to force cooldowns, *then* Duplicate and punish while their answers are down.
- **Flying into an unspent Sombra EMP.** An EMP hack is the only effect left that fully cancels Flight — everything else merely suspends it.

### Matchups

**DPS you beat.** **Pharah (+10.6 counter rating in Echo's favour, the largest on her page)** — you fire ~3 volleys/s of leadable projectiles against her single slow rocket, you out-DPS her in the air, and any splash that dents her 225 hands you a beam threshold. The wiki's Pharah page agrees from the other side and adds the specific kill condition: Tri-Shot deals massive burst if you close the distance, and a Sticky Bombs volley can "instantly spell doom" if it lands on her mid-flight — Pharah has to meticulously manage her HP pool in this matchup, not just her positioning. **Widowmaker (+4.4)** if she's unsupported: approach on the ground, then burst the last 15 m with Flight; her grapple can't outrun a committed dive and 8 sticks kill her outright. **Junkrat, Mei, Reaper, Torbjörn** — all ground-bound with short effective range; stay above their arcs. Junkrat specifically is a live dispute worth recording rather than adjudicating: Awkward's own VOD-review commentary has an enemy Junkrat picking him off twice with well-aimed grenades while a teammate asks "who said that Echo counters Junkrat?" — Awkward's own read is "it's the other way around" in that specific exchange, even while his kit notes above class Junkrat as ground-bound and low-threat in general. Take it as situational: an aimed Junkrat who predicts your landing spot can punish an Echo who dives predictably, even though the matchup favors Echo on paper.

**DPS that beat you.** **Cassidy** is the hardest hitscan matchup (Spilo): Combat Roll halves a full sticky volley and two taps then kill you, though past his falloff qrxu is not scared of him. **Shion (+5.1)** tops counterwatch's list, but that is a stat rating only; no creator discusses it. **Soldier: 76 (+4.2)** is contested: qrxu says "even a soldier doesn't really matter that much" because Flight gets you out first. **Sojourn (+3.9)** is stat-only, and qrxu is "still not very scared" of her. Against hitscan that does track you, a 225-HP target moving at 8 m/s in a straight line is not a duel, it's target practice. Do not contest their sightlines; make them come to you or make your team trade for them. **Bastion** in either configuration shreds you through the air — the wiki independently confirms this from Bastion's side, calling his hitscan Recon configuration "highly effective at taking long shots against Widow Meccers from across the map" and killing an annoying Lúcio, and the same no-falloff hitscan logic applies directly to a low-flying Echo (Xryoto). **Sombra** moved to Support on 6 Oct 2026 and lost Hack and Opportunist, so the old Flight-cancel threat now comes only from EMP (3 s hack in 15 m); hold Flight until it is spent. Questron's read that Echo wins the gunfight at true close range is a pre-rework source (her Machine Pistol dropped from 8 to 7 damage per projectile since).

**Tanks.** Favourable: **Reinhardt (+6.6)** — no answer to altitude, huge crit box, and his barrier is beam food; **Sigma (+6.4)** — your beam ignores Kinetic Grasp entirely, though Accretion deletes a channel; **Doomfist (+4.8)** — his cast animations are the best sticky windows in the game. Awkward: **D.Va** is the single most annoying tank for you — Boosters chase you at altitude and Defense Matrix eats both your projectiles (beam her, don't stick her); Isterman's practical advice on this exact matchup is patience over aggression: wait out her Boosters/Matrix rather than trading into them, boop-and-reposition if she closes, and take the free kill once her cooldowns are spent — the same "wait them out" discipline he applies to Echo herself when he's the one facing a diving Echo (bait the abilities, then punish once she's used them). **Orisa** negates sticks and primary with Javelin Spin but is helpless against the beam, and her Javelin can pin you mid-air; **Zarya** bubbles both eat your sticks and reset the 50% threshold; **Wrecking Ball's** Adaptive Shield overhealth does the same, so beam him *before* he presses E.

**Supports who ruin you.** **Moira is the #1 recommended ban against Echo (+4.8 counter rating at 27% pickrate)**, a counterwatch rating only that no creator discusses, though the mechanism is clear: her lock-on drains you at range no matter how you move, Fade strips stuck bombs, and her sustained throughput out-heals a partial sticky volley on a target. **Baptiste (+3.9)** — hitscan burst-heal that clears your threshold in one shot, plus Immortality Field (kill it with one sticky volley and a Tri-Shot) and an Amp Matrix that will pick you out of the sky; a Baptiste who is specifically prioritizing you over your D.Va in a mixed target call ("shoot everybody else but D.Va wherever possible, especially Echo") is a live read that Echo, not the tank, is the higher-value hitscan target on his team's priority list (Karq) — expect to be the first thing a competent Baptiste tracks, not an afterthought. **Juno (+3.6 at 21% pickrate)** and **Kiriko (+2.4 at 27% pickrate)** — Suzu nullifies your entire fuse window. The Juno rating is stat-only, so treat it as a draft signal rather than a claimed Pylon interaction. **Ana** is the exception that swings both ways: her burst heal beats your burst damage and Sleep Dart is death, but she has one of the smallest hitboxes in the game and no escape when you get inside 16 m. Freja is a newer addition to this list worth noting explicitly: her own creator content groups Echo with Pharah as effectively the same matchup from her side — both fly, both fight on projectiles, both sit at 225 HP with no self-heal — and states there's no excuse for her not to two-shot either of you if you're caught in her face (Asydix). Treat a close-range Freja the way you'd treat Moira: deny the range, don't contest it.

### Synergies

**Tanks.** Counterwatch's duo data puts **D.Mon at 54.2%** and **Junker Queen at 52.0%** alongside Echo — both are aggressive, space-forcing tanks that pull the enemy's attention to the ground floor while you work the roof. Mechanically the classic pairings still hold best: **D.Va** (Defense Matrix covers your approach; your burst finishes what her Micro Missiles start), **Winston** (bubble blocks LOS for their supports while your beam melts whoever he isolates), **Zarya** (Projected Barrier lets you commit an angle you couldn't otherwise survive, and it is the single best way to protect a Duplicate). **Anti-synergy:** Orisa/Ramattra-style anchor comps — they hold a line you can't contribute to, and their own barriers block your Duplicate's line of sight.

**Supports.** **Mercy** is the mechanical fit: Guardian Angel is the only kit in the game that can reliably follow you into the air, and her +25% boost pushes a 6-sticky volley from 180 to 225, one-shotting every 225-HP hero. **Zenyatta** — Discord plus two Tri-Shot volleys puts a 250-HP target under the beam threshold, and his Harmony Orb is one of the few heals that reaches an airborne Echo. **Baptiste** — one Biotic Launcher burst leaves a 250 near-critical, so your beam opens in bonus mode immediately. **Anti-synergy:** Lúcio and Brigitte, whose heal-over-time and short range simply never reach you; **Torbjörn** shows up as Echo's highest-winrate duo (55.2%) not through interaction but because a turret holding one angle frees the other for you.

**Ult combos.** Sigma's Gravitic Flux and Orisa's Terra Surge both deliver a clump of sub-half targets straight into beam range — beam the survivor of the slam, don't waste it during the lift. Mei's Blizzard: sticky a squishy (dead) and beam a tank. Zarya's Graviton is the textbook 8-sticky window.

### Maps

Per counterwatch's current map splits: best are **Route 66 (51.0%)**, **Ilios (50.8%)**, **Hollywood (50.3%)**, **Suravasa (50.2%)** and **Numbani (50.0%)**; worst are **Havana (45.4%)**, **Blizzard World (46.7%)** and **Runasapi (47.6%)**. By mode she is best on **Control and Flashpoint (49.0%)**, worst on **Hybrid (48.6%)**.

The pattern is legible: she wants **compact arenas ringed with reachable elevation and short sightlines**, and loses on **long straight boulevards and low-ceilinged interiors**. Ilios is the ideal shape — every point is a circle with a wraparound balcony ring (Lighthouse), a pit you can beam down into (Well) or terraced ruins (Ruins), so an off-angle is always 3 seconds of glide away and the sightlines are all short enough for 75 m/s projectiles. Route 66 works because the canyon is open vertically but full of rock ledges and rooftop cover, letting you hold altitude with something to duck behind.

Havana is the worst case and the reason is structural: the long open boulevard in the middle third gives enemy hitscan full uncontested lines with nothing to break them, and the interior sections have ceilings too low to use Flight at all — you get the downsides of both bands of the Goldilocks zone. Shambali's bridge is the same problem in one straight line. Blizzard World's indoor first point removes your vertical axis entirely.

**Per mode.** *Control* — first fight is a race for the high ring; scout with Flight, cancel, glide in with it up. *Escort/Hybrid* — the payload is a fixed line of enemy attention, so the off-angle almost always exists; attack from the side the payload isn't facing, and remember the defenders' spawn advantage makes losing your Duplicate on a stagger far costlier. *Push* — the robot's forward position means the fight geometry moves constantly; your ability to abandon a dead angle and re-establish a new one in one Flight is worth more here than raw damage. *Flashpoint* — New Junk City, Suravasa and Aatlis have long rotations between points; use Flight-cancel-glide chains to arrive first and take the elevation before the fight forms; Suravasa's palace and temple layers are her best Flashpoint geometry.

**6v6 note:** two tanks means more barriers blocking Duplicate's LOS and more of your damage going into the 40%-reduced pool, so Partial Scan matters more and your ult comes online noticeably later. Sub-role passives — including your Recon reveal — do not exist in Stadium.

### Tricks & tech

- **Flight-cancel cooldown farming**: tap Flight for the 28 m/s burst, release immediately, Glide the rest. Cooldown starts on cancel, so you convert one ability into distance *plus* uptime. Do this every single time you leave spawn.
- **Glide is faster than Flight horizontally** (by 0.25 m/s) and its speed bonus ignores the global movement-buff cap. For pure horizontal travel, get height once and glide.
- **Beam while flying.** Flight and Glide do not interrupt Focusing Beam in either direction. Beaming while drifting backwards out of a fight is free damage most Echos never take.
- **Beam interrupt refund**: if a stun lands during the 0.40 s cast, the cooldown never starts. Losing a beam to Accretion or Shield Bash isn't always a loss.
- **Sticky-cancel the primary**: Sticky Bombs cut Tri-Shot's recovery animation, so "one volley then E" costs nothing in tempo and adds 51 damage to every combo.
- **Stuck bombs are immune to everything in-flight defences do** — a sticky that lands before Defense Matrix comes up still detonates through it.
- **Immortality Field** dies to one sticky volley plus a Tri-Shot; **Mei's Ice Wall** takes 200 from a volley, so sticks + beam cut through a segment fast.
- **Overhealth is a threshold, not just HP** — learn which abilities create it (Adaptive Shield, Commanding Shout, Rally, Lifeweaver's Tree) because each one cancels your 2.33× on a target you'd already won.
- **Duplicate i-frames**: 1.3 s of invulnerability on cast and 1 s on revert. Duplicate *into* a Deadeye, a Blade, a Self-Destruct or a hook to phase out of it — and then revert timed so the 1 s of phasing covers your re-entry.
- **Duplicate locks the target's hero swap for 20 s.** Copying the enemy tank freezes their counter-swap for the whole next fight, which is sometimes worth more than the copy itself.
- **Audio**: Flight, Sticky Bombs and Duplicate all have loud, distinct cues. Enemies who hear stickies usually pre-move — throw the first volley at a wall near a distracted target, then the real one at their reposition.

### Ult usage

**Cost 1850** — the same as Ball's Minefield, cheap by 2026 standards, and with Partial Scan effectively **1295**. Farm it off squishies: tank damage yields 40% less. Sticky spam into chokes during the pre-fight is the most efficient charge source in the kit because it damages several bodies per cast.

**While duplicated you generate 5.5× charge from all sources, damage and healing alike.** That reframes the whole ability: a copy is a machine for producing a second ultimate, and you should pick the target whose ult you can finish inside 15 seconds. Divide the target's ult cost by 5.5 for the damage-equivalent you must produce: **Tracer's Pulse Bomb (1375) ≈ 250**, **Widowmaker (1400) ≈ 255**, **D.Va's Self-Destruct (1700) ≈ 309**, **Hanzo (1700) ≈ 309**, **Cassidy (1800) ≈ 327**, **Ball's Minefield (1850) ≈ 336**, **Mei (1925) ≈ 350**. Those are one good sticky-equivalent's worth of output — genuinely reachable inside the window. At the other end, Illari (2975), Mizuki (3100), Sombra's EMP (3100 since 6 Oct 2026), Juno (2900) and Lúcio (2900) demand 530–565 and usually won't land. High-throughput supports beat their price tags anyway: Moira (2700) heals and damages simultaneously, which is why she is consistently rated one of the best copies in the game despite the cost.

**Best tank copies in the current 15-tank roster,** governed entirely by the 350 HP cap: pick tanks whose survivability lives *outside* their health pool. **Zarya** is the best — both bubbles are 225-HP overhealth layered on top of your 350, and Graviton (2500) is the ult you most want on a body the enemy must kill. **D.Va** — Matrix, Boosters and Missiles all work identically at 350 HP, and Self-Destruct is the cheapest tank ult at 1700. **Sigma** — Kinetic Grasp plus barrier is HP-independent mitigation, and Accretion denies ults. **D.Mon** — her 650-HP Power Barrier is a separate pool the cap doesn't touch. **Wrecking Ball** — Adaptive Shield overhealth stacks on top, Minefield is 1850. **Domina** — Barrier Array's 6,075 HP of panels is entirely external. **Winston** is a special case: Primal Rage sets max health to 700 and fully restores, overriding the cap outright — but you must land the leap on multiple targets to reach 2375 in time. **Avoid**: Roadhog (750 HP is 100% wasted; Take a Breather heals up to 400 into a 350 pool), Mauga (2700 ult, all value is bulk), Junker Queen (2700, HP-based brawl), Reinhardt (a melee tank at 350 is a free kill), Hazard and Doomfist (kits that require diving while durable).

**Ally Duplicate** (enabled 14 Apr 2026) is underused. It cannot be blocked by enemy barriers, cannot be dodged, and gives you a second copy of a resource your team already has: a second Ana for a double-Nade window, a second Zarya bubble set, or an emergency second support when one dies. The cost is that your ally is locked out of swapping for 20 s.

**When to hold**: if the enemy has a Sleep Dart, an EMP or a Suzu up and you would be copying into it, or if your team can't push with you — a copy in a 1v5 is just a 15-second death animation. **How to lose its value**: dying during the 0.34 + 0.9 s cast (the invulnerability starts *after* the initial cast), falling off the map (instant elimination, no revert), or Nano-boosting yourself first (Duplicate ends Nano). **How to bait it out of an enemy Echo**: force her Flight with a hitscan angle — an Echo without Flight will usually Duplicate as a second life rather than die, which converts her ult into nothing.

### Learning path

**Drill first, in order:** (1) the flight-boost cancel until it's automatic on every spawn exit — it is the highest-leverage mechanical habit on the hero; (2) threshold reading, i.e. calling "half" on a target before you press beam, in a custom game against bots with varied HP; (3) the full combo at tempo — Tri-Shot → sticky-cancel → beam — against a moving target at 12–15 m.

**Three measurable benchmarks:** (a) **Flight uptime** — you should be cancelling and regaining Flight at least twice per minute of fight time, not once per fight; check the replay for how often you're sitting on a full 6 s cooldown; (b) **beam efficiency** — at least 70% of your Focusing Beam casts should begin with the target already below half; if you're regularly opening at 75 DPS you're reading thresholds wrong; (c) **Duplicates per 10 minutes ≥ 2 with zero of them lost to death-before-cast**, and at least one enemy ultimate fired per copy.

**The common plateau** is the poke trap: a comfortable Echo who sits at altitude doing 8,000 damage and getting 3 kills. Counterwatch has her at **15.9 kills and 7,684 damage per 10 minutes against a damage-role average of 16.3 and 8,131** — she is slightly *below* average on both, which tells you the hero does not win through output. She wins through the single-target execute at an angle nobody covered. If your damage is high and your kills are low, you are in the plateau: stop shooting and start sneaking.

### Sources

- Overwatch Wiki — Echo: https://overwatch.fandom.com/wiki/Echo (all ability numbers, perks, hero-specific options, balance change log through 16 Jun 2026)
- Overwatch Wiki — Hit points / Armor: https://overwatch.fandom.com/wiki/Armor (armor's −7/instance and −30% beam rules, full hero HP table)
- Overwatch Wiki — Ultimate ability / Ultimate charge: https://overwatch.fandom.com/wiki/Ultimate_charge (every hero's ult cost, used for the Duplicate farming math)
- counterwatch.gg — Echo hero page: https://www.counterwatch.gg/stats/overwatch/heroes/echo (live C-tier, win-rate, rank/mode/map splits, counter and duo ratings, and ban suggestions; values refresh daily)
- counterwatch.gg — Season 4 tier list: https://www.counterwatch.gg/stats/overwatch/tier-list
- owperks.com — Echo perks: https://owperks.com/en/damages/echo (Partial Scan 92% of minor picks; statistics from 12 Aug 2026 — note its major-perk table mislabels Focused Rush, so its major split is unreliable)
- r/EchoMains and r/Competitiveoverwatch perk threads, reached via web search after the Reddit reader backend returned HTTP 429 on two attempts: "Echo Perk Changes", "Echo major perks", "A partial scan diatribe"

**YouTube transcripts pulled** (saved under `transcripts/`):
- **Kajor** — *"Echo Guide | The BEST ECHO Guide In Overwatch 2"* (`SsTLfdo4ir4`) → `echo-kajor.txt`
- **Kajor** — *"How to Play EVERY Hero in Overwatch 2 (ADVANCED Guide)"* (`GhecOC7GkAM`), Echo section → `echo-kajor-megaguide.txt`, `echo-kajor-megaguide-section.txt`
- **Samito** (Top 500 Echo) — *"The SECRETS of a Top 500 Echo - ULTIMATE ECHO GUIDE (Overwatch 2)"* (`A_oMa0J97Nw`) → `echo-samito.txt`
- **Awkward** (Champion-rank coach) — *"The CORRECT Way To Play Echo"* (`Yq9aBvv9elE`) → `echo-awkward.txt`
- **KROW** — *"Echo is the BEST Assassin in Overwatch 2 - #1 Echo Analysis"* (`H-EO73IJUSo`), analysis of Yakat's rotation and target-selection patterns → `echo-krow.txt`
- **OCZSAVAGE** — *"How to play Echo like a DEMON (Overwatch 2 Ranked)"* (`TJxagcla_JY`), hero-option settings (Hold to Use Flight, Duplicate confirmation) and combo sequencing → `echo-oczsavage.txt`
