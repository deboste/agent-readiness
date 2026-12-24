# What did the check actually prove?

Use this contract for findings@4. The script checks the shape, consistency, timing and
arithmetic of your claims. It cannot authenticate an observation or fetch missing evidence.

Keep the collected repository identity, full revision, branch, default branch, local changes,
app roots, tool versions and UTC collection time. Copy the top-level `snapshot` into each
observation. After confirming a default branch, archive revision or revised app list,
run `RD snapshot --findings <fresh-template>` before recording observations. Copy its
output into the top-level snapshot. Recollect after changes. Never copy a conclusion to a different checkout on
the strength of an identical commit alone. Recheck observations affected by a new scope.
Identify reused evidence, its date and original scope in the rationale.

Keep the redacted receipt, its SHA-256, observation time, tool and version in the private
work directory. In each finding include the usual evidence and rationale. Add an
`observation` object with a redacted `source`, the checked `subject`, and `snapshot`.
The five passes below require it. Replace placeholders with observed values. For example,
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
Use the last 20 eligible changes to the reference branch. Include unknowns. With fewer,
record the real sample, use configuration_only for a configured gate and report a
provisional result. Never manufacture activity. A successful row looks like this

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
