#!/usr/bin/env python3
"""Structural checks for the OpenCode skill adaptations."""

import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

import yaml


ROOT = Path(__file__).resolve().parent.parent
OPENCODE = ROOT / "opencode_plugins"
CLAUDE_ONLY = (
    "allowed-tools",
    "CLAUDE_PLUGIN_ROOT",
    "${CLAUDE_PLUGIN_DATA}",
    "AskUserQuestion",
    "EnterPlanMode",
    "multiSelect",
    "subagent_type",
    "Task tool",
    "run_in_background",
    "BashOutput",
)


def frontmatter(text: str) -> dict:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 3)
    if end == -1:
        raise AssertionError("unterminated frontmatter")
    return yaml.safe_load(text[4:end]) or {}


class SkillTests(unittest.TestCase):
    def skills(self):
        return sorted(OPENCODE.glob("*/skills/*/SKILL.md"))

    def test_every_skill_has_matching_name_and_description(self):
        self.assertTrue(self.skills())
        for path in self.skills():
            with self.subTest(skill=str(path.relative_to(ROOT))):
                meta = frontmatter(path.read_text())
                self.assertEqual(meta.get("name"), path.parent.name)
                self.assertTrue(str(meta.get("description", "")).strip())

    def test_no_claude_only_tool_names_remain(self):
        for path in self.skills():
            text = path.read_text()
            for token in CLAUDE_ONLY:
                with self.subTest(skill=str(path.relative_to(ROOT)), token=token):
                    self.assertNotIn(token, text)

    def test_plugin_manifests_match_sources(self):
        for manifest in sorted(OPENCODE.glob("*/plugin.json")):
            with self.subTest(plugin=manifest.parent.name):
                data = json.loads(manifest.read_text())
                self.assertEqual(data["name"], manifest.parent.name)
                self.assertEqual(Path(data["source"]), Path("plugins") / manifest.parent.name)
                self.assertTrue((OPENCODE / manifest.parent.name / "LICENSE").is_file())

    def test_brainstorm_rules_precedence(self):
        script = OPENCODE / "brainstorm/skills/brainstorm/scripts/resolve-rules.sh"
        with tempfile.TemporaryDirectory(prefix="opencode-skills-") as temp:
            base = Path(temp)
            project = base / "project"
            config = base / "config"
            (project / ".opencode").mkdir(parents=True)
            (config / "brainstorm").mkdir(parents=True)
            env = dict(os.environ, OPENCODE_CONFIG_DIR=str(config))

            def resolve():
                return subprocess.run(
                    ["bash", str(script), "brainstorm-rules.md"],
                    cwd=project, env=env, text=True, capture_output=True, check=True,
                ).stdout

            self.assertEqual(resolve(), "")
            (config / "brainstorm/brainstorm-rules.md").write_text("user\n")
            self.assertEqual(resolve(), "user\n")
            (project / ".opencode/brainstorm-rules.md").write_text("")
            self.assertEqual(resolve(), "user\n")
            (project / ".opencode/brainstorm-rules.md").write_text("project\n")
            self.assertEqual(resolve(), "project\n")

    def test_bundled_scripts_are_executable_and_parse(self):
        scripts = [OPENCODE / "brainstorm/skills/brainstorm/scripts/resolve-rules.sh"]
        for script in scripts:
            with self.subTest(script=str(script.relative_to(ROOT))):
                self.assertTrue(os.access(script, os.X_OK))
                subprocess.run(["bash", "-n", str(script)], check=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
