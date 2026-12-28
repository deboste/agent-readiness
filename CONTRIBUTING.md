# Contributing

Thanks for helping. Issues and pull requests are welcome in English or French.

## Contribution rules

Use the [issue forms](https://github.com/deboste/agent-readiness/issues/new/choose)
for bugs, wrong results, feature requests and maintenance. Report vulnerabilities
[privately](SECURITY.md). A small standalone change can go straight to a PR.

1. Start from the latest `main`. Use `type/lowercase-slug`, for example
   `fix/report-links` or `feat/123-export-scores`. Use lowercase ASCII letters,
   digits and single hyphens in the slug and scope. The branch prefix can be any
   commit type below, or `feature`, `bugfix`, `hotfix` or `release`. A release branch may also use `release/v1.2.3`.
2. Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
   for **each commit** and the **PR title**. Write `type: summary` or
   `type(scope): summary`. Use `!` before the colon for a breaking change.
   Types: `build`, `chore`, `ci`, `docs`, `feat`, `fix`, `perf`, `refactor`,
   `revert`, `style`, `test`. Example: `fix(report): restore offline links`.
   Keep explanations and trailers in the commit body. Rebase onto the latest
   `origin/main` and squash fixup commits before sharing.
3. Run `npm run conventions` and `npm run check` at the branch tip. Fill in
   [the PR template](.github/pull_request_template.md), keeping all four headings.
   The GitHub CLI replaces the template when you supply a body, so start your
   body file from that template. State the agent's role or write “None”.
4. Submit a PR even as a maintainer. GitHub rechecks metadata after edits.
   Wait for the [six required checks](#what-the-six-pull-request-checks-do)
   and use **Rebase and merge** only. Each commit keeps its own message on
   `main`. Close and reopen the PR if you need to rerun metadata validation
   after a branch rename.

### Dependency updates

[Dependabot](.github/dependabot.yml) groups weekly updates to the development tools
and GitHub Actions separately. Security fixes have their own groups. Review action
commit pins and the lockfile diff, including changes to transitive dependencies.
A tool update changes the contributor environment, not the Python requirements of
the installed skill.

Keep the bot's release notes. If its description lacks the four required headings,
append the [PR template](.github/pull_request_template.md) and fill it in with the
actual checks, risk and author. Editing the description reruns the conventions job.
The same checks and **Rebase and merge** rule apply to dependency updates.

When reviewing updates, also check the versions of [uv](.github/workflows/ci.yml)
and [Cisco Skill Scanner](.github/workflows/skill-scan.yml). Both are installed with
pip directly in workflows, outside the manifests that Dependabot monitors.

### Local feedback

In a trusted clone, run `npm run hooks` once and again after changes to
[the validator](tools/conventions.py). It installs local copies as `commit-msg`
and `pre-push` without changing your global config. Existing third-party hooks
and custom hook paths are left alone. The first checks the current branch and
subject. The second checks the destination branch and every incoming commit
relative to `origin/main` (or local `main`). Fetch before pushing. Tags and
branch deletions stay outside these naming checks. GitHub also checks PRs from
forks and clones without hooks. To remove the local copies, delete only the
two files printed by the installer after verifying their contents.

To check the same PR metadata as GitHub, save the pull request event outside
the checkout and run `GITHUB_EVENT_PATH=/path/to/event.json python3 tools/conventions.py pr`.
The event needs `pull_request.title`, `body`, `head.ref`, `head.sha` and `base.sha`.
Both commits must be in the clone. Use the original event when diagnosing a failure.

### Codex in this checkout

In a trusted clone, [project settings](.codex/config.toml) request workspace writes,
network off for sandboxed commands and approval on request. To have Codex review
approval requests automatically, run `codex --approve-for-me` from the repository
root. This keeps the workspace sandbox in place. If you prefer to review requests
yourself, use `codex --sandbox workspace-write --ask-for-approval on-request`.
Check the effective policy in the session. Host overrides can change it.
For an audit, follow [the read-only setup](SECURITY.md#restrict-an-assessment-session).
Never infer a successful denial from a config file.

Review [the Stop hook](.codex/hooks.json) in [Codex](https://developers.openai.com/codex/hooks/)
with `/hooks` before trusting it. It checks staged and unstaged tracked changes
with Git, including whitespace errors and conflict markers. A failure asks the agent
to investigate once. Untracked files are outside this check.
The hook does not run repository scripts or change files.
Use `/hooks` to disable it. Trust applies to this checkout. Installing the skill does not enable the hook.

### Claude Code in this checkout

[Claude Code project instructions](.claude/CLAUDE.md) import [AGENTS.md](AGENTS.md).
Keep the import under `.claude/` so `claude plugin validate . --strict` can distinguish
contributor instructions from the two installable skills.

## Report a wrong result

The most useful report is a criterion judged wrongly on a real repository. Open an issue with:

- the repository (a public URL, or the stack and layout if it is private);
- the criterion id, for example `ci-on-push`;
- the status the skill gave, the status you expected, and the file or command that proves it;
- the skill version: `python3 <skill folder>/scripts/readiness.py --version`, or `metadata.version` in its SKILL.md.

A signal that fires on the wrong file (a false hit) is worth a report too: it costs every assessor time.

## Change the code

The skill needs Python 3.9+ and Git. The tests use Git 2.28+ (`git init -b`). Run
`python3 -m unittest discover -s tests` without installing any Python packages. To run
one scenario, use `python3 -m unittest tests.test_readiness.Monorepo.test_apps_discovered`.

For the full local check, use a full Git clone with `main` or `origin/main`, Node.js
22.13 LTS or 24 LTS with npm, and [uv](https://docs.astral.sh/uv/) 0.13.x or 0.14.x. CI uses 0.14.0.
From the repository root:

```bash
npm run setup   # install locked tools in .venv and tools/js/node_modules
npm run quick   # check working files without updating them
npm run check   # quick checks and the complete Python suite
```

The standard checks need no `.env`, credentials or extra services.
For these three commands, only setup needs a download on a fresh machine. Run it again after `uv.lock` or `tools/js/package-lock.json` changes.
Keep tool updates separate: change the exact pin in `pyproject.toml`, run `uv lock --python 3.13`,
review the lock diff and rerun setup and checks. The resolver excludes releases newer than seven days.

`quick` checks for new secret candidates offline, runs Ruff and ty on Python, checks the
reader’s JavaScript with Node and ESLint, and runs zizmor offline on GitHub Actions (medium
or higher blocks). Ruff formatting applies to new Python files and changed ranges since
the common ancestor with main. See `pyproject.toml` for the lint selection. Type warnings
fail the check; unannotated code is not guaranteed to be type-safe.

Run `npm run check` in a clean checkout of the exact revision before sharing it. The metadata hooks do not run the full suite.

The offline scanner checks the
working files, staged blobs and file revisions in commits not in `origin/main` (or `main`
when no remote reference is available). Refresh `origin/main` before sharing. The secret scan excludes commit messages, unrelated refs or previous history on the base branch.
The scanner checks the index before refusing partially staged files. Even when
the working file looks clean, check what you staged and what earlier commits contain.
The Python 3.13 CI job runs the same quick checks and the scanner's regression tests.
On a PR it also checks commits since the base branch. On main, the working tree
check still runs, but already integrated commits are outside that range.

Review each secret alert locally. Never paste the value into a ticket or regenerate the
baseline blindly. The reviewed exceptions cover the 50 public benchmark revisions, the Acme and self-assessment commit IDs, the rules
fingerprint in generated examples and two pieces of help text. If you see a real credential, follow the [security policy](SECURITY.md).

### What the six pull request checks do

GitHub can run all six checks in parallel. The [test workflow](.github/workflows/ci.yml)
runs the same suite on three Python versions and tests the GitHub Action that other
repositories can install. If only one Python job fails, try that version locally.

| GitHub check | What it verifies |
| --- | --- |
| `conventions` | Checks the branch name, each commit message, the PR title and the four sections of the description. |
| `Skill tests (Python 3.12)` | Runs the full suite on Python 3.12 to catch differences between Python versions. |
| `Skill tests and code quality (Python 3.13)` | Runs the suite on Python 3.13. Also checks code quality, types and workflows, scans for secrets and tests the local checks. |
| `Minimum supported Python (3.9)` | Runs the full suite on Python 3.9, the oldest version the skill supports. Python 3.12 only installs uv for this job. |
| `GitHub Action (badge and comparison)` | Runs [our GitHub Action](action.yml) on a sample audit. Comparing it with itself must produce a nonempty badge and report no regression. |
| `scan` | Scans both the current and legacy skill packages with [Cisco Skill Scanner](.github/workflows/skill-scan.yml). A finding of medium severity or higher blocks the merge. |

To reproduce a test failure, run
`uv run --no-project --python 3.9 python -m unittest discover -s tests -v`
with the Python version shown in the failed job. Use `npm run check` for the extra
code quality checks.

A pull request never publishes a release. The [release workflow](.github/workflows/release.yml)
runs separately when a maintainer pushes a version tag.
It checks that the commit belongs to main, verifies the version and tests, and publishes
both ZIPs with their checksums and attestations.

For packaging changes run
`claude plugin validate . --strict` with Claude Code, and check the ZIP in a fresh directory.
See [architecture](maintainers/architecture.md) and [failure replay and recovery](maintainers/operations.md).

Rules the tests and reviews hold:

- `scripts/readiness.py` uses the Python standard library only, runs on Python 3.9 and later, and never opens a network connection.
- The script counts; it never judges. Statuses come from the agent.
- `criteria/atlas.json` mirrors the questions of the [Atlas AI SDLC foundations](https://sdlc.atlases.dev/en/foundations/). Coordinate scoring changes with the site first. Existing `x-` identifiers are stable IDs, not a scoring category.
- Every criterion has its title, question and reason in English and French, each written directly in its language.
- A signal is a lead, not a verdict. Keep patterns narrow, and add a test for every pattern you fix.
- `SKILL.md` stays under 500 lines. Detail goes in `references/`.

Add a regression test for each fix. Keep one change per pull request and record the
revision, checks, outcome and any agent involvement. A maintainer can self-review routine
changes. For changes to scoring, access, export privacy or release permissions, request
an independent review of the affected boundary when available. A solo maintainer can
[review and accept the risk](maintainers/operations.md#solo-maintainer-review) with a targeted
test. State who reviewed the change. Agent assistance never waives a check.
The PR check validates the presence of answers. Reviewers assess their accuracy.

## HTML reports

`skills/atlas-agent-readiness/assets/report.html` owns both the interactive reader and
its print layout. Keep colors and sizing in `:root`, including theme overrides.
The overview links to evidence in place. Criteria, actions and history use the
same status labels and controls. Keep the report offline, including its typeface.
`render_share` reuses only the styles and embedded icon; its content must come exclusively from
the selected, validated aggregates. Never hide internal findings with CSS to
implement a restricted export.

Run `npm --prefix tools/js test` after setup to lint the embedded script alone.
Rebuild both languages with `python3 tools/make_example.py`. The suite regenerates them
in temporary directories, compares all four files and limits each standalone HTML example
to 512 KiB. For reader changes, install Chromium once after setup with
`.venv/bin/python -m playwright install --only-shell chromium` on a machine with the
[required system libraries](https://playwright.dev/python/docs/browsers#install-system-dependencies).
Run `npm run reports` for the separate offline browser suite. It checks both languages on
mobile and desktop, focus, filters, movement on click, simulations, printing and privacy
in the source of each export. Inspect the changed views as well.

## Skill security

Pull requests, `main` and release tags run [Cisco Skill Scanner](.github/workflows/skill-scan.yml)
in a separate job with read-only permissions. Findings of medium severity or higher block
publication. Run the same command in an isolated Python environment on the skill directory
with `LICENSE` and `NOTICE` included. The scanner is not a runtime dependency.

## Release

1. Fetch tags. On a clean main, run `python3 tools/prepare_release.py` to preview
   the next version and first-parent changes since the last release. Breaking
   changes bump the major version, features the minor, other changes the patch.
   Review legacy titles and decide whether a release is warranted.
2. Create the proposed branch, e.g. `git switch -c release/v1.2.3`. Run
   `python3 tools/prepare_release.py --apply` to update the five version fields,
   refresh the alias, examples and public readers, and move pending notes under the new heading.
   The self-assessment and benchmark reuse the published results. Review the rendered diff
   separately from any new assessment.
   Edit the draft for users. Remove duplicates, internal details and untrusted markup.
3. Review the diff, commit, run `npm run check` and preview the committed archives
   with `python3 tools/build_release.py "$(mktemp -d)"`. Inspect each inventory.
   Submit a PR and wait for the required checks and review before merging.
4. Only the maintainer tags the reviewed main commit with `vX.Y.Z` and pushes
   the tag. The [workflow](.github/workflows/release.yml) tests, builds, attests
   and publishes both ZIPs with SHA-256 checksums and CycloneDX inventories.
   Follow the [verification procedure](maintainers/operations.md#verify-release-attestations).
