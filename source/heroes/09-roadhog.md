## Roadhog

Updated for the 6 Oct 2026 (Season 5) rework.

Bruiser tank, Brawl archetype: pick off exposed targets with Chain Hook, now with a projectile-eating tool for himself and his team. Blizzard's stated goals for the rework were to cut how lethal Chain Hook is on most heroes and to give him Trash Compactor so he can "aid his team as a more traditional Tank would" (patch notes). Pre-rework Counterwatch Season 4 data had him at **46.1% win rate and 7% pick rate**, F tier among tanks; that data predates the rework and there is no post-rework tier data yet.

### Kit: exact numbers

| Component | Value | Notes |
|---|---|---|
| Base health | 600 | +150 in 5v5 Role Queue (750 total, no armor); 6v6 base is 650, no role bonus |
| Bruiser passive | −25% crit damage taken, +20% move speed below 50% HP | 1.5x-headshot weapons (most SMGs/pistols) and ability crits ignore the reduction entirely (wiki); Mauga forced-crits are NOT reduced |
| Tank role passive | −40% ult charge/perk progress from damage or healing done TO Roadhog | applies to enemy healers/dealers gaining less off you |
| **Scrap Gun (primary)** | Each volley fires 2 bursts: each burst is 16 pellets × 4.25 + one 34-dmg center slug (102), so 204 per volley | 12 ammo, 2 ammo per volley (6 volleys), 1.25 volleys/s, 1.75s reload, 100 m/s projectile, 6° spread, falloff 20–35m, headshot x1.5 (ignores enemy Bruiser crit resistance) |
| **Trash Compactor (secondary fire)** | (10s, lasts 2s): absorbs enemy projectiles in front of you for 2s, then fires an explosive whose damage scales with what you absorbed: 75–200 (30% of absorbed damage), 10 impact | 2m inner / 6m outer radius, 50 m/s arcing projectile, knocks enemies back (10.6 m/s) and you a little (3.2 m/s), can damage you. −15% move speed while absorbing. Projectiles only: beams, melee and shockwaves go straight through it (wiki), and hitscan isn't a projectile. It's a channel, so stun, sleep, knockdown or an EMP hack ends it. 11s in 6v6 |
| **Chain Hook** | (6s after the hook ends): 25 impact dmg, 20m max range | Cast 0.1+0.2s. ~0.3s delay after landing before the pull starts; during it there must be **unobstructed head-to-head line of sight** or the target breaks free. Once the pull starts, LOS is no longer checked. Target lands **4.5m** from you (3m before the rework) unless already closer, shifted up to 70° toward wherever you face at pull-start; final stun **0.3s** (0.4s before the rework). The target loses the stun 0.192s after you can fire. Channeled: stun, knockdown, sleep or an EMP hack cancels it instantly. Blocked (not reflected) by Deflect/Javelin Spin. Can hook a self-destructing D.Va mech, RIP-Tire, and Lifeline-carried targets (breaks the tether). Life Grip yanks the target out of an active hook, and if you get Life Gripped mid-cast the hook ends. 7s in 6v6 |
| **Take a Breather** | (meter, lasts up to 2s): heals 200 HP/s, 400 total, −35% damage taken while channeling | Energy meter: costs 50%/s, regens 12.5%/s after a 1.3s delay, 2s lockout between uses. Not a cooldown: Kitsune Rush/CDR does nothing to it. DR is capped at −50% total with other reduction-cap effects. Cast 0.21+0.54s before healing/DR kicks in. Channeled: stun, knockdown, sleep or an EMP hack cancels it. DR still applies under anti-heal (Biotic Grenade, Rampage); the heal does not |
| **Scrap Gun alt-fire** | **Removed 6 Oct 2026** | The 50-dmg ball that burst into shrapnel at range is gone; secondary fire is now Trash Compactor. Old guides that poke with it are out of date |
| **Pig Pen** | **Removed in the 26 Aug 2025 patch** | If an old guide talks about throwing a slow trap to extend the hook combo, that ability does not exist anymore |
| **Whole Hog (ult)** | (lasts 7.5s): 2700 cost, 16 pellets × 7 dmg (2.1 falloff at 30–40m) per shot, 8 shots/s | Transformation ult: you can't be stunned out of it and can still Chain Hook and Take a Breather mid-ult. 960 total pellets, up to 6720 raw damage if every pellet connects. 20° horizontal / 2° vertical spread, 16 m/s knockback, −25% move speed, can't crouch, can't be cancelled, refills Scrap Gun ammo on end. Bullets show red tracers to enemies once it starts, so it is not a surprise past the first half-second |

