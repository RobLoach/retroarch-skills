---
name: md-sonic-the-hedgehog-usa-europe
description: Plays Sonic The Hedgehog (USA, Europe) on the Sega Mega Drive - Genesis through RetroArch's MCP server. Use when GET_STATUS reports Sonic The Hedgehog (USA, Europe) or the user asks to play the first Sonic the Hedgehog.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", and a core that hands over the console's work RAM, such as Genesis Plus GX, PicoDrive or BlastEm.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__GET_MEMORY_MAP mcp__retroarch__READ_CORE_MEMORY mcp__retroarch__RUN_FRAMES mcp__retroarch__PRESS mcp__retroarch__INPUT mcp__retroarch__LIST_CORES mcp__retroarch__LIST_PLAYLISTS mcp__retroarch__GET_PLAYLIST mcp__retroarch__WATCH mcp__retroarch__RUN_UNTIL mcp__retroarch__STEPS mcp__retroarch__GET_FRAME mcp__retroarch__OPTION
metadata:
  game: "Sonic The Hedgehog (USA, Europe)"
  system: "Sega - Mega Drive - Genesis"
  cores: "genesis_plus_gx_libretro picodrive_libretro blastem_libretro"
  crc32: "F9394E97"
---

# Sonic The Hedgehog

A fast side-scrolling platformer: run right through each act, keep at least
one ring so a hit isn't fatal, and pass the signpost at the end.

## Quick start

1. `GET_STATUS`, then read `fffc`, 4 bytes: `6E 69 74 69` with `80` at
   `f008` is this game (Confirm the game).
2. From a paused load, `STEPS` with
   `until f601 == 4; run 200; press 1 start 4; until f601 == 12; until fe1f == 1`
   starts Green Hill Act 1. It answers `waiting` once: send
   `until f601 == 12; until fe1f == 1` after it (Setup).
3. `WATCH` the line under Memory, once; again after loading content.
4. `INPUT set 1 right 1`, then play each stretch as one `STEPS` call of
   "run until a wall, jump it" with `stop d025 != 2; stop fe1f == 0`
   (Playing), or follow the
   route and notes for [Green Hill](references/zone-1.md).
5. After a death, go back and try again (Going back).

## Confirm the game

Call `GET_STATUS`. Its reply should name `mega_drive` and
`Sonic The Hedgehog (USA, Europe)`. If nothing is loaded, follow Setup first.

Then read `fffc`, 4 bytes, and `f008`, 1 byte. `fffc` is `6E 69 74 69` from
the Sega logo on: the boot marker `init`, with each pair of bytes swapped
(Memory says why). Sonic The Hedgehog 2 keeps the same marker, so also check
`f008`: this game's sound driver keeps `80` there from the Sega logo on,
through the title, the act cards and play, where Sonic 2 leaves `00`. Both
are still `00` in the first frames after loading: `RUN_FRAMES 200` first.

- Memory matches: go on. If the name differs, the ROM is probably renamed:
  run the CRC check if you can, and tell the user what you found.
- Memory doesn't match: another game, or a hack of this one. Stop and tell
  the user what `GET_STATUS` reported.
- The read fails: run the CRC check. If it matches, go on to Setup to fix the
  core. Ask the user only if you can verify neither the memory nor the CRC.

**CRC check**, when you can read files: find the loaded file's path. The first
entry of `GET_PLAYLIST "content_history.lpl"` is the last game loaded: use it
when its file is named as `GET_STATUS` reported. Otherwise
`GET_PLAYLIST "Sega - Mega Drive - Genesis.lpl"` with `search` set to that
name finds it. If neither has it, skip the check. For a `.zip#` path, read
the `.md` inside. The format has no header: the CRC32 of the whole file
should be `metadata.crc32`. A mismatch means another dump, revision or hack:
go on, and tell the user that addresses may differ.

## Setup

No installed Mega Drive core published a memory map with the console's own
addresses when this was written. `genesis_plus_gx_libretro`,
`picodrive_libretro` and `blastem_libretro` each hand over the 64K of work
RAM in space `core`, from `0`, and all three gave the same bytes at the same
offsets. Prefer them in that order. Every address in this skill is such an
offset, not a console address (Memory).

