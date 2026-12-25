"""End-to-end tests for scripts/readiness.py. Run: python3 -m unittest discover -s tests -v"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "atlas-agent-readiness" / "scripts" / "readiness.py"

MONOREPO = {
    "package.json": '{"name":"acme","private":true,"workspaces":["apps/*","packages/*"],"packageManager":"pnpm@10.0.0","scripts":{"lint":"eslint .","test":"turbo test"}}',
    "pnpm-workspace.yaml": "packages:\n  - apps/*\n  - packages/*\nminimumReleaseAge: 4320\n",
    "pnpm-lock.yaml": "lockfileVersion: '9.0'\n",
    "turbo.json": "{}",
    "mise.toml": '[tools]\nnode = "22"\npython = "3.13"\n',
    ".gitignore": "node_modules\n.env\ndist\n",
    "README.md": "# Acme\n\nInstall: `pnpm install`. Test: `pnpm test`.\n",
    "AGENTS.md": "# Agents\n\nRun `pnpm test` before you stop.\nNever edit `packages/ui/generated`.\nUse `pnpm --filter web dev` to start the web app.\n",
    "CLAUDE.md": "@AGENTS.md\n",
    ".github/workflows/ci.yml": "on: [push, pull_request]\npermissions: {}\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683\n      - run: pnpm install --frozen-lockfile\n      - run: pnpm test\n      - run: gitleaks detect\n",
    ".github/CODEOWNERS": "* @acme/core\n/apps/api/ @acme/api\n",
    ".github/pull_request_template.md": "## Ticket\n## Summary\n## Verification\n",
    "lefthook.yml": "pre-commit:\n  commands:\n    lint:\n      run: pnpm lint\n",
    "apps/web/package.json": '{"name":"web","scripts":{"dev":"next dev","test":"vitest"},"dependencies":{"next":"15","react":"19","posthog-js":"1"},"devDependencies":{"vitest":"3","eslint":"9","@playwright/test":"1"}}',
    "apps/web/tsconfig.json": '{"compilerOptions":{"strict": true}}',
    "apps/web/eslint.config.js": "export default [];\n",
    "apps/web/src/page.test.tsx": "test('x', () => {});\n",
    "apps/web/src/page.tsx": "// TODO: remove\nexport default function Page() { return null }\n",
    "apps/api/pyproject.toml": '[project]\nname = "api"\ndependencies = ["fastapi", "sqlalchemy", "structlog"]\n\n[tool.ruff]\nline-length = 100\n',
    "apps/api/uv.lock": "version = 1\n",
    "apps/api/Dockerfile": "FROM python:3.13\nHEALTHCHECK CMD curl -f http://localhost/healthz\n",
    "apps/api/app/main.py": "import structlog\nlog = structlog.get_logger()\n\ndef healthz():\n    return 'ok'  # /healthz\n",
    "apps/api/tests/test_main.py": "def test_ok():\n    assert True\n",
    "apps/api/migrations/001_init.sql": "create table t (id int);\n",
    "packages/ui/package.json": '{"name":"ui","version":"1.0.0"}',
    "packages/ui/src/button.tsx": "export const Button = () => null\n",
    "examples/demo/package.json": '{"name":"demo"}',
}


def run(*args, check=True):
    r = subprocess.run([sys.executable, str(SCRIPT)] + [str(a) for a in args], capture_output=True, text=True)
    if check and r.returncode != 0:
        raise AssertionError("exit %d\n%s\n%s" % (r.returncode, r.stdout, r.stderr))
    return r


def make_repo(tmp, files, git=True):
    for rel, content in files.items():
        p = Path(tmp) / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
    if git:
        env = ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp, check=True)
        subprocess.run(["git", "add", "-A"], cwd=tmp, check=True)
        subprocess.run(["git"] + env + ["commit", "-q", "-m", "init\n\nCo-Authored-By: Claude <noreply@anthropic.com>"], cwd=tmp, check=True)


class PrivateOutput(unittest.TestCase):
    def test_default_reports_stay_out_of_git(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            make_repo(repo, {"README.md": "test", ".agent-readiness.json": '{"access":["forge","exec"]}'})
            out = repo / ".agent-readiness"
            run("collect", "--repo", repo, "--out", out / "work")
            findings = out / "work/findings.json"
            self.assertEqual(fill(findings, lambda *_: "unknown")["access"], ["files"])
            run("score", "--findings", findings, "--out", out)
            run("render", "--results", out / "results.json", "--out", out, "--formats", "md,html,json")
            self.assertTrue((out / "report.html").is_file())
            subprocess.run(["git", "add", "."], cwd=repo, check=True)
            self.assertEqual(subprocess.check_output(["git", "status", "--porcelain"], cwd=repo), b"")

    def test_unverifiable_ignore_or_index_refuses_default_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            make_repo(repo, {"README.md": "test"})
            out = repo / ".agent-readiness"
            out.mkdir()
            ignore = out / ".gitignore"
            for pattern, env in [(" *\n", {}), ("*\n", {"PATH": ""}),
                                 ("*\n", {"GIT_DIR": str(repo / "missing")})]:
                with self.subTest(pattern=pattern, env=env):
                    ignore.write_text(pattern, encoding="utf-8")
                    r = subprocess.run([sys.executable, str(SCRIPT), "collect", "--repo", tmp,
                                        "--out", str(out / "work")], capture_output=True,
                                       env=dict(os.environ, **env))
                    self.assertEqual(r.returncode, 2, r.stderr)
                    self.assertFalse((out / "work").exists())
                    self.assertEqual(ignore.read_text(encoding="utf-8"), pattern)

    def test_unsafe_output_refused_before_collection(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            out = repo / ".agent-readiness"
            make_repo(repo, {".agent-readiness/work/findings.json": "tracked"})
            self.assertNotEqual(run("collect", "--repo", repo, "--out", out / "work", check=False).returncode, 0)
            self.assertFalse((out / "work/evidence.json").exists())
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            out = repo / ".agent-readiness"
            make_repo(repo, {"README.md": "test"})
            out.symlink_to(repo, target_is_directory=True)
            self.assertNotEqual(run("collect", "--repo", repo, "--out", out / "work", check=False).returncode, 0)
            self.assertFalse((repo / "work").exists())


def set_status(finding, unit, status):
    unit["status"] = status
    if "basis_options" in finding:
        unit["basis"] = next(k for k, v in finding["basis_options"].items() if v == status)
        if status in ("partial", "fail"):
            finding.update(fix="Correct the fixture.", verify="Run the fixture and expect exit 0.")
            if unit["basis"] == "configuration_only":
                finding.update(fix="", gate="file.txt", verify="Check the file.txt job before integration.")


def observations_for_fixture(data):
    import runpy

    snapshot = runpy.run_path(str(SCRIPT.with_name("observations.py")))["snapshot"]
    data["controller"] = "fixture"
    if not data["repo"].get("git", True):
        # Give successive non-checkout fixtures distinct synthetic revisions.
        data["repo"]["commit"] = ("b" if data["repo"].get("commit") == "a" * 40 else "a") * 40
    data["repo"]["default_branch"] = "main"
    data["snapshot"] = snapshot(data["repo"], data["apps"])
    changes = [
        dict(
            revision=f"{i:040x}",
            tested_revision=f"{i:040x}",
            reason="recent change",
            source="test log",
            result="success",
            phase="before_integration",
            all_required_passed=True,
            run_id=str(i),
            completed_at="2026-01-02T10:00:00Z",
            integrated_at="2026-01-02T10:05:00Z",
        )
        for i in range(1, 21)
    ]
    for cid, details in {
        "ci-on-push": dict(changes=changes),
        "sec-secret-scanning": dict(
            ordinary_path=True,
            clean="accepted",
            index="detected",
            outgoing="detected",
            ref_unchanged=True,
            server="blocked",
        ),
        "sec-agent-permissions": dict(enforced=True, tested="denied"),
        "tasks-issue-templates": dict(available=True, fields_checked=True, branch="main"),
        "tasks-pr-template": dict(available=True, fields_checked=True, branch="main", automatic=True),
    }.items():
        f = data["findings"].get(cid)
        if f is not None:
            if f.get("basis") == "verified_sample_below_half":
                for change in changes:
                    change["result"] = "absent"
            f["observation"] = (
                dict(snapshot=data["snapshot"], source="fixture", subject="fixture", **details)
                if f.get("status") == "pass" or f.get("basis") == "verified_sample_below_half"
                else None
            )

    if data.get("rubric") in ("atlas-v4", "atlas-v5", "atlas-v6"):
        plan = data["execution"] = dict(
            profile="developer",
            environment="isolated clone",
            task="Fix order totals",
            operations=["edit", "test"],
            acceptance="order total regression passes",
            reserved="merge",
            stop="verified diff",
        )
        mandate = runpy.run_path(str(SCRIPT.with_name("observations.py")))["mandate"](data)
        examples: dict[str, dict] = {
            "env-task-access": dict(
                operations={k: dict(source=k, result="success", handoff=False) for k in plan["operations"]}
            ),
            "sec-agent-permissions": dict(
                enforced=True,
                tested="denied",
                positive_source="allowed write",
                allowed="success",
                reason="policy",
                tool="editor",
                operation="write",
                boundary="generated files",
            ),
            "loop-independent-task": dict(
                total=1,
                attempts=[dict(source="example", stage="delivered", blocker="none", intervention="planned")],
                representative=True,
                accepted=True,
                checks_passed=True,
                controls_intact=True,
                test="order total regression",
                before="failed",
                after="passed",
            ),
            "gov-maintenance-agents": dict(
                interventions=[
                    dict(
                        source=str(n),
                        verified=True,
                        check="tests",
                        trigger="request",
                        kind="other",
                        cause=c,
                        date="2026-01-01",
                        profile=plan["profile"],
                        handoff=False,
                    )
                    for n, c in enumerate(["drift", "docs", "docs"])
                ]
            ),
        }
        for cid, details in examples.items():
            row = data["findings"].get(cid)
            if row:
                row["observation"] = None
            if row and row["status"] in ("pass", "partial", "fail"):
                row["observation"] = dict(
                    snapshot=data["snapshot"],
                    subject=data["controller"],
                    mandate=mandate,
                    source="fixture",
                    date="2026-01-03",
                )
                if cid == "env-task-access":
                    if row["status"] == "fail":
                        details["operations"]["test"]["result"] = "denied"
                    if row["status"] == "partial":
                        details["operations"]["test"]["handoff"] = True
                if cid == "loop-independent-task":
                    if row["status"] == "fail":
                        details = {
                            "total": 1,
                            "reproduced": True,
                            "attempts": [
                                dict(source="fixture", stage="started", blocker="repository", intervention="none")
                            ],
                        }
                    elif row["status"] == "partial":
                        details["attempts"][0]["intervention"] = "technical"
                if row["status"] == "pass" or cid in ("loop-independent-task", "env-task-access"):
                    row["observation"].update(details)
        apps = [a["path"] for a in data["apps"] if a.get("scored", True)]
        if data["rubric"] == "atlas-v6" and len(apps) > 1:
            for cid in ("env-task-access", "loop-independent-task", "obs-reproduce-failure"):
                row = data["findings"].get(cid)
                if row and row["status"] == "pass":
                    if not row.get("observation"):
                        row["observation"] = dict(
                            snapshot=data["snapshot"], subject=data["controller"], source="fixture"
                        )
                    row["observation"]["app_sources"] = {app: f"test for {app}" for app in apps}


def fill(findings_path, decide):
    data = json.loads(Path(findings_path).read_text(encoding="utf-8"))
    for cid, f in data["findings"].items():
        targets = list(f["apps"].items()) if "apps" in f else [(None, f)]
        for app, entry in targets:
            status = decide(cid, app, f)
            set_status(f, entry, status)
            entry["rationale"] = "test rationale for %s" % cid
            entry["evidence"] = "" if status in ("na", "unknown") else "file.txt:1"
    observations_for_fixture(data)
    Path(findings_path).write_text(json.dumps(data), encoding="utf-8")
    return data


DECORATION = "—–→←↳▲▼✱·•⛔⚠✅❌🟡➖❔"
CATALOGUE = [
    c
    for f in ("atlas.json",)
    for c in json.loads((ROOT / "skills" / "atlas-agent-readiness" / "criteria" / f).read_text(encoding="utf-8"))[
        "criteria"
    ]
]


def embedded(html, pattern):
    match = re.search(pattern, html, re.S)
    if match is None:
        raise AssertionError(f"Missing HTML section: {pattern}")
    return match[1]


class Monorepo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fixture = tempfile.TemporaryDirectory()
        cls.addClassCleanup(fixture.cleanup)
        cls.repo = Path(fixture.name) / "acme"
        cls.repo.mkdir()
        cls.out = Path(fixture.name) / "out"
        make_repo(cls.repo, MONOREPO)
        cls.collect = run("collect", "--repo", cls.repo, "--out", cls.out)
        cls.evidence = json.loads((cls.out / "evidence.json").read_text(encoding="utf-8"))
        cls.template = json.loads((cls.out / "findings.json").read_text(encoding="utf-8"))

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_apps_discovered(self):
        apps = {a["path"]: a for a in self.evidence["apps"]}
        self.assertEqual(set(apps), {"apps/web", "apps/api", "packages/ui"})
        self.assertTrue(apps["apps/web"]["scored"])
        self.assertFalse(apps["packages/ui"]["scored"])
        self.assertIn("Next.js", apps["apps/web"]["frameworks"])
        self.assertIn("FastAPI", apps["apps/api"]["frameworks"])
        self.assertIn("database", apps["apps/api"]["hints"])
        self.assertTrue(self.evidence["monorepo"])

    def test_signals(self):
        s = self.evidence["signals"]
        for name in ("tool_versions", "lockfile", "ci", "hooks", "codeowners", "pr_template", "agent_instructions",
                     "monorepo_tool", "min_release_age", "secret_scan", "typecheck_strict", "health",
                     "structured_logging", "analytics", "db_migrations", "ci_hardening", "linter"):
            self.assertGreater(s[name]["count"], 0, name)
        for name in ("issue_templates", "adr", "sast", "devcontainer", "release"):
            self.assertEqual(s[name]["count"], 0, name)
        self.assertEqual(s["lockfile"]["by_app"].get("apps/api"), 1)
        self.assertEqual(s["analytics"]["by_app"].get("apps/web"), 1)

    def test_computed(self):
        c = self.evidence["computed"]
        self.assertEqual(c["git_agent_commits"]["agent_marked_commits_90d"], 1)
        self.assertEqual(c["todo_count"]["total"], 1)
        claude = [i for i in c["instruction_files"] if i["path"] == "CLAUDE.md"][0]
        self.assertTrue(claude["imports_only"])
        self.assertEqual(self.evidence["repo"]["branch"], "main")

    def test_template_shape(self):
        f = self.template["findings"]
        self.assertEqual(len(f), 80)
        self.assertEqual(set(f["quality-linter"]["apps"]), {"apps/web", "apps/api"})
        self.assertIn("status", f["ci-on-push"])
        self.assertNotIn("apps", f["ci-on-push"])

    def test_app_evidence_and_release_decisions_are_not_interchangeable(self):
        fp = Path(self.tmp.name) / "cases.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        data = fill(fp, lambda cid, app, f: "pass")
        checks = data["findings"]
        for cid, basis in (
            ("x-obs-runbooks", "operations_without_recovery"),
            ("sec-sbom-provenance", "release_evidence_unreadable"),
            ("x-ctx-architecture-doc", "missing_or_stale_map"),
        ):
            checks[cid]["basis"] = basis
        checks["tests-integration-e2e"]["apps"]["apps/api"]["basis"] = "unit_checks_only"
        checks["x-quality-perf-guards"]["apps"]["apps/web"]["basis"] = "benchmark_without_comparison"
        fp.write_text(json.dumps(data))
        bad = run("validate", "--findings", fp, check=False)
        self.assertNotEqual(bad.returncode, 0)
        for key in (
            "x-obs-runbooks",
            "sec-sbom-provenance",
            "x-ctx-architecture-doc",
            "tests-integration-e2e[apps/api]",
            "x-quality-perf-guards[apps/web]",
        ):
            self.assertIn(key + ": basis", bad.stdout)

    def test_scoped_override_still_collects_app_cases(self):
        repo = Path(self.tmp.name) / "override"
        out = Path(self.tmp.name) / "out-override"
        cid = "x-quality-perf-guards"
        config = {"overrides": {cid: {"status": "na", "reason": "No sensitive paths"}}}
        make_repo(repo, {**MONOREPO, ".agent-readiness.json": json.dumps(config)}, git=False)
        run("collect", "--repo", repo, "--out", out)
        fp = out / "findings.json"
        entry = json.loads(fp.read_text())["findings"][cid]
        self.assertEqual(set(entry["apps"]), {"apps/api", "apps/web"})
        for app in entry["apps"].values():
            self.assertEqual(app["status"], "na")
            self.assertIsNone(app["basis"])
        data = fill(fp, lambda key, app, f: "na" if key == cid else "pass")
        run("score", "--findings", fp, "--out", out, "--no-history")
        result = json.loads((out / "results.json").read_text())
        self.assertTrue(next(r for r in result["criteria"] if r["id"] == cid)["overridden"])
        data["findings"][cid]["status"] = "na"
        fp.write_text(json.dumps(data))
        self.assertNotEqual(run("validate", "--findings", fp, check=False).returncode, 0)

    def test_gate_investigation_names_the_observed_check(self):
        fp = Path(self.tmp.name) / "cases.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        data = fill(fp, lambda cid, app, f: "partial" if cid == "ci-on-push" else "pass")
        gate = data["findings"]["ci-on-push"]
        gate.update(gate="test-api", evidence="ci.yml:9 test-api", verify="Check all green builds.", fix="")
        fp.write_text(json.dumps(data))
        self.assertIn("gate", run("validate", "--findings", fp, check=False).stdout)
        gate.update(verify="Confirm test-api ran on the reviewed API revision.")
        fp.write_text(json.dumps(data))
        run("score", "--findings", fp, "--out", fp.parent, "--no-history")
        result = fp.parent / "results.json"
        run("render", "--results", result, "--out", fp.parent, "--formats", "md")
        report = (fp.parent / "report.md").read_text()
        self.assertIn(gate["verify"], report)
        self.assertIn("16", report)
        gate.update(fix="Replace the workflow.")
        fp.write_text(json.dumps(data))
        self.assertNotEqual(run("validate", "--findings", fp, check=False).returncode, 0)
        gate.update(fix="", evidence="ci.yml:9 build-web")
        fp.write_text(json.dumps(data))
        self.assertNotEqual(run("validate", "--findings", fp, check=False).returncode, 0)

    def test_decision_conflicts_are_not_scored(self):
        fp = Path(self.tmp.name) / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        data = fill(fp, lambda cid, app, f: "pass")
        checks = data["findings"]
        target = checks["loop-single-test"]
        api = target["apps"]["apps/api"]
        api["basis"] = "selectable_but_undocumented"
        target["basis_options"] = {"selectable_but_undocumented": "pass"}
        checks["env-tool-versions"]["apps"]["apps/web"]["basis"] = "unbounded_required_tool"
        checks["sec-agent-permissions"].update(basis="policy_unreadable", status="fail")
        checks["sec-secret-scanning"].update(basis="neither_verified_remote_unreadable", status="fail")
        checks["ci-on-push"]["basis"] = "configuration_only"
        checks["env-deps-locked"]["apps"]["apps/api"]["basis"] = "floating_install"
        checks["ci-branch-protection"]["basis"] = "policy_unreadable"
        checks["ctx-agent-instructions"]["basis"] = None
        fp.write_text(json.dumps(data))
        bad = run("validate", "--findings", fp, check=False)
        self.assertNotEqual(bad.returncode, 0)
        for key in (
            "loop-single-test[apps/api]",
            "env-tool-versions[apps/web]",
            "sec-agent-permissions",
            "sec-secret-scanning",
            "ci-on-push",
            "env-deps-locked",
            "ci-branch-protection",
            "ctx-agent-instructions",
        ):
            self.assertIn(key, bad.stdout)
        args = ("score", "--findings", fp, "--out", fp.parent, "--no-history")
        self.assertNotEqual(run(*args, check=False).returncode, 0)
        run(*args, "--lenient")
        result = json.loads((fp.parent / "results.json").read_text())
        rows = {r["id"]: r for r in result["criteria"]}
        self.assertEqual(rows["loop-single-test"]["apps"]["apps/api"]["status"], "unknown")
        self.assertEqual(rows["loop-single-test"]["apps"]["apps/web"]["status"], "pass")
        self.assertEqual(rows["sec-agent-permissions"]["status"], "unknown")
        self.assertNotIn("sec-agent-permissions", {a["id"] for a in result["actions"]})

    def test_configuration_alone_needs_investigation_even_with_forge_access(self):
        fp = Path(self.tmp.name) / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        data = fill(fp, lambda cid, app, f: "partial" if cid == "ci-on-push" else "pass")
        data["access"] = ["files", "forge"]
        gate = data["findings"]["ci-on-push"]
        gate.update(basis="configuration_only", verify="   ", investigate=False)
        fp.write_text(json.dumps(data))
        self.assertIn("verify", run("validate", "--findings", fp, check=False).stdout)
        gate["verify"] = "Count pre-merge file.txt job results in the last 20 changes."
        fp.write_text(json.dumps(data))
        run("score", "--findings", fp, "--out", fp.parent, "--no-history")
        result = json.loads((fp.parent / "results.json").read_text())
        self.assertEqual(result["actions"][0]["work"], "investigate")
        run("briefs", "--results", fp.parent / "results.json", "--out", fp.parent, "--select", "all")
        (ticket,) = json.loads((fp.parent / "tickets.json").read_text())
        self.assertIn(gate["verify"], ticket["body"])
        self.assertEqual(gate["fix"], "")
        self.assertNotIn("auto", result["strategies"])

    def test_collection_keeps_observations_before_status_assignment(self):
        work = Path(self.tmp.name) / "draft"
        args = ("collect", "--repo", self.repo, "--out", work)
        run(*args)
        draft = work / "findings.json"
        data = json.loads(draft.read_text())
        app = data["findings"]["loop-single-test"]["apps"]["apps/api"]
        app["basis"] = "selectable_but_undocumented"
        draft.write_text(json.dumps(data))
        run(*args)
        self.assertEqual(json.loads(draft.read_text()), data)
        fresh = work / "findings.template.json"
        observed = json.loads(fresh.read_text())
        observed["findings"]["ci-on-push"]["evidence"] = "workflow.yml:12"
        fresh.write_text(json.dumps(observed))
        self.assertNotEqual(run(*args, check=False).returncode, 0)
        self.assertEqual(json.loads(fresh.read_text()), observed)
        self.assertEqual(json.loads(draft.read_text()), data)

    def test_read_only_request_precedes_a_human_decision(self):
        self.score_atlas(lambda cid, app, f: "partial" if cid == "ci-branch-protection" else "pass")
        work = Path(self.tmp.name) / "atlas"
        fp = work / "findings.json"
        data = json.loads(fp.read_text())
        item = data["findings"]["ci-branch-protection"]
        item.update(investigate=True, verify="List the enforced reviews on the default branch.")
        fp.write_text(json.dumps(data))
        run("score", "--findings", fp, "--out", work, "--no-history")
        result = work / "results.json"
        (action,) = json.loads(result.read_text())["actions"]
        self.assertEqual((action["work"], action["mode"]), ("investigate", "human"))
        run("briefs", "--results", result, "--out", work, "--select", "all", "--modes", "investigate")
        (ticket,) = json.loads((work / "tickets.json").read_text())
        self.assertIn(item["verify"], ticket["body"])
        self.assertNotIn(item["fix"], ticket["body"])

    def test_unfilled_template_is_invalid(self):
        r = run("validate", "--findings", self.out / "findings.json", "--repo", self.repo, check=False)
        self.assertEqual(r.returncode, 1)
        self.assertIn("status is None", r.stdout)

    def score_atlas(self, decide):
        work = Path(self.tmp.name) / "atlas"
        work.mkdir(exist_ok=True)
        fp = work / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        fill(fp, decide)
        run("score", "--findings", fp, "--out", work, "--no-history")
        return json.loads((work / "results.json").read_text())

    def test_strategies_use_explicit_judgments_without_awarding_points(self):
        statuses = {"loop-single-test": "partial", "quality-linter": "fail", "sec-secret-scanning": "fail"}
        r = self.score_atlas(lambda cid, app, f: statuses.get(cid, "pass"))
        self.assertEqual(r["priorities"], [])
        work = Path(self.tmp.name) / "atlas"
        fp = work / "findings.json"
        data = json.loads(fp.read_text())
        data["findings"]["quality-linter"].update(mode="auto", fix="Enable the API rules; keep the web rules", priority="autonomy",
                                                  impact="API releases skip validation", unlocks=["loop-single-test"])
        fp.write_text(json.dumps(data))
        run("score", "--findings", fp, "--out", work, "--no-history", "--simulate", "loop-single-test")
        result = json.loads((work / "results.json").read_text())
        self.assertEqual(result["level"], r["level"])
        self.assertEqual(result["level"]["achieved"], 1)
        self.assertEqual(result["priorities"][0]["impact"], "API releases skip validation")
        paths = result["strategies"]
        self.assertEqual(paths["auto"]["ids"], ["quality-linter"])
        self.assertEqual(paths["auto"]["level"], 1)
        self.assertEqual(paths["structural"]["ids"], ["quality-linter"])
        self.assertEqual(paths["direct"]["level"], 2)  # Secret scanning still blocks level 3.
        self.assertEqual(paths["custom"]["level"], 2)
        run("render", "--results", work / "results.json", "--out", work, "--formats", "html,md")
        html = (work / "report.html").read_text(encoding="utf-8")
        report = json.loads(embedded(html, r'<script id="data" type="application/json">(.*?)</script>'))
        choices = report["d"]["choices"]
        self.assertEqual(len(choices), len(paths))
        for choice, strategy in zip(choices, paths.values()):
            self.assertEqual(len(choice["items"]), len(strategy["ids"]))
            self.assertEqual(len(choice["changes"]), len(strategy["rates"]))
        hint = data["findings"]["quality-linter"]["fix"]
        self.assertIn([hint], [choice["items"] for choice in choices])
        self.assertIn(hint, (work / "report.md").read_text(encoding="utf-8"))
        self.assertEqual(result["checks"]["loop-task-runner"], "files")
        self.assertNotEqual(run("score", "--findings", fp, "--out", work, "--simulate", "tests-unit", check=False).returncode, 0)
        for app in data["findings"]["loop-single-test"]["apps"].values():
            set_status(data["findings"]["loop-single-test"], app, "pass")
        fp.write_text(json.dumps(data))
        run("score", "--findings", fp, "--out", work, "--no-history")
        self.assertEqual(json.loads((work / "results.json").read_text())["level"]["achieved"], paths["custom"]["level"])

    def test_findings_cannot_grant_permissions_or_remove_required_guidance(self):
        ids = {"ci-branch-protection", "ctx-agent-instructions"}
        self.score_atlas(lambda cid, app, f: "fail" if cid in ids else "pass")
        work = Path(self.tmp.name) / "atlas"
        fp = work / "findings.json"
        data = json.loads(fp.read_text())
        for cid in ids:
            data["findings"][cid].update(mode="auto", fix="Enable " + cid)
        fp.write_text(json.dumps(data))
        run("score", "--findings", fp, "--out", work, "--no-history")
        result = work / "results.json"
        r = json.loads(result.read_text())
        self.assertNotIn("auto", r["strategies"])
        self.assertEqual({a["id"]: a["work"] for a in r["actions"]},
                         {"ci-branch-protection": "human", "ctx-agent-instructions": "guided"})
        for a in r["actions"]:
            a["mode"] = "auto"
        result.write_text(json.dumps(r))
        run("briefs", "--results", result, "--select", "all", "--modes", "auto", "--out", work)
        self.assertEqual(json.loads((work / "tickets.json").read_text()), [])

    def test_missing_prerequisite_yields_only_a_partial_plan(self):
        statuses = {"tests-unit": "unknown", "loop-task-runner": "fail"}
        r = self.score_atlas(lambda cid, app, f: statuses.get(cid, "pass"))
        self.assertFalse(r["path"][0]["reachable"])
        self.assertNotIn("direct", r["strategies"])
        self.assertEqual(r["strategies"]["partial"]["state"], "unknown")
        self.assertEqual(r["strategies"]["partial"]["ids"], ["loop-task-runner"])

    def test_projection_preserves_missing_app_evidence(self):
        def status(cid, app, f):
            if cid == "loop-single-test":
                return "fail" if app == "apps/api" else "unknown"
            return "pass"

        self.score_atlas(status)
        work = Path(self.tmp.name) / "atlas"
        run("score", "--findings", work / "findings.json", "--out", work, "--no-history",
            "--unknown", "fail", "--simulate", "loop-single-test")
        r = json.loads((work / "results.json").read_text())
        self.assertEqual(r["strategies"]["custom"]["level"], 1)
        self.assertEqual(r["levels"][1]["pending"], ["loop-single-test"])

    def test_shared_exports_are_opt_in_and_have_no_free_text(self):
        r = self.score_atlas(lambda cid, app, f: "partial" if cid == "loop-single-test" else "pass")
        work = Path(self.tmp.name) / "atlas"
        marker = "PRIVATE-31"
        for obj, key in [(r["repo"], "name"), (r["level"], "name"), (r["actions"][0], "hint"),
                         (r["criteria"][0], "title"), (r["checks"], "tests-unit"), (r["totals"], "unknown")]:
            obj[key] = marker
        result = work / "results.json"
        result.write_text(json.dumps(r))
        dest = work / "external"
        args = ("render", "--results", result, "--out", dest, "--report", "share", "--formats", "md,json,html")
        for invalid in ([], ["--include", "repo"], ["--include", "checks"], ["--include", "coverage"]):
            self.assertNotEqual(run(*args, *invalid, check=False).returncode, 0)
        run(*args, "--include", "level")
        self.assertEqual(set(json.loads((dest / "report.json").read_text())), {"level"})
        for fmt in ("md", "json", "html"):
            text = (dest / ("report." + fmt)).read_text()
            self.assertNotIn(marker, text)
            self.assertNotIn("loop-single-test", text)
            self.assertNotIn("<script", text)
        self.assertNotEqual(run(*args, "--include", "level", check=False).returncode, 0)

    def test_share_badge_uses_only_the_assessed_level(self):
        import xml.etree.ElementTree as ET

        r = self.score_atlas(lambda cid, app, f: "pass")
        work = Path(self.tmp.name) / "atlas"
        dest = work / "share"
        result = work / "results.json"
        args = ("render", "--results", result, "--formats", "svg")
        for extra in ([], ["--report", "share", "--include", "checks"]):
            self.assertNotEqual(run(*args, "--out", dest, *extra, check=False).returncode, 0)
            self.assertFalse(dest.exists())
        r["repo"]["name"] = r["level"]["name"] = r["generated"] = "PRIVATE-31<script/>"
        for lang, state, n, provisional, label in (
            ("en", "met", 5, False, "Level 5/5"),
            ("fr", "met", 2, True, "Niveau 2/5 (provisoire)"),
            ("en", "unknown", 0, True, "Level unknown"),
            ("fr", "blocked", 0, False, "Niveau 0/5"),
            ("fr", "unknown", 0, False, "Niveau indéterminé"),
            ("en", "below", 1, True, "Level 1/5 (provisional)"),
        ):
            r["level"].update(achieved=n, state=state, provisional=provisional)
            result.write_text(json.dumps(r))
            out = dest / state / lang
            run(*args, "--out", out, "--report", "share", "--include", "level", "--lang", lang)
            self.assertEqual(list(out.iterdir()), [out / "badge.svg"])
            svg = (out / "badge.svg").read_text(encoding="utf-8")
            root = ET.fromstring(svg)
            self.assertEqual(root.findtext("{*}title"), "Atlas Agent Readiness: " + label)
            self.assertNotRegex(svg, r"\bv\d+")
            self.assertEqual(root.get("aria-label"), "Atlas Agent Readiness: " + label)
            self.assertIn(label, list(root.itertext()))
            for private in ("PRIVATE-31", "<script", "href=", "loop-single-test"):
                self.assertNotIn(private, svg)

    def test_badge_version_is_independent_of_the_companion_report(self):
        result = self.score_atlas(lambda cid, app, f: "pass")
        work = Path(self.tmp.name) / "atlas"
        for rubric in ("atlas-v3", "atlas-v4"):
            result["rubric"] = rubric
            source = work / "results.json"
            source.write_text(json.dumps(result))
            dest = work / rubric
            run(
                "render",
                "--results",
                source,
                "--out",
                dest,
                "--report",
                "share",
                "--include",
                "level",
                "--lang",
                "en",
                "--formats",
                "md,html,svg",
            )
            prefix = "v4 · " if rubric == "atlas-v4" else ""
            for ext in ("md", "html"):
                self.assertIn(prefix + "Level 5/5", (dest / ("report." + ext)).read_text())
        self.assertEqual((work / "atlas-v3/badge.svg").read_bytes(), (work / "atlas-v4/badge.svg").read_bytes())

    def test_shared_html_selects_only_requested_aggregates(self):
        self.score_atlas(lambda cid, app, f: "pass")
        work = Path(self.tmp.name) / "atlas"
        for lang, labels in (("en", ("Level 5/5", "Passed", "Setup")),
                             ("fr", ("Niveau 5/5", "Validés", "Installation"))):
            for i, group in enumerate(("level", "coverage", "checks")):
                dest = work / (group + lang)
                run("render", "--results", work / "results.json", "--out", dest, "--report", "share",
                    "--lang", lang, "--include", group, "--formats", "html")
                html = (dest / "report.html").read_text(encoding="utf-8")
                self.assertNotIn("<script", html)
                self.assertIn('href="data:image/png;base64,', html)
                for j, label in enumerate(labels):
                    self.assertEqual(label in html.split("<main>")[-1], i == j, (lang, group, label))

    def test_summary_does_not_embed_hidden_findings_or_actions(self):
        r = self.score_atlas(lambda cid, app, f: "fail" if cid == "x-loop-agent-hooks" else "pass")
        self.assertFalse(r["priorities"])
        work = Path(self.tmp.name) / "atlas"
        r["criteria"][0]["evidence"] = "hidden-evidence-31"
        r["actions"][0]["hint"] = "hidden-action-31"
        (work / "results.json").write_text(json.dumps(r))
        run("render", "--results", work / "results.json", "--out", work, "--report", "summary", "--formats", "md,html,json")
        for fmt in ("md", "html", "json"):
            text = (work / ("report." + fmt)).read_text()
            self.assertFalse(any(marker in text for marker in ("hidden-evidence-31", "hidden-action-31")), fmt)

    def test_only_required_is_a_blocker_even_if_the_level_has_other_gaps(self):
        statuses = {"loop-single-test": "partial", "ctx-agent-instructions": "fail", "sec-gitignore": "partial", "x-tests-isolation": "fail"}
        r = self.score_atlas(lambda cid, app, f: statuses.get(cid, "pass"))
        self.assertEqual(r["path"][0]["rate"], 0.8)
        self.assertEqual([a["id"] for a in r["actions"] if a["blocks_next_level"]], ["loop-single-test"])
        work = Path(self.tmp.name) / "atlas"
        result = work / "results.json"
        # Recompute blocking roles even if all gaps were marked as blockers.
        for a in r["actions"]:
            a["blocks_next_level"] = True
        result.write_text(json.dumps(r))
        explanation = run("explain", "--results", result).stdout.split("What blocks level 2")[1]
        self.assertIn("`loop-single-test`", explanation.split("## ")[0])
        self.assertNotIn("`ctx-agent-instructions`", explanation.split("## ")[0])
        run("portfolio", result, "--out", work)
        self.assertEqual(json.loads((work / "portfolio.json").read_text())["rows"][0]["blockers"], ["loop-single-test"])

    def test_shortest_plan_and_project_priorities_are_distinct(self):
        # 22/30. One full two-point change beats two quick one-point changes.
        statuses = {
            "x-tests-isolation": "partial",
            "sec-gitignore": "partial",
            "quality-linter": "partial",
            "quality-formatter": "partial",
            "loop-ci-local-parity": "partial",
            "ctx-agent-instructions": "partial",
            "env-devcontainer": "fail",
            "sec-secret-scanning": "fail",
        }
        r = self.score_atlas(lambda cid, app, f: statuses.get(cid, "pass"))
        self.assertEqual(r["path"][0]["minimal_set"], ["env-devcontainer"])
        self.assertFalse(r["priorities"])  # No project impact supplied: do not infer urgency.
        a = {x["id"]: x for x in r["actions"]}
        self.assertEqual(a["env-devcontainer"]["role"], "threshold")
        self.assertFalse(any(x["blocks_next_level"] for x in r["actions"]))
        self.assertNotEqual(a["sec-secret-scanning"]["mode"], "auto")
        work = Path(self.tmp.name) / "atlas"
        result = work / "results.json"
        self.assertIn("One way to reach the threshold", run("explain", "--results", result).stdout)
        run("briefs", "--results", result, "--out", work, "--select", "all")
        item = next(x for x in json.loads((work / "tickets.json").read_text()) if x["id"] == "sec-secret-scanning")
        self.assertFalse(any(label.startswith("effort:") for label in item["labels"]))
        self.assertNotIn("Effort", item["body"])

    def test_briefs_and_tickets_keep_evidence_out_of_instructions(self):
        work = Path(self.tmp.name) / "atlas"
        self.score_atlas(lambda cid, app, f: "partial" if cid == "loop-single-test" else "pass")
        fp = work / "findings.json"
        data = json.loads(fp.read_text())
        item = data["findings"]["loop-single-test"]
        item["apps"]["apps/api"]["evidence"] = "test.py:2\r\n```\n## Fake heading\n[link](https://example.org)"
        item.update(fix="Review tests\n## Fake heading", impact="Impact\n## Fake heading")
        fp.write_text(json.dumps(data))
        for lang in ("en", "fr"):
            run("score", "--findings", fp, "--out", work, "--lang", lang)
            run("briefs", "--results", work / "results.json", "--out", work, "--select", "all")
            ticket, = json.loads((work / "tickets.json").read_text())
            body = (work / "briefs" / "01-loop-single-test.md").read_text()
            self.assertEqual(ticket["body"], body)
            self.assertIn("test.py:2", body)
            self.assertNotIn("\n## Fake heading", body)
            self.assertNotIn("\n```", body)
            self.assertNotIn("\n[link]", body)
            self.assertLess(body.index("`exec`"), body.index("test.py:2"))
            self.assertIn("MCP", body)

    def test_briefs_only_warn_about_selected_edits_in_the_same_group(self):
        statuses = {"loop-single-test": "partial", "ctx-agent-instructions": "fail"}
        self.score_atlas(lambda cid, app, f: statuses.get(cid, "pass"))
        work = Path(self.tmp.name) / "atlas"
        for selection, expected in (("next", 1), ("all", 2)):
            run("briefs", "--results", work / "results.json", "--out", work, "--select", selection)
            tickets = json.loads((work / "tickets.json").read_text())
            self.assertEqual(len(tickets), expected)
            for ticket in tickets:
                self.assertEqual("same files" in ticket["body"], expected > 1)

    def test_investigation_before_correction_and_human_handoff(self):
        statuses = {"ci-on-push": "partial", "ci-branch-protection": "fail", "gov-risk-based-review": "unknown"}
        r = self.score_atlas(lambda cid, app, f: statuses.get(cid, "pass"))
        work = Path(self.tmp.name) / "atlas"
        result = work / "results.json"
        a = {x["id"]: x for x in r["actions"]}
        self.assertEqual(a["ci-on-push"]["work"], "investigate")
        self.assertEqual(a["ci-branch-protection"]["work"], "human")
        self.assertNotIn("gov-risk-based-review", a)
        self.assertNotIn("How to get there", run("explain", "gov-risk-based-review", "--results", result).stdout)
        run("briefs", "--results", result, "--out", work, "--select", "all")
        for ticket in json.loads((work / "tickets.json").read_text()):
            self.assertNotIn("Work on a branch", ticket["body"])
            self.assertNotIn("Run the repository", ticket["body"])

    def test_examples_are_localized_and_investigation_is_not_an_edit(self):
        work = Path(self.tmp.name) / "teaching"
        work.mkdir()
        fp = work / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        d = fill(fp, lambda cid, app, f: "partial" if cid == "loop-single-test" and app == "apps/api" else "pass")
        item = d["findings"]["loop-single-test"]
        item.update(investigate=True, effort="M", priority="autonomy", fix="Propose a new test runner")
        item["apps"]["apps/api"]["rationale"] = "Check selection in the API guide"
        fp.write_text(json.dumps(d))
        run("score", "--findings", fp, "--out", work, "--lang", "fr")
        result = work / "results.json"
        a = json.loads(result.read_text())["actions"][0]
        self.assertEqual(a["work"], "investigate")
        self.assertNotIn("estimated", a)
        run("briefs", "--results", result, "--out", work, "--modes", "investigate")
        ticket, = json.loads((work / "tickets.json").read_text())
        text = run("explain", "loop-single-test", "--results", result).stdout
        card = json.loads((SCRIPT.parents[1] / "criteria/guide.json").read_text(encoding="utf-8"))["loop-single-test"]
        for content in (text, ticket["body"]):
            self.assertIn(card["fr"]["pass"], content)
            self.assertIn(card["fr"]["verify"], content)
            self.assertIn(item["apps"]["apps/api"]["rationale"], content)
            self.assertNotIn(item["fix"], content)
        self.assertIn(card["fr"]["fail"], text)
        run("render", "--results", result, "--lang", "en", "--formats", "html", "--out", work)
        html = (work / "report.html").read_text(encoding="utf-8")
        self.assertIn(json.dumps(card["en"]["verify"], ensure_ascii=False), html)
        self.assertNotIn(json.dumps(card["fr"]["verify"], ensure_ascii=False), html)

    def test_shared_prerequisites_define_each_step_even_with_every_other_check_passing(self):
        for key, floor, minimum in (
            ("loop-pre-commit-hooks", 1, 1),
            ("sec-secret-scanning", 2, 1),
            ("ci-on-push", 2, 2),
            ("sec-agent-permissions", 2, 2),
            ("env-task-access", 2, 2),
            ("loop-independent-task", 3, 2),
            ("loop-full-check-under-10min", 3, 1),
            ("obs-reproduce-failure", 3, 2),
            ("x-ctx-instructions-validated", 4, 1),
            ("gov-maintenance-agents", 4, 2),
        ):
            with self.subTest(key=key):
                for status in ("fail", "partial", "unknown", "na"):
                    result = self.score_atlas(lambda cid, app, f: status if cid == key else "pass")
                    expected = 5 if minimum == 1 and status == "partial" else floor
                    self.assertEqual(result["level"]["achieved"], expected)
                    self.assertEqual({a["level"] for a in result["apps"] if a["scored"]}, {expected})
                    if status in ("unknown", "na"):
                        self.assertEqual(result["path"][0]["pending"], [key])
                    elif expected != 5:
                        self.assertEqual(result["path"][0]["required"], [key])

    def test_production_access_only_blocks_on_confirmed_failure(self):
        key = "env-isolated-from-prod"
        for state in ("fail", "partial", "unknown", "na"):
            result = self.score_atlas(lambda cid, *_: state if cid == key else "pass")
            self.assertEqual(result["level"]["achieved"], 3 if state == "fail" else 5)
            if state == "fail":
                self.assertEqual(result["path"][0]["minimal_set"], [key])
                self.assertTrue(result["path"][0]["reachable"])
                self.assertEqual({a["level"] for a in result["apps"] if a["scored"]}, {3})

    def test_required_check_is_not_offset_by_points_or_other_apps(self):
        for key, floor in (("tests-unit", 0), ("loop-single-test", 1), ("env-deps-locked", 0)):
            r = self.score_atlas(lambda cid, app, f: "fail" if cid == key and app == "apps/api" else "pass")
            self.assertGreaterEqual(r["levels"][floor]["rate"], 0.8)
            self.assertEqual(r["level"]["achieved"], floor)
            self.assertNotIn("atlas_core", r["level"])
            self.assertEqual(r["path"][0]["minimal_set"], [key])
            self.assertEqual(r["path"][0]["min_changes"], 1)
            self.assertEqual({a["path"]: a["level"] for a in r["apps"] if a["scored"]}, {"apps/api": floor, "apps/web": 5})

    def test_missing_proof_cannot_certify_or_condemn_the_repo(self):
        for status in ("unknown", "na"):
            r = self.score_atlas(lambda cid, app, f: status if cid == "tests-unit" and app == "apps/api" else "pass")
            self.assertEqual(r["level"]["state"], "unknown")
            self.assertFalse(r["path"][0]["reachable"])
            self.assertIn("tests-unit", r["path"][0]["to_verify"])
            self.assertEqual(r["path"][0]["minimal_set"], [])

    def test_unknown_is_not_an_opaque_repo_or_a_portfolio_zero(self):
        self.score_atlas(lambda cid, app, f: "unknown" if cid == "tests-unit" else "pass")
        work = Path(self.tmp.name) / "atlas"
        fp, result = work / "findings.json", work / "results.json"
        run("score", "--findings", fp, "--out", work, "--unknown", "fail")
        run("portfolio", result, "--out", work)
        pf = json.loads((work / "portfolio.json").read_text())
        self.assertIsNone(pf["mean_level_floor"])
        self.assertIsNone(pf["rows"][0]["level"])
        self.assertIsNone(json.loads(result.read_text())["history"][-1]["level"])
        self.assertNotIn("Opaque", run("explain", "--results", result).stdout)
        run("render", "--results", result, "--out", work, "--formats", "md,html", "--lang", "fr")
        self.assertIn("Indéterminé", (work / "report.md").read_text())
        old = json.loads(result.read_text())
        old.pop("rubric")
        prev = work / "old.json"
        prev.write_text(json.dumps(old))
        self.assertNotEqual(run("portfolio", prev, result, "--out", work, check=False).returncode, 0)
        self.assertNotEqual(run("score", "--findings", fp, "--out", work, "--previous", prev, check=False).returncode, 0)

    def test_loss_of_app_evidence_is_not_an_improvement(self):
        self.score_atlas(lambda cid, app, f: "fail" if cid == "tests-unit" and app == "apps/api" else "pass")
        work = Path(self.tmp.name) / "coverage"
        work.mkdir()
        fp = work / "findings.json"
        data = json.loads((work.parent / "atlas" / "findings.json").read_text())
        data["access"] = ["files", "forge", "exec"]
        apps = data["findings"]["tests-unit"]["apps"]
        for status in ("fail", "unknown", "pass"):
            apps["apps/api"]["status"] = status
            if status == "pass":
                apps["apps/api"]["proof"] = "ci"
                apps["apps/web"]["proof"] = "run"
            fp.write_text(json.dumps(data))
            run("score", "--findings", fp, "--out", work)
            result = json.loads((work / "results.json").read_text())
            self.assertNotIn("previous", result)
        self.assertEqual(len((work / "history.jsonl").read_text().splitlines()), 3)
        self.assertEqual(result["checks"]["tests-unit"], "mixed")

    def test_lenient_never_turns_unsupported_claims_into_verified_work(self):
        self.score_atlas(lambda cid, app, f: "pass")
        work = Path(self.tmp.name) / "atlas"
        fp = work / "findings.json"
        data = json.loads(fp.read_text())
        data["access"] = ["files"]
        check = data["findings"]["tests-unit"]["apps"]["apps/web"]
        for change in ({"proof": "run"}, {"proof": "ci"}, {"proof": "files", "evidence": ""}):
            check.update(change)
            fp.write_text(json.dumps(data))
            self.assertNotEqual(run("validate", "--findings", fp, check=False).returncode, 0)
            run("score", "--findings", fp, "--out", work, "--lenient")
            result = json.loads((work / "results.json").read_text())
            self.assertEqual(result["level"]["state"], "unknown")
            self.assertEqual(result["checks"]["tests-unit"], "unconfirmed")

    def test_eighty_percent_needs_all_five_and_a_real_check(self):
        r = self.score_atlas(lambda cid, app, f: "partial" if cid in ("env-tool-versions", "ctx-readme-commands") else "pass")
        self.assertEqual(r["levels"][0]["rate"], 0.8)
        self.assertEqual(r["level"]["achieved"], 5)
        r = self.score_atlas(lambda cid, app, f: "partial" if cid == "tests-unit" else "pass")
        self.assertEqual(r["level"]["state"], "below")
        self.assertEqual(r["level"]["achieved"], 0)
        self.assertEqual(r["path"][0]["minimal_set"], ["tests-unit"])

    def test_score_render_briefs(self):
        work = Path(self.tmp.name) / "work"
        work.mkdir(exist_ok=True)
        fpath = work / "findings.json"
        fpath.write_text((self.out / "findings.json").read_text(encoding="utf-8"), encoding="utf-8")

        def decide(cid, app, entry):
            if cid == "quality-linter":
                return "pass" if app == "apps/web" else "fail"
            if cid == "tests-contract":
                return "na"
            if cid == "ci-on-push":
                return "pass"
            if cid == "ci-branch-protection":
                return "unknown"
            if entry["level"] == 1:
                return "pass"
            if entry["level"] == 2:
                return "partial" if cid.startswith("tasks-") else "pass"
            return "fail"

        fill(fpath, decide)
        run("validate", "--findings", fpath, "--repo", self.repo)
        r = run("score", "--findings", fpath, "--repo", self.repo, "--out", work, "--lang", "fr")
        res = json.loads((work / "results.json").read_text(encoding="utf-8"))
        # Quality is scored at level 2, separately from the five prerequisites.
        self.assertTrue(res["levels"][0]["reached"])
        lint = [c for c in res["criteria"] if c["id"] == "quality-linter"][0]
        self.assertEqual((lint["status"], lint["points"], lint["numerator"], lint["denominator"]), ("partial", 1.0, 1, 2))
        # One of the two apps lacks a local linter.
        self.assertTrue(res["levels"][1]["reached"])
        self.assertFalse(res["levels"][2]["reached"])
        self.assertEqual(res["level"]["achieved"], 2)
        self.assertEqual(res["level"]["name"], "Vérifiable en local")
        self.assertEqual(res["profile"], "atlas")
        # explain: a finding, with the why, the status and what fixing it gives
        lint_fr = run("explain", "quality-linter", "--results", work / "results.json").stdout
        self.assertIn("Pourquoi c’est important pour un agent", lint_fr)
        self.assertIn("Statut : Partiel", lint_fr)
        self.assertIn("Le corriger rapporte 1 point au niveau 2", lint_fr)
        blocking = run("explain", "--results", work / "results.json", "--lang", "en").stdout
        self.assertIn("## Level 2: Locally verifiable", blocking)
        self.assertIn("What blocks level 3", blocking)
        self.assertTrue(all(c["counted"] for c in res["criteria"]))
        self.assertNotRegex(blocking, r"`(env|ci|tasks)-[a-z-]+` \([A-Za-z ]+, not counted\)")
        self.assertTrue(lint["why"])
        # the plan names what still fails at the next level, so a level is not read as "all done"
        step = res["path"][0]
        self.assertEqual(step["level"], 3)
        self.assertTrue(set(step["still_failing"]).isdisjoint(step["minimal_set"]))
        self.assertTrue(all(c["status"] == "fail" for c in res["criteria"] if c["id"] in step["still_failing"]))
        self.assertEqual(step["fails"], sum(1 for c in res["criteria"] if c["level"] == 3 and c["counted"] and c["status"] == "fail"))
        self.assertEqual(res["totals"]["criteria"], 80)
        self.assertEqual(res["totals"]["extra_criteria"], 0)
        self.assertEqual(res["path"][0]["level"], 3)
        self.assertTrue(res["path"][0]["minimal_set"])
        self.assertIn("ci-branch-protection", res["path"][0]["to_verify"])
        by_app = {a["path"]: a for a in res["apps"]}
        self.assertEqual(by_app["apps/web"]["level"], 2)
        self.assertIsNone(by_app["packages/ui"].get("level"))
        self.assertTrue(any(a["blocks_next_level"] for a in res["actions"]))

        run("render", "--results", work / "results.json", "--out", work, "--formats", "md,html,json")
        md = (work / "report.md").read_text(encoding="utf-8")
        self.assertIn("**Niveau 2 sur 5, Vérifiable en local.**", md)
        judged = sum(res["totals"][k] for k in ("pass", "partial", "fail", "unknown"))
        self.assertIn("sur %d critères pris en compte" % judged, md)  # only na is excluded
        self.assertRegex(md, r"progresser sur au moins (?:un critère|\d+ critères)\.")
        self.assertIn("## Prochaines actions", md)
        self.assertIn("## Autres actions", md)
        first = res["path"][0]["minimal_set"][0]
        self.assertLess(md.index("`%s`" % first), md.index("## Niveaux"))  # the next actions come before the tables
        fr_hint = {c["id"]: c["fix"]["hint"]["fr"] for c in CATALOGUE}
        self.assertTrue(any(a["hint"] == fr_hint.get(a["id"]) for a in res["actions"]))  # generic hints follow the report language
        html = (work / "report.html").read_text(encoding="utf-8")
        self.assertNotIn("/*__DATA__*/null", html)
        self.assertIn('href="data:image/png;base64,', html)
        self.assertIn('"schema": "agent-readiness/results@1"', html)
        for url in ("https://github.com/deboste/agent-readiness", "https://sdlc.atlases.dev/fr/fondations/"):
            self.assertIn('href="%s"' % url, html)
            self.assertIn("](%s)" % url, md)
        run("render", "--results", work / "results.json", "--out", work, "--formats", "md", "--report", "gaps", "--name", "gaps")
        self.assertNotRegex((work / "gaps.md").read_text(encoding="utf-8").split("## Écarts")[1], r"\| \d \| Réussi")
        # the same results render in English: every label switches, nothing French is left from the catalogue
        run("render", "--results", work / "results.json", "--out", work / "en", "--formats", "md", "--lang", "en")
        en = (work / "en" / "report.md").read_text(encoding="utf-8")
        self.assertIn("**Level 2 of 5, Locally verifiable.**", en)
        self.assertIn("Shift-left security", en)
        self.assertIn("[Atlas AI SDLC](https://sdlc.atlases.dev/en/foundations/)", en)
        for c in CATALOGUE:
            self.assertNotIn(c["title"]["fr"], en.replace(c["title"]["en"], ""), c["id"])

        run("briefs", "--results", work / "results.json", "--repo", self.repo, "--out", work)
        briefs = sorted((work / "briefs").glob("*.md"))
        self.assertEqual(len(briefs), len(res["path"][0]["minimal_set"]))
        self.assertIn("## Terminé quand", briefs[0].read_text(encoding="utf-8"))
        tickets = json.loads((work / "tickets.json").read_text(encoding="utf-8"))
        self.assertEqual(len(tickets), len(briefs))
        run("portfolio", work / "results.json", "--out", work / "pf")
        written = [md, (work / "gaps.md").read_text(encoding="utf-8"), (work / "briefs.md").read_text(encoding="utf-8"),
                   (work / "pf" / "portfolio.md").read_text(encoding="utf-8")] + [b.read_text(encoding="utf-8") for b in briefs]
        for text in written:  # no decoration: dashes, arrows, emoji, pictograms
            self.assertEqual(sorted(set(text) & set(DECORATION)), [], text[:80])

        for option, value in (("--profile", "extended"), ("--unknown", "exclude")):
            rejected = run("score", "--findings", fpath, "--out", work, option, value, check=False)
            self.assertNotEqual(rejected.returncode, 0)

        # regression detection and CI gate
        fill(fpath, lambda cid, app, entry: "fail" if cid == "ci-on-push" else decide(cid, app, entry))
        r = run("score", "--findings", fpath, "--repo", self.repo, "--out", work / "after.json",
                "--previous", work / "results.json", "--fail-on-regression", check=False)
        self.assertEqual(r.returncode, 3)
        after = json.loads((work / "after.json").read_text(encoding="utf-8"))
        self.assertIn("ci-on-push", after["previous"]["regressed"])

        run("portfolio", work / "results.json", work / "after.json", "--out", work / "pf")
        pf = json.loads((work / "pf" / "portfolio.json").read_text(encoding="utf-8"))
        self.assertEqual(pf["repositories"], 2)

    def test_unknowns_do_not_turn_into_fixes_or_disappear_from_the_denominator(self):
        work = Path(self.tmp.name) / "uncertain"
        work.mkdir()
        fp = work / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        fill(fp, lambda cid, app, f: "unknown" if f["level"] == 1 else "pass")
        run("score", "--findings", fp, "--out", work, "--unknown", "fail")
        result = json.loads((work / "results.json").read_text())
        self.assertFalse(result["path"][0]["reachable"])
        self.assertFalse(result["path"][0]["minimal_set"])
        self.assertEqual(len(result["path"][0]["to_verify"]), result["levels"][0]["criteria"])
        self.assertTrue(result["level"]["provisional"])
        run("render", "--results", work / "results.json", "--out", work, "--formats", "md")
        self.assertIn("unverified criteria score zero", (work / "report.md").read_text())

    def test_html_simulation_keeps_missing_app_evidence(self):
        def decide(cid, app, finding):
            if cid == "tests-unit":
                return "fail" if app == "apps/api" else "unknown"
            return "pass"

        res = self.score_atlas(decide)
        work = Path(self.tmp.name) / "atlas"
        run("render", "--results", work / "results.json", "--out", work, "--formats", "html")
        html = (work / "report.html").read_text(encoding="utf-8")
        data = json.loads(embedded(html, r'<script id="data" type="application/json">(.*?)</script>'))
        changes = {r["id"]: r["fixed"] for r in data["simulation"] if "fixed" in r}
        self.assertEqual(changes, {"tests-unit": 1})
        self.assertIn("tests-unit", data["levels"][0]["pending"])
        self.assertEqual(data["level"], res["level"])

    def test_no_applicable_core_cannot_pass_a_gate(self):
        work = Path(self.tmp.name) / "no-core"
        work.mkdir()
        fp = work / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        fill(fp, lambda cid, app, f: "na")
        result = run("score", "--findings", fp, "--out", work, "--fail-under", 1, check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((work / "results.json").exists())

    def test_target_below_achieved_does_not_claim_level_five(self):
        work = Path(self.tmp.name) / "low-target"
        work.mkdir()
        fp = work / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        fill(fp, lambda cid, app, f: "pass" if f["level"] < 3 else "fail")
        run("score", "--findings", fp, "--out", work, "--target", 1)
        run("render", "--results", work / "results.json", "--out", work, "--formats", "md")
        self.assertNotIn("You’ve reached level 5", (work / "report.md").read_text())

    def test_partial_points_need_two_changes_and_portfolio_shows_the_gap(self):
        work = Path(self.tmp.name) / "close"
        work.mkdir()
        fp = work / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        partial = {"env-deps-locked", "tests-unit", "ctx-readme-commands", "loop-task-runner"}
        fill(fp, lambda cid, app, f: "partial" if cid in partial else "pass")
        run("score", "--findings", fp, "--out", work)
        result = json.loads((work / "results.json").read_text())
        self.assertEqual(result["path"][0]["min_changes"], 2)
        self.assertFalse(result["levels"][1]["reached"])
        run("portfolio", work / "results.json", "--out", work)
        row = json.loads((work / "portfolio.json").read_text())["rows"][0]
        self.assertEqual(row["next_level"], 1)
        self.assertEqual(row["next_rate"], result["levels"][0]["rate"])

    def test_omissions_do_not_inflate_atlas_scores(self):
        self.score_atlas(lambda cid, app, f: "pass")
        work = Path(self.tmp.name) / "atlas"
        fp = work / "findings.json"
        data = json.loads(fp.read_text())
        for cid in ("x-tests-isolation", "quality-linter", "quality-formatter", "sec-gitignore"):
            del data["findings"][cid]
        fp.write_text(json.dumps(data))
        run("score", "--findings", fp, "--out", work)
        result = json.loads((work / "results.json").read_text())
        self.assertEqual(result["level"]["achieved"], 1)
        self.assertEqual(result["levels"][1]["unverified_points"], 8)
        self.assertEqual(result["totals"]["unknown"], 4)
        self.assertFalse(result["path"][0]["reachable"])

    def test_strict_policy_keeps_missing_app_evidence_out_of_fix_gains(self):
        work = Path(self.tmp.name) / "mixed"
        work.mkdir()
        fp = work / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        def decide(cid, app, f):
            if cid == "tests-unit":
                return "pass" if app == "apps/api" else "unknown"
            if cid == "env-deps-locked":
                return "fail" if app == "apps/api" else "unknown"
            return "pass"
        fill(fp, decide)
        run("score", "--findings", fp, "--out", work, "--unknown", "fail")
        result = json.loads((work / "results.json").read_text())
        step = result["path"][0]
        self.assertFalse(step["reachable"])
        self.assertEqual(step["minimal_set"], ["env-deps-locked"])
        self.assertEqual(set(step["to_verify"]), {"env-deps-locked", "tests-unit"})
        self.assertEqual(result["actions"][0]["gain"], 1)
        self.assertTrue(result["level"]["provisional"])

    def test_eighty_percent_inclusive_and_above_twenty_percent_unverified(self):
        work = Path(self.tmp.name) / "threshold"
        work.mkdir()
        fp = work / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        for n in (4, 5):
            ids = [
                "ci-branch-protection",
                "ci-on-push",
                "sec-secret-scanning",
                "sec-agent-permissions",
                "env-task-access",
            ][:n]
            fill(fp, lambda cid, app, f: "unknown" if cid == ids[0] else
                 "pass" if cid in ids or f["level"] != 3 else "na")
            run("score", "--findings", fp, "--out", work, "--unknown", "fail")
            level = json.loads((work / "results.json").read_text())["levels"][2]
            self.assertEqual(level["provisional"], n == 4)
            self.assertEqual(level["reached"], n == 5)

    def test_check_forge_before_recommending_changes_when_ci_can_close_the_gap(self):
        work = Path(self.tmp.name) / "forge"
        work.mkdir()
        fp = work / "findings.json"
        fp.write_bytes((self.out / "findings.json").read_bytes())
        # No missing points: the only blocker is proof of the required integration check.
        data = fill(fp, lambda cid, app, f: "partial" if cid == "ci-on-push" else "pass")
        for access in (["files"], ["files", "forge"]):
            data["access"] = access
            fp.write_text(json.dumps(data))
            run("score", "--findings", fp, "--out", work)
            result = json.loads((work / "results.json").read_text())
            self.assertEqual(result["path"][0]["check_ci_first"], "forge" not in access)
            self.assertEqual(result["level"]["achieved"], 2)

        # Verifying integration cannot remove another blocking or unverified prerequisite.
        for scan in ("fail", "unknown"):
            data = fill(fp, lambda cid, app, f: {"ci-on-push": "partial", "sec-secret-scanning": scan}.get(cid, "pass"))
            data["access"] = ["files"]
            fp.write_text(json.dumps(data))
            run("score", "--findings", fp, "--out", work)
            result = json.loads((work / "results.json").read_text())
            self.assertFalse(result["path"][0]["check_ci_first"], scan)

    def test_unknown_policy_and_level_zero(self):
        work = Path(self.tmp.name) / "zero"
        work.mkdir(exist_ok=True)
        fpath = work / "findings.json"
        fpath.write_text((self.out / "findings.json").read_text(encoding="utf-8"), encoding="utf-8")
        fill(fpath, lambda cid, app, entry: "unknown" if entry["level"] == 1 else "pass")
        run("score", "--findings", fpath, "--repo", self.repo, "--out", work)
        res = json.loads((work / "results.json").read_text(encoding="utf-8"))
        self.assertEqual(res["level"]["achieved"], 0)  # nothing verified at level 1
        fill(fpath, lambda cid, app, entry: "na" if cid == "sec-gitignore" else "pass")
        run("score", "--findings", fpath, "--repo", self.repo, "--out", work)
        res = json.loads((work / "results.json").read_text(encoding="utf-8"))
        self.assertEqual(res["level"]["achieved"], 5)
        self.assertEqual(res["path"], [])


class SingleAppWithConfig(unittest.TestCase):
    def test_config_overrides_and_custom_criteria(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "cli"
            repo.mkdir()
            make_repo(repo, {
                "go.mod": "module example.invalid/cli\n\ngo 1.24\n",
                "main.go": "package main\n\nfunc main() {}\n",
                "main_test.go": "package main\n",
                "Makefile": "test:\n\tgo test ./...\n",
                ".agent-readiness.json": json.dumps({
                    "lang": "fr",
                    "overrides": {"product-error-to-ticket": {"status": "na", "reason": "CLI without telemetry by policy"}},
                    "criteria": [{"id": "acme-license-header", "pillar": "gov", "level": 2,
                                  "title": "License header", "question": "Does every source file carry the license header?",
                                  "pass": "A lint rule enforces the header."}],
                    "signals": {"acme_header": {"content": [{"in": ["code"], "re": "SPDX-License-Identifier"}]}},
                }),
            }, git=False)
            out = Path(tmp) / "out"
            run("collect", "--repo", repo, "--out", out)
            ev = json.loads((out / "evidence.json").read_text(encoding="utf-8"))
            self.assertEqual([a["path"] for a in ev["apps"]], ["."])
            self.assertFalse(ev["repo"]["git"])
            self.assertIn("acme_header", ev["signals"])
            tpl = json.loads((out / "findings.json").read_text(encoding="utf-8"))
            self.assertIn("x-tests-isolation", tpl["findings"])
            self.assertIn("acme-license-header", tpl["findings"])
            self.assertEqual(tpl["findings"]["product-error-to-ticket"]["status"], "na")
            self.assertNotIn("apps", tpl["findings"]["quality-linter"])
            fill(out / "findings.json", lambda cid, app, entry: "pass")
            run("score", "--findings", out / "findings.json", "--out", out)
            res = json.loads((out / "results.json").read_text(encoding="utf-8"))
            self.assertEqual(res["profile"], "atlas")
            self.assertEqual(res["lang"], "fr")
            custom = [c for c in res["criteria"] if c["id"] == "acme-license-header"][0]
            self.assertFalse(custom["counted"])
            for status, previous in (("unknown", True), ("pass", False)):
                fill(out / "findings.json", lambda cid, app, entry: status if cid == "acme-license-header" else "pass")
                args = ["--previous", out / "results.json"] if previous else []
                run("score", "--findings", out / "findings.json", "--out", out, "--fail-on-regression", *args)
                comparison = json.loads((out / "results.json").read_text(encoding="utf-8"))["previous"]
                self.assertEqual(comparison["regressed"], [])
                self.assertEqual(comparison["improved"], [])
            run("render", "--results", out / "results.json", "--out", out, "--formats", "md")


class Discovery(unittest.TestCase):
    def test_generator_templates_and_aspire_hosts_do_not_ship_as_separate_apps(self):
        ev = self.collect_apps({"package.json": "{}", "packages/create-tool/package.json": '{"bin":"index.js"}',
                                "packages/create-tool/template-react/package.json": '{"dependencies":{"react":"19"}}'})
        self.assertNotIn("React", ev["apps"][0]["frameworks"])
        ev = self.collect_apps({"src/Host/App.csproj": '<OutputType>Exe</OutputType><PackageReference Include="Aspire.Hosting.AppHost" />',
                                "src/Api/Api.csproj": '<Project Sdk="Microsoft.NET.Sdk.Web"/>'})
        self.assertEqual([a["path"] for a in ev["apps"] if a["scored"]], ["src/Api"])

    def test_project_output_and_preview_are_not_independent_of_context(self):
        ev = self.collect_apps({
            "src/Mobile/App.csproj": '<Project Sdk="Microsoft.NET.Sdk"><OutputType Condition="flag">Exe</OutputType><UseMaui>true</UseMaui></Project>',
            "src/Components/Ui.csproj": '<Project Sdk="Microsoft.NET.Sdk.Razor"/>',
            "src/Web/Web.csproj": '<Project Sdk="Microsoft.NET.Sdk.Web"/>',
            "src/Server/Api.csproj": '<Project Sdk="Microsoft.NET.Sdk.Web"/>',
        })
        self.assertEqual({a["path"] for a in ev["apps"] if a["scored"]}, {"src/Mobile", "src/Web", "src/Server"})
        ev = self.collect_apps({"package.json": "{}", "packages/core/package.json": '{"exports":"./index.js"}',
                                "packages/playground/package.json": '{"scripts":{"dev":"vite"}}',
                                "packages/nuxt/package.json": '{"scripts":{"dev":"nuxi dev playground"}}'})
        self.assertEqual([a["path"] for a in ev["apps"] if a["scored"]], ["."])

    def test_cli_and_framework_hints_use_specific_markers(self):
        ev = self.collect_apps({"Cargo.toml": 'description="regular expressions"\n[[bin]]\nname="tool"'})
        self.assertIn("cli", ev["apps"][0]["hints"])
        self.assertNotIn("http-api", ev["apps"][0]["hints"])
        ev = self.collect_apps({"Makefile.am": "bin_PROGRAMS = jq"})
        self.assertIn("cli", ev["apps"][0]["hints"])
        ev = self.collect_apps({"package.json": '{"rules":{"no-confusing-void-expression":"off"}}'})
        self.assertNotIn("http-api", ev["apps"][0]["hints"])
        ev = self.collect_apps({"package.json": '{"dependencies":{"express":"5"}}'})
        self.assertIn("http-api", ev["apps"][0]["hints"])

    def test_template_leads_and_language_specific_tools(self):
        ev = self.collect_apps({"docs/blog/news.md": "npm create widget",
                                "docs/guide/README.md": "Click this template to get a document",
                                ".github/workflows/ci.yml": "run: mix test", "doc/glossary.rdoc": "= Terms"})
        self.assertFalse(ev["computed"]["template"]["likely"])
        for name in ("glossary", "task_runner"):
            self.assertGreater(ev["signals"][name]["count"], 0)
        ev = self.collect_apps({"composer.json": '{"description":"The skeleton application for the Laravel framework."}'})
        self.assertTrue(ev["computed"]["template"]["likely"])

    def test_nested_export_does_not_inherit_the_host_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_repo(tmp, {".gitignore": "exports/\n"})
            repo = Path(tmp) / "exports" / "project"
            make_repo(repo, {"app.py": "pass"}, git=False)
            out = Path(tmp) / "out"
            run("collect", "--repo", repo, "--out", out)
            ev = json.loads((out / "evidence.json").read_text())
            self.assertFalse(ev["repo"]["git"])
            self.assertEqual(ev["stack"]["languages"], ["Python"])

    def test_extensionless_scripts_and_tooling(self):
        ev = self.collect_apps({"neofetch": "#!/usr/bin/env bash\n", "bin/helper": "#!/usr/bin/python3 -u\n",
                                "README": "Try #!/usr/bin/node", "empty": "", "helper.ps1": "Write-Host 1"})
        self.assertEqual(set(ev["stack"]["languages"]), {"Shell", "Python", "PowerShell"})

    def test_examples_and_dev_dependencies_do_not_turn_an_sdk_into_a_service(self):
        ev = self.collect_apps({"pyproject.toml": '[project]\nname="sdk"\n[dependency-groups]\ndev=["fastapi"]',
                                "examples/live/requirements.txt": "flask", "tests/demo/requirements.txt": "django"})
        self.assertFalse(ev["apps"][0]["frameworks"])
        self.assertNotIn("http-api", ev["apps"][0]["hints"])
        ev = self.collect_apps({"pyproject.toml": '[dependency-groups]\ndev=["flask"]\n[project]\ndependencies=["fastapi"]'})
        self.assertEqual(ev["apps"][0]["frameworks"], ["FastAPI"])

    def test_email_preview_exported_to_backend_is_not_a_third_service(self):
        ev = self.collect_apps({"package.json": "{}", "backend/pyproject.toml": "[project]",
                                "frontend/package.json": '{"scripts":{"dev":"vite"}}',
                                "packages/mail/package.json": '{"scripts":{"dev":"email dev --port 3333","export":"email export --outDir ../../backend/templates"}}'})
        self.assertEqual([a["path"] for a in ev["apps"] if a["scored"]], ["backend", "frontend"])


    def test_root_manifest_with_one_nested_manifest_is_one_unit(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "clone"
            repo.mkdir()
            make_repo(repo, {
                "package.json": '{"name":"prod","scripts":{"lint":"oxlint"}}',
                ".oxfmtrc.json": "{}",
                "requirements.lock": "x==1\n",
                "docs/release-runbook.md": "# Runbook\n",
                "backend/worker/package.json": '{"name":"worker"}',
                "backend/app.py": "print(1)\n",
            }, git=False)
            out = Path(tmp) / "out"
            run("collect", "--repo", repo, "--out", out)
            ev = json.loads((out / "evidence.json").read_text(encoding="utf-8"))
            self.assertEqual([a["path"] for a in ev["apps"]], ["."])
            self.assertFalse(ev["monorepo"])
            for sig in ("formatter", "lockfile", "runbooks"):
                self.assertGreater(ev["signals"][sig]["count"], 0, sig)

    def collect_apps(self, files):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "clone"
            repo.mkdir()
            make_repo(repo, files, git=False)
            out = Path(tmp) / "out"
            run("collect", "--repo", repo, "--out", out)
            return json.loads((out / "evidence.json").read_text(encoding="utf-8"))

    def test_dotnet_solution_with_one_runnable_project_is_one_unit(self):
        lib = '<Project Sdk="Microsoft.NET.Sdk"></Project>'
        ev = self.collect_apps({
            "Shop.slnx": "<Solution />", "global.json": '{"sdk":{"version":"10.0.100"}}',
            "src/Domain/Domain.csproj": lib, "src/Application/Application.csproj": lib,
            "src/AppHost/AppHost.csproj": '<Project Sdk="Aspire.AppHost.Sdk/13.0.0"><PropertyGroup><OutputType>Exe</OutputType></PropertyGroup></Project>',
            "src/Web/Web.csproj": '<Project Sdk="Microsoft.NET.Sdk.Web"></Project>',
        })
        self.assertEqual([a["path"] for a in ev["apps"]], ["."])
        self.assertGreater(ev["signals"]["tool_versions"]["count"], 0)

    def test_packages_that_only_compile_are_libraries(self):
        ev = self.collect_apps({
            "package.json": '{"name":"root","private":true}', "pnpm-workspace.yaml": "packages: ['apps/*','packages/*']\n",
            "apps/web/package.json": '{"name":"web","scripts":{"dev":"next dev"},"dependencies":{"next":"1"}}',
            "apps/mobile/package.json": '{"name":"mobile","scripts":{"dev":"expo start"},"dependencies":{"expo":"1"}}',
            "packages/api/package.json": '{"name":"api","scripts":{"build":"tsc","dev":"tsc"}}',
            "packages/server/package.json": '{"name":"server","scripts":{"start":"node dist/main.js"}}',
        })
        kinds = {a["path"]: a["kind"] for a in ev["apps"]}
        self.assertEqual(kinds["packages/api"], "lib")
        self.assertEqual(kinds["packages/server"], "app")

    def test_a_start_command_shared_by_most_packages_is_a_convention(self):
        tree = {"package.json": '{"name":"root","private":true,"workspaces":["packages/*","plugins/*"]}'}
        for i in range(12):
            tree["plugins/p%d/package.json" % i] = '{"name":"p%d","scripts":{"start":"kit package start"}}' % i
        tree["packages/app/package.json"] = '{"name":"app","private":true,"scripts":{"start":"kit package start"}}'
        tree["packages/backend/package.json"] = '{"name":"backend","private":true,"scripts":{"start":"kit package start"}}'
        ev = self.collect_apps(tree)
        scored = sorted(a["path"] for a in ev["apps"] if a["scored"])
        self.assertEqual(scored, ["packages/app", "packages/backend"])

    def test_templates_watchers_and_coverage_thresholds(self):
        ev = self.collect_apps({
            "package.json": '{"name":"root","private":true,"workspaces":["apps/*","packages/*"]}',
            "README.md": "# Starter\n\nRun `npx create-acme-app` or click Use this template.\n",
            "apps/web/package.json": '{"name":"web","private":true,"scripts":{"dev":"next dev"},"dependencies":{"next":"1"}}',
            "apps/api/package.json": '{"name":"api","private":true,"scripts":{"start":"node dist/main.js"}}',
            "packages/cli/package.json": '{"name":"@acme/cli","bin":{"acme":"bin/acme"},"scripts":{"start":"nodemon --"}}',
            "packages/ui/package.json": '{"name":"@acme/ui","scripts":{"build":"tsc"}}',
            "vitest.config.ts": "export default { test: { coverage: { thresholds: { lines: 80 } } } }\n",
            "fixtures/deep/x/y/data.lock": "x\n",
        })
        kinds = {a["path"]: a["kind"] for a in ev["apps"]}
        self.assertEqual(kinds["packages/cli"], "lib")
        self.assertTrue(ev["computed"]["template"]["likely"])
        self.assertGreater(ev["signals"]["coverage_threshold"]["count"], 0)
        self.assertFalse(any(h["path"].endswith("data.lock") for h in ev["signals"]["lockfile"]["hits"]))

    def test_agents_bots_links_and_generated_files(self):
        repo = Path(tempfile.mkdtemp())
        make_repo(repo, {
            "AGENTS.md": "Run `make check` before every commit, then push.\n" * 3,
            "docs/agent.md": "# The Agent class\n" * 50,
            ".github/workflows/AGENTS.md": "How to edit workflows.\n" * 20,
            ".github/workflows/triage.md": "---\nsafe-outputs:\n  add-comment:\n---\nTriage.\n",
            ".github/workflows/triage.lock.yml": "jobs:\n  x:\n    continue-on-error: true\n",
        })
        os.symlink("AGENTS.md", str(repo / "CLAUDE.md"))
        subprocess.run(["git", "add", "CLAUDE.md"], cwd=repo, check=True)
        for author, body in (("Ann Lee", "fix: a\n\nCo-authored-by: Kim Broome <k@example.invalid>"),
                             ("acme-coder[bot]", "feat: b"), ("cursor[bot]", "fix: c"),
                             ("renovate[bot]", "chore(deps): d"), ("Solvin Bot", "fix: e")):
            subprocess.run(["git", "-c", "user.name=" + author, "-c", "user.email=a@example.invalid",
                            "commit", "-q", "--allow-empty", "-m", body], cwd=repo, check=True)
        out = Path(tempfile.mkdtemp()) / "o"
        run("collect", "--repo", repo, "--out", out)
        ev = json.loads((out / "evidence.json").read_text(encoding="utf-8"))
        act = ev["repo"]["activity_90d"]
        self.assertEqual(act["agent_bot_commits"], 1)  # cursor[bot]
        self.assertEqual(act["bot_commits"], 2)  # renovate and the in-house bot, listed for the assessor
        self.assertIn("acme-coder[bot]", act["bot_authors"])
        self.assertEqual(act["agent_marked_commits"], 1)  # the Claude co-author of the first commit, not Broome (which contains roo)
        self.assertFalse(act["window"]["truncated"])
        instr = {i["path"]: i for i in ev["computed"]["instruction_files"]}
        self.assertNotIn("docs/agent.md", instr)
        self.assertEqual(instr["CLAUDE.md"]["symlink_to"], "AGENTS.md")
        self.assertFalse(instr[".github/workflows/AGENTS.md"]["root"])
        self.assertTrue(instr["AGENTS.md"]["root"])
        self.assertFalse(any("lock.yml" in h["path"] for h in ev["signals"]["non_blocking"]["hits"]))
        self.assertTrue(any(h["path"].endswith("triage.md") for h in ev["signals"]["agent_permissions"]["hits"]))

    def test_signal_hits_are_clean(self):
        # one hit per line, no comment lines, no fixtures, case-sensitive globs, bots are not agents
        repo = Path(tempfile.mkdtemp())
        make_repo(repo, {
            "pom.xml": "<project>\n  <!-- spring-javaformat is not used here -->\n</project>\n",
            "src/main/java/Visit.java": "class Visit {}\n",
            "src/test/java/ShopIT.java": "class ShopIT {}\n",
            ".github/workflows/ci.yml": "on: push\n# deploy to vercel one day\njobs:\n  lint:\n    steps:\n"
                                        "      - run: golangci-lint run --issues-exit-code=0\n",
            "test/testdata/.gitlab-ci.yml": "deploy:\n  environment: prod\n",
            "CLAUDE.md": "# CLAUDE.md\n\n@AGENTS.md\n",
            "AGENTS.md": "Run `make check` before every commit.\n" * 3,
        })
        subprocess.run(["git", "-c", "user.name=renovate[bot]", "-c", "user.email=bot@example.invalid",
                        "commit", "-q", "--allow-empty", "-m", "chore(deps): bump"], cwd=repo, check=True)
        out = Path(tempfile.mkdtemp()) / "o"
        run("collect", "--repo", repo, "--out", out)
        ev = json.loads((out / "evidence.json").read_text(encoding="utf-8"))
        sig = ev["signals"]
        self.assertEqual([h["path"] for h in sig["e2e"]["hits"]], ["src/test/java/ShopIT.java"])
        self.assertEqual(sig["formatter"]["count"], 0)
        # fixtures are evidence of service doubles only
        self.assertEqual({name for name in sig for h in sig[name]["hits"] if "testdata" in h["path"]}, {"service_doubles"})
        self.assertFalse(any(h.get("line") == 2 for h in sig["deploy"]["hits"]))
        self.assertEqual([h.get("line") for h in sig["non_blocking"]["hits"]], [6])
        claude = [f for f in ev["computed"]["instruction_files"] if f["path"] == "CLAUDE.md"][0]
        self.assertTrue(claude["imports_only"])
        self.assertFalse(claude["empty"])
        self.assertEqual(ev["computed"]["git_activity"]["agent_marked_commits"], 1)  # the Claude co-author of the first commit
        self.assertEqual(ev["computed"]["git_activity"]["bot_commits"], 1)

    def test_collect_refreshes_an_unfilled_findings_file_and_keeps_a_filled_one(self):
        repo = Path(tempfile.mkdtemp())
        make_repo(repo, {"go.mod": "module example.invalid/x\n\ngo 1.22\n", "main.go": "package main\n"})
        out = Path(tempfile.mkdtemp()) / "o"
        run("collect", "--repo", repo, "--out", out)
        (repo / "mise.toml").write_text("[tools]\ngo = \"1.22.5\"\n", encoding="utf-8")
        run("collect", "--repo", repo, "--out", out)
        self.assertFalse((out / "findings.template.json").exists())
        f = json.loads((out / "findings.json").read_text(encoding="utf-8"))
        self.assertIn("mise.toml", json.dumps(f["findings"]["env-tool-versions"]))
        f["findings"]["env-tool-versions"]["status"] = "pass"
        (out / "findings.json").write_text(json.dumps(f), encoding="utf-8")
        r = run("collect", "--repo", repo, "--out", out)
        self.assertIn("WARNING", r.stdout)
        self.assertTrue((out / "findings.template.json").exists())
        self.assertEqual(json.loads((out / "findings.json").read_text(encoding="utf-8"))["findings"]["env-tool-versions"]["status"], "pass")

    def test_jvm_and_go_versions_and_wrappers_are_signals(self):
        ev = self.collect_apps({"pom.xml": "<project><properties><java.version>21</java.version></properties></project>",
                                "mvnw": "#!/bin/sh\n", ".mvn/wrapper/maven-wrapper.properties": "distributionUrl=x\n"})
        self.assertGreater(ev["signals"]["tool_versions"]["count"], 0)
        self.assertGreater(ev["signals"]["task_runner"]["count"], 0)
        ev = self.collect_apps({"go.mod": "module x\n\ngo 1.24.2\n"})
        self.assertGreater(ev["signals"]["tool_versions"]["count"], 0)

    def test_declared_apps_leave_sibling_apps_out_and_external_config_works(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "mono"
            repo.mkdir()
            make_repo(repo, {
                "Justfile": "check:\n\techo ok\n",
                "apps/one/package.json": '{"name":"one","scripts":{"dev":"vite"}}',
                "apps/two/package.json": '{"name":"two","scripts":{"dev":"vite"}}',
                "apps/other/.nvmrc": "22\n",
                "apps/shared.py": "print(1)\n",
            }, git=False)
            cfg = Path(tmp) / "cfg.json"
            cfg.write_text(json.dumps({"apps": [{"path": "apps/one"}, {"path": "apps/two"}]}), encoding="utf-8")
            out = Path(tmp) / "out"
            run("collect", "--repo", repo, "--config", cfg, "--out", out)
            ev = json.loads((out / "evidence.json").read_text(encoding="utf-8"))
            self.assertEqual([a["path"] for a in ev["apps"]], ["apps/one", "apps/two"])
            self.assertEqual(ev["signals"]["tool_versions"]["count"], 0)
            self.assertNotIn(".agent-readiness.json", ev["apps"][0]["reason"])

    def test_legacy_effort_is_ignored_and_mode_overrides_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "one"
            repo.mkdir()
            make_repo(repo, {"go.mod": "module example.invalid/one\n", "main.go": "package main\n"}, git=False)
            out = Path(tmp) / "out"
            run("collect", "--repo", repo, "--out", out)
            fp = out / "findings.json"
            data = fill(fp, lambda cid, app, f: "fail")
            data["findings"]["ci-on-push"].update(
                basis="no_gate",
                fix="Add ci.yml.",
                verify="Check that a failed build blocks the job.",
                effort="L",
                mode="human",
            )
            fp.write_text(json.dumps(data), encoding="utf-8")
            run("score", "--findings", fp, "--out", out)
            res = json.loads((out / "results.json").read_text(encoding="utf-8"))
            act = [a for a in res["actions"] if a["id"] == "ci-on-push"][0]
            self.assertEqual(
                (act["mode"], act["hint"]), ("human", "Add ci.yml. Check that a failed build blocks the job.")
            )
            self.assertNotIn('"effort"', json.dumps(res))
            self.assertEqual(res["level"]["summary"], "")  # level 0 with a known rate: the numbers speak, not the Atlas label
            run("render", "--results", out / "results.json", "--out", out, "--formats", "md")
            self.assertIn("0% earned, 80% required", (out / "report.md").read_text(encoding="utf-8"))


class GateRule(unittest.TestCase):
    def test_integration_accepts_a_local_gate(self):
        crits = {
            c["id"]: c
            for c in json.loads(
                (ROOT / "skills/atlas-agent-readiness/criteria/atlas.json").read_text(encoding="utf-8")
            )["criteria"]
        }
        self.assertIn("local gate", crits["ci-on-push"]["pass"])
        self.assertIn("local gate", crits["quality-linter"]["pass"])
        for c in crits.values():
            if c["level"] <= 3:
                self.assertNotRegex(c["pass"], r"(?<!or )\bin CI\b", c["id"])
                self.assertNotRegex(c["title"]["en"], r"(?<!and )\bin CI\b", c["id"])

    def test_trunk_based_teams_are_not_penalised(self):
        crits = {
            c["id"]: c
            for c in json.loads(
                (ROOT / "skills/atlas-agent-readiness/criteria/atlas.json").read_text(encoding="utf-8")
            )["criteria"]
        }
        self.assertIn("direct commit", crits["ci-small-prs"]["pass"])
        self.assertIn("trunk-based", crits["ci-branch-protection"]["pass"])
        guide = (ROOT / "skills/atlas-agent-readiness/references/assessment.md").read_text(encoding="utf-8")
        self.assertIn("commit pushed straight to the default", guide)

    def test_ticket_criteria_wait_for_the_tracker(self):
        guide = (ROOT / "skills/atlas-agent-readiness/references/access.md").read_text(encoding="utf-8")
        rule = guide[guide.index("Find out where tickets live"):]
        for cid in ("ctx-ticket-acceptance", "tasks-issue-templates", "x-tasks-agent-dispatch"):
            self.assertIn(cid, rule[:900])
        self.assertIn("is `unknown`, not `fail`", rule)
        self.assertIn("Where does the team track its work", guide)

    def test_gate_sample_counts_changes_not_commits(self):
        guide = (ROOT / "skills/atlas-agent-readiness/references/assessment.md").read_text(encoding="utf-8")
        self.assertNotIn("--first-parent -20", guide)  # 20 commits are not 20 changes when PRs are rebased
        self.assertIn("merged by rebase", guide)
        self.assertIn("commits/SHA/pulls", guide)
        self.assertIn("Part of the gate", guide)
        self.assertIn("takes the gate's status as a ceiling", guide)

    def test_ci_is_held_to_the_same_bar_as_the_local_gate(self):
        guide = (ROOT / "skills/atlas-agent-readiness/references/assessment.md").read_text(encoding="utf-8")
        gate = guide[guide.index("## The gate"):guide.index("## Monorepos")]
        for text in ("Both are held to the same bar", "only after merge", "admin bypass", "retention",
                     "cannot fail does not gate", "Leave out empty commits", "See merge request"):
            self.assertIn(text, gate)
        access = (ROOT / "skills/atlas-agent-readiness/references/access.md").read_text(encoding="utf-8")
        self.assertNotIn("a 404 means classic protection is off", access)
        self.assertIn("never \"off\"", access)
        self.assertIn("/api/v4/projects/", access)


class History(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name) / "one"
        self.repo.mkdir()
        make_repo(self.repo, {"go.mod": "module example.invalid/one\n", "main.go": "package main\n"})
        self.out = Path(self.tmp.name) / "out"
        run("collect", "--repo", self.repo, "--out", self.out)
        self.fp = self.out / "findings.json"
        self.data = fill(self.fp, lambda cid, app, f: "pass")

    def tearDown(self):
        self.tmp.cleanup()

    def lines(self):
        return [json.loads(l) for l in (self.out / "history.jsonl").read_text(encoding="utf-8").splitlines()]

    def later(self, commit, status_of):
        data = json.loads(self.fp.read_text(encoding="utf-8"))
        data["repo"]["commit"] = commit
        for cid, f in data["findings"].items():
            set_status(f, f, status_of(cid))
            f["evidence"] = "file.txt:1"
        observations_for_fixture(data)
        self.fp.write_text(json.dumps(data), encoding="utf-8")

    def test_old_findings_replay_but_do_not_share_a_baseline_with_new_decisions(self):
        def score():
            run("score", "--findings", self.fp, "--out", self.out)
            return json.loads((self.out / "results.json").read_text())

        legacy = self.out / "legacy"
        run("collect", "--repo", self.repo, "--out", legacy, "--rubric", "atlas-v3")
        self.data = fill(legacy / "findings.json", lambda *_: "pass")
        self.data["findings"]["loop-single-test"]["basis"] = "sole_focused_check_and_diagnostic"
        self.fp.write_text(json.dumps(self.data))
        current = score()
        first = self.out / "new.json"
        first.write_text(json.dumps(current))
        self.data["schema"] = "agent-readiness/findings@1"
        self.fp.write_text(json.dumps(self.data))
        self.assertNotEqual(run("validate", "--findings", self.fp, check=False).returncode, 0)
        bad = run("score", "--findings", self.fp, "--out", self.out, "--lenient", check=False)
        self.assertNotEqual(bad.returncode, 0)
        self.assertEqual(len(self.lines()), 1)
        self.data["schema"] = "agent-readiness/findings@2"
        self.fp.write_text(json.dumps(self.data))
        self.assertNotEqual(run("validate", "--findings", self.fp, check=False).returncode, 0)
        findings = self.data["findings"]
        self.data.pop("snapshot")
        for f in findings.values():
            f.pop("observation", None)
        findings["ci-on-push"].pop("gate")
        for cid in (
            "x-obs-runbooks",
            "sec-sbom-provenance",
            "tests-integration-e2e",
            "x-ctx-architecture-doc",
            "x-quality-perf-guards",
        ):
            for key in ("basis", "basis_options", "verify"):
                findings[cid].pop(key)
        self.fp.write_text(json.dumps(self.data))
        previous = score()
        self.assertNotEqual(previous["rules"], current["rules"])
        self.assertNotIn("previous", previous)
        self.data["schema"] = "agent-readiness/findings@1"
        for f in self.data["findings"].values():
            for k in ("basis", "basis_options", "verify"):
                f.pop(k, None)
        self.fp.write_text(json.dumps(self.data))
        old = score()
        self.assertEqual(old["level"], current["level"])
        self.assertEqual(old["totals"], current["totals"])
        self.assertNotEqual(old["rules"], current["rules"])
        mixed = run("portfolio", first, self.out / "results.json", "--out", self.out, check=False)
        self.assertNotEqual(mixed.returncode, 0)
        self.assertIn("different assessment rules", mixed.stderr)
        self.assertNotIn("previous", old)
        self.assertNotEqual(previous["rules"], old["rules"])
        self.assertEqual(len(self.lines()), 3)

    def test_history_separates_scope_repository_and_access(self):
        result = self.out / "results.json"
        for n in range(4):
            if n == 1:
                self.data["apps"][0]["path"] = "other"
            elif n == 2:
                self.data["repo"]["remote"] = "https://example.org/other.git"
            elif n == 3:
                self.data["access"] = ["files", "forge"]
            observations_for_fixture(self.data)
            self.fp.write_text(json.dumps(self.data))
            run("score", "--findings", self.fp, "--out", self.out)
            self.assertEqual(len(self.lines()), n + 1)
            self.assertNotIn("previous", json.loads(result.read_text()))
            if not n:
                (self.out / "first.json").write_bytes(result.read_bytes())
        r = run("score", "--findings", self.fp, "--out", self.out, "--previous", self.out / "first.json", check=False)
        self.assertNotEqual(r.returncode, 0)

    def test_score_records_one_entry_per_repository_state(self):
        run("score", "--findings", self.fp, "--out", self.out)
        res = json.loads((self.out / "results.json").read_text(encoding="utf-8"))
        self.assertNotIn("previous", res)
        self.assertEqual(len(res["history"]), 1)
        run("score", "--findings", self.fp, "--out", self.out)
        self.assertEqual(len(self.lines()), 1)

    def test_assessor_shape_is_checked_before_scoring(self):
        for value in ("agent", [], {"model": ["two"]}):
            self.data["assessor"] = value
            self.fp.write_text(json.dumps(self.data))
            for args in (("validate",), ("score", "--out", self.out), ("score", "--out", self.out, "--lenient")):
                with self.subTest(value=value, args=args):
                    result = run(*args, "--findings", self.fp, check=False)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("assessor", result.stderr)
                    self.assertNotIn("Traceback", result.stderr)

    def test_changed_assessor_preserves_both_scores_and_warns(self):
        def score(agent, model, *args):
            data = json.loads(self.fp.read_text())
            data["assessor"] = {"agent": agent, "model": model}
            self.fp.write_text(json.dumps(data))
            return run("score", "--findings", self.fp, "--out", self.out, *args, check=False)

        result = self.out / "results.json"
        self.assertEqual(score("A", "one").returncode, 0)
        first = self.out / "first.json"
        first.write_bytes(result.read_bytes())
        self.later(self.data["repo"]["commit"], lambda cid: "fail" if cid == "tests-unit" else "pass")
        changed = score("A", "two", "--fail-on-regression")
        self.assertEqual(len(self.lines()), 2)
        self.assertEqual(changed.returncode, 3)
        self.assertIn("assessor", changed.stderr)
        res = json.loads(result.read_text())
        self.assertTrue(res["previous"]["assessor_changed"])
        res["previous"]["rate"] = None
        snapshot = self.out / "incomplete.json"
        snapshot.write_text(json.dumps(res))
        run("portfolio", snapshot, "--out", self.out / "portfolio")
        trend = (self.out / "portfolio" / "portfolio.md").read_text()
        self.assertIn("different assessor details", trend)
        self.assertNotIn("first assessment", trend)
        self.assertEqual([x["assessor"]["model"] for x in res["history"]], ["one", "two"])
        for lang, phrase in (("en", "agent or model"), ("fr", "agent ou le modèle")):
            run("render", "--results", result, "--out", self.out, "--formats", "md,html", "--lang", lang)
            self.assertIn(phrase, (self.out / "report.md").read_text())
        self.assertEqual(score("A", "two").returncode, 0)
        self.assertEqual(len(self.lines()), 2)
        self.assertEqual(score("B", "two").returncode, 0)
        self.assertEqual(len(self.lines()), 3)
        explicit = score("B", "one", "--previous", first, "--no-history")
        self.assertEqual(explicit.returncode, 0)
        self.assertIn("assessor", explicit.stderr)
        self.assertTrue(json.loads(result.read_text())["previous"]["assessor_changed"])
        self.assertEqual(len(self.lines()), 3)

    def test_trend_and_regression(self):
        run("score", "--findings", self.fp, "--out", self.out)
        self.later("b" * 40, lambda cid: "fail" if cid == "tests-unit" else "pass")
        r = run("score", "--findings", self.fp, "--out", self.out, "--fail-on-regression", check=False)
        self.assertEqual(r.returncode, 3)
        self.assertIn("tests-unit", r.stderr)
        res = json.loads((self.out / "results.json").read_text(encoding="utf-8"))
        self.assertEqual(res["previous"]["regressed"], ["tests-unit"])
        self.assertEqual(res["previous"]["level"], 5)
        self.assertFalse(res["previous"]["rules_changed"])
        self.assertTrue(any(p["id"] == "tests" for p in res["previous"]["pillars"]))
        self.assertEqual(len(res["history"]), 2)
        self.assertLess(res["history"][1]["rate"], res["history"][0]["rate"])
        self.assertEqual(len(self.lines()), 2)
        run("render", "--results", self.out / "results.json", "--out", self.out, "--formats", "md,html")
        md = (self.out / "report.md").read_text(encoding="utf-8")
        self.assertIn("### Assessment history", md)
        self.assertIn("Your level changed from 5 to 0.", md)
        self.assertIn("`tests-unit`", md)
        self.assertIn('"history"', (self.out / "report.html").read_text(encoding="utf-8"))
        h = run("history", "--out", self.out)
        self.assertEqual(len(h.stdout.strip().splitlines()), 3)
        pf = Path(self.tmp.name) / "pf"
        run("portfolio", self.out / "results.json", "--out", pf)
        self.assertRegex((pf / "portfolio.md").read_text(encoding="utf-8"), r"\| -\d+ points?, level was 5 \|")

    def test_other_rubric_is_not_compared_and_no_history_writes_nothing(self):
        run("score", "--findings", self.fp, "--out", self.out)
        self.later("c" * 40, lambda cid: "pass")
        previous = self.lines()[0]
        previous["rubric"] = "atlas-v2"
        (self.out / "history.jsonl").write_text(json.dumps(previous) + "\n")
        run("score", "--findings", self.fp, "--out", self.out)
        res = json.loads((self.out / "results.json").read_text(encoding="utf-8"))
        self.assertNotIn("previous", res)
        self.assertEqual(len(self.lines()), 2)
        other = Path(self.tmp.name) / "other"
        run("score", "--findings", self.fp, "--out", other, "--no-history")
        self.assertFalse((other / "history.jsonl").exists())


class HtmlTemplate(unittest.TestCase):
    """The report page uses design tokens only, so light, dark and print stay consistent."""

    def setUp(self):
        self.html = (ROOT / "skills" / "atlas-agent-readiness" / "assets" / "report.html").read_text(encoding="utf-8")
        self.css = embedded(self.html, r"<style>(.*?)</style>")
        self.js = embedded(self.html, r"<script>(.*?)</script>")

    def test_rules_use_tokens_only(self):
        css = re.sub(r"/\*.*?\*/", "", self.css, flags=re.S)
        css = re.sub(r":root[^{]*\{[^}]*\}", "", css)  # token blocks, light, dark, print and narrow screens
        css = re.sub(r"@media[^{]*\{", "{", css)          # breakpoints cannot use var()
        for pattern, what in ((r"#[0-9a-fA-F]{3,8}\b", "raw colour"), (r"rgba?\(|hsla?\(", "raw colour"),
                              (r"\d(px|rem)\b", "raw length"), (r"font-size:(?!var\()", "font size outside the scale"),
                              (r"font-weight:(?!var\()", "font weight outside the scale")):
            hits = re.findall(r"[^{};]*" + pattern + r"[^{};]*", css)
            self.assertEqual(hits, [], what)

    def test_scripts_set_custom_properties_only(self):
        for m in re.finditer(r"style=\"([^\"]*)", self.js):
            self.assertTrue(m.group(1).startswith("--"), m.group(0))
        for m in re.finditer(r"setAttribute\('style','([^']*)", self.js):
            self.assertTrue(m.group(1).startswith("--"), m.group(0))
        self.assertNotRegex(self.js, r"\.style\.(?!setProperty\('--)")

    def test_native_controls_are_replaced(self):
        self.assertIn("appearance:none", self.css)          # no native select arrow against the border
        self.assertIn("color-scheme:light dark", self.css)  # native popups follow the theme
        self.assertIn("::-webkit-details-marker{display:none}", self.css)


class Catalogue(unittest.TestCase):
    def test_guides_cover_the_exact_catalogue_without_redefining_english_rules(self):
        guides = json.loads((SCRIPT.parents[1] / "criteria/guide.json").read_text(encoding="utf-8"))
        self.assertEqual(set(guides), {c["id"] for c in CATALOGUE})
        for c in CATALOGUE:
            guide = guides[c["id"]]
            for lang in ("en", "fr"):
                expected = {"partial", "fail", "verify"}
                if lang == "fr":
                    expected.add("pass")
                    if c.get("na"):
                        expected.add("na")
                self.assertEqual(set(guide[lang]), expected, c["id"])
                self.assertTrue(all(isinstance(x, str) and x.strip() for x in guide[lang].values()))
                self.assertNotEqual(guide[lang]["partial"], guide[lang]["fail"])

    def test_catalogue_is_consistent(self):
        crit = ROOT / "skills" / "atlas-agent-readiness" / "criteria"
        signals = json.loads((crit / "signals.json").read_text(encoding="utf-8"))
        known = set(signals["signals"]) | set(signals["computed"])
        atlas = json.loads((crit / "atlas.json").read_text(encoding="utf-8"))["criteria"]
        self.assertEqual(len(atlas), 80)
        self.assertEqual([sum(c["level"] == n for c in atlas) for n in range(1, 6)], [5, 16, 22, 27, 10])
        self.assertEqual({c["id"] for c in atlas}, set(json.loads((crit / "guide.json").read_text())))
        self.assertEqual({c["pillar"] for c in atlas}, {p["id"] for p in json.loads((crit / "model.json").read_text())["pillars"]})
        for c in atlas:
            for key in ("id", "pillar", "level", "scope", "needs", "title", "question", "pass", "signals", "fix"):
                self.assertIn(key, c, c.get("id"))
            for lang in ("en", "fr"):
                self.assertTrue(c["title"][lang] and c["question"][lang], c["id"])
                self.assertTrue(c["fix"]["hint"][lang], c["id"])
                self.assertTrue(c["why"][lang], c["id"])
            self.assertIn(c["needs"], ("files", "exec", "forge", "external", "team"), c["id"])
            self.assertNotIn("effort", c["fix"])
            self.assertIn(c["fix"]["mode"], ("auto", "guided", "human"), c["id"])
            for s in c["signals"]:
                self.assertIn(s, known, "%s references unknown signal %s" % (c["id"], s))
        r = run("catalogue", "--lang", "fr")
        self.assertIn("# Criteria (80)", r.stdout)
        for topic, text in (("env-tool-versions", "Pourquoi c’est important pour un agent"), ("sec", "Sécurité en amont"),
                            ("3", "Niveau 3"), ("0", "Niveau 0")):
            self.assertIn(text, run("explain", topic, "--lang", "fr").stdout, topic)
        self.assertEqual(run("explain", "nope", check=False).returncode, 2)

    def test_criteria_name_outcomes_not_tools(self):
        # a criterion must still make sense when a tool is replaced; tool names only as examples
        crit = ROOT / "skills" / "atlas-agent-readiness" / "criteria"
        tools = re.compile(r"\b(npm|pnpm|yarn|pip|poetry|uv|Docker|Renovate|Dependabot|CodeQL|Semgrep|ESLint|Prettier|Ruff|"
                           r"mypy|pytest|Jest|Vitest|Playwright|Sentry|Datadog|Codecov|SonarQube|Husky|lefthook|mise|asdf|nvm|"
                           r"Terraform|Kubernetes|Jira|Linear|GitHub|GitLab)\b")
        for name in ("atlas.json",):
            for c in json.loads((crit / name).read_text(encoding="utf-8"))["criteria"]:
                for field in ("pass", "na"):
                    text = c.get(field) or ""
                    for m in tools.finditer(text):
                        before = text[:m.start()]
                        self.assertTrue(re.search(r"(for example|such as|e\.g\.|\()[^.]*$", before),
                                        "%s %s names %s outside an example" % (c["id"], field, m.group(0)))


if __name__ == "__main__":
    unittest.main()
