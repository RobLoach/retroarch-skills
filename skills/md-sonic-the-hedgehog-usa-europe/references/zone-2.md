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

## Act 2

Cleared twice, from the start to the signpost at X 6243. The first clear
took about thirty hits and a dozen replays from the start. The second
was a replay from this file, in 11,735 frames (about 3:16) with 41 rings
and no hit on the line that was kept; it was hit about twenty times on
the way, where the first write-up was wrong or said nothing about
timing and in five tries at the last lake without invincibility. The
lists below are the ones that worked on it. Sections 1, 3.2, 3.3, 6.1
and 7.2 answered with the same numbers on both clears. `checkpoint` before every list.

The act runs right along the surface to X 1620, down a glass pillar,
left under the ground on a pushed block, down again and right ahead of a
wall of lava, over a lava lake on swinging platforms, right to a switch,
back left on a second block that three geysers lift, up a shaft to the
surface at X 2311, right along the surface and down a slope to a shaft
plugged with green blocks at X 4560, down it, left to an invincibility
monitor, right across a last lava lake, and up on chained weights to the
surface and the signpost.

`fe05:fe04` counts the act's frames. Add it to `WATCH` here. The lava
balls on the surface keep time by it, 120 frames a turn, so a jump that
worked at one count works again 120 later: section 8 gives each jump's
count as the remainder after dividing by 120. `STEPS` cannot divide, so
read the count and `run` the difference.

Badniks do not keep time by it. The Caterkillers creep at a quarter of
a pixel a frame and were somewhere else on each clear: read a
Caterkiller's X (type `78`) before a list that lands near one.

Objects load into the first free record, so find each record by its
type and X before using it. `<P>` stands for the record's address.

### 1. Surface, X 48 to 1620

1. `INPUT set 1 right 1`, then
   `press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; stop d025 != 2`
   ends at X 389, Y 619, 2 rings. `INPUT release`.
2. `press 1 right+b 30; press 1 right 200; stop d025 != 2; stop d009:d008 >= 640`
   stops in the air at X 643, having killed a Caterkiller;
   `press 1 left 40; until d023 & 2 == 0; stop d025 != 2` lands at X 771,
   Y 684.
3. Right held:
   `press 1 b 30; until d023 & 2 == 0; until d009:d008 >= 920; press 1 b 30; until d023 & 2 == 0; stop d025 != 2`
   ends at X 1271, Y 844. A HOPS call from the start was hurt in lava at
   X 1008, Y 714 instead.
4. Right held: `until d023 & 0x20 != 0; press 1 b 6; until d023 & 2 == 0; run 30`
   leaves Sonic still at X 1524; `press 1 b 6; until d023 & 2 == 0; run 30`
   again puts him on a glass pillar (type `30`) at X 1621. `INPUT release`.
   The pillar is a lift: `until d00d:d00c >= 988; run 20` rides it down to
   Y 988, at frame count 609.

### 2. The first block, X 1470 to 758, going left

A block Sonic can push (type `33`, at X 1296, Y 1168) sits in a notch in
the floor: floor Y 1164 from X 1280 to 1340, Y 1132 from there to about
X 1406, lava beyond the notch to the left. Pushed off the notch's left
edge it falls into the lava and drifts left at half a pixel a frame with
Sonic on it. Running at it carries Sonic over its top into the lava.

1. Left held, `press 1 b 30; until d023 & 2 == 0` three times ends at
   X 1466, Y 1100 with `xv` -936. A fourth hop lands on the block at
   speed and runs on into the lava. `INPUT release`, then
   `press 1 left+b 20; press 1 right 24; until d023 & 2 == 0; press 1 right 6; run 12`
   stands Sonic on top of the block at X 1307, Y 1132.
2. `press 1 right 60; stop d009:d008 >= 1345`, then
   `press 1 left 150; stop becomes d023 & 0x20 != 0`: pushing, at X 1320,
   Y 1164.
3. `press 1 left 200; stop <P+d:P+c> >= 1170` pushes until the block
   falls. `press 1 left 14; run 12; press 1 right 6; run 30` leaves
   Sonic on the edge at X 1279. Then
   `press 1 left+b 12; press 1 left 60; stop d009:d008 - <P+9:P+8> <= 14`
   and `press 1 right 20; run 20` put him on the block, at X 1214 with
   the block at 1211, Sonic's Y 1180.
