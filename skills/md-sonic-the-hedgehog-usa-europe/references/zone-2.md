# Sonic The Hedgehog: zone 2, Marble

Marble is the second zone in play order.
In memory it is zone `02` (`fe11`). On the
[level select](level-select.md) its acts are items 6 to 8.

## Act 1

Cleared once, from the start to the signpost at X 6244, with 29 rings and
no life lost on the line that was kept. It took many tries and rollbacks:
Sonic was crushed once, fell in lava four times and was hit by a bat
twice on the way. Calls 1 to 7 were sent twice from the same state and
answered the same; the rest were played once. Marble is not a zone for
the general lists: they walk into lava and under crushers. `checkpoint`
before every list.

The act goes right along the surface to a tower at X 4080 to 4367 that
reaches the top of the level, down under the ground just before it, left
through a corridor, down again, back right over a lava lake, and up
through the inside of the tower to the surface beyond it.

Objects load into the first free record, so each record below is where it
was on this run: find it again by its type and X before using it.

### Surface, X 48 to 3900

With right held (`INPUT set 1 right 1`), from the start of the act:

| # | Call | Ends at |
| - | ---- | ------- |
| 1 | `STEPS` HOPS (SKILL.md, Hop along) | X 1949, Y 360, 8 rings |
| 2 | `STEPS` HOPS cut to four hops, with `stop d009:d008 >= 2950` | X 2952 in the air, 12 rings |
| 3 | `INPUT release`, then `STEPS press 1 left 12; until d023 & 2 == 0; run 20; stop d025 != 2` | X 3122, on a grass platform (type `2F`) in lava. It sinks and catches fire: go on at once |
| 4 | `STEPS checkpoint; press 1 right+b 30; until d023 & 2 == 0; stop d025 != 2` | X 3283, on an island |
| 5 | `STEPS checkpoint; press 1 right 40; run 12; stop d025 != 2; stop d009:d008 >= 3335` | X 3335, `xv` 920 |
| 6 | `INPUT set 1 right 1`, then `STEPS checkpoint; press 1 b 15; until d023 & 2 == 0; stop d025 != 2` | X 3639, on a hilltop past the lava |
| 7 | `STEPS checkpoint; until d009:d008 >= 3838; stop d025 != 2`, then `INPUT release` and `STEPS press 1 left 11; run 30; stop d025 != 2` | X 3893, Y 875, on a grass platform that bobs in a lava shaft |

The lava lies at about X 3140 to 3237 and X 3365 to 3460, with Sonic's Y
at about 712 when it hurt him. HOPS straight on from call 1 was hurt at
X 3214, and a full jump from the first platform at X 3445.

### The way down, X 3840 to 3905

The slope past the hilltop ends at two grass platforms side by side. The
right one carries a monitor and stands against a wall that cannot be
passed. The left one (X 3840 to 3905) bobs: Sonic's Y on it goes from 853
to past 908 and back. Near the bottom, a gap opens on its left into a
room under the slope:

```
checkpoint; until d00d:d00c >= 908; press 1 left 120; stop d025 != 2; stop d009:d008 <= 3800
```

stops at X 3799 with Sonic falling into the room. Its floor is at Y 972
to 1004.

### Corridor of glass pillars, X 3550 to 3140, going left

Four green glass pillars (type `30`) stand at X 3552, 3424, 3296 and
3168, each over a raised block 64 wide, with a slot of floor between
blocks. Each pillar comes down onto its block and goes back up, about 240
frames a cycle, and a Sonic on the block when it comes down is crushed:
that killed him at X 3307 with 19 rings. Each pillar has two records; the
first of the pair read 860 at its Y when up and 918 when down.

With left held, standing in a slot and pushing the next block
(`d023 & 0x20`), for a pillar whose first record is at `P`:

```
checkpoint; until <P+d:P+c> >= 914; until <P+d:P+c> <= 892; press 1 b 30; until d023 & 2 == 0; until d023 & 0x20 != 0; stop d025 != 2; stop d009:d008 <= <the next slot>
```

waits for the pillar to touch down and start back up, then jumps the
block. That crossed the blocks at X 3296 (`P` `db00`) and X 3168 (`P`
`e000`, in the third group of records). The first two were crossed by
CLIMB's steps without waiting, by luck.

Past the pillars two bats (type `55`) hang from the ceiling and swoop.
HOPS with left held went through to X 2570, where the floor ends at a
wall of lava.

### The block and the chained weight, X 2600 to 2800

At X 2595 to 2710 a spiked weight on a chain (type `31`) fills a gap in
the floor like a bridge, with a green block (type `33`) on top of it. The
way down is under the weight.

