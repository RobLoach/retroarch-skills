#!/usr/bin/env python3
"""Validate every skills/<slug>/SKILL.md against the repository conventions.

See CONTRIBUTING.md. A skill without a `metadata:` map is a general skill and
skips the game checks. Uses only the standard library, so the frontmatter
parser handles single-line `key: value` pairs and one nested `metadata:` map.
"""

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
CRC_RE = re.compile(r"^[0-9a-fA-F]{8}$")
CORE_RE = re.compile(r"^[a-z0-9_+-]+_libretro$")
# Directory prefix for each libretro-database system. Add a system here
# before its first skill.
SYSTEM_CODES = {
    "Atari - 2600": "a2600",
    "Atari - 7800": "a7800",
    "Atari - Lynx": "lynx",
    "Bandai - WonderSwan": "ws",
    "Bandai - WonderSwan Color": "wsc",
    "Coleco - ColecoVision": "coleco",
    "Commodore - 64": "c64",
    "Microsoft - MSX": "msx",
    "Microsoft - MSX2": "msx2",
    "NEC - PC Engine - TurboGrafx 16": "pce",
    "NEC - PC Engine CD - TurboGrafx-CD": "pcecd",
    "NEC - PC Engine SuperGrafx": "sgx",
    "Nintendo - Family Computer Disk System": "fds",
    "Nintendo - Game Boy": "gb",
    "Nintendo - Game Boy Advance": "gba",
    "Nintendo - Game Boy Color": "gbc",
    "Nintendo - Nintendo 64": "n64",
    "Nintendo - Nintendo DS": "nds",
    "Nintendo - Nintendo Entertainment System": "nes",
    "Nintendo - Super Nintendo Entertainment System": "snes",
    "Nintendo - Virtual Boy": "vb",
    "Sega - 32X": "32x",
    "Sega - Game Gear": "gg",
    "Sega - Master System - Mark III": "sms",
    "Sega - Mega Drive - Genesis": "md",
    "Sega - Mega-CD - Sega CD": "segacd",
    "Sega - SG-1000": "sg1000",
    "Sega - Saturn": "saturn",
    "SNK - Neo Geo Pocket": "ngp",
    "SNK - Neo Geo Pocket Color": "ngpc",
    "Sony - PlayStation": "psx",
    "Sony - PlayStation Portable": "psp",
}

# RetroArch MCP tools marked destructive, plus loading content over a
# running game. Skills must not pre-approve them. STATE, REPLAY and CORE
# took over the slot, replay and core commands below them, which stay
# listed for servers that still offer them as tools.
DESTRUCTIVE = {
    "WRITE_CORE_MEMORY", "STATE", "REPLAY", "CORE", "LOAD_CONTENT",
    "CLOSE_CONTENT", "QUIT", "RESET", "MENU",
    "LOAD_STATE_SLOT", "SAVE_STATE_SLOT", "PLAY_REPLAY_SLOT", "SEEK_REPLAY",
    "RECORD_REPLAY", "SAVE_FILES", "LOAD_FILES", "LOAD_CORE", "START_CORE",
    "UNLOAD_CORE",
}

# Every tool RetroArch's MCP server lists. A skill that pre-approves a name
# not here is pre-approving nothing, and usually means a tool was renamed.
KNOWN_TOOLS = {
    "CLOSE_CONTENT", "CORE", "CORE_OPTION", "DISK", "GET_FRAME", "GET_LOG",
    "GET_MEMORY_MAP", "GET_PLAYLIST", "GET_STATUS", "INPUT", "LIST_CORES",
    "LIST_PLAYLISTS", "LOAD_CONTENT", "MENU", "OPTION", "PRESS", "QUIT",
    "READ_CORE_MEMORY", "REINIT", "REPLAY", "RESET", "RUN_FRAMES",
    "RUN_UNTIL", "SCREENSHOT", "SET_SHADER", "SHOW_MSG", "STATE", "STEPS",
    "WATCH", "WRITE_CORE_MEMORY",
}

# Tools folded into others, and what a skill calls instead.
RETIRED = {
    "SET_INPUT": "INPUT set", "RELEASE_INPUT": "INPUT release",
    "GET_INPUT": "INPUT show", "GET_OPTION": "OPTION show",
    "SET_OPTION": "OPTION set", "GET_CORE_OPTION": "CORE_OPTION show",
    "SET_CORE_OPTION": "CORE_OPTION set", "LOAD_CORE": "CORE load",
    "START_CORE": "CORE start", "UNLOAD_CORE": "CORE unload",
    "SAVE_STATE_SLOT": "STATE save", "LOAD_STATE_SLOT": "STATE load",
}

