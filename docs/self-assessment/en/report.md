# agent-readiness: agent readiness

**Level 2 of 5, Locally verifiable.** The agent isolates a test and checks its fix before sharing code.

Overall score: 72% of the available points across 52 criteria. Level 3 (Guarded): 67% earned, 80% required. You need 4 more points. Prerequisite to verify: Agent permissions enforced by configuration.

Assessed by Hermes, self-assessment (gpt-6.3-astra) on 14 December 2026 at commit 7efd0f44fb. Profile: Atlas. Access: repository files, Git hosting service and command execution.

**Verification status**

- Setup: run locally
- Build or launch: run locally
- Behavior test: run locally
- Single test: run locally

Review the security findings before delegating.

## Next actions

These actions are not enough on their own. The criteria not verified at this level count too.

| Action | What to do | Who |
|---|---|---|
| One way to reach the threshold: Main branch protected `ci-branch-protection` | Consider requiring the existing tests and verify the effect on a trial pull request. Confirm that a pending test prevents a merge. | team or administrator |
| One way to reach the threshold: Secrets detected before commit `sec-secret-scanning` | Review a pre-push check and test it with a synthetic marker. A test push should reject a synthetic secret and accept a clean file. Check existing protections first. The agent can prepare a local check. Confirm whether the remote check blocks leaks and involve an administrator if permissions are missing. | agent with your input |
| One way to reach the threshold: Dependencies scanned, pinned and updated `sec-deps-scanned-pinned-updated` | Verify the update process on a real dependency change. | agent after approval |

Remaining checks for level 3: Agent permissions enforced by configuration (`sec-agent-permissions`, repository files), Tickets carry acceptance criteria (`ctx-ticket-acceptance`, external tools). If any of these checks fail, the plan may fall short.

## Compare scenarios

These projections assume the listed fixes work. Unverified criteria keep their current scores. Run the audit again to confirm your level.

### Partial plan: not enough to advance

Level unchanged (2). L3: 67% to 80%.

- Main branch protected
- Secrets detected before commit
- Dependencies scanned, pinned and updated

Ask your agent to explain a finding, check the evidence, propose a change on a branch or draft tickets. Choose the scope before any edits or publication.

## Levels

| Level | Name | Points | Threshold | Reached | Criteria |
|---|---|---|---|---|---|
| 1 | Runnable (2 from files, 3 run locally) | 100% | 80% | yes | 5 |
| 2 | Locally verifiable (1 from files, 10 run locally) | 91% | 80% | yes | 15 |
| 3 | Guarded (10 from files, 2 run locally, 1 from CI, 2 unconfirmed) | 67% | 80% | no, provisional | 20 |
| 4 | Fast and observable (5 from files, 6 run locally, 1 from CI) | 71% | 80% | no | 20 |
| 5 | Self-maintaining (6 from files, 2 run locally, 1 unconfirmed) | 44% | 80% | no | 10 |

## Pillars

| Pillar | Points | Pass | Partial | Fail | Not applicable | Not verified |
|---|---|---|---|---|---|---|
| Reproducible environment | 100% | 4 | 0 | 0 | 4 | 0 |
| Local feedback loop | 83% | 5 | 0 | 1 | 1 | 0 |
| Tests | 75% | 3 | 0 | 1 | 1 | 0 |
| Code quality and architecture | 75% | 2 | 2 | 0 | 1 | 0 |
| Shift-left security | 62% | 4 | 2 | 1 | 2 | 1 |
| Continuous integration and delivery | 58% | 2 | 3 | 1 | 1 | 0 |
| Documentation and context | 83% | 7 | 1 | 0 | 2 | 1 |
| Observability | 100% | 3 | 0 | 0 | 5 | 0 |
| Governance and review | 30% | 0 | 3 | 1 | 0 | 1 |
| Tickets and task discovery | 67% | 2 | 0 | 1 | 0 | 0 |
| Production feedback | n/a | 0 | 0 | 0 | 1 | 0 |