1. From X 2570, with nothing held:
   `press 1 right+b 30; until d023 & 2 == 0; press 1 right 30; run 20`
   puts Sonic on the weight at X 2662, pushing the block.
2. `press 1 right 240` pushes the block off the weight and into a notch in
   the floor at X 2770, and ends at X 2810. The weight starts to rise.
3. A bat comes from the right. Walk back to about X 2736 and hop on the
   spot until the score goes up:
   `press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; stop d025 != 2; stop fe29:fe28 >= <score now + 10>`.
   Hopping with right held instead landed on floor spikes at X 2880.
4. `until d023 & 2 == 0; run 120; press 1 left 40; until d023 & 2 == 0`
   waits for the weight to finish rising and walks off the edge: Sonic
   lands on a stair at X 2628, Y 1068. Walking in sooner was hurt at
   X 2703.
5. With right held, `run 20; until d023 & 0x20 != 0` runs down the stairs
   and a slanted beam to X 2869, Y 1356, against a glass pillar.

### Shield, lamppost and the low pillar, X 2570 to 2990

On the same floor to the left are a lamppost at X 2688 (`fe31` becomes
`01`) and a monitor at X 2576, Y 1360, holding a shield.
`press 1 left 300` with `stop d009:d008 <= 2625`, then
`press 1 left+b 12; press 1 left 20; until d023 & 2 == 0` broke it:
`fe2d` read `01`.

The glass pillar at X 2912 (`P` `d8c0`) blocks the way right. Its Y goes
from 1385 (up, against the ceiling) to about 1447 (down). With right
held, pushing it at X 2869:

```
checkpoint; until d8cd:d8cc >= 1440; press 1 b 20; until d023 & 2 == 0; press 1 b 8; until d023 & 2 == 0; stop d025 != 2; stop d009:d008 >= 2990
```

goes over it while it is low. Then `INPUT release` and
`until d023 & 2 == 0; press 1 left 10; run 25` stops Sonic on the last
stair at X 3073, Y 1420, at the edge of the lava lake.

### The lava lake, X 3073 to 3890

Bricks (type `46`) hang in a row over the lake. They drop into the lava
as Sonic comes near, float for a while, and sink. So each jump has to
wait for the bricks ahead to land, and not wait so long that the ones
underfoot go: standing about 120 frames on one stretch, Sonic went in.
The blocks that look like steps in the air are bricks on their way down,
not footholds. From X 3073 with nothing held, each a call of its own and
sent straight after the one before:

1. `checkpoint; press 1 right+b 30; press 1 right 10; until d023 & 2 == 0; stop d025 != 2` lands at X 3195.
2. The same again lands at X 3328.
3. `run 90`, then `press 1 right 60` with `stop d009:d008 >= 3400`, then
   `press 1 right+b 30; press 1 right 20; until d023 & 2 == 0` lands at
   X 3509.
4. `INPUT set 1 right 1`, then
   `until d009:d008 >= 3572; press 1 b 30; until d023 & 2 == 0` lands at
   X 3669.
5. `run 45; press 1 b 30; until d023 & 2 == 0` lands on the far shore at
   X 3891, Y 1420. Without the `run 45` it fell short at X 3829.

Jumping from X 3328 at once, without the `run 90`, landed in lava at
X 3478. The lava here hurts like a badnik: with a shield it took the
shield and left the rings.

### Up through the tower, X 3890 to 4500

1. With right held, CLIMB's steps go up the stairs to a brick at X 3989;
   one more jump and `press 1 right 90` reach a wall at X 4181, and a
   jump from there a ledge at X 4213, Y 1292, which is as high as jumps
   go.