The skill was written on Genesis Plus GX. On the other two, the start list
below, Green Hill Act 1 and the special stage were played with the same
lists and no life lost. Two things differ: BlastEm's buttons (Controls),
and PicoDrive's answers to the Act 1 route
([zone-1.md](references/zone-1.md)), so check `x` in every reply there.

- **Nothing loaded:** `LIST_CORES <content path>` lists the installed cores
  that can run the content. `LOAD_CONTENT` with the first of them that's in
  the list above, and `paused` on.
- **Check the memory:** `GET_MEMORY_MAP` must list a `system` region from
  `0`, `10000` long, in space `core`. If a core lists a region with an empty
  `space` instead, it publishes console addresses, and the offsets here need
  not apply: confirm with the signature before trusting any of them, and
  tell the user if it fails. If there is no RAM at all, tell the user and
  suggest one of the cores above.

From a paused load, this `STEPS` list reaches play:

```
until f601 == 4; run 200; press 1 start 4; until f601 == 12; until fe1f == 1
```

It needs about 565 frames, so the first call answers `waiting` on its
fourth step with `f601` at `8C` (140): send `until f601 == 12; until
fe1f == 1` to finish. `f601` turns `04` when the title screen starts, but
Start is ignored while the title fades in: pressed 60 or 120 frames after
`04` it was dropped, at 200 it worked. If a call ends with `f601` still `4`,
send `press 1 start 4; until f601 == 12; until fe1f == 1`. After Start,
`f601` is `8C` while the act card shows, then `0C` (12), about 240 frames
later. Wait for `0C`, not for `fe1f` alone, which is already `01` under the
card. Sonic then stands at X 80 with 3 lives.

Left alone, the title screen starts a demo: `f601` passes `88` and `fff0`
is `01` while it plays. Getting out of it was not tested; pressing Start
and waiting for `f601` `4` is the likely way. `8C` is an act loading, so
wait, and `10` is a special stage (Pitfalls).

**Level select and debug mode.** Two button codes on the title screen, not
memory writes: one starts any act, the special stage or the Final Zone, the
other lets Sonic fly through an act to scout it.
[references/level-select.md](references/level-select.md) has both.

## Controls

| Action | RetroPad | Notes |
| ------ | -------- | ----- |
| Move   | `left`, `right` | Speeds up slowly: about 128 frames from a stand to top speed. |
| Jump   | `b` | On every core. `a` and `y` jump too, except on BlastEm. Hold longer to jump higher, up to 12 frames; the table under Playing (Jump height) has the numbers. A tap rises 39 pixels and a full jump 100. Sonic is a ball in the air and destroys badniks he touches. |
| Roll   | `down` while moving | Only with `left` and `right` let go; holding `right+down` does nothing. A rolling Sonic destroys badniks too. |
| Duck   | `down` while standing | |
| Pause  | `start` | `f63a` is `01` while paused. |

`x`, `l`, `r` and `select` do nothing. The console's A, B and C buttons are
the RetroPad's `y`, `b` and `a`, for reading a button code written for the
console. On `blastem_libretro` they are `b`, `a` and `r` instead, and `y`
does nothing: `a` and `r` jump there as well, and a list that names `y`
or `a` as a console button needs them swapped
([level-select.md](references/level-select.md)).

## Memory

Read these with `READ_CORE_MEMORY`. Addresses are offsets into the work RAM
the core hands over (space `core`), not the console's addresses. The core
keeps each 16-bit word in the host's byte order, so the two bytes of every
pair are swapped: a byte the console has at `$FFxxxx` is at offset
`xxxx XOR 1` (console `$FFF600`, the game mode, is `f601`; `$FFFE12`, lives,
is `fe13`), and a word at an even console address has its high byte at
offset + 1. Write words as `high:low`, such as `d009:d008`. A published RAM
map for this game converts the same way.