# Advice RetroArch has since made wrong, and what is true now. Matched with
# runs of whitespace as one space, so a phrase is found across a line break.
STALE = {
    "counting the ones a call turns `off`":
        "WATCH counts the list a call leaves, so one call can turn a label off and add another",
    "turns any `off`":
        "WATCH counts the list a call leaves, so one call can turn a label off and add another",
    "is checked after every step":
        "a stop is checked after every frame, not every step",
    "checked from the first step":
        "a stop is checked after every frame, not every step",
    "Wait the state out first":
        "write `stop becomes <condition>`, which ends a call only once the condition starts to hold",
}

RETIRED_RE = re.compile(r"`(" + "|".join(RETIRED) + r")\b")
LINK_RE = re.compile(r"\]\(([^)#:]+\.md)\)")
TEMPLATE = SKILLS / "create-game-skill" / "assets" / "template.md"
# A game skill's ## sections, in this order; others may sit between them.
SECTIONS = ["Quick start", "Confirm the game", "Setup", "Controls", "Memory",
            "Playing", "Pitfalls", "Ask first"]


def slugify(game):
    text = unicodedata.normalize("NFKD", game)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = text.lower().replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None
    data, section = {}, None
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, sep, value = line.strip().partition(":")
        if not sep:
            continue
        if line[0] in " \t":
            if section is not None:
                data[section][key.strip()] = unquote(value)
        elif value.strip():
            data[key.strip()] = unquote(value)
            section = None
        else:
            section = key.strip()
            data[section] = {}
    return data


def sections(text):
    """Map each ## and ### heading to the text under it, up to the next."""
    parts = re.split(r"^(#{2,3}) (.+)$", text, flags=re.M)
    return {parts[i + 1].strip(): parts[i + 2] for i in range(1, len(parts) - 2, 3)}


def flat(text):
    return " ".join(text.split())


def shared_text():
    """The template's text every game skill repeats word for word: the
    Confirm the game bullets, each Ask first paragraph, STEPS and WATCH, and
    Going back."""
    parts = sections(TEMPLATE.read_text(encoding="utf-8"))
    confirm = re.findall(r"^- .+(?:\n  .+)*", parts["Confirm the game"], re.M)
    ask = parts["Ask first"].strip().split("\n\n")
    return [flat(t) for t in confirm + ask
            + [parts["STEPS and WATCH"], parts["Going back"]]]


