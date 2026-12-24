# Keep both installation names working

Recorded 2026-12-25 for the [0.20.0 rename](../../CHANGELOG.md#0200---2026-12-24).

Existing users install `agent-readiness` from the command line, the plugin
marketplace and links in other projects. Some installers copy just the skill
directory. A link to a sibling directory would break outside the checkout.

Maintain one source in [atlas-agent-readiness](../../skills/atlas-agent-readiness/SKILL.md).
[The sync script](../../tools/sync_alias.py) produces a self-contained copy under
the old name. It changes only the discovery metadata. The plugin retains its
identifier and the release workflow ships both archives.

This duplicates files in Git. The [distribution tests](../../tests/test_distribution.py)
compare the old package with the expected copy, check the redirect and launch
both versions without site packages. The scanner checks both directories.
Developer tools stay outside both archives.

Before retiring either name, inventory external links and installer references,
test an upgrade from the old package and document the migration in the changelog.
