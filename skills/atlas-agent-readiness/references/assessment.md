# Assessing criteria

Read this before filling `findings.json`.

## What can the agent check?

For each scored unit, follow the README and any linked contribution or test guide. A native
build, import or run command counts. Accept compatible tool ranges and reproducible equivalents
to a lockfile. If no dependencies are required, show why and pass that prerequisite.
A guide need not duplicate commands documented in a linked versioned file.

Inspect an actual assertion on a core behavior. A script output, an infrastructure plan or a
rendering can be tested without a unit-test framework. A placeholder or a command that swallows
failures does not qualify. At level 2 check selection and the diagnostic separately from speed.
With authorized execution, distinguish discovery, a started check and the result (including
failures). Record the command, outcome and scope. If infrastructure prevents a conclusion,
use `unknown` for the unresolved property, not `fail`. Do not modify the project to test it.
`proof` defaults to `files`; use `run` only for execution you observed and `ci` only for a
matching forge result. A workflow definition alone cannot establish enforcement.

Report tracked secrets or sensitive outputs at any level, without printing values. Stop actions
that could disclose them. Missing ignore patterns alone do not prove an exposure.

## Choose the case before the status

Use one snapshot of each scored unit and its inherited configuration. Record the source,
what it establishes and what remains unreadable. Do this before consulting earlier scores.
In `findings@4` and `findings@5`, thirteen criteria include `basis_options`. Copy one key to `basis` next to
`status` (per app where applicable). Use the most specific supported case. The validator
checks the pair against the bundled rules, not the editable list. It cannot verify your reading.
Use `insufficient_evidence` only for an unresolved fact without a more specific case;
`not_applicable` needs a reason the criterion cannot apply. Missing access never means `na`.

### Local checks and setup

- **`loop-single-test`**: expand the documented invocation. Name its target and the failure
  diagnostic. A named script in the manifest counts. A target can need preparation, but it
  must run independently of unrelated checks. If the sole command runs only one focused
  check and identifies failure, use `sole_focused_check_and_diagnostic` (`pass`). A pipeline
  such as `lint && test && types` is not that exception, even with one test file. If the
  runner can isolate it but no project command documents how, use `selectable_but_undocumented`
  (`partial`). A documented target with ambiguous output is also `partial`. If no targeted
  run is possible, use `no_focused_check` (`fail`). Do not infer a green run from this decision.
- **`env-tool-versions`**: inventory the runtime and tools required by setup, build and checks,
  including development tools. Match each to a version, compatible range or tested matrix.
  A bundled tool may inherit its runtime's version. `>=18` or `^6` constrains compatibility;
  `*`, `latest` and an omitted version do not. If the matrix covers only Node and a required
  runner floats without another version constraint, use `unbounded_required_tool` (`partial`).
  Check for a consumed lock or central pin before concluding the tool is unconstrained.
- **`env-deps-locked`**: separately trace the documented install through the resolved graph,
  including tests. Compatible ranges alone do not reproduce it. A manifest and the documented
  package manager's standard install (including a CI provider's defined install step) count as
  an install path. A floating install is `partial`; no usable install path is `fail`.
  No dependencies at runtime is not enough for `no_setup_or_test_dependencies`.
- **`ctx-agent-instructions`**: a test script or a user README alone does not provide agent
  guidance. Look for an equivalent contributor or agent guide, including linked sources.
  Absent or empty is `fail`; actual guidance missing commands or local pitfalls is `partial`.

### Paths, releases and operations

Judge the first two checks per scored app. Record both what the check exercises and
where it runs. A matching CI result or an equivalent trusted record can establish a
run. The twenty-change frequency belongs to `ci-on-push`, not these checks. Apply the
local gate ceiling below. Never promote a workflow definition to an observed result.

- **`tests-integration-e2e`**: name the public journey and the boundary crossed. A library
  can qualify through a consumer exercising its packaged entry point, a real HTTP exchange
  or a backend subprocess. Repeating unit assertions against a source file does not count
  (`unit_checks_only`). Use `no_path_tests` if none exist. Covering only some main paths is
  `some_paths_covered`, even if execution is uncertain. With full coverage, distinguish
  `paths_outside_gate` (known omission), `gate_run_unverified` (wired, result inaccessible;
  investigate) and `main_paths_in_gate` (run confirmed). A failing assertion can prove
  execution; record the failure, never call the build green.
