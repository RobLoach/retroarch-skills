# Sonic The Hedgehog: the special stage

A maze that turns around Sonic while he falls through it as a ball, with a
Chaos Emerald in a cage of diamond blocks. Special stage 1 was worked out
and won, with a list that replays; stages 2 to 6 were not entered. Read
the mechanics before trying another stage: the list for stage 1 is tuned
frame by frame and will not carry over.

## Getting in and out

- The [level select](level-select.md)'s item 19 starts stage 1 on a fresh
  boot; a published walkthrough says each later visit is the next stage.
  In play, it is entered by jumping
  into the giant ring past the signpost with 50 rings; that way in was not
  tried.
- `f601` is `10` (16) in the stage. `fe1f` is `00` there, so leave the
  acts' `stop fe1f == 0` out of every list.
- `fe56` is the number of emeralds: it turned `01` the frame the emerald
  was touched. The stage ends about 120 frames later: `f601` turns `0C`
  (12) while a results screen pays 100 a ring, and from the level select the game then
  starts Green Hill Act 1 with the emerald kept. `fe17` read `01` after
  stage 1.
- Rings count in `fe21:fe20`.

## How it moves

Sonic's record is at `d000` as in an act: X `d009:d008`, Y `d00d:d00c`,
X and Y speed `d011:d010` and `d013:d012`, status `d023` (`02` set in the
air). All of these are in the maze's own coordinates, which do not turn.

- **Angle.** `f781:f780` is the maze's angle, 65536 to a turn, and
  `f783:f782` is added to it every frame: 64 at the start, a turn in 1,024
  frames. Write θ for the angle in degrees (angle * 360 / 65536).
- **Gravity** pulls toward the bottom of the screen, which in the maze is
  the direction (sin θ, cos θ): straight down the map at θ 0, toward +X at
  90, up the map at 180, toward -X at 270. It adds about 0.16 pixels a
  frame to Sonic's speed.
- **`left` and `right`** push along the screen's horizontal, which in the
  maze is (cos θ, -sin θ) for `right`: +X at θ 0, up the map at 90. The
  push is weak. It is kept at `d015:d014`, signed, grows by 12 for each
  frame held (256 is 1 pixel a frame) and shrinks by 12 for each frame let
  go. It cannot fight gravity; it steers across it.
- **Jump** (`b`) throws Sonic at 6.5 pixels a frame straight
  against gravity, and only from a surface (`d023 & 2 == 0`). A full hold
  rose 120 pixels in 30 frames; `press 1 b 3` is a shorter hop. Pressed
  while Sonic slid up a wall at θ 134 to 154, it did nothing, though
  `d023` read `04`.
- **Blocks that change the turning.** An `R` block flips the sign of
  `f783:f782`. Another block doubled it from 64 to 128, by its place an
  `UP`. `DOWN` blocks were not touched. Touching a GOAL block makes
  `f783:f782` climb (192, 384 and on) and ends the stage with no emerald.

## Reading the maze

The maze is a grid of 24-pixel blocks in the low RAM, one byte a block,
`0x80` bytes a row. For Sonic at X, Y:

- row = (Y + 0x44) / 24 and column = (X + 0x14) / 24, rounded down;
- the block there is at console address row * `0x80` + column, which as a
  core offset is that number XOR 1 (the stage 1 emerald, row 56 column 39,
  is at `1c26`).

Sonic collides as a square of 2 by 2 blocks: the block at that row and
column, the one to its right, and the two under those. So he cannot pass a gap one block
wide, and one broken diamond is not a way in: two side by side must go.
He picks up what is under his middle: the emerald was taken with
X 907, Y 1274, which is row (Y + 0x50) / 24, column (X + 0x20) / 24.

Read the whole maze once: `READ_CORE_MEMORY` `1000`, 8448 bytes, covers
stage 1 (rows 32 to 67). Swap each pair of bytes before reading rows out.

| Value | Block |
| ----- | ----- |
| `00` | Empty |
| `01`-`24`, `2C` | Wall |
| `25` | Bumper (not touched) |
| `27` | GOAL: ends the stage |
| `29`, `2A`, `2B` | `UP`, `DOWN`, `R` |
| `2D`, `2E`, `2F`, `30` | Diamond, from untouched to one touch left; it shows `4B`-`4E` for a few frames while changing, then is `00` |
| `3A` | Ring |
| `3B` | Emerald; it showed `46` once taken |
| `41` | Passable until Sonic has gone through the `4A` beside it, then `2C`, a wall |

A diamond takes four touches. Pressed against one, Sonic touches every
diamond in his 2 by 2 square, about once every 10 to 15 frames.

## Stage 1

`#` wall, `o` ring, `d` diamond, `E` emerald, `G` GOAL, `R` `U` `D` the
turning blocks, `B` bumper, `g` and `s` the `41` and `4A` blocks.

