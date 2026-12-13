# Contributing

Each skill teaches an assistant to play one game through RetroArch's MCP
server. To add a game:

1. Load the game in RetroArch, and ask the assistant to create a skill for
   it. The [`create-game-skill`](skills/create-game-skill/SKILL.md) skill
   has it work out the controls, memory addresses and a memory signature by
   experiment, then write `skills/<name>/SKILL.md` from its
   [template](skills/create-game-skill/assets/template.md). To write one by
   hand instead, copy the template and fill it in. To add to a game's
   skill - another stage, a boss, another core - ask the assistant to
   improve it: the same skill covers that.
2. Read what it wrote, and test it against the real game. Check anything the
   assistant says it didn't verify. Make sure the game is in the Games list
   in `README.md`, under its system.
3. Run `python3 scripts/validate.py`.
4. Open a pull request.

## Naming

Start with the game's exact [No-Intro](https://no-intro.org) name, as listed in
[libretro-database](https://github.com/libretro/libretro-database), for example
`Super Mario Bros. (World)`.

The directory name and the `name` field are the system's code, a `-`, and the
slug of the No-Intro name. To slug the name:

1. Convert accented letters to plain ASCII (`Pokémon` becomes `pokemon`).
2. Lowercase it.
3. Remove apostrophes (`Kirby's` becomes `kirbys`).
4. Replace each run of other non-alphanumeric characters with a single `-`.
5. Trim leading and trailing `-`.

| Code | No-Intro name | Directory |
| --- | --- | --- |
| `nes` | `Super Mario Bros. (World)` | `nes-super-mario-bros-world` |
| `nes` | `Legend of Zelda, The (USA)` | `nes-legend-of-zelda-the-usa` |
| `nes` | `Kirby's Adventure (USA) (Rev 1)` | `nes-kirbys-adventure-usa-rev-1` |
| `md` | `Sonic The Hedgehog (USA, Europe)` | `md-sonic-the-hedgehog-usa-europe` |

The codes are in `SYSTEM_CODES` in
[`scripts/validate.py`](scripts/validate.py), such as `nes`, `snes`, `gb`,
`gba`, `md` and `psx`. For a system that isn't listed yet, add a short code
there. The prefix keeps games that share a name on different systems apart:
`Pac-Man (USA)` is a No-Intro name on five systems.

The [Agent Skills spec](https://agentskills.io/specification) requires these
rules. A skill's `name` must be lowercase letters, numbers, and hyphens, and it
must match its directory.

General skills that aren't about one game, such as `create-game-skill`, have no
`metadata` map. The validator checks their `name`, `description`, `license`,
`compatibility` and `allowed-tools`, but not `metadata`. What a general
skill says of a tool should be checked against the running server, as a
game skill's addresses are against the game.

## Frontmatter

```yaml
---
name: nes-super-mario-bros-world
description: Plays Super Mario Bros. (World) on the Nintendo Entertainment System through RetroArch's MCP server. Use when GET_STATUS reports Super Mario Bros. (World) or the user asks to play it.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", and a core that publishes a memory map.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__READ_CORE_MEMORY mcp__retroarch__PRESS ...
metadata:
  game: "Super Mario Bros. (World)"
  system: "Nintendo - Nintendo Entertainment System"
  cores: "fceumm_libretro nestopia_libretro mesen_libretro quicknes_libretro"
  crc32: "D445F698"
---
```

- `name`: the system code, a `-`, and the slug, matching the directory.
- `description`: one line, at most 1024 characters. Say what the skill does,
  then when to use it. The assistant sees only this text when it decides
  whether to load the skill.
- `license`: `MIT`, so the license travels with a skill copied out on its
  own.
- `compatibility`: what the skill needs to run, at most 500 characters. Copy
  it from the template.
- `allowed-tools`: the RetroArch tools the assistant may call without a
  prompt while the skill is active, separated by spaces. Copy the template's
  list: reads, input, frame stepping, and `OPTION`. Never add a tool that can
  lose progress, such as `RESET`, `WRITE_CORE_MEMORY`, `LOAD_CONTENT` or
  `STATE`; the validator rejects them. `OPTION` is there for `OPTION show`.
  Its `set` can start a recording or a stream and turn on achievements
  hardcore mode, so the shared Ask first text has the assistant ask before
  any `OPTION set`.
- `metadata.game`: the exact No-Intro name.
- `metadata.system`: the libretro-database system name, such as
  `Nintendo - Super Nintendo Entertainment System`.
- `metadata.cores`: the cores the skill works with, separated by spaces, most
  preferred first. A skill that reads memory needs a core that publishes a
  memory map (`GET_MEMORY_MAP`), and the map must place the RAM at the
  addresses the skill uses. A core without a map lists the RAM it hands over
  in space `core`, at offsets that need not match the console's addresses;
  don't list such a core unless you tested the skill on it. List more than
  one core where you can, and don't write instructions that only one core
  needs.
- `metadata.crc32`: optional. The ROM's CRC32 as listed in No-Intro, as 8 hex
  digits. "Confirm the game" checks the name and a memory signature. An
  assistant that can read the ROM file, found through the system playlist,
  also compares CRCs when the name differs or the memory can't be read. It
  asks the user only when it can verify neither. For formats with a header,
  such as `.nes`, give the CRC without the header, because headers differ
  between dumps of the same ROM. Say in "Confirm the game" how many bytes to
  skip.

Keep every value on one line. The validator does not parse multi-line YAML.

## Writing a good game skill

- **Confirm the game by memory.** Give a few RAM bytes the game writes and
  keeps in every mode, such as a warm-boot marker or code copied into RAM.
  This also catches renamed ROMs and cores without a memory map.
- **Verify everything in the running game.** Test each memory address with
  `READ_CORE_MEMORY` or `WATCH`, and test each input sequence with `PRESS`,
  `INPUT` or `STEPS`. Don't copy RAM maps without checking them.
- **Keep what you didn't test apart.** `SKILL.md` and its tables hold only
  what was tested. Leads worth keeping, such as the rest of a published
  RAM map or a walkthrough's tips, go in a `references/` file that says at
  its top where they came from and that they are not tested. `SKILL.md`
  links it, with a line to confirm a value the first time it is relied on.
- **Play in lists.** `WATCH` the bytes a step needs once, and give the common
  moves as `STEPS` lists - approach, jump and land in one call, with a `stop`
  for a death - rather than a read and a press per call.
- **Use frames, not seconds.** Tools such as `PRESS` and `RUN_FRAMES` count
  frames. Give timings as frame counts, and state the frame rate, for example
  60 for NTSC or 50 for PAL.
- **Use the RetroPad.** Give controls as RetroPad names (`a`, `b`, `start`,
  `right`, `right+a`), not as the original console's button labels.
- **Read state, don't guess it.** An addresses table beats screenshots. List
  each address with its size and meaning.
- **Save states use the AI Agent save slots, 990-999, only.** Skills share
  them, so the player's own slots are never touched.
- **Test it as a newcomer.** Have an assistant with no other notes play a
  stretch from the skill alone. It finds the instructions that only made
  sense to whoever wrote them.
- **Mark destructive steps.** `RESET`, `CLOSE_CONTENT`,
  `WRITE_CORE_MEMORY`, and `LOAD_CONTENT` over a running game can lose the
  player's progress. Tell the assistant to ask first, and to ask before
  anything in the game that writes its battery save.
- **Start with a Quick start.** The first calls, in order: confirm the game,
  reach play, `WATCH`, and the shape of a stretch of play.
- **Start small.** A skill is ready to share once it confirms the game,
  reaches play from a paused load, lists the controls and the memory an
  assistant plays by, and plays a first stretch with a stop on a death.
  Routes, bosses and later stages can follow, each in its own reference.
- **Keep it short.** Keep `SKILL.md` under about 500 lines. Put long material
  used only sometimes, such as full level routes, in `references/` next to it
  and link to it; the assistant reads it only when it needs it. For a game
  in stages, give each its own file, numbered in the order they are played:
  `references/zone-1.md`, `zone-2.md` (or `world-`, `level-`, as the game
  calls them), each covering all of that stage's acts, its boss, and what
  was tested there apart from what was only read elsewhere.
- **Don't include ROMs or links to ROMs.**

## Validation

```sh
python3 scripts/validate.py
```

The validator checks names, frontmatter, duplicate games, and that every game
is in the README's Games list. It also checks that `allowed-tools` names only
tools RetroArch has, that no file still calls a tool RetroArch folded into
another (`SET_INPUT` is now `INPUT set`), and that every link to a `.md` file
resolves. A game skill must have the template's `##` sections in order,
its `allowed-tools`, and its shared text word for word: the Confirm the game
bullets, the Ask first paragraphs, and STEPS and WATCH and Going back under
Pitfalls. To
change shared text, change the template and every game skill together. When
RetroArch adds or renames a tool, update `KNOWN_TOOLS` and `RETIRED` in
`scripts/validate.py`. It also fails a SKILL.md over 500 lines, a
`references/` file SKILL.md does not link to, and a broken `.md` link in
README.md or CONTRIBUTING.md. CI runs it on every pull request, along with
its tests: `python3 -m unittest discover -s scripts`.
