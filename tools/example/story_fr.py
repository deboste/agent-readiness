# Findings of the fictional acme monorepo. One entry per criterion: (status, rationale, evidence[, fix]).
# App-scoped criteria take {"api": (...), "web": (...)}.
P, H, F, N, U = "pass", "partial", "fail", "na", "unknown"
VERIFY = {
    "sec-agent-permissions": "Vérifier que le profil actif interdit l’écriture dans `packages/ui/generated`.",
    "ci-on-push": "Pour chaque changement, retrouver dans `ci.yml` les tâches de compilation et de test du site et de l’API, puis comparer leurs heures de fin à celle de l’intégration.",
}
ACTIONS = {
    "x-obs-runbooks": [
        "Décrire dans `docs/runbooks/` comment revenir à la version précédente des deux services et reprendre les commandes interrompues.",
        "En préproduction, suivre la procédure et vérifier que chaque commande apparaît une seule fois.",
    ],
    "tests-integration-e2e": [
        "Compléter `apps/api/tests/integration/test_orders.py` avec un remboursement et un export.",
        "Lancer les tests d’intégration de l’API et vérifier le solde après remboursement et les identifiants exportés.",
    ],
    "sec-sbom-provenance": [
        "À la publication de chaque image, produire une nomenclature logicielle et une attestation de provenance signée.",
        "Comparer les deux empreintes à celle de l’image publiée et vérifier la signature.",
    ],
    "x-ctx-architecture-doc": [
        "Décrire les échanges entre `apps/web`, `apps/api` et `packages/ui` dans `ARCHITECTURE.md`.",
        "Suivre le parcours d’achat du site à l’API à partir des chemins indiqués.",
    ],
    "x-quality-perf-guards": [
        "Limiter le nombre de requêtes pour la liste des commandes et le poids du JavaScript chargé au paiement.",
        "Sur une branche de test, dépasser chaque limite séparément et vérifier que le contrôle correspondant échoue.",
    ],
}
EARLIER_ACTIONS = {
    "env-tool-versions": (
        "Lister les outils requis dans mise.toml.",
        "Vérifier la version de chaque outil d’installation.",
    ),
    "loop-single-test": (
        "Documenter un test ciblé par application.",
        "Vérifier que la sortie nomme le scénario en échec.",
    ),
    "ctx-agent-instructions": (
        "Ajouter AGENTS.md.",
        "Vérifier les commandes de test et les chemins générés dans le dépôt.",
    ),
    "sec-secret-scanning": (
        "Proposer une analyse locale et en CI.",
        "Vérifier que chacune bloque un changement signalé.",
    ),
    "ci-branch-protection": (
        "Demander au responsable d’imposer les tests.",
        "Vérifier leur présence dans les règles obligatoires de la branche.",
    ),
}
STORY = {
    # level 1
    "env-tool-versions": (
        P,
        "`mise.toml` fixe Node 22 et Python 3.13. `package.json` fixe pnpm 10.0.0.",
        "`mise.toml:2`, `package.json:1`",
    ),
    "env-deps-locked": {
        "api": (P, "`uv.lock` est versionné et la CI installe avec `uv sync --frozen`.", "`apps/api/uv.lock`"),
        "web": (
            P,
            "`pnpm-lock.yaml` est versionné et la CI installe avec `--frozen-lockfile`.",
            "`.github/workflows/ci.yml:8`",
        ),
    },
    "loop-task-runner": (
        P,
        "Les scripts de `package.json` et Turborepo exposent `lint`, `test`, `build` et `check`.",
        "`package.json:1`, `turbo.json`",
    ),
    "tests-unit": {
        "api": (
            P,
            "La suite vérifie notamment le refus des requêtes invalides, sans réseau.",
            "`uv run pytest` : 42 passed, 6.1 s",
        ),
        "web": (
            P,
            "Vitest vérifie notamment le message affiché en cas de saisie invalide.",
            "`pnpm --filter web test` : 118 passed, 9.3 s",
        ),
    },
    "ctx-readme-commands": (
        P,
        "Le README indique comment installer, construire et tester les deux applications.",
        "`README.md:3`",
    ),
    # level 2
    "env-one-command-setup": (
        H,
        "`pnpm install` installe les dépendances de l’application web. Pour l’API, il faut aussi lancer `uv sync`. Aucun fichier `.env.example` ne précise les variables à définir.",
        "`README.md:3`",
        "Ajouter un script `setup` qui lance `pnpm install` puis `uv sync`, et un `.env.example` à la racine.",
    ),
    "env-devcontainer": (
        P,
        "Le guide précise les bibliothèques système et la configuration locale de PostgreSQL.",
        "`docs/setup.md:5-21`",
    ),
    "loop-ci-local-parity": (
        P,
        "La CI lance `pnpm test`, la même commande que celle du README et d’AGENTS.md.",
        "`.github/workflows/ci.yml:9`, `AGENTS.md:3`",
    ),
    "loop-single-test": {
        "api": (
            P,
            "La commande du guide cible le fichier et indique le code HTTP attendu et reçu.",
            "`uv run pytest tests/test_main.py` : 1.4 s",
        ),
        "web": (
            P,
            "La commande du guide cible la page et identifie le texte manquant.",
            "`pnpm --filter web test src/page.test.tsx` : 2.1 s",
        ),
    },
    "loop-pre-commit-hooks": (P, "lefthook lance le lint et gitleaks avant chaque commit.", "`lefthook.yml:1`"),
    "quality-linter": {
        "api": (
            H,
            "Le contrôle local vérifie le formatage, mais ignore les règles de lint de Ruff.",
            "`apps/api/pyproject.toml:5`",
            "Ajouter `uv run ruff check` au script `lint` de la racine, que la CI et le hook lancent déjà.",
        ),
        "web": (
            P,
            "Le hook et la CI exécutent `pnpm lint`, qui lance ESLint.",
            "`apps/web/eslint.config.js`, `lefthook.yml:4`",
        ),
    },
    "quality-formatter": {
        "api": (P, "`ruff format --check` fait partie du script `lint`.", "`apps/api/pyproject.toml:5`"),
        "web": (P, "`pnpm lint` vérifie la mise en forme avec Prettier.", "`apps/web/package.json`"),
    },
    "types-checked": {
        "api": (
            F,
            "La commande de contrôle de l’API lance les tests sans vérifier les types.",
            "`apps/api/pyproject.toml`",
        ),
        "web": (P, "La commande de lint lance tsc et signale les erreurs.", "`apps/web/package.json`"),
    },
    "types-strict": {
        "api": (F, "L’API contient des annotations mais aucune configuration stricte.", "`apps/api/pyproject.toml`"),
        "web": (P, "Le mode strict couvre le paiement.", "`apps/web/tsconfig.json:1`"),
    },
    "critical-journeys": {
        "api": (
            H,
            "Les tests vérifient le solde après paiement mais ignorent les erreurs de remboursement.",
            "`apps/api/tests/integration/test_orders.py`",
        ),
        "web": (
            P,
            "Les tests du paiement vérifient le reçu et le message de refus.",
            "`apps/web/tests/checkout.spec.ts`",
        ),
    },
    "remote-failure": {
        "api": (
            F,
            "Le service de paiement simulé répond toujours immédiatement.",
            "`apps/api/tests/integration/test_orders.py`",
        ),
        "web": (
            H,
            "Le test de délai dépassé vérifie le message sans fixer de durée maximale.",
            "`apps/web/tests/checkout.spec.ts`",
        ),
    },
    "sec-gitignore": (
        P,
        "`.gitignore` couvre `node_modules`, `.env` et `dist`. Aucun fichier de ce type n’est suivi.",
        "`.gitignore`, `git ls-files | grep -c '\\.env$'` : 0",
    ),
    "ctx-agent-instructions": (
        P,
        "AGENTS.md tient en 5 lignes : la commande de test, le dossier généré à ne pas modifier et la commande de démarrage. CLAUDE.md l’importe.",
        "`AGENTS.md`, `CLAUDE.md:1`",
    ),
    "x-env-local-services": {
        "api": (F, "PostgreSQL doit être installé à la main.", "pas de fichier compose"),
        "web": (N, "L’application web n’a besoin d’aucun service local supplémentaire.", ""),
    },
    "x-env-db-schema": {
        "api": (
            H,
            "Les migrations SQL sont versionnées. Aucune commande ne charge des données de test.",
            "`apps/api/migrations/001_init.sql`",
        ),
        "web": (N, "L’application web n’utilise pas de base de données.", ""),
    },
    "x-tests-isolation": {
        "api": (
            H,
            "Les tests partagent une seule base SQLite. Ils échouent avec `pytest -n 4`.",
            "`uv run pytest -n 4` : 7 failed",
        ),
        "web": (
            P,
            "Vitest exécute les fichiers de test en parallèle et isole chacun d’eux.",
            "`pnpm --filter web test` : 8 workers",
        ),
    },
    "x-sec-secrets-management": (
        P,
        "Le guide indique comment obtenir les secrets de test dans le coffre de développement. Git ne suit aucun secret.",
        "`docs/setup.md:24-32`, `gitleaks git`",
    ),
    "x-ctx-multi-agent-instructions": (
        P,
        "AGENTS.md est la seule source. CLAUDE.md se réduit à un import.",
        "`CLAUDE.md:1`",
    ),
    # level 3
    "env-isolated-from-prod": (
        U,
        "Aucun fichier ne dit quels identifiants les agents utilisent. Question à poser à l’équipe.",
        "",
    ),
    "env-local-service-doubles": {
        "api": (
            P,
            "Les appels à Stripe et au service de mail sont rejoués depuis des cassettes. Le réseau est coupé pendant les tests.",
            "`apps/api/tests/conftest.py:12`",
        ),
        "web": (
            F,
            "Les tests Playwright appellent l’API de préproduction.",
            "`apps/web/playwright.config.ts:8`",
            "Démarrer l’API locale dans `webServer` de `playwright.config.ts` et pointer `baseURL` dessus.",
        ),
    },
    "tests-integration-e2e": {
        "api": (
            H,
            "Trois tests d’intégration couvrent la création de commande. Le remboursement et l’export n’en ont pas.",
            "`apps/api/tests/integration/`",
            "Écrire un test d’intégration pour le remboursement et un pour l’export, sur le modèle de `test_orders.py`.",
        ),
        "web": (
            P,
            "Avant la fusion, l’exécution 418 de la CI a testé la connexion, le panier et le paiement avec Playwright.",
            "`apps/web/e2e/`, `.github/workflows/ci.yml:9`",
        ),
    },
    "tests-contract": {
        "api": (
            F,
            "Aucun test ne vérifie que l’API respecte le schéma attendu par l’application web.",
            "pas de test de schéma dans `apps/api/tests/`",
            "Comparer dans un test le schéma OpenAPI généré à `packages/ui/generated/schema.json`.",
        ),
        "web": (N, "Aucun autre service n’utilise d’interface fournie par l’application web.", ""),
    },
    "sec-secret-scanning": (
        P,
        "Dans un clone de test, le témoin sain passe. Gitleaks bloque le marqueur dans l’index puis dans un commit sortant malgré sa suppression. La référence distante reste inchangée. La CI bloque aussi le changement.",
        "`lefthook.yml:6`, `.github/workflows/ci.yml:10`",
    ),
    "sec-deps-scanned-pinned-updated": (
        H,
        "Renovate propose les mises à jour. Les actions GitHub sont référencées par leur SHA, mais aucun outil ne recherche les vulnérabilités des dépendances.",
        "`renovate.json`, `.github/workflows/ci.yml:7`",
        "Ajouter `pnpm audit --prod` et `uv run pip-audit` au workflow de CI.",
    ),
    "sec-agent-permissions": (
        F,
        "Malgré les consignes d’AGENTS.md, le profil actif donne un accès sans restriction.",
        "Profil actif : aucune restriction sur les fichiers, les commandes ou le réseau.",
        "Proposer une règle qui protège les fichiers `.env` et empêche de modifier `packages/ui/generated`.",
    ),
    "sec-log-scrubbing": {
        "api": (
            H,
            "structlog masque `password` et `token`. Les adresses e-mail apparaissent en clair dans les journaux.",
            "`apps/api/app/logging.py:9`",
            "Ajouter `email` et `phone` au processeur de masquage, avec un test qui lit la sortie.",
        ),
        "web": (
            F,
            "Les erreurs sont envoyées à la console avec l’objet utilisateur complet.",
            "`apps/web/src/lib/log.ts:4`",
        ),
    },
    "ci-on-push": (
        H,
        "La configuration prévoit la compilation et les tests. On ignore encore s’ils ont réussi avant chaque intégration.",
        "`.github/workflows/ci.yml:1`",
    ),
    "ci-branch-protection": (
        P,
        "`main` interdit les envois forcés et la suppression de la branche. Le contrôle `test` et une revue sont obligatoires.",
        "`gh api repos/acme/acme/rules/branches/main`",
    ),
    "ci-small-prs": (
        H,
        "La médiane est de 180 lignes, mais 6 des 30 dernières PR dépassent 800 lignes. Aucune règle ne précise la taille attendue.",
        "`gh pr list --state merged --limit 30 --json additions,deletions`",
        "Écrire dans AGENTS.md et CONTRIBUTING.md une limite de 400 lignes par PR, et ajouter une étiquette de taille.",
    ),
    "ctx-ticket-acceptance": (U, "Les tickets sont dans Linear. L’accès à Linear n’a pas été donné.", ""),
    "ctx-adr": (F, "Aucune décision d’architecture n’est consignée.", "pas de `docs/adr/`"),
    "gov-risk-based-review": (U, "Pratique d’équipe, non vérifiable dans les fichiers.", ""),
    "tasks-issue-templates": (
        P,
        "Sur la branche par défaut, les formulaires de bug et d’évolution demandent le contexte, le résultat attendu et les étapes de reproduction.",
        "`.github/ISSUE_TEMPLATE/bug.yml`, `.github/ISSUE_TEMPLATE/feature.yml`",
    ),
    "tasks-pr-template": (
        P,
        "Le formulaire de PR affiche automatiquement les sections Ticket, Summary et Verification.",
        "`.github/pull_request_template.md`",
    ),
    "x-sec-ci-hardening": (
        H,
        "Le workflow déclare `permissions: {}` et épingle ses actions. Aucun outil ne le vérifie.",
        "`.github/workflows/ci.yml:2`",
    ),
    "x-sec-personal-data": {
        "api": (U, "Question à poser à l’équipe.", ""),
        "web": (U, "Question à poser à l’équipe.", ""),
    },
    "x-ctx-nested-instructions": (
        F,
        "Un seul AGENTS.md à la racine pour deux applications aux commandes différentes.",
        "`AGENTS.md`",
    ),
    "x-ctx-architecture-doc": (
        F,
        "Aucune vue d’ensemble de l’architecture.",
        "`README.md` et `docs/` décrivent l’installation, pas les échanges entre services.",
    ),
    # level 4
    "loop-full-check-under-10min": (
        P,
        "`pnpm check` passe en 4 min 12 sur un portable, cache Turborepo vide.",
        "`time pnpm check` : 4 min 12 s",
    ),
    "tests-flaky-tracked": (
        F,
        "Vitest relance les tests en échec deux fois, sans rien enregistrer.",
        "`apps/web/vitest.config.ts:9`",
    ),
    "quality-arch-rules": {
        "api": (F, "Rien n’empêche `app/routes` d’importer `app/db` directement.", "`apps/api/pyproject.toml`"),
        "web": (F, "Rien n’empêche un composant d’importer le code serveur.", "`apps/web/eslint.config.js`"),
    },
    "sec-sast": (
        F,
        "La CI n’effectue aucune analyse statique de sécurité sur les pull requests.",
        "`.github/workflows/` ne contient que `ci.yml`",
        "Ajouter un workflow CodeQL pour JavaScript et Python, déclenché sur `pull_request`.",
    ),
    "sec-sbom-provenance": (F, "Les images sont publiées sans SBOM ni attestation.", "`.github/workflows/`"),
    "ci-under-10min": (
        P,
        "La CI rend son verdict en 6 min 40 en médiane sur les 20 dernières exécutions.",
        "`gh run list --workflow ci.yml --limit 20`",
    ),
    "ci-rollback": (U, "Aucune procédure d’exploitation ne décrit le retour arrière. Question à poser à l’équipe.", ""),
    "ci-release-automation": (
        F,
        "Les versions et les notes sont écrites à la main.",
        "pas de `release-please` ni de `.changeset/`",
    ),
    "ctx-api-docs-generated": {
        "api": (
            P,
            "FastAPI génère le schéma OpenAPI et la CI échoue si le fichier versionné en diffère.",
            "`apps/api/scripts/export_openapi.py`, `.github/workflows/ci.yml:9`",
        ),
        "web": (N, "Le web n’expose pas d’API.", ""),
    },
    "obs-structured-logs": {
        "api": (
            P,
            "structlog écrit du JSON, lisible en local avec `pnpm --filter api dev`.",
            "`apps/api/app/main.py:1`",
        ),
        "web": (H, "Le serveur Next écrit du texte libre avec `console.log`.", "`apps/web/src/lib/log.ts`"),
    },
    "dev-traces": (
        F,
        "L’API remplace l’identifiant de requête du client web.",
        "`apps/api/app/main.py`, `apps/web/src/api.ts`",
    ),
    "dev-metrics": (H, "Les journaux locaux indiquent les erreurs sans préciser les durées.", "`pnpm dev`"),
    "obs-run-locally": {
        "api": (
            H,
            "L’API démarre en local, mais il faut créer la base à la main avant.",
            "`pnpm --filter api dev` : échec sans base",
        ),
        "web": (P, "`pnpm --filter web dev` démarre l’application et AGENTS.md donne la commande.", "`AGENTS.md:5`"),
    },
    "obs-error-tracking": {
        "api": (
            F,
            "Aucun outil ne regroupe les erreurs.",
            "`apps/api/pyproject.toml:3`",
            "Ajouter le SDK Sentry avec la version du commit comme `release`.",
        ),
        "web": (F, "Aucun outil ne regroupe les erreurs.", "`apps/web/package.json`"),
    },
    "service-health": {
        "api": (H, "La sonde répond positivement même quand la base est indisponible.", "`apps/api/app/main.py:4`"),
        "web": (F, "Le serveur web ne fournit aucune sonde de disponibilité.", "`apps/web/src/`"),
    },
    "alert-routing": (U, "Le journal des notifications de garde reste inaccessible.", "`docs/runbooks/`"),
    "controlled-rollout": (
        F,
        "Les deux services activent le nouveau paiement pour tous les clients en même temps.",
        "`.github/workflows/deploy.yml`",
    ),
    "flag-retirement": (N, "Le paiement ne comporte aucune option temporaire.", "`apps/api/app/`, `apps/web/src/`"),
    "web-runtime-check": (
        U,
        "Aucun rapport daté sur les routes publiques de paiement n’était accessible.",
        "`docs/security/`",
    ),
    "x-loop-monorepo-orchestration": (
        H,
        "Turborepo lance les tâches, mais `turbo.json` est vide : ni cache ni exécution limitée au code touché.",
        "`turbo.json`",
    ),
    "x-quality-perf-guards": {
        "api": (F, "Rien ne détecte les requêtes N+1.", "`apps/api/pyproject.toml`"),
        "web": (F, "Aucun budget de taille pour les bundles.", "`apps/web/package.json`"),
    },
    "x-ci-preview-envs": {
        "api": (F, "Aucun environnement par PR.", "`.github/workflows/`"),
        "web": (P, "Vercel publie une prévisualisation pour chaque PR.", "`vercel.json`"),
    },
    "x-obs-runbooks": (
        F,
        "Aucun runbook.",
        "Aucune procédure de reprise ni lien vers un guide d’exploitation dans `README.md` et `docs/`.",
    ),
    "x-obs-deploy-markers": {
        "api": (U, "Aucun accès à la télémétrie.", ""),
        "web": (U, "Aucun accès à la télémétrie.", ""),
    },
    "obs-reproduce-failure": (U, "Les contrôles ont réussi. Aucune trace ne montre la reproduction d’un échec.", ""),
    # level 5
    "ctx-doc-freshness-check": (
        F,
        "Rien ne vérifie les liens ni les chemins cités dans la documentation.",
        "`.github/workflows/`",
    ),
    "ctx-team-skills": (F, "Aucune skill n’est versionnée dans le dépôt.", "pas de `.claude/skills/`"),
    "gov-agent-prs-identified": (
        H,
        "11 des 30 dernières PR portent une ligne `Co-Authored-By` d’un agent. Aucune règle ne le demande.",
        "`gh pr list --state merged --limit 30 --json commits`",
        "Écrire dans CONTRIBUTING.md que tout travail d’agent garde sa ligne `Co-Authored-By`, et ajouter l’étiquette `agent`.",
    ),
    "env-task-access": (
        P,
        "Le profil a permis de modifier le calcul et de lancer le test ciblé.",
        "Essai isolé sur le total de commande.",
    ),
    "loop-independent-task": (
        P,
        "L’agent a livré le correctif vérifié. La fusion reste à la charge de l’équipe.",
        "Le test du total échoue avant la correction et passe après.",
    ),
    "gov-maintenance-agents": (U, "Aucun historique des interventions à la demande ou sur événement.", ""),
    "gov-readiness-tracked": (
        P,
        "L’historique de cette évaluation est versionné : 5 évaluations depuis septembre.",
        "`docs/readiness/history.jsonl`",
    ),
    "product-error-to-ticket": (
        U,
        "Aucun outil de suivi des erreurs : sans objet tant que `obs-error-tracking` échoue, à revoir ensuite.",
        "",
    ),
    "x-loop-agent-hooks": (F, "Aucun hook d’agent.", "pas de `.claude/settings.json`"),
    "x-ctx-instructions-validated": (
        F,
        "Rien ne vérifie les chemins et les commandes cités dans AGENTS.md.",
        "`.github/workflows/ci.yml`",
    ),
    "x-gov-agent-usage-measured": (U, "Question à poser à l’équipe.", ""),
    "x-tasks-agent-dispatch": (F, "Aucun workflow ne lance un agent depuis un ticket.", "`.github/workflows/`"),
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
