# Where a change belongs

One skill ships through several installers. The [plugin](../.claude-plugin/plugin.json),
[marketplace](../.claude-plugin/marketplace.json) and [Pi package](../package.json) point
at the same [skill](../skills/atlas-agent-readiness/SKILL.md). The [compatibility decision](decisions/002-skill-compatibility.md) explains why the plugin ID stays stable. `tools/sync_alias.py` keeps the old skill folder installable without symlinks. Both release ZIPs add LICENSE and
NOTICE. The developer tools, tests and example stories do not belong in that ZIP.

1. [Atlas Foundations](https://sdlc.atlases.dev/en/foundations/) owns the questions,
   levels and prerequisites. [check_atlas.py](../tools/check_atlas.py) compares both
   languages against a local checkout. The [catalogue](../skills/atlas-agent-readiness/criteria/atlas.json)
   and [signals](../skills/atlas-agent-readiness/criteria/signals.json) are separate: a file
   match never decides a status.
2. In [readiness.py](../skills/atlas-agent-readiness/scripts/readiness.py), `collect` reads files
   and local Git metadata. The assessor fills `findings.json`. `validate` checks the
   evidence contract; `score` writes `results.json` and a comparable history. Application
   scope and the access used matter. A change of assessor warrants a review of the evidence.
3. `render` builds the full reader from [report.html](../skills/atlas-agent-readiness/assets/report.html).
   `render_share` selects aggregates separately. Briefs and tickets contain untrusted evidence,
   not a grant of access. See the [design decision](decisions/001-offline-skill.md).
4. [make_example.py](../tools/make_example.py) runs the CLI against a fictional repository.
   Edit the [English](../tools/example/story_en.py) and [French](../tools/example/story_fr.py)
   stories together. Only the examples under `docs/` go to GitHub Pages; never put a real audit there.

[Verification and recovery](operations.md) · [Contributing](../CONTRIBUTING.md)
