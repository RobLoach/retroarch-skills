---
name: nes-super-mario-bros-world
description: Plays Super Mario Bros. (World) on the Nintendo Entertainment System through RetroArch's MCP server. Use when GET_STATUS reports Super Mario Bros. (World) or the user asks to play it.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", and a core that publishes a memory map.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__GET_MEMORY_MAP mcp__retroarch__READ_CORE_MEMORY mcp__retroarch__RUN_FRAMES mcp__retroarch__PRESS mcp__retroarch__INPUT mcp__retroarch__LIST_CORES mcp__retroarch__LIST_PLAYLISTS mcp__retroarch__GET_PLAYLIST mcp__retroarch__WATCH mcp__retroarch__RUN_UNTIL mcp__retroarch__STEPS mcp__retroarch__GET_FRAME mcp__retroarch__OPTION
metadata:
  game: "Super Mario Bros. (World)"
  system: "Nintendo - Nintendo Entertainment System"
  cores: "fceumm_libretro nestopia_libretro mesen_libretro quicknes_libretro"
  crc32: "D445F698"
---

# Super Mario Bros.

A side-scrolling platformer: run right through each level, avoid or stomp
enemies, clear pits and pipes, and touch the flagpole at the end.

## Quick start

1. `GET_STATUS`, then read `0x07FF`: `A5` is this game (Confirm the game).
2. From a paused load, one `STEPS` call starts 1-1:
   `run 120; press 1 start 4; until 770 == 1; until e == 8` (Setup).
3. `WATCH` the line under Memory, once; again after loading content.
4. `INPUT set 1 right+b 1`, then play each obstacle as one `STEPS` call with
   `stop e == 11; stop b5 > 1`, queued with `queue: on`, or follow the
   [1-1 route](references/route-1-1.md).
5. After a death, `STATE rewind` back before the obstacle, or with rewind
   off `STATE rollback` to a `checkpoint` step, and try again (Going back).

## Confirm the game

Call `GET_STATUS`. Its reply should name `nes` and
`Super Mario Bros. (World)`. If nothing is loaded, follow Setup first.

Then read `0x07FF`, 1 byte. The game writes `A5` there at power-on and keeps
it through the title screen, the demo and play; Kirby's Adventure, for one,
leaves `FF`. Run some frames first: after `LOAD_CONTENT` with `paused` on,
RAM reads `FF` everywhere until the first frame has run.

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
`fceumm_libretro`, `nestopia_libretro`, `mesen_libretro` and
`quicknes_libretro` all do. Prefer them in that order.

- **Nothing loaded:** `LIST_CORES <content path>` lists the installed cores
  that can run the ROM. `LOAD_CONTENT` with the first of them that's in the
  list above, and `paused` on. RAM reads `FF` until a frame has run.
- **Check the memory:** `GET_MEMORY_MAP` must have regions covering
  `0x0000`-`0x07FF`, with an empty `space`. A read runs on across regions, and
  says `truncated` where memory nothing maps begins. If the map is missing or
  short, or lists only space `core` (RAM a core hands over without a map, at
  offsets that need not match the addresses here), tell the user and suggest
  one of the cores above.

Check `OPTION show rewind` once. When it is `on`, a death is undone with
`STATE rewind`; when `off`, with `checkpoint` steps and `STATE rollback`
(Going back). It is the user's setting: don't turn it on.

To start: `RUN_FRAMES 120`, `PRESS 1 start 4`, `RUN_FRAMES 200`, then read
`0x0770`. The first Start after loading is often dropped; if it is still `00`,
press Start again. `0x0770` turns `01` during the "WORLD 1-1" card, before
Mario can move. Play has begun when `0x0772` is `03` and `0x000E` is `08`,
about 180 frames after Start. Don't judge by position: Mario's X is `0x28` on
the title screen too, and `0x000E` is already `08` there.