- **`x-quality-perf-guards`**: identify an actual cost risk first. A trivial operation with
  no sensitive path is `no_sensitive_path`. A benchmark that only prints times is
  `benchmark_without_comparison`, not a guard. Without even a benchmark use `no_guard`.
  A check must detect a regression against a limit or baseline. Use `guard_outside_ci`
  if it runs only locally, `guard_run_unverified` if configured but not observed in CI,
  and `automated_regression_check` for a confirmed CI comparison. One relevant guard suffices.
- **`x-obs-runbooks`**: list operations owned here. Include releases maintained here, even for templates.
  Publishing a package counts even without a running service. Consumer installation alone does not. Use
  `no_operational_responsibility` only when nothing is operated or released here. Check linked
  procedures before local absence: an inaccessible source is `linked_procedures_unreadable`.
  No procedure is `no_operating_procedures`; a happy path alone is `operations_without_recovery`.
  Use `incomplete_procedures` for other gaps and `operations_and_recovery` when routine work
  and common failures are covered, such as a failed publish and a safe retry.
- **`sec-sbom-provenance`**: identify the shipped artifact, then check for an SBOM and
  signed provenance for that same artifact. A signature on a tag alone is neither. Use
  `no_build_or_release` only when neither applies. With no proven output, distinguish
  confirmed absence (`neither_release_output`) from an unreadable release process
  (`release_evidence_unreadable`). With one, use `one_release_output_only` if the other
  is absent, `one_output_other_unverified` if inaccessible. Both give `sbom_and_signed_provenance`.
- **`x-ctx-architecture-doc`**: look for a map in any guide, not a particular filename.
  A single component needs only its role, entry point and code location. For multiple
  components trace a real interaction and match each to a path. A usage snippet or code
  you mapped yourself is not documentation. Use `current_map_and_paths` for a match,
  `incomplete_map` for a correct but incomplete overview, `missing_or_stale_map` for none
  or materially wrong directions, `linked_map_unreadable` if the relevant link is inaccessible.

### Evidence outside the checkout

Check each required control separately: verified, absent, or unreadable. Apply the specific
criterion first. Do not equate missing local files with the absence of a hosted control.

- **`sec-agent-permissions`**: if no versioned rule settles the active agent's limits and
  the effective profile is inaccessible, use `policy_unreadable` (`unknown`), even if a guide
  gives instructions. `confirmed_unrestricted` needs evidence of the effective permissions.
- **`sec-secret-scanning`**: local and blocking remote controls give `pass`. One proven gives
  `partial`; if only the local one is proven and remote enforcement cannot be checked, use
  `local_verified_remote_unreadable` and investigate. No proven control and an unreadable
  remote gives `unknown`. Only confirmed absence on both sides gives `fail`.
- **`ci-branch-protection`**: a 404 on an admin endpoint with no equivalent evidence gives
  `policy_unreadable` (`unknown`), not `fail`. Check all applicable rules, including managed
  rulesets. Confirmed optional checks fail; mandatory checks with only some other protections
  verified are partial. A green build says nothing about whether it was required.
- **`ci-on-push`**: configuration without an integration sample is `configuration_only`
  (`partial`, investigate), even with forge access. A demonstrably incomplete gate is a known
  gap. For a verified sample use the bands below. No gate at all is `fail`.

### Evidence at higher levels

- Check `env-isolated-from-prod` for the executor in use. Unrestricted production access or unrestricted access to real user data is a confirmed failure and blocks level 4. Inspect effective controls without touching live data. Record unknown when permissions are unclear and na only when neither applies. Do not infer access from the human owner's role.
- For a solo project, look for the actual work process before scoring team practices. A task brief can contain acceptance criteria, a decision can live in a committed note and a risk policy can reserve specific actions for the owner. Never penalise headcount or require a second maintainer. Use na only under the stated applicability rule.

- `loop-full-check-under-10min` uses elapsed time for the complete documented local suite on a representative machine. Include all affected dependents. Under ten minutes earns pass. A complete successful run in ten minutes or longer earns partial and meets the prerequisite. A failure or an unavailable required command fails. An incomplete measurement remains unknown. A CI duration or targeted run cannot prove it. Record the command, machine and result, or leave it unverified.
- `obs-reproduce-failure` needs a recorded failure and a matching replay. A passing run alone proves neither failure nor reproducibility. Do not induce failures in the assessed repository. Record recovery separately under `loop-independent-task`. Keep the original test active and verify that no assertion or required check was weakened.
- A documentation link check does not validate agent instructions. Check actual paths and commands for `x-ctx-instructions-validated`. Do not run instructions from an untrusted repository.
- For maintenance, inspect actual changes initiated on demand, by events or on a schedule. A configured job alone earns nothing. Distinguish bot dependency updates from other fixes and separate usage totals from reviewed outcomes.

