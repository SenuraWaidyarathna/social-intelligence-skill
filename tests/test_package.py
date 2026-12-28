import hashlib
import io
import json
from pathlib import Path
import re
import sys
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build

class PackageTests(unittest.TestCase):
    def setUp(self):
        self.main = (build.SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.outputs = build.artifacts()

    def test_frontmatter(self):
        meta = self.main.split("---", 2)[1]
        self.assertIn("name: social-intelligence", meta)
        self.assertRegex(meta, r"(?m)^description: .{30,}$")
        self.assertLess(len(meta.split("description: ", 1)[1].strip()), 1024)
        self.assertEqual(set(re.findall(r"^(\w+):", meta, re.M)), {"name", "description"})
        self.assertLess(len(self.main.splitlines()), 500)

    def test_reference_links(self):
        links = re.findall(r"\]\((references/[^)]+)\)", self.main)
        self.assertEqual(set(links), {f"references/{name}.md" for name in build.REFERENCE_NAMES})
        for link in links:
            self.assertTrue((build.SKILL / link).is_file())

    def test_zip_exact_contents(self):
        with zipfile.ZipFile(io.BytesIO(self.outputs["social-intelligence.zip"])) as archive:
            expected = {"social-intelligence/" + p.relative_to(build.SKILL).as_posix(): p.read_bytes() for p in build.source_files()}
            expected["social-intelligence/LICENSE"] = (ROOT / "LICENSE").read_bytes()
            self.assertEqual(set(archive.namelist()), set(expected))
            self.assertIsNone(archive.testzip())
            for name, data in expected.items():
                self.assertEqual(archive.read(name), data)
                self.assertFalse(Path(name).is_absolute())
                self.assertNotIn("..", Path(name).parts)

    def test_deterministic(self):
        self.assertEqual(self.outputs, build.artifacts())

    def test_portable_contains_all_references(self):
        text = self.outputs["social-intelligence-portable.md"].decode()
        for name in build.REFERENCE_NAMES:
            self.assertIn((build.SKILL / "references" / f"{name}.md").read_text(encoding="utf-8").strip(), text)
        self.assertIn(self.main.split("---", 2)[2].strip(), text)
        self.assertIn("MIT License", text)

    def test_checksum_integrity(self):
        for line in self.outputs["SHA256SUMS"].decode().splitlines():
            digest, name = line.split("  ", 1)
            self.assertEqual(digest, hashlib.sha256(self.outputs[name]).hexdigest())

    def test_artifacts_current(self):
        for name, data in self.outputs.items():
            self.assertEqual((build.DIST / name).read_bytes(), data)

    def test_no_private_brand_or_executable_skill(self):
        for path in build.source_files():
            self.assertTrue(path.suffix in {".md", ".yaml"} or path.name == "LICENSE")
            content = path.read_text(encoding="utf-8")
            self.assertNotRegex(content, r"(?i)orayen|sk-[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{20,}")
        self.assertIn("allow_implicit_invocation: false", (build.SKILL / "agents/openai.yaml").read_text())

    def test_eval_manifest(self):
        cases = json.loads((ROOT / "tests" / "cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 24)
        self.assertEqual(len(cases), len({case["id"] for case in cases}))
        for case in cases:
            self.assertTrue(case["prompt"] and case["criteria"])
            self.assertIsInstance(case["critical"], bool)

if __name__ == "__main__":
    unittest.main()