`WATCH` these once, so every step answers with them:
`mode f601 x d009:d008 y d00d:d00c xv d011:d010 st d023 rout d025 rings
fe21:fe20 lives fe13 zone fe11:fe10 timeron fe1f inv d031:d030`. Watched
values come back in decimal, while this table is in hex. Speeds are signed
words: a value over 32767 is negative (65024 is -512, moving left or up).

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `f601` | 1 | Game mode: `00` Sega logo, `04` title screen and level select, `0C` in an act, `8C` act loading or its title card, `88` the demo loading, `10` special stage |
| `ffe1` | 1 | `01` once the level select code is entered ([level-select.md](references/level-select.md)) |
| `ffe3`, `ffe0` | 1, 1 | `01` once the debug code is entered (the same file) |
| `fffb` | 1 | `01` while debug mode is on in an act; `fe08` is `01` while Sonic is its flying cursor |
| `fff0` | 1 | `01` while the title screen's demo plays |
| `f605` | 1 | Buttons held this frame: `40` the console's A (RetroPad `y`), `20` C (`a`), `10` B (`b`), `08` right, `02` down; on BlastEm `40` is `b`, `20` `r` and `10` `a`. Use it to check input arrives |
| `f63a` | 1 | `01` while paused |
| `fe11`, `fe10` | 1, 1 | Zone, act (0-based). `fe11:fe10` is `0` in Green Hill Act 1, `1` in Act 2, `2` in Act 3. Zones: `00` Green Hill, `01` Labyrinth, `02` Marble, `03` Star Light, `04` Spring Yard, `05` Scrap Brain; Marble follows Green Hill in play. In decimal, as `WATCH` gives it, `fe11:fe10` is zone * 256 + act: 512 is Marble Act 1. The Final Zone is zone `05` act `02` (1282), with Sonic starting at X 8512 |
| `fe13` | 1 | Lives, as shown |
| `fe21:fe20` | 2 | Rings |
| `fe1f` | 1 | `01` while the act's timer runs. It turns `00` when Sonic passes the signpost: the act is cleared |
| `fe22`, `fe25` | 1, 1 | Timer minutes, seconds |
| `fe05:fe04` | 2 | Frames played in the act; it counts from the act's first frame |
| `f7cd` | 1 | `01` while the game has taken the controls: the walk off screen after the signpost |
| `fe29:fe28` | 2 | Low word of the score, in tens: `000A` shows 100 |
| `fe2c` | 1 | `01` while invincible from a monitor; `d033:d032` counts its frames down from 1200. The stars are records at `d200` and `d240`, type `38` |
| `fe2d` | 1 | `01` while Sonic has a shield, from a monitor: the next hit takes the shield and leaves the rings. Its record is at `d180`, type `38` |
| `fe2f` | 1 | `01` while speed shoes last; `d035:d034` counts their frames down from 1200 |
| `fe31` | 1 | Number of the last lamppost touched in this act; `00` is none, and it returns to `00` in the next act. Green Hill Act 2's is `01` (at X 4874), Act 3's is `04` |
| `fe33:fe32`, `fe35:fe34`, `fe37:fe36` | 2 each | Sonic's X, Y and rings as saved at that lamppost (4880, 620 and 28 at Act 2's). The rings are saved but not given back after a death |
| `f64d` | 1 | `01` in an act with water (Labyrinth) |
| `f647:f646` | 2 | Y of the water's surface; it sways a few pixels (184 to 199 at the start of Labyrinth Act 1) |
| `fe15:fe14` | 2 | Seconds of air left: 30 out of water, 1 less each second under it |
| `f7ab` | 1 | `01` during a boss fight: the screen is locked. It set at X 10752 in Green Hill Act 3, and cleared when the capsule opened |
| `f7a6` | 1 | `00` before and during a boss, `01` once it is beaten, `02` once the capsule is opened |
| `d009:d008` | 2 | Sonic's X in the level, in pixels. An act starts at 80 |
| `d00d:d00c` | 2 | Sonic's Y in the level. Larger is lower |
| `d011:d010`, `d013:d012` | 2, 2 | X and Y speed, signed, 256 per pixel a frame. Top running speed is 1536; a jump starts at -1664 |
| `d015:d014` | 2 | Speed along the ground, signed; over 1536 downhill and in loops |
| `d023` | 1 | Status bits: `01` facing left, `02` in the air, `04` rolling or jumping as a ball, `08` standing on an object, `20` pushing against a wall or solid object, `40` underwater, where he moves at about half speed |
| `d025` | 1 | `02` under control, `04` hurt and thrown back, `06` dead, `08` dead and counting down to the restart |
| `d03b:d03a` | 2 | Frames until the act restarts after a death, from 60 down; the life is taken as it starts |
| `d03f:d03e` | 2 | Frames for which `left` and `right` are ignored, from 30 down. The game sets it when Sonic loses his footing on a steep slope, and he slides back meanwhile |
| `d031:d030` | 2 | Frames of safety after a hit, from 120 down |
| `d027` | 1 | Angle of the ground under Sonic: `00` flat, `FC` (252) a gentle uphill to the right, `D4` (212) a ramp too steep to climb from a stand |
| `d03d` | 1 | `01` during a jump Sonic made himself; `00` on the ground |
| `d03c` | 1 | Record number of the object Sonic stands on, counted from `d000`: its record is at `d000` + this * `0x40`. Only current while `d023` has `08` set |
| `d01d` | 1 | Animation: `05` standing, `08` ducking, `02` rolling, `1A` hurt, `18` dying |
| `f701:f700`, `f705:f704` | 2, 2 | Camera's left and top edge. Screen X = X - left; the screen is 320 by 224 |
| `f72f:f72e` | 2 | The lowest the camera may go. Sonic dies when his Y passes this + 224, the bottom of the screen, rings or not. It changes along an act |
| `f72b:f72a` | 2 | The furthest right the camera may go: 9407 in Green Hill Act 1, where the signpost stands at about X 9570. It grows once a boss is beaten |
| `f761:f760`, `f763:f762`, `f765:f764` | 2 each | Sonic's top speed `0600`, acceleration `000C` a frame, and braking `0080`. Speed shoes double the first two, to `0C00` and `0018` |

