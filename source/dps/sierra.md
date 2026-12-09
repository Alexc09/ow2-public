## Sierra

Recon damage hero, released 14 April 2026 (Season 2: Summit, hero 51). 250 HP, 5.5 m/s,
no armor. Archetype: **poke-leaning brawler** — Counterwatch's shape index reads
POKE 80 / DIVE 80 / RUSH 40, which is generous; her honest effective band is **8–22 m**,
and past ~25 m she is a projectile hero pretending to be hitscan. Current standing:
**49.5% win rate, Tier C** across 177,636 tracked 5v5 matches
(counterwatch.gg, all ranks, updated 1 Oct 2026). The rank curve is the story:
50.1% in Bronze (17.8% pick) decaying to 47.5% in Master (5.2% pick). She is a hero whose
power is gated almost entirely by whether the enemy uses cover.

### Kit — exact numbers

| | Damage | Crit | Cooldown / cost | Speed & timings | Notes |
|---|---|---|---|---|---|
| **Helix Rifle** (primary) | 8.5/pellet, **17/volley** (2 pellets) | ✓ ×2 → 34/volley | 80 ammo, 2 per volley (**40 volleys/mag**), reload ≈1.50 s *(derived from 131.45 DPS-with-reload)* | 10.89 volleys/s, **185.13 DPS**; projectile 120 m/s, radius 0.225 m (0.15 base + 0.075 global) | Spread 3° → 0.5° over **0.75 s** of unbroken fire. Projectile: blocked by barriers, eaten by Defense Matrix / Kinetic Grasp, deflectable |
| **Tracking Shot** (secondary) | 35 | ✓ ×2 (70) — **only the dart**; tracking bullets cannot crit | 10 s | Cast **0.3 s + 0.4 s recovery**; projectile 140 m/s, radius 0.26 m; mark lasts **3 s** | Sticky. On hit: **full instant reload, spread snaps to minimum, and tracking bullets cost zero ammo** while the target is in LOS |
| **Tremor Charge** | **100** inner / **60** outer | ✗ | **7 s** (was 8.5, Sept 8 2026) | Cast 0.73 s; projectile 40 m/s; shockwave 12 m, 15° inner / 60° outer, **1.75 m** tall, climbs/drops 1.75 m | Knockback 6 m/s inner, 3 m/s outer (upward). Direct body hit = 100 only, shockwave still fires. Hits a barrier → barrier takes damage, **no shockwave** |
| **Anchor Drone** | — | — | **11 s**, starts on deploy | Deploy 40 m/s to **16 m**; grapple **19 m** at 22 m/s; **9 s** lifetime, **2 grapple charges**; 125 HP | Ignores barriers. Cannot be hacked or stunned, can be shot down. Hinder blocks the grapple but not the deploy. Hold the key = deploy + instant grapple |
| **Trailblazer** (ult) | 180 → 72 per bomb, **23 bombs** | ✗ | **2350** | Cast 0.8 s; 1 s fuse; 1–3 m radius per bomb; knockback 6 m/s up | 7 rows of 3 + a final row of 2, drone flies ≥2 m above ground and always diagonally if over-angled. Bombs are normal projectiles in flight — **Defense Matrix and Kinetic Grasp eat them**; Sombra's EMP destroys drone and primed bombs alike |

Non-obvious rules that decide fights:

- **Tracking Shot is a mag refill, not just an aimbot.** Empty the clip, then land the
  dart: you get an instant reload *plus* 3 s of ammo-free, minimum-spread fire. That is
  the single highest-value sequence in the kit — ~666 body damage in the window with
  *Locked In* (13.07 volleys/s × 17 × 3 s), 35 more from the dart itself.
- Tracking works while the target is within **~90° of your crosshair** and in line of
  sight. You can look away from a diving Tracer and still stream damage into the marked
  Reaper.
- **Phasing strips the mark**: Wraith Form, Fade, Recall, Kiriko's Swift Step. Cleanses
  that don't phase — Zarya bubble, Life Grip — do **not**; Protection Suzu does remove it.
- Genji can deflect the **dart**, but the deflected projectile carries no auto-aim.
- Re-pressing secondary **removes your own mark** — free target-switch, no cooldown loss.
- Grapple keeps momentum; **jumping mid-grapple ends it early and still launches you**.
  You can shoot, nade and dart while grappling. Shooting the drone into a cliff face
  destroys it instantly and eats the cooldown.
