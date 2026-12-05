#!/usr/bin/env python3
"""Tests for check_upstream.py. Run: python3 -m unittest discover -s scripts"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_upstream  # noqa: E402
import validate  # noqa: E402

HEADER = """
   { "HELP",    command_help,    "[command]", "List.", CMD_INFO_READ_ONLY | CMD_INFO_NO_TOOL, NULL },
   { "STATE",   command_state,   "<save|load>", "Save.", CMD_INFO_DESTRUCTIVE, cmd_params_state },
   { "WATCH",   command_watch,   "<label>", "Watch.", 0, cmd_params_watch },
   { "SCREENSHOT", RARCH_SCREENSHOT, "Take a screenshot.", 0 },
   { "SEND_DEBUG_INFO", RARCH_SEND_DEBUG_INFO, "Deprecated.", 0 },
   { "MORE",    "more",          NULL },
"""


class UpstreamTools(unittest.TestCase):
    def test_reads_tools_and_destructive(self):
        self.assertEqual(check_upstream.upstream_tools(HEADER), {
            "STATE": True, "WATCH": False, "SCREENSHOT": False})

    def test_current_lists_agree(self):
        tools = {name: name in validate.DESTRUCTIVE for name in validate.KNOWN_TOOLS}
        self.assertEqual(check_upstream.compare(tools), [])

    def test_new_removed_and_destructive(self):
        tools = {name: False for name in validate.KNOWN_TOOLS - {"WATCH"}}
        tools["FLY"] = False
        tools["SHOW_MSG"] = True
        problems = check_upstream.compare(tools)
        self.assertTrue(any(p.startswith("FLY is a tool upstream") for p in problems), problems)
        self.assertTrue(any(p.startswith("WATCH is no longer a tool") for p in problems), problems)
        self.assertTrue(any(p.startswith("SHOW_MSG is destructive") for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