## Other actions

Every other failed or partial criterion, grouped by level.

### Level 2 (2 actions)

| Action | What to do | Who |
|---|---|---|
| Local quality checks `quality-linter` | Check for undefined variables in the reader with a failing fixture. | agent after approval |
| Strict static typing `quality-strict-types` | Type the scoring inputs and check that invalid types fail. | agent with your input |

### Level 3 (2 actions)

| Action | What to do | Who |
|---|---|---|
| Small PRs `ci-small-prs` | Separate refactoring from behavior changes and inspect the next sample. | team or administrator |
| Risk-based review policy `gov-risk-based-review` | Compare the policy with review records for sensitive changes. | team or administrator |

### Level 4 (5 actions)

| Action | What to do | Who |
|---|---|---|
| Flaky tests tracked `tests-flaky-tracked` | Track repeat failures by test and record the fix. | agent with your input |
| SBOM and provenance `sec-sbom-provenance` | Verify both documents against the same archive digest before publishing. Check that the signature is valid and the inventory describes this ZIP. | agent after approval |
| Rollback is simple and routine `ci-rollback` | Record the outcome of the next actual recovery. | team or administrator |
| Automated release notes and publishing `ci-release-automation` | Check a proposed version and changelog against the merged changes. | agent after approval |
| API documentation generated from code `ctx-api-docs-generated` | Compare the documented options with the CLI help in both languages. | agent after approval |

### Level 5 (5 actions)

| Action | What to do | Who |
|---|---|---|
| Maintenance agents `gov-maintenance-agents` | Pilot one bounded maintenance task and review its proposed changes. | agent with your input |
| Agent hooks run fast checks `x-loop-agent-hooks` | If needed, review a proposed stop hook and test it in isolation. | agent after approval |
| Tickets can be handed to an agent `x-tasks-agent-dispatch` | Define a human-approved handoff and test it on a synthetic issue. | agent with your input |
| Agent PRs identifiable, same review policy `gov-agent-prs-identified` | Use a consistent authorship marker and compare review requirements. | agent with your input |
| Readiness measured over time `gov-readiness-tracked` | Keep comparable assessments and verify that a regression is reported. | agent after approval |

## Every criterion

### Reproducible environment (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Compatible tool versions `env-tool-versions` | 1 | Pass | The guide specifies Python, Git, Node.js with npm and uv. (from files) Evidence: CONTRIBUTING.md · pyproject.toml |
| Reproducible dependencies `env-deps-locked` | 1 | Pass | Contributor tools use a locked environment. The skill needs no third-party packages. (run locally) Evidence: uv.lock · npm run setup |
| One-command setup `env-one-command-setup` | 2 | Pass | One command prepares the local checks. No environment variables are required. (run locally) Evidence: package.json · npm run setup |
| Agent environment isolated from production `env-isolated-from-prod` | 3 | Not applicable | The CLI has no production environment to connect to. |
| Recreate the environment `env-devcontainer` | 2 | Pass | The guide covers the base tools and the separate browser setup. (run locally) Evidence: CONTRIBUTING.md |
| Local stand-ins for external services `env-local-service-doubles` | 3 | Not applicable | Tests need no network services. |
| Local services start with one command `x-env-local-services` | 2 | Not applicable | There are no services to start. |
| Database schema and migrations versioned `x-env-db-schema` | 2 | Not applicable | The skill uses no database. |