- **Recon passive**: damaging an enemy below half health reveals them for 3.5 s, timer
  refreshing from your last damage instance. Against a marked target the tracking stream
  refreshes that timer every ~0.09 s, so from the moment they cross 50% the enemy is a
  permanent team-wide wallhack until they break LOS *and* the timer runs out.

### Perks

**Minor — Full Flight**: deploy 16 → 20 m, grapple 19 → 23.75 m. **18% pick rate**
(13% at Champion, owperks.com, sampled from 17 Jun 2026).
**Minor — Tight Grip**: spread tightens 70% faster and widens 30% slower — time to
minimum spread drops from 0.75 s to ≈**0.44 s**. **82% pick (87% Champion).**

**Major — Medi-Drone**: the drone carries a 100 HP medkit, consumed on proximity (not on
grapple), once per drone, not consumed at full HP. **10% pick (17% Champion).**
**Major — Locked In**: hitting Tracking Shot grants **+20% attack speed for 2 s** →
222.16 DPS. **90% pick (83% Champion).**

Decision rule: **Tight Grip + Locked In is correct in roughly nine games out of ten**,
and the numbers justify the consensus rather than merely repeating it — Tight Grip is
worth ~0.31 s of full-accuracy uptime on every re-peek, which is 3–4 extra volleys
(51–68 damage) in a duel you open from cover. Take **Full Flight** only on Push and
Flashpoint, where the extra 4.75 m of grapple converts otherwise unreachable rooftops
into off-angles — Kajor's read that Full Flight is for "wider, more open maps" matches
that. Take **Medi-Drone** when the enemy has no reliable way to pop your drone and your
supports are already pocketing a diving tank: 100 HP on an 11 s cycle is ~9 effective
HP/s of self-sustain. Do **not** take it into Widowmaker or Hanzo — a charged arrow (125)
deletes the 125 HP drone in one shot, a full scoped shot (120) leaves it on 5, and you lose
both the heal and the escape.

One piece of popular-but-dead advice: forum and Reddit threads from release still say
Locked In triggers on *pressing* the dart, hit or miss. That was patched **16 June 2026**
— it now requires a hit on an enemy hero. Sequencing that assumes a free attack-speed
buff is throwing a 10 s cooldown.

### Damage breakpoints

Per volley: **17 body / 34 crit**. Everything below is body shots unless stated.

| Target | Volleys | Time (base) | Time (*Locked In*) |
|---|---|---|---|
| 175 (Tracer) | 11 (187) | 1.01 s | 0.84 s |
| 200 (200 HP target) | 12 (204) | 1.10 s | 0.92 s |
| 225 (Sojourn, Widow, Pharah, Kiriko, Moira, Mercy) | 14 (238) | 1.29 s | 1.07 s |
| 250 (Ana, Ashe, Cassidy, Genji, Lifeweaver, Soldier, mirror) | **15 (255)** | 1.377 s | 1.148 s |
| 275 (Reaper, Vendetta) | 17 (289) | 1.56 s | 1.30 s |

Combos that close the gap:

- **Tremor inner (100) + 9 volleys = 253** → kills any 250 in 0.83 s of fire. With
  Locked In, 0.69 s.
- **Tremor inner + 5 volleys = 185** kills Tracer; **outer (60) + 7 volleys = 179** also
  does, so a clipped Tracer still dies.
- **Dart (35) + 13 volleys = 256** kills a 250. **Dart headshot (70) + 11 volleys = 257**
  — the dart is your only reliable crit, so aim it at the head even though the follow-up
  stream can't.
- **14 volleys = 238 leaves a 250 alive at 12 HP.** This is the single most common way
  Sierra loses a won duel: she wins the damage race by 0.09 s and stops firing to reload.
  Never stop at 14; dart instead and the reload disappears.
- 8 crit volleys (272) kill a 250, but her spread and 120 m/s travel make deliberate
  headshot hunting a losing proposition past ~12 m. Aim centre-mass and let hitbox
  height give you free crits at close range.