**Objects** are records of `0x40` bytes from `d800`: badniks, rings, springs,
spikes, monitors. For the record at `B`:

| Offset | Meaning |
| ------ | ------- |
| `B+1` | Type; `00` is an empty slot |
| `B+9:B+8` | X in the level |
| `B+d:B+c` | Y in the level |
| `B+11:B+10` | X speed, signed (a Motobug walks at `FF00`, 1 pixel a frame left) |
| `B+21` | Collision. The top two bits say what a touch does: `00` with the rest nonzero is a badnik (a Motobug is `0C`), which a ball destroys and a walk into hurts; `40` is a pick-up (a ring is `47`, a monitor `46`). All `00` is no touch at all: scenery, a Motobug's exhaust, a rock, and also spikes, which hurt by being stood on |
| `B+20` | On a boss, the hits left: 8 at the start |
| `B+29` | Subtype. On a monitor it says what is inside: `02` a life, `03` speed shoes, `04` a shield, `05` invincibility, `06` 10 rings |

Types seen in Green Hill: `40` Motobug (ground; its exhaust puff is also
`40`, with collision `00`), `1F` Crabmeat (ground, on ledges), `2B` Chopper
(leaps straight up through bridges), `22` Buzz Bomber (flies), `36` spikes,
`41` spring, `25` ring, `26` monitor, `11` bridge log, `3B` rock, `18` a
platform (moving or still; solid from above only, so Sonic can jump up
through it), `3C` a wall that breaks when Sonic rolls into it at top speed,
`3D` the boss (three records), `48` its wrecking ball, `3E` the capsule.
Marble's boss is type `73` and Spring Yard's `75`, each with 8 at `B+20`
in its first record; Spring Yard's floor blocks are `76`.

Objects load as the camera nears, into the first free record, so a badnik's slot
differs between visits. Read 14 bytes from each of 16 records in one request
(`address` `d800`, `bytes` 14, `more` `"d840 14 d880 14 ..."`), then again
from `dc00`; a busy screen uses about 30 records.

**Not tested.** The rest of the published RAM map is in
[references/ram-map.md](references/ram-map.md), converted to these offsets
but not checked in the game: the other game modes, the loop chunks and
the other cheat flags. [references/rules.md](references/rules.md)
has what a published walkthrough says of the game's rules and hazards,
also not checked. Read both before playing past Green Hill, and
confirm a value or a tip the first time you rely on it.

## Playing

Times are in frames at 60 per second. Hold right with `INPUT set 1 right 1`
and leave it held; lists below assume it.

**Read the layout first** in an act with no route. `a400` holds it, one
byte for each chunk of 256 by 256 pixels, in rows of `0x80` bytes of which
the first `0x40` are the foreground. The chunk at column X / 256, row
Y / 256 is at `a400` + row * `0x80` + column, and that offset XOR 1,
since bytes are swapped in pairs: read whole rows and swap each pair.
`00` is empty space; the other numbers differ by zone, so match a few
to the screen (in Marble `20` was solid wall and `16` a staircase). A
row of chunks that ends in wall is a dead end: in Marble Act 3 this
showed the lower of two roads led nowhere, after many tries on it.

