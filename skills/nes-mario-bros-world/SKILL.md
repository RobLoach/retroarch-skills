---
name: nes-mario-bros-world
description: Plays Mario Bros. (World) on the Nintendo Entertainment System through RetroArch's MCP server. Use when GET_STATUS reports Mario Bros. (World) or the user asks to play Mario Bros., the single-screen game, not Super Mario Bros.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", and a core that publishes a memory map.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__GET_MEMORY_MAP mcp__retroarch__READ_CORE_MEMORY mcp__retroarch__RUN_FRAMES mcp__retroarch__PRESS mcp__retroarch__INPUT mcp__retroarch__LIST_CORES mcp__retroarch__LIST_PLAYLISTS mcp__retroarch__GET_PLAYLIST mcp__retroarch__WATCH mcp__retroarch__RUN_UNTIL mcp__retroarch__STEPS mcp__retroarch__GET_FRAME mcp__retroarch__OPTION
metadata:
  game: "Mario Bros. (World)"
  system: "Nintendo - Nintendo Entertainment System"
  cores: "fceumm_libretro"
  crc32: "C4C3949A"
---

# Mario Bros.

A single screen of platforms. Enemies come out of the pipes at the top and
walk down to the pipes at the bottom, again and again. Turn each one on its
back by hitting the platform under it from below, then touch it to kick it
away. A phase ends when every enemy is kicked.

What was played: the boot, one-player game A, Phase 1 cleared without
losing a life, the POW block, a lost life and the way back in, a game over,
and a pause. Only Shellcreepers were met. Phase 2 on, the other enemies,
the bonus phase and game B were not played, and two players only as far
as Phase 3 (Memory): what a guide says
of them is in [references/guide.md](references/guide.md), not tested.

## Quick start

1. `GET_STATUS`, then read `50`, 3 bytes: `01 00 02`, with `01` at `30` on
   the title screen, fits this game (Confirm the game).
2. From a paused load, one `STEPS` call starts Phase 1:
   `run 20; press 1 start 4; until 40 == 4` (Setup).
3. `WATCH` the line under Playing, once; again after loading content.
4. Stand on the floor under a lower platform, bump an enemy that walks
   over, climb up with a running jump and touch it (Playing). Every list
   carries `stop 48 < <lives>`.
5. After a death, go back and try again (Going back).

## Confirm the game

Call `GET_STATUS`. Its reply should name `nes` and `Mario Bros. (World)`.
If nothing is loaded, follow Setup first.

Then read `50`, 3 bytes. It is `01 00 02` from 20 frames after loading, on
the title screen, in play and paused. It is a weak
signature: three bytes of the game's own variables, since this game copies
no text or code into RAM and FCEUmm maps no ROM. Read `1ff` too, `C0`, and
on the title screen `30` is `01` and `41` is `00`. Super Mario Bros.
(World) reads `00 00 00` at `50` and `80` at `1ff`. Run some frames first:
after `LOAD_CONTENT` with `paused` on, RAM reads `FF` everywhere. The CRC
check is the better proof here.

- Memory matches: go on. If the name differs, the ROM is probably renamed:
  run the CRC check if you can, and tell the user what you found.
- Memory doesn't match: another game, or a hack of this one. Stop and tell
  the user what `GET_STATUS` reported.
- The read fails: run the CRC check. If it matches, go on to Setup to fix the
  core. Ask the user only if you can verify neither the memory nor the CRC.

**CRC check**, when you can read files: find the loaded file's path. The first
entry of `GET_PLAYLIST "content_history.lpl"` is the last game loaded: use it
when its file is named as `GET_STATUS` reported. Otherwise
`GET_PLAYLIST "Nintendo - Nintendo Entertainment System.lpl"` with `search`
set to that name finds it. If neither has it, skip the check. For a `.zip#`
path, read the `.nes` inside. Skip the 16-byte iNES header; the CRC32 of the
rest should be `metadata.crc32`. A mismatch means another dump, revision or
hack: go on, and tell the user that addresses may differ.

## Setup

Any NES core works if it publishes a memory map with system RAM at `0x0000`.
Only `fceumm_libretro` was played. `nestopia_libretro` publishes the same
RAM, but nothing was played on it.

- **Nothing loaded:** `LIST_CORES <content path>` lists the installed cores
  that can run the ROM. `LOAD_CONTENT` with `fceumm_libretro`, and `paused`
  on. RAM reads `FF` until a frame has run.
