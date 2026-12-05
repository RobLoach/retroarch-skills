---
name: create-game-skill
description: Creates a new game skill by working out a game's controls and memory addresses through experiment in RetroArch's MCP server. Use only when the user explicitly asks to create or learn a skill for a game.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", and a core that publishes a memory map.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__GET_MEMORY_MAP mcp__retroarch__READ_CORE_MEMORY mcp__retroarch__RUN_FRAMES mcp__retroarch__PRESS mcp__retroarch__INPUT mcp__retroarch__LIST_CORES mcp__retroarch__LIST_PLAYLISTS mcp__retroarch__GET_PLAYLIST mcp__retroarch__WATCH mcp__retroarch__RUN_UNTIL mcp__retroarch__STEPS mcp__retroarch__GET_FRAME mcp__retroarch__OPTION
---

# Create a game skill

Work out how to play the loaded game by experiment, then record what you
verified as a new game skill.

## Before starting

1. Call `GET_STATUS`. If a skill already covers the game, tell the user and
   offer to improve it instead. If nothing is loaded, `LOAD_CONTENT` with
   `paused` on, so nothing runs before the first step; RAM can read `FF`
   until a frame has run.
2. Save and load only the AI Agent save slots, 990-999, and never touch any
   other slot. Keep a title-screen save in one of them, so you can return
   without a reset. Ask before `RESET`, `CLOSE_CONTENT`, or `WRITE_CORE_MEMORY`.
3. Call `GET_MEMORY_MAP`. Each region has `start` and `length`, plus `kind`
   (`system`, `save` or `other`), `access` (`rw` or `ro`) and `space`.
   - Regions with an empty `space` are the console's own addresses, the
     ones published RAM maps and cheat codes use. Prefer a core with these.
   - A core with no map lists the RAM it hands over in space `core`: system
     RAM from `0`, save RAM straight after. Reads work, but an address is an
     offset into that RAM, not the console's address, and can differ from
     another core's. Tell the user, and suggest a core from
     `LIST_CORES <content path>` that publishes a map.
   - Each region also has an `order`. On a console whose CPU is
     big-endian, `little` there means the core keeps each 16-bit word in
     the host's byte order, so the two bytes of every pair read swapped:
     the byte a published map has at `$xxxx` is at `xxxx XOR 1`, and a word
     at an even address has its high byte one above its low. The Mega Drive
     cores (`genesis_plus_gx_libretro`, `picodrive_libretro`,
     `blastem_libretro`) all do this, in space `core`. A known text marker
     shows it at once: Sega games keep `init` at `$FFFC`, which reads
     `6E 69 74 69`, "niti". Write the skill's addresses as the offsets that
     read correctly, say how they convert, and give words as `high:low`.
   - An error saying the core has no map and hands over no RAM means memory
     can't be read at all with that core. Some cores `LIST_CORES` offers do
     this (`jgenesis_libretro` for NES); suggest another.

## Gather leads

Treat these as guesses until tested in the game.

