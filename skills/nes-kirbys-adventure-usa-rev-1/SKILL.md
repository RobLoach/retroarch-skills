---
name: nes-kirbys-adventure-usa-rev-1
description: Plays Kirby's Adventure (USA) (Rev 1) on the Nintendo Entertainment System through RetroArch's MCP server. Use when GET_STATUS reports Kirby's Adventure (USA) (Rev 1) or the user asks to play it.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", and a core that publishes a memory map.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__GET_MEMORY_MAP mcp__retroarch__READ_CORE_MEMORY mcp__retroarch__RUN_FRAMES mcp__retroarch__PRESS mcp__retroarch__INPUT mcp__retroarch__LIST_CORES mcp__retroarch__LIST_PLAYLISTS mcp__retroarch__GET_PLAYLIST mcp__retroarch__WATCH mcp__retroarch__RUN_UNTIL mcp__retroarch__STEPS mcp__retroarch__GET_FRAME mcp__retroarch__OPTION
metadata:
  game: "Kirby's Adventure (USA) (Rev 1)"
  system: "Nintendo - Nintendo Entertainment System"
  cores: "fceumm_libretro"
  crc32: "5ED6F221"
---

# Kirby's Adventure

A side-scrolling platformer: Kirby walks, jumps and flies through stages
reached from doors in each level's hub, inhaling enemies and copying their
abilities. Stages scroll right; each ends at a door.

## Quick start

1. `GET_STATUS`, then read `0x0029`, 10 bytes: `48 A9 ?? 8D 00 E0 8D 01 20 4C`
   is this game, with any byte for `??` (Confirm the game).
2. Setup's steps reach the level 1 hub: the title, the file the user picks,
   the level card, then the stage 1 door.
3. `WATCH x 95:83 y b9 act 62c7 hp 597 lives 599 pow 5e3 clear 521`, once;
   again after loading content.
4. Play each stretch as one `STEPS` call with `stop 597 == 255`; after a
   death, `STATE rewind` back before it, or with rewind off `STATE rollback`
   to a `checkpoint` step that starts each risky room (Going back).

## Confirm the game

Call `GET_STATUS`. Its reply should name `nes` and
`Kirby's Adventure (USA) (Rev 1)`. If nothing is loaded, follow Setup first.

Then read `0x0029`, 10 bytes. It is `48 A9 ?? 8D 00 E0 8D 01 20 4C`, where
`??` varies: a short routine the game copies into RAM at power-on, there from
the title screen through play. Other revisions of the game may share the
routine.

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

Use `fceumm_libretro`, the only core this skill was tested with. Its map
places system RAM at `0x0000`-`0x07FF` and cartridge RAM at
`0x6000`-`0x7FFF`.

- **Nothing loaded:** `LIST_CORES <content path>` lists the installed cores
  that can run the ROM. `LOAD_CONTENT` with `fceumm_libretro` and `paused` on,
  so nothing runs before the first step. RAM reads `FF` until a frame has run.
- **Check the memory:** `GET_MEMORY_MAP` must have regions covering
  `0x0000`-`0x07FF` and `0x6000`-`0x7FFF`, with an empty `space`. A read runs
  on across regions, and says `truncated` where memory nothing maps begins. If
  the map is missing or short, or lists only space `core` (RAM a core hands
  over without a map, at offsets that need not match the addresses here), tell
  the user.

Check `OPTION show rewind` once. When it is `on`, a death is undone with
`STATE rewind`; when `off`, with `checkpoint` steps and `STATE rollback`
(Going back). It is the user's setting: don't turn it on.

Left running, an attract demo shows Kirby playing after a few seconds. Don't
take that for gameplay.

1. `STEPS run 120; press 1 start 4; run 90; press 1 start 4; run 90`. Repeat
   `press 1 start 4; run 90` until the title screen gives way to the file
   menu (`KIRBY 1/2/3`, `Delete Saved Game`). A Start pressed while the title
   is still appearing is dropped: after a paused load, the first one was.
2. The cursor starts on `KIRBY 1`. Ask the user which file to use; `PRESS 1 a 4`
   opens the highlighted file. Never choose `Delete Saved Game`.
3. A "LEVEL 1 VEGETABLE VALLEY" card appears and waits for input; one call
   goes through it into the hub: `STEPS press 1 a 4; run 120; press 1 start 4;
   run 180` (with the file already highlighted). This is a new file; one with
   progress may start elsewhere.
4. Kirby stands in the level hub at X 120, just right of the stage 1 door.
   Input is ignored for a moment: a 12-frame `left` straight away did nothing.
   `up` enters the door from X 98, and only starts a flight at X 78. Kirby
   slides on after walking, so step with taps that stop: an 8-frame tap moves
   him about 10 px. Tap with `press 1 left 8; run 30` until X is about 98,
   then `STEPS press 1 up 4; run 180`.
