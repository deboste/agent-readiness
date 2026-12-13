# Contributing

Thanks for helping. Issues and pull requests are welcome in English or French.

## Report a wrong result

The most useful report is a criterion judged wrongly on a real repository. Open an issue with:

- the repository (a public URL, or the stack and layout if it is private);
- the criterion id, for example `ci-on-push`;
- the status the skill gave, the status you expected, and the file or command that proves it;
- the skill version: `python3 <skill folder>/scripts/readiness.py --version`, or `metadata.version` in its SKILL.md.

A signal that fires on the wrong file (a false hit) is worth a report too: it costs every assessor time.

## Change the code

```bash
python3 -m unittest discover -s tests
claude plugin validate . --strict   # if you have Claude Code
```

Rules the tests and reviews hold:

- `scripts/readiness.py` uses the Python standard library only, runs on Python 3.9 and later, and never opens a network connection.
- The script counts; it never judges. Statuses come from the agent.
- `criteria/atlas.json` mirrors the questions of the [Atlas AI SDLC foundations](https://sdlc.edebost.com/en/foundations/). Coordinate scoring changes with the site first. Existing `x-` identifiers are stable IDs, not a scoring category.
- Every criterion has its title, question and reason in English and French, each written directly in its language.
- A signal is a lead, not a verdict. Keep patterns narrow, and add a test for every pattern you fix.
- `SKILL.md` stays under 500 lines. Detail goes in `references/`.

Add a test for every bug you fix. Keep one change per pull request.

## Release

1. Bump the version in `scripts/readiness.py`, `SKILL.md`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` and `package.json`.
2. Add a section to `CHANGELOG.md`.
3. Rebuild the example: `python3 tools/make_example.py`.
4. Tag `vX.Y.Z` and push the tag. The release workflow checks the versions, runs the tests and publishes `agent-readiness.zip`.
