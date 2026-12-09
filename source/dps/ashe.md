## Ashe

**Sharpshooter · Poke · mid-to-long range (effective 20–35 m) · 250 HP, no armor.** A tier at **51.6% win rate across 161,088 tracked matches** (Counterwatch, all ranks, 5v5, updated 2 Oct 2026). Her stat profile is the tell: **8,951 damage per 10 min vs. the 8,131 damage-role average, 7.0 deaths vs. 7.8, but only 15.7 kills vs. 16.3.** Ashe out-damages and out-survives the average DPS while converting slightly fewer of those numbers into eliminations. She is a pressure hero who forces cooldowns and repositions, not a duel-winner. Pick rate rises from 10.9% in Bronze to a 13.2% Platinum peak, then falls to 8.4% at GM+, while win rate stays close (51.9% → 52.3%), which means she is neither a low-elo stomper nor a hero that only unlocks at GM, the skill floor and ceiling both sit inside her aim.

### Kit — exact numbers

| | Damage | Crit | Falloff | Rate / cast | Ammo / CD | Other |
|---|---|---|---|---|---|---|
| **The Viper (hipfire)** | 35 → 10.5 | ×2 (70) | 20–40 m | 3.9 shots/s | 12 rounds | Hitscan, 0.04 m bullet radius (0.07 before 6 Oct 2026). Max spread 1.85°. **Spread starts on the 3rd shot and maxes at the 6th; it resets 1.5 s after the last unscoped shot.** 136.5 DPS while firing |
| **The Viper (ADS)** | 75 → 22.5 | ×2 (150) | 35–55 m | 1.52 shots/s | same 12 | Scope-in **0.19 s**, scope-out **0.16 s**, max zoom reached halfway through the scope-in animation. **−25% move speed** while scoped (5.5 → 4.125 m/s). Zero spread. 114 DPS while firing |
| **Reload** | — | — | — | 0.5 s start **+0.25 s per bullet**, 3.5 s from empty | — | Per-bullet loop; **cancel at any point and you keep the rounds already loaded** |
| **Coach Gun** | 6 per pellet, **90 per volley**, 15 pellets | **No crits** | Damage falls with distance, knockback does not | Cast 0.16 + 0.38 s | **10 s** | Enemy knockback to 15 m at 20 m/s; self-knockback to **9.4 m at 18 m/s**. 20° spread, 0.45 m total cone. **You can steer the shot during the cast.** Pellets need not hit anything for the self-boop to apply. Usable while rooted/hindered — enemy gets booped, you do not move |
| **Dynamite** | Explosion **50 → 20** (self 25 → 10); burn **100 over 5 s** (self 50) | No crits | Radius 1.5 m full → 5 m edge | Cast 0.54 s, 25 m/s arcing projectile, 2 s ground fuse | **12 s** | Burn is **armor-piercing** (ignores the −7 armor reduction) and damages barriers and turrets. **Detonate early by shooting it with Viper or Coach Gun** |
| **B.O.B.** | Charge **120** + knockup; cannons **17 × 8/s = 136 DPS** | No crits | Cannons 40 m, 1.45° spread | Cast 0.5 s | **2450 ult cost** | **1000 HP (1150 in Role Queue)**, has the **Tank role passive**. Charges 4 s / up to 65 m at 15 m/s, then turrets for **10 s**. Immobilize 1.5 s grounded, 0.5 s airborne. Max theoretical output 1326 |
| **Sharpshooter passive** | — | — | — | — | — | Crits cut **movement-ability** cooldowns by 0.75% of damage dealt: **hipfire crit 0.525 s, ADS crit 1.125 s** |

**Non-obvious rules that decide fights:**

