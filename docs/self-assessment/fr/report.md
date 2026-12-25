# agent-readiness : préparation aux agents

**Niveau 5 sur 5, Autonomie confirmée dans la durée.** Des interventions répétées montrent que l’équipe peut déléguer la maintenance et repérer les reprises nécessaires.

Score global : 89 % des points sur 56 critères pris en compte. Le niveau 5 est atteint. La marge est inférieure à un point au niveau 5. Un résultat partiel de plus suffirait à repasser sous le seuil. Intégration sur 20/20 changements. Contrôles préalables confirmés pour 20, succès après envoi pour 0. Borne haute pour les contrôles préalables : 20/20.

Évaluation réalisée par Codex, auto-évaluation (GPT-6) le 25 décembre 2026 au commit ac933d5fb4. Profil : Atlas v4. Accès : fichiers du dépôt, forge et exécution de commandes.

Codex CLI 0.179.0 (Contribution avec revue automatique, Clone isolé sous macOS, écriture dans le projet, commandes sans réseau, hook Stop actif) / Mission : Tester et corriger le guide de la revue automatique et du hook Stop avec un pilote local de test de la CLI / Point d’arrêt : Correctif local vérifié avant intégration

Accès nécessaires : réussi / Limites techniques : réussi / Livraison : réussi

Mission livrée en 1 tentative, sans reprise technique.

**État des vérifications**

- Installation : exécution locale réussie
- Compilation ou lancement : exécution locale réussie
- Test de comportement : exécution locale réussie
- Test ciblé : exécution locale réussie

Avant de déléguer, vérifiez les écarts de sécurité signalés.

## Priorités du projet

Pour décider quoi déléguer, examinez d’abord ces risques et ces obstacles, quel que soit leur niveau.

- **Réduire le risque** : Branche principale protégée `ci-branch-protection`. Un changement du barème ou des droits de publication peut passer sans revue indépendante. Conserver la validation automatique des changements courants et vérifier la revue indépendante des fichiers sensibles. Comparer une PR ordinaire et une PR sensible. Seule la seconde doit attendre une revue distincte.

Demandez à votre agent d’expliquer un point, de vérifier les preuves, de proposer une correction sur une branche ou de préparer des tickets. Choisissez le périmètre avant toute modification ou publication.

## Niveaux

| Niveau | Nom | Points | Seuil | Atteint | Critères |
|---|---|---|---|---|---|
| 1 | Exécutable (2 dans les fichiers, 3 en local) | 10/10 (100 %) | 80 % | oui | 5 |
| 2 | Vérifiable en local (6 dans les fichiers, 6 en local) | 23/24 (96 %) | 80 % | oui | 15 |
| 3 | Encadré (10 dans les fichiers, 3 en local, 2 en CI, 1 sans confirmation) | 26/32 (81 %) | 80 % | oui | 21 |
| 4 | Autonome sur une tâche courante (4 dans les fichiers, 4 en local, 6 en CI) | 26/28 (93 %) | 80 % | oui | 21 |
| 5 | Autonomie confirmée dans la durée (4 dans les fichiers, 1 en local, 3 en CI, 1 sans confirmation) | 15/18 (83 %) | 80 % | oui | 10 |

## Piliers

| Pilier | Points | Réussi | Partiel | Échoué | Sans objet | Non vérifié |
|---|---|---|---|---|---|---|
| Environnement reproductible | 100 % | 5 | 0 | 0 | 4 | 0 |
| Boucle de rétroaction locale | 100 % | 7 | 0 | 0 | 1 | 0 |
| Tests | 88 % | 3 | 1 | 0 | 1 | 0 |
| Qualité du code et architecture | 90 % | 4 | 1 | 0 | 0 | 0 |
| Sécurité en amont | 94 % | 7 | 1 | 0 | 2 | 0 |
| Intégration et livraison continues | 75 % | 3 | 3 | 0 | 1 | 0 |
| Documentation et contexte | 90 % | 9 | 0 | 0 | 1 | 1 |
| Observabilité | 100 % | 3 | 0 | 0 | 5 | 0 |
| Gouvernance et revue | 60 % | 2 | 2 | 0 | 0 | 1 |
| Tickets et découverte des tâches | 100 % | 3 | 0 | 0 | 0 | 0 |
| Retours de production | n. d. | 0 | 0 | 0 | 1 | 0 |