4. A wall crosses the lava at X 1082 to 1142; the block passes under it.
   With nothing held (left held walks Sonic off the block into the
   lava):
   `until <P+9:P+8> <= 1180; press 1 left+b 20; press 1 left 10; until d023 & 2 == 0`
   lands on the wall top at X 1108, Y 1132.
   `press 1 right 4; run 6; until <P+9:P+8> <= 1066` waits there. Then
   `press 1 left 40; press 1 right 8; until d023 & 2 == 0; run 10`
   (X 1075, the wall's edge) and
   `press 1 left 24; until d023 & 2 == 0; run 4; press 1 right 5; run 20`
   are back on the block at X 1001.
5. A lava fall (type `4C` at X 896, Y 1232) pours at X 870 to 930, for
   about 133 frames in every 255; it was pouring at frame count 1729.
   An overhang at X 900 to 965 cuts jumps short.
   `press 1 left 9; until <P+9:P+8> <= 906` (Sonic at X 901), then
   `press 1 left 20; stop d009:d008 <= 889` and
   `press 1 left+b 22; until d023 & 2 == 0; press 1 right 4; run 4`
   land on two bricks (type `46`, X 816 and 848, Y 1168) at X 817,
   Y 1132, left of the fall, at frame count 1728. The fall does not
   reach the bricks: Sonic stood there through a whole pour. Riding the
   block under the fall was hurt three times.
6. Solid ground is just past the bricks' left edge and 32 lower. From
   X 815 to 817, `press 1 left 26; until d023 & 2 == 0; press 1 right 6; run 6`
   walks off the edge and lands on it at X 758, Y 1164. A jump from the
   bricks hits a low ceiling and falls in the lava at X 778. Fireballs
   fly right from X 640 at about Y 1136.

Stay within about 150 pixels of the block. When it scrolled off the
screen while falling, with Sonic at X 1455, it went back to its notch or
stopped where it was and no longer showed.

### 3. Ahead of the lava wall, X 758 to 1842

1. `press 1 left 60; stop d009:d008 <= 722` and `press 1 right 5; run 10`
   (X 722), then `press 1 left 40; press 1 right 4; run 10` and
   `press 1 right 10; until d023 & 2 == 0` drop to a ledge at X 586,
   Y 1292.
2. `press 1 right 25; until d023 & 2 == 0; press 1 right 400; stop d00d:d00c >= 1366`
   pushes a row of blocks (type `33`, X 736 to 792, Y 1360) 40 pixels
   and falls through the hole they leave at X 715 into a corridor at
   Y 1484.
3. A wall of lava (type `4E`, from X 592, Y 1472) then follows at 1 to
   1.5 pixels a frame. Right held, each call with `stop d025 != 2`:
   - `until d009:d008 >= 775; press 1 b 20; until d023 & 2 == 0; press 1 b 20; until d023 & 2 == 0` (X 887)
   - `until d009:d008 >= 992; press 1 b 20; until d023 & 2 == 0; stop becomes d023 & 0x20 != 0` (X 1077)
   - `press 1 b 14; until d023 & 2 == 0; until d023 & 0x20 != 0` twice
     (X 1409). Spikes pop up at X 1425 to 1450 under a low ceiling:
     `until d023 & 0x20 == 0; until d009:d008 >= 1470; until d023 & 0x20 != 0`
     walks on as they go down (X 1557).
   - `press 1 b 30; until d023 & 2 == 0; until d023 & 0x20 != 0` twice
     and `press 1 b 30; until d023 & 2 == 0`: X 1842, Y 1356, up out of
     the corridor with 15 rings. The lava stops at about X 1700.

### 4. Swinging platforms, X 2228 to 3081

The floor ends at X 2245 over a lava lake with four swinging platforms
(type `15`), each a full swing in 256 frames. Each is a chain of
records: the platform is the last, and the first one's X ran from about
2264 to 2440. The record to time by is the link next to it, whose X
(`<P+9:P+8>`) runs from 2288 to 2416. `d023 & 8` flickers on these: do
not stop on it.

Right still held, `until d009:d008 >= 2190`, then `INPUT release` and
`press 1 left 12; run 20` stop Sonic at X 2228.

1. `until <P+9:P+8> >= 2400; until <P+9:P+8> <= 2296; press 1 right+b 6; press 1 right 16; until d023 & 2 == 0`:
   on the first, at X 2285. `press 1 left 4; run 6` at once, or he
   walks off its far edge. Jumping with the link at 2293 and moving
   right fell in the lava.
2. `until <P+9:P+8> >= 2408; press 1 right+b 6; press 1 right 12; until d023 & 2 == 0`:
   the second, X 2484, Y 1356.
3. `run 116; press 1 right+b 6; press 1 right 24; until d023 & 2 == 0`:
   the third, X 2734, Y 1426. A shorter hop fell between them.
4. `press 1 left 8; run 40; press 1 right+b 6; press 1 right 14; until d023 & 2 == 0; press 1 left 5; run 20`:
   the fourth, X 2918.
5. `run 85; press 1 right+b 8; press 1 right 30; until d023 & 2 == 0`:
   ground at X 3081, Y 1420.

### 5. The switch, X 3081 to 3765

1. Right held:
   `until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0; until d009:d008 >= 3252; press 1 b 30; until d023 & 2 == 0; stop d009:d008 >= 3560`
   stops in the air at X 3563, bouncing off the second of two
   Caterkillers under a low ceiling (floor Y 1356).
2. A red spring faces left at X 3672, Y 1360: left alone, Sonic lands
   on it and is thrown back to X 3250. `INPUT release`, then
   `press 1 left 14; until d023 & 2 == 0` lands short of it at X 3651,
   and `press 1 right+b 30; press 1 right 30; stop becomes d023 & 2 == 0`
   at once clears it: X 3706, Y 1260.
3. Right held,
   `until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0` twice ends
   on a switch (type `32`, X 3760, Y 1243) at X 3765, Y 1219.
   `INPUT release`.

The switch drops the glass pillar beside it (type `30`, X 3808, from
Y 1208 to 1352) for good. The pillar's alcove is a dead end: a wall
from X 3840, and a monitor out of reach above it at X 3824, Y 1040. The
way on is the floor of an upper corridor, top Y 1154, that ends at
X 3776 over the switch. After `run 110`:
`press 1 right 30; stop d009:d008 >= 3784`, `press 1 left 2; run 12`,
then `press 1 left+b 30; press 1 left 30; stop becomes d023 & 2 == 0`
lands on it at X 3756, Y 1132. A jump from the brick beside the switch
came up one pixel short every time.

### 6. The second block and the geysers, X 3756 to 2783, going left

A second block (type `33`, X 3632, Y 1104) stands on a step at X 3615 to
3680 beside a lava pool.

1. `press 1 left 60; stop d009:d008 <= 3700` and `press 1 right 5; run 10`
   stop Sonic at X 3690. `press 1 left+b 5; press 1 left 6; until d023 & 2 == 0`
   gets onto the step. `press 1 left 300; stop <P+d:P+c> >= 1106` pushes
   the block off. Then
   `press 1 right 4; run 6; until d009:d008 - <P+9:P+8> >= 56`,
   `press 1 left+b 12; press 1 left 60; stop d009:d008 - <P+9:P+8> <= 14`
   and `press 1 right 24; until d023 & 2 == 0; run 8`: on the block at
   X 3536, Y 1100.
2. Three geysers lift the block, and Sonic to Y 930, at about X 3465,
   3250 and 2963. They did not hurt him on the block. Each time a stone
   pillar blocks the way and the block passes under it, so step off
   onto the pillar and back on beyond. Jump as the block comes back
   down, not at the top, where a ceiling cuts the jump: it fell short
   of the second pillar twice from Y 930.
   - First: `until d00d:d00c <= 940; until d00d:d00c >= 1020`, then
     `press 1 left+b 12; press 1 left 30; press 1 right 30; stop becomes d023 & 2 == 0`
     lands on the pillar (X 3325 to 3390) at X 3359, Y 1036.
     `press 1 right 3; run 4; until <P+9:P+8> <= 3310`, then
     `press 1 left 80; stop d009:d008 - <P+9:P+8> <= 18` and
     `press 1 right 13; until d023 & 2 == 0; run 6; press 1 right 12; run 4`:
     on the block at X 3263.
   - Second: `run 160; stop d00d:d00c < 1096`, then the same
     `until`s and jump: the pillar at X 3100, Y 1036.
     `press 1 right 3; run 4; until <P+9:P+8> <= 3056`, then the same
     drop: on the block at X 3012.
   - Third: `run 200; stop d00d:d00c < 1096`, `run 60` (Y 930), then,
     under a low ceiling,
     `until d009:d008 <= 2934; press 1 right 8; run 2; press 1 left 22; press 1 left+b 3; press 1 left 50; stop d009:d008 <= 2800; stop becomes d023 & 2 == 0`
     lands on a small step at X 2843, Y 972 (on the first clear, the
     ledge above it at X 2821, Y 940).
     `run 10; press 1 left+b 12; press 1 left 16; until d023 & 2 == 0`
     is on the ledge at X 2783, Y 940.

### 7. Up the shaft, X 2783 to 2311

1. `press 1 left 120; stop d009:d008 <= 2600`; left held,
   `until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0` (X 2525,
   Y 908); `INPUT release`;
   `press 1 left+b 30; press 1 left 60; stop becomes d023 & 2 == 0`
   (X 2439, Y 972); `press 1 left+b 6; press 1 left 10; until d023 & 2 == 0`
   over a Caterkiller (X 2354);
   `press 1 left 100; press 1 left+b 8; press 1 left 4; until d023 & 2 == 0; press 1 right 4; run 10`
   (X 2256, Y 940); `press 1 right 9; run 12` (X 2262).
2. The shaft at X 2176 to 2305 has two sliding blocks (type `52`, 96
   wide, a cycle of 440 frames, always 128 apart): the lower at Y 872
   with X from 2130 to 2224, the upper at Y 808. Both were at `e8c0`
   and `e680` on both clears. From X 2262:
   `until <P+9:P+8> >= 2200; press 1 b 14; press 1 left+b 16; press 1 left 40; stop becomes d023 & 2 == 0`
   lands on the lower at Y 844. Then `press 1 right 8; run 4`,
   `until <P+9:P+8> >= 2224; until <P+9:P+8> <= 2196` and
   `press 1 right+b 30; press 1 right 30; stop becomes d023 & 2 == 0`:
   the upper block, X 2293, Y 780. The same jump again, at once,
   reaches the surface at X 2311, Y 684. `press 1 left 4; run 10`.

### 8. Surface, X 2311 to 4000

Lava pools with a lava ball in each (types `13` and `14`): a ball rises
to about Y 510 every 120 frames and is in the air for most of them.
"Count" below is `fe05:fe04` when the list starts, as the remainder
after dividing by 120.

1. `press 1 right 60; press 1 left 6; run 10; stop d009:d008 >= 2400`
   (X 2380). At count 82:
   `press 1 right 16; press 1 right+a 26; press 1 a 4; press 1 left 30; stop becomes d023 & 2 == 0`
   lands on a platform at X 2515, Y 634. At count 22 the ball hit Sonic
   at X 2434.
2. `press 1 left 3; run 8`, or the next jump overshoots into a ball at
   X 2639. Then, at count 40,
   `press 1 right+a 30; press 1 right 12; press 1 left 30; stop becomes d023 & 2 == 0`
   (X 2603, Y 616) and `press 1 left 5; run 8` (X 2600).
3. At count 25:
   `press 1 right 18; press 1 right+a 30; press 1 right 30; stop becomes d023 & 2 == 0`
   ended at X 2804, Y 617 at 5.4 pixels a frame, past the next platform
   and its ball in one go; how was not seen. At count 5 the ball at
   X 2624 hit him. Right held at once,
   `until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0` twice:
   X 2914, Y 504. `INPUT release`, `press 1 left 6; run 10` (X 2917).
   On the first clear this stretch was three shorter jumps by way of
   the platform at X 2690.
4. A pillar from X 3001, 93 pixels up, with a ball at X 2978 before it.
   At count 30: `press 1 right 24; press 1 right+b 30; press 1 right 40; stop becomes d023 & 2 == 0`
   lands on it at X 3042, Y 424. This count worked on both clears.
5. Right held,
   `until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0` twice with
   `stop d009:d008 >= 3380` (X 3380, Y 421), then
   `until d009:d008 >= 3400; press 1 a 30; until d023 & 2 == 0` bounces
   off two Caterkillers and lands at X 4000, Y 533 on a slope going
   down. Jumping at X 3380 landed on one's body at X 3743.

### 9. Down the shaft to the invincibility, X 4000 to 4106

1. Right held, `until d009:d008 >= 4560` (sent as three calls) runs
   down the slope and two steps to X 4560, Y 780, on green blocks (type `51`) that plug a
   shaft. `INPUT release`, `press 1 left 6; run 12` (X 4571).
2. The blocks break under Sonic as a ball. Three
   `press 1 b 30; until d023 & 2 == 0` on the spot go down through them
   to a floor at X 4565, Y 940. `press 1 right 34`, then
   `press 1 a 30; until d023 & 2 == 0` breaks the next lot (X 4585 to
   4680) and lands at X 4661, Y 1100. The first lot gave 800 points. `b`
   did nothing in the list sent first here; `a` jumped.
3. A Caterkiller patrols the floor below, between about X 4370 and
   4489. Wait until it is at X 4400 or less and moving left, and 70
   frames more. Then
   `press 1 left+a 5; press 1 left 24; press 1 right 8; until d023 & 2 == 0`
   (X 4605), `press 1 left 120; stop d00d:d00c >= 1180` and
   `until d023 & 2 == 0; press 1 right 12; run 10`: X 4481, Y 1228.
   Dropping with it at X 4489 landed on it. A monitor in a cage at
   X 4587, Y 1164 is passed.
4. `press 1 left 60; stop d009:d008 <= 4425`, then
   `press 1 left+b 30; until d023 & 2 == 0` clears the Caterkiller and
   lands on a lower step at X 4221, Y 1292, running left with 3 more
   rings. `press 1 left 60; stop becomes d023 & 2 == 0` at once walks
   off it onto the top of a monitor at X 4106, Y 1342.
   `press 1 a 10; until d023 & 2 == 0` breaks it: invincibility (`fe2c`
   `01`). On the first clear the stars were still on 856 frames later
   and gone by 1,418. A faster leap from X 4437 was hurt at X 4213,
   Y 1227 twice on the second clear, though it landed on the monitor on
   the first.

### 10. The last lava lake, X 4106 to 4853

Lava from about X 4200 to 4850, with bricks (type `46`) standing in it
at X 4432, 4560 and 4688 and rings between them. Two lava falls (type
`4C`, at X 4176 and 4288), each about 133 frames in every 255: the
first pours onto the step right of the monitor and hurt Sonic at
X 4139. A green block (type `52`, X 4304, Y 1464) sails right across
the lake once touched.

Cross it invincible, wading: lava and the falls do not hurt then, and
the lava's bed holds Sonic at Y 1468.

1. `press 1 right 40; run 30` (X 4195), then
   `press 1 right+a 30; press 1 right 14; until d023 & 2 == 0`: in the
   lava at X 4257.
2. Right held,
   `until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0` three
   times hops the three bricks: X 4773, 441 frames after the monitor
   broke. The same twice more and `until d023 & 0x20 != 0` climb out:
   X 4981, Y 1388.

Without the invincibility the green block could not be reached: four
tries from the step ended in the lava at X 4253 to 4285, the last 6
pixels short of it. A brick over the step (X 4176, Y 1328) cuts any
jump, and walking off the step's edge at X 4195 does not carry.

### 11. Chained weights, X 4981 to 6012

Spiked weights on chains (type `31`) are the lifts here. Sonic's Y on
one is its Y less 32. The spikes underneath hurt, and so does standing
under one when it drops. Each rises half a pixel a frame and drops in
under 20 frames.

1. Right held,
   `press 1 b 30; until d023 & 2 == 0; until d023 & 0x20 != 0` twice with
   `stop d009:d008 >= 5230`, then `until d023 & 2 == 0`: a ledge at
   X 5237, Y 1292. `INPUT release`.
2. The first weight (X 5168) goes between Y 1084 and 1244 and rests
   some 60 frames at the bottom.
   `until <P+d:P+c> <= 1090; until <P+d:P+c> >= 1244`, then
   `press 1 b 16; press 1 left+b 14; press 1 left 8; until d023 & 2 == 0`
   lands on it at X 5209, Y 1212. A jump once it had risen 14 pixels
   missed. `press 1 right 6; run 10; until d00d:d00c <= 1100`, then
   `press 1 right+b 6; press 1 right 30; until d023 & 2 == 0` lands on
   a ledge at Y 1164 where a Caterkiller walks: on its head at X 5348
   on the first clear, short of it at X 5277 on the second, where
   `press 1 right+b 30; until d023 & 2 == 0` at once jumped it to
   X 5461, Y 1100.
3. X 5461 is under the second weight (X 5424, over X 5376 to 5472,
   between Y 924 and 1004), against a step. Standing there is safe;
   jumping the step while the weight is low is not: it hurt Sonic at
   X 5470. Right held,
   `until <P+d:P+c> >= 1000; until <P+d:P+c> <= 952; press 1 a 30; until d023 & 2 == 0`
   (X 5497, Y 1004), then
   `until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0`: X 5771,
   Y 908. `INPUT release` and `press 1 left 4; run 13` stop him at
   X 5770. Do not go on: the step beyond at X 5890 is under the last
   weight's spikes, and it hurt Sonic there three times. A weight at
   X 5680 was passed under without harm both times.
4. The last weight (X 5840, over X 5792 to 5888) goes between Y 796 and
   876. At the bottom its top is level with the step.
   `until <P+d:P+c> <= 798; until <P+d:P+c> >= 876`, then
   `press 1 b 12; press 1 right+b 18; press 1 right 30; stop becomes d023 & 2 == 0`:
   on it at X 5818, Y 844.
5. Right held,
   `until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0` twice:
   the surface at X 6012, Y 679. `press 1 right 400; stop fe1f == 0`
   passes the signpost (type `0D`, X 6240, Y 672) at X 6243. On the
   first clear Act 3 was ready after `until fe11:fe10 != 513` sent
   twice, then `until f601 == 12; until fe1f == 1`: X 48, Y 358.

### What Act 2 taught

- A fresh `press 1 b` sometimes does not jump: every time in the first
  list after `STATE rollback`, and once with no rollback (section 9).
  The game seems to see `b` as still held. Jump with `a` then.
- A list that ends with Sonic moving is not finished. Four of the
  replay's hits came from landing with speed and the next list starting
  from somewhere else: brake (`press 1 left 4`, or `right`) and say so.
- A list that says "from X" needs the call that puts Sonic at that X.
- A full jump was taken to rise 99 pixels here; measured in Act 3 it
  rose 93. A ledge of ground about that high cannot
  be mounted from a standstill; an object can, by rising beside it and
  steering in once above its underside.
- Low ceilings cut jumps short all through the act. Where a list's jump
  comes up short, look at the frame for an overhang before changing the
  timing.
- A `stop` that is already true ends the call at once, and a threshold
  a moving block never quite reaches (X 2225 for one that turns at 2224)
  waits the whole 540 frames. Read the object's range first.

## Act 3

Cleared once, from the start to the capsule, in 13,957 frames (3:52) with
56 rings and no life lost on the line that was kept. It took many
rollbacks: Sonic was crushed three times, fell in lava seven times and
was hit about fifteen times on the way. The lists from the start to the
lake ledge and from there to the switch pillar answered the same on two
or three sends; everything after was played once. `checkpoint` before
every list, and add `fe05:fe04` to `WATCH`.

The act goes right along the surface to a dead end at X 2040, back down
a pit at X 1900, left down stairs and across a lava lake on chained
weights to a shield at X 272, back right and down through a floor that
gives way, down again by a switch, right along the bottom on a block
that floats on lava, up on twin chandeliers, through a false wall to a
life, on inside the wall to a chandelier at X 3888, up stairs to an
upper passage, right over four small chained weights, up stairs to the
surface at X 4985, and right over lava to the boss at X 6144.

Hold `a` with `INPUT set 1 a 1` for any jump that has to rise in full
while a direction changes, and `INPUT release` after: a `press` after a
`press` lets go for a frame, which cuts the jump. "`a` held" below means
that. A full jump rose 93 pixels here every time it was measured.

### 1. Surface and back, X 48 to 1537

1. Right held:
   `until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0; until d009:d008 >= 880; press 1 b 30; until d023 & 2 == 0; until d009:d008 >= 1800; until d023 & 2 == 0; until d023 & 0x20 != 0; stop d025 != 2`
   ends in a pit at X 1909, Y 780 with 8 rings, at frame count 469. The
   jump at X 880 clears a Caterkiller at about X 966.
2. `press 1 b 30; until d023 & 2 == 0; until d023 & 0x20 != 0; press 1 b 14; until d023 & 2 == 0; run 20; stop d025 != 2`
   climbs out to the right and breaks a ring monitor: X 2037, Y 683, 18
   rings, count 669. `INPUT release`. A tall wall ends the surface here.
3. `press 1 left 200; stop d009:d008 <= 1800` (X 1800, Y 828, on a
   brick) and `press 1 right 8; run 10` (X 1810).
4. Stairs go down to the left past two lava ball makers (type `13`, at
   X 1664, Y 880 and above X 1744). Every 150 frames or so, on their own
   clock, one ball flies right along Y 880 to about X 1800 and one falls
   at X 1744. Standing on the step at X 1750 to 1790 was hit four times.
   Wait for a ball to appear (its type byte turns `14`: it was at
   `dc81`), then
   `run 60; press 1 left 200; stop d025 != 2; stop d00d:d00c >= 1040; stop d009:d008 <= 1560`
   and `until d023 & 2 == 0`: X 1567, Y 1100, running left.
   `press 1 right 14; run 20` stops at X 1537, on a ledge that ends at
   about X 1525 over a lava lake. Running on fell in at X 1419.

### 2. The lava lake, X 1537 to 1006, going left

Three small chained weights (type `31`) at X 1392, 1264 and 1136, each
between Y 1052 and 1172: up at half a pixel a frame, down fast, a rest
at the bottom, about 270 frames a turn. Sonic's Y on one is its Y
less 32. Riding one to the top crushed him against the ceiling at
Y 1035, with rings in hand. Bricks (type `46`) hang at X 1472, 1328 and
1200 and fall as he nears; one stayed afloat at X 1204, Y 1180 and is a
platform.

1. `until <P+d:P+c> >= 1165; until <P+d:P+c> <= 1100` on the first
   weight, then a run-up:
   `press 1 right 40; run 14; press 1 left 60; stop d009:d008 >= 1640; stop becomes d009:d008 <= 1545`
   and
   `press 1 left+b 20; press 1 b 10; press 1 right 30; stop becomes d023 & 2 == 0`:
   on it at X 1393, Y 1140, just after it dropped.
   `press 1 right 14; run 8` (X 1406).
2. With both the first and second at the bottom (count 1506 on this
   run):
   `press 1 left 34; press 1 left+a 12; press 1 a 12; run 60` lands on
   the second at X 1249. `press 1 right 8; run 4`.
3. `press 1 left+a 6; press 1 left 16; run 40`: on the floating brick.
   `press 1 right 5; run 6`, `press 1 left+a 16; press 1 left 50`: on
   the third weight at X 1143, Y 1109.
   `press 1 left+a 10; press 1 left 60`: the shore at X 1006, Y 1164,
   count 1779.

### 3. The shield and the floor that gives way, X 1006 to 459

1. `press 1 left 300; stop d009:d008 <= 720`, then
   `press 1 left+a 30; press 1 left 200` crosses a floor that collapses
   (type `53`, about X 600) and two bats: X 395, Y 1260.
2. A glass pillar (type `30`) bobs at X 352. When it is up,
   `press 1 left+a 6; press 1 left 50` passes under it to X 336, Y 1228.
   Jump onto the monitor at X 272, Y 1264: a shield. The nook left of it
   is a dead end.
3. Back under the pillar at X 352 and a second at about X 480, each as
   it starts up from its lowest:
   `until <P+d:P+c> >= 1170; until <P+d:P+c> <= 1135; press 1 right+a 6; press 1 right 60; stop d009:d008 >= 420`,
   `until d023 & 2 == 0; until <P2+d:P2+c> >= 1170; until <P2+d:P2+c> <= 1150; press 1 right+a 5; press 1 right 120; stop d009:d008 >= 530`
   and `run 20; press 1 right 60; stop d009:d008 >= 690`.
4. `press 1 left 40; run 100; until d023 & 2 == 0` walks back into the
   hole the floor left and falls through;
   `until d023 & 2 == 0; press 1 left 200` ends pushing a glass pillar
   at X 459, Y 1484, count 2719. These two steps were sent three times
   and answered the same.

### 4. The switch, X 459 to 597

The pillar (X 416) blocks the way down. A switch (type `32`) sits above
it at X 400, Y 1355, and the pillar sinks, from Y 1496 to 1640, only
while Sonic stands on the switch.

1. `press 1 a 14; press 1 left+a 16; press 1 left 12; until d023 & 2 == 0; press 1 right 6; run 20`:
   on the pillar at X 416, Y 1420.
2. `press 1 right 30; press 1 left 6; run 8; press 1 a 16; press 1 left+a 14; press 1 left 10; run 40`:
   on the switch, X 408, Y 1330. `press 1 right 5; run 200` and stay
   until the pillar stops; stepping off early left it half way.
3. Walk off to the right, onto the pillar (Y 1564), and
   `press 1 right 120`: down a passage to the bottom corridor at X 597,
   Y 1740. The opening is to the right, not the left.

### 5. The block on the lava, X 597 to 1537

1. Jump the 64-pixel step at X 704 and push the block (type `33`,
   X 752, Y 1680) off it into the lava. `press 1 right+a 6; run 60`
   hops on. It drifts right at half a pixel a frame, past rings.
2. Bricks at X 944 and at X 1168 knock Sonic off. Jump onto the brick,
   wait for the block to come out the far side (`until <P+9:P+8> >= 984`
   for the first, `>= 1213` for the second), then `press 1 right 30`
   and `run 30` (`run 40` for the second) drops back on; brake with
   `left`.
3. A geyser at about X 1500 lifts the block. As Sonic passes Y 1530 on
   the way up, `press 1 a 12; press 1 right+a 18; press 1 right 30`
   lands on a ledge at X 1537, Y 1452, count 5086. Jumping later, the
   geyser hurt. Riding on is a dead end: the block sinks at a wall at
   X 1675.

### 6. To the twin chandeliers and the life, X 1537 to 3829

1. A Caterkiller walks X 1632 to 1656 before a pit of spikes:
   `press 1 right 26; press 1 right+a 30; press 1 right 60` (X 1749) and
   `press 1 right 5; press 1 right+a 20; press 1 right 60` (X 2057,
   Y 1484). Spikes move in the floor at X 2208; a step at X 2250 leads
   up to Y 1420.
2. Two spiked chandeliers (type `31`) at X 2352 and 2512. Step onto the
   first when it is at the bottom, hop to the second, and hold `right`
   as it rises: at Y 1356 Sonic walks into the wall on its right, which
   is not there, from X 2567. Beyond is a room with a life monitor at
   X 2960, Y 1456 (lives went from 3 to 4).
3. From the room's right wall, jump with `right` held: another opening
   at about Y 1360 leads on inside the wall to X 3829, Y 1356, the slot
   of a chandelier at X 3888.

### 7. Up to the upper passage, X 3829 to 4043

The chandelier at X 3888 goes between Y 1180 and 1340. It crushed Sonic
under it, and at the top against the ceiling unless he stood at X 3857
or less and ran off to the left.

1. From the slot, jump to the step on the right (X 3957, Y 1292) once
   the chandelier's Y is 1207 or less, and on up to a block at X 3965,
   Y 1260, where bats fly.
2. `press 1 a 12; press 1 left+a 12; press 1 left 70; stop d009:d008 <= 3858`
   lands on the chandelier; keep `left` held and it carries Sonic up to
   stairs at X 3754, Y 1164.
3. Climb the stairs to the left; a spike at X 3688, Y 1104 is stood on
   from the side (Y 1080). A ring monitor is at X 3632, Y 1073.
4. From a stand at X 3674, Y 1068,
   `press 1 right+a 30; press 1 right 6; press 1 right 30` lands on the
   first upper step at X 3725, Y 972, count 8244.
5. Lava ball makers at X 3624, Y 944, at X 3720, Y 880 (firing right)
   and at X 3792, Y 808. From that step at that count,
   `run 38; press 1 right+a 10; press 1 right 22; press 1 right+a 10; press 1 right 60; stop d009:d008 >= 3890`
   reached X 3892, Y 908 unhurt; at another count a ball hit at Y 892.
   `press 1 right+a 14; press 1 right 30` and `left` to stop: X 3962,
   Y 844.
6. Spikes at X 4000 go down for about 60 frames in every 136, under a
   low ceiling. `until <P+d:P+c> <= 854; until <P+d:P+c> >= 882; press 1 right 70; stop d009:d008 >= 4040`
   walks over them. `press 1 left 6; run 8` (X 4043).

The low road east of the chandelier is a dead end: past a lava pit at
X 4170 to 4340 and stairs with spikes that pop from the walls, it ends
at walls at X 5376 and 5632 under two chandeliers, which crushed Sonic
twice.

### 8. Four small weights, X 4043 to 4871

Weights (type `31`) at X 4160 and 4416, each between Y 828 and 948, and
at X 4688 and 4784, between Y 796 and 916, with blocks between them at
Y 908 that carry spikes. Under the first is a shaft down to the low
road: walking in while the weight was up fell down it.

1. `until <P+d:P+c> >= 946; press 1 right 60; stop becomes d023 & 8 == 8`
   walks off the ledge onto the first weight: X 4175, Y 916, still
   moving right. At once
   `press 1 a 4; press 1 left 13; run 60; stop becomes d023 & 2 == 0`:
   X 4257, Y 908, against spikes at X 4288. A longer jump from the
   weight went on into the next gap.
2. `press 1 left 9; run 12` (X 4253). `a` held,
   `press 1 right 26; run 26`, then
   `run 20; stop becomes d023 & 2 == 0`: over the spikes to X 4334.
   `press 1 left 4; run 6`.
3. `until <P+d:P+c> <= 830; until <P+d:P+c> >= 850` on the second
   weight, then, `a` held, `press 1 right 26; run 40; stop becomes d023 & 2 == 0`:
   on it at X 4415, Y 916. `press 1 left 3; run 3`, and, `a` held,
   `press 1 right 27; run 40; stop becomes d023 & 2 == 0`: X 4479,
   Y 908, on the block's very edge. `press 1 right 8; run 10` (X 4488).
4. Spikes at X 4544 move like those at X 4000 (Y 916 up, 948 down).
   `until <P+d:P+c> <= 917; until <P+d:P+c> >= 940`, then, `a` held,
   `press 1 right 36; run 40; stop becomes d023 & 2 == 0`: X 4591.
   `press 1 left 8; run 6`, `press 1 right 2; run 4` (X 4596).
5. `until <P+d:P+c> <= 800; until <P+d:P+c> >= 820` on the third weight,
   then, `a` held, `press 1 right 34; run 40; stop becomes d023 & 2 == 0`:
   on it at X 4691, Y 884. `press 1 left 6; run 2` and the same jump at
   once: on the fourth at X 4776, Y 880. It was at the bottom at the
   same time as the third; whether it always is was not checked.
   `press 1 left 5; run 2`, then, `a` held,
   `press 1 right 50; run 30; stop becomes d023 & 2 == 0`: X 4871,
   Y 844, at the foot of stairs. `press 1 left 8; run 8` (X 4878).

### 9. Up to the surface, X 4878 to 5745

1. A spike (type `36`, subtype `02`) pops out of the wall at X 4953,
   between X 4948 and 4980 at Y 832: it hurt Sonic walking in at
   X 4921. `press 1 right 22; press 1 left 3; run 6` (X 4898),
   `until <P+9:P+8> <= 4950; until <P+9:P+8> >= 4978`, then, `a` held,
   `press 1 right 50; run 20; stop becomes d023 & 2 == 0`: a step at
   X 4981, Y 780.
2. Pressed against the next wall there, `a` did not jump at all.
   `press 1 left 10; run 8; press 1 a 10` (he jumps from X 4976), then
   `press 1 right+a 40; run 20; stop becomes d023 & 2 == 0`: the
   surface at X 4985, Y 679.
3. Lava from X 5248 to 5376 with two lava balls, and a wall beyond it
   54 pixels higher. Go back to X 4990 (`left` runs off the edge at
   X 4990 into the stairs: stop with `right`). Right held, starting at
   count 87 after dividing by 120,
   `until d009:d008 >= 5236; press 1 a 40; run 30; stop becomes d023 & 2 == 0`
   cleared the lava, the balls and the wall and landed on a grass
   platform (type `2F`, X 5504) at X 5499, Y 609. `INPUT release`,
   `press 1 left 10` (X 5531).
4. `a` held, `press 1 right 24; run 40; stop becomes d023 & 2 == 0`: a
   pillar at X 5629, Y 552. `press 1 left 8; run 4`, then
   `press 1 right 120; stop d009:d008 >= 5730` passes the lamppost at
   X 5696. `press 1 left 12; run 6` (X 5745, Y 618).

### 10. Into the arena, X 5745 to 6177

Lava from X 6022 to 6145 lies before the arena's left ledge. Running
down the slope into it at full speed fell in at X 6133.

1. `press 1 right 200; stop d009:d008 >= 5960`, then
   `press 1 left 16; run 6` (X 5989, Y 683).
2. Right held, `until d009:d008 >= 6014; press 1 a 45` (X 6087, Y 602,
   in the air) and
   `press 1 right 25; stop becomes d023 & 2 == 0`: the ledge at X 6160,
   Y 684. `INPUT release`, `press 1 left 14; run 4` (X 6177).

### The boss

Beaten once, with the shield lost after the last hit and no rings lost.

- Act 3's right boundary (`f72b:f72a`) is 6144. The arena is two ledges
  at Sonic's Y 684 with lava between: the left over X 6145 to 6240, the
  right over X 6369 to 6464, where Sonic's X stops at 6440. The fight
  starts (`f7ab` `01`) when the camera reaches X 6144, which a jump
  from the left ledge to the right does. From about X 6157 with `right`
  held, `run 8; until d009:d008 >= 6230; press 1 a 45`, then
  `INPUT release` and
  `press 1 left 30; stop becomes d023 & 2 == 0` landed at X 6438.
- The boss is type `73`, in four records; the first was at `d840`, and
  at `d880` when the arena was reached by flying, so find it by type.
  `B+20` is the hits left, 8 at the start. `B+21` is `0F` when a hit
  will count and `00` for 39 frames after one. The capsule (type `3E`,
  X 6656) is loaded from the start.
- He comes in from the right at 1 pixel a frame, then flies between two
  stops at Y 556: X 6416 over the right ledge and X 6192 over the left,
  at 2 pixels a frame, dipping to Y 588 over the lava. He stops over
  the same ledge every 402 frames. A ball of fire (type `74`) hangs
  under him from about 20 frames after he stops, falls 47 frames after,
  and lands 77 after. The fire then runs the whole ledge, quickly: it
  hurt at X 6362, 6388, 6411 and 6440. It is out about 255 frames after
  his stop, which is about 55 frames after he stops over the other
  ledge.
- A jump straight up from the ledge reaches him: the hit comes at the
  top, Sonic's Y 591, with Sonic within about 24 pixels of his X.
  Jumping under him 55 frames after he stopped met the falling ball.
  A hurt Sonic is thrown about 96 pixels: off the ledge, from most of it.

So: one hit each time he stops, from the inner side of the ledge, then
across to the other ledge before the ball lands. That worked three
times from each ledge. `<n>` is the hits left before the jump.

- **Right ledge.** `press 1 left 60; stop d009:d008 <= 6405` and
  `press 1 right 3; run 4` stand Sonic at about X 6402. Then
  `until <B+9:B+8> >= 6402; press 1 a 40; run 30; stop <B+20> != <n>; stop d025 != 2`:
  the hit, 20 frames after he stops. At once
  `press 1 left 8; run 40; stop becomes d023 & 2 == 0` (X 6383, moving
  left); `INPUT set 1 left 1`,
  `until d009:d008 <= 6364; press 1 a 44` (X 6244, Y 607, in the air),
  `INPUT release`, `until d023 & 2 == 0`: the left ledge at about
  X 6172, moving left at 4 pixels a frame. Hold `right` at once to
  stop; the edge is at X 6145.
- **Left ledge.** Stand at X 6196 to 6198. Then
  `until <B+9:B+8> <= 6206; press 1 a 40; run 30; stop <B+20> != <n>; stop d025 != 2`,
  `press 1 right 9; run 40; stop becomes d023 & 2 == 0` (X 6218);
  `INPUT set 1 right 1`, `until d009:d008 >= 6245; press 1 a 44`
  (X 6374, Y 607), `INPUT release`, `press 1 left 21; run 8`: the right
  ledge at X 6440.
- A jump from a stand at a ledge's edge fell 13 pixels short of the
  other ledge: the few pixels of run-up in these lists are needed.
- Standing at X 6378 on the right ledge the jump missed him; the swap
  still worked.
- The first time he comes in, from X 6440:
  `until <B+9:B+8> <= 6470; press 1 a 40` hit him on the way, and
  `until d023 & 2 == 0; until <B+21> == 15`, then `a` held and
  `press 1 left 14; run 50` hit him again 28 frames after he stopped.
  He left at once and no ball was seen. A second hit 44 frames after a
  later stop did not stop the ball.
- After the last hit the ball still falls. Sonic stood still on the
  right ledge and lost the shield there; jumping away landed in the
  fire and threw him into the lava. Cross to the other ledge after the
  eighth hit as after the others; that was not tried.
- Then the camera goes on to the right. From a stand at X 6588, `a`
  held, `press 1 right 40; run 40` went over the capsule's top and
  `fe1f` turned `00`; running at it only bumped its side. "Sonic has
  passed Act 3" showed, and `fe11:fe10` turned 1024, Spring Yard Act 1,
  880 frames later.

## Object types seen

`0D` signpost, `13` lava ball maker, `14` lava ball, `15` swinging
platform, `26` monitor, `2F` grass platform on lava (bobbing, or sinking
and catching fire), `30` glass pillar, `31` weight or crusher on a
chain, `32` switch, `33` block Sonic can push, `35` fire on a grass
platform, `36` spikes, `41` spring, `46` brick, `4C` lava fall or
geyser maker, `4D` geyser, `4E` wall of lava, `51` blocks that break,
`52` sliding green blocks, `53` floor that collapses, `54` lava's hurt
zone, `55` bat, `78` Caterkiller, `79` lamppost, `71` an unseen wall,
`73` the boss, `74` its fire, `3E` the capsule.

## Monitors

| Act | X | Y | Holds |
| --- | - | - | ----- |
| 1 | 2576 | 1360 | Shield (broken; on the route) |
| 1 | 3952 | 861 | Not read. On the grass platform beside the way down |
| 1 | 3728, 3760, 3792 | 1201 | Not read: the walkthrough's three ring monitors. No way to them was found |
| 2 | 4112 | 1376 | Invincibility (broken on both clears; on the route) |
| 2 | 1168, 1200 | 976 | Not read |
| 2 | 1808 | 689 | Not read |
| 2 | 2416, 2448, 2480 | 1200 | Not read |
| 2 | 3824 | 1040 | Not read. Above the glass pillar by the switch |
| 2 | 3888, 3920 | 720 | Not read |
| 2 | 4587 | 1164 | Not read. In a cage; X and Y read off the screen |
| 3 | 2032 | 688 | 10 rings (broken; on the route) |
| 3 | 272 | 1264 | Shield (broken; on the route) |
| 3 | 2960 | 1456 | Life (broken; behind the false wall, on the route) |
| 3 | 3632 | 1073 | 10 rings (broken; on the route) |

Act 2 has a lamppost at X 1920, Y 668, off the route and not touched.
Act 3's is at X 5696, on the route just before the boss.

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
  being crushed (tested). At the twin spiked chandeliers, a false wall to
  the right of the right-hand one holds a life and a shortcut (tested;
  it was the only way on that was found). Three last chasms are
  crossed on chained blocks (tested: four weights).
- Boss: hit him once or twice from one ledge, then jump to the other
  before he sets the floor alight. Alternate (tested).
