"""Behavioral tests use disposable records; they do not assert an app is secure."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = REPO_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))
import security_model as model  # noqa: E402


class SecurityToolingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="master-project-guard-")
        self.root = Path(self.temp.name).resolve()
        self.project = self.root / "project"
        self.project.mkdir()

    def tearDown(self) -> None:
        self.temp.cleanup()

    def run_script(self, name: str, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run([sys.executable, str(SCRIPTS / name), *args], text=True, capture_output=True, check=False)

    def initialize(self, apply: bool = True, project: Path | None = None) -> subprocess.CompletedProcess[str]:
        arguments = ["--project-root", str(project or self.project), "--project-name", "Deneme Uygulaması", "--profile", "web-api"]
        if apply:
            arguments.append("--apply")
        return self.run_script("init_project_security.py", *arguments)

    def load_controls(self) -> dict:
        return json.loads((self.project / ".security/controls.json").read_text(encoding="utf-8"))

    def save_controls(self, controls: dict) -> None:
        (self.project / ".security/controls.json").write_text(json.dumps(controls, ensure_ascii=False), encoding="utf-8")

    def gate(self) -> tuple[subprocess.CompletedProcess[str], dict]:
        result = self.run_script("validate_security_gate.py", "--project-root", str(self.project), "--json")
        return result, json.loads(result.stdout)

    def pass_fixture(self) -> dict:
        controls = self.load_controls()
        for control in controls["controls"]:
            control.update({
                "status": "PASS",
                "rationale": "Yalnızca test fikstürü: sentetik kayıt biçimi doğrulandı.",
                "checked_at": "2026-01-01T12:00:00Z",
                "reviewer": "Fikstür Denetleyicisi",
                "evidence": [{"reference": "fixtures/synthetic-verification.txt", "observation": "Bu kayıt gerçek uygulama güvenlik kanıtı değildir."}],
                "tests": [{"name": "Sentetik biçim doğrulama", "result": "PASS", "evidence": "fixtures/synthetic-verification.txt"}],
            })
        return controls

    def test_default_is_dry_run_without_writes(self) -> None:
        result = self.initialize(apply=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.project / ".security").exists())
        self.assertEqual(list(self.project.iterdir()), [])

    def test_init_creates_all_ids_as_not_reviewed(self) -> None:
        result = self.initialize()
        self.assertEqual(result.returncode, 0, result.stderr)
        controls = self.load_controls()["controls"]
        self.assertEqual([item["id"] for item in controls], list(model.CONTROL_IDS))
        self.assertEqual({item["status"] for item in controls}, {"NOT_REVIEWED"})
        self.assertFalse((self.project / ".security/.INIT_INCOMPLETE").exists())
        result, report = self.gate()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(report["gate"], "BLOCKED")
        self.assertEqual(len(report["blockers"]), 27)

    def test_repeated_init_never_overwrites(self) -> None:
        self.assertEqual(self.initialize().returncode, 0)
        control_file = self.project / ".security/controls.json"
        control_file.write_text("USER CONTENT", encoding="utf-8")
        result = self.initialize()
        self.assertEqual(result.returncode, 2)
        self.assertEqual(control_file.read_text(encoding="utf-8"), "USER CONTENT")

    def test_missing_and_duplicate_ids_are_invalid(self) -> None:
        self.initialize()
        original = self.load_controls()
        for change in ("missing", "duplicate", "invalid"):
            controls = deepcopy(original)
            if change == "missing":
                controls["controls"].pop()
            elif change == "duplicate":
                controls["controls"][-1]["id"] = "SEC-01"
            else:
                controls["controls"][-1]["id"] = "SEC-99"
            self.save_controls(controls)
            result, report = self.gate()
            self.assertEqual(result.returncode, 2, change)
            self.assertEqual(report["gate"], "INVALID")

    def test_complete_synthetic_pass_fixture_and_scope_notice(self) -> None:
        self.initialize()
        self.save_controls(self.pass_fixture())
        result, report = self.gate()
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertEqual(report["counts"]["PASS"], 27)
        self.assertEqual(report["scope"], "record_completeness_only")
        self.assertIn("doğrulamaz", report["notice"])

    def test_pass_requires_evidence_and_successful_test(self) -> None:
        self.initialize()
        for field, value in (("evidence", []), ("tests", []), ("reviewer", "TODO"), ("checked_at", "2099-01-01T00:00:00Z"), ("rationale", "TODO")):
            controls = self.pass_fixture()
            controls["controls"][0][field] = value
            self.save_controls(controls)
            result, _ = self.gate()
            self.assertEqual(result.returncode, 2, field)
        controls = self.pass_fixture()
        controls["controls"][0]["tests"][0]["result"] = "FAIL"
        self.save_controls(controls)
        self.assertEqual(self.gate()[0].returncode, 2)

    def test_not_applicable_requires_reason_and_evidence(self) -> None:
        self.initialize()
        controls = self.pass_fixture()
        record = controls["controls"][0]
        record.update({"status": "NOT_APPLICABLE", "tests": [], "rationale": "Bu sentetik statik kapsamda hesap veya oturum özelliği yoktur."})
        self.save_controls(controls)
        self.assertEqual(self.gate()[0].returncode, 0)
        record["evidence"] = []
        self.save_controls(controls)
        self.assertEqual(self.gate()[0].returncode, 2)

    def test_failed_or_blocked_record_blocks_release(self) -> None:
        self.initialize()
        for status in ("FAIL", "BLOCKED"):
            controls = self.pass_fixture()
            controls["controls"][0].update({"status": status, "rationale": "Doğrulama senaryosundaki sorun henüz giderilmedi."})
            self.save_controls(controls)
            result, report = self.gate()
            self.assertEqual(result.returncode, 1)
            self.assertEqual(report["blockers"], [f"SEC-01: {status}"])

    def test_not_applicable_cannot_hide_failed_test(self) -> None:
        self.initialize()
        controls = self.pass_fixture()
        record = controls["controls"][0]
        record["status"] = "NOT_APPLICABLE"
        record["tests"][0]["result"] = "FAIL"
        self.save_controls(controls)
        self.assertEqual(self.gate()[0].returncode, 2)

    def test_symlink_security_directory_and_root_are_rejected(self) -> None:
        destination = self.root / "outside"
        destination.mkdir()
        link = self.project / ".security"
        try:
            link.symlink_to(destination, target_is_directory=True)
        except OSError:
            self.skipTest("Bu ortamda sembolik bağlantı oluşturulamıyor.")
        self.assertEqual(self.initialize().returncode, 2)
        self.assertEqual(list(destination.iterdir()), [])
        self.assertEqual(self.gate()[0].returncode, 2)
        root_link = self.root / "project-link"
        root_link.symlink_to(self.project, target_is_directory=True)
        self.assertEqual(self.initialize(project=root_link).returncode, 2)

    def test_symlink_record_and_incomplete_marker_are_rejected(self) -> None:
        self.initialize()
        marker = self.project / ".security/.INIT_INCOMPLETE"
        marker.write_text("interrupted", encoding="utf-8")
        self.assertEqual(self.gate()[0].returncode, 2)
        marker.unlink()
        record = self.project / ".security/controls.json"
        external = self.root / "external.json"
        external.write_text(record.read_text(encoding="utf-8"), encoding="utf-8")
        record.unlink()
        try:
            record.symlink_to(external)
        except OSError:
            self.skipTest("Bu ortamda sembolik bağlantı oluşturulamıyor.")
        self.assertEqual(self.gate()[0].returncode, 2)

    def test_parent_traversal_and_duplicate_json_keys_are_rejected(self) -> None:
        result = self.initialize(project=self.project / ".." / "project")
        self.assertEqual(result.returncode, 2)
        self.initialize()
        record = self.project / ".security/controls.json"
        record.write_text('{"schema_version":1,"schema_version":1,"controls":[]}', encoding="utf-8")
        result, report = self.gate()
        self.assertEqual(result.returncode, 2)
        self.assertIn("Yinelenen", report["errors"][0])

    def test_profile_does_not_auto_pass_or_mark_not_applicable(self) -> None:
        for profile in model.PROFILES:
            target = self.root / profile
            target.mkdir()
            result = self.run_script("init_project_security.py", "--project-root", str(target), "--project-name", "Profil Fikstürü", "--profile", profile, "--apply")
            self.assertEqual(result.returncode, 0, result.stderr)
            records = json.loads((target / ".security/controls.json").read_text(encoding="utf-8"))["controls"]
            self.assertEqual({record["status"] for record in records}, {"NOT_REVIEWED"})


if __name__ == "__main__":
    unittest.main()
