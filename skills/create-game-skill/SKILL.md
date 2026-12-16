---
name: create-game-skill
description: Creates a new game skill, or adds to an existing one, by working out a game's controls and memory addresses through experiment in RetroArch's MCP server. Use only when the user explicitly asks to create, learn, improve or extend a skill for a game.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", and a core that publishes a memory map.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__GET_MEMORY_MAP mcp__retroarch__READ_CORE_MEMORY mcp__retroarch__RUN_FRAMES mcp__retroarch__PRESS mcp__retroarch__INPUT mcp__retroarch__LIST_CORES mcp__retroarch__LIST_PLAYLISTS mcp__retroarch__GET_PLAYLIST mcp__retroarch__WATCH mcp__retroarch__RUN_UNTIL mcp__retroarch__STEPS mcp__retroarch__GET_FRAME mcp__retroarch__OPTION
---

# Create a game skill

Work out how to play the loaded game by experiment, then record what you
verified as a new game skill. The same method adds to a skill a game
already has: read Extend a skill first.

## Before starting

1. Call `GET_STATUS`. A game skill is named for its system and No-Intro
   name (`nes-super-mario-bros-world`): if one covers this game, tell the
   user and offer to add to it instead (Extend a skill). A skill for
   another region or revision is a different skill, but its addresses are
   leads worth testing first.
2. If nothing is loaded, find the game with `GET_PLAYLIST` and `search`,
   and `LOAD_CONTENT` with `paused` on, so nothing runs before the first
   step; RAM can read `FF` until a frame has run.
3. A game that was already running is the user's session, and the
   experiments below end in rollbacks and loads that lose their place.
   Before the first one, save it to an AI Agent slot and tell the user
   which, or ask whether to start from a reset.
4. Save and load only the AI Agent save slots, 990-999, and never touch any
   other slot. Every session on this game and core shares them, and a save
   replaces what an earlier one left. Each is a file,
   `<content>.state<slot>` under `OPTION show savestate_directory` (in a
   folder for the core, where the user sorts them so), with a `.png` of
   the moment beside it where RetroArch kept one: if you can read files,
   look before choosing a slot. Keep a title-screen save in one, so you
   can return without a reset.
5. Ask before `RESET`, `CLOSE_CONTENT` or `WRITE_CORE_MEMORY`, before any
   `OPTION set`, and before `LOAD_CONTENT` while a game runs, which trying
   another core is.
6. Call `GET_MEMORY_MAP`. Each region has `start` and `length`, plus `kind`
   (`system`, `save` or `other`), `access` (`rw` or `ro`), `order` and
   `space`.
   - Regions with an empty `space` are the console's own addresses, the
     ones published RAM maps and cheat codes use. Prefer a core with these.
   - A core with no map lists the RAM it hands over in space `core`: system
     RAM from `0`, save RAM straight after. Reads work, but an address is an
     offset into that RAM, not the console's address, and can differ from
     another core's. Tell the user, and suggest a core from
     `LIST_CORES <content path>` that publishes a map. Where no core for
     the system has one, write the skill in those offsets and say so.
   - `order` is the byte order the core keeps the RAM in. `little` on a
     console whose CPU is big-endian means the two bytes of every pair
     read swapped.
   - An error saying the core has no map and hands over no RAM means memory
     can't be read at all with that core; suggest another.
   - A region with a `problem` does not read from its own addresses.
     `hidden: 80000000 reads region 0` means an earlier region answers
     for them; `malformed` means nothing does, or the region has no
     length. Tell the user, name the core, and keep such a region out of
     the skill. An older RetroArch lists no `problem` at all, which says
     nothing either way.

   [references/systems.md](references/systems.md) has what earlier skills
   found on each system: which cores publish what, the Mega Drive's swapped
   bytes, file headers. Read your system's part, and add to it.
7. Start the skill's file now (Write as you go).

## Write as you go

Create the skill's directory and `SKILL.md` from the
[template](assets/template.md) as soon as the game is confirmed, and add
each address, timing and list when it passes its second test, not at the
end. A session this long has its early turns summarized away, and an
address that was only in the conversation goes with them. The file is what
the rest of the session, and the next one, can rely on.

Keep leads you have not tested out of its tables. They go in a
`references/` file that says so (Write the skill) until they are tested.

## How far to go

A skill is ready to hand over once an assistant with nothing else can do
all of these from it:

- **Confirm the game:** a signature that held in every mode, and the CRC
  where the file could be read.
- **Reach play:** one list from a paused load, replayed from a fresh load.
- **Controls:** every RetroPad button pressed, and what each did.
- **Memory:** the player's position, the byte that tells in control from
  hurt or dead, lives or health, and the mode that tells the title, play
  and the screens between apart, each confirmed twice.