**Armor halves her.** Armor subtracts 7 per damage instance capped at 50%: an 8.5
pellet takes the cap, so every pellet does **4.25** and a volley does **8.5** into armor.
Shields take full damage. So, full mags into tanks (Role Queue pools, with the +150 tank passive):

| Tank | Pool | Volleys to break | Seconds of pure fire |
|---|---|---|---|
| Ramattra (425 HP + 100 armor) | 525 | ~37 | 3.4 s |
| Mauga (575 HP + 125 armor) | 700 | ~49 | 4.5 s |
| Sigma (350 HP + 250 shield) | 600 | ~36 | 3.3 s |
| Zarya (325 HP + 225 shield) | 550 | ~33 | 3.0 s |
| Winston (425 HP + 200 armor) | 625 | ~49 | 4.5 s |
| Orisa (300 HP + 300 armor) | 600 | ~53 | 4.9 s |
| D.Va (350 HP + 325 armor) | 675 | ~59 | 5.4 s |
| D.Mon (425 HP + 275 armor) | 700 | ~58 | 5.3 s |

That table *is* her matchup chart. A single 40-volley mag (680 raw) only just strips D.Va's
325 armor (38 volleys) and leaves her mech on ~320 health; into Mauga it leaves ~145 of 700. Counterwatch agrees: Mauga is her easiest
matchup at +11.8, D.Mon one of her hardest at +5.3.

Finally, remember there is no DPS-only anti-heal any more: the **global −30% healing
received on non-tanks (−15% on tanks)** applies to everyone. What's specific to Sierra is
*uptime* — the tracking window reapplies it every volley for 3 s through smoke, off-angles
and partial cover, which is why a darted support under Mercy beam still dies inside the
window.

### Macro playstyle

You are the team's **mid-range pressure valve with an escape**, not a sniper and not a
flanker. The formation you want: your tank engaging at 10–15 m, you on a **shallow-to-mid
off-angle** with the drone already deployed behind you, your second DPS holding the
opposite angle. Kajor's analysis of Amadou (NA's highest-ranked Sierra, Champion 2) lands
on exactly this: the drone's two charges let you take **deeper swings than a Sojourn
would**, because the cost of being caught is one button instead of a death.

**First fight**: deploy the drone *before* the first shot is fired, at the retreat
position, not the push position. The 11 s cooldown starts on deploy, so a pre-placed
drone is free tempo — it either becomes an escape or expires and comes back. Open with
poke volleys into the tank to charge ult and perks, not with the dart. Hold Tracking Shot
for the first enemy who commits: her whole punish pattern is reactive.

**Cooldown trading**: Tremor Charge (7 s) is your anti-dive tax; never spend it on a
tank standing in the open. Tracking Shot (10 s) is your execution and your reload — if
you fire it into a full-health tank you have converted a kill button into ~200 chip.
Against a full-health Ramattra or Mauga it *is* correct, because those pools are thin
enough that burn damage forces a support cooldown; against Orisa or D.Mon it's wasted.

**Ult economy**: 2350, and damage into tanks yields **40% less** ult and perk progress.
Her raw 185 DPS means she still charges Trailblazer fast (the devs raised its cost 30% in
April for exactly that reason), but if your entire output goes into an Orisa you are
paying a 40% tax on the slowest-melting tank in the game. Split damage onto supports
whenever the angle exists — that's both faster charge and faster perk levels.

**Won vs lost fights**: after a won fight, do *not* chase with the grapple; you have no
cooldown left to leave with and you are a 250 HP body with a thick hitbox. After a lost
fight, grapple out on the *first* death, not the second — Sierra staggers badly because
her walk speed is a flat 5.5 m/s and the drone doesn't help you regroup unless you
pre-deploy it mid-rotation (deploy forward, grapple, repeat — worth roughly one extra
16 m step per 11 s on the walk back).

Your pick dictates teammates' positioning through the Recon reveal: call the reveal out
loud. A darted, sub-50% support is visible to your whole team for 3.5 s rolling, which is
what turns your chip into someone else's confirm.

### Micro playstyle

**Aim**: this is tracking, not flicking. Two 0.225 m projectiles at 120 m/s means you
lead roughly one body-width at 12 m and closer to three at 25 m. Lead *below* the head,
not at it — crit hitboxes and travel time don't co-operate, and the DPS difference
between a 100%-accurate body stream and an inconsistent crit hunt is enormous in your
favour.

