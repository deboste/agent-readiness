# Access beyond files

Each level of access is opt-in. Add the ones you used to the `access` list at the top of
`findings.json`; the report prints it.

## forge: read-only forge data

Use the CLI that matches the remote (`repo.forge` in `evidence.json`). Only `GET` calls. Never
change a setting, a label, a rule or a ticket during the assessment. If the CLI is missing,
not authenticated, or refuses for lack of permission, mark the criteria `unknown` and say which
permission is missing. A refusal that says the feature is not available on the plan settles the
answer: the feature is off, so the criterion is `fail` (quote the message as evidence).

Name the repository explicitly (`gh … -R owner/repo`, `gh api repos/owner/repo/…`) so the
calls work from any directory. When the machine has several forge hosts, select the host of the
remote (`GH_HOST=github.com gh …`).

A criterion whose `needs` is `external` can be answered with `forge` when the forge is the
team's tool for it (tickets in GitHub Issues).

Find out where tickets live before judging any ticket criterion. When the forge holds no ticket,
or only tickets opened by bots (a dependency dashboard), the team may track work elsewhere.
Until a file, the instructions or the user names the tracker, every criterion about the tracker
is `unknown`, not `fail`: `ctx-ticket-acceptance`, `tasks-issue-templates`, `tasks-labels`,
`tasks-backlog-health`, `x-tasks-agent-dispatch`. Judge them together, with the same status. With
a public tracker and a private one, see "Open-source repositories" in assessment.md. Two
exceptions: issue templates versioned in the repository are judged as they are, and labels
defined on the forge but never used are a lead, not a verdict. `tasks-pr-template` is about pull
requests, which do live on the forge: judge it as usual.

Each row names the fact to read; the commands are examples. CLIs and APIs change their flags
and fields: check `--help` or the API docs before trusting a failing call, and use the current
equivalent. Save every answer you use under `<out>/work/forge/` (one file per call), so the
evidence can cite it and a later run can compare.

What a token without admin rights cannot see: a `404` on a protection endpoint, a `null`
field (`security_and_analysis`, `bypass_actors`) or a `401` means "not visible", never "off".
Use the public endpoint that shows the same fact, or mark the part `unknown` (see the rule on
criteria with several requirements in assessment.md).

Configuration that lives in another repository (a reusable workflow `uses: owner/repo/...@ref`,
a CI `include: project:`, a release config `from_url`, organisation-wide `.github` defaults) is
part of this repository's setup. So are checks that come from the organisation (required
workflows, forge apps): list the check names on a recent change and trace each unknown one to
its source (`actions/runs/ID` gives the workflow path). The `remote_config` signal points at it. With `forge`, read it
with the same read-only calls and say so; when it is private or out of reach, the part it
settles is `unknown`.

GitHub (`gh`, or the REST API):

