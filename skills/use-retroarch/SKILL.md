---
name: use-retroarch
description: Drives RetroArch itself through its MCP server - finds and loads games from playlists, turns options and core options on and off, saves and loads states, changes discs and shaders, reads the log when something fails, and reads and moves through its menu to change settings. Use when the user asks RetroArch to do something other than play a game, such as load a game, change a setting, save or load a state, or find something in the menu, or when a game won't load.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", with the MENU, OPTION and CORE_OPTION tools.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__LIST_PLAYLISTS mcp__retroarch__GET_PLAYLIST mcp__retroarch__LIST_CORES mcp__retroarch__OPTION mcp__retroarch__CORE_OPTION mcp__retroarch__GET_LOG mcp__retroarch__GET_FRAME mcp__retroarch__GET_MEMORY_MAP
---

# Use RetroArch

RetroArch as an application: its games, its options, its save states and
its menu. To play a game once it runs, use that game's skill. If it has
none, say so and offer to create one: `create-game-skill` is only for when
the user asks.

## Quick start

1. `GET_STATUS`: `PLAYING`, `PAUSED` or `CONTENTLESS`, with the system and
   the content's file name.
2. A game: `LIST_PLAYLISTS`, `GET_PLAYLIST` with `search`, then
   `LOAD_CONTENT`. The last game played: the first entry of
   `content_history.lpl`.
3. A setting: `OPTION show` first; for what it doesn't list, the menu, by
   the paths in [references/menu-paths.md](references/menu-paths.md).
4. The menu: `MENU open`, pick entries by their label, `MENU close`.
5. A save state: `STATE save` or `load` with the user's slot (Save states).
6. Something failed, or the screen is wrong: `GET_LOG`, then `GET_FRAME`
   (When something fails).

## Find and load a game

- `LIST_PLAYLISTS` names the playlists, `.lpl` and all.
- `GET_PLAYLIST` with that name lists its entries, 200 at a time: index,
  label, content path and core path. `search` gives only the entries whose
  label holds the text, in any case: `search: "mario"` finds a game in one
  call, where a system playlist can hold thousands of entries. The rows
  keep their index in the playlist. `first` asks for the next 200, from
  the `next` the reply gives.
- The history and the favourites are playlists too. `LIST_PLAYLISTS` lists
  them last, as `content_history.lpl` and `content_favorites.lpl`, once
  they exist. The history is newest first and names the core each game ran
  with, so its first entry and `LOAD_CONTENT` resume the last game played.
  Its labels can be empty: read the game's name from the content path,
  which `search` matches too.
- `LOAD_CONTENT` with the entry's content and core paths. A core of
  `DETECT` picks one that supports the content; `LIST_CORES` with the
  content path lists the installed ones that can. `paused` on stops the game
  before it runs on, ready for a game skill.
- `GET_STATUS` after a load says what runs. An error, or `CONTENTLESS`
  still, is a load that failed: see When something fails.

## Options before the menu

`OPTION show` lists about forty options and their values in one call,
where the menu takes four or five calls per setting. `OPTION show <option>`
reads just one.

| Kind | Options |
| ---- | ------- |
| This session only | `pause`, `fast_forward`, `slow_motion`, `grab_mouse`, `game_focus`, `recording`, `streaming` |
| Settings | `mute`, `volume`, `fps` (the frame rate on screen), `statistics`, `fullscreen`, `shader`, `video_filter`, `rewind`, `runahead`, `preempt`, `vrr_runloop`, `turbo_fire`, `cheevos_enable`, `cheevos_hardcore` |
| Only report | `loading`, `frame_count`, `state_slot`, `replay_slot`, `active_replay`, `system`, `core` (its path, `off` with none), `content`, `netplay_nickname` |
| Directories, only report | `savefile_directory`, `savestate_directory`, `system_directory`, `screenshot_directory`, `playlist_directory`, `libretro_directory` (the cores), `cheat_database_path`, `log_dir`, `cache_directory`, `runtime_log_directory` |

