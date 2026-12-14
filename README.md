# RetroArch Skills

[Agent Skills](https://agentskills.io) that teach an AI assistant how to play
specific games through [RetroArch](https://www.retroarch.com)'s MCP server.

Each skill covers one game. It tells the assistant how to recognize the game,
how to map the game's controls to the RetroPad, which memory addresses to read
for state such as lives or position, and how to play it well.

For a game without a skill, ask the assistant to create one. The
`create-game-skill` skill has it work these out by experiment and write a new
skill. `use-retroarch` covers RetroArch itself: finding and loading games,
options, save states, its menu, and what to read when something fails.

## Games

### Nintendo - Game Boy

- [Pokemon - Red Version (USA, Europe) (SGB Enhanced)](skills/gb-pokemon-red-version-usa-europe-sgb-enhanced/SKILL.md)

### Nintendo - Nintendo Entertainment System

- [Kirby's Adventure (USA) (Rev 1)](skills/nes-kirbys-adventure-usa-rev-1/SKILL.md)
- [Mario Bros. (World)](skills/nes-mario-bros-world/SKILL.md)
- [Super Mario Bros. (World)](skills/nes-super-mario-bros-world/SKILL.md)
- [Teenage Mutant Ninja Turtles II - The Arcade Game (USA)](skills/nes-teenage-mutant-ninja-turtles-ii-the-arcade-game-usa/SKILL.md)

### Nintendo - Super Nintendo Entertainment System

- [Street Fighter II Turbo (USA)](skills/snes-street-fighter-ii-turbo-usa/SKILL.md)

### Sega - Mega Drive - Genesis

- [Sonic The Hedgehog (USA, Europe)](skills/md-sonic-the-hedgehog-usa-europe/SKILL.md)

## General

- [Use RetroArch](skills/use-retroarch/SKILL.md): load games from playlists,
  change options and settings, save and load states, move through the menu,
  and read the log when a game won't load.
- [Create a game skill](skills/create-game-skill/SKILL.md): work out a new
  game's controls and memory by experiment and write its skill, or add to
  a skill a game already has.

## Requirements

- A RetroArch build with the MCP server (`HAVE_MCP`)
- An MCP client that supports skills, such as
  [Claude Code](https://claude.com/claude-code)
- Your own legally obtained game content

## Setup

### 1. Enable the MCP server in RetroArch

Open **Settings > Network**, turn on **MCP Server**, and restart RetroArch. On
that first start it makes a random token and shows it under **MCP Server
Token**; copy it for the next step. To choose your own, enter it there, or set
it in `retroarch.cfg`:

```ini
mcp_server_enable = "true"
mcp_server_port = "55357"
mcp_server_token = "choose-a-secret"
```

### 2. Connect your MCP client

For Claude Code:

```sh
claude mcp add --transport http retroarch http://127.0.0.1:55357/mcp \
  --header "Authorization: Bearer <token>"
```

Or edit within your `~/.claude.json` MCP configuration settings:

```json
  "mcpServers": {
    "retroarch": {
      "type": "http",
      "url": "http://127.0.0.1:55357/mcp",
      "headers": {
        "Authorization": "Bearer <token>"
      }
    }
  }
```

Use `127.0.0.1` rather than `localhost`: the server listens on `127.0.0.1`, and
`localhost` can resolve to the IPv6 `::1` first.

Or let the client start RetroArch itself and talk to it over stdin and stdout,
with no token and no need for the MCP Server setting. RetroArch quits when the
client does:

```sh
claude mcp add retroarch -- /path/to/retroarch --mcp-stdio
```

Name the server `retroarch`. The skills pre-approve tools such as
`mcp__retroarch__PRESS` by that name, so under another name every call
prompts for permission. Tools that can lose progress, such as `RESET` and the
save state tools, always prompt.

### 3. Install the skills

As a Claude Code plugin:

```text
/plugin marketplace add robloach/retroarch-skills
/plugin install retroarch-skills@retroarch-skills
```

Or with `skills`:

```sh
npx skills add robloach/retroarch-skills
```

Or GitHub CLI:

```sh
gh skill install robloach/retroarch-skills --scope user
```

Alternatively, manually copy individual skill directories from
[`skills/`](skills/) into `~/.claude/skills/`, or into the skills directory of
another agent.

## Usage

Load a game in RetroArch, then ask the assistant to play it:

> Play the first level of Super Mario Bros.
>
> Get Kirby the Spark ability, then clear stage 1-1.
>
> How many lives and how much health does Kirby have?
>
> Help Mario jump over this ledge.
>
> Improve the Kirby skill, find the byte that says which stage we're currently in.
>
> Create a skill for the game that's loaded.
>
> Load Kirby's Adventure from my NES playlist, and turn on the frame rate.

## Layout

```text
skills/
  <system>-<slug>/        one game, such as nes-super-mario-bros-world
    SKILL.md
    references/           optional: long material read only when needed
  create-game-skill/      general skills, with no game metadata
    SKILL.md
    assets/
      template.md         the template every game skill follows
    references/
      systems.md          what each system's cores publish
  use-retroarch/
    SKILL.md
scripts/
  validate.py             checks every skill; CI runs it
```

Directory names are a short system code (`nes`, `snes`, `gba`, ...) and a slug
of the game's [No-Intro](https://no-intro.org) name, which is the name
RetroArch's database uses. The exact name and the system are stored in the
skill's frontmatter, next to the cores the skill works with, so a running game
can be matched to its skill. See [CONTRIBUTING.md](CONTRIBUTING.md) for the
full conventions.

## Contributing

New game skills are welcome. Load the game, ask the assistant to create a
skill for it with `create-game-skill`, then test what it wrote. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the conventions, and
[the template](skills/create-game-skill/assets/template.md) to write one by
hand.

## License

[MIT](LICENSE). This repository does not include or link to game content.
