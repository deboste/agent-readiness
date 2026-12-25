"""Decision tests for the task-specific Atlas rubric, using only synthetic observations."""

import json
import runpy
import tempfile
import unittest
from pathlib import Path

from test_readiness import SCRIPT, fill, make_repo, run

rules = runpy.run_path(str(SCRIPT.with_name("observations.py")))
ACCESS = "env-task-access"
SECURITY = "sec-agent-permissions"
TASK = "loop-independent-task"
MAINTENANCE = "gov-maintenance-agents"


class TaskEvidence(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.repo = self.root / "repo"
        self.out = self.root / "audit"
        self.fp = self.out / "findings.json"
        self.result = self.out / "results.json"
        self.repo.mkdir()
        make_repo(self.repo, {"lib.py": "def total(): return 0"})
        run("collect", "--repo", self.repo, "--out", self.out)
        self.data = fill(self.fp, lambda *_: "pass")
        self.f = self.data["findings"]
        self.assertEqual(self.data["schema"], "agent-readiness/findings@5")

    def score(self, *options, rc=0):
        self.fp.write_text(json.dumps(self.data))
        proc = run("score", "--findings", self.fp, "--out", self.out, *options, check=False)
        self.assertEqual(proc.returncode, rc, proc.stderr)
        return json.loads(self.result.read_text())

    def test_mission_and_repository_bindings(self):
        self.assertEqual(self.score()["level"]["achieved"], 5)
        self.data["assessor"]["agent"] = "independent auditor"
        self.assertEqual(self.score()["level"]["achieved"], 5)
        self.data["execution"]["profile"] = "different VM"
        self.assertNotEqual(run("validate", "--findings", self.write(), check=False).returncode, 0)
        res = self.score("--lenient")
        self.assertEqual(res["level"]["achieved"], 2)
        self.assertEqual(res["level"]["possible"], 5)
        self.assertEqual(res["delegation"]["delivery"], "unknown")

    def write(self):
        self.fp.write_text(json.dumps(self.data))
        return self.fp

    def test_control_and_denial_require_same_executor(self):
        for bad in (
            dict(subject="restricted child"),
            dict(reason="outage"),
            dict(allowed="failed"),
            dict(positive_source="fixture"),
            dict(date="not a date"),
            dict(tool=""),
        ):
            item = self.f[SECURITY]
            self.assertTrue(
                rules["validate"](SECURITY, dict(item, observation=dict(item["observation"], **bad)), self.data)
            )
        del self.f[ACCESS]["observation"]["operations"]["test"]
        res = self.score("--lenient")
        self.assertEqual(res["delegation"]["access"], "unknown")
        self.assertEqual(res["delegation"]["boundary"], "pass")
        self.assertEqual(res["level"]["achieved"], 2)

    def test_unrestricted_delivery_does_not_establish_guarded_work(self):
        self.data = fill(self.fp, lambda cid, *_: "fail" if cid == SECURITY else "pass")
        self.data["findings"][SECURITY]["basis"] = "confirmed_unrestricted"
        result = self.score()
        self.assertEqual(result["level"]["possible"], 2)
        self.assertEqual(result["delegation"]["delivery"], "pass")

    def test_planned_review_is_compatible_with_delivery(self):
        item = self.f[TASK]
        claim = item["observation"]
        for intervention in ("planned", "automated", "none", "technical", "takeover", "unknown"):
            claim["attempts"][0]["intervention"] = intervention
            self.assertEqual(
                bool(rules["validate"](TASK, item, self.data)), intervention in ("technical", "takeover", "unknown")
            )
        claim["attempts"][0]["intervention"] = "automated"
        for bad in (
            dict(total=2),
            dict(before="passed"),
            dict(controls_intact=False),
            dict(after="skipped"),
            dict(attempts=[]),
            dict(representative=False),
            dict(accepted=False),
        ):
            self.assertTrue(rules["validate"](TASK, dict(item, observation=dict(claim, **bad)), self.data))
        claim["total"] = 2
        claim["attempts"].insert(0, dict(stage="started", blocker="unknown", intervention="none", source="abandoned"))
        self.assertTrue(rules["validate"](TASK, item, self.data))
        item["status"] = "unknown"
        result = self.score()
        self.assertEqual(result["delegation"]["attempts"], 2)
        self.assertEqual(result["level"]["achieved"], 3)

    def test_delivery_block_and_access_handoff_need_their_own_evidence(self):
        item = self.f[TASK]
        item["status"] = "fail"
        claim = item["observation"]
        claim["reproduced"] = True
        for reason in ("permissions", "decision", "unknown", "none", "repository", "harness"):
            claim["attempts"][0].update(stage="started", blocker=reason)
            self.assertEqual(bool(rules["validate"](TASK, item, self.data)), reason not in ("repository", "harness"))
        item = self.f[ACCESS]
        item["status"] = "partial"
        self.assertTrue(rules["validate"](ACCESS, item, self.data))
        item["observation"]["operations"]["test"]["handoff"] = True
        self.assertIsNone(rules["validate"](ACCESS, item, self.data))

    def test_verified_work_counts_regardless_of_trigger(self):
        item = self.f[MAINTENANCE]
        changes = item["observation"]["interventions"]
        for trigger in ("request", "event", "schedule"):
            for change in changes:
                change["trigger"] = trigger
            self.assertIsNone(rules["validate"](MAINTENANCE, item, self.data))
        for change in changes:
            change["kind"] = "dependencies"
        self.assertTrue(rules["validate"](MAINTENANCE, item, self.data))
        changes.clear()
        self.assertTrue(rules["validate"](MAINTENANCE, item, self.data))

    def test_files_only_and_new_evidence(self):
        self.data = fill(self.fp, lambda cid, *_: "unknown" if cid in (TASK, ACCESS, SECURITY) else "pass")
        self.data["execution"] = {}
        result = self.score()
        self.assertEqual(result["level"]["achieved"], 2)
        self.assertEqual(result["level"]["possible"], 5)
        self.data = fill(self.fp, lambda *_: "pass")
        result = self.score("--previous", self.result, "--fail-on-regression", rc=4)
        self.assertNotIn("previous", result)
        self.assertEqual(result["comparison"]["criteria"][TASK], "new_evidence")

    def test_v3_baseline_is_preserved(self):
        path = self.root / "legacy"
        run("collect", "--repo", self.repo, "--out", path, "--rubric", "atlas-v3")
        old = path / "findings.json"
        data = fill(old, lambda *_: "pass")
        self.assertEqual(len(data["findings"]), 70)
        run("score", "--findings", old, "--out", path)
        base = path / "results.json"
        self.assertEqual(json.loads(base.read_text())["level"]["achieved"], 5)
        self.assertIn("rubric", self.score("--previous", base, rc=4)["comparison"]["reasons"])
        data["rubric"] = "atlas-v4"
        old.write_text(json.dumps(data))
        self.assertNotEqual(run("validate", "--findings", old, check=False).returncode, 0)

    def test_receipts_and_mandate_stay_private(self):
        self.data["execution"]["task"] = "SECRET_TASK</script>"
        for cid in (ACCESS, SECURITY, TASK):
            o = self.f[cid]["observation"]
            o["mandate"] = rules["mandate"](self.data)
            o["source"] = "SECRET_RECEIPT"
        result = self.score()
        self.assertNotIn("SECRET_RECEIPT", json.dumps(result))
        for kind in ("summary", "share"):
            target = self.root / kind
            args = (
                ["--include", "level", "--formats", "html,md,json,svg"]
                if kind == "share"
                else ["--formats", "html,md,json"]
            )
            run("render", "--results", self.result, "--out", target, "--report", kind, *args)
            for file in target.iterdir():
                self.assertNotIn("SECRET_", file.read_text())