- The passive only touches **Coach Gun** — Dynamite is not a movement ability and gets nothing. The reduction scales with *damage dealt*, so a crit inside falloff gives less (an ADS crit at max falloff is 45 damage → only 0.3375 s). Nine perfect scoped headshots would refund the whole 10 s; realistically three scoped headshots in a fight turns Coach Gun into a ~6.6 s cooldown. **Your escape budget is a function of your headshot rate**, which is the single most important sentence in this chapter: bad aim on Ashe is punished twice, once in damage and once in mobility.
- **Dynamite's projectile can be eaten** — only while it is in flight. D.Va, Sigma's Kinetic Grasp, Javelin Spin, Doomfist's Power Matrix and Kekkai Sanctuary all delete it mid-air; Genji's Deflect **reflects it and transfers ownership**, so it does full (not halved) damage to you. Once it has detonated, the explosion and the burn ignore all of that.
- Bullets are ordinary hitscan: stopped by barriers, eaten by DM/Kinetic Grasp, reflected by Deflect. **A deflected Coach Gun does not boop Genji, and doubles your own knockback** — that is how Ashes fall off Ilios.
- Burn is a cleansable status. **Suzu, any Zarya bubble, and picking up a health pack remove it instantly.** Plan for a 50-damage dynamite, not a 150-damage one, against Kiriko/Zarya.
- **Amplification Matrix boosts a Dynamite only if the projectile flies through the window.** Boosting the explosion or a burning player does nothing.
- You can **jump while scoped without breaking ADS**. After a scoped shot, re-scoping and firing costs at least **0.240 s**, and Ashe eats an extra ~0.096 s of recoil-settle that Cassidy does not.
- **B.O.B. gives no ult charge to anyone who shoots or heals him** (Mercy damage boost still works on him directly), applies the global anti-heal himself, and does **not** receive it. He contests and captures objectives and pushes payloads. Sombra's Hotfix can still hack him as a deployable (3 s disable, per the wiki); Sleep Dart takes ~5 s off the clock; a charging B.O.B. that collides with Rein Charge, Rocket Punch, Shield Bash, Whirlwind Dash or another B.O.B. **knocks both down for 1.7 s**. He walks into a Symmetra Teleporter if one is in his path, and he prefers to shoot whatever Ashe is shooting.

### Perks