### Perks

| Tier | Perk | Effect | Take it when |
|---|---|---|---|
| Minor | **Scrap Hook** | Chain Hook hits reload 4 ammo (2 volleys) | Hook-heavy games: it keeps the follow-up volley loaded through repeat engagements. Ammo went from 2 to 4 because each volley now uses 2 ammo (DaVeed Lvl). Kajor and KarQ's "default pick" verdict was on the old kit (provisional: pre-rework source) |
| Minor | **Here, Piggy Piggy** | During Whole Hog, Chain Hook's cooldown is cut by 80% (6s to 1.2s) | When Whole Hog is your fight-winning ult: you can hook several targets into the cone in one ult. DaVeed Lvl (BlizzCon build) thinks it "might be the best" minor |
| Major | **Hogdrogen Exposure** | Take a Breather also heals allies within 10m for 50% of its healing (wiki box still lists 75/s) | Vs dive/poke comps where your team is spread and taking chip damage. Allies still get the heal while YOU are under anti-heal (wiki), so Ana's nade on you doesn't switch it off |
| Major | **Toxic Exhaust** | Enemies in front of you while Trash Compactor is active are slowed 30% and take 20 dmg/s | Brawls where enemies stand in front of you (dive, close-range tanks). DaVeed Lvl (BlizzCon build) calls it maybe the best 5v5 major |

Shrapnel Launcher and Pulled Pork were removed in the rework. Jumbin chose Hogdrogen Exposure in Kajor's reviewed match (pre-rework) to give his team more healing.

### Macro playstyle

Roadhog still has no barrier, so playing him as a frontline soaker (standing in the doorway taking damage) donates ult charge: every point he takes and heals back feeds the enemy. What changed is Trash Compactor (10s, lasts 2s): for 2s every 10s he eats projectiles in front of him, and Blizzard pitches it as "a valuable space-making tool that enables Roadhog to protect himself and teammates" (dev panel). Stylosa calls it "basically Defense Matrix" for Hog. It does nothing to hitscan or beams, so against Soldier, Cassidy, Widowmaker, Zarya or Moira you are still the big target with no block. First-fight setup: hold an off-angle near your supports, where you see flanks and can step in front of a projectile push (provisional: pre-rework source for the off-angle).

Kajor's 2025 guide (pre-rework) said the only thing between Hog and a bad trade is Take a Breather, so push decisively and hug corners and cover hard enough to duck into Breather the instant something turns. That still holds against hitscan. Against projectile heroes you now have a second defensive button, so you can hold a corner a little longer. His "budget Sigma" framing (spam, threaten and mark ranged DPS from a safe distance with Chain Hook instead of soloing flanks) fits the rework even better, since Compactor works like a short Kinetic Grasp against projectiles (provisional: pre-rework source). Your thickness and point-blank damage still let you bully enemy tanks up close, but that's a bonus.

Cooldown economy across a fight cycle: Chain Hook (6s after the hook ends), Trash Compactor (10s) and Take a Breather (meter, lasts up to 2s) are three separate resources. The loop is hook a target → both bursts into whoever's exposed → Compactor the return fire if it's projectiles → break LOS and Breather while hook recharges. Against dive, never have hook and Breather down at once; Compactor only covers you if their damage is projectiles.

Ult economy: Whole Hog (lasts 7.5s) telegraphs itself (red tracers) within half a second, so its value is zone denial and peel: knock a diver off your support, clear a chokepoint, or punish a team clumped on payload/point. With Here, Piggy Piggy it also becomes a hook-spam window (1.2s hook during the ult). Track the enemy tank's ult the way any tank should.