5. In the stage, Kirby's X (`0x0095`, `0x0083`) is `00`, `28`, and Y is
   `89`.

## Controls

Measured at 60 frames per second.

| Action | RetroPad | Notes |
| ------ | -------- | ----- |
| Walk   | `left`, `right` | About 1.1 px per frame. |
| Run    | double-tap a direction and hold the second tap | `STEPS press 1 left 2; run 2; press 1 left 36` covers 53 px against 44 for a plain 40-frame walk. |
| Jump   | `a` | `PRESS 1 a 3` rises 8 px and lands in about 20 frames. `PRESS 1 a 16` rises about 40 px and lands about 55 frames after the press. |
| Fly    | `up` (in the open) | Kirby puffs up and rises about 1.2 px per frame while `up` is held, keeps drifting up briefly after release, and floats. |
| Stop flying | `b` | Exhales; Kirby falls, about 80 px in 60 frames. |
| Inhale | `b` (held) | Holding `b` for 60 frames sucked in a Waddle Dee that started 57 px ahead, walking toward Kirby. |
| Swallow | `down` | With an enemy in the mouth. A Waddle Dee gives no ability ("NOTHING"). |
| Use power | `b` | With a power, `b` attacks instead of inhaling. Spark surrounds Kirby with sparks while held. |
| Drop power | `select` | Only while Kirby is idle; ignored during an attack. The power leaves as a bouncing star and `0x05E3` returns to `FF`. |
| Enter door | `up` | Only when Kirby overlaps the door. Anywhere else `up` starts flying. |
| Pause  | `start` | Shows a help screen for the current ability. |

## Memory

