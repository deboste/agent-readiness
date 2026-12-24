# Atlas Agent Readiness

An Agent Skill plus a Claude Code plugin. The skill is in `skills/atlas-agent-readiness/`.

## Commands

Run from the root. See [Contributing](CONTRIBUTING.md) for tool versions and the
[architecture map](maintainers/architecture.md) for the distribution boundaries.

- Contributor tools: `npm run setup` once, then `npm run quick` during development.
- Before every merge or direct push to `main`, run `npm run check` on the exact revision. Record the command and result in the PR or commit. Stop on failure.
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
