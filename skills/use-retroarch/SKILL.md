---
name: use-retroarch
description: Drives RetroArch itself through its MCP server - finds and loads games from playlists, turns options and core options on and off, saves and loads states, changes discs and shaders, reads the log when something fails, and reads and moves through its menu to change settings. Use when the user asks RetroArch to do something other than play a game, such as load a game, change a setting, save or load a state, or find something in the menu, or when a game won't load.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", with the MENU, OPTION and CORE_OPTION tools.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__LIST_PLAYLISTS mcp__retroarch__GET_PLAYLIST mcp__retroarch__LIST_CORES mcp__retroarch__OPTION mcp__retroarch__CORE_OPTION mcp__retroarch__GET_LOG mcp__retroarch__GET_FRAME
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
3. A setting: `OPTION show` first; the menu only for what it doesn't list.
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
- `LOAD_CONTENT` with the entry's content and core paths. A core of
  `DETECT` picks one that supports the content; `LIST_CORES` with the
  content path lists the installed ones that can. `paused` on stops the game
  before it runs on, ready for a game skill.
- `GET_STATUS` after a load says what runs. An error, or `CONTENTLESS`
  still, is a load that failed: see When something fails.

## Options before the menu

`OPTION show` lists about thirty-five options and their values in one call,
where the menu takes four or five calls per setting: `pause`,
`fast_forward`, `slow_motion`, `mute`, `fps` (the frame rate on screen),
`statistics`, `fullscreen`, `shader`, `video_filter`, `rewind`,
`runahead`, `preempt`, `vrr_runloop`, `turbo_fire`, `grab_mouse`,
`game_focus`,
`recording`, `streaming`, `cheevos_enable`, `cheevos_hardcore`, the state
and replay slots, the frame count, the running `system` and `content`,
`netplay_nickname`, `volume`, and the configured directories.
`OPTION show <option>` reads just one. `OPTION set <option> on|off` changes
one; asking for the state it already has changes nothing. Some only report,
and say so. `OPTION set volume` takes a `value` in decibels instead, from
-80 to 12, fractions too (`-6.5`): 0 leaves the game as loud as it is.

`CORE_OPTION show` lists the running core's own options - key, value and
description; with a key, the values it takes. `CORE_OPTION set <key>
<value>` picks one. A description that says "Requires Restart" takes
effect when the content is next loaded.

What lasts: `pause`, `fast_forward`, `slow_motion`, `grab_mouse`,
`game_focus`, `recording` and `streaming` are states of this session. The
rest are settings, as if changed in the menu: RetroArch writes them to its
configuration when it saves it, usually on exit. Core options are written
to the core's options file when the content closes.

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

`STATE rewind <seconds>` takes the game back that far, where loading a slot
loses everything since that save. It needs rewind on (`OPTION show rewind`);
if it is off, ask the user before turning it on.

## When something fails

- **A game won't load.** `LOAD_CONTENT` says so when the file is missing
  (`no content at <path>`). For anything else, read the log:
  `GET_LOG` answers the lines since RetroArch's MCP server started and a
  `NEXT` number, and `GET_LOG` with `since` set to that number answers
  only what came after. So read `NEXT` before the load, and ask from it
  after. Look for `[ERROR]` and `[WARN]` lines: a missing BIOS or system
  file (they belong in `OPTION show system_directory`), a file the core
  can't read, a core that failed to open. `LIST_CORES` with the content
  path names the other cores to try.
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
  own key for it and answers only `pressed`: check the result on the
  menu's disc control page. A core without disc control answers
  `this core has no disk control`. Swapping discs was not tested when
  this was written.
- `SCREENSHOT` saves a picture to the user's screenshot directory and
  answers with its path. Use it when the user asks for one; to look
  yourself, `GET_FRAME`.
- `SHOW_MSG` shows a line of text on the screen.
- `REINIT` restarts the video or audio driver, or all of them: a first
  thing to try when the picture or the sound has stopped.
- `CORE load` with a path from `LIST_CORES`, then `CORE start`, runs a
  core that takes no content. `CORE unload` closes the content too.
- `REPLAY` plays and records input replays in the replay slot
  (`OPTION show replay_slot`). Playing one takes the game over, and
  recording writes to the slot: only on request.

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