- **Check the memory:** `GET_MEMORY_MAP` must have regions covering
  `0x0000`-`0x07FF`, with an empty `space`. A read runs on across regions, and
  says `truncated` where memory nothing maps begins. If the map is missing or
  short, or lists only space `core` (RAM a core hands over without a map, at
  offsets that need not match the addresses here), tell the user and suggest
  one of the cores above.

After `LOAD_CONTENT` with `paused` on, one `STEPS` call starts one-player
game A: `run 20; press 1 start 4; until 40 == 4` (about 300 frames). The
title menu takes Start from 20 frames after loading. `40` turns `4` when
Mario can move, with PHASE 1 still written on the screen. The same list
starts a new game from the title screen after a game over, where `30` is
`01` again.

- **Title menu:** 1 PLAYER GAME A, 1 PLAYER GAME B, 2 PLAYER GAME A,
  2 PLAYER GAME B. `select` moves the cursor down one, and `29` holds it
  (`00` to `03`). `start` begins. Only the first was played.
- **Between phases** nothing needs pressing: `41` goes up by one about 220
  frames after the last kick, Mario is put back at X 68 on the floor, and
  `40` runs through other values before it is `4` again.
- **Game over:** `300` turns `00` when the last life is lost and `40` is
  `0B` under the words GAME OVER. The title screen is back, with `30` at
  `01`, within about 750 frames.

## Controls

| Action | RetroPad | Notes |
| ------ | -------- | ----- |
| Walk   | `left`, `right` | Mario speeds up as he goes and slides to a stop. |
| Jump   | `a` | Always the same height, however long it is held. |
| Pause  | `start` | `a` (the address, `0x000A`) reads `0E` while paused and `1E` in play. |
| Move the title cursor | `select` | |

`b`, `x`, `y`, `up` and `down` did nothing in play.

- **Walking.** A press of `n` frames from a standstill moves Mario about
  `n` pixels by the time he has stopped: `press 1 right 70; run 20` took
  him from 144 to 214, and 26 frames took him 26. He stops about 8 pixels
  after the button is let go. A change of direction costs about 10 frames
  of sliding the old way first.
- **A list's one-frame gap between presses resets his speed:** after
  `press 1 right 10; press 1 right 15` he moved 7 pixels in the second
  press. To walk without a gap, hold the direction with `INPUT` and use
  `until` on his X.
- **Jumping.** 55 pixels up in 18 frames and down again in 18, from one
  frame of `a` or 25. A jump from a standstill goes straight up and cannot
  be steered, `right` held or not. A jump from a walk carries on at the
  walking speed, a pixel a frame at full speed, for about 36 pixels.
- **Both sides of the screen join.** Walking off the right side brings
  Mario in on the left at the same height, and the enemies do the same.
- **Walking off the end of a platform** drops him almost straight down.

## Memory