**The core sequence**, in order, with timings:

1. Fire from cover to burn spread down (0.44 s with Tight Grip, 0.75 s without) —
   **start the stream before you have a target in view**, because spread is a function of
   continuous fire, not of hitting anything.
2. Empty most or all of the mag.
3. **Dart at ~5–10 ammo remaining.** 0.3 s to fire, 0.4 s recovery. On hit: full mag,
   min spread, free ammo, +20% fire rate.
4. Stream for the full 3 s. If the target breaks LOS, the stream stops tracking — keep
   the crosshair where they will re-emerge, since the dart's UI mark shows through walls
   (white and large behind cover, red and small in LOS).
5. Tremor Charge as the execute at ≤100 HP, or pre-emptively at their feet if they are
   walking toward you.

**Tremor discipline**: throw it *in front of* a moving target, not at them — the
shockwave travels along the ground at 40 m/s and only reaches 1.75 m high. At chokes,
throw it directly at the enemy instead. Never throw it at a tank's head: above 1.75 m it
deals nothing. Be aware it makes your own follow-up *harder*, not easier — the knockup
adds vertical hitbox jitter. AbbyAZK is right that the "nade sets up your tracking shot"
pitch from the reveal stream doesn't survive contact with the game; use it as a finisher
or a zoning tool.

**Movement tech**: hold the drone key to deploy-and-grapple in one input. Grapple, then
**jump at the apex** — it cancels the grapple early and preserves momentum, launching you
further than the grapple alone and making you much harder to track mid-flight. Two
charges means in-and-out: swing to an off-angle, dart, kill, grapple back. You can fire
the whole time. Tap Interact to delete a drone you don't want to grapple to — there is no
destruction penalty, so there is no reason to keep a drone in a bad spot, and equally no
reason to hold the ability: a deployed drone is a started cooldown.

**Reload discipline**: with 80 ammo and 1.5 s reloads, the discipline is not "reload in
cover" — it's "**dart instead of reloading**". Two full mags back to back with a dart
between them is 40 volleys + 3 free seconds + 40 volleys, with no reload animation at all.

### What to DO

- Deploy the drone on every rotation and before every engage. Free tempo, free escape.
- Dart on an *empty* clip, not a full one.
- Aim the dart at heads (70) and the stream at bodies.
- Open on Mauga, Ramattra, Zarya and Sigma; those pools melt on your timescale.
- Play interiors. Kajor's Blizzard World breakdown via Amadou: you suffer in the long
  approach to the pyramid building and come online *inside* it.
- Call Recon reveals; they are team-wide information, not a personal buff.
- Use Tremor Charge on flankers the instant they commit — 100 damage plus displacement
  wins the Tracer and Genji duels that her gun alone would lose at range.
- Re-press the dart to switch targets when a lower-HP body walks into view.

### What to AVOID

- **Don't duel at 25 m+.** Your projectile is slower than Lifeweaver's thorns; every
  hitscan on the roster beats you at that range and knows it.
- **Don't dart a full-health Orisa or D.Mon.** Armor halves you; you've spent a 10 s
  cooldown to do ~200 to 450.
- Don't stop at 14 volleys on a 250 HP target.
- Don't grapple *into* the fight without an exit charge banked.
- Don't take Medi-Drone into a sniper. Don't take Full Flight on a corridor map.
- Don't believe "Locked In works on the press" — patched 16 June 2026.
- Don't treat her as a flanker because her close range is strong. Kajor's warning is
  precise: having tools to stand your ground up close is not permission to walk forward;
  you push *after* a poke advantage or a support cooldown is spent, not before.
- Don't ult for kills by default. Half the time Trailblazer's value is zoning — forcing
  a scatter that your team converts.

### Matchups

**DPS you beat**: **Torbjörn** (+5.4 for Sierra) — you out-range his turret's
punish and your Tremor clears it off ledges; **Reaper** only while your drone is up,
since Wraith Form removes the mark and a surprise Shadow Step catches you once it is
spent (ChoiceOW); **Bastion** in turret form,
who cannot dodge a dart and dies to a tracked stream. **Mirror Sierra** is a pure
first-dart contest — the one who darts second wins, because the first dart telegraphs a
1.4 s commitment.

