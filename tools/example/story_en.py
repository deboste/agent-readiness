# Findings of the fictional acme monorepo. One entry per criterion: (status, rationale, evidence[, fix]).
# App-scoped criteria take {"api": (...), "web": (...)}.
P, H, F, N, U = "pass", "partial", "fail", "na", "unknown"
VERIFY = {
    "sec-agent-permissions": "Check that the active profile denies writes to `packages/ui/generated`.",
    "ci-on-push": "Match the `ci.yml` build and test jobs for the web app and API to each change and check their completion times.",
}
ACTIONS = {
    "x-obs-runbooks": [
        "Document how to roll back both services and recover interrupted orders in `docs/runbooks/`.",
        "Follow the steps in staging and confirm each order appears once.",
    ],
    "tests-integration-e2e": [
        "Extend `apps/api/tests/integration/test_orders.py` to cover refunds and exports.",
        "Run the API integration suite and confirm the refund balance and the exported order IDs.",
    ],
    "sec-sbom-provenance": [
        "Have the image release job publish an SBOM and signed provenance for each digest.",
        "Check both documents against the same published digest and verify the signature.",
    ],
    "x-ctx-architecture-doc": [
        "Map `apps/web`, `apps/api` and `packages/ui` in `ARCHITECTURE.md`.",
        "Trace checkout from the web app to the API using the documented paths.",
    ],
    "x-quality-perf-guards": [
        "Add a query limit for the API order list and a bundle budget for checkout in the web build.",
        "In a test branch, exceed each limit separately and confirm the corresponding check fails.",
    ],
}
EARLIER_ACTIONS = {
    "env-tool-versions": ("List required tools in mise.toml.", "Match every setup command to a version."),
    "loop-single-test": ("Document a targeted test per app.", "Check that the output names the failing scenario."),
    "ctx-agent-instructions": ("Add AGENTS.md.", "Check its test commands and generated paths against the workspace."),
    "sec-secret-scanning": ("Propose local and CI checks.", "Confirm that both block a flagged change."),
    "ci-branch-protection": (
        "Ask the owner to require the test job.",
        "Check that the branch rules list it as required.",
    ),
}
STORY = {
    # level 1
    "env-tool-versions": (
        P,
        "`mise.toml` pins Node 22 and Python 3.13. `package.json` pins pnpm 10.0.0.",
        "`mise.toml:2`, `package.json:1`",
    ),
    "env-deps-locked": {
        "api": (P, "`uv.lock` is committed and CI installs with `uv sync --frozen`.", "`apps/api/uv.lock`"),
        "web": (
            P,
            "`pnpm-lock.yaml` is committed and CI installs with `--frozen-lockfile`.",
            "`.github/workflows/ci.yml:8`",
        ),
    },
    "loop-task-runner": (
        P,
        "The `package.json` scripts and Turborepo expose `lint`, `test`, `build` and `check`.",
        "`package.json:1`, `turbo.json`",
    ),
    "tests-unit": {
        "api": (
            P,
            "The offline suite checks that the API rejects invalid requests.",
            "`uv run pytest`: 42 passed, 6.1 s",
        ),
        "web": (
            P,
            "Vitest checks the error message shown for invalid input.",
            "`pnpm --filter web test`: 118 passed, 9.3 s",
        ),
    },
    "ctx-readme-commands": (P, "The README covers install, build and test commands for both apps.", "`README.md:3`"),
    # level 2
    "env-one-command-setup": (
        H,
        "`pnpm install` is enough for the web app. The API also needs `uv sync`, and no `.env.example` lists the variables.",
        "`README.md:3`",
        "Add a `setup` script that runs `pnpm install` then `uv sync`, and a `.env.example` at the root.",
    ),
    "env-devcontainer": (
        P,
        "The guide covers system libraries and local PostgreSQL configuration.",
        "`docs/setup.md:5-21`",
    ),
    "loop-ci-local-parity": (
        P,
        "CI runs `pnpm test`, the same command as in the README and AGENTS.md.",
        "`.github/workflows/ci.yml:9`, `AGENTS.md:3`",
    ),
    "loop-single-test": {
        "api": (
            P,
            "The documented file-level command reports expected and actual HTTP status codes.",
            "`uv run pytest tests/test_main.py`: 1.4 s",
        ),
        "web": (
            P,
            "The documented page test identifies the missing text.",
            "`pnpm --filter web test src/page.test.tsx`: 2.1 s",
        ),
    },
    "loop-pre-commit-hooks": (P, "lefthook runs the linter and gitleaks before each commit.", "`lefthook.yml:1`"),
    "quality-linter": {
        "api": (
            H,
            "The local check runs the formatter but skips Ruff lint rules.",
            "`apps/api/pyproject.toml:5`",
            "Add `uv run ruff check` to the root `lint` script, which CI and the hook already run.",
        ),
        "web": (
            P,
            "ESLint runs in `pnpm lint`, which the hook and CI both run.",
            "`apps/web/eslint.config.js`, `lefthook.yml:4`",
        ),
    },
    "quality-formatter": {
        "api": (P, "`ruff format --check` is part of the `lint` script.", "`apps/api/pyproject.toml:5`"),
        "web": (P, "`pnpm lint` checks Prettier formatting.", "`apps/web/package.json`"),
    },
    "types-checked": {
        "api": (F, "The API check runs tests without a type checker.", "`apps/api/pyproject.toml`"),
        "web": (P, "The lint command runs tsc and forwards errors.", "`apps/web/package.json`"),
    },
    "types-strict": {
        "api": (F, "The API has annotations but no strict configuration.", "`apps/api/pyproject.toml`"),
        "web": (P, "Strict mode covers the checkout code.", "`apps/web/tsconfig.json:1`"),
    },
    "critical-journeys": {
        "api": (
            H,
            "Order tests verify the balance after payment but skip refund errors.",
            "`apps/api/tests/integration/test_orders.py`",
        ),
        "web": (
            P,
            "Checkout tests assert both the receipt and the declined payment message.",
            "`apps/web/tests/checkout.spec.ts`",
        ),
    },
    "remote-failure": {
        "api": (F, "The payment stub always replies immediately.", "`apps/api/tests/integration/test_orders.py`"),
        "web": (H, "The timeout test checks the message but sets no time limit.", "`apps/web/tests/checkout.spec.ts`"),
    },
    "sec-gitignore": (
        P,
        "`.gitignore` covers `node_modules`, `.env` and `dist`. No such file is tracked.",
        "`.gitignore`, `git ls-files | grep -c '\\.env$'`: 0",
    ),
    "ctx-agent-instructions": (
        P,
        "AGENTS.md is 5 lines long: the test command, the generated folder not to edit, and the start command. CLAUDE.md imports it.",
        "`AGENTS.md`, `CLAUDE.md:1`",
    ),
    "x-env-local-services": {
        "api": (F, "PostgreSQL must be installed by hand.", "no compose file"),
        "web": (N, "The web app has no backing service.", ""),
    },
    "x-env-db-schema": {
        "api": (H, "SQL migrations are committed. No command loads test data.", "`apps/api/migrations/001_init.sql`"),
        "web": (N, "The web app has no database.", ""),
    },
    "x-tests-isolation": {
        "api": (
            H,
            "The tests share a single SQLite database. They fail with `pytest -n 4`.",
            "`uv run pytest -n 4`: 7 failed",
        ),
        "web": (P, "Vitest isolates each file and runs in parallel.", "`pnpm --filter web test`: 8 workers"),
    },
    "x-sec-secrets-management": (
        P,
        "The guide explains how to retrieve test secrets from the development vault. No tracked secrets.",
        "`docs/setup.md:24-32`, `gitleaks git`",
    ),
    "x-ctx-multi-agent-instructions": (
        P,
        "AGENTS.md is the only source. CLAUDE.md is just an import.",
        "`CLAUDE.md:1`",
    ),
    # level 3
    "env-isolated-from-prod": (U, "No file says which credentials the agents use. Ask the team.", ""),
    "env-local-service-doubles": {
        "api": (
            P,
            "Calls to Stripe and the mail service are replayed from cassettes. The network is off during tests.",
            "`apps/api/tests/conftest.py:12`",
        ),
        "web": (
            F,
            "The Playwright tests call the staging API.",
            "`apps/web/playwright.config.ts:8`",
            "Start the local API in `webServer` in `playwright.config.ts` and point `baseURL` at it.",
        ),
    },
    "tests-integration-e2e": {
        "api": (
            H,
            "Three integration tests cover order creation. None cover refunds or exports.",
            "`apps/api/tests/integration/`",
            "Write one integration test for refunds and one for export, following `test_orders.py`.",
        ),
        "web": (
            P,
            "CI run 418 exercised login, cart and checkout with Playwright before merge.",
            "`apps/web/e2e/`, `.github/workflows/ci.yml:9`",
        ),
    },
    "tests-contract": {
        "api": (
            F,
            "Nothing checks that the API matches the schema the web app uses.",
            "no schema test in `apps/api/tests/`",
            "Add a test that compares the generated OpenAPI schema with `packages/ui/generated/schema.json`.",
        ),
        "web": (N, "The web app publishes no interface that another service uses.", ""),
    },
    "sec-secret-scanning": (
        P,
        "In a disposable clone the clean change passed. Gitleaks stopped a staged marker and a deleted marker in outgoing history. The ref stayed put. CI independently blocked the test change.",
        "`lefthook.yml:6`, `.github/workflows/ci.yml:10`",
    ),
    "sec-deps-scanned-pinned-updated": (
        H,
        "Renovate proposes updates and GitHub Actions are pinned to commit SHAs, but nothing scans dependencies for vulnerabilities.",
        "`renovate.json`, `.github/workflows/ci.yml:7`",
        "Add `pnpm audit --prod` and `uv run pip-audit` to the CI workflow.",
    ),
    "sec-agent-permissions": (
        F,
        "The active profile grants unrestricted access despite the limits in AGENTS.md.",
        "Active profile: no file, command or network restrictions.",
        "Propose a rule that protects `.env` files and prevents edits to `packages/ui/generated`.",
    ),
    "sec-log-scrubbing": {
        "api": (
            H,
            "structlog masks `password` and `token`. Email addresses are logged in plain text.",
            "`apps/api/app/logging.py:9`",
            "Add `email` and `phone` to the masking processor, with a test that reads the output.",
        ),
        "web": (F, "Errors go to the console with the full user object.", "`apps/web/src/lib/log.ts:4`"),
    },
    "ci-on-push": (
        H,
        "The workflow defines build and test jobs. We have not verified whether these jobs passed before each change was merged.",
        "`.github/workflows/ci.yml:1`",
    ),
    "ci-branch-protection": (
        P,
        "`main` blocks force pushes and deletion and requires the `test` check and a review.",
        "`gh api repos/acme/acme/rules/branches/main`",
    ),
    "ci-small-prs": (
        H,
        "The median PR changes 180 lines, but 6 of the last 30 changed more than 800. There’s no written guideline on PR size.",
        "`gh pr list --state merged --limit 30 --json additions,deletions`",
        "Write a 400-line limit per PR in AGENTS.md and CONTRIBUTING.md, and add a size label.",
    ),
    "ctx-ticket-acceptance": (U, "Tickets live in Linear. No access to Linear was granted.", ""),
    "ctx-adr": (F, "No architecture decisions are recorded.", "no `docs/adr/`"),
    "gov-risk-based-review": (U, "Team practice. The files cannot show it.", ""),
    "tasks-issue-templates": (
        P,
        "On the default branch the bug and feature forms ask for context, the expected result and steps to reproduce.",
        "`.github/ISSUE_TEMPLATE/bug.yml`, `.github/ISSUE_TEMPLATE/feature.yml`",
    ),
    "tasks-pr-template": (
        P,
        "The default PR form opens with Ticket, Summary and Verification sections.",
        "`.github/pull_request_template.md`",
    ),
    "x-sec-ci-hardening": (
        H,
        "The workflow declares `permissions: {}` and pins its actions. No tool checks this.",
        "`.github/workflows/ci.yml:2`",
    ),
    "x-sec-personal-data": {"api": (U, "Ask the team.", ""), "web": (U, "Ask the team.", "")},
    "x-ctx-nested-instructions": (
        F,
        "A single AGENTS.md at the root covers two apps with different commands.",
        "`AGENTS.md`",
    ),
    "x-ctx-architecture-doc": (
        F,
        "The repository has no architecture overview.",
        "`README.md` and `docs/` describe setup but not how the services interact.",
    ),
    # level 4
    "loop-full-check-under-10min": (
        P,
        "`pnpm check` passes in 4 min 12 s on a laptop with an empty Turborepo cache.",
        "`time pnpm check`: 4 min 12 s",
    ),
    "tests-flaky-tracked": (
        F,
        "Vitest retries failed tests twice and records nothing.",
        "`apps/web/vitest.config.ts:9`",
    ),
    "quality-arch-rules": {
        "api": (F, "Nothing stops `app/routes` from importing `app/db` directly.", "`apps/api/pyproject.toml`"),
        "web": (F, "Nothing stops a component from importing server code.", "`apps/web/eslint.config.js`"),
    },
    "sec-sast": (
        F,
        "CI doesn’t run static security checks on pull requests.",
        "`.github/workflows/` contains only `ci.yml`",
        "Add a CodeQL workflow for JavaScript and Python, triggered on `pull_request`.",
    ),
    "sec-sbom-provenance": (F, "Images are published with no SBOM or attestation.", "`.github/workflows/`"),
    "ci-under-10min": (
        P,
        "CI returns a result in 6 min 40 s, median over the last 20 runs.",
        "`gh run list --workflow ci.yml --limit 20`",
    ),
    "ci-rollback": (U, "No operating procedure describes how to roll back. Ask the team.", ""),
    "ci-release-automation": (
        F,
        "Versions and release notes are written by hand.",
        "no `release-please` or `.changeset/`",
    ),
    "ctx-api-docs-generated": {
        "api": (
            P,
            "FastAPI generates the OpenAPI schema, and CI fails if the committed file differs from it.",
            "`apps/api/scripts/export_openapi.py`, `.github/workflows/ci.yml:9`",
        ),
        "web": (N, "The web app exposes no API.", ""),
    },
    "obs-structured-logs": {
        "api": (P, "structlog writes JSON, readable locally with `pnpm --filter api dev`.", "`apps/api/app/main.py:1`"),
        "web": (H, "The Next server writes free text with `console.log`.", "`apps/web/src/lib/log.ts`"),
    },
    "dev-traces": (
        F,
        "The API replaces the request ID sent by the web client.",
        "`apps/api/app/main.py`, `apps/web/src/api.ts`",
    ),
    "dev-metrics": (H, "Local logs show errors but omit request durations.", "`pnpm dev`"),
    "obs-run-locally": {
        "api": (
            H,
            "The API starts locally, but you have to create the database by hand first.",
            "`pnpm --filter api dev`: fails without a database",
        ),
        "web": (P, "`pnpm --filter web dev` starts the app, and AGENTS.md gives the command.", "`AGENTS.md:5`"),
    },
    "obs-error-tracking": {
        "api": (
            F,
            "No tool groups errors.",
            "`apps/api/pyproject.toml:3`",
            "Add the Sentry SDK, with the commit SHA as the `release`.",
        ),
        "web": (F, "No tool groups errors.", "`apps/web/package.json`"),
    },
    "service-health": {
        "api": (H, "The probe returns success even if the database is down.", "`apps/api/app/main.py:4`"),
        "web": (F, "The web server exposes no readiness probe.", "`apps/web/src/`"),
    },
    "alert-routing": (U, "The on-call delivery log is unavailable.", "`docs/runbooks/`"),
    "controlled-rollout": (
        F,
        "Both services switch all customers to a new checkout at once.",
        "`.github/workflows/deploy.yml`",
    ),
    "flag-retirement": (N, "Checkout has no temporary feature flags.", "`apps/api/app/`, `apps/web/src/`"),
    "web-runtime-check": (
        U,
        "No dated report for the exposed checkout routes was available to review.",
        "`docs/security/`",
    ),
    "x-loop-monorepo-orchestration": (
        H,
        "Turborepo runs the tasks, but `turbo.json` is empty: no caching, and no way to run only what the change touched.",
        "`turbo.json`",
    ),
    "x-quality-perf-guards": {
        "api": (F, "Nothing detects N+1 queries.", "`apps/api/pyproject.toml`"),
        "web": (F, "No bundle size budget.", "`apps/web/package.json`"),
    },
    "x-ci-preview-envs": {
        "api": (F, "No per-PR environment.", "`.github/workflows/`"),
        "web": (P, "Vercel publishes a preview for each PR.", "`vercel.json`"),
    },
    "x-obs-runbooks": (
        F,
        "No runbooks.",
        "`README.md` and `docs/` contain no recovery steps or links to operating procedures.",
    ),
    "x-obs-deploy-markers": {"api": (U, "No access to telemetry.", ""), "web": (U, "No access to telemetry.", "")},
    "obs-reproduce-failure": (U, "Checks passed. No trace shows a failure being reproduced.", ""),
    # level 5
    "ctx-doc-freshness-check": (F, "Nothing checks the links or paths cited in the docs.", "`.github/workflows/`"),
    "ctx-team-skills": (F, "No skills are committed to the repo.", "no `.claude/skills/`"),
    "gov-agent-prs-identified": (
        H,
        "11 of the last 30 PRs carry an agent's `Co-Authored-By` line. No rule requires it.",
        "`gh pr list --state merged --limit 30 --json commits`",
        "State in CONTRIBUTING.md that all agent work keeps its `Co-Authored-By` line, and add the `agent` label.",
    ),
    "env-task-access": (P, "The agent could edit the calculation and run its test.", "Isolated order total test."),
    "loop-independent-task": (
        P,
        "The agent delivered a verified fix. The team will decide whether to merge.",
        "The order total test failed before the change and passed afterwards.",
    ),
    "gov-maintenance-agents": (U, "No record of maintenance requests or event-driven changes was available.", ""),
    "gov-readiness-tracked": (
        P,
        "The history of this assessment is committed: 5 assessments since September.",
        "`docs/readiness/history.jsonl`",
    ),
    "product-error-to-ticket": (
        U,
        "No error tracking tool. This does not apply while `obs-error-tracking` fails. Check it again after that.",
        "",
    ),
    "x-loop-agent-hooks": (F, "No agent hooks.", "no `.claude/settings.json`"),
    "x-ctx-instructions-validated": (
        F,
        "Nothing checks the paths and commands cited in AGENTS.md.",
        "`.github/workflows/ci.yml`",
    ),
    "x-gov-agent-usage-measured": (U, "Ask the team.", ""),
    "x-tasks-agent-dispatch": (F, "No workflow starts an agent from a ticket.", "`.github/workflows/`"),
}