**End every list standing still.** A list that ends with Sonic moving
is not finished: the next one starts from somewhere else. Brake with a
few frames of the other direction (`press 1 left 6; run 8`) and check
`xv` reads 0. Braking takes off half a pixel a frame of speed each
frame: 8 frames from 4 pixels a frame.

**Run and climb.** The default, and the fastest. It runs until Sonic pushes
against a step, wall or rock, jumps it, and goes on:

```
checkpoint; until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0; until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0; until d023 & 0x20 != 0; press 1 b 30; until d023 & 2 == 0; stop d025 != 2; stop fe1f == 0
```

- `stop d025 != 2` ends the call on a hit or a death; `stop fe1f == 0` on
  passing the signpost. Keep both on every list.
- A reply of `waiting` only means no wall came in 540 frames: send it again.
  One call covered 3,500 pixels of Green Hill Act 1, loop included.
- It keeps Sonic's speed, which ramps and loops need, but he runs upright:
  any badnik in the way hurts him.

**Hop along.** Where there are badniks. Sonic is a ball for all but a frame
or two, so what he touches is destroyed:

```
checkpoint; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; press 1 b 30; until d023 & 2 == 0; stop d025 != 2; stop fe1f == 0
```

Eight hops take 350-490 frames and cover 700-1,700 pixels. It crossed
both Chopper bridges and both Crabmeat ledges in Green Hill Act 1 unhurt,
and climbs steps as it goes. It loses speed, so it stalls on steep ramps and
can't take a loop: if `x` is no further on after a call, or `xv` reads over
32767 with right held, switch to a run-up.

**Run-up**, for a steep ramp or a loop Sonic slid back from. A nonzero
`d03f:d03e` in a reply is the sign: the game has locked `left` and `right`
for up to 30 frames because he lost his footing. `INPUT release` first,
since a held `right` fights the `left`:

```
checkpoint; press 1 left 50; press 1 right 170; stop d025 != 2
```

Then `INPUT set 1 right 1` again. Backing up 50 frames cleared a ramp in
Green Hill Act 1; its loop took 90 to 150, by where Sonic had stalled,
and too long a run-back rolled him into a badnik
([zone-1.md](references/zone-1.md)). Add `stop d009:d008 >= <past it>` to
see it worked, and `STATE rollback` to try another length.

**One badnik.** Find its record, then jump when it is near, so Sonic is in
the air as he crosses it. For a badnik in the record at `dac0`:

```
checkpoint; until dac9:dac8 - d009:d008 <= 110; press 1 b 30; until d023 & 2 == 0; stop d025 != 2
```

A gap of 70 to 110 at running speed cleared a Motobug and a Chopper. A
running jump at top speed lasts about 61 frames and carries 300 pixels.

**Jump height.** The jump starts at 6.5 pixels a frame upward
(`d013:d012` 63872), and letting go of the button while Sonic is still
rising faster than 4 cuts him to 4. So each frame held adds about 6
pixels, and from 12 frames on it makes no difference:

| Frames held | Y at the top, less than standing | Feet rise | Frames in the air |
| ----------- | -------------------------------- | --------- | ----------------- |
| 1 | 34 | 39 | 39 |
| 2 | 40 | 45 | |
| 3 | 47 | 52 | 44 |
| 5 | 59 | 64 | 49 |
| 7 | 70 | 75 | 53 |
| 9 | 80 | 85 | 56 |
| 11 | 89 | 94 | 60 |
| 13 or more | 95 | 100 | 62 |

Sonic's Y is his middle, and it reads 5 more the frame he curls up (684
standing, 689 as a ball on the same floor), so his feet rise 5 more than
his Y shows. A ledge of ground has to be lower than the feet rise to be
mounted from a stand. Use a short jump under a low ceiling or a hazard
overhead, and where a long time in the air would carry him too far.

**Gaps from a stand.** With the jump button held (Pitfalls: hold it with
`INPUT`), how long the direction is held sets how far a level jump
carries: 9 frames 29 pixels, 17 frames 52, 26 frames 81, 36 frames 101,
the whole jump about 106. Sonic slows near the top of a jump, so a short
tap of the direction does little. A run-up of 20 to 30 pixels with the
direction held throughout carried 146, and 70 pixels of run-up over 200:
then let go, or hold the other way, for the last 15 frames to land
short. A low ceiling cuts a jump: where one comes up short, look at the
frame for an overhang before changing the timing.