**DPS you lose to**: **Genji** (+6.4 against you) is contested: a Sierra guide calls her a soft counter to
Tracer and Genji up close, so he wins only if he Deflects the dart and closes, and loses
if he dives while you still hold Tremor Charge and the dart. When it goes his way,
Deflect eats the dart and Dash resets break the 3 s window.
**Widowmaker** (+5.4) is contested: counterwatch is the only support, and The WatchOver
says to avoid Widow and Ashe into Sierra because she "can spam down those sight lines". **Hanzo** (+3.5) and **Anran** (+3.4, counterwatch rating only) for range and burst
reasons. **Soldier: 76** (+1.7) is a near-coinflip that tips on range: inside 15 m you
win on raw DPS, outside it his hitscan wins. **Sojourn, Cassidy and Emre** are better
generalists — Kajor is blunt that Sierra is not better than any of them, and the honest
answer to "when do I pick Sierra over Sojourn" is: tight maps, low-armor enemy tanks, and
comps where your team can convert reveals.

**Tanks**: easiest are **Mauga (+11.8), Junker Queen (+6.4), Zarya (+6.0), Domina
(+4.4)** — big, low-armor or shield-based pools on your damage type. Hardest by rating are
**D.Mon (+5.3)** and **Winston (+5.1)**: Winston's bubble denies your projectiles, his
beam tracks you automatically and 200 armor halves you; D.Mon's 275 armor plus Power
Barrier (650 HP) simply eats your primary fire. **D.Va** is the real hardest tank despite her −1.4 rating: The WatchOver
calls her "the hardest counter in the entire game" to Sierra, and Kajor and Moreweth agree,
because kill-feed data understates Defense Matrix: she can delete a Tracking Shot,
your whole stream and the Trailblazer bombs in flight.

**Supports who ruin you**: **Moira is her single hardest counter (+6.6)** — Fade strips
the mark outright, her heal output out-paces your chip on a non-darted target, and her
damage orb punishes you for standing still to tighten spread. **Kiriko (+2.1)**: Protection
Suzu cleanses the mark (KarQ) and she has the mobility to break LOS on reaction. **Lifeweaver**
Life Grips a darted teammate behind cover — the mark survives, but line of sight doesn't,
so your free window evaporates.

### Synergies

**Best tank: D.Mon (54.3% paired win rate)** creates the enclosed, LOS-dense fight where
her range weakness stops mattering and her tracking never loses sight of a target.
Reinhardt's shield gives you a cover edge to burn spread against, and Earthshatter plus a
dart is a 3 s execution window on a downed target.

**Best DPS: Torbjörn (55.9%)** — the highest-synergy partner on the board, because his
turret forces enemies to break cover in a predictable direction and your tracking punishes
exactly that. **Symmetra (53.1%)** gives teleporter access to off-angles her 19 m grapple
can't reach.

**Supports**: **Brigitte + Juno** is the pairing Kajor identifies — sustain to hold a
mid-range angle plus speed to take it, letting Sierra burn a low-armor tank early the way
Cassidy does with headshots. **Mercy** is a strong pocket precisely because your DPS is
sustained rather than burst: 185 base becomes 240+ boosted, and with Locked In that's a
full second cut off every 250 HP kill.

**Anti-synergy on your own team**: a second slow-projectile hero (Pharah is mechanically
a great partner but leaves you with zero hitscan on the team, so any enemy Pharah or Echo
goes unanswered) and **Sombra**, whose EMP will destroy your Trailblazer bombs if you ult
into it. Also: playing Sierra *with* a dive tank that abandons the mid-range fight leaves
you alone on an off-angle with no cover partner.

### Maps

**Best (counterwatch, all ranks):** Midtown **50.8%**, Circuit Royal 50.7%,
Blizzard World 50.7%, Numbani 50.7%, Route 66 50.4%.
**Worst:** Aatlis **46.5%**, Busan 48.2%, New Junk City 48.5%.
**By mode:** Escort 49.9% > Hybrid 49.8% > Push 49.5% > Control 48.6% > Flashpoint 48.1%.