- **Cheat files.** RetroArch keeps them under
  `database/cht/<system>/<game>.cht` in its config directory, from
  [libretro-database](https://github.com/libretro/libretro-database/tree/master/cht).
  Only `ADDR:VALUE` codes such as `075A:09` are RAM addresses, and their
  descriptions say what the byte holds ("Infinite Lives"). Letter codes such as
  Game Genie patch the ROM; skip them.
- **Your own knowledge** of published RAM maps for the game.
- **The game's own button codes.** A level select or a debug mode, entered
  with the pad on the title screen, is not a memory write, and can turn a
  play-through into seconds: Sonic The Hedgehog's level select reached
  every zone and the special stage, and its debug mode flew Sonic to two
  bosses in 20 seconds each. Try the known ones early, and confirm each by
  the RAM flag it sets. Record in the skill what a code changes about the
  controls (in Sonic's debug mode `b` stops being the jump).

## Find state by experiment

`STATE checkpoint`, read a small range, change one thing, read again,
compare. `STATE rollback` to repeat; neither touches a save slot. `WATCH` the
bytes you suspect, so every `RUN_FRAMES`, `PRESS` and `STEPS` answers with
them.

- **Position:** hold a direction for a known number of frames. X grows by about
  speed times frames, and a page byte nearby usually counts each 256.
- **Counters** (lives, coins, score, timer): trigger the event and look for the
  byte that moves by the expected amount. Digits are often one per byte.
- **Modes and states:** compare the same byte on the title screen, in play,
  while dying, and at the end of a level.
- **Enemies and objects:** usually parallel arrays, one byte per slot at
  consecutive addresses for active, type, X, Y and state. Read them in one
  request, a range each: `READ_CORE_MEMORY` takes up to sixteen ranges and
  16384 bytes in all, as `address` and `bytes` for the first and `more` for
  the rest (`"4a2 18 568 18"`).
- **Terrain:** look for a block of RAM whose bytes repeat where the screen shows
  ground, and whose gaps line up with pits.
- **A grid in RAM** (a maze, a tile map, a board): read all of it once,
  work out the row and column of the player's cell from his position, and
  turn it into a text map, one character a cell. Plan from the map, not
  from the screen, and put the map and the position formula in the skill.
  Check how many cells the player collides with: Sonic in his special
  stage takes up 2 by 2, so a gap one cell wide is a wall to him.
- **A block too large to read** (a whole bank of RAM, a level's map):
  where RetroArch has `DUMP_CORE_MEMORY`, `address`, `bytes` and
  `file: "maze"` write up to 1048576 bytes raw to `maze.bin` in
  RetroArch's screenshot directory, and answer with the file's path
  instead of the bytes. The name always ends `.bin`, and a dump replaces
  an earlier one of the same name, so use one name again rather than
  leaving a file for each try. Read the file from that path with your own
  tools: if that directory is outside what you may read, ask the user to
  allow it. Unlike `READ_CORE_MEMORY` it writes a file, so it is not in
  a skill's `allowed-tools`, and the client may ask first.
- **Video memory:** some cores also map the console's video memory, in
  regions with a `space` such as `OAM` or `PPUOAM` (sprites), `NTARAM` or
  `PPUNTA` (the NES tile map) and `PALRAM` or `PPUPAL`. The sprite table
  gives on-screen positions, which helps find the matching bytes in RAM.
  These addresses and names differ between cores (`fceumm_libretro` puts
  the NES palette at `0x80003000`, `nestopia_libretro` at `0x80003F00`), so
  use them as leads; a skill that relies on one must name the core.
- **Signature** for Confirm the game: bytes that are the same in every mode.
  Read all of RAM - a read runs on across regions, and says `truncated` where
  memory ends - soon after loading, on the title screen, in the demo, and in
  play from several saves.
  Keep the bytes that never change and aren't `00` or `FF`. Prefer a warm-boot
  marker (Super Mario Bros. keeps `A5` at `0x07FF`) or code the game copies
  into RAM (Kirby's Adventure keeps a routine at `0x0029`). Skip sprite tables
  and the stack, and check that another game's RAM doesn't match.
- **CRC** for the CRC check: if you can read the ROM file, compute its CRC32
  after any header (16 bytes for `.nes`) and compare it with the No-Intro
  entry in libretro-database, which settles the exact revision.

- **Going back:** with rewind on (`OPTION show rewind`), `STATE rewind
  <seconds>` undoes a death; don't turn it on yourself. Otherwise, and to
  repeat an experiment from one exact point, `checkpoint` and
  `STATE rollback`.

Rules:

- Confirm each address with two different changes, including one where a
  coincidence could fool you, such as the same X on the title screen.
- Read narrow ranges. Counting bytes in a large dump goes wrong.
- Look at the screen only to check what the memory says. `GET_FRAME`, where
  RetroArch has it, writes nothing; each `SCREENSHOT` saves a file. A frame
  beside a suspected byte settles what it holds: Mario's X against where he
  stands. While paused, `GET_FRAME` shows the last frame drawn: after a
  `STATE rollback` or load it still shows the screen from before, until a
  frame runs (`RUN_FRAMES 1`).
- `WATCH` is cleared when content closes, which loading other content or
  another core does. Set it again after.
- Save only when nothing is about to hit the player. A save taken mid-collision
  reloads straight into a death.

## Learn controls and timing

- Press each RetroPad button with `PRESS` and watch what changes. For a
  game with analog sticks, `INPUT set 1 left_x -32768` holds the left stick
  fully left (`left_y`, `right_x`, `right_y` likewise, -32768 to 32767);
  `INPUT release` lets go of buttons and axes alike.
- Record the common moves as `STEPS` lists, such as approach, jump and land
  in one call, and how much momentum carries after a walk: a skill that
  plays in lists takes a fraction of the calls.
- Measure in frames, and note the frame rate (60 NTSC, 50 PAL): a short versus
  full jump, walk and run speed in pixels per frame, how far momentum carries
  after release, and how long input is ignored after boot or a transition.
- For each common hazard, find a pattern that works and record the numbers,
  such as the gap to an enemy at which a jump clears it.
- End a move on what the game reports, not a guess at frames:
  `PRESS 1 a 20 until 1d == 0` jumps and lands in one call, and `until`
  steps do the same inside `STEPS`. Conditions take decimal or `0x` values,
  `high:low` for two bytes, and `& <mask>` after the address to compare only
  some bits: `until 776 & 0x01 == 0` waits for bit 0 to clear.
- Distances are a condition too: `<address> - <address>` compares the
  first's value less the second's, signed. `until 485 - 47e <= 32` walks in
  until an enemy at `485` is 32 or less to the right of a player at `47e`,
  however both move. Record the common distances this way in the skill.
- Start each experiment with a `checkpoint` step and `STATE rollback` to
  repeat it; neither touches a save slot.
- Once a stretch plays reliably, queue it (`queue: on`): the game plays on
  while the next list is written. The next reply says how a queued list
  ended (`previous`), and a queued call after a stop drops its own steps.

## STEPS and WATCH in practice

Learned the hard way while writing the TMNT II and Sonic skills; they apply to any
game, so check a new skill's lists against them.

- A `STEPS` call takes 4 `stop`s at most, and runs 540 frames at most in
  total: a `run 300` and eight `press ... 10; run 30` pairs don't fit one
  call.
- A list cut short at 540 frames answers `waiting`, and whatever is sent
  next then starts some frames early. Where timing matters, wait on what
  the game reports (`until f781:f780 == 448`), not on a count of frames
  (`run 440`), and give a long wait a call of its own.
- A `press` straight after a `press` lets go for a frame first, in a list
  or across two calls, so `press 1 right 22; press 1 right 10` is 33
  frames with a gap, not 32 held. To hold a button without a gap, give
  one `press` the whole count, or hold it with `INPUT` and use `run`. To
  hold one button while another is tapped (a menu that opens on Start with
  A held), hold the first with `INPUT`: inside a list its fresh press
  counts as a new one.
- A stretch that depends on exact frames replays exactly from the same
  state. Save it to an AI Agent slot at the start, steer in calls of 6 to
  12 frames with a `checkpoint` first, and after a failure load the slot
  and send the same lists again up to the last good point. Then join them
  into as few calls as fit, and run the joined lists once more from the
  start: joining is where the frames shift.
- Every `stop` is checked from the first frame, wherever it sits in the
  list, and one that is already true ends the call at once. A stop on the
  player being hit (`412 == 4`) sent while he is still reeling stops at
  once; write it `stop becomes 412 == 4` instead.
- A `stop` ends the whole call, not the step it follows: `stop 47e <= 98;
  press 1 left 80; press 1 b 4` never reaches the `b`.
- So a `checkpoint` after an `until` may never run, if a stop fires during
  the `until`; `STATE rollback` then goes to an older checkpoint. Put
  `checkpoint` first.
- Stop on a drop in health (`stop <hp> < <current - 4>`), not only on
  reaching zero. An `until` that waits for the player to recover can wait
  through a lot of damage: a held turtle lost 27 health inside one
  `until 412 == 0`.
- A condition on a one-byte screen X can fire on the wrong side of the
  screen when the X wraps (an enemy entering from the left at X 0 meets
  `<= 210`). Pair it with a condition on another byte, or check a side byte
  if the game keeps one.

## Write the skill

Follow the [template](assets/template.md), and in the repository also
`CONTRIBUTING.md`: frontmatter with `name`, `description`, `license`,
`compatibility` and `allowed-tools` (copy the last three from the template),
and `metadata` (`game`, `system`, `cores`, optional `crc32`), then the
sections Quick start, Confirm the game, Setup, Controls, Memory, Playing,
Pitfalls and Ask first. Keep the template's shared text word for word: the
Confirm the game bullets, Ask first, STEPS and WATCH, and Going back.

- Name the directory, and the `name` field, with the system's code, a `-`, and
  the slug of the game's No-Intro name, such as `nes-super-mario-bros-world`.
  Common codes: `nes`, `snes`, `n64`, `gb`, `gbc`, `gba`, `nds`, `md`, `sms`,
  `gg`, `pce`, `psx`. In the repository, the full list is `SYSTEM_CODES` in
  `scripts/validate.py`; add one for a new system. Write the skill to
  `skills/<name>/` when working in the repository, otherwise to
  `~/.claude/skills/<name>/`.
- Include only what you verified. Tell the user what you didn't test, rather
  than guessing in the skill.
- Keep `SKILL.md` to what every session needs. Put long material used only
  sometimes - a full level route, a warp table - in `references/` beside it
  and link it; the assistant reads it only when it gets there.
- In the repository, add the game to the Games list in `README.md`, under a
  `###` heading with its `metadata.system` name, in alphabetical order. Link
  the No-Intro name to the new `SKILL.md`.
- In the repository, run `python3 scripts/validate.py`.
- Play the skill's lists on every core named in `metadata.cores`, or name
  only the ones you played. Cores differ in more than addresses: BlastEm
  puts the Mega Drive's A, B and C on other RetroPad buttons than Genesis
  Plus GX does, so a button code failed there until the game's held-button
  byte showed the mapping; boot takes a different number of frames; and a
  route's exact numbers held on one other core and not on the next. Save
  states don't cross cores, so start each from a boot.
- Before calling it done, play a stretch following only the written skill,
  as an assistant without your notes would, and fix whatever it had you
  guess.
- Tell the user how many screenshots you took, and which AI Agent save
  slots hold your saves.
