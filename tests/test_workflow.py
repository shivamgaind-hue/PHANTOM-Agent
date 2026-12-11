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
        code, error = self.cli("--report", str(report))
        self.assertEqual(code, 2)
        self.assertIn("Report output path already exists", error["error"])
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
        with self.assertRaisesRegex(ValueError, "complete analysis window"):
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

    def test_summary_progress_report_locations_and_json_stdout(self):
        md = Path(self.tmp.name) / "summary.md"
        saved_json = Path(self.tmp.name) / "summary.json"
        proc = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(self.recording),
                               "--model-kind", "threshold", "--model", str(self.root / "threshold.json"),
                               "--report", str(md), "--json-report", str(saved_json)],
                              capture_output=True, text=True)
        result = json.loads(proc.stdout)
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(result["status"], "ok")
        self.assertIn("Input samples: 401", proc.stderr)
        self.assertIn("Valid samples analyzed: 401", proc.stderr)
        self.assertIn("Windows analyzed: 4", proc.stderr)
        self.assertIn("Empty:   2 windows", proc.stderr)
        self.assertIn("Walking: 2 windows", proc.stderr)
        self.assertIn("Confidence: unavailable", proc.stderr)
        self.assertIn(str(md.resolve()), proc.stderr)
        self.assertIn(str(saved_json.resolve()), proc.stderr)
        self.assertEqual(json.loads(saved_json.read_text()), result)
        for stage in ("Loading and validating", "Extracting signal features", "Running classification", "Generating report"):
            self.assertIn(stage, proc.stderr)

    def test_raw_sample_and_discard_counts(self):
        raw = Path(self.tmp.name) / "raw-summary.csv"
        write_csi_csv(raw, duration_s=4.)
        with raw.open("a") as stream:
            stream.write("malformed,row\n")
        proc = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(raw), "--format", "s3-raw"],
                              capture_output=True, text=True)
        self.assertEqual(json.loads(proc.stdout)["status"], "ok", proc.stderr)
        self.assertIn("Input samples: 202", proc.stderr)
        self.assertIn("Valid samples analyzed: 201", proc.stderr)
        self.assertIn("Discarded samples: 1", proc.stderr)

    def test_feature_only_summary_and_quiet_json(self):
        loud = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(self.recording),
                               "--features", "fft"], capture_output=True, text=True)
        quiet = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(self.recording), "--quiet"],
                               capture_output=True, text=True)
        self.assertEqual(json.loads(loud.stdout)["status"], "ok")
        self.assertIn("Classification: not run", loud.stderr)
        self.assertNotIn("Running classification", loud.stderr)
        self.assertEqual(json.loads(quiet.stdout)["status"], "ok")
        self.assertEqual(quiet.stderr, "")
        no_summary = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(self.recording), "--no-summary"],
                                    capture_output=True, text=True)
        self.assertEqual(json.loads(no_summary.stdout)["status"], "ok")
        self.assertNotIn("Analysis status", no_summary.stderr)

    def test_actionable_cli_errors_are_json_and_exit_two(self):
        cases = [
            (Path(self.tmp.name) / "missing.csv", [], "Input recording not found"),
            (self.recording, ["--format", "s3-raw"], "columns"),
        ]
        for path, extra, fragment in cases:
            proc = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(path), *extra],
                                  capture_output=True, text=True)
            result = json.loads(proc.stdout)
            self.assertEqual(proc.returncode, 2)
            self.assertEqual(result["status"], "error")
            self.assertIn(fragment.lower(), result["error"].lower())

        bad_config = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(self.recording),
                                     "--window", "-1"], capture_output=True, text=True)
        self.assertEqual(bad_config.returncode, 2)
        self.assertEqual(json.loads(bad_config.stdout)["status"], "error")
        bad_argument = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(self.recording),
                                       "--format", "unknown"], capture_output=True, text=True)
        self.assertEqual(bad_argument.returncode, 2)
        self.assertEqual(json.loads(bad_argument.stdout)["status"], "error")

    def test_bad_carriers_empty_timestamps_and_report_write_error(self):
        malformed = Path(self.tmp.name) / "malformed.csv"
        cases = [
            ("time_s,a0\n0,1\n1,2\n", "columns"),
            (",".join(AMPLITUDE_HEADER) + "\n" + ",".join(["0", *(["1"] * 106)]) + "\n", "carrier/value count"),
            (",".join(AMPLITUDE_HEADER) + "\n" + ",".join(["bad", *(["1"] * 107)]) + "\n", "nonnumeric"),
            (",".join(AMPLITUDE_HEADER) + "\n", "insufficient recording"),
        ]
        for content, expected in cases:
            malformed.write_text(content)
            proc = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(malformed)],
                                  capture_output=True, text=True)
            self.assertEqual(proc.returncode, 2)
            self.assertIn(expected, json.loads(proc.stdout)["error"].lower())

        invalid_time = Path(self.tmp.name) / "invalid-time.csv"
        invalid_time.write_text(",".join(AMPLITUDE_HEADER) + "\n" + ",".join(["0", *(["1"] * 107)]) + "\n" +
                               ",".join(["0", *(["1"] * 107)]) + "\n")
        result = json.loads(subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(invalid_time)],
                                           capture_output=True, text=True).stdout)
        self.assertIn("timestamp", result["error"].lower())

        proc = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(self.recording),
                               "--report", str(Path(self.tmp.name) / "absent" / "report.md")],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 2)
        self.assertEqual(json.loads(proc.stdout)["status"], "error")
        self.assertIn("Report output could not be written", json.loads(proc.stdout)["error"])

    def test_forest_confidence_is_labeled_uncalibrated(self):
        proc = subprocess.run([sys.executable, "-m", "phantom_agent.cli", str(self.recording),
                               "--model-kind", "bundle", "--model", str(self.root / "forest"), "--trust-model"],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("mean max model probability (uncalibrated)", proc.stderr)

    def test_skill_copies_match_and_cover_natural_language_workflows(self):
        root = Path(__file__).resolve().parents[1]
        skill = (root / "SKILL.md").read_text()
        self.assertEqual(skill, (root / ".agents/skills/phantom-agent/SKILL.md").read_text())
        for term in ("natural-language", "amplitude", "FFT", "--features", "--model-kind", "--format", "--report"):
            self.assertIn(term.lower(), skill.lower())