There's an apparent contradiction worth resolving: Kajor's Amadou footage argues she
thrives on tight maps like Suravasa and Aatlis, but Aatlis is statistically her worst
map. Both are right about different things. Her **fight geometry** wants tight interiors;
her **map geometry** problem is the long, open, coverless rotations *between* Flashpoint
points, where she walks at 5.5 m/s and gets picked by anything hitscan. Blizzard World is
the cleanest expression of the same rule at a smaller scale — Amadou's own breakdown is
that she struggles in the long open approach and comes online once the fight is inside
the pyramid building.

Concrete geometry: **Blizzard World** second point — the interior balconies around the
Hearthstone building are 16 m drone hops from the ground floor, so you can hold a
high-ground angle, dart, and grapple down through the roof gap when dived. **Circuit
Royal** — grapple the elevator-shaft ledges on second point for an off-angle onto the
payload without exposing yourself to the long first-point sightline, which is Widowmaker
territory you should never contest. **Route 66** — the diner interior and the overpass
beams are both within a single deploy; Tremor Charge down the narrow bridge approach hits
the full 60° cone because the walls prevent spread-out. **King's Row** — first-point
alley and the interior of the second-point building are both ideal; the open statue
courtyard is not. **Control** is her worst mode for a structural reason: capture points
are open rings with high ground on all sides, which is exactly the fight where her
travel-time projectile and 5.5 m/s body are worst. On Busan Sanctuary and Nepal Sanctum,
strongly consider a different hero.

**Push** (New Queen Street, Colosseo, Esperança, Runasapi): take Full Flight and use the
side buildings; the robot's fixed path means Trailblazer down the barrier line is
reliable zoning. **Flashpoint**: play the interiors, use every rotation to leapfrog with
the drone, and do not contest open ground.

### Tricks & tech

- **Grapple-jump launch**: jump during the grapple to cancel it early and keep momentum —
  more distance than the grapple, less predictable arc.
- **Free-ammo cycling**: dart at low ammo, fire the whole 3 s window (no ammo consumed),
  and you emerge with a full 80. mL7 demonstrated the practical version: body-shot a
  Winston to empty, dart, and finish without ever reloading.
- **Look-away tracking**: within ~90° of your crosshair the stream still curves to the
  mark. Track a marked target while watching a flank.
- **Drone as bait**: a 125 HP drone in an obvious spot pulls a Widow shot or a Hanzo
  arrow. There's no destruction penalty, so a drone spent as bait costs you nothing but
  the 11 s you were already paying.
- **Mark cancel**: re-press secondary to strip your own mark and immediately re-dart a
  better target — the cooldown is already running either way.
- **Audio**: her fire volume was reduced 12 May 2026, so she is quieter than she was at
  release. Conversely, the drone deploy is loud and telegraphs your angle — deploy it
  during your team's ult or the tank's engage.
- **Ult angling**: the drone flies at least 2 m above ground and travels diagonally if
  you over-angle it. Aim slightly upward to widen the bomb grid, flat to tighten it.
  Bombs begin ~8 m in front of you and reach ~30 m.
- **Ult denial to know about**: Defense Matrix, Kinetic Grasp and Sombra's EMP all
  neutralise Trailblazer. Check for a D.Va or Sigma before committing 2350.

### Ult usage

Trailblazer is a **1 s-fused, 23-bomb carpet along a fixed line**. Treat it as area
denial that sometimes kills, not as a kill ult that sometimes zones.

Hold it for: (a) enemies locked into a fixed area — **Mauga's Cage Fight is the textbook
case**, since nobody inside the circle can walk out of the bomb line; (b) chokes and
corridors on Suravasa, Aatlis interiors, King's Row alley, Route 66 bridge; (c) breaking
a stalled defensive hold where you need a scatter rather than a pick. Combo it with
**Tremor Charge thrown first** — the knockup lands them back inside the 1 s fuse — and
with Earthshatter or Graviton, where the fuse timing is forgiving enough that you can ult
*after* the CC lands and still catch everyone.

It loses value the moment the enemy has open ground behind them (they simply walk out of
a 1 s fuse), or a Defense Matrix. Bait it out of the enemy's hands by forcing a fight in
a doorway; bait *theirs* by pre-deploying your drone so they see a grapple exit and
hesitate. Charge economy: at 2350 with a 40% tank-damage penalty, the fastest honest route
is darting supports on off-angles, not farming the tank.

