"""Catalog expansion checks. No real Android actions."""

import csv
import hashlib
import tempfile
import unittest
from pathlib import Path

import console_core


class CatalogSelectionTests(unittest.TestCase):
    def test_available_definitions_include_19_original_and_four_generated(self):
        definitions = console_core.case_definitions()
        self.assertEqual(len(definitions), 23)
        self.assertEqual(len({row["case_id"] for row in definitions}), 23)
        self.assertEqual(sum(row["suite"] == "original" for row in definitions), 19)
        self.assertEqual(sum(row["suite"] == "generated" for row in definitions), 4)

    def test_mixed_plan_accepts_original_cases_without_changing_the_selection(self):
        ids = ["TC-MEM-01", "MB-GEN-009", "TC-FA-01"]
        plan = console_core.validate_plan({"profile": "full", "cases": ids})
        self.assertEqual(plan["cases"], ids)

    def test_frozen_execution_catalog_preserves_prompts_oracles_and_requested_order(self):
        paths = [
            console_core.ROOT / "engine/data/test_cases.csv",
            console_core.ROOT / "engine/data/model_based_extension.csv",
        ]
        originals = {}
        before = {}
        for path in paths:
            before[path] = hashlib.sha256(path.read_bytes()).hexdigest()
            with path.open(newline="", encoding="utf-8-sig") as handle:
                originals.update({r["case_id"]: r for r in csv.DictReader(handle)})
        ids = ["TC-MEM-01", "MB-GEN-009", "TC-FA-01"]
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "execution_catalog.csv"
            proof = console_core.write_execution_catalog(console_core.ROOT / "engine", target, ids)
            with target.open(newline="", encoding="utf-8") as handle:
                selected = list(csv.DictReader(handle))
            self.assertEqual([row["case_id"] for row in selected], ids)
            self.assertEqual(selected, [originals[key] for key in ids])
            self.assertEqual(proof["sha256"], hashlib.sha256(target.read_bytes()).hexdigest())
            with self.assertRaises(FileExistsError):
                console_core.write_execution_catalog(console_core.ROOT / "engine", target, ids)
            self.assertEqual(proof["selected_case_ids"], ids)
        for path in paths:
            self.assertEqual(before[path], hashlib.sha256(path.read_bytes()).hexdigest())

    def test_original_and_generated_cases_run_together_with_the_existing_runner(self):
        console_core.use_engine()
        from group7_auto.live_runner import run_live

        class SyntheticAdapter:
            def __init__(self, config, app):
                pass

            def new_chat(self):
                pass

            def send(self, prompt, case_id, turn, evidence):
                return "Ottawa"

            def close(self):
                pass

        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "execution_catalog.csv"
            ids = ["TC-FA-01", "MB-GEN-001"]
            console_core.write_execution_catalog(console_core.ROOT / "engine", target, ids)
            config = Path(folder) / "synthetic.json"
            config.write_text("{}")
            result = run_live(
                config,
                which="both",
                case_ids=",".join(ids),
                repeats=3,
                output=Path(folder) / "synthetic-output",
                adapter_factory=SyntheticAdapter,
                catalog_path=target,
            )
            self.assertEqual(result["planned_app_case_repetitions"], 12)
            self.assertEqual(result["selected_records"], 12)
            self.assertEqual(result["status_counts"], {"PASS": 12})
