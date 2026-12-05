---
name: system-game-title-region
description: Plays <Game Title> on the <System> through RetroArch's MCP server. Use when GET_STATUS reports <Game Title> or the user asks to play it.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", and a core that publishes a memory map.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__GET_MEMORY_MAP mcp__retroarch__READ_CORE_MEMORY mcp__retroarch__RUN_FRAMES mcp__retroarch__PRESS mcp__retroarch__INPUT mcp__retroarch__LIST_CORES mcp__retroarch__LIST_PLAYLISTS mcp__retroarch__GET_PLAYLIST mcp__retroarch__WATCH mcp__retroarch__RUN_UNTIL mcp__retroarch__STEPS mcp__retroarch__GET_FRAME mcp__retroarch__OPTION
metadata:
  game: "Game Title (Region)"
  system: "Manufacturer - System Name"
  cores: "first_libretro second_libretro"
  crc32: "00000000"
---

# <Game Title, without region or revision>

<One or two sentences: what the game is and what the player is trying to do.>

## Quick start

1. `GET_STATUS`, then read `<address>`: `<bytes>` is this game.
2. <The one `STEPS` call that goes from a paused load to play.>
3. `WATCH <the line under Memory>`, once; again after loading content.
4. <How each stretch is played: the `STEPS` shape and its death `stop`.>
5. After a death or a misstep, go back and try again: `STATE rewind` with
   rewind on, else `STATE rollback` to a `checkpoint` step (Going back).

## Confirm the game

Call `GET_STATUS`. Its reply should name `<system_id>` and
`<Game Title (Region)>`. If nothing is loaded, follow Setup first.

Then read `<address>`, `<n>` bytes. It is `<bytes>` <from when on>. <What the
bytes are, and why they hold in every mode.>

- Memory matches: go on. If the name differs, the ROM is probably renamed:
  run the CRC check if you can, and tell the user what you found.
- Memory doesn't match: another game, or a hack of this one. Stop and tell
  the user what `GET_STATUS` reported.
- The read fails: run the CRC check. If it matches, go on to Setup to fix the
  core. Ask the user only if you can verify neither the memory nor the CRC.

**CRC check**, when you can read files: find the loaded file's path in
`GET_PLAYLIST "<system playlist>.lpl"` by the name `GET_STATUS` reported; if
it isn't there, skip the check. For a `.zip#` path, read the file inside.
<If the format has a header, how many bytes to skip first.> The CRC32 should
be `metadata.crc32`. A mismatch means another dump, revision or hack: go on,
and tell the user that addresses may differ.

## Setup

Any core that publishes a memory map with <the RAM this skill reads> works.
<The cores from `metadata.cores`> do. Prefer them in that order.

- **Nothing loaded:** `LIST_CORES <content path>` lists the installed cores
  that can run the content. `LOAD_CONTENT` with the first of them that's in
  the list above, and `paused` on.
- **Check the memory:** `GET_MEMORY_MAP` must have regions covering <the RAM
  this skill reads>, with an empty `space`. A read runs on across regions,
  and says `truncated` where memory nothing maps begins. If the map is
  missing or short, or lists only space `core` (RAM a core hands over
  without a map, at offsets that need not match the addresses here), tell
  the user and suggest one of the cores above.

Check `OPTION show rewind` once. When it is `on`, a death is undone with
`STATE rewind`; when `off`, with `checkpoint` steps and `STATE rollback`
(Going back). It is the user's setting: don't turn it on.

<How to get from boot to gameplay: frames to wait, buttons to press, and the
memory value that confirms play has started.>

## Controls

| Action | RetroPad | Notes |
| ------ | -------- | ----- |
| Move   | `left`, `right` | |
| Jump   | `a` | Hold longer to jump higher. |
| Pause  | `start` | |

## Memory

Read these with `READ_CORE_MEMORY`. Addresses are system addresses, as listed by
`GET_MEMORY_MAP`.

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x0000` | 1 | <What it holds, and how to decode it.> |

<Optional: structures that don't fit a table, such as a tile map, in a short
paragraph.>

## Playing

<What to `WATCH` once, so every step answers with it, and the `STEPS` lists
that play the common stretches, with a `stop` for a death. Give timings in
frames at the game's frame rate.>

## Pitfalls

- <Things that go wrong, such as input that a cutscene drops, or frames to
  wait after a screen transition. A game skill is used on its own, without
  create-game-skill loaded: copy STEPS and WATCH below word for word, and
  add here the other gotchas from create-game-skill that this game's lists
  run into.>

### STEPS and WATCH

- A `STEPS` or `RUN_UNTIL` request runs nine seconds of frames at most:
  540 at 60 frames a second, 450 at 50. Send it again while the reply says
  `waiting`. A queued list (`queue: on`) has no such limit, only each step.
- A `STEPS` call takes 4 `stop`s at most. Each is checked after every frame
  from the first, wherever it sits in the list, and ends the whole call. One
  already true ends it after the first frame, unless that frame makes it
  false: start from a state where the stops are false, or write `stop
  becomes <condition>`, which ends the call only once the condition starts
  to hold.
- Put a `checkpoint` step first. Placed after an `until`, it may never run
  when a stop fires during the `until`, and `STATE rollback` then goes to an
  older checkpoint.
- `WATCH` takes 16 labels at most, counted on the list a call leaves: one
  call can turn a label `off` and add another. Watched values come back in
  decimal.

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
lose the user's progress.
