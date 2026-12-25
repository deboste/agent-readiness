"""Separate what shipped, what was observed and what actually counts."""

import json
import runpy
import tempfile
import unittest
from pathlib import Path

from test_readiness import SCRIPT, fill, make_repo, run

engine = runpy.run_path(str(SCRIPT))
obs = engine["observations"]
delivery = engine["delivery"]


class Delivery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.out = self.root / "work"

    def collect(self, *args):
        run("collect", "--repo", self.repo, "--out", self.out, *args)
        return json.loads((self.out / "evidence.json").read_text())["computed"]

    def test_guides_deployment_targets_and_nested_manifests_are_leads(self):
        make_repo(
            self.repo,
            {
                "package.json": "{}",
                "AGENTS.md": "Deploy backend, admin, Pages and Workers independently.",
                "backend/part/nested/package.json": "{}",
                "public/index.html": "Hello",
                "admin/view.py": "pass",
                "edge/a.wrangler.jsonc": "{}",
                "edge/wrangler.toml": "",
                "design/README.md": "Deploy design prototypes here",
            },
        )
        data = self.collect()
        self.assertNotIn("diagnostics", data)
        by_path = {u["path"]: u for u in data["delivery_candidates"]}
        self.assertIn("backend/part/nested", by_path)
        self.assertEqual(len(by_path["edge"]["targets"]), 2)
        findings = json.loads((self.out / "findings.json").read_text())
        self.assertEqual({c["path"] for c in findings["unit_review"]}, {"public", "admin", "backend", "edge"})
        self.assertEqual([a["path"] for a in findings["apps"] if a["scored"]], ["."])
        self.assertTrue(delivery.check_units([{"path": "admin", "decision": "shared"}]))
        findings["unit_review"][0].update(decision="shared", reason="same release")
        (self.out / "findings.json").write_text(json.dumps(findings))
        self.collect()
        self.assertEqual(json.loads((self.out / "findings.json").read_text()), findings)

    def test_optional_triage_never_changes_findings_or_exposes_code(self):
        code = "def _obsolete():\n    pass\n" + "if ready: perform_one_operation()\n" * 501
        make_repo(self.repo, {"lib.py": code, "package.json": '{"dependencies":{"unused":"1"}}'})
        self.collect()
        fp = self.out / "findings.json"
        before = json.loads(fp.read_text())
        leads = self.collect("--diagnostics")["diagnostics"]
        after = json.loads(fp.read_text())
        self.assertEqual(before["findings"], after["findings"])
        self.assertEqual(before["snapshot"], after["snapshot"])
        self.assertEqual(
            {h[0] for h in leads["leads"]}, {"size", "branches", "duplicate", "single_reference", "unseen_imports"}
        )
        self.assertNotIn("_obsolete", json.dumps(leads))

    def test_operations_never_grant_permissions_or_escape_in_summary(self):
        make_repo(self.repo, {"lib.py": "pass"})
        self.collect()
        fp = self.out / "findings.json"
        data = fill(fp, lambda *_: "pass")
        result = self.out / "results.json"
        run("score", "--findings", fp, "--out", self.out)
        before = json.loads(result.read_text())
        receipt = dict(
            snapshot=data["snapshot"],
            mandate=obs.mandate(data),
            unit=".",
            source="PRIVATE_RECEIPT",
            revision=data["repo"]["commit"],
            kind="merge",
            result="no",
            date="2026-01-01",
        )
        data["delivery_evidence"] = [receipt, dict(receipt, kind="executed", result="yes")]
        for row in data["findings"]["gov-maintenance-agents"]["observation"]["interventions"]:
            row["date"] = "2026-01-01"
        fp.write_text(json.dumps(data))
        run("score", "--findings", fp, "--out", self.out)
        after = json.loads(result.read_text())
        self.assertEqual(after["delivery_evidence"]["period"], ["2026-01-01"] * 2)
        for key in ("rules", "scope_id", "level", "totals", "mandate_id"):
            self.assertEqual(after[key], before[key])
        self.assertNotIn("PRIVATE_RECEIPT", result.read_text())
        for mode in ("full", "summary"):
            run("render", "--results", result, "--out", self.out, "--formats", "html,md", "--report", mode)
            for ext in ("md", "html"):
                text = (self.out / ("report." + ext)).read_text()
                self.assertEqual("denial observed" in text, mode == "full")
                self.assertNotIn("PRIVATE_RECEIPT", text)
        for field in ("unit", "mandate", "snapshot", "revision", "result", "date", "kind"):
            with self.subTest(field=field):
                self.assertTrue(delivery.validate([dict(receipt, **{field: "bad"})], data, ["."]))

    def test_noncompensable_boundaries_and_incomplete_samples(self):
        make_repo(self.repo, {"lib.py": "pass"})
        self.collect()
        fp = self.out / "findings.json"
        data = fill(fp, lambda cid, *_: "fail" if cid == "ci-branch-protection" else "pass")
        run("score", "--findings", fp, "--out", self.out)
        result = json.loads((self.out / "results.json").read_text())
        self.assertEqual(result["level"]["achieved"], 5)
        self.assertIn("branch protection", " ".join(delivery.lines(result)))
        changes = data["findings"]["ci-on-push"]["observation"]["changes"]
        for row in changes[4:]:
            row["result"] = "unknown"
        result["integration_sample"] = obs.sample(changes)
        line = engine["digest"](result)["gap_line"]
        self.assertIn("4 of 20", line)
        self.assertIn("Unverified: 16", line)
        self.assertNotIn("20/20", line)
        agg = engine["aggregate"]({}, {"apps": {"a": {"status": "pass"}}}, ["a", "b"], {"pass": 2})
        self.assertEqual((agg["points"], agg["unverified"], agg["denominator"]), (1, 1, 2))

    def test_task_change_keeps_only_technical_facts_with_matching_methods(self):
        row = dict(id="tests-unit", counted=True, scope="app", pillar="tests", proof="run", status="pass")
        old = dict(rules="stable", repo={"remote": "example.org/team/product"}, mandate_id="previous", criteria=[row])
        current = dict(old, mandate_id="new", criteria=[dict(row, status="fail")])
        diff = engine["describe_difference"]
        result = diff(old, current)
        self.assertEqual(result["state"], "incomparable")
        self.assertEqual(result["technical"], [{"id": "tests-unit", "before": "pass", "after": "fail"}])
        for change in (
            dict(repo={}),
            dict(apps=[{"path": "other"}]),
            dict(rules="new"),
            dict(criteria=[dict(row, proof="ci")]),
        ):
            self.assertFalse(diff(old, dict(current, **change)).get("technical"))
        record = {"kind": "release", "result": "yes", "unit": "a"}
        data = dict(lang="en", apps=[{"path": "a"}, {"path": "b"}], delivery_evidence={"records": [record]})
        self.assertIn("partial coverage", delivery.operation_summary(data))
