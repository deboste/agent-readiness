# Reports

`RD` stands for `python3 <skill directory>/scripts/readiness.py`.

## Files written

| File | Written by | Content |
|---|---|---|
| `<out>/work/evidence.json` | `collect` | Units, stack, signals, git facts. Input for the assessment. |
| `<out>/work/findings.json` | `collect`, then you | One entry per criterion with status, evidence, rationale, fix. |
| `<out>/results.json` | `score` | Level, rates, per-app levels, path to the next level, ranked actions. Source of every report. |
| `<out>/report.md` | `render` | Markdown report. Reads well in a pull request or a wiki. |
| `<out>/report.html` | `render` | One self-contained page: filters, search, light and dark theme, printable. No network call. |
| `<out>/report.json` | `render` | Copy of the results for tools. |
| `<out>/report.pdf` | `render` | Printed from the HTML page. |
| `<out>/briefs/`, `briefs.md`, `tickets.json` | `briefs` | See [remediation.md](remediation.md). |

Suggest adding `<out>/work/` to `.gitignore`. Committing `results.json` and `report.md` is
useful: the next run compares against them with `--previous`.

## Report types

`RD render --results <out>/results.json --out <out> --formats md,html --report <type>`

- `full`: level, levels table, pillars, apps (monorepo only), path to the next level, action plan, every criterion with its evidence, extensions, method.
- `summary`: one page. Level, levels, pillars, apps, the path to the next level, the five first actions. No criterion detail.
- `gaps`: same as `full`, but the criterion detail keeps only what fails, is partial or is unverified. For the people who will do the work.

`--name` changes the file base name (`--name readiness-2026-Q1`). `--lang` overrides the language stored in the results.
The type applies to the Markdown, the HTML page and the PDF. In HTML, `gaps` only presets the status filter: the reader can still show every criterion.

## PDF

`render` prints the HTML page with a Chromium-based browser found on the machine (Chrome,
Chromium, Edge, Brave), or with `wkhtmltopdf`. Set `AGENT_READINESS_BROWSER` to a browser
binary to choose one. When none is found, the command says so: tell the user to open
`report.html` and print to PDF, or use a PDF tool of the session if there is one. Do not
install a browser for this.

## Reading the results

- `level.achieved`, `level.name`, `level.provisional`: the level. Provisional means too much is unverified.
- `level.atlas_core`: the level on the 69 Atlas criteria alone, when the profile is `extended`.
- `levels[]`: rate per level, with points, maximum and unverified share.
- `pillars[]`: rate per pillar and counts per status.
- `apps[]`: level per app in a monorepo. The repository level uses the mean of the apps on app-scoped criteria.
- `path[]`: for the next level (and up to the target), the points missing, the `minimal_set` of criteria that closes the gap with the least effort, and `to_verify`.
- `actions[]`: every failing or partial criterion, ranked by level then effort, with `fix.hint`, `fix.mode` (`auto`, `guided`, `human`) and `fix.effort` (`S`, `M`, `L`).
- `previous`: `improved`, `regressed`, `added` when `--previous` was given.

## Comparing over time and gating CI

```
RD score --findings <out>/work/findings.json --out <out> --previous <out>/results.json \
   --fail-under 2 --fail-on-regression
```

Exit code 3 when the level is under `--fail-under` or when a criterion regressed. The script
only counts: a CI job needs a filled `findings.json`, so run the assessment with a headless
agent in the job, or commit the findings and re-score them. A level that moves because the
judgment changed is noise; keep the same profile and access between runs.

## Several repositories

`RD portfolio a/results.json b/results.json --out <dir>` writes `portfolio.md` and
`portfolio.json`: level per repository, the floor of the mean level, the weakest pillar, and
the criteria that block the most repositories. Fix those first: one shared template or one
platform change often closes them everywhere.

## What to say in chat

Lead with the level and its meaning. Then the facts that explain it, the shortest path to the
next level, what stays unverified, and the file links. Do not paste the report.