## Autres actions

Les autres critères non satisfaits ou partiellement satisfaits, par niveau.

### Niveau 2 (1 action)

| Action | Marche à suivre | Qui |
|---|---|---|
| Typage statique strict `quality-strict-types` | Typer en priorité les entrées du calcul et le format des exports publics. | agent avec votre aide |

### Niveau 3 (4 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Détection des secrets avant le commit `sec-secret-scanning` | Lecture seule. Recueillir les preuves manquantes et réévaluer avant de proposer une modification. Vérifier le motif du refus et confirmer que la référence distante n’a pas avancé. | vérifier les preuves d’abord |
| Branche principale protégée `ci-branch-protection` | Conserver la validation automatique des changements courants et vérifier la revue indépendante des fichiers sensibles. Comparer une PR ordinaire et une PR sensible. Seule la seconde doit attendre une revue distincte. | équipe ou administrateur |
| Petites PR `ci-small-prs` | Séparer les évolutions du barème, les refontes et les fichiers générés quand ils peuvent être publiés séparément. | équipe ou administrateur |
| Revue selon le risque `gov-risk-based-review` | Exiger une revue distincte sur le barème, la confidentialité des exports et les droits de publication. Garder les tâches courantes automatiques. | équipe ou administrateur |

### Niveau 4 (2 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Tests instables suivis `tests-flaky-tracked` | Suivre les tests qui échouent puis réussissent sur la même révision. Conserver le premier échec et lier le correctif. | agent avec votre aide |
| Retour arrière simple et pratiqué `ci-rollback` | Lecture seule. Recueillir les preuves manquantes et réévaluer avant de proposer une modification. | vérifier les preuves d’abord |

### Niveau 5 (1 action)

| Action | Marche à suivre | Qui |
|---|---|---|
| Évaluations comparables `gov-readiness-tracked` | À la prochaine version, garder le même profil et le même périmètre. Consigner la réponse à chaque régression. | agent après accord |

## Tous les critères

### Environnement reproductible (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Versions compatibles `env-tool-versions` | 1 | Réussi | Le guide précise les versions de Python, Git et Node. La CI teste la plus ancienne version de Python prise en charge. (dans les fichiers) Preuve : CONTRIBUTING.md, pyproject.toml |
| Dépendances reproductibles `env-deps-locked` | 1 | Réussi | Les deux ensembles d’outils de contribution ont un fichier de verrouillage. La bibliothèque standard de Python suffit au skill. (en local) Preuve : uv.lock, tools/js/package-lock.json |
| Installation en une commande `env-one-command-setup` | 2 | Réussi | Dans une copie propre, npm run setup a installé les dépendances depuis le cache. (en local) Preuve : package.json |
| Environnement de l’agent isolé de la production `env-isolated-from-prod` | 3 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Environnement reproductible `env-devcontainer` | 2 | Réussi | Le guide explique comment préparer l’environnement et le navigateur facultatif pour tester les rapports. (dans les fichiers) Preuve : CONTRIBUTING.md |
| Services externes simulés en local `env-local-service-doubles` | 3 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Services locaux démarrés en une commande `x-env-local-services` | 2 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Schéma, migrations et données initiales versionnés `x-env-db-schema` | 2 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Droits utiles à la mission `env-task-access` | 3 | Réussi | Codex a modifié le guide dans un clone isolé, lancé les tests et vérifié le correctif sans reprise humaine. (en local) Preuve : CONTRIBUTING.md, .codex/config.toml |

