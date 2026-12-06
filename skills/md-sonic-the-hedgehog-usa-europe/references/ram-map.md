# Sonic The Hedgehog: the rest of the RAM map, not tested

Everything here is taken from the published RAM map for this game (Sonic
Retro's), converted to the offsets this skill uses. None of it was checked
in the running game: where an entry was checked, it is in
[SKILL.md](../SKILL.md#memory) instead. Treat a value here as a strong lead,
confirm it the first time you rely on it, and move it to SKILL.md once it
holds.

The conversion, as in SKILL.md: a byte the map has at `$xxxx` is at offset
`xxxx XOR 1`; a word at an even `$xxxx` is `xxxx+1:xxxx` as `high:low`; a
longword at `$xxxx` is the bytes at `xxxx+1`, `xxxx`, `xxxx+3`, `xxxx+2`,
most significant first.

## Game state

| Offset | Bytes | Map address | Meaning |
| ------ | ----- | ----------- | ------- |
| `f601` | 1 | `$F600` | Further game modes: `08` demo, `14` continue screen, `18` ending, `1C` credits |
| `fe11` | 1 | `$FE10` | Zone `06` is the ending; `00`-`05` are tested and in SKILL.md. The game plays them in the order Green Hill, Marble, Spring Yard, Labyrinth, Star Light, Scrap Brain |
| `fe10` | 1 | `$FE11` | Act `03` only for Scrap Brain Act 3, which is stored as Labyrinth Act 4 |
| `fe1b` | 1 | `$FE1A` | Set on a time over (the timer reaching 9:59) |
| `fe1a` | 1 | `$FE1B` | Extra-life flags: bits 1 and 2 set once the lives for 100 and 200 rings are given |
| `fe19` | 1 | `$FE18` | Continues |
| `fe03:fe02` | 2 | `$FE02` | Nonzero restarts the act |
| `fe0f:fe0e` | 2 | `$FE0E` | Low word of a counter of frames since boot |
| `f637`, `f636`, `f639`, `f638` | 4 | `$F636` | Random number seed and last result |
| `fff3:fff2` | 2 | `$FFF2` | Which demo is playing |
| `fff9` | 1 | `$FFF8` | Console: bit 7 outside Japan, bit 6 PAL. It read `80` here |

## Power-ups and lampposts

| Offset | Bytes | Map address | Meaning |
| ------ | ----- | ----------- | ------- |
| `d033:d032` | 2 | Sonic `$32` | Frames of invincibility left, from 1200 (SKILL.md has this one tested) |
| `d281`, `d2c1` | 1 each | `$D280`, `$D2C0` | `38` while the third and fourth invincibility stars exist (SKILL.md has the first two tested) |
| `fe30` | 1 | `$FE31` | A copy of the lamppost number; it read the same as `fe31` |

## Controls and locks

| Offset | Bytes | Map address | Meaning |
| ------ | ----- | ----------- | ------- |
| `f604` | 1 | `$F605` | Buttons newly pressed this frame, same bits as `f605` |
| `f603`, `f602` | 1, 1 | `$F602`, `$F603` | Held and newly pressed buttons as Sonic's moves read them; these stop following the pad while the game holds the controls |
| `f7c9` | 1 | `$F7C8` | Bit 0 set: pad ignored. Bit 7 set: Sonic ignores objects |
| `f7cb` | 1 | `$F7CA` | Set on Labyrinth's water slides: only jumping works |
| `f7cc` | 1 | `$F7CD` | Set when Sonic enters the giant ring at the end of an act |
| `f73f:f73e` | 2 | `$F73E` | Where the camera holds Sonic vertically; `0060` normally, shifting as he looks up or ducks |

## Water (Labyrinth, Scrap Brain Act 3)

| Offset | Bytes | Map address | Meaning |
| ------ | ----- | ----------- | ------- |
| `f649:f648`, `f64b:f64a` | 2, 2 | `$F648`, `$F64A` | The water's surface without its sway, and the level it is moving to |
| `fe15:fe14` | 2 | `$FE14` | Air: the game warns at 24, 19 and 14 seconds left and counts down from 11. The count itself is tested and in SKILL.md, with the water flag and surface |
| `d023` | 1 | Sonic `$22` | One more status bit: `10` jumped out of a roll (left and right are locked until he lands) |

## Bosses and the end of an act

| Offset | Bytes | Map address | Meaning |
| ------ | ----- | ----------- | ------- |
| `f7d1:f7d0` | 2 | `$F7D0` | Badniks destroyed without touching the ground, for the chain bonus |
| `f7d3:f7d2`, `f7d5:f7d4` | 2, 2 | `$F7D2`, `$F7D4` | Time bonus and ring bonus in the tally |

In a boss's own record at `B` (find it among the objects, as in SKILL.md):
`B+31:B+30` and `B+39:B+38` are its base X and Y, and `B+3f` counts frames
of its flash after a hit, during which it can't be hit again. The hits left
(`B+20`) and the flags `f7a6` and `f7ab` are tested and in SKILL.md.

## More of an object's record

For the record at `B`, beside the fields in SKILL.md:

| Offset | Map offset | Meaning |
| ------ | ---------- | ------- |
| `B+0` | `$01` | Render flags: `01` flipped left-right, `80` drawn on screen last frame. On Sonic, `40` is set while he is on the far half of a loop |
| `B+13:B+12` | `$12` | Y speed, signed |
| `B+17`, `B+16` | `$16`, `$17` | Half its height, half its width |
| `B+1d`, `B+1b` | `$1C`, `$1A` | Animation number, and the frame shown |
| `B+21` | `$20` | Collision, more types than SKILL.md saw: top bits `80` hurts on any touch, `C0` is special (the lamppost, Caterkiller, Yadrin). The low six bits pick the size |
| `B+23` | `$22` | Status: `01` flipped, `08` Sonic stands on it, `20` Sonic pushes it, `80` a badnik or boss destroyed |
| `B+22` | `$23` | Its number in the table at `fc00` that remembers destroyed badniks, taken rings and broken monitors |
| `B+25`, `B+24` | `$24`, `$25` | Routine, a multiple of 2, and a second routine or a solid flag |
| `B+27` | `$26` | Angle: `00` flat, `40` a wall rising on the left, `80` ceiling, `C0` a wall rising on the right. On Sonic this is `d027` |

The records before `d800` are fixed: Sonic at `d000`, the HUD at `d040`
(type `21`, which was read there), the act's title cards and the game over text at `d080`-`d140`,
the tally's cards at `d580`-`d740`, water surfaces at `d780` and `d7c0`.
There are 96 records from `d800` to `efff`.

On Sonic, `d037` and `d036` are the ground's angle under his front and rear
sensor.

## Terrain

- `a400`-`a7ff`: the act's layout, one byte for each 256-pixel chunk, in
  rows of `0x80` bytes: `0x40` of foreground, then `0x40` of background. Its
  bytes are swapped in pairs like all the rest, so the chunk the map has at
  `$A400 + n` is at offset `(a400 + n) XOR 1`.
  Tested in Marble Act 3: SKILL.md, Playing, says how to read it.
- `f7ad`, `f7ac`: the two chunk numbers that are loops in this act; `f7af`,
  `f7ae`: the two that are S-tubes. Green Hill and Star Light only. With the
  layout row, these say where the loops are before Sonic reaches them.
- `0000`-`a3ff` holds the chunks themselves and `b000`-`c7ff` the 16-pixel
  blocks they are made of.

## Cheat flags and cheat codes

The level select and debug flags are tested and in SKILL.md, set by the
title screen's button codes. Setting any flag directly is a memory write:
see Ask first in SKILL.md.

RetroArch's cheat file for the game (`Sonic The Hedgehog (World) (Action
Replay).cht`) gives console addresses that convert the same way. Its
codes for lives, rings, zone and act, air and debug mode land on the
offsets used here. Its one-hit codes for the first three bosses write the
hits at `d920`, `d820` and `da20`: the Green Hill boss was at `d920`, but
Marble's hits were at `d8a0` and Spring Yard's at `daa0` when each act was
reached by flying in debug mode, so those addresses depend on what else is
loaded. The slow-motion pause control (`b` while paused, with `ffe0` set)
and frame advance (`a`) were not tried.
