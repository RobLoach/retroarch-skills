# Sonic The Hedgehog: zone 1, Green Hill

Green Hill is the first zone in play order.
In memory it is zone `00` (`fe11`). On the
[level select](level-select.md) its acts are items 0 to 2.

Act 1 has a tested route, call by call. Acts 2 and 3 and the boss were
each cleared once with no life lost, and are notes on what worked, not a
route: each was played once, with detours and retries, and the moving
platforms in Act 2 were met at whatever point of their cycle the detours
left them. Check `x` in each reply, and `checkpoint` before every list.

HOPS and CLIMB are the two lists in [SKILL.md](../SKILL.md#playing) (Hop
along; Run and climb), written out under Act 1 below. "Right held" is
`INPUT set 1 right 1`.

## Act 1

From the start of the act (X 80, right after Setup), with the `WATCH` line in
[SKILL.md](../SKILL.md#memory) set. These calls cleared the act from a fresh
boot on `genesis_plus_gx_libretro` with no hit, ending with 43 rings. Calls
2 to 7 were played from two separate boots and answered the same both
times; the rest were played once. Check `x` in each reply against the
number given before sending the next.

On `blastem_libretro` the twelve calls answered with the same numbers, to
the signpost with 43 rings. On `picodrive_libretro` call 2 answered the
same but call 3 ended at X 1888 with 7 rings, and the numbers after it
don't apply: why was not found. There, HOPS sent while Sonic kept moving,
call 10's run-up when he stalled on the loop's ramp at X 5539, then CLIMB
twice, cleared the act with no hit and 45 rings.

The two lists it repeats:

- **HOPS**:
  `checkpoint; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; stop d025 != 2; stop fe1f == 0`
- **CLIMB**:
  `checkpoint; until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0; until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0; until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0; stop d025 != 2; stop fe1f == 0`

| # | Call | Ends at |
| - | ---- | ------- |
| 1 | `INPUT set 1 right 1` | |
| 2 | `STEPS checkpoint; until d009:d008 >= 640; press 1 b 30; until d023 & 2 == 0; until d009:d008 >= 1040; stop d025 != 2; stop fe1f == 0` | X 1041, 244 frames. The jump clears the Motobug walking in from X 800 |
| 3 | `STEPS` HOPS | X 1788, 8 rings, sliding back (`xv` 65128) in the dip before a steep ramp. Crosses the Chopper bridge |
| 4 | `INPUT release` | |
| 5 | `STEPS checkpoint; press 1 left 50; press 1 right 170; stop d025 != 2` | X 2165, pushing the first Crabmeat ledge |
| 6 | `INPUT set 1 right 1` | |
| 7 | `STEPS` HOPS | X 3895, 13 rings, pushing the side of the spikes at X 3926. Passes two Crabmeats, two Choppers, a rock and a spring |
| 8 | `STEPS` HOPS, with its first `press 1 b 30` made `press 1 b 7` | X 5567, 30 rings, stopped on the ramp into the loop. The short jump lands on the spring at X 3968, between two sets of spikes, which throws Sonic over the second |
| 9 | `INPUT release` | |
| 10 | `STEPS checkpoint; press 1 left 90; press 1 right 380; stop d025 != 2; stop fe1f == 0; stop d009:d008 >= 6000` | X 6005, 33 rings, at top speed past the loop |
| 11 | `INPUT set 1 right 1` | |
| 12 | `STEPS` CLIMB, sent again when it answers `waiting` | First reply `waiting` at X 9477; the second stops on `fe1f == 0` at X 9573, the signpost passed |

Then `STEPS until fe10 != 0; until f601 == 12; until fe1f == 1`, twice,
waits out the tally and loads Act 2.

What went wrong off this route:

- Running straight on with no jump at X 640 walks into the Motobug: with no
  rings yet, that is a death.
- CLIMB in place of HOPS after the spring (call 8) jumped a step onto spikes
  at X 4660.
- A second HOPS from X 5516 slid back down the loop's ramp. The loop needs
  the run-up of call 10, with no jump.
- In call 10, `left 150` from X 5567 rolled back to X 4777 into a badnik.
  From the foot of the ramp (X 5486) `left 150` cleared the loop and
  `left 70` slid back.
- Backing up 50 frames (call 5) cleared the ramp at X 1880.

## Act 2

Starts at X 80; the right boundary (`f72b:f72a`) is 7871.

| From X | What worked | Ends at |
| ------ | ----------- | ------- |
| 80 | Right held; CLIMB with `stop d009:d008 >= 1150` added | X 1150 |
| 1150 | A Chopper leaps at X 1408. With its record at `dac0`: `until dac9:dac8 - d009:d008 <= 110; press 1 b 30; until d023 & 2 == 0`, then CLIMB's steps, with `stop becomes d03e != 0` | X 2392, footing lost on a ramp |
| 2392 | `INPUT release`; `press 1 left 120; press 1 right 400` with `stop becomes d023 & 0x20 != 0` | X 2453, pushing a step |
| 2453 | Right held; HOPS. CLIMB here was hurt at X 2645 | X 3521, stalled on the loop's ramp |
| 3521 | `INPUT release`; `press 1 left 90; press 1 right 380` with `stop d009:d008 >= 3900` | X 3900, past the loop |
| 3900 | `press 1 right 60` | X 4053, pushing a rock. A monitor at X 3956, behind, holds invincibility |
| 4053 | The pits: see below | X 4796 |
| 4796 | The lamppost at X 4874 (`fe31` becomes `01`). Right held; `until d009:d008 >= 4915; press 1 b 30; until d023 & 2 == 0` | X 5262. The ledge ends at about X 4950 and spikes sit at X 5090: jumping at 4960 was too late |
| 5262 | HOPS, sent until X 7200. CLIMB here was hurt at X 5400 | X 7200 |
| 7200 | CLIMB | `fe1f` turns `00` at X 8032, 35 rings |

**The pits, X 4160 to 4760.** `f72f:f72e` is 512 here (768 at the
start of the act, 512 from about X 3950), and a fall is a
death: Sonic died twice holding 16 rings, at Y 732. The ledge ends at about X 4160. A platform (type `18`) at X 4256
moves up and down between about Y 617 and 700; a small island of ground
runs from about X 4400 to 4490 at Y 620; two more platforms hang at X 4576
and 4704; land starts again at about X 4790. Spikes lie below at X 4192,
4320, 4512 and 4640. What crossed it:

1. From pushing the rock at X 4053, `press 1 right+b 12` hops onto it. Walk
   off and brake to a stand at about X 4148.
2. `press 1 right+b 30; until d023 & 2 == 0` lands on the platform, at
   X 4262. `d023 & 8` is set while Sonic stands on it.
3. `INPUT set 1 left 1` until `x` is 4238 or less, for a run-up on the
   platform. Then right held, and
   `until d009:d008 >= 4274; press 1 b 30; until d023 & 2 == 0` lands on
   the island at X 4466, moving at `xv` 1375.
4. At once, `press 1 b 30; until d023 & 2 == 0`: the jump clears both
   further platforms and lands at X 4796.

Put `stop d00d:d00c - f72f:f72e >= 200` on each of these. Jumping off the
first platform from within 7 pixels of its edge at speed did not register.

## Act 3

Starts at X 80; the right boundary is 10592 until the boss is beaten.

| From X | What worked | Ends at |
| ------ | ----------- | ------- |
| 80 | Right held; HOPS, sent until it stops moving on | X 2101, against a wall too high to jump |
| 2101 | A yellow spring (type `41`) stands at X 1984 on a ledge to the left. `INPUT release`; `press 1 left 30; press 1 left+b 30; until d023 & 2 == 0` lands on the ledge at X 2011, against the spring's side. `press 1 left+b 8; until d023 & 2 == 0` with `stop d013 == 246` puts Sonic on it. As the stop fires, right held and `until d023 & 2 == 0` | X 2163, on top of the wall |
| 2163 | HOPS, three times | X 3674, 5013, then 7186 |
| 7186 | HOPS again runs into breakable walls (type `3C`) at X 7504, 7568, 7600 and 7632 and stops at X 7477. Go back left of the steps at X 6997 and 7093, come forward jumping each (`press 1 right+b 30; press 1 right 300`) so that `xv` is 1536 by X 7410, then with nothing held `press 1 down 4; run 60` | X 7680, through all four |
| 7680 | Right held; HOPS, sent until X 10153. It touches the lamppost (`fe31` becomes `04`) | X 10153 |
| 10153 | Run right | `f7ab` turns `01` at X 10752: the boss |

The lamppost touched on the way is at X 9896. After a death at the boss
Sonic came back there with 0 rings where it had saved 29, so it makes a
retry harder: go back with a rollback or a save instead of dying.

## The boss

The boss hovers at about Y 800, drifting between X 10720 and 10783, and
swings a wrecking ball on a chain below it. Its three records (type `3D`)
were at `d900`, `d940` and `d980`, and the ball (type `48`) at `db00`;
objects load into the first free record, so read the records from `d800`
to confirm before using these addresses:

- `d920`: hits left, from 8.
- `d909:d908`, `d90d:d90c`: the boss's X and Y.
- `db09:db08`, `db0d:db0c`: the ball's X and Y. It swings about 96 pixels
  either side of the boss, on a cycle of about 195 frames.

Two platforms (type `18`) hang at X 10624 and 10880, Y 896. The arena's
walls hold Sonic between about X 10608 and 10888. A jump from the ground
doesn't reach the boss; a jump from a platform does. The ball sweeps each
platform at the end of its swing and the ground under the boss in between,
so stand in a ground corner until the ball has come to that side and
started back, jump to the platform, and jump at the boss from there.

One call a hit, from alternate sides, with `N` the hits left before it.
With nothing held:

From the right:

```
checkpoint; press 1 right 110; until db09:db08 - d909:d908 >= 85; until db09:db08 - d909:d908 <= 40; press 1 b 30; until d023 & 2 == 0; press 1 left 30; press 1 right 3; until d009:d008 - d909:d908 <= 112; press 1 left+b 30; until d023 & 2 == 0; stop d025 != 2; stop d920 < N
```

From the left:

```
checkpoint; press 1 left 110; until db09:db08 - d909:d908 <= -85; until db09:db08 - d909:d908 >= -40; press 1 b 30; until d023 & 2 == 0; press 1 right 30; press 1 left 3; until d909:d908 - d009:d008 <= 112; press 1 right+b 30; until d023 & 2 == 0; stop d025 != 2; stop d920 < N
```

On entering the arena, `press 1 left 70` first, then the list from the
left. The hits landed with Sonic at about (10689, 798) from the left and
(10814, 787) from the right. Eight hits this way took no damage. Before
this cycle was found, jumping in from the ground or waiting on a platform
was hurt by the ball every time.

Queued, the same lists work with `queue: on`, and `until d920 < N` as the
last step in place of the stop.

After the eighth hit `f7a6` is `01` and the right boundary moves on. With
right held, Sonic pushes against the capsule (type `3E`, X 11104) at X
11061; `press 1 b 30` lands on its button. `fe1f` and `f7ab` turn `00` and
`f7a6` `02`. Marble Zone Act 1 (`fe11` `02`) is ready about 1,070 frames
later, with Sonic at X 48.

## Monitors

Read and broken by flying in [debug mode](level-select.md); how to reach
each on foot was not worked out. Act 2 was not scanned, beyond the
invincibility at X 3956.

| Act | X | Y | Holds |
| --- | - | - | ----- |
| 1 | 584 | 849 | 10 rings |
| 1 | 1494 | 800 | Invincibility (read, not broken) |
| 1 | 5504 | 497 | Shield, on top of the loop |
| 3 | 848 | 520 | Shield (read, not broken) |
| 3 | 2852 | 544 | Speed shoes |
| 3 | 4228 | 752 | A life |

Act 1 also has ring monitors at X 4800 to 4900 and X 8776 to 9012, and
another invincibility at X 4896, Y 816.

## From a published walkthrough

These tips were not checked in the game
except where a line says "tested". They give no positions, so each still
has to be found in memory before a list can use it.

- Act 1: invincibility is hidden in the second tree past the first bridge.
  A spring on a cliff leads to an upper route over the collapsing ledges.
  Moving platforms above the lamppost reach a shield on top of the loop
  (tested: it is there, at X 5504, Y 497; the way up was not).
- Act 2: a shield sits in a tree before the swinging platform, and
  invincibility in a tree after the loop (tested: the monitor at X 3956),
  which helps over the moving platforms and spike pits.
- Act 3: invincibility in the second tree helps over the first spike pit.
  A spring passes the first wall (tested). After the loop, a red spring and
  steering left in the air lands on top of the loop for a life. Then a
  turning spiked log to walk in step with, a wall to roll through (tested)
  and a swinging platform over spikes.
- Boss: wait under a platform, out of the ball's reach, and jump from the
  platform when the ball swings away. The tested cycle is in
  The boss, above.
