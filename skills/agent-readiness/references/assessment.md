# Assessing criteria

Read this before filling `findings.json`.

## The five statuses

| Status | Use it when | Needs |
|---|---|---|
| `pass` | The practice is in place and works as the `pass_when` text says. | evidence, rationale |
| `partial` | Part of it is in place: one of several requirements, some apps only, configured but not enforced. | evidence, rationale, fix |
| `fail` | Absent, or present but empty, broken or unused. | evidence (what you searched and did not find), rationale, fix |
| `na` | The criterion cannot apply to this repository or app. The `na_when` text gives the usual cases. | rationale |
| `unknown` | You could not verify it with the access you have. | rationale saying what access would settle it |

Rules:

- `na` is for "cannot apply", never for "not done yet". No gate at all, neither CI nor a local one: `ci-on-push` is `fail`, not `na`. A criterion is `na` for that reason only when its own `na_when` says so.
- Do not use `unknown` to avoid a judgment. If the files answer the question, answer it.
- `needs` maps to the `access` option: each value has the same name, except `team`, which needs `interview`.
- A criterion whose `needs` is `forge`, `external` or `team` is `unknown` when that access was not granted, unless the repository itself settles the answer. Two cases settle it: the proof is committed (a ruleset as code), or the prerequisite is absent (no CI definition at all means CI duration and flaky-test tracking are `fail`).
- A criterion whose `needs` is `exec` can be judged from files, without running anything, when three facts are visible: the command is defined, it is wired into the documented check, and the code shows the property asked for (a test suite of real size, network and clock controlled by a fixture or a guard). That is a `pass`; say "not run" in the rationale. "Not run" alone is never a reason for `partial`. A recorded result counts too: a CI run, or a pull request that reports the check green.
- A duration ("under 10 minutes", "a few seconds") cannot be read from files: `unknown` without a run or a record.
- A repository with nothing to set up, to isolate or to keep secret (no dependency, no service, no credential) gets `na` on the matching criteria, with that reason.
- A repository with no commit or no remote: judge files as they are on disk, say so in the rationale, and mark history and forge criteria `unknown`.
- When in doubt between `pass` and `partial`, choose `partial` and say what is missing.

## Evidence

Good evidence lets a reader check the status in one minute.

- A file and line: `mise.toml:2`, `.github/workflows/ci.yml:14-22`.
- A command and its result: `` `just test`: exit 0, 212 tests, 41 s ``.
- A forge fact with its source: `` `gh api …/rules/branches/main`: 2 required checks ``.
- For a `fail`: what you looked for. `No .pre-commit-config.yaml, lefthook config, .husky/ or versioned hook.`

The rationale is one sentence that states the fact, not the method. The `fix` is one sentence
that names the change in this repository: the file to add, the tool already in use to extend.
Prefer the tools the repository already has. When the catalogue's default effort or mode is
wrong for this repository, add `"effort": "S|M|L"` and `"mode": "auto|guided|human"` next to `fix`.

When a criterion lists several requirements and one cannot apply (pinned CI actions in a repository without CI), judge the others; the missing CI is already counted by `ci-on-push`.

When one change closes several criteria (a first CI workflow, for example), write the same
`fix` sentence on each: the reader then sees one piece of work, not four.

Never paste a secret, a token or personal data. Cite the location.

## Presence is not quality

The collector matches file names and a few patterns. Before passing a criterion, open the file.

- **Instruction files** (`ctx-agent-instructions`): pass needs exact commands and repository-specific pitfalls, in a short file. A generated tour of the directory tree, or a file of several hundred lines, is `partial`. The `computed.instruction_files` entry gives line counts and tells you when a file only imports another.
- **The gate** (`ci-on-push`, `quality-linter` and every rule that says "the gate"): see the section below. A workflow file counts only if it triggers on push or pull request and actually runs the build, the tests, the linter. A step with `continue-on-error` or `|| true`, or a tool that is skipped when it is not installed, does not block.
- **Tests** (`tests-unit`): count and read a sample. Two placeholder tests are `partial` at best.
- **Lockfile** (`env-deps-locked`): check it is committed and not ignored, and that the install command uses it (frozen or locked mode).
- **Hooks** (`loop-pre-commit-hooks`): the config must run real checks and the setup must install the hooks.
- **Strict typing** (`quality-strict-types`): look for the strict flag and for broad escapes (`any`-allowing options, large ignore lists).
- **Content hits** in dependency manifests show that a library is installed, not that it is used. Check one call site.

## The gate: CI or a local equivalent

Several criteria ask whether a check blocks a change. What matters is what the check runs and
whether every change goes through it, not where it runs. Two forms count:

- **CI**: a pipeline that runs on every push or pull request.
- **A local gate**: one documented command, deterministic (no network, same result on any
  machine with the pinned tools), that the instruction file requires before every change reaches
  the default branch, and whose result the changes report.

A change is a merged pull request or, for a team that commits straight to trunk, a commit pushed
to the default branch. Both count: trunk-based development is not penalised. A change reports the
gate when its pull request body or its commit message (a trailer such as `Gate: just verify ok`)
gives the command and its result. A versioned pre-push hook that runs the whole gate and that the
setup command installs also counts for direct commits.

