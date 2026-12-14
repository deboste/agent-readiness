# Keep the audit portable and the judgment explicit

Accepted 2026-12-14. This records the existing distribution contract.

A reviewer needs to inspect a repository without installing its dependencies or giving
an agent network access. The same assessment must also work outside Claude Code.

Ship the instructions, rubric, reader and one standard-library CLI together. An agent
writes evidence and judgments. Python validates the findings, computes levels and renders
reports. Neither the file patterns nor a CI job can turn a hint into a passing judgment.
The offline simulator may project a change; it cannot edit the audit or its history.

The cost is maintaining both the CLI and the browser calculation. Compare projections
against `score --simulate` when changing either. Keep the contributor environment outside
the skill. Anyone adding a runtime import must preserve Python 3.9 and offline operation.

Full reports contain evidence. A public export starts with selected aggregates rather
than hiding private fields in the reader. A new field is private unless the export contract
explicitly allows it. See [the security policy](../../SECURITY.md).