**Minor — Remote Detonator (87% pick):** press Ability 2 again, Dynamite blows after a 0.5 s delay. **Minor — Double-Barreled (13%):** booping an enemy with Coach Gun lets you fire it once more within 2 s (the second shot's knockback penalty was removed 16 Jun 2026; the window was widened 1 s → 2 s on 14 Apr 2026).

**Major — Viper's Sting (80% pick):** two consecutive scoped shots on the same target apply **25 extra damage** as a 1-second DoT. The shot that *applies* it doesn't count toward the next one, so from four scoped shots the 2nd and 4th proc. Missing, hitting a different enemy, or waiting 3 s resets the counter; unscoped shots in between are harmless to the count. **Major — Airburst (20%):** Dynamite's radius goes **5 m → 7 m** while airborne and the throw refunds **6 ammo** (up from 3 on 16 Jun 2026).

**Decision rule.** Take **Remote Detonator + Viper's Sting** by default and stop thinking about it (Kajor: Remote Detonator "99% of the time"; KarQ sees both taken almost every time). Kajor's exception is Double-Barreled into dive. Remote Detonator removes the ~0.3 s of aiming-at-your-own-dynamite tax and, more importantly, lets you detonate around a corner you cannot shoot through and while already scoped on a different target. Viper's Sting is what makes **scoped headshot + scoped bodyshot = 250 exactly**, which is the whole squishy roster; without it that combo leaves a sliver. Warn's framing is the right one: Ashe's cooldowns are long (10 s / 12 s), so perks that improve a cooldown are rate-limited by that cooldown, while perks that improve your gun pay out on every single shot.

Deviate in two cases. **Double-Barreled** is worth it against committed dive (Winston/Ball/Doomfist plus a Genji or Tracer) where one boop does not create enough distance — the second barrel within 2 s is the difference between surviving a Leap+Bubble and dying inside it, and it doubles as a second dynamite detonator. **Airburst** earns its slot on Push and Flashpoint chokes where you are throwing into clumped bodies: 7 m of airborne radius reliably catches two supports behind a tank, and the 6-ammo refund is effectively half a reload every 12 s, which matters on a 12-round magazine that reloads at 0.25 s per bullet.

### Damage breakpoints

Everything below is at full damage (inside 20 m hipfire / 35 m ADS).

- **ADS head 150 + ADS body 75 = 225** → kills every 225-HP hero outright (Widowmaker, Sojourn, Mercy, Kiriko, Pharah, Sombra, Moira, Lúcio, Freja, Juno, Jetpack Cat, Wuyang). **With Viper's Sting the second shot adds 25 → exactly 250**, killing the entire 250-HP block (Ana, Cassidy, Genji, Hanzo, Soldier, Ashe, Venture, Junkrat, Emre, Shion, Sierra, Baptiste, Illari, Mizuki, Lifeweaver, Zenyatta). This single breakpoint is why Viper's Sting is at 80% pick.
- **Two ADS bodyshots + Sting = 175** → kills Tracer, leaves a 225 on 50.
- **ADS head 150 + hipfire body 35 = 185** → kills Tracer, leaves a 225 on 40 and a 250 on 65.
- **Two ADS heads = 300** → kills Mei (300) and Reaper (275), but not Torbjörn (225 + 75 armor, which survives on a sliver after armor), armored Bastion (350) or a Role Queue tank with the Tank passive's extra 150 health.
- The popular hipfire → scope → hipfire combo (Awkward) is **35 + 150 + 35 = 220** when only the scoped shot crits — that leaves a 250 alive on 30. It executes only if the opening hipfire also crits (**70 + 150 + 35 = 255**) or you land a fourth shot. Use it as the *fastest* way to strip a target and force a cooldown; the guaranteed execute is scoped head → scoped body with Sting.
- **Dynamite full value = 50 + 100 = 150.** Dynamite (150) + one ADS body (75) = 225. Dynamite + ADS head = 300. Dynamite explosion alone (50) + ADS head (150) = 200, and the burn finishes any 250 by itself if they don't cleanse — **that is the real dynamite kill pattern: chip, then let the DoT collect.**
- **The global −30% anti-heal does your DoT's work for you.** Each burn tick is a damage instance, so a 5-second burn keeps the enemy's incoming healing suppressed for 5 seconds without you firing a shot. Against a 250 HP target being healed for ~60 HPS, burning them is worth roughly 90 denied healing on top of the 100 burn damage. It does not stack with itself, so a second Ashe's burn adds damage, not more suppression.
- **Scoped bodyshots into armor take 68 instead of 75; burn ignores armor entirely.** Tank kill counts vary with the current 150-health Role Queue bonus and each tank's armor, so do not use a fixed shots-to-kill list. Remember the tank passive: **damage into tanks gives 40% less ult charge and perk progress.** Farm the supports.

### Macro playstyle

Ashe's job in the formation is to **own a sightline that the enemy tank cannot contest and the enemy supports cannot heal through**, and to make the enemy backline pay rent for standing anywhere their tank is not. You are the second-longest-range threat on most teams after a Widow, which means you set the *distance* of the fight: if you hold a 25–30 m line, the enemy either walks into your damage or gives up ground.

**First fight setup.** Throw Dynamite at the choke **10–12 seconds before the fight starts** (Kajor's number) for free ult charge and to have it back the moment bodies commit. Reload between every engagement — Ashe reloads one round at a time, so a partial magazine is a partial fight. Take your angle *timed to your tank's aggression*, not before it: an off-angle taken early is a solo death, the same angle taken while the enemy is looking at your tank is a free crossfire.

**Angles.** The Kajor/Awkward rule is the same one: do not stack on your team and do not isolate from it. The correct position has four properties — cover to break line of sight, a sightline onto squishies, distance from flank routes, and **both an aggressive and a defensive rotation** you can take with Coach Gun. If any of those four is missing you are in the wrong spot.

**Ult and cooldown economy.** Coach Gun is your only escape — against dive, holding it is correct even if it means giving up damage, because the crit-CDR only refunds it if you're hitting heads, which you won't be while being dived. B.O.B. is cheap for what he does; hold him only long enough for the enemy to commit. Spilo's rule is the right one: **once an ultimate is charged it becomes a liability to hold, because unspent ult charge is not building your next ult.** Use him mid-fight when Sleep Dart, Suzu and any EMP have already been spent.

**Won vs. lost fights.** Won: push your angle forward with the team and chase — Coach Gun *forward* to close distance is a legitimate, under-used aggressive option when you have a numbers advantage. Lost: leave early. Ashe has no escape once Coach Gun is down and no self-sustain; staggering as Ashe costs your team the only long-range answer to their high ground. If you are the last alive and the fight is lost, regroup — a staggered Ashe means the enemy holds the sightline uncontested for the next 20 seconds.

**Your pick dictates teammates' positioning:** an Ashe on a high-ground off-angle pulls at least one enemy support's attention off their tank, which is what lets your Reaper/Anran walk in. Tell your team where your angle is.

### Micro playstyle

**Aim.** Pure flicking with a pre-placed crosshair — Ashe is not a tracking hero. Kajor's coaching point is the one that fixes most players: **put the crosshair on the exact corner at head height and wait**; the miss usually happens before the flick, because the crosshair started 30° off-line. Relative zoom sensitivity defaults to 60%; leave it unless your scoped flicks are consistently short.

**Ability sequencing with timings.**
- *Dynamite self-detonation:* the dynamite lands on your crosshair the instant you regain control. Throw, hold primary fire without moving the crosshair (moving *forward* is fine, backward is not) and it detonates in front of you. With Remote Detonator, tap E instead — 0.5 s fuse, and you can be scoped on someone else while it goes off.
- *Anti-dive:* dynamite at your own feet → Coach Gun the moment the flanker arrives. The boop and the detonation happen together; you take **half** the damage they do (25 + 50 self vs. 50 + 100), and a Mercy pocket or Brig repair pack erases even that. Against a dashing Dragonblade Genji this both separates you and denies him the dash reset.
- *Mobility:* Coach Gun fires 0.16 + 0.38 s after input and **you can re-aim during the cast** — input it looking forward, then snap to the ground behind you to launch up and back. Straight down for height, horizontal for distance (9.4 m at 18 m/s).
- *Weapon switching:* hipfire the moment an enemy is inside ~10 m. You lose the 25% move-speed penalty, your hitbox stays mobile, and the first two hipfire shots have **zero spread** — spread only begins on the third. Two accurate hipfires after a headshot is the correct finisher at any range, including long ones.

**Reload discipline.** Never enter a fight below ~8 rounds. Tap reload during every lull; you keep every bullet loaded when you cancel. A full reload is 3.5 s, which is five scoped shots of tempo you do not get back.

**Cover.** Jiggle-peek scoped: scope behind cover (0.19 s), step out, fire, step back. Do not hold the scope in the open — the 25% slow makes you a stationary target, which is Awkward's number-one listed mistake.

### What to DO

- Scope for anything past ~15 m; hipfire for anything closer. Do not split the difference.
- Open every duel with the headshot, then commit to the Viper's Sting follow-up on the **same** target — swapping targets resets the counter and wastes the perk.
- Throw Dynamite where it hits the most bodies *or* where it sets up a specific kill, and time it to your tank's swing. Throwing it into a Reinhardt shield is a 12-second cooldown spent on nothing.
- Detonate mid-air over barriers rather than fighting the barrier. Dynamite bounces off Rein's shield and gets stuck on slopes — do not trust geometry.
- Use Coach Gun on enemies mid-ability: Winston mid-Leap (he stays suspended and helpless), Ball at the apex of Piledrive, Roadhog the instant he hooks a teammate, Torbjörn while he places Molten Core, Reinhardt before he Charges a teammate.
- Burn a Reaper to force Wraith, burn an Ana to force her own Biotic Grenade, burn a Soldier off his Biotic Field.
- Place B.O.B. on a **backline or flank angle that creates a third firing line**, not at the enemy tank. Check he can see over the payload.

### What to AVOID

- **Playing like a sniper.** Ashe reaches 22.5 per scoped bodyshot at 55 m, and cannot land Dynamite reliably from that far out. The hero's damage lives at 20–35 m.
- **Spamming hipfire into barriers, Fortify, Defense Matrix or bubbles.** You are burning a 3.5-second reload for zero value.
- **"Use Dynamite off cooldown, always."** This is the most common bad advice and both Kajor and Spilo reject it explicitly: waiting two seconds for a better dynamite regularly converts one kill into two. It is a 12-second cooldown, not a 6-second one.
- **Holding B.O.B. for the perfect moment.** He is a 2450-cost ult, not a Grav — an average B.O.B. now beats a great B.O.B. two fights from now.
- Pressing Q into an un-spent Ana or Sombra. Wait out Sleep Dart and EMP, and keep him out of her 17 m Hotfix range (hacking deployables still works); a hacked B.O.B. (a deployable) loses 3 s of a 10 s window and a slept one loses half his life.
- Coach-Gunning a deflecting Genji or a boosting/matrixing D.Va — no boop on them, double boop on you.
- Holding the scope in a 1v1. Slower and stationary loses to everything.
- Dying for the objective as Ashe. You are not the body that touches.

### Matchups

**You beat at range:** **Pharah** and **Jetpack Cat** are Ashe's strongest settled matchups. **Junkrat**, **Torbjörn**, **Bastion**, **Echo** and **Freja** are favourable only while you maintain the 30 m sightline. Against Bastion in Sentry, expose a sliver of your body from an off-angle and chip; against Recon Bastion, take the range duel. **Symmetra is conditional:** Counterwatch rates Ashe strongly into her, but Kajor says an immobile Ashe loses if she flanks into beam range. Dynamite the far end of her Teleporter and detonate it when someone walks through. Against Torbjörn, three unscoped shots drop his turret if you are not far away (KarQ), so clear it with a jiggle-peek before it chips you.

**Threats to manage:** **Widowmaker (+9.8, your hardest counter)** — she outranges you, her charged headshot kills you outright, and yours doesn't kill her. Never take a straight sniper duel at her range. Either force the fight onto a short sightline where your 0.19 s scope-in beats her charge time, or play an angle she has to swing wide to see. Understand corner matchups: the player *next to* the corner chooses when the duel happens, the player *far from* it wins the duel that results — so if she's hugging the corner, don't peek it, rotate. **Hanzo (+5.8)** one-shots you at max charge and bursts with Storm Arrows; only duel a Hanzo who is visibly missing. **Anran (+4.1)**, **Vendetta (+3.4)**, **Genji (+2.2)**: flankers who close before Coach Gun comes back. **Venture (+3.8)** is overrated: Kajor's Venture guide says your range "can make your life hell" and Venture gets dynamited before it reaches you, so only Burrow engages work. KarQ's dragon-blade counter is specific and worth internalising: the moment a Genji dashes in with Blade up, throw dynamite at your own feet, coach-gun to separate, then detonate — this both denies the dash reset and threatens the kill. **Cassidy (−0.8, near-even)** is a pure range question: he wins inside his falloff, you win past ~25 m where Peacekeeper decays before your ADS does. **Tracer (+0.0)** is coin-flip statistically and miserable in practice — a scoped headshot leaves her on 25 HP, so you need a hipfire follow-up on a blinking target. Play high ground she can't reach instead of gambling on the flick.

**Tanks.** **Winston (+5.9)** and **Doomfist (+6.2)** are your two worst (Winston by creator read, with The WatchOver calling dive tanks "her absolute worst nightmare"; Doomfist on wiki and counterwatch only, no current creator covers him): both close instantly and out-sustain your close-range output; vertical Coach Gun dodges Rocket Punch and suspends a leaping Winston. **Wrecking Ball (+5.8)** is the same problem with more health, though Ashe is the best Minefield-clearer in the game (one dynamite or B.O.B.). **Orisa (+1.0)** is the most annoying stalwart: Fortify eats the boop, the knockup, headshots and much of the dynamite, and Javelin Spin deletes both bullets and the dynamite projectile — only shoot her when Fortify is down. **Ramattra (−6.0)** is your best tank matchup: throw dynamite over the barrier and detonate mid-air.

**Supports who ruin you.** **Lifeweaver (+7.2)** has a high counterwatch rating, but only Awkward's Lifeweaver guide backs it and no Ashe player discusses it, so rank it low: Life Grip pulls your target out of the 150+75 combo at the exact moment it lands, and Petal Platform gives low-ground enemies a high-ground answer. **Kiriko (+5.0)** cleanses your burn and teleports out of the kill. **Mercy (+3.5)** is the reason you shouldn't take the mirror duel into a pocket. **Ana (+2.6)** out-ranges you with no falloff and sleeps B.O.B.

### Synergies

**Tanks: Doomfist (+0.8% above expected), Reinhardt (+0.6%), Domina (+0.4%).** Doomfist is the counter-intuitive one and it makes mechanical sense: he creates chaos in the backline while you hold the long angle, and Rocket Punch's knockup is a free scoped-head window on anyone pinned.

**Damage: Anran (+1.7% above expected), Mei (+1.2%), Reaper (+1.0%).** The Flanker + Sharpshooter split is the classic crossfire: Reaper forces the enemy to turn inward, you punish from the outside.

**Supports: Baptiste (+0.8% above expected), Jetpack Cat (+0.6%), Mercy (+0.5%).** Baptiste's Amp Matrix doubles a Dynamite if the projectile flies through the window (aim the throw *through* it), Immortality Field covers your angle, and his Window turns your scoped shots into 150 bodyshots. Mercy's 25% boost turns an ADS headshot into 187.5 damage, not a one-shot on a 225-HP hero, and pairs with your ability to stay at mid-range where she's safe. Ana can Nano-Boost B.O.B., an 1150-HP turret in Role Queue that also applies anti-heal. Zenyatta's Discord (+30%) raises an ADS headshot to 195, still short of a 225-HP Widow.

**Anti-synergies on your own team:** a second long-range poke hero (Widow, Hanzo, Sierra) on top of you means neither of you gets a clean sightline and your team has no one contesting close range. Symmetra's Teleporter is an active hazard — a charging B.O.B. will walk into it. A Mei wall placed mid-fight regularly cuts your only sightline.

### Maps

Counterwatch's 2 Oct snapshot is clear about what she wants: **Havana 54.0%, Junkertown 53.4%, Circuit Royal 53.3%, Samoa 52.6%, Suravasa 52.5%**. By mode: **Escort 52.5% > Flashpoint 51.6% = Hybrid 51.6% > Push 50.3% > Control 49.9%.**

**Best.** *Circuit Royal* and *Havana* are long, straight, high-ground-rich Escort maps where a defended sightline decides the push — on Havana attack, the corner matchup against the defending sniper on the long street is the fight; play *away* from the corner so you win the duel, or ignore it and rotate. *Junkertown* first-point attack: take the left/scaffold high ground surrounding your team rather than pushing right side — right side is a short-sightline proximity fight against a Rein/Zarya that you lose. *Numbani* and *Dorado* both give you a defender's high ground over a long payload street: play *back* off the high ground and force the enemy sniper to grapple up into you rather than trading peeks.

**Worst.** *Ilios 48.3%, Nepal 49.3%, Antarctic Peninsula 49.1%* — Control points are small circles with short sightlines, multiple flank routes and a lot of vertical geometry, which is the exact inverse of what her gun wants. On Lijiang Control Center, split wide for a long aggressive angle rather than fighting on the point; on Ilios Ruins, find the Goldilocks position between "isolated off-angle" (free dive kill) and "stacked on your backline" (surrounded).

**Per mode.** *Escort/Hybrid:* you're the defender's best long-lane hold and the attacker's best answer to a defended high ground. *Push:* Colosseo, Esperança, New Queen Street and Runasapi all have a long central lane — good for the gun — but teams bunch behind the robot, which is where Airburst earns a look. *Flashpoint* (New Junk City, Suravasa, Aatlis): points are far apart, so B.O.B. as an extra body contesting or stalling a point during a rotation is worth as much as his damage. *Control:* accept it's her worst mode, play for the flanks and off-angles rather than the point.

### Tricks & tech

- **The two-shot sniper.** Hipfire spread starts on the *third* shot. Two hipfire rounds fired back-to-back are pinpoint at any range, which makes "scoped headshot, unscope, two hipfires" the fastest long-range finisher in the kit and far better than eating the 0.658 s scoped recovery.
- **Reload-cancel.** Start reloading the moment you break line of sight and fire the instant you re-peek — you keep whatever loaded. Ashe is the only hero for whom a 0.75-second reload is a real thing.
- **Dynamite around corners.** With Remote Detonator you can lob a dynamite over cover onto a corner an enemy is holding and detonate **without ever peeking**, taking them past your one-shot breakpoint before the duel starts. This is the cleanest way to force an advantageous sniper duel.
- **Coach Gun as a detonator.** The pellets reliably detonate a just-thrown dynamite, which means one input both boops the flanker off you and burns them.
- **Vertical Coach Gun displacement.** Boop yourself straight up on the cast to dodge Rocket Punch and its follow-up, and Reinhardt's Charge and Earthshatter (KarQ). Being *rooted* mid-air (Steel Trap) cancels the movement, but being *hindered* does not.
- **B.O.B. collision knockdown.** Firing B.O.B. into a charging Reinhardt or a Rocket-Punching Doomfist knocks both down for 1.7 s — a legitimate defensive use of the ult that also answers an ult.
- **B.O.B.'s uppercut is a shooting gallery.** A 225-HP hero dies to a scoped headshot in the air; a 250 survives a bodyshot by exactly 5 HP after the 120 charge damage — so land the head, or have the burn already ticking.
- **Audio cues:** Pharah's jetpack and Genji's dash are loud enough to Coach Gun on reaction; Airburst's successful air detonation plays a distinctly louder SFX, which is how you learn the timing.
- **Recoil recovery aim compensation** (default On) stops the downward return pull if you apply enough vertical input after the shot — leave it on and learn to pull down, or your second scoped shot climbs.
- **Force the cleanse.** KarQ's general rule for fighting sustain heroes: land dynamite on a Reaper and he almost always Wraith Forms to cleanse the burn rather than eat it — same logic applies to a Soldier standing in his own Biotic Field (it heals through the burn, but the explosion plus lingering DoT usually still threatens a kill, so he has to leave the circle) and to Moira, who Fades the instant the burn starts ticking during her own Coalescence. You are trading a guaranteed 100 damage for a guaranteed cooldown; take that trade every time it's offered.
- **Rip-Tire mixed answer.** Scope and shoot it twice to destroy it outright, or dynamite it and let the burn finish the job if you don't have the angle for a clean shot — either works, but don't try to outrun it.
- **Zenyatta's static hitbox during Transcendence.** He cannot be killed while transcended, but he also cannot Crouch or juke — Coach Gun or B.O.B. can knock him up mid-cast, which is free zoning value even though the kill won't land.

### Ult usage

**Charging.** 2450 cost. Dynamite thrown at a choke 10–12 s pre-fight is the cheapest ult charge in the kit; damage into tanks pays **40% less** charge and perk progress, so scraping the enemy Reinhardt all game is the slowest possible route to B.O.B. Damage to B.O.B. gives the enemy no charge, which makes him a defensively cheap ult to spend.

**Placement.** Two things matter (Spilo): **crossfire** and **hitting someone with the charge**. When you can't have both, take crossfire. The question to ask is "where do they hide from my team, my gun, and B.O.B. at the same time?" — the answer should be nowhere. Backline > flank > payload > enemy tank. Check his line of sight isn't blocked by the cart or a Symmetra barrier before you commit, and check he isn't about to run off the map — he charges where you're looking for up to 65 m.

**Timing.** Mid-fight, after the enemy has committed cooldowns. Early B.O.B. gets slept, bubbled, hacked (Hotfix still hacks deployables) or simply focused before the fight starts. Against a mirror Ashe, answer B.O.B. with B.O.B. and focus theirs — yours survives, theirs gets nothing.

**Other uses:** contesting or stalling a point when you would otherwise be C9'd, clearing a Minefield, shielding a team inside Primal Rage by forcing Winston to deal with 1000 HP of distraction.

**When it loses value:** into an unspent Suzu/Sleep/EMP, into Fortify (no knockup), in a corridor where he has one target and full enemy focus, or when the enemy already has the objective and 10 seconds of turret time changes nothing.

### Learning path

**Drill first, in order:** (1) scoped-headshot crosshair placement — put the crosshair on the corner at head height *before* the peek; (2) the scope-head → scope-body Viper's Sting execute on the same target, because that is the only guaranteed 250-HP kill in the kit; (3) hipfire/ADS switching by range, with the two-pinpoint-hipfire finisher; (4) Dynamite lead on a 25 m/s arcing projectile — place the crosshair where it will *land* rather than tracking it.

**Three measurable benchmarks:**
1. **Scoped critical hit rate ≥ 30%** in ranked play. Below that, your Coach Gun is on a real 10-second cooldown and you are playing a worse Soldier.
2. **Damage per 10 minutes above 9,000** (the hero average is 8,985; the DPS-role average is 8,156) with **deaths per 10 min at or below 7.0**. If damage is high and kills are low, you are farming the tank — retarget to supports.
3. **B.O.B. used within 15 seconds of charging, in three fights out of four**, with at least two enemies in his cone at deployment.

**The common plateau** is the passive-angle trap: comfortable damage numbers, low deaths, losing games. A good K/D with a losing scoreboard means your risk is too low. The fix is not more aim; it is taking the off-angle timed to your team's aggression, so your damage lands on people who cannot shoot back instead of into a shield from behind your tank.

### Sources

- Overwatch Wiki — Ashe: https://overwatch.fandom.com/wiki/Ashe (all damage, falloff, cast times, cooldowns, ammo, perks, balance change log)
- Overwatch Wiki — Hit points: https://overwatch.fandom.com/wiki/Health (hero HP pools, armor damage reduction)
- Counterwatch — Ashe hero page, counters, best duos, tier list: https://www.counterwatch.gg/stats/overwatch/heroes/ashe · https://www.counterwatch.gg/stats/overwatch/counters/ashe · https://www.counterwatch.gg/stats/overwatch/best-duos/ashe · https://www.counterwatch.gg/stats/overwatch/heroes (winrate, tier, per-10 stats, rank/map/mode splits, counter ratings — updated 20 Sep 2026)
- owperks.com — Ashe perk pick rates: https://owperks.com/en/damages/ashe (data from 16 Jun 2026)
- **YouTube transcripts used:**
  - **Kajor** (@kajor1) — *"How to Play EVERY Hero in Overwatch 2 (ADVANCED Guide)"*, Ashe section 2:39:48–2:52:35 — https://www.youtube.com/watch?v=GhecOC7GkAM
  - **Kajor** (@kajor1) — *"Ashe Guide | The BEST ASHE Guide In Overwatch 2"* — https://www.youtube.com/watch?v=MrGBkgoAyIM
  - **Awkward** — *"The Simple Way To Carry on Ashe"* (GM gameplay commentary) — https://www.youtube.com/watch?v=0NOOYmjzNIQ
  - **Spilo** — *"How to CARRY Your Games as Ashe (PRO Coach Advises)"* (B.O.B. placement VOD review) — https://www.youtube.com/watch?v=01-NvYjP-gw
  - **Warn** — *"This is the BEST Ashe Perk. Here's why."* (perk-selection reasoning; predates the removal of the Rapid Fire perk, so only its general cooldown-vs-weapon principle is carried over) — https://www.youtube.com/watch?v=GNFshzUuSbI
  - **KarQ** (@KarQ) — *"1 ASHE TIP for EVERY HERO ft. Corrosive"* (per-matchup ability interactions: Coach Gun timing vs. dive tanks, dynamite-forced-cleanse against Reaper/Soldier/Moira, B.O.B. vs. flight heroes) — https://www.youtube.com/watch?v=nwDctQinhWE
- Reddit: the anonymous feed backend returned HTTP 429, so community perk sentiment comes from `site:reddit.com` search results — r/OverwatchUniversity ("the consensus for Ashe is indeed to only use Viper's Sting… headshot + bodyshot is an elim on 250hp"), r/AsheOWMains ("GM 1-2 here, I use Remote Detonation and Viper Sting"), r/Competitiveoverwatch ("Viper's Sting… encourages careful sniping over spam").
