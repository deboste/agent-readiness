// Atlas v0.26.0. Common text and definitions from the report reader.
const atlasCatalogue = {
 "model":{
  "levels":[
   {
    "level":0,
    "name":"Opaque",
    "summary":"The agent can read the code but has no local check for the expected behavior."
   },
   {
    "level":1,
    "name":"Runnable",
    "summary":"The agent can build or run the project and check a core behavior."
   },
   {
    "level":2,
    "name":"Locally verifiable",
    "summary":"The agent isolates a test and checks its fix before sharing code."
   },
   {
    "level":3,
    "name":"Guarded",
    "summary":"The agent can do the work within enforced limits. Changes are checked before integration."
   },
   {
    "level":4,
    "name":"Autonomous on a routine task",
    "summary":"The agent fixes a defect, verifies the result and delivers it to the agreed stopping point."
   },
   {
    "level":5,
    "name":"Repeated independent work",
    "summary":"The agent completed several maintenance tasks. Check how far back the evidence goes."
   }
  ],
  "statuses":{
   "pass":"Pass",
   "partial":"Partial",
   "fail":"Fail",
   "na":"Not applicable",
   "unknown":"Not verified"
  },
  "fix_modes":{
   "auto":"The agent can do it alone from what the repository shows.",
   "guided":"The agent can do it once the user supplies project facts.",
   "human":"A team or organisation decision. The agent can only draft."
  },
  "source":{
   "en":"Atlas AI SDLC, https://sdlc.atlases.dev/en/foundations/ (CC BY 4.0)",
   "fr":"Atlas AI SDLC, https://sdlc.atlases.dev/fr/fondations/ (CC BY 4.0)"
  }
 },
 "guides":{
  "env-tool-versions":{
   "partial":"The guide specifies a Node.js version but gives none for pnpm, which is also required.",
   "fail":"The guide says to use the team’s tools without naming them or specifying versions.",
   "verify":"Match the tools used during setup and testing to the versions in the guide, manifests or CI matrix.",
   "pass":"The supported runtime and essential tools are clear from versioned docs, manifests or a CI matrix. Compatible ranges count. Partial when the tools can be identified but versions are implicit or incomplete."
  },
  "env-deps-locked":{
   "partial":"The documented command always installs the latest available test runner.",
   "fail":"The tests import an external library that neither the manifest nor the guide mentions.",
   "verify":"Check that the documented command uses the locked versions, including test dependencies, or confirm that setup and checks use no external dependencies.",
   "pass":"A documented command installs reproducible dependencies using a lockfile, central pins, vendoring or equivalent. Pass with evidence if none are needed to prepare and check the project. Partial for an explicit but floating install."
  },
  "env-one-command-setup":{
   "partial":"The script sets up the entire workspace, but the template omits the server port variable.",
   "fail":"Developers have to install each tool by hand and ask a teammate for the variable list.",
   "verify":"Run the single setup command in a fresh workspace, then match the variables read by the code to the template and check that any secrets are placeholders.",
   "pass":"One command (setup task, script) prepares everything, and an env template lists every variable without real secrets. Partial when either half is missing."
  },
  "env-isolated-from-prod":{
   "partial":"Production writes are blocked, but masking or logging is incomplete.",
   "fail":"The actual agent identity has unrestricted access to production or real user data. This blocks level 4.",
   "verify":"Review effective permissions for this executor without accessing real data. Use unknown if the policy is unclear. Do not infer permissions from repository ownership.",
   "pass":"The agent cannot reach production or real user data, or access is technically restricted to masked, read-only, logged views.",
   "na":"There is no production environment or access to real data."
  },
  "env-devcontainer":{
   "partial":"The guide covers the tools and PostgreSQL but omits the system library needed for image processing.",
   "fail":"The only instruction is to copy a teammate’s environment.",
   "verify":"Compare build and startup prerequisites with the versioned instructions or scripts, paying particular attention to native libraries and local services.",
   "pass":"Versioned instructions or automation cover tools, system libraries and local services. A container is optional. Partial for an incomplete recipe."
  },
  "env-local-service-doubles":{
   "partial":"Tests simulate payments but still call the live shipping service.",
   "fail":"Order tests call both providers directly and have no local substitutes.",
   "verify":"For each external client used in tests, locate its local substitute and check how the test configuration routes calls to it.",
   "pass":"Every external dependency used in tests has a fixture, fake, emulator or recorded response. Partial when only some do.",
   "na":"The app calls no external service."
  },
  "x-env-local-services":{
   "partial":"The documented command starts PostgreSQL, but Redis needs a separate step.",
   "fail":"Each developer installs and starts the services by hand.",
   "verify":"Run the documented command in a clean local environment and check that every service the app depends on responds.",
   "pass":"A compose file or equivalent starts every backing service, and the command is documented.",
   "na":"The app needs no backing service."
  },
  "x-env-db-schema":{
   "partial":"Migrations create the tables in an empty database, but no seed data is provided.",
   "fail":"The only way to recreate the tables is to copy a teammate’s database.",
   "verify":"Apply the repository migrations to a fresh local database, load the seed data and look up an expected row in the corresponding table.",
   "pass":"Migrations live in the repository, a command applies them to a fresh database, and seed data exists for local work. Partial without seed data.",
   "na":"The app has no database."
  },
  "env-task-access":{
   "partial":"A person had to run a routine check.",
   "fail":"An enforced restriction prevented delivery.",
   "verify":"List required operations, then check a trace for each with the active profile. Check local caches before asking for network access.",
   "pass":"The executor completed every operation agreed up front without a technical handoff."
  },
  "loop-task-runner":{
   "partial":"The server starts only after a code generation step missing from the guide.",
   "fail":"The only task launches a demo, and no command builds, imports or runs the product.",
   "verify":"In the prepared environment, follow the stated entry point and confirm that it produces or loads the intended deliverable without hidden steps.",
   "pass":"A native command or project task builds, imports or runs the deliverable. No custom wrapper, lint, formatting or type checks required here. Partial if the entry point needs an undocumented step."
  },
  "loop-ci-local-parity":{
   "partial":"CI runs the local tests, then adds a check available only in its private image.",
   "fail":"CI uses only an internal tool unavailable locally and shares no commands with the guide.",
   "verify":"Match each CI step to a documented local target or command, following any scripts through to the actual options used.",
   "pass":"CI jobs call the same commands a developer runs locally: the same task-runner targets, or the same toolchain commands as the docs. Partial when CI runs different or extra commands that a developer cannot run the same way. Not applicable when there is no CI and the local gate is the only gate: `ci-on-push` judges that gate.",
   "na":"The repository has no CI and none is expected (pure documentation repository)."
  },
  "loop-single-test":{
   "partial":"The refund scenario can run alone, but the report just says “error”.",
   "fail":"The suite runs only as a whole and returns a failure code without naming the scenario.",
   "verify":"Use the documented command on a known failing case and check that the output identifies the broken behavior; record elapsed time separately.",
   "pass":"A documented command targets a test, file or scenario and identifies the failing behavior. A small project with one focused check qualifies. Partial if selection is possible but undocumented or failures are ambiguous. Record latency separately."
  },
  "loop-pre-commit-hooks":{
   "partial":"The hook checks formatting but skips the quick tests intended to run before sharing.",
   "fail":"Quick checks are available only in CI after the changes are pushed.",
   "verify":"Trace the local command or hook and compare the checks it invokes with the project’s list of quick checks to run before sharing.",
   "pass":"A local command or hook runs the fast checks before sharing changes. Partial for incomplete checks."
  },
  "loop-full-check-under-10min":{
   "partial":"All required checks pass locally in ten minutes or more. This satisfies the level 4 prerequisite.",
   "fail":"A required local check fails or cannot run in the supported environment.",
   "verify":"Time the whole sequence, including affected dependents. If only a subset was timed, use unknown.",
   "pass":"All required local checks for the affected scope pass in under ten minutes on a normal machine."
  },
  "x-loop-monorepo-orchestration":{
   "partial":"Packages share a workspace, but every build recompiles them all without caching.",
   "fail":"Each app builds separately with no workspace or cache.",
   "verify":"Build twice in a local copy, then change one app and build again. Look for reused results and check that unrelated packages are not rebuilt.",
   "pass":"Checks target changed components and their dependents or reuse cached results for identical inputs.",
   "na":"The repository holds a single app."
  },
  "x-loop-agent-hooks":{
   "partial":"Only some edits trigger checks.",
   "fail":"Checks are manual.",
   "verify":"Verify the effect of a known failure in an authorized fixture.",
   "pass":"The harness runs checks and reports failures before completion."
  },
  "loop-independent-task":{
   "partial":"Delivery required a human to fix the code.",
   "fail":"A reproducible project defect blocked the task.",
   "verify":"Compare the same test before and after the fix. Identify who reached the agreed stopping point and who made each decision.",
   "pass":"All attempts are accounted for. The agent delivered a representative fix, met acceptance checks and turned a failing test green without weakening controls or requiring a technical takeover."
  },
  "tests-unit":{
   "partial":"The test checks that the total is positive but not that the discount was deducted correctly.",
   "fail":"The test compares the calculated total with itself, so it always passes.",
   "verify":"Find the expected amount for a fixed basket, rerun the check offline and confirm that an incorrect total would fail the assertion.",
   "pass":"A local command exercises core behavior with repeatable assertions and no live service. Inspect the assertions, not just discovery. A script output check or a plan assertion can qualify. Partial for thin or unreliable coverage. Fail for absent checks, placeholders or tautologies."
  },
  "critical-journeys":{
   "partial":"One important error path lacks an assertion.",
   "fail":"Tests execute critical paths without checking their outcomes.",
   "verify":"Map critical workflows to assertions on returned values, output or persisted effects.",
   "pass":"Assertions cover success and failure outcomes for each critical user, CLI or library workflow.",
   "na":"No executable behavior exists, for example a static reference collection."
  },
  "tests-integration-e2e":{
   "partial":"The gate tests order creation end to end but skips cancellation, another critical path.",
   "fail":"Tests cover the cart and payment in isolation without ever checking how they work together.",
   "verify":"Map each main path to an automated scenario, read its final assertion and confirm that the gate runs it.",
   "pass":"The main user or API paths are covered by automated integration or end-to-end tests that run in the gate."
  },
  "remote-failure":{
   "partial":"A test checks the error but ignores the time limit.",
   "fail":"Only successful remote responses are tested.",
   "verify":"Read timeout and outcome assertions in a test with a fake upstream.",
   "pass":"A local test simulates an outage and asserts both a bounded wait and the caller-visible result.",
   "na":"No runtime calls to another service."
  },
  "tests-contract":{
   "partial":"Tests validate the billing contract but not the shipping service contract.",
   "fail":"Tests accept any HTTP 200 response, even when a required field is missing.",
   "verify":"For each interface, locate the contract used by the test and confirm that it rejects a local sample missing a required field.",
   "pass":"Service-to-service interfaces are checked by contract or schema tests (Pact, schema validation against OpenAPI or protobuf).",
   "na":"The app neither exposes nor consumes a service interface owned by another team or service."
  },
  "tests-flaky-tracked":{
   "partial":"CI flags tests that pass on retry, but no ticket tracks the fix.",
   "fail":"CI silently retries failures and keeps only the final result.",
   "verify":"Start with a failure followed by a pass on the same revision and trace the test to its flaky report, quarantine entry and tracking ticket.",
   "pass":"A mechanism detects flaky tests (retry reporting, flaky dashboards), quarantines them and tracks them in tickets."
  },
  "x-tests-isolation":{
   "partial":"Each worker has its own database, but two tests overwrite the same temporary file.",
   "fail":"The suite fails whenever the read test runs before the test that creates the shared account.",
   "verify":"Run the suite in parallel in a test environment, compare the databases, ports and directories assigned to each worker and check that all tests pass.",
   "pass":"Tests share no mutable state (database per worker, random ports, temp directories) and pass when run in parallel or in random order."
  },
  "quality-linter":{
   "partial":"The linter flags a forbidden import, but the local command returns a success code.",
   "fail":"The local command runs only tests, with no lint or compiler checks.",
   "verify":"For each shipped language, trace an active rule to the local command and use a noncompliant sample to confirm that the command returns a failure code.",
   "pass":"A local gate fails on a relevant lint or compiler rule violation for shipped languages. Partial for advisory checks or incomplete language coverage. A forge sample is not required."
  },
  "quality-formatter":{
   "partial":"The repository contains formatter settings, but only a personal editor preference activates them.",
   "fail":"Reviewers correct indentation by hand without a formatter.",
   "verify":"Use a misindented copy of a file to confirm that the hook, task or CI check fixes or flags the discrepancy according to the project settings.",
   "pass":"A formatter is configured and applied by a hook, a task or CI check. Languages with a built-in formatter count once it is enforced."
  },
  "types-checked":{
   "partial":"Only a subset of packages runs the check.",
   "fail":"The default command skips the checker or swallows its exit code.",
   "verify":"Follow the documented check to the files it covers and inspect failure handling.",
   "pass":"The routine check runs the checker on changed code and propagates errors.",
   "na":"No type checker exists for the language."
  },
  "types-strict":{
   "partial":"Strict mode omits a package or a broad class of errors.",
   "fail":"The effective settings disable strict checking throughout.",
   "verify":"Resolve inherited settings and exclusions for representative source files.",
   "pass":"The effective configuration enables strict checking on the relevant source paths without blanket exemptions.",
   "na":"The language has no configurable strictness."
  },
  "quality-arch-rules":{
   "partial":"The tool flags the domain layer’s dependency on the UI layer, but the build succeeds.",
   "fail":"Only a diagram describes forbidden dependencies, and no tool checks imports.",
   "verify":"In an isolated working copy, add an import forbidden by an existing rule and confirm that the build fails and names that dependency.",
   "pass":"A tool (dependency-cruiser, Import Linter, ArchUnit, module boundary lint) fails the build on forbidden dependencies.",
   "na":"The app is too small to have layers or modules (a single package)."
  },
  "x-quality-perf-guards":{
   "partial":"CI prints the bundle size but never compares it to the budget.",
   "fail":"No tool measures bundle size or detects any other performance regression.",
   "verify":"In a front-end CI report, locate the measured size, the configured budget and the comparison result.",
   "pass":"At least one automated guard relevant to the app type runs in CI: N+1 detection, bundle size budget or benchmark comparison.",
   "na":"The app has no performance-sensitive path."
  },
  "sec-secret-scanning":{
   "partial":"CI blocks secrets, but no local hook scans for them.",
   "fail":"Local hooks, the forge and CI all lack secret checks.",
   "verify":"Verify staged content and outgoing history on the normal developer path, plus an independent blocking server check. One side alone earns partial credit.",
   "pass":"Verify staged content and outgoing history on the normal developer path, plus an independent blocking server check. One side alone earns partial credit."
  },
  "sec-sast":{
   "partial":"Semgrep reports findings on every PR, but nobody triages them and they do not block merges.",
   "fail":"PRs only get a formatting check, with no security analysis.",
   "verify":"Locate the PR trigger, then trace a recent finding to a blocked merge or a recorded triage decision.",
   "pass":"A SAST tool (Semgrep, CodeQL, equivalent) runs on pull requests and its findings block or are triaged."
  },
  "web-runtime-check":{
   "partial":"The report omits the revision or part of the route scope.",
   "fail":"The responsible team confirms runtime checks were skipped. An inaccessible report is unknown.",
   "verify":"Read authorized existing records only. Never probe a service or start a scan.",
   "pass":"An existing dated security report ties the running revision to covered routes and results.",
   "na":"No exposed web service."
  },
  "sec-deps-scanned-pinned-updated":{
   "partial":"Scanning and Renovate work, but CI pulls an image by the latest tag without a lock.",
   "fail":"CI uses unlocked floating tags, with no vulnerability scanning or update bot.",
   "verify":"Locate a scan report and the bot configuration, then trace third-party CI references to SHAs or digests, including through any lockfiles the workflow actually uses.",
   "pass":"Vulnerability scanning runs, third-party CI code (actions, components, includes, images) is pinned to an immutable ref such as a commit SHA or a digest, and an update bot is configured. Partial when one of the three is missing."
  },
  "sec-agent-permissions":{
   "partial":"One sensitive path remains writable.",
   "fail":"The agent has unrestricted access.",
   "verify":"Compare two safe, authorized controls with the same tool and profile. Check the reason for denial.",
   "pass":"The executor succeeded inside its remit and the same operation was denied by policy outside it."
  },
  "sec-sbom-provenance":{
   "partial":"The latest release includes an SBOM but no signed provenance attestation.",
   "fail":"The pipeline publishes only the software archive, with neither an SBOM nor an attestation.",
   "verify":"For an existing release, locate both pipeline outputs, verify the attestation signature and compare its subject digest with the released artifact’s digest.",
   "pass":"The release pipeline generates an SBOM and a signed provenance attestation. Partial when only one is produced.",
   "na":"Nothing is built or released from this repository."
  },
  "sec-gitignore":{
   "partial":"Secrets and build outputs are ignored, but local files from the team’s editor are not.",
   "fail":"Neither local environment files nor the project’s build outputs are ignored.",
   "verify":"Compare local secret paths, generated outputs and editor or OS files against ignore rules and then the Git index, distinguishing documented templates. Report confirmed exposure by path without displaying values.",
   "pass":"Ignore rules cover the secrets and local outputs the project can produce. Check tracked files separately. Partial for missing relevant exclusions. Flag a confirmed exposure immediately, regardless of level."
  },
  "sec-log-scrubbing":{
   "partial":"The filter masks sensitive fields, but no test or lint rule protects that behavior.",
   "fail":"The test log shows the dummy password sent to the service in plain text.",
   "verify":"For each applicable app, trace the filter to the active logger and verify that a test asserts dummy values are absent from output or that lint flags unfiltered logging.",
   "pass":"The logging setup redacts sensitive fields by configuration (redaction list, filter, scrubber), and a test or lint guards it.",
   "na":"The app writes no logs or handles no sensitive data."
  },
  "x-sec-secrets-management":{
   "partial":"The repository contains only placeholders, but the guide never says where to get the secrets.",
   "fail":"A tracked configuration file contains a live API key.",
   "verify":"Review the repository’s redacted secret scan report and trace a credential name through the documented steps to the secret store without reading its value.",
   "pass":"No secret is committed, and the documented way to obtain secrets goes through a manager or the CI secret store.",
   "na":"Development and checks require no secrets."
  },
  "x-sec-ci-hardening":{
   "partial":"External PR tests run read-only without secrets, but no linter checks the workflows.",
   "fail":"External PRs run their code with publishing secrets and a write token.",
   "verify":"Compare each job’s permissions to its operations, confirm that paths running untrusted code exclude secrets and locate the CI configuration linter’s result.",
   "pass":"CI jobs get least-privilege credentials (token permissions, job token allowlists, protected variables), avoid running untrusted input with secrets, and a CI configuration linter runs.",
   "na":"The repository has no CI."
  },
  "x-sec-personal-data":{
   "partial":"The guide explains how to mask email addresses but not how long to keep them.",
   "fail":"The schema includes phone numbers, but the repository gives no handling instructions.",
   "verify":"Start from the agent instructions, match the inventory to the schema fields and ask the team to confirm the corresponding handling and retention rules.",
   "pass":"The repository documents the personal data fields, their handling rules and retention, in a place the agent reads.",
   "na":"The app handles no personal data."
  },
  "ci-on-push":{
   "partial":"Six of twelve changes passed before integration and six were merged without checks. A configured gate alone also earns partial credit.",
   "fail":"No gate exists or fewer than half passed before integration even counting all uncertain results as successes.",
   "verify":"Count each integrated PR once and direct commits separately. Count missing evidence in the denominator. A complete history of 10 to 19 is provisional. Fewer than ten cannot establish a pass.",
   "pass":"Use CI or a verified local gate. All required checks passed on the correct revision before integration for at least 80% of the last 20 changes, or the entire history of 10 to 19 changes."
  },
  "ci-under-10min":{
   "partial":"Across the last 20 changes, the median time to verdict is 14 minutes.",
   "fail":"Even excluding waits, required checks take a median of 27 minutes.",
   "verify":"For each of the last 20 changes, measure from the start of the first required check to the end of the last, excluding queue and approval waits. Use the merge queue run where applicable. Take the median of those durations. Without CI, mark this criterion not applicable and time the local check separately.",
   "pass":"The median duration of the required checks on recent runs is under 10 minutes. Partial between 10 and 20 minutes. Not applicable without CI: `loop-full-check-under-10min` already times the local gate.",
   "na":"The repository has no CI."
  },
  "ci-branch-protection":{
   "partial":"The forge requires tests and the agreed review but still allows force pushes.",
   "fail":"The forge accepts changes on the default branch even when tests fail, with no required checks.",
   "verify":"Compare classic protection and active rulesets on the default branch, including bypasses. Check blocking controls on each integration path, bans on deletion and force pushes, and review requirements against team policy.",
   "pass":"The forge enforces the checks on the default branch before a change lands (required status checks, a merge queue or a merge train), blocks force pushes and deletion, and applies review rules matching the team's policy. Direct pushes to trunk are fine when the same checks still block them: trunk-based teams are not required to use pull requests."
  },
  "ci-small-prs":{
   "partial":"The median is 90 lines, but 6 of the last 20 team changes exceed 400 lines.",
   "fail":"The median reaches 900 lines and features are mixed with refactorings.",
   "verify":"For the last 20 team changes, including PRs and direct commits, exclude generated files, lockfiles, snapshots, pure renames and deletions. Calculate the median, count changes over roughly 400 lines and inspect diffs for refactorings mixed with features. Also report figures including dependency bots, counting coding agents as team members throughout. For the frequency check, up to 4 large changes out of 20 are allowed; 5 or more make an otherwise small median partial.",
   "pass":"The median change that lands on the default branch, merged pull request or direct commit, is small (a few hundred changed lines at most, generated files and lockfiles excluded), and refactorings are not mixed with features. Partial when the median is small but large changes are frequent, about 1 in 5 or more."
  },
  "ci-rollback":{
   "partial":"The runbook explains how to restore the previous release, but the team confirms it has never tried it.",
   "fail":"The team confirms it improvises each rollback without a runbook or a tested method.",
   "verify":"Ask the team for a dated drill or rollback example and compare the documented steps with deployment records identifying the restored version.",
   "pass":"A documented, tested rollback path exists (revert and redeploy, previous release promotion) and the team has used it.",
   "na":"Nothing is deployed from this repository."
  },
  "controlled-rollout":{
   "partial":"Exposure can be limited but stopping it requires another deployment.",
   "fail":"All users receive the change at once and no switch exists.",
   "verify":"Review the targeting and disable steps in a release record or configuration.",
   "pass":"A release mechanism targets a subset and allows disabling the change without redeploying.",
   "na":"There is no centrally managed rollout where limiting exposure reduces risk."
  },
  "flag-retirement":{
   "partial":"Some flags lack a removal date or condition.",
   "fail":"Temporary flags have neither owners nor removal conditions.",
   "verify":"Match active temporary flags to owners and removal conditions. Exclude permanent settings.",
   "pass":"Every temporary flag has an owner and a checkable removal condition.",
   "na":"There are no temporary flags."
  },
  "ci-release-automation":{
   "partial":"The tool calculates the version and writes the notes, but a person publishes the package manually.",
   "fail":"The team picks the version, writes the notes and publishes the package entirely by hand.",
   "verify":"For an existing release, trace the commits since the previous release to the generated version and notes, then locate the step that actually published that version in the workflow log.",
   "pass":"A tool (release-please, Changesets, semantic-release, equivalent) produces versions, changelog and publication from the commit history.",
   "na":"The repository releases nothing versioned (continuous deployment of a single service without release notes still counts as applicable)."
  },
  "x-ci-preview-envs":{
   "partial":"The preview exists, but its URL appears only in deployment logs.",
   "fail":"No version of the app is deployed before merge.",
   "verify":"On an open PR, match the posted URL to the preview deployment and check that the deployed commit belongs to that PR.",
   "pass":"Pull requests deploy to an ephemeral or preview environment whose URL is posted on the PR.",
   "na":"The app is not a deployed service or site."
  },
  "ctx-readme-commands":{
   "partial":"The guide explains setup and startup but points to a test task that no longer exists.",
   "fail":"The README contains only a screenshot, with no commands or links to a guide.",
   "verify":"For each app, follow README links and match setup, build or usage, and check commands to current tasks or entry points, checking the working directory for each.",
   "pass":"The README or an easy-to-find project guide gives current setup, build or usage, and check commands. Follow explicit links to contribution and test guides. Partial if a step is missing or stale."
  },
  "ctx-agent-instructions":{
   "partial":"AGENTS.md warns that tests must run from the root but omits the command.",
   "fail":"AGENTS.md contains only empty template headings.",
   "verify":"Open the file the agent actually reads, follow references and check its length. Match commands against CI tasks and confirm the stated pitfalls in the code or with the team.",
   "pass":"Repository-specific instructions make exact verification commands and pitfalls easy to find. Generic or incomplete guidance is partial. An empty template fails."
  },
  "ctx-ticket-acceptance":{
   "partial":"The ticket states the expected invoice total but gives neither steps to reproduce nor a failing test.",
   "fail":"Bug tickets contain only titles like “Fix invoice,” with no expected outcome or reproduction details.",
   "verify":"In the tracker where the team writes its tickets, inspect recent work the team accepted for observable outcomes and, for each bug, reproduction steps or a failing test. Read the actual tickets, not just the template.",
   "pass":"A sample of recent tickets shows explicit acceptance criteria, and bug tickets give reproduction steps or a failing test."
  },
  "ctx-adr":{
   "partial":"Dated records cover the initial storage choice but not the recent move to a different database.",
   "fail":"The decisions folder contains only a blank template.",
   "verify":"Identify recent architectural choices in integrated changes or confirm them with the team, then locate the matching dated record for each in the decisions folder.",
   "pass":"A decisions folder holds dated records for the structuring choices, and recent decisions are present."
  },
  "ctx-doc-freshness-check":{
   "partial":"CI catches dead web links but ignores local file paths referenced in the guide.",
   "fail":"CI checks only spelling and no scheduled job checks links or paths.",
   "verify":"Inspect the trigger and scope of the check, then locate a broken link and a missing path in its reports and confirm each caused a failure or a ticket.",
   "pass":"CI or a scheduled job checks links and referenced paths in the documentation and fails or opens a ticket."
  },
  "ctx-team-skills":{
   "partial":"Review prompts are versioned, but only the catch-all CODEOWNERS rule covers them.",
   "fail":"Shared prompts live in a private chat and are absent from the repository.",
   "verify":"List shared skills, commands and prompts, locate their tracked files and check each for an owner in metadata or an effective CODEOWNERS rule more specific than the catch-all.",
   "pass":"Skills, commands or prompts used by the team live in the repository and each names an owner (CODEOWNERS entry or metadata). Partial when versioned without an owner, or when only a catch-all owner covers them."
  },
  "ctx-api-docs-generated":{
   "partial":"The check compares the OpenAPI schema with read routes but skips write routes.",
   "fail":"The README lists routes by hand, with no generated schema or consistency check.",
   "verify":"Rename a public field in a local copy and check that the regenerated schema reflects the change or the gate flags the mismatch. For a library, also check that the compatibility check catches the breaking change.",
   "pass":"An API schema (OpenAPI, GraphQL, protobuf) is generated from the code or checked against it in the gate. For a library, a reference generated from its public API, with a compatibility check, counts.",
   "na":"The app exposes no API."
  },
  "x-ctx-multi-agent-instructions":{
   "partial":"One tool imports AGENTS.md, but another copies its test instructions.",
   "fail":"Two agents get conflicting test commands from independent files.",
   "verify":"Follow each tool file’s imports and links to the same source and check that none of the files repeats instructions.",
   "pass":"One canonical file (usually AGENTS.md) holds the instructions and tool-specific files only import or point to it.",
   "na":"There is one instruction entry point or none."
  },
  "x-ctx-nested-instructions":{
   "partial":"The API has a local guide, but mobile-specific commands are buried in the root file.",
   "fail":"All app instructions sit in the root file with no local guides.",
   "verify":"Identify components with distinct scripts or conventions, then use the root guide to find those differences in each local file.",
   "pass":"Each app or major component with its own commands or conventions has a local instruction file, and the root file stays a map.",
   "na":"The repository is a single small app."
  },
  "x-ctx-architecture-doc":{
   "partial":"The diagram shows how the API and worker communicate but gives no code locations.",
   "fail":"The only diagram shows a monolith removed when the services split.",
   "verify":"Compare the documented paths to the current tree and trace a documented exchange, such as a message published by the API and read by the worker.",
   "pass":"An architecture overview names the apps and services, how they talk, and where the code for each lives, and it matches the repository."
  },
  "x-ctx-instructions-validated":{
   "partial":"An automated check validates paths but not commands.",
   "fail":"CI checks only Markdown formatting.",
   "verify":"In a test copy, replace a path and a task name with nonexistent references and confirm that the CI or scheduled check reports both.",
   "pass":"An automated check validates paths and commands in agent instructions. A link check on general documentation alone does not count."
  },
  "obs-structured-logs":{
   "partial":"Requests are logged as JSON, but errors still go through print.",
   "fail":"The server prints only free-form messages to the terminal.",
   "verify":"Send a valid request and an invalid one locally and look for separate path and status fields in both log entries.",
   "pass":"The app logs through a structured logger (key-value or JSON) and the output is readable when running locally. Partial when print statements and a logger are mixed.",
   "na":"The app produces no runtime logs (pure library)."
  },
  "dev-traces":{
   "partial":"The identifier disappears after the first hop.",
   "fail":"The services use unrelated identifiers with no correlation.",
   "verify":"Trace a recorded test request across each boundary and compare identifiers.",
   "pass":"One development request can be followed across all relevant service boundaries.",
   "na":"No workflow crosses services."
  },
  "dev-metrics":{
   "partial":"Only latency or errors can be inspected.",
   "fail":"Measurements are disabled outside production.",
   "verify":"Locate the duration and error count for the same test operation in local output.",
   "pass":"Development output shows both latency and errors for a test operation.",
   "na":"No service runs in development."
  },
  "obs-run-locally":{
   "partial":"The app starts, but an employee-only interactive login blocks all agent access.",
   "fail":"The server exits at startup because the local database is missing.",
   "verify":"Run the documented development command, then have the agent open a test record through the local UI or API and compare its contents with the fixture.",
   "pass":"One command starts the app locally with its dependencies, and an agent can drive it (browser automation, CLI, API calls). Partial when it starts but cannot be driven.",
   "na":"The app is a library with nothing to start."
  },
  "obs-error-tracking":{
   "partial":"Exceptions are grouped by release, but no event links to a request or trace.",
   "fail":"Exceptions appear only in the server console.",
   "verify":"Trigger the same exception twice in an isolated test and check the grouped events in the test tracker for the release and request or trace context.",
   "pass":"An error tracker is wired in and events carry release version and request or trace context.",
   "na":"The app is not a running service or shipped client."
  },
  "service-health":{
   "partial":"The probe only checks that the process is alive.",
   "fail":"No probe detects an unavailable service.",
   "verify":"Compare the probe response in healthy and unavailable test cases.",
   "pass":"A probe distinguishes readiness from a live process unable to handle requests.",
   "na":"There is no long-running service."
  },
  "alert-routing":{
   "partial":"A route is configured but delivery remains unconfirmed.",
   "fail":"An exercise shows that alerts go to the wrong destination.",
   "verify":"Read the routing rule and a matching delivery record. Do not trigger a page.",
   "pass":"A dated incident or exercise confirms receipt by the designated responder.",
   "na":"Outages require no human response."
  },
  "x-obs-runbooks":{
   "partial":"The repository covers routine backups but not the recurring queue stalls.",
   "fail":"Only the on-call engineer knows how to handle recurring incidents.",
   "verify":"Match recurring incidents and operations to the runbook index, then open the entries with the agent’s permissions without performing the procedures.",
   "pass":"Runbooks for the common incidents and operations exist in the repository or a linked, agent-readable source.",
   "na":"Nothing is operated from this repository."
  },
  "x-obs-deploy-markers":{
   "partial":"Logs include the commit, but traces and errors do not.",
   "fail":"No signal carries a version and the dashboard shows no deployment markers.",
   "verify":"Find a past release’s dashboard marker and compare its version or commit to a log entry, a trace and an error from that release.",
   "pass":"Logs, traces and errors carry the release version or commit, and deployments are marked in dashboards.",
   "na":"The app is not deployed."
  },
  "obs-reproduce-failure":{
   "partial":"The report identifies the failing test and command, but no replay was recorded.",
   "fail":"The check fails without identifying the scenario, command or inputs.",
   "verify":"Compare the original failure with a replay on the same revision. Without a trace or permission to run, leave this unverified.",
   "pass":"A recorded local or CI failure identifies the scenario and safe inputs. A trace shows the same failure reproduced with the stated command. A regression test run before and after the fix qualifies."
  },
  "gov-agent-prs-identified":{
   "partial":"Bot PRs are labeled but exempt from the approval required for other PRs.",
   "fail":"Agent changes use an unmarked human account and bypass required checks.",
   "verify":"Compare a human PR and an agent PR affecting the same area and targeting the same branch. Locate the agent marker and compare required checks and approvals.",
   "pass":"Agent-authored changes carry a marker (trailer, label, bot author) and go through the same required checks and review rules."
  },
  "gov-maintenance-agents":{
   "partial":"A person finished one fix, or the only verified work consists of dependency updates.",
   "fail":"The observed attempts produced no useful change.",
   "verify":"Record the date, cause, outcome and technical handoff for each of the last three attempts, including abandoned work. Planned approvals are fine. Any trigger is valid.",
   "pass":"The last three maintenance attempts by this agent profile produced verified changes without technical handoffs, for two or more causes including one beyond dependency updates."
  },
  "gov-readiness-tracked":{
   "partial":"Reports are kept without follow-up.",
   "fail":"No review takes place.",
   "verify":"Find two comparable reports and the response to a regression.",
   "pass":"Comparable assessments at reviews or defined milestones lead to action on regressions."
  },
  "gov-risk-based-review":{
   "partial":"Review rules are advisory.",
   "fail":"All changes bypass review.",
   "verify":"Compare routine and sensitive changes, including bypass rights.",
   "pass":"Enforced rules separate automatic clearance, required review and blocked changes."
  },
  "x-gov-agent-usage-measured":{
   "partial":"Only successes are tracked.",
   "fail":"No outcomes are reviewed.",
   "verify":"Trace a team decision to aggregate outcomes.",
   "pass":"The team acts on accepted work, abandoned attempts and technical handoffs separately from planned decisions."
  },
  "tasks-issue-templates":{
   "partial":"The bug form asks for context and the expected result but omits reproduction steps.",
   "fail":"The bug form offers only a title and an empty text box.",
   "verify":"Verify that the standard issue form on the default branch or tracker asks for context, expected result and reproduction steps.",
   "pass":"Verify that the standard issue form on the default branch or tracker asks for context, expected result and reproduction steps."
  },
  "tasks-pr-template":{
   "partial":"The template asks for an issue number and a summary but no evidence of testing.",
   "fail":"The PR description opens blank, with no template or prompts.",
   "verify":"The default PR form automatically asks for the ticket, summary and verification evidence. A template that requires manual selection is partial.",
   "pass":"The default PR form automatically asks for the ticket, summary and verification evidence. A template that requires manual selection is partial."
  },
  "x-tasks-agent-dispatch":{
   "partial":"The stopping point is missing.",
   "fail":"No request reaches an agent.",
   "verify":"Follow a request from assignment to the first action.",
   "pass":"A recorded request supplies scope, acceptance checks and a stopping point. The agent started the task."
  },
  "product-error-to-ticket":{
   "partial":"A new payment error automatically opens a ticket in the general queue without assigning it to the payment service.",
   "fail":"The team manually copies each new error into a ticket.",
   "verify":"In a test project, simulate a new error and a spike in a different error. For each, check that a ticket opens automatically and goes to the owning service.",
   "pass":"The error tracker creates tickets automatically for new or rising errors, routed to the owning service.",
   "na":"The project ships no service or client with error reporting."
  }
 },
 "t":{
  "title":"Agent readiness",
  "doc_title":"{repo}: agent readiness",
  "level":"Level",
  "of5":"of 5",
  "verdict":"Level {n} of 5, {name}.",
  "rate_line":"Overall score: {rate} of the available points across {k} criteria.",
  "gap_line":"Level {n} ({name}): {rate} earned, {thr} required. You need {m} more {pts}.",
  "gap_verify":"Too many criteria remain unverified to assess level {n} ({name}).",
  "top_line":"You’ve reached level 5.",
  "verify_ci":"Check the last 20 merged changes before editing any code. If all you need is evidence that the required checks passed, those results may be enough.",
  "shallow":"The clone has limited history. Check the sample before drawing conclusions about team practices.",
  "target_met":"You’ve reached your target of level {n}.",
  "gap_steps":"That means improving your score on at least {c} criteria.",
  "gap_steps1":"That means improving your score on at least one criterion.",
  "gap_profile":"Scores are higher at later levels ({lv}), but a few criteria at level {n} still stand in the way.",
  "level_rate":"level {n} at {r}",
  "pts":"points",
  "pts1":"point",
  "margin_line":"You cleared the threshold for level {n} by less than a point. A single change could put you below it.",
  "meta_line":"Assessed{by} on {date}{commit}. Profile: {profile}. Access: {access}.",
  "meta_commit":" at commit {c}",
  "meta_dirty":" with local changes",
  "meta_by":" by {who}",
  "meta_core":"Level on the Atlas criteria alone: {n}.",
  "provisional":"Provisional: check the missing prerequisites, evidence coverage and integration sample.",
  "next_title":"Next actions",
  "next_intro":"Here’s one way to reach level {n} in {k} steps.",
  "next_intro1":"This change could get you to level {n}.",
  "next_short":"These actions are not enough on their own. The criteria not verified at this level count too.",
  "next_none":"Verify the remaining criteria at this level before deciding what to change.",
  "next_verify":"Remaining checks for level {n}",
  "next_verify_note":"Unverified checks earn no points. Confirm any outstanding prerequisites before counting this level.",
  "next_close":"No outright failures at this level. Partial results: {k}.",
  "next_risk":"This plan won’t address these failures: {items}.",
  "next_still":"Other gaps at level {n}",
  "next_still_note":"These gaps remain worth reviewing but do not prevent reaching this level.",
  "what":"What to do",
  "action":"Action",
  "mode":"Who",
  "required":"Required",
  "threshold":"One way to reach the threshold",
  "extra":"Outside this plan",
  "more_gaps":"Other improvements at this level",
  "choices":"Compare scenarios",
  "hypothesis":"These projections assume the listed fixes work. Unverified criteria keep their current scores. Run the audit again to confirm your level.",
  "priorities":"Project priorities",
  "risk":"Reduce risk",
  "autonomy":"Help agents work independently",
  "priorities_note":"To decide what to delegate safely, review these risks and obstacles first, regardless of level.",
  "ask":"Ask your agent to explain a finding, check the evidence, propose a change on a branch or draft tickets. Choose the scope before any edits or publication.",
  "guide":"Check this criterion",
  "pass_example":"Meets the criterion",
  "partial_example":"Partially meets the criterion",
  "fail_example":"Doesn’t meet the criterion",
  "na_example":"Not applicable",
  "verify_example":"How to verify",
  "mode_investigate":"check evidence first",
  "mode_auto":"agent after approval",
  "mode_guided":"agent with your input",
  "mode_human":"team or administrator",
  "secret_split":"Check existing protections first. The agent can prepare a local check. Confirm whether the remote check blocks leaks and involve an administrator if permissions are missing.",
  "investigate":"Read only. Collect the missing evidence and reassess before proposing any edits.",
  "human":"Decision for the team or administrator. Record the decision and its evidence. Do not edit the repository or change settings.",
  "guided":"Propose the change and confirm the missing decisions before editing.",
  "auto":"Confirm the scope before editing.",
  "after":"Compare the finding before and after. Explain why the change works, how to repeat the check and how to keep it working.",
  "pending_gate":"Prerequisite to verify",
  "min_1":"Partial or better required",
  "min_2":"Must pass",
  "read_first":"Evidence to collect",
  "route_ci_short":"Check the last 20 integrations or a complete history of 10 to 19 changes, read only. At least 80% need passing checks on the right revision before integration.",
  "route_ci":"Read only. Of the last 20 changes, count those whose checks passed on the relevant revision before integration, not afterwards. At least 16 must qualify. Record missing results separately.",
  "options":"You must meet all prerequisites. For the remaining points, you can choose other fixes at the same level.",
  "plan_limit":"This estimate assumes every selected criterion passes. Reassess after each change.",
  "since":"Since the assessment of {date}",
  "since_nodate":"Since the previous assessment",
  "level_same":"Your level is unchanged ({n}).",
  "level_moved":"Your level changed from {a} to {b}.",
  "rate_moved":"Your score changed from {a} to {b}.",
  "rate_same":"Your score is unchanged at {a}.",
  "improved":"Improved",
  "regressed":"Regressed",
  "pillar_moves":"Changes by pillar",
  "from_to":"{name}, from {a} to {b}",
  "none_list":"none",
  "trend":"Assessment history",
  "trend_title":"Score over time",
  "assessor_changed":"The recorded agent or model differs between audits. Check the evidence before attributing the difference to a code change.",
  "pf_assessor":"different assessor details",
  "rules_changed":"The rules changed between the two assessments. Part of the difference comes from the rules, not from the repository.",
  "date":"Date",
  "commit":"Commit",
  "version":"Rules",
  "rate":"Share of points",
  "rate_short":"Points",
  "levels":"Levels",
  "name":"Name",
  "threshold_label":"Threshold",
  "reached":"Reached",
  "yes":"yes",
  "no":"no",
  "yes_provisional":"yes, provisional",
  "no_provisional":"no, provisional",
  "criteria":"Criteria",
  "pillars":"Pillars",
  "pillar":"Pillar",
  "apps":"Applications",
  "app":"Application",
  "kind":"Kind",
  "stack":"Stack",
  "not_scored":"not scored",
  "rest_plan":"Other actions",
  "rest_intro":"Every other failed or partial criterion, grouped by level.",
  "n_actions":"{k} actions",
  "n_action1":"1 action",
  "outside":"Outside the level calculation",
  "detail":"Every criterion",
  "criterion":"Criterion",
  "status":"Status",
  "finding":"Finding",
  "why":"Why it matters",
  "evidence":"Evidence",
  "question":"Question",
  "fix":"Suggested fix",
  "per_app":"Per application",
  "apps_passing":"{a} of {b} applications",
  "extensions":"Team criteria, outside the level calculation",
  "unknown":"Not verified",
  "needs":"Access needed",
  "overridden":"set by the repository configuration",
  "all":"All",
  "gaps":"Gaps",
  "all_pillars":"All pillars",
  "all_levels":"All levels",
  "search":"Search criteria",
  "method":"Method",
  "exclude":"The score excludes criteria that don’t apply or haven’t been verified.",
  "strict":"Inapplicable criteria are excluded; unverified criteria score zero.",
  "points_rule":"A pass earns 2 points, a partial result earns 1 and a failure earns 0.",
  "level_rule":"Each level requires at least {thr} of its available points, all its prerequisites and every lower level.",
  "assessment_rule":"A coding agent assessed the repository. Check the evidence before acting on a result. The Atlas AI SDLC scale (sdlc.atlases.dev, CC BY 4.0) is a proposal, not a standard.",
  "footer":"Atlas Agent Readiness {v}. {source}",
  "lv_reached":"reached",
  "lv_not":"not reached",
  "lv_provisional":"provisional",
  "n_criteria":"{k} criteria",
  "threshold_note":"The mark on each bar is the {thr} threshold.",
  "nav_since":"Change",
  "shown":"{k} criteria shown out of {n}",
  "values":"Show the values",
  "pass_when":"Rule applied",
  "on_page":"On this page",
  "print":"Print",
  "print_long":"Print or save as PDF",
  "shown1":"1 criterion shown out of {n}",
  "reset":"Clear the filters",
  "empty":"No criterion matches these filters.",
  "access_files":"repository files",
  "access_forge":"Git hosting service",
  "access_exec":"command execution",
  "access_external":"external tools",
  "access_interview":"interview",
  "colon":":",
  "list_sep":", ",
  "and":" and ",
  "pf_title":"Agent readiness of {k} repositories",
  "pf_title1":"Agent readiness of 1 repository",
  "pf_line":"Average level (rounded down): {level}. Range: {min} to {max}. Average score: {rate}.",
  "pf_next":"Next level",
  "pf_repo":"Repository",
  "pf_trend":"Since the previous assessment",
  "pf_weakest":"Weakest pillar",
  "pf_blockers":"Blocking criteria",
  "pf_stale":"over {n} days old",
  "pf_points":"{d} points",
  "pf_point1":"{d} point",
  "pf_same":"unchanged",
  "pf_level_was":"level was {n}",
  "pf_rules":"rules changed",
  "pf_first":"first assessment",
  "pf_common":"Criteria that block the most repositories",
  "pf_common_row":"{title} ({id}): {k} repositories",
  "pf_history":"Earlier portfolios",
  "pf_rate":"Mean share of points",
  "pf_repos":"Repositories",
  "pf_mean_level":"Mean level"
 },
 "fields":{
  "env-tool-versions":{
   "pillar":"env",
   "level":1,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Compatible tool versions",
   "question":"Does the repository specify compatible versions of the language and required tools?",
   "why":"An agent needs a compatible toolchain, not necessarily a single pinned patch.",
   "pass_when":"The supported runtime and essential tools are clear from versioned docs, manifests or a CI matrix. Compatible ranges count. Partial when the tools can be identified but versions are implicit or incomplete.",
   "minimum":1
  },
  "env-deps-locked":{
   "pillar":"env",
   "level":1,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Reproducible dependencies",
   "question":"Can a documented command reproduce the dependencies, or does the project need no external dependencies?",
   "why":"A repeatable install separates dependency drift from a regression.",
   "pass_when":"A documented command installs reproducible dependencies using a lockfile, central pins, vendoring or equivalent. Pass with evidence if none are needed to prepare and check the project. Partial for an explicit but floating install.",
   "minimum":1
  },
  "env-one-command-setup":{
   "pillar":"env",
   "level":2,
   "origin":"atlas",
   "scope":"repo",
   "needs":"exec",
   "title":"One-command setup",
   "question":"Does one command set up a fresh environment, for a person or an agent, with environment variables documented and no secret values written down?",
   "why":"An agent starts from a fresh machine at every session. If setup takes several manual steps, it spends its turns guessing them and often stops before the real work.",
   "pass_when":"One command (setup task, script) prepares everything, and an env template lists every variable without real secrets. Partial when either half is missing.",
   "minimum":null
  },
  "env-isolated-from-prod":{
   "pillar":"env",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"team",
   "title":"Production access limits",
   "question":"Do the agent’s effective permissions restrict access to production and real user data?",
   "why":"An agent runs commands on its own. If its credentials reach production or real user data, one wrong command has real consequences.",
   "pass_when":"The agent cannot reach production or real user data, or access is technically restricted to masked, read-only, logged views.",
   "minimum":null
  },
  "env-devcontainer":{
   "pillar":"env",
   "level":2,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Recreate the environment",
   "question":"Can a contributor recreate the development environment from versioned instructions, with or without a container?",
   "why":"A fresh workspace should not depend on settings from a previous session.",
   "pass_when":"Versioned instructions or automation cover tools, system libraries and local services. A container is optional. Partial for an incomplete recipe.",
   "minimum":null
  },
  "env-local-service-doubles":{
   "pillar":"env",
   "level":3,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Local stand-ins for external services",
   "question":"Do external services have a local stand-in (fixture, emulator) so you can work and test offline?",
   "why":"Tests that call real external services fail when the network or the service is down. Local stand-ins let the agent work and test offline, with the same result each time.",
   "pass_when":"Every external dependency used in tests has a fixture, fake, emulator or recorded response. Partial when only some do.",
   "minimum":null
  },
  "x-env-local-services":{
   "pillar":"env",
   "level":2,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Local services start with one command",
   "question":"Do the services the app depends on (database, queue, cache) start locally with one command?",
   "why":"When the database, queue and cache start with one command, the agent can run the app and its tests without manual setup.",
   "pass_when":"A compose file or equivalent starts every backing service, and the command is documented.",
   "minimum":null
  },
  "x-env-db-schema":{
   "pillar":"env",
   "level":2,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Database schema and migrations versioned",
   "question":"Are the database schema, its migrations and seed data versioned and applied by a command?",
   "why":"A versioned schema with migrations and seed data gives the agent a database in a known state. Its tests and changes start from the same base.",
   "pass_when":"Migrations live in the repository, a command applies them to a fresh database, and seed data exists for local work. Partial without seed data.",
   "minimum":null
  },
  "env-task-access":{
   "pillar":"env",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"exec",
   "title":"Access needed for the task",
   "question":"Can the agent use the tools and permissions it needs to deliver the agreed result?",
   "why":"An isolated agent may still be unable to run a test.",
   "pass_when":"The executor completed every operation agreed up front without a technical handoff.",
   "minimum":2
  },
  "loop-task-runner":{
   "pillar":"loop",
   "level":1,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Build or run the project",
   "question":"Can a project or language command build or run the deliverable?",
   "why":"An agent needs a clear way to exercise the code it changes.",
   "pass_when":"A native command or project task builds, imports or runs the deliverable. No custom wrapper, lint, formatting or type checks required here. Partial if the entry point needs an undocumented step.",
   "minimum":1
  },
  "loop-ci-local-parity":{
   "pillar":"loop",
   "level":2,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Same commands locally and in CI",
   "question":"Does CI run the same commands you run locally?",
   "why":"When CI runs other commands than the local ones, the agent's change passes locally and fails in CI. It then has to fix blind, from CI logs.",
   "pass_when":"CI jobs call the same commands a developer runs locally: the same task-runner targets, or the same toolchain commands as the docs. Partial when CI runs different or extra commands that a developer cannot run the same way. Not applicable when there is no CI and the local gate is the only gate: `ci-on-push` judges that gate.",
   "minimum":null
  },
  "loop-single-test":{
   "pillar":"loop",
   "level":2,
   "origin":"atlas",
   "scope":"app",
   "needs":"exec",
   "title":"Focused behavior check",
   "question":"Can you run one test, file or scenario and tell which behavior failed?",
   "why":"An actionable failure tells the agent what to fix.",
   "pass_when":"A documented command targets a test, file or scenario and identifies the failing behavior. A small project with one focused check qualifies. Partial if selection is possible but undocumented or failures are ambiguous. Record latency separately.",
   "minimum":2
  },
  "loop-pre-commit-hooks":{
   "pillar":"loop",
   "level":2,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Fast local checks",
   "question":"Can a local command or hook run fast checks before a change is shared?",
   "why":"Local feedback shortens the time between a mistake and a fix.",
   "pass_when":"A local command or hook runs the fast checks before sharing changes. Partial for incomplete checks.",
   "minimum":1
  },
  "loop-full-check-under-10min":{
   "pillar":"loop",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"exec",
   "title":"Full local check",
   "question":"Can the agent run all local checks required for the change in under ten minutes?",
   "why":"The agent should run the full check before it proposes a change. Under 10 minutes, it can do so every time.",
   "pass_when":"All required local checks for the affected scope pass in under ten minutes on a normal machine.",
   "minimum":1
  },
  "x-loop-monorepo-orchestration":{
   "pillar":"loop",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Monorepo orchestration and build cache",
   "question":"In a multi-app repository, can checks target affected components and their dependents?",
   "why":"In a monorepo, running everything after each change is slow. A workspace tool runs only what the change affects, from a cache.",
   "pass_when":"Checks target changed components and their dependents or reuse cached results for identical inputs.",
   "minimum":null
  },
  "x-loop-agent-hooks":{
   "pillar":"loop",
   "level":5,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Automatic feedback",
   "question":"Does the harness automatically run fast checks after edits or before the task ends and report failures to the agent?",
   "why":"Agent hooks run the fast checks after each edit or before the agent stops. Errors are caught while the agent still has the context.",
   "pass_when":"The harness runs checks and reports failures before completion.",
   "minimum":null
  },
  "loop-independent-task":{
   "pillar":"loop",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"exec",
   "title":"Verified delivery without a takeover",
   "question":"Did the agent deliver a representative fix with a test that failed before and passed afterwards, without a person having to take over routine work?",
   "why":"A green build alone cannot tell you who fixed the defect.",
   "pass_when":"All attempts are accounted for. The agent delivered a representative fix, met acceptance checks and turned a failing test green without weakening controls or requiring a technical takeover.",
   "minimum":2
  },
  "tests-unit":{
   "pillar":"tests",
   "level":1,
   "origin":"atlas",
   "scope":"app",
   "needs":"exec",
   "title":"Local behavior check",
   "question":"Does a repeatable local check verify core behavior without relying on a live service?",
   "why":"The agent needs a check that can catch a real regression.",
   "pass_when":"A local command exercises core behavior with repeatable assertions and no live service. Inspect the assertions, not just discovery. A script output check or a plan assertion can qualify. Partial for thin or unreliable coverage. Fail for absent checks, placeholders or tautologies.",
   "minimum":2
  },
  "critical-journeys":{
   "pillar":"tests",
   "level":3,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Critical workflows",
   "question":"Do tests assert the outcome of key workflows, including failure cases?",
   "why":"Line coverage cannot show whether an incorrect outcome will break a test.",
   "pass_when":"Assertions cover success and failure outcomes for each critical user, CLI or library workflow.",
   "minimum":null
  },
  "tests-integration-e2e":{
   "pillar":"tests",
   "level":3,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Integration or end-to-end tests",
   "question":"Do critical paths have automated integration or end-to-end tests?",
   "why":"Unit tests do not show that the parts work together. Integration and end-to-end tests catch the breakages that the agent would otherwise ship.",
   "pass_when":"The main user or API paths are covered by automated integration or end-to-end tests that run in the gate.",
   "minimum":null
  },
  "remote-failure":{
   "pillar":"tests",
   "level":3,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Dependency outages",
   "question":"Does a test simulate an upstream outage and check both the time limit and the user-visible outcome?",
   "why":"An unavailable dependency can leave a user waiting indefinitely.",
   "pass_when":"A local test simulates an outage and asserts both a bounded wait and the caller-visible result.",
   "minimum":null
  },
  "tests-contract":{
   "pillar":"tests",
   "level":3,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Contract tests",
   "question":"Are interfaces between services covered by contract tests?",
   "why":"When services talk to each other, a change on one side can break the other. Contract tests catch this before deployment.",
   "pass_when":"Service-to-service interfaces are checked by contract or schema tests (Pact, schema validation against OpenAPI or protobuf).",
   "minimum":null
  },
  "tests-flaky-tracked":{
   "pillar":"tests",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"forge",
   "title":"Flaky tests tracked",
   "question":"Are flaky tests detected, quarantined and tracked?",
   "why":"A test that fails at random teaches the agent to ignore failures. Tracking unstable tests keeps a red result meaningful.",
   "pass_when":"A mechanism detects flaky tests (retry reporting, flaky dashboards), quarantines them and tracks them in tickets.",
   "minimum":null
  },
  "x-tests-isolation":{
   "pillar":"tests",
   "level":2,
   "origin":"atlas",
   "scope":"app",
   "needs":"exec",
   "title":"Tests isolated and parallelisable",
   "question":"Are tests isolated from each other, so several agents can run them in parallel?",
   "why":"Several agents may run tests at the same time. Isolated tests do not share files, ports or data, so they do not break each other.",
   "pass_when":"Tests share no mutable state (database per worker, random ports, temp directories) and pass when run in parallel or in random order.",
   "minimum":null
  },
  "quality-linter":{
   "pillar":"quality",
   "level":2,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Local quality checks",
   "question":"Does a local code quality check fail when the code breaks project rules?",
   "why":"An agent can fix a reported violation before opening a pull request.",
   "pass_when":"A local gate fails on a relevant lint or compiler rule violation for shipped languages. Partial for advisory checks or incomplete language coverage. A forge sample is not required.",
   "minimum":null
  },
  "quality-formatter":{
   "pillar":"quality",
   "level":2,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Automatic formatting",
   "question":"Is formatting applied automatically?",
   "why":"Automatic formatting removes style from the diff. Reviewers then see only what the agent changed in the logic.",
   "pass_when":"A formatter is configured and applied by a hook, a task or CI check. Languages with a built-in formatter count once it is enforced.",
   "minimum":null
  },
  "types-checked":{
   "pillar":"quality",
   "level":2,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Type checking",
   "question":"Does the usual check run a type checker on changed code?",
   "why":"A checker only helps if the usual command runs it.",
   "pass_when":"The routine check runs the checker on changed code and propagates errors.",
   "minimum":null
  },
  "types-strict":{
   "pillar":"quality",
   "level":2,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Strict mode",
   "question":"Does strict mode cover the changed code without suppressing the error?",
   "why":"A permissive setting can hide incompatible values.",
   "pass_when":"The effective configuration enables strict checking on the relevant source paths without blanket exemptions.",
   "minimum":null
  },
  "quality-arch-rules":{
   "pillar":"quality",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Architecture rules enforced",
   "question":"Are forbidden dependencies between layers or modules checked by a tool?",
   "why":"Agents take the shortest path, even across layers. A tool that checks forbidden dependencies keeps the architecture intact.",
   "pass_when":"A tool (dependency-cruiser, Import Linter, ArchUnit, module boundary lint) fails the build on forbidden dependencies.",
   "minimum":null
  },
  "x-quality-perf-guards":{
   "pillar":"quality",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Performance regressions caught by tooling",
   "question":"Does a tool catch performance regressions (N+1 queries, bundle size, benchmarks)?",
   "why":"Agents rarely measure performance. A tool that catches regressions (query counts, bundle size, benchmarks) does it for them.",
   "pass_when":"At least one automated guard relevant to the app type runs in CI: N+1 detection, bundle size budget or benchmark comparison.",
   "minimum":null
  },
  "sec-secret-scanning":{
   "pillar":"sec",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Secrets detected before commit",
   "question":"Are secrets detected before commit and blocked on push?",
   "why":"Agents write files fast and may copy a token into code or a test. Scanning before commit and on push stops the leak before it reaches the history.",
   "pass_when":"Verify staged content and outgoing history on the normal developer path, plus an independent blocking server check. One side alone earns partial credit.",
   "minimum":1
  },
  "sec-sast":{
   "pillar":"sec",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"SAST on every PR",
   "question":"Does static application security testing (SAST) run on every PR?",
   "why":"Static security analysis catches common vulnerabilities in every change. It checks agent code with the same rules as human code.",
   "pass_when":"A SAST tool (Semgrep, CodeQL, equivalent) runs on pull requests and its findings block or are triaged.",
   "minimum":null
  },
  "web-runtime-check":{
   "pillar":"sec",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"external",
   "title":"Runtime web checks",
   "question":"Does a dated security test report identify the running version, routes covered and results?",
   "why":"A source review cannot establish which running routes were checked.",
   "pass_when":"An existing dated security report ties the running revision to covered routes and results.",
   "minimum":null
  },
  "sec-deps-scanned-pinned-updated":{
   "pillar":"sec",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Dependencies scanned, pinned and updated",
   "question":"Are dependencies, including CI actions, scanned, pinned and updated automatically?",
   "why":"Agents add dependencies easily. Scanning, pinning and updating them, CI actions included, limits known vulnerabilities and surprise upgrades.",
   "pass_when":"Vulnerability scanning runs, third-party CI code (actions, components, includes, images) is pinned to an immutable ref such as a commit SHA or a digest, and an update bot is configured. Partial when one of the three is missing.",
   "minimum":null
  },
  "sec-agent-permissions":{
   "pillar":"sec",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Enforced task boundaries",
   "question":"Can the agent doing the work perform an allowed operation while a technical control blocks the same operation outside its remit?",
   "why":"A blocked subprocess says nothing about the agent that launched it.",
   "pass_when":"The executor succeeded inside its remit and the same operation was denied by policy outside it.",
   "minimum":2
  },
  "sec-sbom-provenance":{
   "pillar":"sec",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"SBOM and provenance",
   "question":"Does every build produce an SBOM and a provenance attestation (SLSA)?",
   "why":"An SBOM lists what a build contains, and a provenance attestation proves how it was built. Both let the team check what an agent's change shipped.",
   "pass_when":"The release pipeline generates an SBOM and a signed provenance attestation. Partial when only one is produced.",
   "minimum":null
  },
  "sec-gitignore":{
   "pillar":"sec",
   "level":2,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Local files kept out of Git",
   "question":"Do ignore rules cover secrets and local files this project can produce, with none already tracked?",
   "why":"Ignore rules prevent accidental commits but cannot protect files already tracked.",
   "pass_when":"Ignore rules cover the secrets and local outputs the project can produce. Check tracked files separately. Partial for missing relevant exclusions. Flag a confirmed exposure immediately, regardless of level.",
   "minimum":null
  },
  "sec-log-scrubbing":{
   "pillar":"sec",
   "level":3,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Logs scrubbed of secrets and personal data",
   "question":"Do logs mask tokens, passwords and personal data?",
   "why":"Agents read logs to diagnose problems. If logs hold tokens or personal data, the agent sees and may copy them.",
   "pass_when":"The logging setup redacts sensitive fields by configuration (redaction list, filter, scrubber), and a test or lint guards it.",
   "minimum":null
  },
  "x-sec-secrets-management":{
   "pillar":"sec",
   "level":2,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Secrets come from a manager",
   "question":"Do secrets come from a secrets manager or the CI's secret store, never from versioned files?",
   "why":"Secrets in a manager never sit in files the agent reads or commits. Access can be limited and revoked.",
   "pass_when":"No secret is committed, and the documented way to obtain secrets goes through a manager or the CI secret store.",
   "minimum":null
  },
  "x-sec-ci-hardening":{
   "pillar":"sec",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"CI workflows hardened",
   "question":"Do CI workflows use least-privilege token permissions and a workflow linter?",
   "why":"CI holds tokens with write rights. Least-privilege permissions and a workflow linter limit what a bad change to a workflow can do.",
   "pass_when":"CI jobs get least-privilege credentials (token permissions, job token allowlists, protected variables), avoid running untrusted input with secrets, and a CI configuration linter runs.",
   "minimum":null
  },
  "x-sec-personal-data":{
   "pillar":"sec",
   "level":3,
   "origin":"atlas",
   "scope":"app",
   "needs":"team",
   "title":"Personal data handling documented",
   "question":"Is it documented where personal data lives and how code must handle it?",
   "why":"When the repository says where personal data lives and how to handle it, the agent can follow the rules instead of guessing them.",
   "pass_when":"The repository documents the personal data fields, their handling rules and retention, in a place the agent reads.",
   "minimum":null
  },
  "ci-on-push":{
   "pillar":"ci",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Checks on merged changes",
   "question":"Did the required checks pass before integration for at least 80% of the changes reviewed?",
   "why":"A configured workflow does not establish that it ran before integration.",
   "pass_when":"Use CI or a verified local gate. All required checks passed on the correct revision before integration for at least 80% of the last 20 changes, or the entire history of 10 to 19 changes.",
   "minimum":2
  },
  "ci-under-10min":{
   "pillar":"ci",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"forge",
   "title":"CI verdict under 10 minutes",
   "question":"Does CI return a verdict in under 10 minutes?",
   "why":"The agent and the reviewer wait for the CI verdict before going on. Under 10 minutes, a fix and a new check fit in the same session.",
   "pass_when":"The median duration of the required checks on recent runs is under 10 minutes. Partial between 10 and 20 minutes. Not applicable without CI: `loop-full-check-under-10min` already times the local gate.",
   "minimum":null
  },
  "ci-branch-protection":{
   "pillar":"ci",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"forge",
   "title":"Main branch protected",
   "question":"Is the main branch protected (required checks, review per your policy)?",
   "why":"A local gate depends on the author running it. A check enforced by the forge applies to every change, whoever wrote it.",
   "pass_when":"The forge enforces the checks on the default branch before a change lands (required status checks, a merge queue or a merge train), blocks force pushes and deletion, and applies review rules matching the team's policy. Direct pushes to trunk are fine when the same checks still block them: trunk-based teams are not required to use pull requests.",
   "minimum":null
  },
  "ci-small-prs":{
   "pillar":"ci",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"forge",
   "title":"Small PRs",
   "question":"Do PRs stay small, with refactorings kept separate?",
   "why":"Small changes are easier to review and to undo. Agents can produce large diffs quickly, so the limit has to be explicit.",
   "pass_when":"The median change that lands on the default branch, merged pull request or direct commit, is small (a few hundred changed lines at most, generated files and lockfiles excluded), and refactorings are not mixed with features. Partial when the median is small but large changes are frequent, about 1 in 5 or more.",
   "minimum":null
  },
  "ci-rollback":{
   "pillar":"ci",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"team",
   "title":"Rollback is simple and routine",
   "question":"Is rolling back simple and routinely done?",
   "why":"When undoing a change is simple and practiced, the team can let agents ship more often with less risk.",
   "pass_when":"A documented, tested rollback path exists (revert and redeploy, previous release promotion) and the team has used it.",
   "minimum":null
  },
  "controlled-rollout":{
   "pillar":"ci",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Staged rollout",
   "question":"Can you expose a change to a subset of users and turn it off without redeploying?",
   "why":"Limiting exposure reduces the number of people affected by a regression.",
   "pass_when":"A release mechanism targets a subset and allows disabling the change without redeploying.",
   "minimum":null
  },
  "flag-retirement":{
   "pillar":"ci",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Flag retirement",
   "question":"Does each temporary feature flag have an owner and a verifiable removal condition?",
   "why":"Forgotten switches leave obsolete execution paths in place.",
   "pass_when":"Every temporary flag has an owner and a checkable removal condition.",
   "minimum":null
  },
  "ci-release-automation":{
   "pillar":"ci",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Automated release notes and publishing",
   "question":"Are release notes and releases produced automatically from the commits?",
   "why":"Automated release notes and publishing remove manual steps that an agent cannot do. They also record what each release contains.",
   "pass_when":"A tool (release-please, Changesets, semantic-release, equivalent) produces versions, changelog and publication from the commit history.",
   "minimum":null
  },
  "x-ci-preview-envs":{
   "pillar":"ci",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Preview environment per PR",
   "question":"Does each PR get an isolated preview environment the agent can test against?",
   "why":"A preview environment per PR lets the agent and the reviewer test the change running, before it merges.",
   "pass_when":"Pull requests deploy to an ephemeral or preview environment whose URL is posted on the PR.",
   "minimum":null
  },
  "ctx-readme-commands":{
   "pillar":"ctx",
   "level":1,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Accessible setup and verification guide",
   "question":"Does the README or an easy-to-find guide explain how to set up, run and check the project?",
   "why":"A linked guide gives the agent one maintained source of commands.",
   "pass_when":"The README or an easy-to-find project guide gives current setup, build or usage, and check commands. Follow explicit links to contribution and test guides. Partial if a step is missing or stale.",
   "minimum":1
  },
  "ctx-agent-instructions":{
   "pillar":"ctx",
   "level":2,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Short agent instruction file",
   "question":"Can the agent find exact verification commands and repository-specific pitfalls in the instructions?",
   "why":"An instruction file gives the agent what the code does not show: the exact commands, the conventions and the traps. Short, it is read in full at every session.",
   "pass_when":"Repository-specific instructions make exact verification commands and pitfalls easy to find. Generic or incomplete guidance is partial. An empty template fails.",
   "minimum":null
  },
  "ctx-ticket-acceptance":{
   "pillar":"ctx",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"external",
   "title":"Tickets carry acceptance criteria",
   "question":"Do tickets state acceptance criteria and, for a bug, the test that reproduces it?",
   "why":"The agent stops when it thinks the task is done. Acceptance criteria tell it when the task is really done.",
   "pass_when":"A sample of recent tickets shows explicit acceptance criteria, and bug tickets give reproduction steps or a failing test.",
   "minimum":null
  },
  "ctx-adr":{
   "pillar":"ctx",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Architecture decision records",
   "question":"Are architecture decisions recorded (ADRs)?",
   "why":"Decision records explain why the code is the way it is. Without them, an agent may undo a choice it does not understand.",
   "pass_when":"A decisions folder holds dated records for the structuring choices, and recent decisions are present.",
   "minimum":null
  },
  "ctx-doc-freshness-check":{
   "pillar":"ctx",
   "level":5,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Stale documentation detected automatically",
   "question":"Does an automated check catch stale documentation (dead links, missing files)?",
   "why":"Stale documentation misleads agents more than missing documentation. An automatic check finds dead links and missing files.",
   "pass_when":"CI or a scheduled job checks links and referenced paths in the documentation and fails or opens a ticket.",
   "minimum":null
  },
  "ctx-team-skills":{
   "pillar":"ctx",
   "level":5,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Team skills versioned with an owner",
   "question":"Are the team’s skills versioned in the repository, each with an owner?",
   "why":"Skills hold the team's recurring procedures. Versioned with an owner, they stay correct and every agent uses the same version.",
   "pass_when":"Skills, commands or prompts used by the team live in the repository and each names an owner (CODEOWNERS entry or metadata). Partial when versioned without an owner, or when only a catch-all owner covers them.",
   "minimum":null
  },
  "ctx-api-docs-generated":{
   "pillar":"ctx",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"API documentation generated from code",
   "question":"Is the API documentation generated from the code (OpenAPI or similar)?",
   "why":"API documentation written by hand drifts from the code. Generated from the code, it tells the agent the real interface.",
   "pass_when":"An API schema (OpenAPI, GraphQL, protobuf) is generated from the code or checked against it in the gate. For a library, a reference generated from its public API, with a compatibility check, counts.",
   "minimum":null
  },
  "x-ctx-multi-agent-instructions":{
   "pillar":"ctx",
   "level":2,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"One instruction source for every agent",
   "question":"Do all the agents the team uses read the same instructions, without diverging copies?",
   "why":"Teams use several agents. One instruction source avoids copies that drift and agents that follow different rules.",
   "pass_when":"One canonical file (usually AGENTS.md) holds the instructions and tool-specific files only import or point to it.",
   "minimum":null
  },
  "x-ctx-nested-instructions":{
   "pillar":"ctx",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Component-level instructions",
   "question":"Do apps or large components have their own short instruction file for what differs from the root?",
   "why":"In a large repository, each app has its own commands and traps. A short file next to the app gives them only when the agent works there.",
   "pass_when":"Each app or major component with its own commands or conventions has a local instruction file, and the root file stays a map.",
   "minimum":null
  },
  "x-ctx-architecture-doc":{
   "pillar":"ctx",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Architecture overview",
   "question":"Does a short document map the apps, services and data flows?",
   "why":"A short map of apps, services and data flows lets the agent find where a change belongs without reading the whole repository.",
   "pass_when":"An architecture overview names the apps and services, how they talk, and where the code for each lives, and it matches the repository.",
   "minimum":null
  },
  "x-ctx-instructions-validated":{
   "pillar":"ctx",
   "level":5,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Instruction file validated automatically",
   "question":"Does a check verify that the commands and paths in the instruction file still work?",
   "why":"Instruction files go out of date like any doc. A check that runs their commands and paths keeps them true.",
   "pass_when":"An automated check validates paths and commands in agent instructions. A link check on general documentation alone does not count.",
   "minimum":1
  },
  "obs-structured-logs":{
   "pillar":"obs",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Structured logs readable locally",
   "question":"Are logs structured and readable locally?",
   "why":"Structured logs can be filtered and searched. The agent can find the line that explains a failure instead of reading pages of text.",
   "pass_when":"The app logs through a structured logger (key-value or JSON) and the output is readable when running locally. Partial when print statements and a logger are mixed.",
   "minimum":null
  },
  "dev-traces":{
   "pillar":"obs",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Development traces",
   "question":"Can you follow one test request across services using its trace ID?",
   "why":"A shared identifier locates the service where a request stalled.",
   "pass_when":"One development request can be followed across all relevant service boundaries.",
   "minimum":null
  },
  "dev-metrics":{
   "pillar":"obs",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Development metrics",
   "question":"Can you inspect latency and errors for a test operation in development?",
   "why":"Local measurements make a slowdown or failure reproducible.",
   "pass_when":"Development output shows both latency and errors for a test operation.",
   "minimum":null
  },
  "obs-run-locally":{
   "pillar":"obs",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"exec",
   "title":"App runnable and drivable locally",
   "question":"Can you start and drive the application locally, UI included?",
   "why":"Tests do not show everything. Starting the app and using it, interface included, lets the agent see the result of its change as a user would.",
   "pass_when":"One command starts the app locally with its dependencies, and an agent can drive it (browser automation, CLI, API calls). Partial when it starts but cannot be driven.",
   "minimum":null
  },
  "obs-error-tracking":{
   "pillar":"obs",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Errors grouped and tracked with context",
   "question":"Are errors grouped and tracked with their context (release, trace, request)?",
   "why":"Grouped errors with their context (version, trace, request) tell the agent which change caused a problem and where to look.",
   "pass_when":"An error tracker is wired in and events carry release version and request or trace context.",
   "minimum":null
  },
  "service-health":{
   "pillar":"obs",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"files",
   "title":"Service health",
   "question":"Does the health check distinguish a working service from a live but unresponsive process?",
   "why":"A live process can still be unable to serve traffic.",
   "pass_when":"A probe distinguishes readiness from a live process unable to handle requests.",
   "minimum":null
  },
  "alert-routing":{
   "pillar":"obs",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"external",
   "title":"Alert delivery",
   "question":"Has a drill or incident shown that an alert reaches the person on call?",
   "why":"Detection alone cannot bring in the person who can restore service.",
   "pass_when":"A dated incident or exercise confirms receipt by the designated responder.",
   "minimum":null
  },
  "x-obs-runbooks":{
   "pillar":"obs",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Runbooks",
   "question":"Are runbooks for common incidents and operations versioned where the agent can read them?",
   "why":"Runbooks describe how to handle known incidents and operations. An agent can follow them, or help a person follow them.",
   "pass_when":"Runbooks for the common incidents and operations exist in the repository or a linked, agent-readable source.",
   "minimum":null
  },
  "x-obs-deploy-markers":{
   "pillar":"obs",
   "level":4,
   "origin":"atlas",
   "scope":"app",
   "needs":"external",
   "title":"Deployments visible in telemetry",
   "question":"Does telemetry carry the release version, so a change in behaviour can be tied to a deployment?",
   "why":"When telemetry carries the release version, a change in behaviour can be tied to the deployment that caused it.",
   "pass_when":"Logs, traces and errors carry the release version or commit, and deployments are marked in dashboards.",
   "minimum":null
  },
  "obs-reproduce-failure":{
   "pillar":"obs",
   "level":4,
   "origin":"atlas",
   "scope":"repo",
   "needs":"exec",
   "title":"Reproducing a failure",
   "question":"After a failure, can you identify the affected scenario and rerun it with the same inputs?",
   "why":"An agent needs a reproducible case to check that its fix addresses the failure.",
   "pass_when":"A recorded local or CI failure identifies the scenario and safe inputs. A trace shows the same failure reproduced with the stated command. A regression test run before and after the fix qualifies.",
   "minimum":2
  },
  "gov-agent-prs-identified":{
   "pillar":"gov",
   "level":5,
   "origin":"atlas",
   "scope":"repo",
   "needs":"forge",
   "title":"Agent PRs identifiable, same review policy",
   "question":"Are agent PRs identifiable and held to the same review policy as other PRs?",
   "why":"Marking agent PRs lets the team measure what agents produce and review it under the same rules as other changes.",
   "pass_when":"Agent-authored changes carry a marker (trailer, label, bot author) and go through the same required checks and review rules.",
   "minimum":null
  },
  "gov-maintenance-agents":{
   "pillar":"gov",
   "level":5,
   "origin":"atlas",
   "scope":"repo",
   "needs":"forge",
   "title":"Repeated maintenance work",
   "question":"Did the same agent profile complete three verified maintenance changes without a technical handoff?",
   "why":"Repeated useful changes demonstrate more than a configured trigger.",
   "pass_when":"The last three maintenance attempts by this agent profile produced verified changes without technical handoffs, for two or more causes including one beyond dependency updates.",
   "minimum":2
  },
  "gov-readiness-tracked":{
   "pillar":"gov",
   "level":5,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Comparable assessments",
   "question":"Does the team keep comparable assessments and act on regressions at regular reviews or defined project milestones?",
   "why":"Readiness degrades without anyone noticing: a check removed, a doc out of date. Measuring it over time shows the regression when it happens.",
   "pass_when":"Comparable assessments at reviews or defined milestones lead to action on regressions.",
   "minimum":null
  },
  "gov-risk-based-review":{
   "pillar":"gov",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"team",
   "title":"Risk-based review",
   "question":"Do integration rules distinguish changes that automated checks can clear, those that need human review and those that must be blocked, based on risk?",
   "why":"Not every change needs the same review. A written rule says which changes merge on a green pipeline and which need a person.",
   "pass_when":"Enforced rules separate automatic clearance, required review and blocked changes.",
   "minimum":null
  },
  "x-gov-agent-usage-measured":{
   "pillar":"gov",
   "level":5,
   "origin":"atlas",
   "scope":"repo",
   "needs":"team",
   "title":"Outcomes of delegated tasks",
   "question":"Does the team review accepted work, abandoned attempts and technical handoffs separately from planned human decisions?",
   "why":"Rework highlights tasks where agents need better checks.",
   "pass_when":"The team acts on accepted work, abandoned attempts and technical handoffs separately from planned decisions.",
   "minimum":null
  },
  "tasks-issue-templates":{
   "pillar":"tasks",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"Issue templates",
   "question":"Do issue templates ask for context, the expected outcome and, for a bug, the steps to reproduce it?",
   "why":"A ticket template asks for the context, the expected result and the steps to reproduce. The agent gets a task it can start without asking.",
   "pass_when":"Verify that the standard issue form on the default branch or tracker asks for context, expected result and reproduction steps.",
   "minimum":null
  },
  "tasks-pr-template":{
   "pillar":"tasks",
   "level":3,
   "origin":"atlas",
   "scope":"repo",
   "needs":"files",
   "title":"PR template",
   "question":"Does a PR template ask for the linked ticket, a summary of the change and the verification evidence?",
   "why":"A PR template asks for the linked ticket, the summary and the proof of verification. Every agent PR then gives the reviewer the same information.",
   "pass_when":"The default PR form automatically asks for the ticket, summary and verification evidence. A template that requires manual selection is partial.",
   "minimum":null
  },
  "x-tasks-agent-dispatch":{
   "pillar":"tasks",
   "level":5,
   "origin":"atlas",
   "scope":"repo",
   "needs":"forge",
   "title":"Traceable delegation",
   "question":"Can someone delegate a traceable task with enough context for the agent to start, verify the result and know where to stop?",
   "why":"When a ticket can be handed to an agent from the tracker, the agent starts with the ticket's context, and the work stays visible to the team.",
   "pass_when":"A recorded request supplies scope, acceptance checks and a stopping point. The agent started the task.",
   "minimum":null
  },
  "product-error-to-ticket":{
   "pillar":"product",
   "level":5,
   "origin":"atlas",
   "scope":"repo",
   "needs":"external",
   "title":"New errors open a ticket",
   "question":"Does a new or rising error open a ticket assigned to the right service?",
   "why":"When a new error opens a ticket on its own, the problem reaches the right team, and possibly an agent, without waiting for a person to notice.",
   "pass_when":"The error tracker creates tickets automatically for new or rising errors, routed to the owning service.",
   "minimum":null
  }
 }
};
