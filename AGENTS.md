# Atlas Agent Readiness

An Agent Skill plus a Claude Code plugin. The skill is in `skills/atlas-agent-readiness/`.

## Before editing

- Read [the contribution rules](CONTRIBUTING.md#contribution-rules). Start from an up-to-date
  `main` and create a branch such as `fix/report-links`. Never commit or push directly to `main`.
- Run `npm run hooks` in a trusted clone. Preserve existing hooks. Use `npm run conventions`
  to check the branch and every commit before pushing.
- Every commit and PR title must use Conventional Commits, e.g. `fix(report): restore links`.
  Use a lowercase scope or omit it. Rebase to update a branch. Do not add merge commits.
- Open a PR using [.github/pull_request_template.md](.github/pull_request_template.md).
  Fill Change, Evidence, Risk and Agent. CLI body flags replace the template.
  Include actual results and disclose your role. Never bypass checks or claim a review you did not get.
- Wait for all required checks on the latest revision. Squash using the approved PR title.

## Commands

Run from the root. See [Contributing](CONTRIBUTING.md) for tool versions and the
[architecture map](maintainers/architecture.md) for the distribution boundaries.

- Contributor tools: `npm run setup` once, then `npm run quick` during development.
- Before opening a PR and again if its revision changes, run `npm run check` on the exact revision. Record the command and result in the PR or commit. Stop on failure.
- Verify example reports without writing them: `python3 tools/make_example.py --check`.
- Tests: `python3 -m unittest discover -s tests`
- One test: `python3 -m unittest tests.test_readiness.Monorepo.test_apps_discovered`
- After a rubric change: `python3 tools/check_atlas.py /path/to/atlas-sdlc` (local checkouts, no network).
- Plugin check: `claude plugin validate . --strict`
- CI runs the tests on Python 3.12 and 3.13, and on 3.9 through uv (`.github/workflows/ci.yml`). Keep the syntax conservative: no dependency, no feature newer than Python 3.9.
- Catalogue as Markdown: `python3 skills/atlas-agent-readiness/scripts/readiness.py catalogue --lang fr`

## Rules

Follow the [data handling rules](SECURITY.md#handling-audit-data) for private examples and reports.
Use [the recovery guide](maintainers/operations.md) for a failed check or release.

- `scripts/readiness.py` uses the Python standard library only and never opens a network connection. Keep it that way.
- The script counts; it never judges. Statuses come from the agent, in `findings.json`.
- `criteria/atlas.json` mirrors Atlas AI SDLC Foundations. Change the site first. Match IDs, levels, minima and both translations; preserve IDs across releases. Team-specific checks never change the Atlas level.
- Every criterion has `title` and `question` in English and French. The test suite checks it.
- A signal is a lead, not a verdict. Keep patterns narrow; a false hit costs the assessor time.
- `SKILL.md` stays under 500 lines. Detail goes in `references/`, one level deep.
- Run `tools/sync_alias.py` with Python after editing the canonical skill. Never edit the legacy package directly.
- Bump `VERSION` in the script, `metadata.version` in `SKILL.md`, both files in `.claude-plugin/` and `package.json` together.