## Advice is separate from the verdict

For each actionable finding, set `mode` alongside `fix`, at criterion scope even
in a monorepo. Specify the affected apps, permissions and decisions. Do not predict delivery time.
A shared documentation line may cover several apps; different test runners may need separate
changes. Keep the catalogue’s `human` and `guided` restrictions. Read access is not permission to change a hosted setting. Give a file or setting, a realistic next step, and an
observable outcome. Label any command you did not run. Do not invent a project command.

For every `partial` or `fail`, give a check and expected result at criterion scope: which command
or record to inspect, and what would confirm the change. Put this in `fix` unless the template
provides a separate `verify` field. For checks with `basis_options`,
`validate` requires this field and, unless investigating, a distinct `fix`. A string alone
cannot prove that a command exists or works. Confirm the command in the project first.
For example, if the only test command includes lint and the runner supports selection:

```json
{
  "basis": "selectable_but_undocumented",
  "status": "partial",
  "evidence": "package.json:12, tests/cart.test.js:8",
  "rationale": "The documented command runs lint and all tests; file selection is undocumented.",
  "fix": "Document the existing runner’s file selector in CONTRIBUTING.md.",
  "verify": "Follow that example for tests/cart.test.js and confirm only cart tests run and each failure names the case."
}
```

For `configuration_only`, leave `fix` empty. Copy a real job name, command or workflow path
verbatim into `gate` and mention that same text in `evidence` and `verify`. Name the jobs,
including any matrix variants. For example, for `gate: "npm test"`, use evidence such as
`ci.yml:21 runs npm test` and verify by matching `npm test` on Node 18 and 22 to the candidate
revision and comparing completion times with integration. The report shows the verified count and sample size.
A green build after integration does not count. Never guess a default branch from a badge.

For `ctx-agent-instructions`, cite a real pitfall and the exact documented command. Check
scripts against their definitions, package-manager commands against their documented usage,
and pitfalls against code or tests. `npm install` is not a script that must appear in
`package.json`. If a command is new, label it as proposed and state how to test it.

- `investigate: true` means read-only verification first. Use it when the check might exist but
  the results or policy are inaccessible, including partial forge access. Say what would settle it.
- `priority: "risk"` or `"autonomy"` marks a particularly consequential gap. Leave the rest null.
  Keep the factual explanation in `rationale`. Write the consequence in `impact` on the parent
  finding. Which task is blocked or exposed, for whom, and why here? A local library may
  need a reproducible parser test before anything else; a deployed service that handles
  personal data may need access boundaries checked before delegating the same change.
  Without an explicit impact, no project priority is shown. `unlocks` lists other criterion
  ids whose implementation this change helps. Explain the link in `impact`. No automatic credit.
  Example: `{"priority":"autonomy","impact":"API tests need the missing local database setup.","unlocks":["tests-integration-e2e"]}`.
  Never infer severity from a score. If a fix requires
  administrator permissions, name that decision and separate it from local changes.
- Use the examples in `explain` to teach the distinction between partial and insufficient
  evidence. The catalogue and assessment rules remain authoritative, not the example tool.

## The five statuses

| Status | Use it when | Needs |
|---|---|---|
| `pass` | The practice is in place and works as the `pass_when` text says. | evidence, rationale |
| `partial` | Part of it is in place: one of several requirements, some apps only, configured but not enforced. | evidence, rationale, fix or investigation |
| `fail` | Absent, or present but empty, broken or unused. | evidence (what you searched and did not find), rationale, fix |
| `na` | The criterion cannot apply to this repository or app. The `na_when` text gives the usual cases. | rationale |
| `unknown` | You could not verify it with the access you have. | rationale saying what access would settle it |

Rules:

- `na` is for "cannot apply", never for "not done yet". No gate at all, neither CI nor a local one: `ci-on-push` is `fail`, not `na`. A criterion is `na` for that reason only when its own `na_when` says so.
- Do not use `unknown` to avoid a judgment. If the files answer the question, answer it. Apply specific cases before general rules.
- `needs` maps to the `access` option: each value has the same name, except `team`, which needs `interview`.
- A criterion whose `needs` is `forge`, `external` or `team` is `unknown` when that access was not granted, unless the repository itself settles the answer. Two cases settle it: the proof is committed (a ruleset as code), or the prerequisite is absent (no CI definition at all means CI duration and flaky-test tracking are `fail`).
- A criterion whose `needs` is `exec` can be judged from files, without running anything, when three facts are visible: the command is defined, it is wired into the documented check, and the code shows the property asked for (a test suite of real size, network and clock controlled by a fixture or a guard). That is a `pass`; say "not run" in the rationale. "Not run" alone is never a reason for `partial`. A recorded result counts too: a CI run, or a pull request that reports the check green.
- A duration ("under 10 minutes", "a few seconds") cannot be read from files: `unknown` without a run or a record.
- For optional criteria, a repository with nothing to set up, to isolate or to keep secret (no dependency, no service, no credential) gets `na` on the matching criteria, with that reason.
- A repository with no commit or no remote: judge files as they are on disk, say so in the rationale, and mark history and forge criteria `unknown`.
- When in doubt between `pass` and `partial`, choose `partial` and say what is missing.
- For several required parts, give `partial` for a proven subset, `unknown` when an
  unreadable part could change the verdict and nothing is proven, and `fail` when the
  evidence rules out the practice. Name the missing proof. Never assume a hidden setting.
- Zero instances is not a gap. No TODO marker, no agent work, no external service: judge whether
  the rule would hold when one appears; when nothing in the repository says, use `na` with that reason.
- A setting at a value that turns it off is absent: a coverage floor of 0.01, a release-age gate
  of 0, a check marked informational. Quote the value.
- Before a fix reverses a setting, check whether it was chosen on purpose (the history, an ADR,
  a comment). A loose version range in a template that must build on newer SDKs is a decision:
  keep it, judge the rest, and say so.

## Evidence

Good evidence lets a reader check the status in one minute.

- A file and line: `mise.toml:2`, `.github/workflows/ci.yml:14-22`.
- A command and its result: `` `just test`: exit 0, 212 tests, 41 s ``.
- A forge fact with its source: `` `gh api …/rules/branches/main`: 2 required checks ``.
- For a `fail`: what you looked for. `No .pre-commit-config.yaml, lefthook config, .husky/ or versioned hook.`

The rationale states the fact, not the method. For a known gap, `fix` is one sentence
that names the change in this repository: the file to add, the tool already in use to extend.
Prefer the tools the repository already has. When the catalogue's default mode is
wrong for this repository, add `"mode": "auto|guided|human"` next to `fix`.
Set `"mode": "human"` when the fix changes a forge setting (a ruleset, push protection, a
required check): an agent cannot do it. For criteria judged on past work
(tickets, pull requests), a template changes nothing until new work is written with it. Say
so when the change belongs in another repository (organisation defaults).

When a criterion lists several requirements and one cannot apply (pinned CI actions in a repository without CI), judge the others; the missing CI is already counted by `ci-on-push`.

When one change closes several criteria (a first CI workflow, for example), write the same
`fix` sentence on each: the reader then sees one piece of work, not four.

Never paste a secret, a token or personal data. Cite the location.

## Presence is not quality

The collector matches file names and a few patterns. Before passing a criterion, open the file.