Take the last 20 changes on the default branch. A change is one pull request or one direct
commit, not one commit: a pull request merged by rebase lands as several commits, and they
count once. Build the list from `git log --first-parent` on the default branch, reading as many
commits as needed:

- A merge or squash commit names its pull request (`Merge pull request #N`, a subject ending in
  `(#N)`), or matches the merge commit of a merged pull request
  (`gh pr list -R owner/repo --state merged --limit 40 --json number,body,mergeCommit`).
- For any other commit, ask the forge which pull request contains it
  (`gh api repos/owner/repo/commits/SHA/pulls`). A commit with no merged pull request is a
  direct commit.
- Without `forge` access, a rebased commit cannot be told from a direct push. Say so, and the
  gate is `partial` at most.

Read each report; a text search is not enough. A change reports the gate when it says the whole
gate ran on that change and gives the result:

- A command listed in a verification section counts as run and passed, unless the text says
  otherwise.
- A gate named without its command counts when the name points to one documented gate (the
  gate of a named app, for example) and a result is given.
- A command mentioned to say it was not run, or as a plan, does not count.
- Part of the gate (some of its targets, one test file) does not count. A larger command counts
  once the task runner shows it includes the gate.
- No change type is exempt: documentation and data changes report the gate too.
- In a monorepo, a change reports the gate of every app it touches.

Then count:

- 16 or more of 20 (80 %, the same threshold as a level): the gate counts.
- 10 to 15: `partial`.
- Fewer than 10: the local gate does not count.

When the evidence is only in pull request bodies and `forge` is not available, the report cannot
be checked: `partial`, and say that `forge` would settle it. Quote the count and the changes
that do not report the gate in the evidence of `ci-on-push`.

A criterion that passes only through the local gate (linter, type checks, coverage threshold,
API schema check, integration tests) takes the gate's status as a ceiling: `partial` at most
when the gate is `partial`, and judged without the gate when it does not count. Apply this to all
of them together, not one by one.

A thin CI is not better than a complete local gate: judge the content. A CI that only builds is
`partial` for `ci-on-push`.

The local gate is reported by the author of the change. Nothing independent replays it. The
level 3 criteria measure that: `ci-branch-protection` (required checks) stays `fail` without a
check the forge enforces. Say so in the rationale of `ci-on-push` when it passes through the
local gate.

## Monorepos

- Repository-scoped criteria are judged once.
- App-scoped criteria carry an `apps` map in the template: judge each scored app.
- **Inheritance**: configuration at the root counts for an app when it actually covers it. A root linter config that includes `apps/web` passes for `apps/web`. A root lockfile of a workspace covers its members. Say in the rationale that the evidence is at the root.
- The same answer for every app is fine; write the status once per app anyway, with the evidence that applies to it.
- A repository with one scored unit has no `apps` map: fill `status` on the criterion itself.
- You may correct `name`, `kind`, `hints` and `scored` of a unit in the `apps` list at the top of `findings.json`.
- Give each app its type in mind before judging: a library has no health endpoint (`na`), a CLI has no staged rollout (`na`), a front end has no database migrations (`na`). The `hints` on each app (`ui`, `http-api`, `database`, `cli`, `published-package`) help.

## Not-applicable guide by type of unit

| Unit | Usually `na` |
|---|---|
| Library or SDK | health and alerts, run locally, staged rollout, preview environments, usage events, experiments, DAST, deploy markers |
| CLI tool | staged rollout, preview environments, health and alerts, DAST; usage events only if it has no telemetry by policy |
| Static site or documentation | contract tests, database schema, log scrubbing, traces and metrics, health and alerts; error tracking and error-to-ticket unless the site ships client code with logic; a site with edge functions or scheduled collectors is a service for those parts |
| Infrastructure as code | unit tests become plan or policy tests (judge those), usage events, experiments, API docs |
| Mobile app | health endpoint, preview environment per PR becomes preview build (judge that) |
| Data or ML pipeline | preview environments, experiments in the product sense; judge data tests as tests |

Always write the reason. A reader must be able to contest it.

## Order of work

1. Read the root instruction file, the README, the task runner and the CI definition first. They answer a third of the criteria.
2. Go pillar by pillar in the template order. Level 1 and 2 criteria first when time is short: they decide the first levels.
3. Record `unknown` criteria as you go, with the access each one needs.
4. Run `validate`. It lists every entry that lacks a status, a rationale or evidence.

## Without the script

If Python 3 is not available and cannot be used:

1. Read `criteria/atlas.json` (and `criteria/extensions.json` when the profile is `extended`) for the questions, the `pass` and `na` rules.
2. Find the units yourself: workspace definitions, then directories that hold a package manifest.
3. Judge each criterion with the rules above and keep a table: id, level, status, evidence, rationale.
4. Compute by hand, level by level: points = 2 × pass + 1 × partial; maximum = 2 × (pass + partial + fail). A level is reached at 80 % of its maximum, if all lower levels are reached.
5. Write the Markdown report with the same sections as [reports.md](reports.md) lists. State in the method section that the script did not run and the numbers were computed by hand.