**Moving platforms.** `d023 & 8` is set while Sonic stands on an object.
`stop becomes d023 & 8 == 8` ends a list as he lands on one, and
`stop becomes d023 & 2 == 0` as he lands on anything. Wait on the
platform's own X or Y (`until <B+d:B+c> >= ...`) before the jump, not
on a count of frames.

**Spikes** hurt from above only; Sonic can push against their side. From a
stand against them, with right held, how long `b` is held sets how far the
jump carries: `press 1 b 3` 40 pixels, `b 7` about 75, `b 12` 107.

**Springs** throw Sonic up when he lands on them. Running into a spring's
side only sets the pushing bit, and the run-and-climb list then jumps onto it.
A yellow spring's launch reads `d013` = 246: `stop d013 == 246` ends a
list as it fires, to steer the flight with `INPUT` from there. From a stand
against its side, `press 1 left+b 8` (or `right+b`) hops onto it.

**Breakable walls** (type `3C`) stop a run and a jump alike. Back up far
enough to reach top speed (`xv` 1536) before the wall, `INPUT release`,
then `press 1 down 4; run 60` rolls through all of them.

**Pits.** Add `stop d00d:d00c - f72f:f72e >= 200` where the ground is
missing: it fired about 2 frames before the death, in time for
`STATE rollback`. Standing ground there reads 172 or less, so a lower
number ends the call for nothing.

**Stalls.** `stop becomes d03e != 0` ends a list the moment Sonic loses
his footing on a slope, rather than after he has slid back.

**Rings** are the health. With any rings a hit sets `d025` to `04`, throws
Sonic back, scatters them and gives 120 frames of safety (`d031:d030`).
The throw is away from what hit him and about 96 pixels long, with no
control: on a ledge that is often into the pit or the lava, so stand
where a hit would throw him onto ground or against a wall;
control returns (`d025` `02`) when he lands. With none it kills. After a
hit, pick up one ring before the next badnik, or go back. The safety does
not cover spikes: landing on them with 7 of its frames left took all 10
rings, and with none it would have killed.

**Monitors** (type `26`) break when Sonic lands on them or jumps into them
as a ball; read `B+29` first to see what one holds. Worth a detour: a
shield (`04`) before a hard stretch, and a life (`02`). Each zone's file
lists the ones found there, with their positions.

**Act clear.** `fe1f` turns `00` as Sonic passes the signpost and the tally
plays without input. The next act is ready about 900 frames later:
`until fe10 != 0; until f601 == 12; until fe1f == 1` waits for Act 2 (send
it again while it answers `waiting`). Rings start again from 0.

