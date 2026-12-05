#!/usr/bin/env python3
"""Compare validate.py's tool lists with the tools RetroArch's MCP server lists.

Reads command.h from RetroArch's master branch, or from a path given as the
first argument, and fails when a tool was added, removed, or became
destructive without KNOWN_TOOLS and DESTRUCTIVE following. CI runs it weekly.
"""

import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402

URL = "https://raw.githubusercontent.com/libretro/RetroArch/master/command.h"
# A command row: its name, its handler or hotkey, and the rest of the line.
ROW_RE = re.compile(r'^\s*\{\s*"([A-Z_]+)",\s*(?:command_\w+|RARCH_\w+)\s*,(.*)$', re.M)


def upstream_tools(text):
    """Map each command offered as a tool to whether it is destructive."""
    tools = {}
    for name, rest in ROW_RE.findall(text):
        if "CMD_INFO_NO_TOOL" in rest or '"Deprecated."' in rest:
            continue
        tools[name] = "CMD_INFO_DESTRUCTIVE" in rest
    return tools


def compare(tools):
    problems = []
    for name in sorted(set(tools) - validate.KNOWN_TOOLS):
        problems.append(f"{name} is a tool upstream; add it to KNOWN_TOOLS")
    for name in sorted(validate.KNOWN_TOOLS - set(tools)):
        problems.append(f"{name} is no longer a tool upstream; drop it from KNOWN_TOOLS, and add it to RETIRED if another tool took it over")
    for name in sorted(n for n, destructive in tools.items() if destructive):
        if name not in validate.DESTRUCTIVE:
            problems.append(f"{name} is destructive upstream; add it to DESTRUCTIVE")
    return problems


def main():
    if len(sys.argv) > 1:
        text = Path(sys.argv[1]).read_text(encoding="utf-8")
    else:
        with urllib.request.urlopen(URL, timeout=30) as response:
            text = response.read().decode("utf-8")
    tools = upstream_tools(text)
    if not tools:
        print("found no tools in command.h; has its layout changed?")
        return 1
    problems = compare(tools)
    for problem in problems:
        print(problem)
    print(f"{len(tools)} upstream tool(s) checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