After `LOAD_CONTENT` with `paused` on, one `STEPS` call starts the game:
`run 120; press 1 start 4; until 770 == 1; until e == 8` (about 280 frames).
Only wait for `e == 8` once `0x0770` is `01`, because of the title screen
value above. After a `RESET`, or any time the attract demo may already be
playing, a Start only returns to the title, and `until 770 == 1` then waits
out its 540 frames into the next demo; press twice instead:
`press 1 start 4; run 30; press 1 start 4; until 770 == 1; until e == 8`.

## Controls

| Action | RetroPad | Notes |
| ------ | -------- | ----- |
| Move   | `left`, `right` | Mario keeps sliding after release. |
| Jump   | `a` | Hold longer to jump higher: 12 frames is a hop, 32 a full jump. |
| Run, fireball | `b` | Hold with a direction. |
| Pause  | `start` | |

## Memory

Read these with `READ_CORE_MEMORY`. Addresses are system addresses, as listed by
`GET_MEMORY_MAP`. Read each array as a range of its own (`0x0087`, 5 bytes),
not as one large dump. One request reads up to sixteen ranges: `address`
`6e`, `bytes` 5 and `more` `"87 5 cf 5 f 5"` reads every enemy's page, X, Y
and active flag.

Better, `WATCH` the ones you need once, so every step answers with them and
needs no reads after it. One call covers Mario and four enemy slots:
`st e air 1d x 6d:86 y ce vs b5 spd 57 e0 f e0x 6e:87 e1 10 e1x 6f:88 e2 11
e2x 70:89 e3 12 e3x 71:8a`. Watched values come back in decimal, while this
table is in hex: `57` running shows `40` (`0x28`), and `ce` on the ground
shows `176` (`0xB0`). Conditions take either: `stop e == 0xB` is
`stop e == 11`. A slot that isn't active keeps a stale X, so trust an
enemy's X only while its `0x000F` flag is `01`.

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x0770` | 1 | Game mode: `00` title screen, `01` playing |
| `0x0772` | 1 | `01` world card or loading, `03` level running |
| `0x0776` | 1 | Bit 0 set while paused |
| `0x074A` | 1 | Buttons the game sees this frame (`10` = Start); use it to check input arrives |
| `0x07F8` | 3 | Timer digits, one per byte (`03 09 09` = 399) |
| `0x000E` | 1 | Player state: `08` normal, `0B` dying (enemy or time up), `06` dying in a pit, `09` growing, `0A` shrinking, `03` going down a pipe, `02` into a sideways pipe, `07` entering an area, `04`/`05` flagpole and walk to the castle, `00` between areas or lives |
| `0x001D` | 1 | `00` ground, `01` jumping (up and down), `02` walked off a ledge, `03` on flagpole |
| `0x009F` | 1 | Vertical speed, signed: `FC` jump start, `00` at the top, up to `04` falling |
| `0x0057` | 1 | Horizontal speed, signed: `18` walk, `28` run |
| `0x006D`, `0x0086` | 1, 1 | Page, X. Absolute X = page * 256 + X |
| `0x00CE` | 1 | Y. On the ground = `B0` at either size; one block up = `0x10` less |
| `0x00B5` | 1 | `01` on screen, `02` and up below it (fell into a pit) |
| `0x071A`, `0x071C` | 1, 1 | Screen's left edge: page, X |
| `0x0723` | 1 | Nonzero while the screen can't scroll: bonus rooms, the flagpole |
| `0x074E` | 1 | Area type: `01` above ground, `02` underground |
| `0x079E` | 1 | Counts down after a hit; enemies can't hurt Mario while it's nonzero |
| `0x04AC` | 4 | Mario's hitbox on screen: x1, y1, x2, y2 |
| `0x04B0` | 20 | Enemy hitboxes, 4 bytes per slot; `FF FF FF FF` while off screen |
| `0x000F` | 5 | Enemy slots 0-4 active |
| `0x0016` | 5 | Enemy type: `06` Goomba, `00` green Koopa. A slot can also hold an object that isn't an enemy, such as `31`, the flag over the castle; ignore those |
| `0x001E` | 5 | Enemy state: `04` stomped |
| `0x006E`, `0x0087`, `0x00CF` | 5 each | Enemy page, X, Y (`B8` = on ground) |
| `0x0058` | 5 | Enemy speed: `F8` left, `08` right |
| `0x0756` | 1 | Power-up: 0 small, 1 big (2 blocks tall), 2 fire |
| `0x075A` | 1 | Lives minus one (`00` = last life) |
| `0x075F`, `0x075C` | 1, 1 | World, level (0-based) |
| `0x0760` | 1 | Area index within the world, as in the warp table. It changes when the next level loads, so it marks a clear: `00` to `01` after 1-1, about 640 frames after the flag |

The terrain is a tile map at `0x0500`: two screens of 16 columns by 13 rows.
Screen `n` starts at `0x0500 + (n & 1) * 0xD0`; the tile at row `r`, column
`c` is `start + r * 16 + c`, covering X `n * 256 + c * 16`. Rows 11-12 are
ground, and a block `h` high sits in row `11 - h`. Tiles: `00` empty, `54`
ground, `61` stair block, `51` brick, `C0` question block with a coin, `C1`
question block with a power-up, `C4` used block, `C2` coin, `52` underground
brick, `10`/`11` top of a pipe Mario can go down, `12`/`13` top of any other
pipe, `14`/`15` pipe sides, `1C`-`21` sideways pipe, `24`/`25` flagpole. A
missing `54` in rows 11-12 is a pit. Only columns up to just past the
screen's right edge (left edge + 256) are current; read again as Mario
advances.

## Playing

Times are in frames at 60 per second. Gap = enemy absolute X - Mario
absolute X. A condition takes it as it is: `6e:87 - 6d:86` is the gap to
the enemy in slot 0 (`6f:88 - 6d:86` slot 1, and so on), below zero once the
enemy is behind Mario. `until 6e:87 - 6d:86 <= 50` runs until it is 50 or
less, with no arithmetic on a value read a moment ago. Check the slot is
active (`0x000F` `01`) first: an empty slot's stale X never comes nearer,
and the call waits out its 540 frames.

With the `WATCH` above, `INPUT set 1 right+b 1` once to keep running right,
and play each obstacle as one `STEPS` call. Its reply carries the watched
values, so no read is needed after it:

```
until 6d:86 >= 412; press 1 a 20; until 1d == 0; stop e == 11; stop b5 > 1
```

- Always add `stop e == 11; stop b5 > 1`. A death then stops the call within
  a few frames instead of running on.
- `stop f == 1` (or `10 == 1` and so on) stops when an enemy slot spawns. It's
  a cheap way to learn where the next enemies are before committing.
- Several obstacles can go in one list, and a replay after a rewind or a
  rollback is deterministic.
- Hold or release `right+b` with `INPUT set` and `INPUT release`, not inside
  `STEPS`. It stays held through `STATE rewind` and `STATE rollback`.
- With rewind on, after a death `STATE rewind` the call's frames over 60,
  rounded up, plus one: Mario is back before the obstacle, with no
  checkpoint planned and no save slot touched. With it off, a `checkpoint`
  step at the start of each list and `STATE rollback` do the same. Either
  way, going back and one replay cost two calls.

**Queued, the game plays on between calls.** With `queue: on`, `STEPS`
answers at once with `queued` (steps left) and runs after whatever is still
queued; the game pauses only when the queue runs dry. Send the next stretch
as soon as a call answers, two stretches ahead: a stretch of 4-5 seconds is
shorter than writing the next call. A reply with `idle` says the queue ran dry
and for how many milliseconds; send two at once to get ahead again. A stop
ends the whole queue, lists behind it too. The next reply, from any call,
says how it ended (`previous`: which stop, on which step), and a queued call
then drops its own steps (`discarded`): go back and queue again. A rewind, a
rollback, a state load or `RESET` also ends the queue. Empty `steps` with `queue: on`
only asks where it got to.

World 1-1 has a tested route of five queued calls, 18 calls in all against
48 one stretch at a time: [references/route-1-1.md](references/route-1-1.md).

**Obstacles.** Each is one `STEPS` call, with the two death stops above.

- **Stomp:** stand still, with `0x0057` at `00`. When an approaching enemy's
  gap is 18-22, `STEPS press 1 a 12; run 24`, then check its state is `04`.
  For the enemy in slot 0: `STEPS until 6e:87 - 6d:86 <= 22; press 1 a 12;
  run 24`.
  The stomp lands when Mario's hitbox bottom (y2) reaches the enemy's top (y1)
  while they overlap in X and `0x009F` is positive (falling). For two Goombas
  close together, a running jump over both is safer than stomping.
- **Jump over:** while walking, at gap ~50, `press 1 right+a 20` to `32`.
  While running (`0x0057` at `28`), a hop of `a 10-14` at gap 45-60 clears one
  Goomba or a pair. The four Goombas around X 1950-2030 in 1-1 need a full
  jump (`a 24` from X 1912): short hops land among them.
- **Pipe, wall or stairs:** walk into it, then `press 1 right+a 32` to `35`.
  That clears 4 blocks; repeat to climb.
- **Pit:** 2 wide, a walking full jump from the edge. 3 wide, `STEPS press 1
  right+b 20; press 1 right+b+a 28`: the run reaches the edge, then the jump.
- **Power-up:** jump into a `C1` block from below. The mushroom slides along,
  bounces off pipes, and grows Mario on touch, so letting it come to Mario
  usually works. Big Mario survives one hit by shrinking.
- **Down a pipe:** stand on a pipe topped with `10`/`11`, no more than 12
  pixels right of its left edge, and `STEPS press 1 down 8; until e == 3`. To
  leave by a sideways pipe, walk into it.
- **Flagpole:** from the top step of the last staircase, `STEPS press 1
  right+b 8; press 1 right+b+a 30; press 1 right+b 40`. Done when `0x001D` is
  `03` or `0x000E` is `04` or `05`; a grab near the bottom of the pole skips
  `03`. In 1-1 the last staircase can be climbed and the pole reached in one
  call from its third step (Y `0x80`), holding `right+b`: `press 1 a 30; until
  1d == 0; press 1 a 30; until 1d == 0; stop 1d == 3`. That grabbed the pole
  at Y `0x3B`.

## Pitfalls

- After a move, check `0x0057`; brake with a few frames of `left` before
  standing still.
- Blocks 3 up leave little headroom: a full jump under them bonks and drops
  Mario short.
- Leaving this route costs: jumping off the top of pipe 2 instead of
  following it ran into a goomba at x 678.
- Pressing `a` while `0x001D` is `02` (walked off a ledge) does nothing. After
  stepping off blocks or a pipe, wait for `1d == 0` before the jump.
- `1d == 0` also means landing on top of blocks: a hop near `?` blocks can
  leave Mario on them, with `0x00CE` at `70`. Check Y before assuming he is on
  the ground.
- A Goomba falling off a platform is dangerous until its Y is `B8`.
- Goombas reverse when they bump each other; recheck their speed before
  committing.
- Enemies spawn only as the screen scrolls, so standing still won't bring them.
- A pit death leaves `0x000E` at `08` for over 300 frames while Mario falls,
  until `0x00B5` reaches `06`. Treat `0x00B5` at `02` or more as dead.
- After any death, the life is taken and Mario respawns about 400 frames later.
- Time up kills Mario too (`0x000E` = `0B`). The timer only runs with frames,
  but retrying one obstacle many times can still use it up; check `0x07F8`.
- Start is ignored for a moment after pausing. If the game won't unpause, wait
  40 frames and press Start again.
- Check the enemy gaps before saving: a save taken with an enemy within about
  12 pixels reloads straight into a death.
- 2-3 is a chain of bridges between brick pillars, with gaps up to about
  100 pixels. Mario can't jump once `0x001D` is `02` (walked off), so take
  off from the very end of the bridge. A miss costs a `STATE rewind` back to
  the last landing, or with rewind off a `STATE checkpoint` taken at each
  landing, not the level.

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

## Warping to a level

Only when the user asks: memory writes that load any level, in
[references/warping.md](references/warping.md). See Ask first.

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
lose the user's progress. Cheats are writes and need the user's request: lives
`0x075A`, power-up `0x0756` (with `0x0754` = `00` for big), star timer
`0x079F`.