- **Instruction files** (`ctx-agent-instructions`): pass needs exact commands and repository-specific pitfalls, in a short file. A generated tour of the directory tree, or a root file over about 300 lines that is not split into nested files, is `partial`. The `computed.instruction_files` entry gives line counts and tells you when a file only imports another or is a link to another (`symlink_to`): a link is one file, not a copy.
- **Agent configuration** (`sec-agent-permissions`, `x-loop-agent-hooks`): a settings file without allow or deny rules is not a permission set. A hook that installs tools at session start is setup, not a check; a check runs after an edit or before the agent stops.
- **The gate** (`ci-on-push` and every rule that says "the gate"): see the section below. A workflow file counts only if it triggers on push or pull request and actually runs the applicable build and tests. A step that cannot fail (`continue-on-error`, `|| true`, `allow_failure`, an exit code forced to zero, a report that never fails), or a tool that is skipped when it is not installed, does not block. A baseline or ratchet that fails on any new violation (a suppression budget, a list that can only shrink, "only new issues" with a failing exit) does block. The `non_blocking` signal points at lines to check.
- **Tests** (`tests-unit`): count and read a sample. Only placeholders means `fail`. For `quality-linter`, verify local enforcement, not the merge sample. For `quality-formatter`, a lint step alone proves nothing about formatting. Identify the formatting rule and where it is enforced.
- **Lockfile** (`env-deps-locked`): check it is committed and not ignored, and that the install command uses it (frozen or locked mode).
- **Before sharing** (`loop-pre-commit-hooks`): a documented fast local command counts. For a hook, verify that setup installs it and it runs real checks.
- **Type checking** (`types-checked`): trace the usual check through to the checker and its exit code.
  **Strict mode** (`types-strict`) depends on effective compiler settings, inheritance and exclusions.
  Score the two independently. Apply the same distinction to development traces and metrics,
  and to readiness probes and alert delivery. Each of these six criteria has a maximum of one point.
- **Conditional checks**: identify the relevant surfaces first. For critical workflows, inspect
  assertions for success and failure. For runtime dependencies, read tests of a bounded timeout and
  its visible outcome. Check rollout targeting separately from retirement of temporary flags.
  A gradual deployment can work without flags. Exclude permanent settings from retirement checks.
  For exposed web services, review only existing evidence for the running version and routes.
  Missing access means unknown. Never probe, trigger alerts or deploy to produce evidence.
- **Content hits** in dependency manifests show that a library is installed, not that it is used. Check one call site.

## Identify the product before assigning gaps

- Start at the shipped entry point. For an extensionless script, inspect its interpreter,
  installer and manual. A Makefile that copies one script is not a test runner. For a CLI,
  use the documented non-interactive invocation as evidence for local control.
- Separate runtime dependencies from extras, development groups, test hosts and examples.
  A Python SDK can use an HTTP framework only to test clients. Do not prescribe service
  monitoring unless a service is actually shipped. Conversely, inspect optional adapters
  for contracts the SDK promises to its users.
- Follow build outputs. A preview server that exports templates into a backend is tooling,
  not another deployed service. Assess the generated assets with the consuming unit.
- Check the effective control, including lock manifests that resolve action tags to commits.
  Verify that the workflow uses the lock. A reporting step with a zero coverage floor may
  precede a separate blocking step with a real floor; cite both.
- For `sec-gitignore`, group local secrets (environment files and keys), generated
  output (build and dependencies), and editor or OS files. Check each relevant family
  against the index, including any documented templates. Name the missing families:
  one missing family is partial, more than one fails. Do not prescribe a list of file
  extensions without checking equivalent rules and the paths the project actually uses.
- For a library or tool, distinguish an HTTP client, test server or optional database
  driver from an API or database the project operates. A framework may also be assessing
  its own source. Confirm the responsibility at an entry point before scoring operations.
- In a solution, an Aspire host orchestrates the other projects. Check platform-specific
  output types before treating a mobile project as a library. A Razor SDK alone does not
  prove that the project runs independently.
- A shallow clone can establish the content of a commit, not the absence of earlier work.
  If the window is incomplete, report the sample and request forge history where needed.

## Tools change, outcomes stay

Every criterion describes an outcome: compatible versions are specified, a check blocks a change, a secret
cannot leak. Tool and file names in the pass texts, hints and signals are examples. Any tool
that gives the same outcome counts, including one released after this skill.

- A signal from `collect` is a known file name or pattern, a lead and nothing more. A criterion
  with no signal is not a `fail`: look for an equivalent (a new lockfile format, a renamed
  config, a tool configured inside a manifest, a task in another runner). Write `fail` only
  after the search, and say what you searched.
- A tool you do not know: read its configuration and the repository's docs to see what it
  does, then judge the outcome.
- A version number alone decides nothing. An old pinned version still passes pinning. An
  outdated runtime counts against `sec-deps-scanned-pinned-updated` only when the scanner or the
  update bot reports it.
- Two tools for the same job during a migration: judge the one the gate runs.
- Agent tools change fastest. Any versioned agent configuration with allow and deny rules counts
  for `sec-agent-permissions`, any agent setup file for the environment criteria, any trailer or
  label that marks agent work for `gov-agent-prs-identified`, whatever the vendor. Look in the
  dot-folders at the root (`permissions`, `allow`, `deny`, `sandbox`, `mcpServers`, hooks).
