import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ObsidianInstallTest(unittest.TestCase):
    def test_portable_installer_copies_skills_and_supporting_files(self):
        skill_names = ("defuddle", "obsidian-cli", "obsidian-markdown")
        with tempfile.TemporaryDirectory(dir=ROOT) as target:
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts/install-skills.py"),
                    "--host", "portable",
                    "--target", target,
                    "--only", ",".join(skill_names),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)

            installed = Path(target) / ".agents" / "skills"
            self.assertEqual({path.name for path in installed.iterdir()}, set(skill_names))
            for name in skill_names:
                files = ["SKILL.md", "LICENSE"]
                if name == "obsidian-markdown":
                    files += [
                        "references/CALLOUTS.md",
                        "references/EMBEDS.md",
                        "references/PROPERTIES.md",
                    ]
                for filename in files:
                    with self.subTest(skill=name, file=filename):
                        actual = (installed / name / filename).read_bytes()
                        expected = (ROOT / "skills" / name / filename).read_bytes()
                        self.assertEqual(actual, expected)