`OPTION set <option> on|off` changes one; asking for the state it already
has changes nothing. One that only reports answers `<option> only
reports`. `OPTION set volume` takes a `value` in decibels instead, from
-80 to 12, fractions too (`-6.5`): 0 leaves the game as loud as it is.

**Speed.** `slow_motion` and `fast_forward` turn the speed change on and
off; how much is a menu setting (Settings > Frame Throttle, Slow-Motion
Rate and Fast-Forward Rate, where 0.0x is no limit).

- `slow_motion on` is taken while the game is paused, and holds once it
  runs. `fast_forward on` while paused answers `could not be turned on`:
  `OPTION set pause off` first.
- Slow motion slows a queued `STEPS` list (`queue: on`) by the rate: at
  10.0x about 18 frames ran between two requests where 60 ran at 3.0x.
  `RUN_FRAMES`, `PRESS` and a `STEPS` call that is not queued run as fast
  as they can whatever the rate.

`CORE_OPTION show` lists the running core's own options - key, value and
description; with a key, the values it takes. `CORE_OPTION set <key>
<value>` picks one. A description that says "Requires Restart" takes
effect when the content is next loaded.

What lasts: the session's options end with it. The settings are as if
changed in the menu: RetroArch writes them to its configuration when it
saves it, usually on exit. Core options are written to the core's options
file when the content closes.

`OPTION set shader on|off` turns the current shader preset on and off.
`SET_SHADER` loads another: a preset's path, absolute or under the shader
directory, and an empty one turns the shader off.

## Save states

`STATE save <slot>` writes a state to a slot and `STATE load <slot>` returns
to it. A state is RetroArch's snapshot of the whole machine, not the game's
own save.

- **The user's saves** go where the user says. With no slot named, use
  theirs: `OPTION show state_slot` is the slot their own save and load
  keys use. Say which slot you used.
- A save replaces what the slot held, and a load loses everything since
  the last save. Ask before either, unless the user has just asked for
  exactly that.
- **Your own saves**, made while playing or testing, go in the AI Agent
  slots, 990-999, and nowhere else.
- A state belongs to the core that made it and the content it was saved
  from: a slot filled under another game or core is empty for this one.
  Loading an empty slot answers `Failed to load state from
  "<content>.state<slot>"`, and changes nothing.
- **Which slots are filled**, without loading one: each state is a file,
  `<content>.state<slot>` (slot 0 is plain `.state`), under `OPTION show
  savestate_directory`, with a `.png` of the moment beside it where
  thumbnails are on. Settings > Saving decides the folder: sorted by core
  name the file is in `<directory>/<core name>/` (`FCEUmm`, `Snes9x`),
  and "Write to Content Directory" puts it beside the game instead. If
  you can read files, list the folder; otherwise ask the user.
- **A save or load made by mistake** can be undone from the menu: Quick
  Menu > Save States has Undo Load State and Undo Save State. Not tried.

**Checkpoints** are states kept in memory, in no slot, until the content
closes: for your own retries, never in place of a save the user asked for.

- `STATE checkpoint` keeps one and `STATE rollback` returns to it. With a
  `name` (`STATE checkpoint entry`) it keeps another beside it, up to 8
  names; a ninth is refused, and a name taken again is replaced.
- `STATE checkpoints` lists them (`entry, unnamed`; `none` with nothing
  kept), and `STATE forget <name>` frees one. A rollback to a name not
  kept answers with the names that are.
- What `INPUT set` holds stays held through a rollback and a slot load:
  `INPUT release` after either, or the game runs on with the button down.

`STATE rewind <seconds>` takes the game back that far, where loading a slot
loses everything since that save. It answers with how far it went
(`rewind 0.7 seconds, 41 frames` for a game 41 frames old asked for one
second). It needs rewind on (`OPTION show rewind`); if it is off, ask the
user before turning it on.

## When something fails