- **Play a first stretch** (a level's opening, a first battle) from lists
  with a stop on a death, and go back after one.

Do that much first, replay it from the written skill alone (Write the
skill), and tell the user where it stands. Then go on as far as the user
asked - a whole level's route, a boss, the next stage - one stage at a
time, each in its own reference file. `SKILL.md` stays under 500 lines:
when a new section would pass that, move the one least often needed to
`references/`.

## Gather leads

Treat these as guesses until tested in the game.

- **Cheat files.** `<system>/<game>.cht`, from
  [libretro-database](https://github.com/libretro/libretro-database/tree/master/cht).
  `OPTION show cheat_database_path`, where RetroArch has that option,
  gives the directory the user has set. Look there first, then under
  `database/cht` in RetroArch's config directory: the set directory can
  hold only the cheats saved from the menu, in a folder for each core,
  while the database's copy holds the files by system.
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

Checkpoint, read a small range, change one thing, read again, compare,
and roll back to repeat. `WATCH` the bytes you suspect, so every
`RUN_FRAMES`, `PRESS` and `STEPS` answers with them.

**Going back.** None of these touches a save slot:

- `STATE checkpoint` keeps one state in memory until the content closes,
  and `STATE rollback` returns to it. A `checkpoint` step at the start of
  a `STEPS` list is the same, without a call of its own. A new checkpoint
  replaces the last.
- With rewind on (`OPTION show rewind`), `STATE rewind <seconds>` undoes a
  death. Don't turn rewind on yourself.

Save to an AI Agent slot only for a point to come back to after the
content closes, or in another session.

**What to look for:**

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
  regions with a `space` such as `OAM` (sprites). The sprite table gives
  on-screen positions, which helps find the matching bytes in RAM. These
  addresses and names differ between cores
  ([systems.md](references/systems.md)), so use them as leads; a skill
  that relies on one must name the core.
- **Signature** for Confirm the game: bytes that are the same in every mode.
  Read all of RAM - a read runs on across regions, and says `truncated` where
  memory ends - soon after loading, on the title screen, in the demo, and in
  play from several saves.
  Keep the bytes that never change and aren't `00` or `FF`. Prefer a warm-boot
  marker (Super Mario Bros. keeps `A5` at `0x07FF`) or code the game copies
  into RAM (Kirby's Adventure keeps a routine at `0x0029`). Skip sprite tables
  and the stack. A marker can belong to the publisher or the engine rather
  than the game: Sonic The Hedgehog 2 keeps the first game's `init`, so
  that skill also checks a byte of the sound driver. Pair such a marker
  with a byte only this game sets, and read the same addresses in a
  sequel, or another game from the same maker, if the playlists have one.
  Say from when the bytes hold: many are still `00` or `FF` for the first
  frames after loading.
- **CRC** for the CRC check: if you can read the ROM file, compute its CRC32
  after any header ([systems.md](references/systems.md)) and compare it
  with the No-Intro entry in libretro-database, which settles the exact
  revision.

Rules:

- Confirm each address with two different changes, including one where a
  coincidence could fool you, such as the same X on the title screen.
- Read narrow ranges. Counting bytes in a large dump goes wrong.
- Where a read answers with `region`, and `space` beside it, check them
  the first time an address is read: they are the start and name of the
  region the bytes came from, as `GET_MEMORY_MAP` lists it. A mirror can
  answer for an address meant for another region, and the bytes alone
  look like any others. `region: off` leaves them out once the address
  is known.
- In a read of several ranges, one that nothing maps answers
  `-1 no descriptor for address` as its `bytes` and the rest still
  answer; an older RetroArch fails the whole request instead.
- Look at the screen only to check what the memory says. `GET_FRAME`, where
  RetroArch has it, writes nothing; each `SCREENSHOT` saves a file. A frame
  beside a suspected byte settles what it holds: Mario's X against where he
  stands. While paused, `GET_FRAME` shows the last frame drawn: after a
  `STATE rollback` or load it still shows the screen from before, until a
  frame runs (`RUN_FRAMES 1`).
- `WATCH` is cleared when content closes, which loading other content or
  another core does. Set it again after. A state load does not clear it:
  labels from earlier in the session still count toward the 16 it takes,
  so turn off the ones you no longer need (`<label> off`).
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
- Measure in frames, and note the frame rate (60 NTSC, 50 PAL): walk and
  run speed in pixels per frame, how far momentum carries after release,
  and how long input is ignored after boot or a transition.
- Measure the jump as a table, a row for each count of frames the button
  is held: how high it rises, how long it is in the air, how far it
  carries. Sonic's rises 39 pixels on 1 frame and 100 on 13 or more, and
  the rows between are what clear a low ceiling or land short of a hazard.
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
- Start each experiment with a `checkpoint` step (Going back).
- Once a stretch plays reliably, queue it (`queue: on`): the game plays on
  while the next list is written. The next reply says how a queued list
  ended (`previous`), and a queued call after a stop drops its own steps.

## STEPS and WATCH in practice

Learned the hard way while writing the TMNT II and Sonic skills; they apply to any
game, so check a new skill's lists against them.

- A `STEPS` call takes 32 steps and 4 `stop`s at most, and runs 540 frames
  at most in total (nine seconds: 450 at 50fps). `run` and `press` frames
  that add up to more are refused outright: a `run 300` and eight
  `press ... 10; run 30` pairs don't fit one call.
- A list that runs out of frames inside an `until` answers `waiting` and
  the step it was on (`STEP 4`); the steps after it did not run, so send
  the list again from that one. Whatever is sent next then starts some
  frames early. Where timing matters, wait on what the game reports
  (`until f781:f780 == 448`), not on a count of frames (`run 440`), and
  give a long wait a call of its own.
- A queued list (`queue: on`) has no limit on the whole, but each step
  keeps one: `run 600` is refused there too, so write `run 300; run 300`.
  The queue holds 64 steps and stops.
- A queued `until` that runs out of its 540 frames ends the queue, and the
  lists queued behind it are dropped (`discarded`); the game then pauses,
  as it does whenever the queue runs dry. A person playing along sees it
  freeze. Cover a wait of known length (an intermission, a round's
  opening) with `run` steps, which cannot run out, and end on one short
  `until`. A queued list cannot branch either: it plays what was written
  whatever the game did meanwhile.
- `WATCH` takes 16 labels at most, and answers in decimal where the
  skill's tables are in hex.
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

Follow the [template](assets/template.md): frontmatter with `name`,
`description`, `license`, `compatibility` and `allowed-tools` (copy the
last three from the template), and `metadata` (`game`, `system`, `cores`,
optional `crc32`), then the sections Quick start, Confirm the game, Setup,
Controls, Memory, Playing, Pitfalls and Ask first. In the repository,
`CONTRIBUTING.md` has the same rules at more length.

- Keep the template's shared text word for word: the Confirm the game
  bullets, Ask first, STEPS and WATCH, and Going back. A game skill is
  used without this one loaded, so also copy into its Pitfalls the points
  above that its own lists run into.
- The template assumes a core that publishes the console's addresses.
  Where none does, rewrite `compatibility`, Setup's "Check the memory" and
  the first lines of Memory to say what the skill needs instead: which
  region, in which space, and how an offset converts to a published
  address. The Sonic The Hedgehog skill is the example.
- Name the directory, and the `name` field, with the system's code, a `-`, and
  the slug of the game's No-Intro name, such as `nes-super-mario-bros-world`.
  Common codes: `nes`, `snes`, `n64`, `gb`, `gbc`, `gba`, `nds`, `md`, `sms`,
  `gg`, `pce`, `psx`. In the repository, the full list is `SYSTEM_CODES` in
  `scripts/validate.py`; add one for a new system. Write the skill to
  `skills/<name>/` when working in the repository, otherwise to
  `~/.claude/skills/<name>/`.
- `SKILL.md` holds only what you tested. Leads you did not get to - the
  rest of a published RAM map, a walkthrough's tips - can be kept, but in
  a `references/` file that says at its top where they came from and that
  they are not tested, as the Sonic skill's `ram-map.md` does. Link it
  from `SKILL.md` with a line to confirm a value the first time it is
  relied on, move each one into the tables once it is, and tell the user
  what you didn't test.
- Give controls as RetroPad names (`a`, `b`, `start`, `right+a`), not the
  console's own button labels, and timings in frames.
- Keep `SKILL.md` to what every session needs, under 500 lines. Put long
  material used only sometimes - a full level route, a warp table - in
  `references/` beside it and link it; the assistant reads it only when
  it gets there. For a game in stages, give each its own file, numbered
  in the order they are played and named as the game calls them
  (`references/zone-1.md`, `world-2.md`), covering all of that stage's
  acts and its boss, with what was tested apart from what was only read
  elsewhere. Every file in `references/` needs a link from `SKILL.md`.
- Never include a ROM or a link to one.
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
  states don't cross cores, so start each from a boot, and ask before
  loading another core over a game (Before starting).
- Before calling it done, play a stretch following only the written skill,
  as an assistant without your notes would, and fix whatever it had you
  guess.
- Tell the user how many screenshots you took, and which AI Agent save
  slots hold your saves and what each holds.

## Extend a skill

For a game that has a skill: a new stage, a boss, a better route, another
core, or a correction.

1. Read its `SKILL.md`, and the reference file for the part you are adding
   to. Confirm the game by its own steps, on a core it names.
2. Check before building on it. Replay its start list and one stretch it
   covers. Where a number fails, find out why before changing it: another
   core, another revision of the ROM, or a mistake. Fix a mistake; record
   a difference between cores beside the number, naming the core.
3. Work as for a new skill, from Find state by experiment on, and write
   as you go. A skill's untested leads (a `references/` file marked not
   tested) are the first things to try.
4. Put each finding where it will be read:
   - A new stage goes in its own reference file, or the one the stage
     has.
   - Something every session needs - a new address, a move, a pitfall -
     goes in `SKILL.md`. If that would pass 500 lines, move its least
     used section to `references/` and link it.
   - A lead that is now tested moves out of the not-tested file and into
     the tables.
5. Update what the skill says of itself: the summary of what was played
   and what was not, `metadata.cores` if you tested another, and the
   links to any new file.
6. Leave the shared text alone. To change it, change the template and
   every game skill together, which the validator checks.
7. Finish as for a new skill: replay the new part from the written skill
   alone, run the validator, and tell the user what changed, what you
   didn't test, and which save slots you used.