EARLIER = [
    (
        "2026-09-14",
        "4f1c2ab",
        {
            "env-tool-versions": F,
            "ctx-readme-commands": H,
            "ctx-agent-instructions": F,
            "quality-formatter": F,
            "loop-ci-local-parity": F,
            "loop-single-test": H,
            "ci-branch-protection": F,
            "loop-pre-commit-hooks": F,
            "sec-secret-scanning": F,
            "tasks-pr-template": F,
            "tasks-issue-templates": F,
            "ci-small-prs": P,
            "ci-under-10min": F,
        },
    ),
    (
        "2026-10-12",
        "9be07d3",
        {
            "loop-ci-local-parity": F,
            "loop-single-test": H,
            "ci-branch-protection": F,
            "loop-pre-commit-hooks": F,
            "sec-secret-scanning": F,
            "tasks-pr-template": F,
            "tasks-issue-templates": F,
            "ci-small-prs": P,
            "ci-under-10min": F,
        },
    ),
    (
        "2026-11-09",
        "c27a91e",
        {
            "loop-pre-commit-hooks": F,
            "sec-secret-scanning": F,
            "tasks-pr-template": F,
            "tasks-issue-templates": F,
            "ci-small-prs": P,
        },
    ),
    ("2026-11-30", "71d4e58", {"tasks-issue-templates": F, "ci-small-prs": P}),
]