Play a won fight by chasing picks with hook rather than pushing space you can't hold. Play a lost fight by disengaging while Breather still has energy. Your only movement besides walking is the small self-knockback from your own Compactor blast, which creators used to launch themselves upward (SaltyPhish, DaVeed Lvl, BlizzCon build); the +20% speed below half HP from Bruiser doesn't make up for having no dash or leap.

Kajor's dive-matchup framework for Hog ("the Spar framework", pre-rework) runs in four phases: **(1) prevent**: poke the enemy dive tank (Winston, D.Va, Wrecking Ball, Doomfist) with Scrap Gun and fish for hooks before they commit; **(2) absorb**: if the dive lands, soak it with Take a Breather rather than out-damaging it; **(3) hook stragglers**: hook anyone who gets isolated during the dive; **(4) rotate up**: once their engage cooldowns (bubble, Piledriver, Rocket Punch) are spent, rotate forward. Run them in order (provisional: pre-rework source).

Against poke/brawl tanks (Sigma, Zarya, Junker Queen, Orisa, Reinhardt, Ramattra) Kajor's approach: soften the enemy tank with Scrap Gun from range (falloff now starts at 20m), but your real job is marking and threatening the squishies behind them, the way a Sigma uses Hyperspheres. Don't fixate on the tank duel or on countering their ult, since Hog has no hard answer to most of them (provisional: pre-rework source).

### Micro playstyle

The hook follow-up is still the core skill check, but it is a pick tool now. Sequence: hook lands → ~0.3s delay (keep LOS) → pull, target lands 4.5m out with a 0.3s final stun → fire a volley center mass (both bursts) → quick melee. You can fire the moment the chain returns and the target's stun ends 0.192s later, so the first burst has to go out immediately. Blizzard says the gap between the two bursts is there so the target can use a reactive ability to escape, and that the spray lands farther from you, "making it more difficult to secure kills on full health heroes" (dev panel).

Damage on paper: hook (25) + full volley (204) + quick melee (40) = 269 raw, which beats 250 HP only if nearly every pellet of both bursts lands and the target doesn't use anything in the gap. Stylosa (BlizzCon build) thinks hook + volley + melee still kills a 250 HP hero; SaltyPhish (BlizzCon build) found hooks did "like half damage" and his one quick kill was a low-health Widowmaker. Treat 250 HP kills as possible, not routine. Tracer (175) and Widowmaker (225) are the targets the full combo kills even without the melee if the volley lands. Against Fortify, Iron Clad, Deflect timing or reduction-cap stacking, budget a second volley.

Trash Compactor (10s, lasts 2s) timing: press it when projectiles are coming at your face, a) Ana's Sleep Dart (14s, lasts up to 5s, 3.5s on tanks) or Biotic Grenade (12s, lasts 3s) aimed at you (DaVeed Lvl, Stylosa, BlizzCon build), b) Junkrat or Pharah spam into your team, c) a projectile DPS dueling you. It only absorbs what's in front of you, so face the threat and stand between it and your backline. You walk 15% slower while it's up. The return explosive does 75–200 with a 6m radius, so throw it into a clump or onto the tank-plus-support pair rather than a lone dodging target. With Toxic Exhaust, walk the active Compactor into enemies in front of you for the 30% slow.

Take a Breather (meter, lasts up to 2s) is shorter and burstier now: 400 HP over 2s, then a 2s lockout. Start it the instant you break line of sight, because the 0.21+0.54s cast delay before heal and DR means starting at 15% HP is often a death sentence.

Aim discipline: crosshair on center mass for the follow-up; the 34-dmg center slug and the tighter 6° spread reward centered hits. On Whole Hog, corner enemies against walls: knockback with nowhere to go keeps them in your cone for the full 7.5s.

### What to DO