| Criterion | Fact and example call | Read |
|---|---|---|
| gate (`ci-on-push`) | the last 20 changes from `git log --first-parent`; for each, its pull request (`repos/{o}/{r}/commits/SHA/pulls`, then `merge_commit_sha` to confirm) and its checks (`gh pr view N --json statusCheckRollup,body` or `repos/{o}/{r}/commits/SHA/check-runs`). With a merge queue, one call covers all: `gh run list --workflow <file> --event merge_group --json headSha,conclusion` | See "The gate" in assessment.md. `statusCheckRollup` keeps superseded runs and the pull request's own run: read the latest run, on the queue when there is one. Ask for 30 pull requests at a time at most: larger `--json` answers can fail. |
| `ci-branch-protection` | `repos/{o}/{r}/branches/<default>` (classic protection: `protected`, required checks, enforcement level) and `repos/{o}/{r}/rules/branches/<default>` (rulesets: required checks, merge queue, review rules, Copilot review) | Read both and merge them: rulesets do not appear in the first, which then shows "off". Who may bypass, force push and deletion blocked. `branches/<default>/protection` needs admin: its 404 proves nothing. Classic protection keeps no dates. A merge commit of the history missing from `git log` means a force push. `reviewDecision` is null when reviews are not required. |
| `ci-under-10min`, `tests-flaky-tracked` | runs of the required workflows: `gh run list --workflow <file> --limit 60 --json conclusion,startedAt,updatedAt,event,attempt,status` | See "Measures" in assessment.md: time the required checks, not whole workflows. Cancelled runs are common (`cancel-in-progress`): ask for 100 runs to get 20 successful ones. Attempts above 1 hint at flaky jobs, except after `action_required` (an approval for an outside contributor). Checks from apps (a hosting provider) are not in this list: read their duration on a pull request. |
| `ci-small-prs` | `gh pr list --state merged --base <default> --limit 30 --json number,files` gives per-file sizes in one call; else `repos/{o}/{r}/pulls/N/files --paginate`, or `git diff --numstat SHA^1 SHA` for a squash or direct commit | Changed lines without lockfiles and generated files. With and without bot changes. A numbered series of small requests is fine. On a partial clone `git diff` downloads blobs: prefer the API then. |
| `ci-trunk-daily`, `gov-agent-prs-identified` | `gh pr list --state merged --base <default> --limit 40 --json number,createdAt,mergedAt,author,labels,reviewDecision,body` | Branch lifetime and merge days, team and outside authors apart. Agent markers (trailers, labels, bot authors of agent tools) and whether those changes got the same review. |
| `tasks-labels`, `tasks-backlog-health`, `ctx-ticket-acceptance` | `gh label list --limit 500`, `gh issue list --state open --limit 50` twice: newest, and `--search "sort:updated-asc"` | Label families; share of unlabelled tickets; the oldest open tickets; acceptance criteria in a sample of ten the team took. |
| `sec-secret-scanning`, `sec-sast`, `sec-deps-scanned-pinned-updated`, `x-ci-automated-pr-review` | `repos/{o}/{r} --jq .security_and_analysis` (admin only), else check runs on a recent change (`commits/SHA/check-runs`) | Secret scanning and push protection; code scanning, dependency scanning and review bots that run as forge apps, with no file in the repository. |
| `x-ci-deploy-automated`, `x-ci-preview-envs` | `repos/{o}/{r}/deployments?per_page=20` and the checks of a recent pull request | Deployments and previews made by a forge integration, with no file. |
| `x-gov-community-files` | `repos/{o}/{r}/community/profile` | Includes some organisation defaults (the PR template), not all: read `repos/{org}/.github/contents/.github` for issue templates and policies. |
| `gov-maintenance-agents`, `x-tasks-agent-dispatch` | `gh pr list --state all --limit 40 --json author,title,labels`, `gh run list --event dynamic` | Requests opened by bots or agents on a schedule; tickets handed to an agent; agent runs started from the forge. `dynamic` also lists CodeQL default setup and other forge features: read the workflow name. |
| `repo` | `repos/{o}/{r}` | `is_template`, `archived`, default branch. A template: see the not-applicable guide in assessment.md. |

GitLab (`glab`, or the REST API `https://<host>/api/v4/projects/<url-encoded path>`). The API
answers most reads of a public project without a token; with `glab`, `glab api` takes the same paths:

| Criterion | Path | Read |
|---|---|---|
| gate | `repository/commits/:sha/merge_requests`, `merge_requests/:iid/pipelines` | Merge commits name `!N` in `See merge request`. The merge train or merged-results pipeline is the one that gates. |
| `ci-branch-protection` | `protected_branches/<default>`, `repository/branches/<default>` | Push and merge levels, force push, code owner approval. Merge trains are a merge queue. Approval rules, push rules and "pipelines must succeed" need a token: `unknown` without one. |
| `ci-small-prs`, `ci-trunk-daily`, `gov-agent-prs-identified` | `merge_requests?state=merged&target_branch=<default>&order_by=merged_at&sort=desc&per_page=40`, `merge_requests/:iid/diffs` | Size, lifetime, authors and labels. Merge commits carry `Reviewed-by` and `Co-authored-by` trailers: those are in the files. |
| `ci-under-10min`, `tests-flaky-tracked` | `pipelines?source=merge_request_event&status=success&per_page=40`, then `pipelines/:id` and `pipelines/:id/jobs?include_retried=true` | `duration` on the single pipeline; retried jobs appear twice. |
| tickets | `issues?state=opened&per_page=50` (newest, then `order_by=updated_at&sort=asc`), `issues_statistics` | Labels from the tickets themselves; `labels` may need a token. GitLab Issues is the tracker unless a file names another; `Closes #N` in merge commits confirms it. |

Azure DevOps (`az repos policy list`, `az pipelines runs list`, `az repos pr list --status completed`).
Other forges: use their API read-only if the user gives you a way in; otherwise `unknown`.

Thresholds: CI median under 10 minutes passes, 10 to 20 is partial. At most 4 of 20 changes
over about 400 changed lines passes. A branch lifetime around one day or less passes, a
few days is partial. These are guides; state the measured number in the evidence.

## exec: run the repository's own commands

Purpose: prove that install, lint, type check and tests work, and time them
(`env-one-command-setup`, `loop-single-test`, `loop-full-check-under-10min`, `tests-unit`,
`x-tests-isolation`, `obs-run-locally`, `x-loop-vcs-cli`).

- Run only commands the repository documents: task runner targets, README, instruction file, CI steps.
- Never run deploy, publish, release, migration against a non-local database, or anything that needs a production secret.
- Running an install changes the working tree's ignored folders. Say so before the first command if the user did not already ask for `exec`.
- Give each command a time limit (ten minutes by default) and stop it when it passes the limit. A timeout is evidence.
- Do not fix anything in this phase. A failing command is a finding.
- Record for each command: the command, the exit code, the duration, one line of result.
- Starting the app (`obs-run-locally`): start it, check it answers, stop it. Drive the user interface only when a browser tool is available.

## external: tickets, observability, analytics

Use the MCP tools or CLIs available in the session, read-only: ticket tracker (Jira, Linear,
GitHub or GitLab issues), observability (errors, alerts, dashboards), product analytics, flags.

- `ctx-ticket-acceptance`: read ten recent tickets of the project.
- `obs-dora-metrics`, `x-obs-deploy-markers`: look for a delivery dashboard and release tags in telemetry.
- `product-error-to-ticket`: check the error tracker's ticket integration and one recent auto-created ticket.
- `obs-error-tracking`, `obs-health-alerts`: confirm that events and alert rules exist for this service.

Ask which project or workspace maps to the repository if it is not obvious. No tool available:
`unknown`, with the tool that would answer.

## interview: team practices

Some criteria describe how the team works; no file proves them. With `interview`, ask the
user in one round, in their language, and accept "I don't know" (keep `unknown`).

- Where does the team track its work (tool and project)? This settles the ticket criteria above.
- `env-isolated-from-prod`: Can development credentials reach production systems or real user data?
- `ci-rollback`: When did the team last roll back, and how?
- `gov-ai-policy`: Is there a written AI usage policy, and where?
- `gov-risk-based-review`: Which changes merge on a green pipeline, which need a person?
- `gov-engineers-in-ops`: Do engineers of all levels take part in incidents and operations?
- `gov-engineers-explain`: Can authors explain the changes they merge, agent-written included?
- `obs-agents-read-prod`: Do agents have read-only access to production logs and metrics?
- `x-sec-personal-data`: Does the app handle personal data, and where are the handling rules?
- `x-gov-agent-usage-measured`: Is agent usage (sessions, cost, outcome) measured and reviewed?

Record the answer as evidence: `Stated by the team on 2026-01-15: …`. An answer is a
statement, not a proof; say so in the rationale.