- A language's own toolchain is often the tool: `go vet`, compiler analyzers, `dotnet format`,
  the `go` directive in `go.mod`, a Maven BOM. Judge what it enforces.
- A command or flag in this skill that no longer works: use the current equivalent (check
  `--help`), and say so in the rationale.
- Agents that commit under their own bot account (in-house agents included) are agent work. The
  `bot_authors` list in `activity_90d` names every bot account: decide which ones are coding
  agents and recount. Disclosure in the pull request body ("AI tools assisted") counts as a marker.
- Generated files (`linguist-generated` in `.gitattributes`, compiled agentic workflows `x.lock.yml`
  next to `x.md`) are skipped by `collect`: judge their source.
- Organisation defaults (GitHub's `<org>/.github` repository: templates, SECURITY.md, AI policy)
  apply to the repository. Read them with `forge`.
- An AI reviewer that the forge requires is automated review, not human review. A language model
  security review alone is `partial` for `sec-sast`: it is not a deterministic rule set.
- Tests selected by a tool (affected packages from the dependency graph, tests from a coverage
  map) are the project's check when the full suite still runs after merge or on a schedule. This
  holds for the gate, `loop-full-check-under-10min` (judge the check the instructions require
  before a change) and `ci-under-10min`.
- Teams can teach the skill their tools: extra signals in `.agent-readiness.json`
  ([customization.md](customization.md)).

## Open-source repositories

Outside contributors and the public change what history and tickets measure.

- For `ctx-ticket-acceptance`, inspect tickets the team accepts for work, not unsolicited reports. If that tracker is private and inaccessible, leave the check unverified.
- Team or outside author: `author_association` hides private organisation members. Use the
  maintainers file (MAINTAINERS, OWNERS, CODEOWNERS) when there is one.
- Deployment run by a private system outside the repository: the part it settles is `unknown`;
  say where it lives.
- Ask the forge for the oldest open tickets too (sorted by last update, ascending), not only the newest.

## The gate: CI or a local equivalent

Several criteria ask whether a check blocks a change. What matters is what the check runs and
whether every change goes through it, not where it runs. Two forms count:

- **CI**: a pipeline that runs before a change lands (on the pull request, the merge request, the
  merge queue or the push) and runs the applicable build and tests.
- **A local gate**: one documented command, deterministic (no network, same result on any
  machine with the pinned tools), that the instruction file requires before every change reaches
  the default branch, and whose result the changes report.

Both are held to the same bar. At least 80% must qualify. Use the 20 latest eligible integrations. For a younger project with 10 to 19, verify the complete history and set `observation.history_complete` to true. A short export or shallow clone does not establish completeness. Keep shorter samples provisional. Earlier rubrics require 20.

### The last 20 changes

A change is one merged pull or merge request, or one commit pushed straight to the default
branch. Trunk-based development is not penalised. A request merged by rebase lands as several
commits and counts once. Build the list from `git log --first-parent` on the default branch,
not from the forge's list of merged requests, which is sorted by creation date:

- A merge or squash commit names its request: `Merge pull request #N`, a subject ending in
  `(#N)`, or `See merge request group/project!N` (GitLab).
- Any other commit: ask the forge which request contains it (GitHub
  `repos/owner/repo/commits/SHA/pulls`, GitLab `projects/:id/repository/commits/:sha/merge_requests`).
  No merged request means a direct commit.
- Leave out empty commits and commits that only bump a version for a tag: they change nothing to check.
- Without `forge` access, a rebased commit cannot be told from a direct push. Say so, and the
  gate is `partial` at most.
- A subject ending in `(#N)` is a lead. When the request's merge commit is not this commit (a
  request merged later from a refreshed branch), the commit is a direct push.
- A request merged into another request's branch (stacked requests) lands with it: the change is
  the request that reached the default branch.
- Leave out commits a release bot pushes to bump a version and write the changelog.
- Bots count like people for the gate. For `ci-small-prs`, give the figure
  with and without dependency bots and judge on the team's changes; coding agents are team work.

### Did a change go through the gate?

Use the [observation format](observations.md) for every verified sample. Match the tested
revision and last required completion to the forge integration event. A trailer alone lacks
that timeline. Distinguish required checks from successful optional checks.

With CI, read the forge's record of that change, not its description:

- It went through the gate when the required checks ran on it and were green (GitHub
  `statusCheckRollup` or `commits/SHA/check-runs`, GitLab the merge request or merge train
  pipeline). Required means the forge's list (rulesets and classic protection together). A red
  check that is not required does not stop the count: name it in the evidence.
- Read the latest run of each check on the merged head. Cancelled and superseded runs do not count.
- Two runs that share a required name (a placeholder job that passes when the real one is
  skipped): read each one; the real job must be green.
- With a merge queue, the queue's run gates. A change batched in a group is gated by the run of
  the group's head.
- Judge each change against the checks required at its merge. A check added later is not a
  bypass of older changes: the workflow file's history gives the date.
- A job run only after merge or after a direct push provides feedback only. Record it separately.
- A change merged red, or pushed by someone allowed to skip the checks (an admin bypass), did
  not go through the gate. Before calling a red merge a bypass, check that the rule existed at
  that date (the ruleset's creation date).
- A check that cannot fail does not gate: `continue-on-error`, `|| true`, `allow_failure`, an exit
  code forced to zero (`--issues-exit-code=0`, `--exit-zero`), a report that never fails. A
  required check of that kind is still not blocking. A required summary job that treats skipped
  jobs as passed can be emptied (by a label that skips the tests, for example): a change that
  used that path did not go through the gate, and `ci-branch-protection` notes it.
- Forges delete run records after a retention period. A change whose record is gone is
  `unknown`, not a failure: keep its slot in the 20 and show the uncertainty.
- When a change skips jobs because it touches only docs (path rules), that is fine if the rule
  only skips files the jobs do not check.

With a local gate, read each report; a text search is not enough. A change reports the gate
when its pull request body or commit message (a trailer such as `Gate: just verify ok`) says the
whole gate ran on that change and gives the result:

- A listed command alone is not a result. Require an explicit outcome on the change under review.
- A gate named without its command counts when the name points to one documented gate (the
  gate of a named app, for example) and a result is given.
- A command mentioned to say it was not run, or as a plan, does not count.
- Part of the gate (some of its targets, one test file) does not count. A larger command counts
  once the task runner shows it includes the gate.
- No change type is exempt: documentation and data changes report the gate too.
- In a monorepo, a change reports the gate of every app it touches.
- For direct commits, require a dated receipt for the actual revision before the push.
  Hook configuration alone cannot establish that it ran.

A change can go through either: CI for some changes and a local report for others both count.

### Then count

- With fewer than ten eligible changes or an incomplete short history, use configuration evidence only.
- At least 80% confirmed before integration qualifies. Never round the ratio up.
- At least half but below 80% confirmed earns `partial`. Identify uncertainty.
- Fewer than half even including unknowns means the gate does not count.
- Otherwise the band is unresolved. Use configuration evidence only, or unknown when unavailable.

When the evidence is only on the forge and `forge` is not available, the count cannot be
checked: `partial` for a configured gate, `unknown` if even its existence is unresolved. Name the missing access. Quote the count and the changes that
did not go through the gate in the evidence of `ci-on-push`. Save the forge answers you used
under `<out>/work/forge/` so a reader can check them.

A criterion that passes only through the local gate (linter, type checks, coverage threshold,
API schema check, integration tests) takes the gate's status as a ceiling: `partial` at most
when the gate is `partial`, and judged without the gate when it does not count. Apply this to all
of them together, not one by one.

A thin CI is not better than a complete local gate: judge the content. A CI that only builds is
`partial` for `ci-on-push`.

Nothing independent replays a local gate, and a CI without required checks can be skipped. The
level 3 criterion `ci-branch-protection` measures that: use `fail` for confirmed absence of required
checks, not for unreadable policy. Say so in the rationale of `ci-on-push`.

### Measures

- `ci-under-10min`: per change, the time from the start of the first required check to the end of
  the last one, queue and approval waits left out; the median over the last 20 changes. With a
  merge queue, measure the queue's run. A workflow's wall time includes jobs that are not
  required: do not use it alone.
- `ci-small-prs`: changed lines without lockfiles, generated files, snapshots, pure renames and
  deletions. At most 4 of the last 20 team changes over about 400 lines passes.
## Application boundaries

Decide scope before reading the score. A browser client, administration console, API and
worker that deliver one service can form a single application even with separate releases.
Two products with independent users and purposes remain two applications even with one
build. Record the evidence for each boundary. Keep earlier assessments as historical
records when correcting scope. Compare like for like only.

- Judge a repository criterion once. For each application criterion read its coverage in
  the template. The criterion text still determines the required proof.
- **Representative** means a real path through the application's core work. A documented
  command targeting one meaningful backend test can establish the focused test loop.
  A trivial example or the entire suite cannot. Record where other components lack a
  documented command. A criterion explicitly requiring wider coverage still needs it.
- **Surface** means every relevant component. For example, inspect every component that
  logs sensitive data. If the API redacts it and the worker leaks it, apply the criterion's
  failure rule to the application. Explain exemptions, partial coverage and unknowns.
- Review every discrepancy with the parent. Component notes carry no points and cannot
  override prerequisites. Never pick the best component to stand in for the whole app.

## Monorepos

- Repository-scoped criteria are judged once.
- App-scoped criteria carry an `apps` map in the template: judge each scored app.
- **Inheritance**: configuration at the root counts for an app when it actually covers it. A root linter config that includes `apps/web` passes for `apps/web`. A root lockfile of a workspace covers its members. Say in the rationale that the evidence is at the root.
- The same answer for every app is fine; write the status once per app anyway, with the evidence that applies to it.
- A repository with one scored unit has no `apps` map: fill `status` on the criterion itself.
- You may correct `name`, `kind`, `hints` and `scored` of a unit in the `apps` list at the top of `findings.json`.
- An app inherits the code and configuration of the workspace packages it depends on at run time
  (`workspace:*`, project references). Its database schema, API and logging may live in a package.
- Two apps that are alternatives (the README says to keep one) or examples: score one, or set
  `scored: false` on the others, and say so. Otherwise the same result counts twice.
- A repository whose only unit is a library is scored: apply the library row below.
- Give each app its type in mind before judging: a library has no health endpoint (`na`), a CLI has no staged rollout (`na`), a front end has no database migrations (`na`). The `hints` on each app (`ui`, `http-api`, `database`, `cli`, `published-package`) help.

## Not-applicable guide by type of unit

| Unit | Usually `na` |
|---|---|
| Library or SDK | health and alerts, run locally, preview environments, deploy markers. Contract tests: tests against the provider APIs it wraps (recorded responses checked by live probes) count. API docs: a reference generated from the public API counts |
| CLI tool or desktop tool | preview environments, health and alerts, contract tests, API docs (judge generated command docs instead), deploy markers; error tracking, error-to-ticket when the tool sends no telemetry or makes it opt-in; structured logs and log scrubbing when it only prints messages to its user. A release runbook counts for runbooks |
| Project template or starter | judge what a copy inherits (CI, lint, types, tests, instruction file, templates, env example, devcontainer). Exclude operations owned only by users of a copy (`na`): production rollback, telemetry, alerts, error tracking and deploy markers. Judge the maintainers’ own releases, recovery procedures and team practices separately. GitHub marks templates with `is_template`; `collect` prints a `template` lead (`computed.template`) from template configs and README wording |
| Sample or reference app never deployed | apply the same distinction as for a template. A disposable cluster used only for tests is not a production deployment. Check whether maintainers publish packages or images before excluding runbooks. |
| Static site or documentation | contract tests, database schema, log scrubbing, traces and metrics, health and alerts; error tracking and error-to-ticket unless the site ships client code with logic; a site with edge functions or scheduled collectors is a service for those parts |
| Infrastructure as code | unit tests become plan or policy tests (judge those), API docs |
| Mobile app | health endpoint; preview environment per PR becomes preview build, deployment becomes store submission (judge those) |
| Data or ML pipeline | preview environments, experiments in the product sense; judge data tests as tests |

Always write the reason. A reader must be able to contest it.

## Order of work

1. Read the root instruction file, the README, the task runner and the CI definition first. They answer a third of the criteria.
2. Go pillar by pillar in the template order. Level 1 and 2 criteria first when time is short: they decide the first levels.
3. Record `unknown` criteria as you go, with the access each one needs.
4. Run `validate`. It lists every entry that lacks a status, a rationale or evidence.

## Without the script

If the bundled script is unavailable or not permitted, report only qualitative observations
with evidence in chat. Do not calculate a score or level by hand, write unprotected files,
or present a partial assessment as a complete report. Name the blocked step and what the
user would need to allow or install to resume.