- Hold hook for isolated targets: supports out of position, divers mid-commit, anyone who's lost their escape cooldown.
- Save Trash Compactor for projectiles aimed at you or your team (Sleep Dart, Biotic Grenade, rocket and grenade spam), then throw the explosive into a clump.
- Take a Breather the instant you break line of sight, not when you're already critical.
- Track the enemy tank's ultimate charge and pre-fire Whole Hog into clumped enemies before a big CC ult lands, rather than saving it as a kill tool.
- Bait cooldowns with a fake hook wind-up/retreat against comps that hold escape tools (Blink, Recall, Grappling Hook) to dodge your real hook.
- Reposition between shots: your hitbox is enormous and you have no mobility, so standing still is a death sentence against any hitscan DPS.

### What to AVOID

- Do NOT play him like a frontline barrier tank. Compactor blocks projectiles for 2s every 10s; the rest of the time you have nothing, and tanking damage feeds enemy ult charge (role passive only cuts it by 40%).
- Do NOT assume hook = kill. Blizzard tuned the rework specifically against that: the target lands 4.5m out, the stun is 0.3s, and the volley comes in two bursts with a gap. Whiffing the follow-up with no backup plan gets you killed in the open.
- Do NOT pop Trash Compactor into hitscan or beams (Soldier, Cassidy, Widowmaker, Zarya, Moira, Winston): it absorbs nothing and slows you 15%.
- Do NOT hook into a barrier or Deflect without a read: Reinhardt's Barrier Field, Sigma's Experimental Barrier, Ramattra's Void Barrier and Orisa's Javelin Spin block it outright and waste a 6s cooldown.
- Do NOT Take a Breather in the open against burst DPS (Widowmaker, Hanzo, Ashe headshots): the DR doesn't start until after the cast delay and you're standing still.
- Do NOT let Chain Hook and Take a Breather both be down at once against dive: you have no answer to a diver landing on you.

### Matchups vs every relevant tank

No post-rework matchup data exists yet; every verdict below comes from pre-rework sources and keeps only reasons that still apply to the new kit.

| Tank | Verdict | Why |
|---|---|---|
| D.Va | Unfavored, situational (provisional: pre-rework source) | Chain Hook ignores Defense Matrix, but D.Va can play around you and harass your team instead of taking the duel. Point-blank is still where Scrap Gun wants her if she commits. |
| Doomfist | Favored, situational (provisional: pre-rework source) | Chain Hook can pull him out of his engagement, but the matchup flips when your backline is a Lúcio or Kiriko rather than a Zenyatta: the Doom can then whittle you down and skirmish for a trigger (Kajor). Rocket Punch can interrupt Take a Breather; watch for hazards. |
| Junker Queen | Even/slightly unfavored (provisional: pre-rework source) | Her low-spread Scattergun crits your huge hitbox constantly, and Rampage's wound shuts off Take a Breather's healing (the DR still works), but Chain Hook interrupts Rampage outright, so timing the hook on her cast is your out |
| Orisa | Unfavored (provisional: pre-rework source) | Javelin Spin blocks Chain Hook entirely; Fortify no-sells your crits; Energy Javelin can interrupt Take a Breather and knock you into hazards. You out-damage her only once Fortify is down |
| Ramattra | Favored, situational (provisional: pre-rework source) | Chain Hook goes through once Void Barrier is spent and he has no CC to stop hook or Take a Breather, so wait for the barrier first; once he transforms to Nemesis he's a giant target that eats every pellet. He holds space better than you if he keeps the barrier for the hook (Kajor) |
| Reinhardt | Situational (provisional: pre-rework source) | He out-brawls Roadhog head-on, but you can avoid the duel and threaten targets around Barrier Field. His huge hitbox remains vulnerable after the barrier drops. |
| Roadhog mirror | First hook usually wins the trade (provisional: pre-rework source) | The pulled Hog can hook back after taking the volley. With the 0.3s stun, 4.5m landing spot and two-burst volley, the hooked Hog now has more time to Breather or Compactor, so land yours from an angle they don't expect |
| Sigma | Even (provisional: pre-rework source) | Not a counter either way (Kajor, Emongg): Experimental Barrier or Accretion on the hook timing kills most of your value and Accretion interrupts Take a Breather, but Kinetic Grasp can't stop Chain Hook; a Roadhog who never commits a hook just trades poke |
| Winston | Favored, situational (provisional: pre-rework source) | Chain Hook punishes a Winston who engages in range, but he can reduce its value by ignoring you and diving your backline instead. His Tesla Cannon is a beam, so Trash Compactor does nothing against it. |
| Wrecking Ball | Favored (provisional: pre-rework source) | Massive hitbox eats full pellet spreads on hook-pull and in Whole Hog. Respect his Minefield: you're the biggest target on the field for it |
| Zarya | Unfavored (provisional: pre-rework source) | Her bubbles block both Scrap Gun and Chain Hook and feed her charge; her beam goes straight through Trash Compactor (wiki: beams pierce it). Only punishable when her barriers are on cooldown |
| Mauga | Unfavored (provisional: pre-rework source) | Cardiac Overdrive self-heal plus sustained dual-gun DPS out-races your Take a Breather in extended trades. Hooking him drags him exactly where he wants to be, so don't, except to cancel Cage Fight mid-cast. Win via picks, not attrition |
| Hazard | Unfavored, situational (provisional: pre-rework source) | His armor halves your pellet damage while he deals full damage back, and a hooked Hazard usually wins the trade. Violent Leap lets him go around you; avoid hooking him into your backline. |
| D.Mon | Favored (provisional: pre-rework source) | Big mech hitbox eats full pellet spreads; Call Mech's bootup window (transform + first-person delay) is a hard punish window for a hook. Only once her Power Barrier is down: a raised shield eats Chain Hook from the front (Cyx), so shoot the barrier first and hook her from the side. |
| Domina | Favored, situational (provisional: pre-rework source) | Her curved Barrier Array blocks Chain Hook like any other barrier while intact, but it's built from 27 individually-destructible 225 HP segments: break one piece with Scrap Gun and the hook goes through the gap to whoever's behind it. Domina's own strategy content (KarQ) flags this as a known weakness in her kit |

