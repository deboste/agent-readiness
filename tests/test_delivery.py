"""Separate what shipped, what was observed and what actually counts."""

import json
import runpy
import tempfile
import unittest
from pathlib import Path

from test_readiness import MONOREPO, SCRIPT, fill, make_repo, run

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

    def test_branch_warning_only_yields_to_a_visible_risk_about_the_same_check(self):
        branch = {"id": "ci-branch-protection", "reason": "risk", "impact": "Merges can skip CI."}
        other = dict(branch, id="sec-agent-permissions")
        data = {
            "lang": "en",
            "criteria": [{"id": branch["id"], "status": "partial"}],
            "delivery_evidence": {"unresolved": 1},
        }
        for priorities in ([other], [other, other, branch], [dict(branch, reason="autonomy")]):
            self.assertEqual(len(delivery.lines(dict(data, priorities=priorities))), 2)
        lines = delivery.lines(dict(data, priorities=[other, branch]))
        self.assertEqual(len(lines), 1)
        self.assertIn("boundaries", lines[0])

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

    def test_one_product_with_four_parts_is_assessed_once(self):
        make_repo(self.repo, {**MONOREPO, "worker/wrangler.toml": "", "admin/index.html": "Admin"})
        config = self.root / "config.json"
        parts = [
            dict(path=path, id=path.split("/")[-1], role="PRIVATEROLE", reason="Shared checkout")
            for path in ("apps/api", "apps/web", "admin", "worker")
        ]
        config.write_text(json.dumps({"apps": [{"path": "."}], "components": parts}))
        computed = self.collect("--config", config)
        self.assertIn("apps/api", {c["path"] for c in computed["delivery_candidates"]})
        fp = self.out / "findings.json"
        data = fill(fp, lambda *_: "pass")
        self.assertEqual(data["unit_review"], [])
        self.assertEqual(len(data["apps"]), 1)
        self.assertEqual(data["findings"]["loop-single-test"]["coverage"], "representative")
        result = self.out / "results.json"
        args = ("score", "--findings", fp, "--config", config, "--out", self.out, "--no-history")
        run(*args)
        before = json.loads(result.read_text())
        note = dict(status="partial", rationale="PRIVATENOTE <b>**", evidence="worker/readme")
        data["components"][-1]["findings"] = {"loop-single-test": note, "sec-log-scrubbing": note}
        fp.write_text(json.dumps(data))
        run(*args)
        after = json.loads(result.read_text())
        for key in ("rules", "scope_id", "level", "totals", "mandate_id", "apps"):
            self.assertEqual(after[key], before[key])
        self.assertEqual(len(after["components"]), 4)
        self.assertFalse(any("level" in part for part in after["components"]))
        self.assertEqual({g["coverage"] for g in after["components"][-1]["gaps"]}, {"representative", "surface"})
        for mode in ("full", "gaps", "summary"):
            run("render", "--results", result, "--out", self.out, "--formats", "html,md,json", "--report", mode)
            for ext in ("md", "html", "json"):
                text = (self.out / ("report." + ext)).read_text()
                self.assertEqual("PRIVATENOTE" in text, mode != "summary")
                self.assertEqual("PRIVATEROLE" in text, mode != "summary")
                if ext == "md":
                    self.assertNotIn("<b>", text)
        del data["components"]
        fp.write_text(json.dumps(data))
        run(*args)
        legacy = json.loads(result.read_text())
        self.assertEqual(legacy["level"], after["level"])
        self.assertNotIn("components", legacy)

    def test_component_validation_and_correct_parent(self):
        mod = engine["components"]
        apps = ["first", "second"]
        key = "tests-unit"
        criteria = [dict(id=key, scope="app", origin="atlas", coverage="representative")]
        parent = {key: dict(apps={"first": dict(status="fail"), "second": dict(status="pass")})}
        row: dict = dict(id="jobs", path="common/jobs", app="second", role="Queue", reason="Processes orders")
        data = dict(components=[row], findings=parent)
        entry = dict(status="fail", rationale="No test", evidence="tests/")
        row["findings"] = {key: entry}
        self.assertFalse(mod.validate(data, apps, criteria))
        self.assertTrue(mod.diagnostics(data, criteria, parent)[0]["gaps"])
        row["app"] = "first"
        self.assertFalse(mod.diagnostics(data, criteria, parent)[0]["gaps"])
        for changes in (
            dict(app="other"),
            dict(path="../outside"),
            dict(reason=""),
            dict(level=1),
            dict(findings={"ci-on-push": entry}),
            dict(findings={key: dict(entry, proof="run")}),
            dict(findings={key: dict(entry, evidence=None)}),
        ):
            self.assertTrue(mod.validate(dict(data, components=[dict(row, **changes)]), apps, criteria))
        self.assertTrue(mod.validate(dict(data, components=[row, row]), apps, criteria))

    def test_task_and_attempts_are_in_method_and_criterion_only(self):
        make_repo(self.repo, {"lib.py": "pass"})
        self.collect()
        fp = self.out / "findings.json"
        fill(fp, lambda *_: "pass")
        run("score", "--findings", fp, "--out", self.out)
        result = json.loads((self.out / "results.json").read_text())
        result["delegation"]["task"] = "Check PRIVATETASK <b>"
        original = json.dumps(result)
        for kind in ("full", "gaps", "summary"):
            html = engine["render_html"](result, kind)
            data = json.loads(html.split('id="data"', 1)[1].split(">", 1)[1].split("</script>", 1)[0])
            md = engine["render_md"](result, kind)
            self.assertNotIn("delegation_lines", data)
            self.assertNotIn("PRIVATETASK", md.split("## Method")[0])
            self.assertNotIn("<b>", md)
            if kind == "summary":
                self.assertNotIn("PRIVATETASK", md + html)
                self.assertNotIn("criterion_notes", data)
            else:
                self.assertIn("PRIVATETASK", md.split("## Method")[1])
                self.assertIn(["Task", "Check PRIVATETASK <b>"], data["d"]["method"])
                self.assertIn("1 attempt", data["criterion_notes"]["loop-independent-task"])
                self.assertIn("Maintenance", data["criterion_notes"]["gov-maintenance-agents"])
                self.assertEqual("1 attempt" in md, kind == "full")
        self.assertEqual(json.dumps(result), original)