### Local feedback loop (83%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Build or run the project `loop-task-runner` | 1 | Pass | A single command runs the local checks and tests. (run locally) Evidence: package.json · npm run check |
| Same commands locally and in CI `loop-ci-local-parity` | 2 | Pass | The same unittest discovery command passed locally and in CI on three Python versions. (run locally) Evidence: .github/workflows/ci.yml · PR #21 |
| Focused behavior check `loop-single-test` | 2 | Pass | The documented command ran just the discovery test and passed. (run locally) Evidence: python3 -m unittest tests.test_readiness.Monorepo.test_apps_discovered |
| Fast local checks `loop-pre-commit-hooks` | 2 | Pass | The documented pre-merge command runs the fast checks without installing a hook. (run locally) Evidence: AGENTS.md · npm run quick |
| Full local check under 10 minutes `loop-full-check-under-10min` | 4 | Pass | The full local check passed in 20.3 seconds with tools installed. Browser tests run separately. (run locally) Evidence: npm run check · Linux x86_64 · Python 3.14.9 |
| Monorepo orchestration and build cache `x-loop-monorepo-orchestration` | 4 | Not applicable | The repository ships a single skill. |
| Agent hooks run fast checks `x-loop-agent-hooks` | 5 | Fail | No versioned hook runs checks at the end of an agent session. (from files) Evidence: AGENTS.md · .claude-plugin/ |

### Tests (75%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local behavior check `tests-unit` | 1 | Pass | The 88 tests cover scoring and prerequisites without live services. Three contributor checks also passed. (run locally) Evidence: tests/test_readiness.py · npm run check |
| Integration or end-to-end tests `tests-integration-e2e` | 3 | Pass | The CI suite exercises the CLI from collection to rendering. Six separate browser runs passed locally. (run locally) Evidence: tests/test_readiness.py · PR #21 · npm run reports |
| Contract tests `tests-contract` | 3 | Not applicable | There are no service boundaries to test. |
| Flaky tests tracked `tests-flaky-tracked` | 4 | Fail | The guide covers intermittent failures but there is no record of how often they occur. (from files) Evidence: tests/ · maintainers/operations.md |
| Tests isolated and parallelisable `x-tests-isolation` | 2 | Pass | All 43 scenarios passed in shuffled order using temporary directories. (run locally) Evidence: tests/test_readiness.py · Monorepo · seed 404 |

### Code quality and architecture (75%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local quality checks `quality-linter` | 2 | Partial | Ruff checks Python. Node checks only the syntax of the embedded JavaScript. (run locally) Evidence: tools/check_changes.py · npm run quick |
| Automatic formatting `quality-formatter` | 2 | Pass | The local check enforces formatting for new Python files and edited ranges. (run locally) Evidence: tools/check_changes.py · ruff format --check |
| Strict static typing `quality-strict-types` | 2 | Partial | Warnings fail the check, but some function boundaries lack annotations. (run locally) Evidence: pyproject.toml · ty check --error-on-warning |
| Architecture rules enforced `quality-arch-rules` | 4 | Not applicable | The CLI is a single module with no service layers. |
| Performance regressions caught by tooling `x-quality-perf-guards` | 4 | Pass | CI enforces a 512 KiB limit on each standalone Acme report. (run locally) Evidence: tests/test_distribution.py · PR #21 |

### Shift-left security (62%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Secrets detected before commit `sec-secret-scanning` | 3 | Partial | The local scan is part of an explicit command. It does not run automatically before a push. (from files) Evidence: CONTRIBUTING.md · tools/check_changes.py |
| SAST on every PR `sec-sast` | 4 | Pass | Cisco Skill Scanner ran on the release contents. Medium and higher findings fail the job. (from files) Evidence: .github/workflows/skill-scan.yml · PR #21 |
| Dependencies scanned, pinned and updated `sec-deps-scanned-pinned-updated` | 3 | Partial | Actions use commit hashes. The sample shows no automated dependency update cycle. (from files) Evidence: .github/workflows/ci.yml · uv.lock |
| Agent permissions enforced by configuration `sec-agent-permissions` | 3 | Not verified | The written policy does not establish which operations the agent host actually permits. (from files) Evidence: SECURITY.md |
| SBOM and provenance `sec-sbom-provenance` | 4 | Fail | The release includes a ZIP and checksum, but no software bill of materials or signed provenance. (from files) Evidence: .github/workflows/release.yml · v0.18.0 |
| Local files kept out of Git `sec-gitignore` | 2 | Pass | No tracked file matched the ignore rules. (run locally) Evidence: .gitignore · git ls-files -ci --exclude-standard |
| Logs scrubbed of secrets and personal data `sec-log-scrubbing` | 3 | Not applicable | There is no centralized log stream. |
| Secrets come from a manager `x-sec-secrets-management` | 2 | Not applicable | Local tests require no credentials. |
| CI workflows hardened `x-sec-ci-hardening` | 3 | Pass | Workflows scope permissions by task. The offline zizmor check passed. (run locally) Evidence: .github/workflows/ · npm run quick |
| Personal data handling documented `x-sec-personal-data` | 3 | Pass | The sharing tests check that private strings stay out of public exports. (from files) Evidence: SECURITY.md · tests/test_readiness.py |

