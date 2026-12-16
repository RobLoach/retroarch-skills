# Menu paths

Where settings that `OPTION` does not list are in RetroArch's menu, read
from the menu itself with the XMB driver. Labels are as an English (UK)
menu showed them; another language or version can word them differently,
so find each row by its label in the reply, never by an index kept from
here. Changing a value was tested only where it says so.

## Reaching Settings

| Driver | From `MENU open` with no game running |
| ------ | ------------------------------------- |
| XMB | `MENU right` once: the title turns from Main Menu to Settings. Tested |
| RGUI | `MENU a` on the Settings row of Main Menu. Not tested here |
| Ozone | `left` to the sidebar, `down` to Settings, `right` back to the list. Not tested here |

With a game running, `MENU open` shows the Quick Menu instead: `MENU b`
goes up to the tabs.

## Settings

| Setting | Path | Notes |
| ------- | ---- | ----- |
| Slow-Motion Rate | Settings > Frame Throttle | `left` and `right` on its index change it. Changed from 3.0x to 10.0x this way |
| Fast-Forward Rate | Settings > Frame Throttle | 0.0x is no limit |
| Rewind Support, buffer size | Settings > Frame Throttle > Rewind | `OPTION show rewind` reads the first |
| Menu, video, audio, input drivers | Settings > Drivers | Menu names the menu driver. Not changed here |
| RetroPad binds, hotkeys | Settings > Input > RetroPad Binds, Hotkeys | A bind waits for a real key or button: leave binding to the user |
| Confirm Quit, Close Content, Reset | Settings > Input | Why `MENU a` on those answers with a `message` first |
| Save states by core name or content directory | Settings > Saving | Decides the folder a state file is in |
| Save State: Thumbnails, Auto Save, Auto Load | Settings > Saving | |
| Log to a file | Settings > Logging | Not opened; the files go to `OPTION show log_dir` |
| Directories | Settings > Directory | `OPTION show` reads most without the menu |
| Username | Settings > User | The netplay nickname too |

The other rows of Settings: User Interface, Video, Audio, Latency,
Playlists, Core, Recording, Camera, Configuration, Accessibility, Power
Management, Network, Achievements.

## Quick Menu

Shown by `MENU open` while a game runs.

| Entry | What is under it |
| ----- | ---------------- |
| Save States | State Slot, Save State, Load State, Undo Load State, Undo Save State. `STATE` does the first three without the menu |
| Core Options | The same options `CORE_OPTION show` lists |
| Disc Control | Only with a core that has disc control: Current Disc Index, Eject Disc or Insert Disc, Load New Disc. Eject and insert were tested here |
| Cheats | Below |
| Shaders | `SET_SHADER` and `OPTION set shader` cover loading and turning off |
| Reset, Close Content | Lose the game's progress: only on request |

## Cheats

Quick Menu > Cheats holds: Start or Continue Cheat Search, Auto-Apply
Cheats During Game Load, Apply After Toggle, Load Cheat File (Replace),
Load Cheat File (Append), Save Cheat File As, Add New Cheat to Top, Add
New Cheat to Bottom, Delete All Cheats, Reload Game Specific Cheats, and
Apply Changes.

Load Cheat File opens a file list at `OPTION show cheat_database_path`.
No cheat was loaded or applied when this was written: the install at hand
had no cheat database, only folders of cheats saved per core. What is
known from reading, not from testing:

- A cheat file is `<game>.cht`, sorted in folders by system where the
  database from the Online Updater is installed.
- A code written `ADDR:VALUE` is a RAM write; a letter code (Game Genie)
  patches the ROM and depends on the core.
- A loaded cheat does nothing until it is turned on and Apply Changes is
  chosen, unless Apply After Toggle is on.

A cheat changes the game's memory and can break a save: ask first, as for
`WRITE_CORE_MEMORY`.