2. A spiked weight on a chain (type `31`, `P` `db00`, X 4144) comes down
   beside the ledge to Y 1244 and rises half a pixel a frame.
   `until db0d:db0c >= 1238`, then
   `run 30; press 1 left+b 30; until d023 & 2 == 0` lands on top of it
   (Sonic's Y is its Y less 32). Then
   `until db0d:db0c <= 1176; press 1 right+b 20; press 1 right 20; until d023 & 2 == 0`
   steps off onto the wall top at X 4271, Y 1164.
3. Two sets of three green blocks (type `52`) slide left and right
   together, the upper 160 to the left of the lower and 80 higher. Their
   X (`P+9:P+8`) ran from 4306 to about 4396 for the lower (`P` `da00`).
   From X 4236 on the wall top:
   `until da09:da08 >= 4390; until da09:da08 <= 4314; press 1 b 12; press 1 right+b 18; press 1 right 30; until d023 & 2 == 0`
   lands on the lower set at X 4324, Y 1084. Then `press 1 left 200` with
   `stop d009:d008 <= 4290`, and
   `press 1 right 4; run 2; press 1 left+b 30; press 1 left 30; until d023 & 2 == 0`
   lands on the upper set at X 4238, Y 1004. A jump from the right end
   of the lower set fell short.
4. `press 1 left 30; press 1 left+b 16; press 1 left 16; until d023 & 2 == 0`
   reaches the floor of the room inside the tower, at X 4204, Y 972. Two
   bats swoop: three hops on the spot killed both.
5. A small weight on a chain (type `31`, `P` `db80`, X 4176) rises from
   Y 980 beside the floor into a notch in the ceiling: riding it to
   Y 878 crushed Sonic. `until db8d:db8c >= 978; run 20; press 1 left+b 14; until d023 & 2 == 0`
   lands on it; `press 1 right 14; run 10` centres him. While it is still
   low (its Y about 958),
   `press 1 right+b 30; press 1 right 20; until d023 & 2 == 0` jumps to
   the top of the big spiked crusher at X 4298, Y 876.
6. `press 1 right+b 14; press 1 right 40; until d023 & 2 == 0` goes out
   through a doorway in the right wall to X 4469, Y 780, and with right
   held `press 1 b 30; until d023 & 2 == 0` climbs out onto the surface
   at X 4498, Y 673.

### To the signpost, X 4500 to 6244

HOPS from here was hurt in lava at X 4917. Two hops with
`stop d009:d008 >= 4780`, then `INPUT release` and
`until d023 & 2 == 0; press 1 left 12; run 15` stop Sonic on a grass
platform at X 4859; `press 1 right+b 30; until d023 & 2 == 0` reaches
solid ground at X 4950. With right held, one HOPS call then ran to the
signpost: `fe1f` turned `00` at X 6244. Act 2 was ready after
`until fe10 != 0; until f601 == 12; until fe1f == 1`, sent twice.

### Scouting it

The way down was found in [debug mode](level-select.md), flying over the
act. The camera will not go below Y 832 there until Sonic himself is
underground, so the lower floors cannot be seen from above: putting Sonic
down in a dark room under the slope showed that it was open space.

## Acts 2 and 3

- Act 2 starts at X 48, Y 614. One HOPS call was hurt in lava at X 1008,
  Y 714. Nothing else of it was played.
- Act 3's right boundary (`f72b:f72a`) is 6144. The boss arena is two
  ledges with lava between, at about Y 684: the left ledge around X 6156
  to 6231, the right around X 6440. The fight starts (`f7ab` `01`) as
  Sonic passes about X 6290, which a jump from the left ledge to the
  right does.
- The boss is type `73`, in four records. Its first held 8 at `B+20`, the
  hits left. It was at `d880` when the arena was reached by flying in
  debug mode; a published cheat puts the hits at `d820`, so find it by
  type. The capsule (type `3E`) is loaded from the start of the fight.
  The fight itself was not played.

## Object types seen

`2F` grass platform on lava (bobbing, or sinking and catching fire),
`30` glass pillar, `31` weight or crusher on a chain, `33` block Sonic
can push, `35` fire on a grass platform, `46` brick, `52` sliding green
blocks, `54` lava's hurt zone, `55` bat, `79` lamppost, `71` an unseen
wall.

## Monitors

| Act | X | Y | Holds |
| --- | - | - | ----- |
| 1 | 2576 | 1360 | Shield (broken; on the route) |
| 1 | 3952 | 861 | Not read. On the grass platform beside the way down |
| 1 | 3728, 3760, 3792 | 1201 | Not read: the walkthrough's three ring monitors. No way to them was found |

## From a published walkthrough

These tips were not checked in the game
except where a line says "tested". They give no positions, so each still
has to be found in memory before a list can use it.

- Act 1: don't land on the caterpillar badniks' bodies: roll into the head
  or jump over. Three ring monitors hide in an alcove behind the moving
  pillar. Underground, push the block onto the switch to raise the spiked
  chandelier (tested); cross the lava on falling blocks (tested); climb
  by the swinging block and the chandeliers (tested, as sliding blocks
  and chained weights).
- Act 2: push the green blocks into the lava and ride them, jumping what
  hangs overhead. After the stairs a wall of lava chases Sonic. On the
  second block ride, staying on past the upper exit reaches a false wall
  with two ring monitors and a life. Invincibility at the far left later
  lets Sonic run through the last lava lake.
- Act 3: cross the first lava lake on falling and chained blocks without
  being crushed. At the twin spiked chandeliers, a false wall to the right
  of the right-hand one holds a life and a shortcut. Three last chasms are
  crossed on chained blocks.
- Boss: hit him once or twice from one ledge, then jump to the other
  before he sets the floor alight. Alternate.