### Continuous integration and delivery (58%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Checks on merged changes `ci-on-push` | 3 | Pass | Tests passed on all 20 pull request heads before merge. This records what ran, not what GitHub required. (from CI) Evidence: GitHub · PR #2–#21 · ci.yml |
| CI verdict under 10 minutes `ci-under-10min` | 4 | Pass | Median time from the first check starting to the last finishing was 30.5 seconds. (from CI) Evidence: GitHub · PR #2–#21 |
| Main branch protected `ci-branch-protection` | 3 | Fail | Passing tests before each observed merge did not make them a required merge condition. (from files) Evidence: GitHub · main |
| Small PRs `ci-small-prs` | 3 | Partial | Seven changes added over 400 lines, excluding generated examples and the lockfile. (from files) Evidence: git diff --numstat · PR #2–#21 |
| Rollback is simple and routine `ci-rollback` | 4 | Partial | The documented recovery drill restored a local copy. No public release was rolled back. (run locally) Evidence: maintainers/operations.md · v0.15.4 |
| Automated release notes and publishing `ci-release-automation` | 4 | Partial | A tag triggers packaging and publication. Version numbers and release notes are edited by hand. (from files) Evidence: .github/workflows/release.yml |
| Preview environment per PR `x-ci-preview-envs` | 4 | Not applicable | Acme is a static example, not a deployed service. |

### Documentation and context (83%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Accessible setup and verification guide `ctx-readme-commands` | 1 | Pass | Installation and test commands are documented. (from files) Evidence: README.md · CONTRIBUTING.md |
| Short agent instruction file `ctx-agent-instructions` | 2 | Pass | The guide names a focused test and warns that a file match is not a verdict. (from files) Evidence: AGENTS.md · npm run check |
| Tickets carry acceptance criteria `ctx-ticket-acceptance` | 3 | Not verified | Templates exist, but no accepted issues were available to assess. (from files) Evidence: .github/ISSUE_TEMPLATE/ |
| Architecture decision records `ctx-adr` | 3 | Pass | The decision explains why the skill works offline. (from files) Evidence: maintainers/decisions/001-offline-skill.md |
| Stale documentation detected automatically `ctx-doc-freshness-check` | 5 | Pass | CI checks relative links in contributor and skill documentation. (run locally) Evidence: tests/test_distribution.py · test_local_references |
| Team skills versioned with an owner `ctx-team-skills` | 5 | Pass | The manifest names the owner and points to the single plugin. (from files) Evidence: .claude-plugin/marketplace.json |
| API documentation generated from code `ctx-api-docs-generated` | 4 | Partial | The CLI generates help text, but the checks cover only part of the command reference. (run locally) Evidence: readiness.py --help · tests/test_distribution.py |
| One instruction source for every agent `x-ctx-multi-agent-instructions` | 2 | Not applicable | Contributors use one set of instructions. |
| Component-level instructions `x-ctx-nested-instructions` | 3 | Not applicable | A single application needs no nested guides. |
| Architecture overview `x-ctx-architecture-doc` | 3 | Pass | The map links the installers, catalogue, scoring code, renderer and package boundaries. (from files) Evidence: maintainers/architecture.md |
| Instruction file validated automatically `x-ctx-instructions-validated` | 5 | Pass | The suite checks paths and actually runs the focused test from AGENTS.md. (run locally) Evidence: tests/test_distribution.py · test_guide_commands |

