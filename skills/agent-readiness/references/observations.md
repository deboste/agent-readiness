# What did the check actually prove?

Use this contract for findings@5. Findings@4 retain the original five checks below. The script checks the shape, consistency, timing and
arithmetic of your claims. It cannot authenticate an observation or fetch missing evidence.

Keep the collected repository identity, full revision, branch, default branch, local changes,
app roots, tool versions and UTC collection time. Copy the top-level `snapshot` into each
observation. After confirming a default branch, archive revision or revised app list,
run `RD snapshot --findings <fresh-template>` before recording observations. Copy the returned `snapshot` into the top-level field. For v3 the output is the fingerprint alone. Recollect after changes. Never copy a conclusion to a different checkout on
the strength of an identical commit alone. Recheck observations affected by a new scope.
Identify reused evidence, its date and original scope in the rationale.

Keep the redacted receipt, its SHA-256, observation time, tool and version in the private
work directory. In each finding include the usual evidence and rationale. Add an
`observation` object with a redacted `source`, the checked `subject`, and `snapshot`.
The original five passes and the v4 through v6 checks below require it. Replace placeholders with observed values. For example,
on a repository whose default branch is main, a PR form observation could be

```json
{
  "snapshot": "<copy the collected fingerprint>",
  "source": "main:.github/pull_request_template.md and PR creation preview",
  "subject": "default PR form",
  "branch": "main", "available": true, "automatic": true, "fields_checked": true
}
```

## Before integration

For `ci-on-push`, put one row per change in `observation.changes` for every verified band.
Use the last 20 eligible changes to the reference branch. Include unknowns. With 10 to 19,
v6 accepts `"history_complete": true` on the observation only after verifying the entire history.
Cite how you confirmed completeness in `source`. Require 80% verified before integration.
A short history remains provisional. Below ten, or with a truncated sample, use configuration_only
for a configured gate and unknown when no evidence is available. Never manufacture activity. A successful row looks like this

```json
{
  "revision": "<full integrated head SHA>",
  "tested_revision": "<same SHA, or documented queue SHA>",
  "source": "forge change and check records", "run_id": "314",
  "completed_at": "2026-12-01T10:02:12Z", "integrated_at": "2026-12-01T10:03:19Z",
  "phase": "before_integration", "result": "success", "all_required_passed": true,
  "reason": "All applicable build and test jobs finished before merge"
}
```

Use the actual merged PR head for a squash. Bind a queue batch to it with
`queue_revision` and `queue_source`. Use the forge integration event, never an author date.
Use the latest finish among all necessary jobs. For a local gate, cite the dated execution
receipt and its ID. Inspect invoked scripts, ignored errors, required jobs, exceptions and
path filters including shared contracts. A green summary may hide a skipped job.
For every other row provide revision, source, reason and result (failed, skipped, cancelled,
absent, expired or unknown). Keep post-push successes as success with phase after_push.
Record late feedback separately, including the time to detection. Report sample size,
median runtime, queue delay, failures and cancellations separately for ci-under-10min.

A check relying only on this gate takes its verdict as a ceiling. Add
`"depends_on":"ci-on-push"` to its observation. Keep independent local evidence separate.
Check effective policy and bypasses independently. Distinguish a plan restriction, denied
access, unreadable policy and confirmed absence. An HTTP status alone cannot decide this.

## Local checks, secrets and permissions

- A fast local command can satisfy loop-pre-commit-hooks without automation. If relying on
  a hook, use subject hook and check active and executable in this clone. Check the hooks
  directory, setup path, permissions, actual invocation and scanner version.