### Learning path

Drill in this order:

1. **Spread management.** In the practice range, fire continuously and learn what 0.44 s
   (Tight Grip) feels like. The habit to build: start the stream *before* you peek.
2. **Dart-on-empty.** Train the reflex to press secondary at ~5 ammo instead of R. Until
   this is automatic you are playing at roughly 70% of her output.
3. **Tremor leading.** 40 m/s, 12 m, 1.75 m tall. Throw in front of moving targets, at
   stationary ones at chokes.
4. **Drone pre-deploy and grapple-jump.** Two charges, deploy before the fight starts.

Measurable benchmarks:
- **Weapon accuracy ≥45%** over a session (she's a two-projectile spray hero; below 40%
  you are firing at range you shouldn't be).
- **Tracking Shot hit rate ≥55%** and **≥6 uses per 10 minutes** — under-use is as common
  a failure as missing.
- **Deaths ≤8.0 per 10 minutes** (the tracked damage-role average is 7.8; Sierra's own
  average is 8.0). If you're above 9, you're pushing through chokes without a grapple
  charge.

The plateau is almost universal and almost always the same thing: players who learn her
gun stall at the point where **good opponents simply use cover**. Her win rate falls
from 50.1% in Bronze to 47.5% in Master for exactly this reason — Tracking Shot's 3 s
window and 0.7 s cast are trivially beaten by a half-second of wall. Breaking through
means changing what you're aiming for: stop hunting darts on healthy targets across open
ground, and start using the dart as an **execute on a committed target inside 15 m**,
with the drone already placed for the exit. That is the whole difference between a
metal-rank stomper and a Champion-rank Sierra.

### Sources

- Overwatch Wiki — Sierra: https://overwatch.fandom.com/wiki/Sierra (all kit numbers,
  perk values, balance change log)
- Overwatch Wiki — Pharah (Sierra matchup entry): https://overwatch.fandom.com/wiki/Pharah
- Overwatch Wiki — Hit points / Armor: https://overwatch.fandom.com/wiki/Armor
  (armor −7 per instance capped at 50%; tank health/armor/shield splits)
- Official hero page: https://overwatch.blizzard.com/en-us/heroes/sierra/
- Counterwatch — Sierra hero page (49.4% WR, 174,366 matches, rank curve, map and mode
  win rates, duos): https://www.counterwatch.gg/stats/overwatch/heroes/sierra
- Counterwatch — Sierra counters: https://www.counterwatch.gg/stats/overwatch/counters/sierra
- Counterwatch — Season 4 tier list: https://www.counterwatch.gg/stats/overwatch/tier-list
- owperks.com — Sierra perk pick rates (all ranks and Champion):
  https://owperks.com/en/damages/sierra · https://owperks.com/en/damages/sierra/champion
- Reddit, r/Competitiveoverwatch "Sierra Tech?":
  https://www.reddit.com/r/Competitiveoverwatch/comments/1slm7zy/sierra_tech/
  (source of the now-outdated "Locked In triggers on press" claim)

YouTube transcripts pulled:
- **Kajor** — "How Sierra CHANGES The Meta..." (30 Apr 2026) — Amadou/Champion-2 VOD
  analysis, armor halving, tight-map niche, drone swing depth, ult as zoning
- **Kajor** — "The Problem With Sierra" (6 Aug 2026) — consistency critique, hitscan
  niche comparison, dart cast-delay problem *(auto-captions for this video mis-transcribe
  "Sierra" as other hero names throughout; used only for substance that is unambiguously
  about Sierra)*
- **KarQ** — "Overwatch - EVERY SIERRA ABILITY | Full Breakdown Guide & Tips" (20 Apr
  2026) — frame-level ability breakdown, mark cleansing rules, Tremor height rules
- **AbbyAZK** — "The ONLY SIERRA GUIDE You'll Ever Need!" (21 Apr 2026) — perk reasoning,
  attack/defence VOD review, grenade critique
- **mL7** — "This Sierra Tech is a MUST KNOW" (short) — ammo-free tracking demonstration
- **Emongg** — "How Good Is Overwatch's New DPS Hero Sierra?" — first-impression drone
  mechanics, interact-key drone reset