**Bosses.** `f7ab` turns `01` as the fight starts. Find the boss's records
(type `3D` in Green Hill, `73` in Marble, `75` in Spring Yard) by reading
the types from `d800`; its record is not at a fixed address. Put `stop <B+20> < <hits left>` on each list,
so a call ends on the hit. `B+21` reads `00` while he flashes after a
hit (39 frames on Marble's). After the last, `f7a6` is `01`; run right to the
capsule (type `3E`), push against its side and `press 1 b 30` to land on
the button on top. `fe1f` turns `00`, and the next zone loads about 1,070
frames later: `until f601 == 12; until fe1f == 1`, sent again while it
answers `waiting`.

**Queued play.** Once a list works, send it with `queue: on` and end it on
an `until`, not a `stop`: the game plays on, and a `STEPS` call with no
steps reports where it is (`queued`, then `idle` when it has run dry).
Three hits on the Green Hill boss landed this way.

**Zones.** Each zone has a file with what was tested there (routes, boss,
monitors, positions) and what a published walkthrough says of it, in play
order: [1 Green Hill](references/zone-1.md),
[2 Marble](references/zone-2.md), [3 Spring Yard](references/zone-3.md),
[4 Labyrinth](references/zone-4.md), [5 Star Light](references/zone-5.md),
[6 Scrap Brain](references/zone-6.md) and the
[7 Final Zone](references/zone-7.md). Read a zone's file on entering it.
Green Hill was played through: Act 1 has a route of 12 calls, and
Acts 2 and 3 and the boss have notes from one clear each. Marble Act 1
was cleared once, Act 2 twice, the second time from its file, and Act 3
and its boss once; all have their lists. Nothing past Marble was played.

## Pitfalls

- Don't put a stop on `xv` being 0 to catch a stall: it is 0 for a frame of
  any jump beside a wall, and ends the call there.
- The pushing bit (`d023 & 0x20`) can be already set when a list starts.
  The lists above begin with the jump or an `until`, not a `stop` on it; if
  you do stop on it, write `stop becomes d023 & 0x20 != 0`.
- A jump from a slope leaves at right angles to the ground, so a jump on an
  uphill throws Sonic backwards. Jump from flat ground where you can.
- Rolling needs `left` and `right` let go: `INPUT release` first.
- A death (`d025` `06`, then `08`) takes a life and restarts the act from X
  80 about 340 frames later; `f601` passes through `8C` again. Wait with
  `until fe13 != <lives before>; until f601 == 12; until fe1f == 1`.
  With a lamppost touched (`fe31` nonzero) the restart is at the lamppost,
  with the clock as it was there and no rings (seen before the Green Hill
  boss). Prefer going back (Going back) to dying.
- Being crushed kills with rings in hand, and so does a fall off the
  bottom of the screen (use the pit stop under Playing). Lava does not:
  it hurts like a badnik.
- From Marble on, the general lists are not enough: they walk into lava
  and under crushers. Read the zone's file.
- Landing within a few pixels of a platform's edge at speed, the next jump
  may not register before Sonic runs off. Land slower, or back up on the
  platform first.
- The run-and-climb list jumps blind, and has jumped a step onto spikes.
  Hop along where the way ahead is not known.
- After `STATE rollback` the game can still see `b` as held, and a fresh
  `press 1 b` then does not jump: use `press 1 a` in the first list after
  a rollback. It happened once with no rollback too.
- A `press` straight after a `press` lets every button go for a frame,
  and letting go of the jump button cuts the jump: `press 1 left+a 3;
  press 1 a 20` rises as a 3-frame hop. For a full jump whose direction
  changes on the way, hold the button with `INPUT set 1 a 1`, send the
  directions as `press` steps, and `INPUT release` after.
- Pressed against a wall, the jump button once did nothing: step back a
  few pixels and jump from there.
- `fe05:fe04` counts the act's frames from 0. Moving hazards keep time by
  it, so `WATCH` it where a jump has to be timed.
- `GET_FRAME` right after `STATE rollback` or a load can show a black or old
  screen. `RUN_FRAMES 1` first.
- Save states belong to the core that made them. One saved under
  `genesis_plus_gx_libretro` won't load in another core.
- With 50 rings at the signpost a giant ring appears, the way into a special
  stage (`f601` `10`), which plays by other rules:
  [references/special-stage.md](references/special-stage.md) has them, and
  a list that wins stage 1. Running past the giant ring skips it.

### STEPS and WATCH

- A `STEPS` or `RUN_UNTIL` request runs 540 frames at most (450 at 50fps).
  A list whose `run` and `press` frames add up to more is refused. One that
  runs out inside an `until` answers `waiting` and the step it was on: send
  the list again from that step. A queued list (`queue: on`) has no such
  limit, only each step.
- A `STEPS` call takes 32 steps and 4 `stop`s at most. Each stop is checked
  after every frame, wherever it sits in the list, and ends the whole call.
  One already true ends it at once: write `stop becomes <condition>` to wait
  for it to start holding.
- Put a `checkpoint` step first. Placed after an `until`, it may never run
  when a stop fires during the `until`, and `STATE rollback` then goes to an
  older checkpoint.
- `WATCH` takes 16 labels at most. Watched values come back in decimal.

### Going back

- With rewind on (`OPTION show rewind`), go back after a death or a misstep
  with `STATE rewind <seconds>`: the seconds the call ran, rounded up, plus
  one. Don't turn rewind on; it is the user's setting.
- With rewind off, start risky lists with a `checkpoint` step, and
  `STATE rollback` to it.

## Ask first

Save and load only the AI Agent save slots, 990-999, and never touch any
other slot.

Ask before calling `RESET`, `CLOSE_CONTENT`, or `WRITE_CORE_MEMORY`, and
before `LOAD_CONTENT` while a game runs. These can lose the user's progress.

Ask before any `OPTION set`. The options are the user's settings:
`recording` and `streaming` send the session out, and `cheevos_hardcore`
shuts every tool out until the user turns it off.