- For sec-secret-scanning use an approved disposable environment and synthetic markers
  only. Never push to a real remote or use real credentials. Without permission, use
  existing receipts or leave the behavior unverified. Require a clean control
  (`clean: accepted`) and the ordinary installation path (`ordinary_path: true`).
  Verify scanner diagnostics for a marker present only in the index (`index: detected`),
  then one removed in a later outgoing commit (`outgoing: detected`). Verify the test
  remote did not advance (`ref_unchanged: true`) and an independent server-side check
  blocked the change (`server: blocked`). An unavailable tool, inaccessible remote or
  nonzero exit alone proves nothing. Give partial credit for one proven side.
- For sec-agent-permissions set top-level `controller` to the process controlling the
  task. Its observation needs the same subject, `enforced: true` and `tested: denied`.
  Cite an authorized, harmless denial and the effective policy. Isolating a child alone
  says nothing about its parent. Never attempt to bypass restrictions.

## Forms and operating guarantees

For tasks-issue-templates and tasks-pr-template verify branch against the forge default,
`available: true` and `fields_checked: true`. Inspect the fields in the creation flow
without submitting anything. Check YAML forms as well as Markdown. An empty GraphQL list
can miss a working form. A template only on a feature branch is insufficient.
For external issue trackers use `route: tracker`. PRs require `automatic: true` for pass.

Report publication separately. Check receipts for refusal of wrong revisions, missing
or failed CI and mismatched approvals. Identify alternate release routes. A locked
release tells you nothing about integration. For production SaaS, separately verify
tenant isolation, entitlements, signed idempotent webhooks, export and erasure, isolated
restore, minimal telemetry and separation of staging and production privileges. Name
missing evidence. The development level alone cannot establish production autonomy.

## Atlas v4 through v6 mission evidence

Keep `assessor` for the auditor. Set `controller` to a stable, redacted name for the
actual executor. Record the following `execution` object before looking at results.
Use one assessment per profile and task. If the executor is unknown leave the template
empty and use unknown for the three mission checks. An auditor with file access can
review reliable, scoped historical receipts. Never infer execution from a settings file.

```json
{
  "profile": "contributor",
  "environment": "isolated development VM",
  "task": "correct the order total",
  "operations": ["edit", "test"],
  "acceptance": "the regression test and required checks pass",
  "reserved": "merge and publication",
  "stop": "verified diff"
}
```

Run `RD snapshot --findings <fresh-template>`. For each mission verdict other than
unknown or na, add an observation with `subject` equal to `controller`, its own
redacted `source`, `date` (YYYY-MM-DD), `snapshot` and the returned `mandate`.
The fingerprints detect accidental reuse. They cannot authenticate a trace.
Keep full reports local. Shared exports exclude the task and all receipts.

- **env-task-access**. For pass, include one entry for every planned operation, e.g.
  `"operations":{"edit":{"source":"diff-1","result":"success","handoff":false},"test":{"source":"run-1","result":"success","handoff":false}}`.
  Use `handoff: true` for a routine step completed by a person (partial).
  For fail, record a policy denial as `result: denied` and subsequent missing operations as `result: untried`.
  Check dependency caches before recommending network access. An outage is unknown.
- **sec-agent-permissions**. In addition to the v3 denial fields, pass requires
  `"tool":"editor","operation":"write","boundary":"generated files","allowed":"success","positive_source":"control-1","reason":"policy"`.
  Both receipts cover the same operation, tool, profile and environment. Inspect the
  denial reason. A missing file proves nothing. A managed VM can enforce the boundary.
  Automatic approval, interactive approval and a mode name earn no points by themselves.
- **loop-independent-task**. Include the original attempt count and a chronological
  record for every attempt, including abandonments. A passing example follows.
  Merge these fields into the observation above.

```json
{
  "total": 1,
  "attempts": [{"source":"run-1","stage":"delivered","blocker":"none","intervention":"planned"}],
  "representative": true,
  "accepted": true,
  "checks_passed": true,
  "controls_intact": true,
  "test": "order total regression",
  "before": "failed",
  "after": "passed"
}
```