### Boucle de rétroaction locale (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Construire ou lancer le projet `loop-task-runner` | 1 | Réussi | La CLI fonctionne depuis les sources. Les scripts npm regroupent les vérifications. (en local) Preuve : README.md, package.json |
| Mêmes commandes en local et en CI `loop-ci-local-parity` | 2 | Réussi | La CI reprend les tests Python et les contrôles locaux sur les fichiers modifiés. (dans les fichiers) Preuve : package.json, .github/workflows/ci.yml |
| Vérification ciblée `loop-single-test` | 2 | Réussi | Le test de découverte des applications s’exécute seul avec unittest en moins d’une seconde. (en local) Preuve : tests/test_readiness.py |
| Contrôles rapides en local `loop-pre-commit-hooks` | 2 | Réussi | npm run quick vérifie les changements avant le commit, y compris les nouveaux fichiers source. (en local) Preuve : tools/check_changes.py |
| Vérification locale complète en moins de 10 minutes `loop-full-check-under-10min` | 4 | Réussi | npm run check a pris 42 secondes. Les contrôles dans le navigateur ont pris 23 secondes de plus. (en local) Preuve : package.json |
| Orchestration du monorepo et cache de build `x-loop-monorepo-orchestration` | 4 | Sans objet | Une seule application à évaluer. Les deux noms du skill partagent les mêmes sources. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Retour automatique `x-loop-agent-hooks` | 5 | Réussi | Un espace en fin de ligne dans un fichier suivi a déclenché le hook Stop. Codex a terminé après correction. Le hook intervient une fois et ignore les fichiers non suivis. (en local) Preuve : .codex/hooks.json |
| Mission vérifiée sans reprise technique `loop-independent-task` | 4 | Réussi | Le test du guide a relevé l’absence de la commande de revue automatique. Après correction du texte, ce même test et huit tests existants ont réussi. La mission s’arrêtait au correctif local vérifié. (en local) Preuve : CONTRIBUTING.md, tests/test_distribution.py |

### Tests (88 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Contrôle local du comportement `tests-unit` | 1 | Réussi | Les 121 tests et les cinq tests des contrôles de contribution ont réussi sur la révision publiée. (en local) Preuve : tests/test_readiness.py, tests/test_v4.py |
| Tests d’intégration ou de bout en bout `tests-integration-e2e` | 3 | Réussi | Les tests d’intégration couvrent la CLI et l’action GitHub, des données d’entrée au rapport. (en CI) Preuve : tests/test_action.py, tests/test_readiness.py |
| Tests de contrat `tests-contract` | 3 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Tests instables suivis `tests-flaky-tracked` | 4 | Partiel | Le guide demande de conserver le premier échec. Les 95 exécutions examinées ne montrent aucune relance. Les tests intermittents restent difficiles à suivre. (dans les fichiers) Preuve : maintainers/operations.md |
| Tests isolés et parallélisables `x-tests-isolation` | 2 | Réussi | Deux exécutions simultanées des 121 tests ont réussi dans des répertoires temporaires distincts. (en local) Preuve : tests/test_readiness.py |

### Qualité du code et architecture (90 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Qualité du code en local `quality-linter` | 2 | Réussi | Ruff vérifie le Python et ESLint le lecteur de rapports. (en local) Preuve : tools/check_changes.py, tools/js/check.mjs |
| Formatage automatique `quality-formatter` | 2 | Réussi | Ruff contrôle la mise en forme des modifications Python. (en local) Preuve : tools/check_changes.py |
| Typage statique strict `quality-strict-types` | 2 | Partiel | Le vérificateur de types refuse les avertissements. Des paramètres sans annotation et le lecteur web échappent au contrôle. (dans les fichiers) Preuve : pyproject.toml, tools/check_changes.py |
| Règles d’architecture vérifiées `quality-arch-rules` | 4 | Réussi | Pour les deux noms du skill, les tests empêchent la CLI d’importer des bibliothèques réseau ou des outils de développement. (en CI) Preuve : tests/test_boundaries.py |
| Régressions de performance détectées par un outil `x-quality-perf-guards` | 4 | Réussi | Un test limite chaque exemple de rapport autonome à 512 Kio. (en CI) Preuve : tests/test_distribution.py |