def check(skill, seen, listed, shared):
    errors = []
    slug = skill.parent.name
    data = frontmatter(skill.read_text(encoding="utf-8"))
    if data is None:
        return ["missing --- frontmatter"]

    name = data.get("name", "")
    if name != slug:
        errors.append(f"name {name!r} does not match directory {slug!r}")
    if not NAME_RE.match(slug) or len(slug) > 64:
        errors.append("directory must be lowercase letters, numbers and hyphens, at most 64 characters")

    description = data.get("description", "")
    if not description:
        errors.append("description is missing")
    elif len(description) > 1024:
        errors.append(f"description is {len(description)} characters, the limit is 1024")

    if not data.get("license"):
        errors.append("license is missing")
    compatibility = data.get("compatibility", "")
    if len(compatibility) > 500:
        errors.append(f"compatibility is {len(compatibility)} characters, the limit is 500")
    for tool in data.get("allowed-tools", "").split():
        server, _, bare = tool.rpartition("__")
        if bare in DESTRUCTIVE:
            errors.append(f"allowed-tools: {tool} can lose the user's progress; leave it to a prompt")
        elif server != "mcp__retroarch" or bare not in KNOWN_TOOLS:
            errors.append(f"allowed-tools: {tool} is not a RetroArch tool")

    # every file of the skill: no retired tool, no link to a missing file
    for path in sorted(skill.parent.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(skill.parent)
        where = "" if rel.name == "SKILL.md" and rel.parent == Path(".") else f"{rel}: "
        for old in sorted(set(RETIRED_RE.findall(text))):
            errors.append(f"{where}{old} is gone; call {RETIRED[old]}")
        for link in LINK_RE.findall(text):
            if not (path.parent / link).is_file():
                errors.append(f"{where}links to {link}, which does not exist")
        for phrase, now in STALE.items():
            if phrase in flat(text):
                errors.append(f"{where}says {phrase!r}, which is out of date: {now}")

    # every reference is linked from SKILL.md, which stays under the limit
    text = skill.read_text(encoding="utf-8")
    linked = {(skill.parent / link).resolve() for link in LINK_RE.findall(text)}
    for path in sorted((skill.parent / "references").rglob("*.md")):
        if path.resolve() not in linked:
            errors.append(f"{path.relative_to(skill.parent)} is not linked from SKILL.md")
    lines = len(text.splitlines())
    if lines > 500:
        errors.append(f"SKILL.md is {lines} lines, the limit is 500")

    metadata = data.get("metadata")
    if metadata is None:
        return errors
    if not isinstance(metadata, dict):
        return errors + ["metadata must be a map"]
    game = metadata.get("game", "")
    system = metadata.get("system", "")
    cores = metadata.get("cores", "").split()
    crc32 = metadata.get("crc32")
    if not system:
        errors.append("metadata.system is missing")
    elif system not in SYSTEM_CODES:
        errors.append(f"metadata.system {system!r} has no code; add one to SYSTEM_CODES in scripts/validate.py")
    if not game:
        errors.append("metadata.game is missing")
    elif system in SYSTEM_CODES:
        expected = SYSTEM_CODES[system] + "-" + slugify(game)
        if slug != expected:
            errors.append(f"directory should be {expected!r}: the system code, a hyphen, and the slug of metadata.game")
    for core in cores:
        if not CORE_RE.match(core):
            errors.append(f"metadata.cores: {core!r} is not a core name such as fceumm_libretro")
    if crc32 is not None and not CRC_RE.match(crc32):
        errors.append("metadata.crc32 must be 8 hex digits")

    template_tools = frontmatter(TEMPLATE.read_text(encoding="utf-8"))["allowed-tools"]
    if data.get("allowed-tools") != template_tools:
        errors.append("allowed-tools must match the template's list")
    text = skill.read_text(encoding="utf-8")
    found = [h for h in re.findall(r"^## (.+)$", text, re.M) if h in SECTIONS]
    if found != SECTIONS:
        missing = [h for h in SECTIONS if h not in found]
        errors.append(f"sections must be {', '.join(SECTIONS)}, in that order"
                      + (f"; missing {', '.join(missing)}" if missing else ""))
    body = flat(text)
    for block in shared:
        if block not in body:
            errors.append(f"differs from the template's shared text: {block[:60]}...")

    key = (game, system)
    if game and system:
        if key in seen:
            errors.append(f"same game and system as {seen[key]}")
        seen[key] = slug
        if slug not in listed:
            errors.append(f"not in README.md's Games list; add it under '### {system}'")
        elif listed[slug] != system:
            errors.append(f"listed in README.md under '### {listed[slug]}', not '### {system}'")
    return errors


def readme_games():
    """Map each skill linked in README.md's Games section to its ### heading."""
    listed, heading, inside = {}, None, False
    for line in (ROOT / "README.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            inside = line.strip() == "## Games"
        elif inside and line.startswith("### "):
            heading = line[4:].strip()
        elif inside:
            for slug in re.findall(r"\(skills/([^/)]+)/SKILL\.md\)", line):
                listed[slug] = heading
    return listed


def main():
    skills = sorted(SKILLS.glob("*/SKILL.md"))
    seen, failed = {}, 0
    listed = readme_games()
    shared = shared_text()
    for skill in skills:
        errors = check(skill, seen, listed, shared)
        for error in errors:
            print(f"{skill.relative_to(ROOT)}: {error}")
        failed += bool(errors)
    for directory in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        if not (directory / "SKILL.md").is_file():
            print(f"{directory.relative_to(ROOT)}: missing SKILL.md")
            failed += 1
    # README.md and CONTRIBUTING.md link only to files that exist
    for doc in ("README.md", "CONTRIBUTING.md"):
        for link in LINK_RE.findall((ROOT / doc).read_text(encoding="utf-8")):
            if not (ROOT / link).is_file():
                print(f"{doc}: links to {link}, which does not exist")
                failed += 1
    print(f"{len(skills)} skill(s) checked, {failed} with problems")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
