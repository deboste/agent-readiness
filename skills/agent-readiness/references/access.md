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
`tasks-backlog-health`, `x-tasks-agent-dispatch`. Judge them together, with the same status. Two
exceptions: issue templates versioned in the repository are judged as they are, and labels
defined on the forge but never used are a lead, not a verdict. `tasks-pr-template` is about pull
requests, which do live on the forge: judge it as usual.

GitHub (`gh`). When the gate is local, the forge also settles `ci-on-push`: it maps the last 20
changes on the default branch to their pull requests and gives their bodies (see "The gate" in
assessment.md for the list of changes and how to read each report).


| Criterion | Command | Read |
|---|---|---|
| `ci-branch-protection` | `gh api repos/{owner}/{repo}/rules/branches/<default>` then `gh api repos/{owner}/{repo}/branches/<default>/protection` | Required checks, pull request rule, direct push blocked. The second call needs admin rights; a 404 means classic protection is off. |
| `ci-under-10min`, `tests-flaky-tracked` | `gh run list --branch <default> --limit 40 --json workflowName,conclusion,createdAt,updatedAt,event,attempt` | Median duration of successful runs of the required workflows. Attempts above 1 hint at flaky jobs. |
| `ci-small-prs`, `ci-trunk-daily`, `gov-agent-prs-identified` | `gh pr list --state merged --limit 40 --json number,title,additions,deletions,changedFiles,createdAt,mergedAt,author,labels,reviewDecision` | Median size, branch lifetime, merges per working day, agent markers, whether agent PRs got the same review. |
| `ci-small-prs` with direct commits | the same 20 changes as the gate: `gh api repos/{owner}/{repo}/pulls/N/files --paginate` for a pull request, `git show --numstat SHA` for a direct commit | Changed lines per change, lockfiles and generated files left out. Direct commits count like pull requests. |
| `tasks-labels`, `tasks-backlog-health`, `ctx-ticket-acceptance` | `gh label list --limit 100 --json name,description` and `gh issue list --state open --limit 50 --json number,title,labels,createdAt,updatedAt,body` | Label families; share of unlabelled or stale tickets; acceptance criteria in a sample of ten. |
| `sec-secret-scanning` | `gh api repos/{owner}/{repo} --jq .security_and_analysis` | Secret scanning and push protection status. |
| `gov-maintenance-agents`, `x-tasks-agent-dispatch` | `gh pr list --state all --limit 40 --json author,title,labels` | PRs opened by bots or agents on a schedule; tickets handed to an agent. |

GitLab (`glab`): `glab api projects/:fullpath/protected_branches`, `glab ci list`,
`glab mr list --merged`, `glab api projects/:fullpath/labels`, `glab issue list`.
Azure DevOps (`az repos policy list`, `az pipelines runs list`, `az repos pr list --status completed`).
Flags vary between CLI versions: check `--help` before trusting a failing call.
Other forges: use their API read-only if the user gives you a way in; otherwise `unknown`.

Thresholds: CI median under 10 minutes passes, 10 to 20 is partial. A median merged PR
under about 400 changed lines passes. A branch lifetime around one day or less passes, a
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