- **A game won't load.** `LOAD_CONTENT` says so when the file is missing
  (`no content at <path>`). For anything else, read the log:
  `GET_LOG` answers the lines since RetroArch's MCP server started and a
  `next` number, and `GET_LOG` with `since` set to that number answers
  only what came after. So read `next` before the load, and ask from it
  after. Look for `[ERROR]` and `[WARN]` lines: a missing BIOS or system
  file (they belong in `OPTION show system_directory`), a file the core
  can't read, a core that failed to open. `LIST_CORES` with the content
  path names the other cores to try.
- **`GET_LOG` answers `next` and no lines.** Some clients show only a
  reply's structured part, which for the log is `next` alone: the lines
  were sent and not shown. Then the log is out of reach unless RetroArch
  also writes it to a file (Settings > Logging; the files go to `OPTION
  show log_dir`) and you can read files. Say so to the user rather than
  guess at the cause of a failure.
- **Memory can't be read, or reads wrong.** `GET_MEMORY_MAP` lists what
  the running core publishes. An error means the core has no map and
  hands over no RAM. Rows with `space` `core` and nothing else are RAM
  handed over without a map: offsets, not the console's addresses. A row
  with a `problem` does not read from its own addresses. In each case
  `LIST_CORES` with the content path names the other cores to try, and a
  game skill names the ones it was played on. Ask before loading another
  core over a running game.
- **After RetroArch or its MCP server restarts:** `GET_STATUS` first. The
  content may be gone (`CONTENTLESS`), and with it every checkpoint and
  `WATCH` label; `INPUT` holds nothing, and the log's `next` starts again
  from the restart. Save slots are files, and are still there.
- **The screen is black or wrong.** `GET_FRAME` shows what the game is
  drawing, and writes nothing. While paused it is the last frame drawn,
  so a game just loaded with `paused` on can be blank until a frame runs.
  A good frame with a bad picture on screen points at the shader or the
  video filter (`OPTION show shader`): offer to turn it off.
- **No sound.** `OPTION show mute` and `OPTION show volume`.
- **A tool answers that hardcore mode is on:** see Pitfalls.

## Discs, pictures and the rest

- `DISK eject` ejects or inserts the virtual disc, and `next` and `prev`
  pick another disc image, for a game on several. Each presses RetroArch's
  own key for it and answers only `pressed`, so check the result: Quick
  Menu > Disc Control shows the disc's index, and "Insert Disc" while the
  tray is open, "Eject Disc" while it is shut.
- **`DISK` does nothing while the game is paused,** and still answers
  `pressed`. `OPTION set pause off`, `DISK eject`, `OPTION set pause on`
  ejected the disc; the same call paused, with frames run after it, did
  not. The menu's own Eject Disc works paused. A core without disc control
  answers `this core has no disk control`. `next` and `prev` were not
  tested: no game on several discs was at hand.
- `SCREENSHOT` saves a picture to the user's screenshot directory and
  answers with its path. Use it when the user asks for one; to look
  yourself, `GET_FRAME`.
- `SHOW_MSG` shows a line of text on the screen.
- `REINIT` restarts the video or audio driver, or all of them: a first
  thing to try when the picture or the sound has stopped. `REINIT audio`
  left a running game as it was; `video` and `all` were not tried.
- `CORE load` with a path from `LIST_CORES`, then `CORE start`, runs a
  core that takes no content (2048). `CORE load` closes the game that was
  running, and until `CORE start` `GET_STATUS` still names it, beside the
  new core's system. `CORE unload` closes the content too, and leaves
  `CONTENTLESS`.
- `REPLAY` plays and records input replays in the replay slot
  (`OPTION show replay_slot`). Playing one takes the game over, and
  recording writes to the slot: only on request. With none open, `seek`
  answers `no replay is playing or recording`, and `halt`, a key press,
  answers `pressed` all the same. Recording and playing were not tested.
