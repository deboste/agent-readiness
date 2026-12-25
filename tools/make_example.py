#!/usr/bin/env python3
"""Rebuild the example report of a fictional monorepo, in English and French.

    python3 tools/make_example.py

Writes docs/examples/acme/<lang>/report.md and report.html. The findings come from
tools/example/story_<lang>.py; earlier assessments build the history shown in the report.
"""

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "tools" / "example"))
import test_readiness as t  # noqa: E402


CASES = {
    "env-tool-versions": "runtime_and_required_tools_specified",
    "env-deps-locked": "reproducible_install",
    "loop-single-test": "documented_target_and_diagnostic",
    "ctx-agent-instructions": "commands_and_project_pitfalls",
    "sec-agent-permissions": "confirmed_unrestricted",
    "sec-secret-scanning": "local_and_blocking_remote",
    "ci-on-push": "configuration_only",
    "ci-branch-protection": "all_required_rules_enforced",
    "x-obs-runbooks": "no_operating_procedures",
    "x-ctx-architecture-doc": "missing_or_stale_map",
    "sec-sbom-provenance": "neither_release_output",
    "x-quality-perf-guards": "no_guard",
}
EARLIER_CASES = {
    "env-tool-versions": "toolchain_unspecified",
    "loop-single-test": "selectable_but_undocumented",
    "ctx-agent-instructions": "absent_or_empty",
    "sec-secret-scanning": "neither_present",
    "ci-branch-protection": "checks_confirmed_optional",
}


def build(lang, work, check):
    story = __import__("story_" + lang)
    out = work / lang
    repo = out / "acme"
    repo.mkdir(parents=True)
    t.make_repo(repo, t.MONOREPO)
    r = out / "r"
    t.run("collect", "--repo", repo, "--out", r)
    d = json.loads((r / "findings.json").read_text(encoding="utf-8"))
    d["repo"]["commit"] = (
        "7c3e9a14b2d58f06e1a4c9b7d3f2e8a5c6b1d0f9"  # same commit in both languages and in the screenshots
    )
    d["repo"]["path"] = "acme"  # stable history key, independent of the temporary directory
    d["access"] = ["files", "exec", "forge"]
    d["assessor"] = {"agent": "Claude Code", "model": "claude-opus-5-5"}

    def put(cid, e, v):
        if cid == "tests-integration-e2e":
            e["basis"] = "main_paths_in_gate" if v[0] == "pass" else "some_paths_covered"
        elif cid in CASES:
            e["basis"] = CASES[cid]
        e["status"], e["rationale"], e["evidence"] = v[0], v[1], v[2]
        if len(v) > 3:
            e["fix"] = v[3]

    missing = sorted(set(d["findings"]) - set(story.STORY))
    assert not missing, missing
    for cid, f in d["findings"].items():
        v = story.STORY[cid]
        if cid in story.ACTIONS:
            f["fix"], f["verify"] = story.ACTIONS[cid]
        elif cid == "ci-on-push":
            f.update(investigate=True, gate="ci.yml", verify=story.VERIFY[cid])
        elif cid == "sec-agent-permissions":
            f.update(
                verify=story.VERIFY[cid],
                priority="risk",
                mode="guided",
                impact=(
                    "L’agent peut modifier le code généré malgré l’interdiction dans AGENTS.md."
                    if lang == "fr"
                    else "The agent can still edit generated code despite the rule in AGENTS.md."
                ),
            )
        elif cid == "env-one-command-setup":
            f.update(
                priority="autonomy",
                mode="guided",
                unlocks=["env-devcontainer", "tests-integration-e2e"],
                impact=(
                    "Installer uniquement l’application web ne suffit pas pour tester une commande de bout en bout : il faut aussi installer l’API."
                    if lang == "fr"
                    else "End-to-end order tests need the API as well as the web app."
                ),
            )
        elif cid == "quality-linter":
            f.update(mode="auto", fix=v["api"][3])
        if "apps" in f:
            for path, e in f["apps"].items():
                put(cid, e, v[path.split("/")[-1]] if isinstance(v, dict) else v)
                if cid in ("tests-unit", "loop-single-test"):
                    e["proof"] = "run"
        else:
            put(cid, f, v)

    def example_observations(data):
        t.observations_for_fixture(data)
        data["controller"] = "Acme"
        plan = data["execution"]
        if lang == "fr":
            plan.update(
                profile="contributeur",
                environment="copie isolée",
                task="corriger le total de commande",
                stop="correctif vérifié",
            )
        import runpy

        mandate = runpy.run_path(str(t.SCRIPT.with_name("observations.py")))["mandate"](data)
        for cid in ("env-task-access", "sec-agent-permissions", "loop-independent-task"):
            obs = data["findings"][cid].get("observation")
            if obs:
                obs.update(subject="Acme", mandate=mandate)

    example_observations(d)
    (r / "findings.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    hist, tmp = r / "history.jsonl", out / "tmp"
    tmp.mkdir()
    for date, sha, then in story.EARLIER:
        o = json.loads(json.dumps(d))
        o["repo"]["commit"] = sha + "0" * 33
        example_observations(o)
        for cid, st in then.items():
            f = o["findings"][cid]
            for e in f["apps"].values() if "apps" in f else [f]:
                if e["status"] != "na":
                    e["status"] = st
                    if cid in EARLIER_CASES:
                        e["basis"] = EARLIER_CASES[cid]
                        f["fix"], f["verify"] = story.EARLIER_ACTIONS[cid]
                    e["evidence"] = e["evidence"] or "x"
        (tmp / "findings.json").write_text(json.dumps(o), encoding="utf-8")
        t.run(
            "score",
            "--repo",
            repo,
            "--findings",
            tmp / "findings.json",
            "--out",
            tmp,
            "--history",
            hist,
            "--lang",
            lang,
        )
        rows = [json.loads(x) for x in hist.read_text().splitlines()]
        rows[-1]["generated"] = date + "T09:00:00+02:00"
        hist.write_text("".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) + "\n" for x in rows))
    t.run("score", "--repo", repo, "--findings", r / "findings.json", "--out", r, "--lang", lang)
    results = r / "results.json"
    report = json.loads(results.read_text(encoding="utf-8"))
    report["generated"] = report["history"][-1]["generated"] = "2026-12-14T09:00:00+00:00"
    results.write_text(json.dumps(report), encoding="utf-8")
    t.run("render", "--results", results, "--out", r, "--formats", "md,html")
    dest = ROOT / "docs" / "examples" / "acme" / lang
    if not check:
        dest.mkdir(parents=True, exist_ok=True)
    for name in ("report.md", "report.html"):
        if check:
            if (r / name).read_bytes() != (dest / name).read_bytes():
                sys.exit(f"Stale {lang}/{name}. Run python3 tools/make_example.py and review the diff.")
        else:
            shutil.copy(r / name, dest / name)
    print("verified" if check else "wrote", dest.relative_to(ROOT))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare without updating the published examples")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as w:
        for lang in ("en", "fr"):
            build(lang, Path(w), args.check)