### Enemy DPS/support threats

- **Zenyatta / Ana**: the two most banned heroes against Hog per mL7 (provisional: pre-rework source). Orb of Discord melts your HP pool, Sleep Dart cancels your combo mid-execution, and Biotic Grenade shuts off Take a Breather's healing (its DR still works). New counterplay: Trash Compactor can eat the dart and the nade if you face them when they're thrown (DaVeed Lvl, Stylosa, BlizzCon build). Otherwise force them out of position before you commit the hook.
- **Kiriko**: Protection Suzu cleanses your hook target and removes anti-heal/CC from herself; Kitsune Rush sharply raises her team's DPS on you, and community clips showed stacked attack-speed perks deleting Roadhog in ~1.5s. Bait Suzu with a fake commit before the real hook (provisional: pre-rework source).
- **Sombra (now a support)**: Hack was removed in the rework, so she can no longer lock you out on demand. Her Cyberspace (12s, zone lasts 3s) weakens enemies inside it: their damage and healing output are halved (patch notes), so walk out of the zone before you trade or Breather. EMP still hacks everyone hit for 3s, which cancels hook, Breather and Compactor channels.
- **Bastion, Baptiste, Lúcio**: Counterwatch's pre-rework counter data listed these three as Roadhog's top statistical counters (provisional: pre-rework source). Bastion's is Counterwatch-only, since Kajor shows Roadhog thriving into cat Bastion comps; Baptiste's Immortality Field turns your hook picks into wasted cooldowns; Lúcio's mobility makes him nearly unhookable while chip-healing through your damage.
- **Junkrat**: your huge hitbox eats grenade damage, but his grenades are projectiles, so Trash Compactor can swallow a volley and throw 30% of it back (up to 200). Steel Trap still locks you in place for a follow-up if Take a Breather isn't ready.
- **Ranged/poke opponents generally**: creators coach holding roughly 14-15m against you. Symmetra's NerdBrain says the extra distance cuts how many Scrap Gun pellets (especially head-hitbox pellets) connect, and Freja's Asydix keeps 15m "in case you think he has hook" (provisional: pre-rework source). An opponent holding that distance has made themselves a poke target; close through cover or a flank angle rather than chasing them in the open.