Read these with `READ_CORE_MEMORY`. Addresses are system addresses, as listed by
`GET_MEMORY_MAP`.

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x0018` | 1 | Pad 1's buttons held: `01` right, `02` left, `80` A. Shows whether input arrives |
| `0x0029` | 1 | Title cursor, `00` to `03` |
| `0x0030` | 1 | `01` on the title screen, `00` in a game |
| `0x0040` | 1 | `04` while a phase is being played; `08` and `01` were read while a phase was starting, `0B` on game over. It keeps its last value on the title screen |
| `0x0041` | 1 | Phase, from `01`; `00` before the first game |
| `0x0044` | 1 | Enemies out now: up by one as each leaves a pipe for the first time, down by one at each kick. Phase 1 has three |
| `0x0048` | 1 | Lives in reserve: `02` at the start, `00` on the last life. It drops on the frame Mario is hit |
| `0x0070` | 1 | Uses left in the POW block, from `03` |
| `0x0095` | 3 | Score, two decimal digits a byte: `00 08 10` is 000810 on the screen |
| `0x000A` | 1 | `1E` in play, `0E` while paused |
| `0x0019` | 1 | Pad 1 again, with `80` (A) set only on the frame it is pressed. `0x001A` and `0x001B` are the same pair for pad 2 |
| `0x002A` | 1 | Counts down a frame at a time from `0A` and starts again |
| `0x002E` | 1 | Counts down to the next enemy, one each time `2A` starts again (11 frames). The enemy leaves its pipe, and `44` goes up, as it passes zero |
| `0x003A` | 1 | `00` in game A, `01` in game B |
| `0x004C` | 1 | Luigi's lives in reserve |
| `0x0071` | 1 | `0F` on the frame the POW block is hit, then down by one a frame to `00` |
| `0x0091` | 3 | High score, as the score is kept |
| `0x0099` | 3 | Luigi's score |
| `0x04B0` | 1 | `02` while the bonus phase runs, `00` in any other |
| `0x04B1` | 3 | The bonus clock: seconds as two decimal digits (`19`), tenths, and a count of the 6 frames in each tenth |
| `0x04B6` | 1 | Coins Luigi has taken in the bonus phase |

**Entities** are `0x20` bytes each, from `0x0300`: Mario at `300`, the
enemies and coins from `360` (`380`, `3a0`, ...). `320` and `340` stayed
empty in a one-player game. In each:

| Offset | Meaning |
| ------ | ------- |
| `+00` | `01` in use, `00` empty. Mario's turns `00` when the last life is lost |
| `+01` | Motion bits: `01` moving right, `02` left, `04` slowing, `40` falling, `80` rising. Mario is on a platform when `301 & 0xc0` is `0` |
| `+08` | Y: 8 less than the top of what it stands on. Floor `208`, lower platforms `160`, middle `112`, side ledges `120`, top platforms `64` |
| `+09` | X of its middle, 0 to 255. Mario and an enemy are each 16 wide |
| `+0C` | What it is doing, for an enemy: `79` walking, `76` walking fast, `204`, `206`, `208`, `210` on its back, `58` or `73`-`74` in the air after a bump, `235` kicked. Mario's is `79` on his feet and `169` once hit |
| `+02` | Frames an enemy takes over each pixel: `03` a Shellcreeper, `02` a Sidestepper, `01` the last enemy of a phase |
| `+0F` | Type: `01` Mario, `02` Luigi, `10` Shellcreeper, `20` Sidestepper, `40` coin, `A0` fireball, `F0` a bonus phase coin |
| `+10` | Mario's and Luigi's own buttons, as at `19` and `1B` |
| `+14` | `00` on an enemy at its usual speed, `02` on the last enemy of a phase |

**Two players.** From a paused load,
`run 20; press 1 select 4; run 6; press 1 select 4; run 6; press 1 start 4; until 40 == 4`
starts 2 PLAYER GAME A (`29` is `02`). Luigi is pad 2 and the entity at
`320` (type `02`), starting at X 196 on the floor under the lower right
platform, with his lives in reserve at `4c`. Everything under Playing
works for him with `2` for the pad and `32x` for `30x`. Phase 1 was
cleared with both pads driven from here, a call at a time with the game
paused between and rollbacks after four hits. Phases 2 and 3 were then
played the same way, Luigi alone after Mario lost his last life in
Phase 2.

- **Phase 2** puts five Shellcreepers out (`44` read `5`), in the slots
  `360` to `3e0`; a slot is a coin (`+0F` `40`) once its enemy is
  kicked. Cleared with about ten rollbacks.
- **Phase 3** is the bonus phase, TEST YOUR SKILL: no enemies, coins of
  type `F0` hanging in fixed places, and a clock of about 20 seconds.
  It ends by itself and `41` turns `4`. Luigi slid a long way after each
  press there (from X 36 round the side to 233), and took one coin, by
  jumping from the floor under it. Coins hung under a platform were not
  reached from the platform below.
- **The last enemy** was bumped with `until 389 - 329 <= 12`, more lead
  than the 5 the others take.
- **A chain of presses jumps too**, without `INPUT`:
  `press 2 left 9; press 2 left+a 4; press 2 left 26` cleared an enemy
  30 pixels away on the floor. The same chain from 28 pixels on a
  platform landed on the enemy.
- **Do not wait blind.** A wait of 540 frames let Mario drop off the
  respawn platform into an enemy, and brought a fireball.

- **Not in real time.** Queued (`queue: on`) beside a person, Luigi lost
  all three lives in Phase 1 without a kick. A call took 5 to 8 seconds to
  answer, about as long as an enemy stays on its back, and the game
  paused for 4 to 40 seconds whenever the queue ran dry.
- **Slow motion** makes a queue watchable but did not make it playable.
  It needs a RetroArch whose queued lists follow it; an older one
  refuses `OPTION set slow_motion on` while paused and runs a queue at
  full speed. At a ratio of 3 a poll came back about every 60 frames,
  at 10 about every 18. Deciding what to do took longer than the calls:
  one decision cost 84 frames at a ratio of 10 and Mario was hit
  meanwhile. What cleared the phases was calls that wait, with the game
  paused between them. Ask before turning it on or changing the ratio
  (Settings, Frame Throttle, Slow-Motion Rate), and turn it off after.
- **Walking speed grows with the run-up.** A press of 58 frames from a
  standstill took Mario 100 pixels, and a jump at X 99 after a run from
  X 2 carried Luigi clean over the POW block. The distances under
  Controls hold for short runs only.
- **Onto the POW block:** from a standstill at X 97, hold `right`,
  `run 10; press 1 a 4; until 301 & 0xc0 == 0`, and release at once:
  Mario landed on it at X 123. Jumped at X 99 after a 21 pixel run and
  with `right` kept held, Luigi touched down on it and slid off the far
  side.
- **The climb needs `INPUT`.** With presses instead
  (`press 2 right 8; press 2 right+a 4; press 2 right 40`) Luigi hit the
  platform from below and stayed on the floor.
- **Jump over a walking enemy** on the same level: when it is 30 pixels
  away, hold the direction towards it with `INPUT`, then
  `run 10; press 2 a 4; until 321 & 0xc0 == 0`. Done three times; with
  `run 5` he landed on it.
- **A fireball** is the entity at `420` (type `A0`, X at `429`, Y at
  `428`). It came after a wait of 540 frames with nobody moving, crossed
  the floor at about a pixel a frame, and later the lower right
  platform. It killed Luigi on the floor and Mario on the POW block.
  Jump over it the same way, `run 8` from 37 pixels.
- After a lost life, press a direction away from the nearer pipe at
  once: an enemy leaving it walks straight into the spot he lands on.

More of a published RAM map, not tested, is in
[references/ram-map.md](references/ram-map.md): confirm a value the first
time it is relied on.

**The screen** does not change between phases. Platform tops, in pixels,
with the X each covers:

| Platform | Top Y | X | Entity Y on it |
| -------- | ----- | - | -------------- |
| Top left, top right | 72 | 0-111, 144-255 | 64 |
| Middle | 120 | 64-191 | 112 |
| Side ledges | 128 | 0-31, 224-255 | 120 |
| Lower left, lower right | 168 | 0-95, 160-255 | 160 |
| POW block | 168 | 120-135 | 160 |
| Floor | 216 | 0-255 | 208 |

Enemies leave the two top pipes, walk the top platforms, drop through the
gap in the middle (X 112-143) or off an end, and work down to the floor,
where they walk into a bottom pipe and come out of a top one again. Two
that meet turn round. Which pipe the first one leaves differed between two
starts, so no list replays a phase: read where they are.

## Playing

Once, and again after loading content:

`WATCH "mx 309 my 308 mst 301 lives 48 out 44 phase 41 pow 70 e1x 369 e1y 368 e1h 36c e2x 389 e2y 388 e2h 38c e3x 3a9 e3y 3a8 e3h 3ac"`

That is 16 labels, all `WATCH` takes. Values are decimal. An empty slot
reads `0` everywhere, and a slot can hold a coin: read `36f`, `38f` or
`3af` when unsure (`40` is a coin).

Every list ends `stop 48 < <lives>`, with the number from the last reply.
Lives drop on the frame Mario is hit, so the list stops there.

**1. Wait under a lower platform.** Stand on the floor (`my` 208) under the
lower left (X 0-95) or lower right (X 160-255) platform, and wait for an
enemy to be on either (`e?y` 160): `until 368 == 160`, with
`stop 388 == 160; stop 3a8 == 160` for the other slots. Mario starts a
phase at X 68, under the lower left one. His X must be inside the
platform's range, or the jump misses it: at X 144 he jumps past the lower
right platform's end. Then read which way the enemy walks: bit `01` of
`361` (`381`, `3a1`) is right, `02` left. One on the other lower platform
walking away from the middle comes round the side of the screen and over
Mario.

**2. Bump it.** Jump when the enemy is over Mario. For an enemy at `369`
walking right:

`checkpoint; until 369 - 309 >= -5; press 1 a 4; run 40; stop 48 < <lives>`

For one walking left, `until 369 - 309 <= 5`. The jump takes about 8
frames to reach the platform. The score goes up by 10, the enemy is thrown
up, and it lands on its back about 40 frames after the press: `e?h` is
`204`. Check which slot shows it: two enemies that met over Mario had
turned round, and the jump caught the other one. A second bump turns an
enemy back on its feet.

**3. Climb up.** From the floor, only a running jump from the gap beside
the POW block lands on a lower platform. Walk out past the take-off point,
turn, and jump as Mario crosses it. For the lower left platform:

1. `INPUT set 1 right 1`, then `until 301 & 0xc0 == 0; until 309 >= 124`.
2. `INPUT release`, then `INPUT set 1 left 1`.
3. `until 309 <= 117; press 1 a 4; until 301 & 0xc0 == 0; stop 48 < <lives>`
4. `INPUT release`.

Mario lands at about X 76 on the platform. For the lower right platform,
the mirror: walk left to `309 <= 132`, hold `right`, and jump at
`309 >= 139`; he lands at about X 180.

The first step has to pass the take-off point by 7 pixels or more. Sent
with Mario at 116 and still sliding right, step 3 jumped at once, the
wrong way, into the POW block.

**4. Kick it.** Keep the direction held, or walk on, into the enemy:
touching it is the kick. `out` drops by one, the score rises by 800, and a
coin comes out of a top pipe. The jump itself kicks an enemy that lies
where it lands.

**How long it lies there.** About 500 frames from landing, measured once:
`e?h` goes `204`, `206`, `208`, `210`, 64 frames each for the first three,
and then it gets up and walks fast (`76`). The climb and kick above took
about 150 frames.

**Off the end of a ledge.** An enemy bumped from just behind is thrown
forward. With Mario on the floor at X 81 and the enemy walking right
towards the end of the lower left platform at 95,
`until 369 >= 84; press 1 a 4; run 40` threw it off the end, where it came
down on its back on the POW block at X 129. At `369 >= 77` it stayed on the
platform. A running jump at X 99 with `right` held then touched it there:
`INPUT set 1 right 1`, `until 309 >= 99; press 1 a 4; until 301 & 0xc0 == 0`.
Jumped from nearer the POW block, Mario hits it from below instead.

**The POW block.** Stand at about X 126 on the floor and `press 1 a 4`.
Every enemy on a platform is thrown onto its back, wherever it is; `pow`
drops by one. Two were turned over this way, one on the middle platform
and one on a top one, and both got up again before Mario could reach them.
Keep it for enemies on the lower platforms.

**Keep away from** an enemy on the same level. On the floor they walk to
the bottom pipes: standing still near X 20 on the floor got Mario hit.
Mario is faster than a Shellcreeper and ran into the back of one. An enemy
dropping from the platform above lands on him too: after a kick, look at
where the others are before walking on.

**Coins** slide down the platforms like enemies, in the same slots, and
are worth 800 when touched. They do no harm.

**The last enemy** of the phase walks a pixel a frame, three times as fast:
give the jump more lead. `until 369 >= 84` above was against the last one.

**After a lost life** Mario is put on a small platform at the top (X 116,
Y 40). He stays there until a direction is pressed, or about ten seconds.
Nothing was seen to hurt him there.

## Pitfalls

- The spawn side is not the same every game, so a list copied from an
  earlier game does not replay. Use the conditions, not frame counts.
- `until 308 == 208` is true at once when Mario is already on the floor,
  and so is any `until` on where he stands. To time a jump, wait on
  `301 & 0xc0`: `64` falling, `0` landed.
- A slot's X and Y stay `0` until it is used, and a difference from Mario's
  X then holds at once. Check `e?y` is the platform's value first.
- An enemy's X wraps at the sides of the screen: one at 250 walking right
  is at 4 a few frames later, and `369 - 309` jumps from large to negative.
  Add `until 369 < 60` (or `> 200`) before the distance, as the lists here
  do.
- A press straight after a press lets go for a frame first, which resets
  Mario's walking speed (Controls). Hold with `INPUT`, and release it
  before holding the other direction.
- `INPUT` stays held through `STATE rollback` and a state load. Release it
  after each climb.
- A list that waits on an enemy that never comes runs its 540 frames and
  answers `waiting`, while the others walk on. Look at the reply before
  sending the next list.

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
