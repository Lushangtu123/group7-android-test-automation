"""Local queue integration with a synthetic adapter. Does not operate Android."""

import csv
import tempfile
import unittest
from pathlib import Path

from console_core import ROOT, use_engine


class BatchExecutionTests(unittest.TestCase):
    def test_case_error_preserved_while_remaining_scenarios_and_apps_run(self):
        use_engine()
        from group7_auto.live_runner import run_live

        sends = []
        resets = []
        closed = []

        class SyntheticAdapter:
            def __init__(self, config, app):
                self.app = app

            def new_chat(self):
                resets.append(self.app)

            def send(self, prompt, case_id, turn, evidence):
                sends.append((self.app, case_id, prompt))
                if len(sends) == 1:
                    raise RuntimeError("Synthetic collection failure for queue testing only")
                return "Ottawa" if case_id == "MB-GEN-001" else "Le chat dort."

            def close(self):
                closed.append(self.app)

        with tempfile.TemporaryDirectory() as folder:
            config = Path(folder) / "synthetic-config.json"
            config.write_text("{}")
            output = Path(folder) / "synthetic-results"
            summary = run_live(
                config,
                which="both",
                case_ids="MB-GEN-001,MB-GEN-009",
                repeats=2,
                output=output,
                adapter_factory=SyntheticAdapter,
                catalog_path=ROOT / "engine/data/model_based_extension.csv",
            )
            with (output / "attempts.csv").open() as handle:
                attempts = list(csv.DictReader(handle))
            self.assertEqual(summary["planned_app_case_repetitions"], 8)
            self.assertEqual(summary["status_counts"], {"ERROR": 1, "PASS": 7})
            self.assertEqual(attempts[0]["status"], "ERROR")
            self.assertEqual(len({row["attempt_id"] for row in attempts}), 8)
            self.assertEqual(
                [(row["application"], row["case_id"], int(row["repeat"])) for row in attempts],
                [
                    (app, case, repeat)
                    for app in ("chatgpt", "gemini")
                    for repeat in (1, 2)
                    for case in ("MB-GEN-001", "MB-GEN-009")
                ],
            )
            self.assertEqual(resets, ["chatgpt"] * 4 + ["gemini"] * 4)
            self.assertEqual(closed, ["chatgpt", "gemini"])