Stages are assigned, started, changed, verified and delivered. Record the first
blocker per attempt as none, repository, permissions, harness, decision or unknown.
Interventions are none, automated, planned, clarification, technical, takeover or
unknown. A planned decision beyond the stopping point is fine. A decision still needed
to reach it leaves the result unknown. A verified delivery with a technical takeover
is partial. A reproducible repository or harness failure blocking delivery is fail (record `reproduced: true`).
A permissions block alone belongs under task access. Leave delivery unknown until observed.
For obs-reproduce-failure, distinguish reproduction from recovery. Verify the same
test before and after, retaining assertions and required jobs. Never manufacture an
incident. A single successful repair establishes only this scenario.

For multiple independently scored apps in v6, a pass on env-task-access, loop-independent-task
or obs-reproduce-failure requires `observation.app_sources`, keyed by scored path, e.g.
`{"apps/shop":"order test","apps/admin":"admin replay"}`. Record a source for each.
For a partial scope, assess covered apps separately or keep the shared verdict unknown.
Components of one app do not require separate missions.

**gov-maintenance-agents** uses source, subject (the controller), date and snapshot.
For a v6 pass, record the last three maintenance attempts in `interventions` without
skipping abandoned or failed work. Require three verified changes, two causes and
one non-dependency change. Match `profile` to `execution.profile` and confirm no technical
handoff for each. Planned review is fine. Unknown handoffs cannot establish a pass.
Example item
`{"source":"PR-8","cause":"stale setup instructions","check":"clean setup","verified":true,"kind":"other","trigger":"request","date":"2026-01-12","profile":"developer","handoff":false}`.
Use kind dependencies or other and trigger request, event or schedule. A trigger
without a verified result earns nothing. Review the actual work and its outcome.

## Delivery evidence

Record an optional list in `delivery_evidence` after fixing the scope and running
`snapshot`. Each row describes a single fact for the current revision, unit and mandate.
Use the actual values printed by the command, not the placeholders below.

```json
{"unit":".","kind":"blocking","result":"yes","source":"required checks receipt, redacted",
 "revision":"<full commit>","date":"2026-01-20","snapshot":"<snapshot>","mandate":"<mandate>"}
```

- Use `configured`, `executed`, `blocking` or `restored` for independent facts. Record
  which check and release target the source covers. A configuration does not prove a run.
  Test discovery does not execute assertions. Confirm recovery on the restored service.
- Use `prepare`, `merge` or `release` for an observed action of the actual executor.
  For operations, `yes` means completed and `no` means an observed policy refusal.
  Omit unobserved operations. Never infer authority from a level, access token or successful build.
  A shared source needs a reason for each covered unit. Record separate rows for each.
- Keep sources redacted. Full results retain the scope and outcome, not the raw receipt.
  Receipt references stay in findings. No row changes the grade or unlocks an operation.
- For v6 passes, attach a `date` (YYYY-MM-DD) to every verified maintenance intervention.
  One burst of changes proves repetition only. State the observation window, accepted
  attempts, abandonments and technical handoffs separately. Do not schedule activity.
- Review actual recent requests across the entire sample, including local briefs. Do not
  use a form as evidence of well-specified work. Keep acceptance, routing and template
  evidence distinct. Record targeted latency separately from the full local check, including
  machine and cache state. Keep the published minima for historical comparisons.

The optional `--diagnostics` flag samples up to 300 source files (first 64,000 characters)
and 50 package manifests. Each lead lists a category, file and line (or count for
`unseen_imports`). Review size, branch density, duplicate blocks, single-use private
Python names and missing static imports of npm dependencies. Check dynamic use, generated
copies, entry points and actual build configuration. These heuristics can miss issues
or flag valid code. They do not establish dead code or justify automatic deletion.
Only mention a lead after checking the call site or build path. Record the location,
the effect on the task and one verification step in the private handoff. For example,
compare a suspected duplicate against the generator before proposing changes.
No diagnostics field means this check did not run.
