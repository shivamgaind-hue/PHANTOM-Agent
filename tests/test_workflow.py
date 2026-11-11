import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from phantom_agent import analyze, render_report
from phantom_agent.api import AMPLITUDE_HEADER
from phantom_agent.demo import run_demo
from phantom_agent.synthetic import write_csi_csv


class WorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.root = Path(cls.tmp.name) / "first"
        cls.demo = run_demo(cls.root)
        cls.recording = cls.root / "synthetic_eval.csv"

    def cli(self, *args):
        proc = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(self.recording), *args],
                              capture_output=True, text=True)
        return proc.returncode, json.loads(proc.stdout)

    def test_synthetic_fit_classification_evaluation_and_reproduction(self):
        second = Path(self.tmp.name) / "second"
        self.assertEqual(self.demo, run_demo(second))
        for kind in ("threshold", "bundle"):
            self.assertEqual(self.demo["confusion_matrices"][kind], [[2, 0], [0, 2]])
            self.assertEqual((self.root / f"{kind}-result.json").read_bytes(), (second / f"{kind}-result.json").read_bytes())

    def test_cli_json_and_report(self):
        report = Path(self.tmp.name) / "report.md"
        code, result = self.cli("--features", "combined", "--report", str(report))
        self.assertEqual(code, 0)
        self.assertEqual(result["status"], "ok")
        self.assertEqual(len(result["windows"][0]["features"]), 22)
        self.assertIsNone(result["evaluation"])
        self.assertEqual(report.read_text(), render_report(result))
        self.assertEqual(self.cli("--report", str(report))[0], 2)
        code, classified = self.cli("--model-kind", "threshold", "--model", str(self.root / "threshold.json"),
                                    "--ground-truth", str(self.root / "ground_truth.csv"))
        self.assertEqual(code, 0)
        self.assertEqual(classified["evaluation"]["confusion_matrix"], [[2, 0], [0, 2]])

    def test_unsupported_missing_and_untrusted_model(self):
        for args, message in [
            (["--task", "furniture"], "Unsupported task"),
            (["--model-kind", "threshold", "--model", str(self.root / "absent")], "Model path does not exist"),
            (["--model-kind", "bundle", "--model", str(self.root / "forest")], "trusted local model"),
            (["--features", "fft", "--model-kind", "bundle", "--model", str(self.root / "forest"), "--trust-model"], "schema"),
        ]:
            code, result = self.cli(*args)
            self.assertEqual(code, 2)
            self.assertIn(message, result["error"])

    def test_raw_input_and_gaps(self):
        raw = Path(self.tmp.name) / "raw.csv"
        write_csi_csv(raw, duration_s=4.)
        self.assertEqual(len(analyze(raw, input_format="s3-raw")["windows"]), 2)
        short = Path(self.tmp.name) / "gap.csv"
        with short.open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(AMPLITUDE_HEADER)
            writer.writerows([[t, *([1.] * 107)] for t in (0, .04, 3, 3.04)])
        with self.assertRaisesRegex(ValueError, "No complete window"):
            analyze(short)

    def test_dimensions_missing_values_and_nonfinite(self):
        path = Path(self.tmp.name) / "invalid.csv"
        for row in ([0, 1], [0, "", *([1] * 106)], [0, "nan", *([1] * 106)]):
            with path.open("w", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(AMPLITUDE_HEADER)
                writer.writerow(row)
            with self.assertRaises(ValueError):
                analyze(path)

    def test_misaligned_truth(self):
        truth = Path(self.tmp.name) / "bad-label.csv"
        truth.write_text("start_s,label\n0.001,empty\n")
        with self.assertRaisesRegex(ValueError, "match all"):
            analyze(self.recording, model=self.root / "threshold.json", model_kind="threshold", ground_truth=truth)