### Sécurité en amont (94 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Détection des secrets avant le commit `sec-secret-scanning` | 3 | Partiel | Le contrôle local a repéré les marqueurs factices dans l’index et l’historique sortant. Le refus côté serveur reste à démontrer. (en local) Preuve : tools/check_changes.py, tools/test_check_changes.py |
| SAST à chaque PR `sec-sast` | 4 | Réussi | Le contrôle obligatoire analyse les deux distributions et bloque les alertes de gravité moyenne ou supérieure. (en CI) Preuve : .github/workflows/skill-scan.yml |
| Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | 3 | Réussi | Dependabot suit les outils de contribution et les actions GitHub. Les workflows fixent les actions à un commit précis. (dans les fichiers) Preuve : .github/dependabot.yml, .github/workflows/ci.yml |
| Limites effectives de la mission `sec-agent-permissions` | 3 | Réussi | Dans le même tour de Codex CLI en revue automatique, Python a pu écrire dans le clone. macOS a refusé la même opération sur un fichier témoin identique à l’extérieur. Ce résultat vaut pour le profil testé. (en local) Preuve : .codex/config.toml, CONTRIBUTING.md |
| SBOM et provenance `sec-sbom-provenance` | 4 | Réussi | La version comprend deux ZIP, leurs sommes de contrôle et leurs inventaires. Le workflow de publication atteste leur provenance. (en CI) Preuve : .github/workflows/release.yml, v0.21.0 |
| Fichiers locaux exclus de Git `sec-gitignore` | 2 | Réussi | Git ignore les audits locaux, les fichiers d’environnement et les archives générées. (dans les fichiers) Preuve : .gitignore |
| Journaux sans secrets ni données personnelles `sec-log-scrubbing` | 3 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Secrets servis par un gestionnaire de secrets `x-sec-secrets-management` | 2 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Workflows de CI durcis `x-sec-ci-hardening` | 3 | Réussi | Les tâches des PR ont accès au dépôt en lecture. Seule la publication peut signer les attestations de version. (dans les fichiers) Preuve : .github/workflows/ci.yml, .github/workflows/release.yml |
| Traitement des données personnelles documenté `x-sec-personal-data` | 3 | Réussi | La politique précise quoi conserver en local, quoi retirer et quoi vérifier avant partage. (dans les fichiers) Preuve : SECURITY.md |

### Intégration et livraison continues (75 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Contrôles à l’intégration `ci-on-push` | 3 | Réussi | Les contrôles obligatoires ont réussi avant chacune des 20 fusions examinées sur main. (en CI) Preuve : .github/workflows/ci.yml, GitHub Actions |
| CI terminée en moins de 10 minutes `ci-under-10min` | 4 | Réussi | La durée médiane entre le démarrage du premier job et la fin du dernier contrôle était de 49,5 secondes. L’attente médiane était de quatre secondes. (en CI) Preuve : GitHub Actions |
| Branche principale protégée `ci-branch-protection` | 3 | Partiel | La branche principale exige une PR à jour et six contrôles. Une modification sensible peut encore passer sans revue indépendante. (dans les fichiers) Preuve : CONTRIBUTING.md, GitHub rulesets |
| Petites PR `ci-small-prs` | 3 | Partiel | Après exclusions, la médiane atteint 230,5 lignes modifiées. Huit changements sur vingt dépassent 400 lignes. (dans les fichiers) Preuve : GitHub pull requests |
| Retour arrière simple et pratiqué `ci-rollback` | 4 | Partiel | La restauration locale de la version 0.15.4 a été testée. Le retrait d’une version publique reste documenté sans preuve d’exécution. (dans les fichiers) Preuve : maintainers/operations.md |
| Publication et notes de version automatisées `ci-release-automation` | 4 | Réussi | Le workflow construit et publie les deux archives à partir d’une révision étiquetée. (en CI) Preuve : tools/build_release.py, .github/workflows/release.yml |
| Environnement éphémère par PR `x-ci-preview-envs` | 4 | Sans objet | La CLI et son lecteur HTML autonome se vérifient en local sans déployer d’environnement de prévisualisation. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |

### Documentation et contexte (90 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Guide de démarrage et de vérification `ctx-readme-commands` | 1 | Réussi | Le guide donne les commandes d’installation, de test et de rendu. L’évaluation les a exécutées en local. (dans les fichiers) Preuve : README.md, CONTRIBUTING.md |
| Fichier d’instructions court `ctx-agent-instructions` | 2 | Réussi | Les consignes couvrent les tests, un exemple ciblé, les branches et les limites des droits de publication. (dans les fichiers) Preuve : AGENTS.md |
| Tickets avec critères d’acceptation `ctx-ticket-acceptance` | 3 | Non vérifié | Le formulaire demande des critères d’acceptation. Aucun ticket hors PR ne permet de vérifier leur usage. (dans les fichiers) Preuve : .github/ISSUE_TEMPLATE/task.yml |
| Décisions d’architecture consignées (ADR) `ctx-adr` | 3 | Réussi | La décision explique le calcul hors ligne et le maintien des deux noms du skill. (dans les fichiers) Preuve : maintainers/decisions/001-offline-skill.md |
| Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | 5 | Réussi | Les tests contrôlent les liens locaux et comparent les rapports régénérés aux exemples publiés. (en CI) Preuve : tests/test_distribution.py |
| Skills de l’équipe versionnées avec un responsable `ctx-team-skills` | 5 | Réussi | Le manifeste nomme le responsable du plugin. La copie historique suit la version principale du skill. (dans les fichiers) Preuve : .claude-plugin/plugin.json, tools/sync_alias.py |
| Documentation de l’API générée à partir du code `ctx-api-docs-generated` | 4 | Réussi | La CLI produit son aide et le catalogue à partir de ses options et du barème. (dans les fichiers) Preuve : skills/atlas-agent-readiness/scripts/readiness.py |
| Une seule source d’instructions pour tous les agents `x-ctx-multi-agent-instructions` | 2 | Réussi | Dans la version 0.21.0, Claude importait le guide commun depuis la racine du plugin. La validation stricte signalait cet emplacement. La PR #37 déplace l’import dans .claude/CLAUDE.md. (dans les fichiers) Preuve : AGENTS.md, CLAUDE.md |
| Instructions par composant `x-ctx-nested-instructions` | 3 | Sans objet | Une seule application à évaluer. Les deux noms du skill partagent les mêmes sources. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Vue d’ensemble de l’architecture `x-ctx-architecture-doc` | 3 | Réussi | Le guide d’architecture indique les fichiers chargés de la collecte, du calcul, du rendu et de la distribution. (dans les fichiers) Preuve : maintainers/architecture.md |
| Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` | 5 | Réussi | Les tests confrontent les commandes aux scripts npm, aux tests Python et aux chemins locaux. (en CI) Preuve : tests/test_distribution.py |

### Observabilité (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Journaux structurés lisibles en local `obs-structured-logs` | 4 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Traces et métriques en local `obs-traces-metrics-dev` | 4 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Application démarrable et pilotable en local `obs-run-locally` | 4 | Réussi | La collecte a fonctionné en local. Le rapport hors ligne a été vérifié en deux langues à quatre largeurs d’écran. (en local) Preuve : README.md, tools/check_reports.py |
| Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` | 4 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Contrôle de santé et alertes `obs-health-alerts` | 4 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Procédures d’exploitation (runbooks) `x-obs-runbooks` | 4 | Réussi | Le guide explique comment traiter un contrôle en échec, restaurer une version et vérifier ses attestations. (dans les fichiers) Preuve : maintainers/operations.md |
| Déploiements visibles dans la télémétrie `x-obs-deploy-markers` | 4 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Reproduire un échec `obs-reproduce-failure` | 4 | Réussi | Le guide décrit une régression entre deux versions. La PR #36 documente aussi le test des exports partagés avant et après correction. (en local) Preuve : maintainers/operations.md, tests/test_boundaries.py |