Read these with `READ_CORE_MEMORY`. Addresses are system addresses, as listed by
`GET_MEMORY_MAP`. Read each array as a range of its own (`0x0083`, 16 bytes),
not as one large dump. One request reads up to sixteen ranges: `address`
`627f`, `bytes` 16 and `more` `"83 16 95 16 b9 16"` reads every slot's use,
X, page and Y.

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x0596`, `0x0597` | 1, 1 | Health: max, current. `2F` is full (6 bars); each hit takes `08`. Bars on the HUD = current / 8, rounded up. Current is `FF` while Kirby is dying. |
| `0x0599` | 1 | Lives, as shown on the HUD (`04` on a new file). Drops by 1 about 300 frames after health reaches `FF`. |
| `0x0593` | 3 | Score / 10, low byte first (`68 01 00` = 3600). |
| `0x62C7` | 1 | Kirby's action: `00` standing, `14` walking, `22` in the air, `52` flying with `up` held, `54` floating puffed up, `02` inhaling, `1A` mouth full, `24` knocked back by a hit. Other values appear on slopes and during transitions. |
| `0x05E2`, `0x05E3` | 1, 1 | Power of the enemy in Kirby's mouth, and Kirby's current power: `FF` none (HUD "NORMAL"), `01` Spark. |
| `0x0521` | 1 | Level 1 stage clear bits; bit 0 is stage 1-1. It became `01` after clearing 1-1. |
| `0x0095`, `0x0083` | 1, 1 | Kirby's X: page, X within page. Absolute X = page * 256 + X. Reset to `00`, `28` on entering a stage room. |
| `0x00B9` | 1 | Kirby's Y, in level pixels; smaller is higher. Standing on the ground in the first room of stage 1: `89`. |
| `0x0084`, `0x0096`, `0x00BA` | 15 each | Other object slots (enemies, projectiles): X, page, Y, parallel to Kirby's at slot 0. |
| `0x627F` | 16 | Slot in use: `86` empty, anything else live. Slot 0 is Kirby. Dead slots keep their old X and Y, so check this first. |

The current room's terrain is at `0x67EE`: width and height in screens, then
from `0x67F6` the screen order (one byte per screen, left to right). Screen
`k`'s tiles are at `0x68C8 + k * 0xC0`, 16 columns by 12 rows of 16-pixel
tiles, row by row. A tile's collision is the byte at `0x7F00 + tile`: `FF`
empty, `0D` solid, `10`-`15` slopes. Kirby is in the screen listed at
position `X / 256` of the screen order, at column `(X mod 256) / 16` and row
`Y / 16`; standing on a floor in row `r` puts his Y near `r * 16 - 7`. Rooms
taller than one screen are untested.

## Playing

`WATCH` Kirby once, so every step answers with him and needs no read after
it: `x 95:83 y b9 act 62c7 hp 597 lives 599 pow 5e3 clear 521`. `95:83` reads
page and X as one value, which conditions take too: `until 95:83 >= 500`.
Watched values are decimal, while the tables here are hex. Then play each
stretch as one `STEPS` call, with `stop 597 == 255` to end it on a death, and
go back before the danger after one: `STATE rewind`, or with rewind off a
`checkpoint` step before a risky room and `STATE rollback`. Times are in
frames at 60 per second.

- Stages are lined with steps. When holding `right` stops changing X, Kirby
  is against one: `PRESS 1 right+a 16` clears a low step. For a tall wall,
  `PRESS 1 up+right 90`, then `PRESS 1 b 3` once `x` shows Kirby over it.
- **Fly high to cross a room:** `STEPS press 1 up 60`, then hold
  `INPUT set 1 up+right 1` and `STEPS run 540` until X stops growing (one
  request runs 540 frames at most; `PRESS` refuses 600). Kirby crosses near
  the top of the screen at about 0.7 px per frame, above most enemies. In
  stage 1's first room X stopped at 1007, within about 2,000 frames.
  `INPUT release`, then `STEPS press 1 b 3; run 120` exhales and lands.
- Touching an enemy cost one bar each time in stage 1, and the enemy
  touched was destroyed. Inhaling one (`b` held, facing it) costs nothing,
  and the puff of air Kirby exhales destroys an enemy it hits.
- **Copy an ability:** hold `b` facing an enemy within about 50 px until
  `0x05E2` changes, then `PRESS 1 down 3`. `0x05E3` shows the new power; a
  Sparky gave Spark (`01`).
- At the end of a room, stand in the doorway and `STEPS press 1 up 4; run
  150`. X returns to `00`, `28` in the next room. In stage 1's first room,
  two 8-frame `left` taps from X 1007 put Kirby in the door, at X 987.
- A stage's last door is marked with a star and leads to a GOAL bonus game:
  `STEPS press 1 a 4; run 600` with `queue: on` (a queued list has no
  540-frame limit). Kirby returns to the hub and the stage's bit in
  `0x0521` is set.
- In the level 1 hub, `up` enters stage 1's door from X 98 (not from 78).
  Stage 2's door was noted at X 245, not rechecked since stage 1's was found
  22 px off; `up` at X 257 did nothing there. Kirby must be within a few
  pixels of a door.

These are the single calls that were tested, written as `STEPS` lists of
the same frames. Queued play (`queue: on`) works here as in any game, but a
whole stage hasn't been queued and timed yet; a fresh route found that way
belongs in this section.

## Pitfalls

- `up` away from a door starts flying. Line Kirby up with the door first.
- While puffed up (`0x62C7` is `52` or `54`), `b` exhales instead of
  inhaling.
- After a death, Kirby respawns at the start of the room with full health
  about 300 frames after `0x0597` reaches `FF`.
- The file menu's three files are battery-backed saves. Opening an empty one
  starts a new game in it.

### STEPS and WATCH

- A `STEPS` or `RUN_UNTIL` request runs 540 frames at most (450 at 50fps);
  send it again while the reply says `waiting`. A queued list
  (`queue: on`) has no such limit, only each step.
- A `STEPS` call takes 4 `stop`s at most. Each is checked after every frame,
  wherever it sits in the list, and ends the whole call. One already true
  ends it at once: write `stop becomes <condition>` to wait for it to start
  holding.
- Put a `checkpoint` step first. Placed after an `until`, it may never run
  when a stop fires during the `until`, and `STATE rollback` then goes to an
  older checkpoint.
- `WATCH` takes 16 labels at most. Watched values come back in decimal.

### Going back

- With rewind on (`OPTION show rewind`), go back with
  `STATE rewind <seconds>`, not a save slot: after a death, a missed jump,
  or to try a stretch another way. It goes back through what has run,
  `STEPS` and `RUN_FRAMES` included, in whole seconds, and answers how far
  it went. A reply's frames say how long its call ran: divide them by the
  frame rate, round up, and add a second to stand before the call began.
  Asked for more than the buffer holds, it goes back as far as it can.
- With rewind off, or refused (under netplay, or with a replay open), start
  each risky list with a `checkpoint` step; `STATE rollback` returns to it.
  Don't turn rewind on: it is the user's setting.
- Either ends a queued `STEPS`, as any state load does. What `INPUT set`
  holds stays held. While paused, `GET_FRAME` shows the screen from before
  until a frame runs.

## Ask first

Save and load only the AI Agent save slots, 990-999, and never touch any
other slot.

Ask before calling `RESET`, `CLOSE_CONTENT`, or `WRITE_CORE_MEMORY`. These can
lose the user's progress. Ask which save file to play, and never choose
`Delete Saved Game` on the file menu.