### Synergies

- **Ana**: Biotic Grenade on a target you're about to hook blocks all healing on them for 3s; Nano Boost adds damage and damage reduction during the hook follow-up, which matters more now that the unboosted combo often leaves a 250 HP target alive (provisional: pre-rework source).
- **Mercy**: Damage Boost on you makes the hook follow-up far more likely to finish a 250 HP target, which the unboosted combo often leaves alive (provisional: pre-rework source).
- **Zenyatta**: Discord Orb on your hook target increases the damage they take and improves your follow-up.
- **Baptiste**: Amplification Matrix doubles Whole Hog's damage; an amp'd Whole Hog into a clumped team is close to a full wipe (provisional: pre-rework source).
- **Anti-synergy**: avoid pairing with another pick-oriented, no-peel DPS (a double flank like Genji + Tracer): nobody on your team holds space while you're both hunting kills, and you get dove for it.

### Maps

Best maps favor tight corridors and off-angles where hook sightlines are short but LOS-breaks are close by: **King's Row** (second point choke, upstairs balcony hook angles), **Eichenwalde** (bridge chokepoint, castle interior corners for LOS management), **Hollywood** (studio interior flank routes) (provisional: pre-rework source). Worst maps are wide-open Escort/Push maps with long sightlines that let hitscan DPS punish your hitbox before you close to hook range: **Circuit Royal**, **Havana**, **Route 66**. There is no long-range perk anymore (Shrapnel Launcher was removed), so on these maps stay near cover and play for close-range fights.

Per mode: on **Control** points with center chokes (Busan MEKA Base, Ilios Well: the hole in the floor is a free kill if you hook someone into it), Roadhog thrives on defense holding the doorway from an angle. On **Escort/Hybrid**, play second-point defense where corridors compress the fight; avoid first-point pushes on wide-open maps where you have no cover to combo from. On **Push**, use hook to peel the robot's escort off when it's contested, since you can't out-brawl a full team alone. On **Flashpoint** (New Junk City, Suravasa, Aatlis), building interiors and short sightlines favor hook. No corpus coverage yet for the new Escort map Grímsvötn.

### Tricks & tech

- Chain Hook pulls the target toward where Roadhog is *facing when the pull starts*, not when it was thrown: rotate to redirect a target into your team or off a ledge.
- Hooking a target into a pit (Ilios Well, Oasis University center) is an instant kill or forces a long walk back even if your follow-up whiffs.
- You can hook Junkrat's RIP-Tire and D.Va's Self-Destruct to yank them off target: pull the mech/tire away from your team into open space before it detonates.
- Life Grip hard-counters a committed hook: a Lifeweaver pulling his ally out mid-hook means you get nothing and your cooldown is still spent.
- Trash Compactor self-boop: the explosive knocks you back too, and creators used it to launch themselves upward like a rocket jump (SaltyPhish, DaVeed Lvl, BlizzCon build). The blast also boops enemies away from your crosshair, so follow the target with your aim.
- SaltyPhish found he could fire the Compactor ball before the 2s ran out (BlizzCon build; unconfirmed on live).
- Any damage that would kill a hooked target on hook impact returns the chain instantly without the usual hold, which tells you whether the hook got a kill or just a pull.
- **"Ultimate slingshot" (One_HookPR):** hook a target, then fire Whole Hog just before they reach you; the knockback breaks the hook's hold and throws the target backward through your cone. With Here, Piggy Piggy you get the hook back 1.2s later and can do it again (provisional: pre-rework source for the slingshot).
- Tempo rule (One_HookPR): let Chain Hook's availability set your aggression. Hook up, play aggressive and look for picks; hook down, play near cover and bait cooldowns until it's back.

### Ult usage