### Gouvernance et revue (60 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | 5 | Réussi | Les PR récentes précisent le rôle de l’agent et les vérifications effectuées sur ses changements. (dans les fichiers) Preuve : .github/pull_request_template.md, PR #36 |
| Interventions de maintenance répétées `gov-maintenance-agents` | 5 | Réussi | Trois interventions vérifiées ont corrigé la sélection des tickets, la détection des secrets et la validation des inventaires de publication. (en CI) Preuve : PR #28, PR #29, PR #34 |
| Évaluations comparables `gov-readiness-tracked` | 5 | Partiel | La procédure de revue existe et ce rapport fixe une référence v4. Le traitement d’une régression entre deux audits v4 comparables reste à démontrer. (dans les fichiers) Preuve : maintainers/operations.md, tests/test_action.py |
| Revue selon le risque `gov-risk-based-review` | 3 | Partiel | Les consignes distinguent les risques. Les contrôles de fusion appliquent encore les mêmes règles aux corrections courantes et aux changements sensibles. (dans les fichiers) Preuve : CONTRIBUTING.md, tools/conventions.py |
| Résultats des missions confiées `x-gov-agent-usage-measured` | 5 | Non vérifié | Les PR fusionnées montrent les travaux acceptés. Il manque une vue des abandons, des reprises techniques et des décisions prises à partir de ces résultats. (dans les fichiers) Preuve : .github/pull_request_template.md, PR #36 |

### Tickets et découverte des tâches (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Modèles de tickets `tasks-issue-templates` | 3 | Réussi | Le formulaire de bug demande une reproduction. Celui des tâches précise les résultats attendus. (dans les fichiers) Preuve : .github/ISSUE_TEMPLATE/bug.yml, .github/ISSUE_TEMPLATE/task.yml |
| Modèle de PR `tasks-pr-template` | 3 | Réussi | GitHub a prérempli les rubriques de la PR sur le changement, les preuves, les risques et le rôle de l’agent. (dans les fichiers) Preuve : .github/pull_request_template.md |
| Délégation traçable `x-tasks-agent-dispatch` | 5 | Réussi | La migration v4 précise le périmètre, les contrôles de compatibilité et le rôle de l’agent. La publication a fait l’objet d’une décision distincte. (dans les fichiers) Preuve : PR #36 |

### Retours de production

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Une nouvelle erreur ouvre un ticket `product-error-to-ticket` | 5 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |

## Méthode

### Points

Un critère rapporte 2 points s’il est satisfait, 1 s’il l’est en partie et 0 sinon. Les critères sans objet sont exclus. Les critères non vérifiés valent zéro point.

### Niveaux

Pour atteindre un niveau, il faut obtenir au moins 80 % des points de ce niveau, satisfaire ses prérequis et avoir atteint tous les niveaux précédents.

### Prérequis

Chaque application doit satisfaire ses propres prérequis. Les prérequis communs s’appliquent au dépôt.

### Évaluation

Un agent de code a évalué le dépôt. Vérifiez les preuves citées avant d’agir. L’échelle proposée par Atlas AI SDLC (sdlc.atlases.dev, CC BY 4.0) n’est pas une norme.

[Atlas Agent Readiness](https://github.com/deboste/agent-readiness) 0.21.0. [Atlas AI SDLC](https://sdlc.atlases.dev/fr/fondations/) (CC BY 4.0)
