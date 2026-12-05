#!/usr/bin/env python3
"""Tests for validate.py. Run: python3 -m unittest discover -s scripts"""

import io
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402

GOOD = "nes-super-mario-bros-world"
SYSTEM = "Nintendo - Nintendo Entertainment System"


class Slugify(unittest.TestCase):
    def test_naming_table(self):
        # every row of CONTRIBUTING.md's Naming table, plus an accent
        for game, slug in [
            ("Super Mario Bros. (World)", "super-mario-bros-world"),
            ("Legend of Zelda, The (USA)", "legend-of-zelda-the-usa"),
            ("Kirby's Adventure (USA) (Rev 1)", "kirbys-adventure-usa-rev-1"),
            ("Sonic The Hedgehog (USA, Europe)", "sonic-the-hedgehog-usa-europe"),
            ("Pokémon", "pokemon"),
        ]:
            self.assertEqual(validate.slugify(game), slug)


class Frontmatter(unittest.TestCase):
    def test_parses_keys_quotes_and_metadata(self):
        data = validate.frontmatter(
            "---\nname: x\ndescription: 'a: b'\nmetadata:\n"
            '  game: "G (USA)"\n  crc32: "D445F698"\nlicense: MIT\n---\nbody\n')
        self.assertEqual(data, {
            "name": "x", "description": "a: b", "license": "MIT",
            "metadata": {"game": "G (USA)", "crc32": "D445F698"}})

    def test_missing_fence(self):
        self.assertIsNone(validate.frontmatter("name: x\n"))
        self.assertIsNone(validate.frontmatter("---\nname: x\n"))


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shared = validate.shared_text()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name) / GOOD
        shutil.copytree(validate.SKILLS / GOOD, self.dir)
        self.skill = self.dir / "SKILL.md"
        self.listed = {GOOD: SYSTEM}

    def edit(self, old, new):
        text = self.skill.read_text(encoding="utf-8")
        self.assertIn(old, text)
        self.skill.write_text(text.replace(old, new, 1), encoding="utf-8")

    def errors(self):
        return validate.check(self.skill, {}, self.listed, self.shared)

    def assertError(self, fragment):
        errors = self.errors()
        self.assertTrue(any(fragment in e for e in errors), errors)

    def test_good_skill_passes(self):
        self.assertEqual(self.errors(), [])

    def test_name_mismatch(self):
        self.edit(f"name: {GOOD}", "name: nes-other")
        self.assertError("does not match directory")

    def test_destructive_tool(self):
        self.edit("allowed-tools: ", "allowed-tools: mcp__retroarch__RESET ")
        self.assertError("mcp__retroarch__RESET can lose")

    def test_unknown_tool(self):
        self.edit("allowed-tools: ", "allowed-tools: mcp__retroarch__FLY ")
        self.assertError("mcp__retroarch__FLY is not a RetroArch tool")

    def test_retired_tool(self):
        self.edit("# Super Mario Bros.", "# Super Mario Bros.\n\nCall `SET_INPUT`.")
        self.assertError("SET_INPUT is gone; call INPUT set")

    def test_stale_advice(self):
        self.edit("# Super Mario Bros.", "# Super Mario Bros.\n\n`WATCH` takes 16, counting the\nones a call turns `off`.")
        self.assertError("is out of date: WATCH counts the list a call leaves")

    def test_broken_link(self):
        self.edit("# Super Mario Bros.", "# Super Mario Bros.\n\n[x](references/nope.md)")
        self.assertError("links to references/nope.md, which does not exist")

    def test_unlinked_reference(self):
        (self.dir / "references" / "extra.md").write_text("x\n", encoding="utf-8")
        self.assertError("references/extra.md is not linked from SKILL.md")

    def test_too_long(self):
        self.skill.write_text(self.skill.read_text(encoding="utf-8") + "x\n" * 500,
                              encoding="utf-8")
        self.assertError("the limit is 500")

    def test_wrong_directory(self):
        self.edit('game: "Super Mario Bros. (World)"', 'game: "Super Mario Bros. (USA)"')
        self.assertError("directory should be 'nes-super-mario-bros-usa'")
        self.edit(f'system: "{SYSTEM}"', 'system: "Sega - Mega Drive - Genesis"')
        self.assertError("directory should be 'md-super-mario-bros-usa'")

    def test_bad_crc32(self):
        self.edit('crc32: "D445F698"', 'crc32: "D445F69"')
        self.assertError("crc32 must be 8 hex digits")

    def test_not_in_readme(self):
        self.listed = {}
        self.assertError("not in README.md's Games list")


class Main(unittest.TestCase):
    def test_repo_is_valid(self):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(validate.main(), 0)


if __name__ == "__main__":
    unittest.main()