- **Cheats** are in the menu, at Quick Menu > Cheats: load a cheat file,
  add one, Apply Changes. A cheat writes to the game's memory, so it
  needs the user's word as `WRITE_CORE_MEMORY` does. Not tested beyond
  reading the page: see
  [references/menu-paths.md](references/menu-paths.md).

## The menu

Every `MENU` call answers with what the menu shows once the action has
run:

- `title`, and `path` - the lists above it, such as
  `Main Menu > Settings > Drivers`. The menu opens where it was left, so
  read the path after `open`.
- `rows`: each entry's index, label and value. `...` opens a list;
  `checked` marks the choice in use in a list of choices, such as the
  driver.
- `selected` and `count`, and `more` with `next` when the list runs past
  50 entries: `MENU show from <next>` lists the rest.

Moving:

- `MENU a <index>` opens or confirms the entry at that index; find the
  index by label in the rows, never by memory. `MENU select <index>` only
  moves there. `left` and `right` with an index change a setting's value.
- `MENU b` goes back up the path.
- Which menu driver runs is the value of Menu in Settings > Drivers
  (`xmb`, `ozone`, `rgui`, `glui`). Before getting there, the first reply
  tells RGUI apart: its Main Menu has a Settings row.
- The top level differs by menu driver. RGUI has Settings in Main Menu. XMB
  keeps it in tabs: `left` and `right` at the top switch tabs. Ozone keeps
  them in a sidebar: `left` moves to the tabs, `up` and `down` pick one,
  and `right` returns to the list; there `a` only returns too. About four
  calls reach the Settings tab on Ozone.
- `message` is something the menu shows over the list, such as
  "Press again to close content": `MENU a` confirms it, `MENU b` dismisses
  it.
- `keyboard` means the menu asks for text, such as a username:
  `MENU type <text>` enters one line and confirms it; `MENU b` cancels.
- `MENU close` closes it. With no content running, the menu cannot close,
  and says so.
- With a game running, `MENU open` shows the Quick Menu under the game's
  name: Resume, Save States, Core Options, Disc Control where the core
  has it, Cheats, Shaders. `path` is missing at a tab's top level, and
  can name the tab last visited in front of the game (`Settings > Mario
  Bros. (World)`): go by `title`.

Where the common settings are, so they need no search:
[references/menu-paths.md](references/menu-paths.md). Only XMB was used
to write it.

## Pitfalls

- Settings changed through the menu are written to the configuration when
  RetroArch saves it, usually on exit. Tell the user what you changed.
- Username is the netplay nickname too: changing one changes the other.
  `OPTION show netplay_nickname` reads it without the menu.
- With `cheevos_hardcore` on, RetroArch's achievements hardcore mode
  refuses every tool: each answers `achievements hardcore mode is on; the
  player can turn it off`. Tell the user; only they can turn it off, in
  RetroArch, and they may be playing for hardcore achievements.
- `MENU` acts on the menu's next frame. A second `MENU` sent before the
  first answers replaces it.
- `DISK` while paused answers `pressed` and does nothing (Discs, pictures
  and the rest).
- A setting left changed outlasts the task. Say what it was before and
  what it is now, as with a Slow-Motion Rate raised for one game.

## Ask first

`MENU` is not among this skill's pre-approved tools, so the client asks
the user before each call: the menu's entries include Quit, Close Content,
Reset and Delete. Confirm one of those only when the user asked for it.
The same goes for `QUIT`, `RESET`, `CLOSE_CONTENT` and `CORE unload`.

Ask before `LOAD_CONTENT` while a game runs: it replaces the game, and
unsaved progress with it. Ask before `STATE save` or `STATE load` on a slot
the user did not name (Save states).

`OPTION` and `CORE_OPTION` are pre-approved, so their `set` runs without
the client asking, and the asking is yours to do. Change what the user
asked for and nothing else, and never turn these on unasked:

- `recording` and `streaming`: they write the session to a file, or send
  it out to other people.
- `cheevos_hardcore`: it shuts every tool out until the user turns it off
  (Pitfalls).
- `rewind`: it costs memory and speed, and is the user's choice.