### Observability (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Structured logs readable locally `obs-structured-logs` | 4 | Not applicable | The CLI prints messages directly to the user. |
| Traces and metrics in development `obs-traces-metrics-dev` | 4 | Not applicable | There is no server process to instrument. |
| App runnable and drivable locally `obs-run-locally` | 4 | Pass | The CLI reported 0.18.0 and identified one application. (run locally) Evidence: readiness.py --version · collect |
| Errors grouped and tracked with context `obs-error-tracking` | 4 | Not applicable | There is no client telemetry. |
| Health endpoint and alerts `obs-health-alerts` | 4 | Not applicable | There is no running service to monitor. |
| Runbooks `x-obs-runbooks` | 4 | Pass | The guide covers failed checks, release verification and local recovery. (from files) Evidence: maintainers/operations.md |
| Deployments visible in telemetry `x-obs-deploy-markers` | 4 | Not applicable | The CLI is installed locally, not deployed to a service. |
| Reproducing a failure `obs-reproduce-failure` | 4 | Pass | The same regression test failed on v0.15.3 and passed on v0.15.4. (run locally) Evidence: maintainers/operations.md · test_briefs_and_tickets_keep_evidence_out_of_instructions |

### Governance and review (30%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Agent PRs identifiable, same review policy `gov-agent-prs-identified` | 5 | Partial | Mentions of agent tools in descriptions do not reliably establish authorship. (from files) Evidence: .github/pull_request_template.md · PR #2–#21 |
| Maintenance agents `gov-maintenance-agents` | 5 | Fail | No recurring agent maintenance task was identified in the sample. (from files) Evidence: .github/workflows/ · PR #2–#21 |
| Readiness measured over time `gov-readiness-tracked` | 5 | Partial | The comparison command is documented but runs manually. (from files) Evidence: maintainers/operations.md |
| Risk-based review policy `gov-risk-based-review` | 3 | Partial | The review policy distinguishes sensitive changes. Enforcement is incomplete. (from files) Evidence: CONTRIBUTING.md |
| Outcomes of agent work `x-gov-agent-usage-measured` | 5 | Not verified | Tool mentions do not measure the outcomes of agent work. (from files) Evidence: GitHub · PR #2–#21 |

### Tickets and task discovery (67%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Issue templates `tasks-issue-templates` | 3 | Pass | Bug reports ask for steps and expected behavior. (from files) Evidence: .github/ISSUE_TEMPLATE/ |
| PR template `tasks-pr-template` | 3 | Pass | The template asks for checks and results. (from files) Evidence: .github/pull_request_template.md |
| Tickets can be handed to an agent `x-tasks-agent-dispatch` | 5 | Fail | No issue-to-agent handoff is configured. (from files) Evidence: .github/ISSUE_TEMPLATE/ · .github/workflows/ |

### Production feedback

| Criterion | Level | Status | Finding |
|---|---|---|---|
| New errors open a ticket `product-error-to-ticket` | 5 | Not applicable | The offline skill has no automatic error reporting service. |

## Method

### Points

A pass earns 2 points, a partial result earns 1 and a failure earns 0. Inapplicable criteria are excluded; unverified criteria score zero.

### Levels

Each level requires at least 80% of its available points, all its prerequisites and every lower level.

### Required

Each application must meet its own prerequisites. Shared prerequisites apply once per repository.

### Assessment

A coding agent assessed the repository. Check the evidence before acting on a result. The Atlas AI SDLC scale (sdlc.edebost.com, CC BY 4.0) is a proposal, not a standard.

[Agent Readiness](https://github.com/deboste/agent-readiness) 0.18.0. [Atlas AI SDLC](https://sdlc.edebost.com/en/foundations/) (CC BY 4.0)