Whole Hog (lasts 7.5s) costs 2700 (the role passive cuts the charge anyone earns from damage and healing on a tank by 40%, so your charge comes faster off squishies than off the enemy tank). The tracers are visible almost immediately, so its value is forced disengagement and zone denial: split a team pushing a choke, clear a point/payload contest, or knock people apart before an enemy grouping ult (Graviton Surge, Earthshatter, Terra Surge) lands. With Here, Piggy Piggy, Chain Hook drops to 1.2s during the ult, so you can drag several targets into the cone one after another (DaVeed Lvl: "the chain hook is the scariest ability"). Hold it when your team has no follow-up; it loses most of its value fired into open space with nothing to push people into.

### Learning path

1. **Drill the hook follow-up** in the practice range on a stationary bot, then a moving one: the goal is the first burst going out under 0.2s after the chain returns, and the second burst landing too.
2. **Benchmark 1**: land Chain Hook on a moving target from max range (20m) at least 60% of the time in a training session.
3. **Benchmark 2**: confirm kills on 200 HP heroes with hook + full volley + melee without needing a second volley.
4. **Benchmark 3**: in real games, press Trash Compactor on at least one Sleep Dart or Biotic Grenade per match, facing it, and throw the explosive into two or more enemies.
5. **Benchmark 4**: survive full engagements without using Take a Breather in the open against visible hitscan.
6. Common plateau: Hog players who learned him before the 2024 and 2026 reworks keep expecting the hook alone to threaten a kill. Treat the hook as a displacement and pick tool and you win more fights.

### Sources

- source/patch_notes/README.md: Season 5 Roadhog rework (Scrap Gun, Trash Compactor, Chain Hook, Take a Breather, perks), developer comments
- overwatch.fandom.com/wiki/Roadhog (weirdgloop mirror, edited 6 Oct 2026): ability numbers, Trash Compactor keywords (negates projectiles, pierced by melee/beam/shockwave, channel), Chain Hook and Breather details, perk values
- overwatch.fandom.com/wiki/Hit_points: base health (600 base, +150 Role Queue = 750; 650 in 6v6)
- YouTube: BlizzCon 2026 Sombra & Roadhog rework panel, RJZWqEG_ql8: developer intent for the two-burst Scrap Gun, hook lethality and Trash Compactor
- YouTube: "ROADHOG REWORK IS HERE" (DaVeed Lvl, 2026-09-13, BlizzCon build), _3av5LNNU_w: Compactor vs Ana, self-launch, perk takes
- YouTube: "I Played The NEW Roadhog Rework in Overwatch!" (SaltyPhishLIVE, 2026-09-14, BlizzCon build), eCZsVgaxBG0: hook damage, rocket jump, boop
- YouTube: "Sombra Support and Roadhog Reworks, What is Overwatch Cooking?" (Stylosa), sy-dQJQbf8I: "basically defense matrix", eats sleep/nade, hook + volley + melee
- counterwatch.gg/stats/overwatch/tier-list and /counters/roadhog: Season 4 (pre-rework) win rate and statistical counters
- YouTube: "Who are the BEST & WORST Heroes for Season 4?" (KarQ Archives, Sept 2026); "Overwatch Season 4 META Tier List" (mL7, Aug 2026); "Overwatch Season 4 Tier List" (Kajor, Aug 2026): all pre-rework
- YouTube: "D.Mon is COUNTERED by ROADHOG!" (Cyx): live matchup commentary vs D.Mon (pre-rework)
- YouTube: "How To Play EVERY TANK In Overwatch 2 (2025 Edition)" (Kajor), https://youtu.be/ATQ-PekLtP0: pre-rework identity framing, "budget Sigma", four-phase dive framework, poke-tank approach
- YouTube: "Ultimate Roadhog Guide - Gamesense and Fundamentals" (One_HookPR, Top 500 Roadhog OTP), https://youtu.be/WSDudsje4Fg: pre-rework hook discipline, ultimate slingshot, hook-state tempo rule
- r/Competitiveoverwatch: thread discussion on the 2025 Roadhog rework/reception (pre-rework)