```
     333333333344444444445555555555666666
     012345678901234567890123456789012345
 32  .........######.....................
 33  .........#....#.....................
 34  .........#....#.....................
 35  .........#....#.....................
 36  .........#....#.....................
 37  .........#....#.....................
 38  ..........#oooD.....................
 39  ..........#ooo.D....................
 40  ..........#.....D###................
 41  ..........#..ooo....###.............
 42  ..........#..ooo.ooo...#............
 43  ...........R.....ooo.oo.#...........
 44  ............####.....oo.#...........
 45  ................####Roo.#...........
 46  .....GGGGG..........#...B...........
 47  .....#...#..........#.o.#...........
 48  .....#...#..........#.o.#...........
 49  .....B...B..........#.o.#...........
 50  .....#...#..........U...#...........
 51  ....#.oooR##U##....U.....#..........
 52  ...#..ooo......#...#.....#..........
 53  ..#..o.......o..#..#..#..R##...###G.
 54  ..#.oo.#ddd#.oosR###.ooo....###...G.
 55  ..#.oo.doood.oosg...ooooo.........G.
 56  ..B.oo.doEod.oosgoooooBoo#.ooooo..G.
 57  ..#.oo.doood.oosg...ooooo.........G.
 58  ..#.oo.#ddd#.oos####.ooo....###...G.
 59  ..#..o.......o..#..#..#..R##...###G.
 60  ...#..ooo......#...#.....#..........
 61  ....#.oooR##U##....#..o..#..........
 62  .....#...#..........R.o.#...........
 63  .....B...B..........#.o.#...........
 64  .....#...#..........#.o.B...........
 65  .....#...#..........#.o.#...........
 66  .....GGGGG..........#...#...........
 67  ....................GGGGG...........
```

Sonic starts at X 976, Y 736 (row 33, column 41), in the chute at the
top. The emerald's cage is rows 54 to 58, columns 37 to 41, in the middle
of a room. That room has a chute straight up and one straight down
(columns 36 to 38), each ending in GOAL blocks: with gravity up the map
and Sonic at those columns he is lost, which is how the failed tries ended.

Left alone for about 440 frames, Sonic falls all the way to just under
the cage, flips the turning twice and doubles it once on the way, and
comes to rest in the
room's bottom-left corner at X 820, Y 1395 with `f783:f782` at 128.

**The list that won**, from the level select menu with the cursor on
item 0, in four calls:

1. `STEPS press 1 up 2; run 10; press 1 up 2; run 10; press 1 start 4; until f601 == 16; until f783:f782 != 0`
2. `STEPS until f783:f782 == 128; until f781:f780 == 448; stop f601 != 16`.
   It answers `waiting` with Sonic at X 820, Y 1395.
3. `STEPS until f781:f780 == 448; stop f601 != 16`
4. `STEPS checkpoint; press 1 right+b 30; press 1 right 25; press 1 b 20; run 15; press 1 right 22; press 1 right 10; run 7; press 1 right 20; run 10; press 1 left 2; run 12; press 1 left 8; press 1 left 40; stop 1c26 != 59; stop f601 != 16`.
   It stops on its first stop after 206 frames, at X 907, Y 1274, with
   `fe56` at `01`.

Sent from the level select twice, it ended the same both times, and once
each on `picodrive_libretro` and `blastem_libretro` with the same numbers.
Keep each call as written: joining 2 and 3, or adding the entry steps to 2, runs
past the 540 frames a call may take and shifts everything after.

What call 4 does: with gravity straight down (angle 448) Sonic jumps from
the corner up the left side of the cage, touching the diamonds at rows 56
and 57, column 37, as he passes. A second jump from that wall sends him
up and left; he falls back onto it as gravity swings toward +X. `right`,
which is up the map by then, is held to slow his slide down the wall, so
that he hangs at Y 1277 to 1280, his square on rows 56 and 57, for about
50 frames while both diamonds wear away. Then gravity carries him through
the gap along row 56 onto the emerald.

## Working out another stage

1. Enter it, wait for `f783:f782` to turn nonzero, and save a state to an
   AI Agent slot. Read the maze and find the emerald, the GOAL blocks and
   Sonic.
2. Run with nothing pressed in steps of 40 to 60 frames and follow him on
   the map. Stage 1 delivered him to the cage on its own.
3. Pick the face of the cage he can be pressed against: the one gravity
   points into when he is beside it. Work out when from the angle.
4. `WATCH` the two diamonds, `d015:d014` and Y, and steer in calls of 6
   to 12 frames, with a `checkpoint` first in each and
   `stop f601 != 16; stop <emerald's offset> != 59`.
5. The stage replays exactly from the same state. When a try fails, load
   the slot and send the same lists up to the last good point; then join
   them into as few calls as fit in 540 frames each.
