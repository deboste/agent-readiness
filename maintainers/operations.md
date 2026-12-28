# Verify, diagnose and recover

## Verify protection on main

Check the [active rules](https://github.com/deboste/agent-readiness/rules) and
the [contribution policy](../CONTRIBUTING.md#contribution-rules) after changing
a workflow name or a merge setting. Use a read-only check from the repository:

```bash
gh api repos/deboste/agent-readiness/rules/branches/main
gh api repos/deboste/agent-readiness --jq '{allow_rebase_merge,allow_squash_merge,allow_merge_commit}'
```

Expect a PR with resolved threads, a current base, linear history and no force
pushes or deletion. Only `allow_rebase_merge` should be true. The pull request
rule on `main` must also set `allowed_merge_methods` to `["rebase"]`.
See the [six required checks](../CONTRIBUTING.md#what-the-six-pull-request-checks-do)
for the exact GitHub Actions names and the purpose of each job.
No actor bypasses the rules. Routine changes
can be self-reviewed. If renaming a check, publish the replacement alongside the
old name, require the new check once it passes, then retire the old one.

The conventions job checks PR metadata and commits, including edits and forks.
A contributor can push a topic branch from a clone without hooks. Use **Rebase
and merge** only. Each commit message becomes part of the history on `main`.
For a rejected branch or commit, fix the name or reword the commits locally.
Coordinate a history rewrite with anyone sharing the branch. Never rewrite main.

## A check failed

Keep the first failure. Record the commit, OS, Python version, exact command and the
smallest **synthetic** input in a [bug report](../.github/ISSUE_TEMPLATE/bug.yml).
Run the named test alone and in the suite. If results disagree, vary the order and inspect
shared files, clocks and Git settings. Link the issue, first failure and successful replay;
a retry is not a fix. Keep a failing regression test until the cause is understood.

For an optional two-run diagnostic on a clean checkout, use
`python3 tools/repeat_test.py tests.test_readiness.Monorepo.test_apps_discovered`
with the affected test name. It prints both runs and returns a failure if either fails.
Save the output privately. For a confirmed intermittent test, track the cause and the
fix together. If temporarily isolated, record who owns it and the condition for restoring it.
Do not treat a successful retry as clearance to merge.

For example, the brief and ticket used to disagree on multiline input. To reproduce it
from a clone with release tags, use a fresh temporary directory for each run:

```bash
case=tests.test_readiness.Monorepo.test_briefs_and_tickets_keep_evidence_out_of_instructions
for tag in v0.15.3 v0.15.4; do
  dir=$(mktemp -d) || exit 1
  git archive v0.15.4 tests | tar -x -C "$dir"
  git archive "$tag" skills | tar -x -C "$dir"
  (cd "$dir" && python3 -m unittest "$case")
done
```

Replayed on 2026-12-14 with Python 3.14: the ticket body equality assertion failed on
v0.15.3 and passed on v0.15.4. The test comes from the fixed tag in both runs.

For stale examples, run `python3 tools/make_example.py --check` first. Review the input
stories, rebuild with `python3 tools/make_example.py`, then inspect exactly which criteria,
levels and actions changed. A rebuild alone is not evidence that a score is correct.

## Check a release or recover a previous installation

Before tagging, follow [the release checklist](../CONTRIBUTING.md#release). If publication
stops, inspect the run for that tag and the existing assets before retrying. Do not move a
tag or overwrite an archive. If a published version is defective, revert the offending
change on a branch, run the checks and publish a new patch version. GitHub Pages follows
`main`, not the tag. Verify the English and French readers separately.

To restore the CLI locally, download the ZIP and checksum from the same known-good
[release](https://github.com/deboste/agent-readiness/releases) into a fresh directory.
Never extract over a live installation or an audit directory. On Linux:

```bash
sha256sum -c agent-readiness.zip.sha256 && unzip -q agent-readiness.zip || exit 1
python3 -I -S agent-readiness/scripts/readiness.py --version
python3 -I -S agent-readiness/scripts/readiness.py explain loop-single-test --lang fr
```

Stop on an error or version mismatch. On macOS use `shasum -a 256 -c` instead.
Point the agent at the verified copy, restart it and try a disposable checkout with a new
output directory. Retain the previous copy until the check succeeds. A checksum proves
integrity against the downloaded list, not publisher identity. The v0.15.4 ZIP passed this
local recovery drill on 2026-12-14; no public release was rolled back.

On 2026-12-25 a local drill restored both package names from v0.21.0 and v0.20.0
into separate temporary directories. Checksums and package sources matched each tag.
Both CLIs reported the expected version and explained the same criterion. Both rendered
the French example with its assessed level and eleven radar axes. Release attestations
verified for v0.21.0. The v0.20.0 workflow predates attestations. No public version changed.

## Compare two audits of this repository

When changing the assessment rules, collect again on a clean revision, review all findings
and compare with a private baseline made with the same scope, access and rubric. Use the same
assessor when possible. Keep each run outside the checkout. With `before` and `after` set
to the two private output directories:

```bash
python3 skills/atlas-agent-readiness/scripts/readiness.py validate --findings "$after/work/findings.json"
python3 skills/atlas-agent-readiness/scripts/readiness.py score --findings "$after/work/findings.json" --previous "$before/results.json" --out "$after" --fail-on-regression
```

Exit 3 means a counted criterion lost points. Inspect the old and new evidence before
attributing the change to code. Never use Acme or the previous findings as a fresh audit.

## Refresh the public self-assessment

After a significant release, assess its clean tag with the released skill. Check local runs and
read-only GitHub evidence, including the last 20 changes. Keep the working files private.
Prepare both languages separately using only reviewed public references and newly written
explanations. Rescore them and compare every verdict, prerequisite and total to the private run.
Do not publish internal reports, raw findings, history or forge responses. Inspect the embedded
HTML data as well as the visible text before approval.

After reviewing both public reports, generate this repository’s badges with
`python3 -I tools/public_badges.py`. Keep the rubric version in the dated reports.
The short labels require confirmed levels. Keep the full provisional label for an inconclusive run.
Update `docs/self-assessment/{en,fr}/`, previews, README links, alt text and revision together.
Verify both languages on Pages after merge. Keep Acme separate from this dated snapshot.

## Verify release attestations

Starting with the first release built by the attestation workflow, download both
ZIPs, checksums and inventories into a new directory. Check the hashes, then
verify each ZIP against the expected repository and release workflow.

```bash
set -e
repo=deboste/agent-readiness
for name in atlas-agent-readiness agent-readiness; do
  sha256sum -c "$name.zip.sha256"
  gh attestation verify "$name.zip" --repo "$repo" --signer-workflow "$repo/.github/workflows/release.yml"
  gh attestation verify "$name.zip" --repo "$repo" --signer-workflow "$repo/.github/workflows/release.yml" \
    --predicate-type https://cyclonedx.org/bom
done
```

Check the source revision against the reviewed tag. Compare the signed predicate
with the downloaded inventory before relying on it. Each inventory covers files
in one ZIP and the archive hash. The Python interpreter and developer tools
are external to the package. Stop on any mismatch. Retain the last verified version.

## Solo maintainer review

Use the following commands when they would change a decision. They run locally on demand.
They add no merge checks, external requests, background jobs or steps for skill users.

- Before merging, `python3 tools/review.py --diff origin/main HEAD` lists sensitive paths in
  the committed diff, including deletions and both sides of renames. Check the actual hunks.
  An edit to help text can share a file with scoring. A path alone cannot approve or reject a PR.
  Keep routine corrections automatic. For a change to scoring, access, export privacy or publishing,
  check the affected boundary and record the test and any risk accepted in the PR. Seek a separate
  review when available. Self-review is not independent review. Required checks still apply.
- At a release, pass the private results of the comparison above to
  `python3 tools/review.py --assessment "$after/results.json"`. If the scope changed, start a new
  baseline. For a drop, record the cause, decision and closure evidence in a private JSON object
  keyed by criterion ID. Pass it with `--decisions "$after/decisions.json"` to see outstanding
  decisions. An explanation never restores a point.
- When evaluating agent work, keep a private JSON array outside Git, one row per assignment.
  An example row is `{"id":"guide","status":"open","handoffs":false,"planned":false,"evidence":"task note"}`.
  Change the status to `accepted` or `abandoned` at the agreed stopping point. Flag technical takeovers
  separately from planned decisions. Include work that never became a PR. Run
  `python3 tools/review.py --missions "$after/missions.json"` to count each category. Record one
  decision the evidence supports, then check its effect next time. Keep user data and transcripts out.
- Use the PR description for small requests. For a real issue, include a reproduction or test,
  an expected outcome and what must stay unchanged. Split independent changes when each can be
  reviewed and reverted alone. Keep a fix, its tests and both package names together.
