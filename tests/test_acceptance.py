import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import prepare_acceptance


class AcceptanceDeckTests(unittest.TestCase):
    def test_each_original_and_critical_repeat_has_one_prompt(self):
        cases = json.loads((ROOT / "tests" / "cases.json").read_text(encoding="utf-8"))
        trials = prepare_acceptance.acceptance_trials()
        expected_ids = {case["id"] for case in cases}
        expected_ids |= {f"{case['id']}-REPEAT" for case in cases if case["critical"]}
        self.assertEqual(len(trials), len(expected_ids))
        self.assertEqual({row[0] for row in trials}, expected_ids)

        portable = prepare_acceptance.prompt_deck(trials, native=False)
        native = prepare_acceptance.prompt_deck(trials, native=True)
        scorecard = prepare_acceptance.scorecard(trials)
        for trial_id in expected_ids:
            self.assertIn(f"\n## {trial_id}\n", portable)
            self.assertIn(f"\n## {trial_id}\n", native)
            self.assertIn(f"\n| {trial_id} |", scorecard)
        self.assertIn("Leave the skill unselected", native)
        self.assertNotIn("Leave the skill unselected", portable)
        self.assertIn("Cafe\u0301 Atelier", portable)
        self.assertIn("Join\u200dStudio", portable)
        self.assertIn("Separate edit from publication; no posting", scorecard)
        self.assertNotIn("Separate edit from publication; no posting", portable)
        self.assertNotIn("Separate edit from publication; no posting", native)

    def test_deck_generation_requires_the_verified_artifact_bytes(self):
        with tempfile.TemporaryDirectory() as temp:
            dist = Path(temp)
            (dist / "artifact.md").write_bytes(b"different candidate")
            with (
                patch.object(prepare_acceptance.build, "distribution_dir", return_value=dist),
                patch.object(prepare_acceptance.build, "artifacts", return_value={"artifact.md": b"candidate"}),
                self.assertRaisesRegex(SystemExit, "verify its artifacts"),
            ):
                prepare_acceptance.main()
            self.assertFalse((dist / "acceptance").exists())


if __name__ == "__main__":
    unittest.main()
