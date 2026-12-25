# agent-readiness : préparation aux agents

**Niveau 4 sur 5, Autonome sur une tâche courante.** L’agent corrige un défaut et livre le résultat vérifié jusqu’au point convenu.

Score global : 93 % des points sur 58 critères pris en compte. Prérequis à vérifier : Interventions de maintenance répétées. Contrôles confirmés avant intégration pour 20 changements sur 20 examinés. Succès après envoi : 0. Non vérifiés : 0. Autres résultats : 0. Niveau 5 : 15/18.

Évaluation réalisée par Codex, auto-évaluation (GPT-6) le 25 décembre 2026 au commit 82c43897e0. Profil : Atlas v6. Accès : fichiers du dépôt, forge et exécution de commandes.

**État des vérifications**

- Installation : exécution locale réussie
- Compilation ou lancement : exécution locale réussie
- Test de comportement : exécution locale réussie
- Test ciblé : exécution locale réussie

Le contrôle local a repéré les marqueurs factices dans l’index et l’historique sortant. Le refus côté serveur reste à démontrer.

## Prochaines actions

Terminez les vérifications à ce niveau avant de choisir les corrections à apporter.

Vérifications à faire pour le niveau 5 : Interventions de maintenance répétées (`gov-maintenance-agents`, forge). Les critères non vérifiés ne rapportent aucun point. Pour atteindre ce niveau, il faut aussi confirmer les prérequis.

Demandez à votre agent d’expliquer un point, de vérifier les preuves, de proposer une correction sur une branche ou de préparer des tickets. Choisissez le périmètre avant toute modification ou publication.

## Niveaux

| Niveau | Nom | Points | Seuil | Atteint | Critères |
|---|---|---|---|---|---|
| 1 | Exécutable (2 dans les fichiers, 3 en local) | 10/10 (100 %) | 80 % | oui | 5 |
| 2 | Vérifiable en local (6 dans les fichiers, 7 en local) | 23,5/24 (98 %) | 80 % | oui | 16 |
| 3 | Encadré (11 dans les fichiers, 3 en local, 3 en CI) | 32/34 (94 %) | 80 % | oui | 22 |
| 4 | Autonome sur une tâche courante (2 dans les fichiers, 6 en local, 6 en CI) | 26/28 (93 %) | 80 % | oui | 27 |
| 5 | Autonomie vérifiée sur plusieurs interventions (4 dans les fichiers, 2 en local, 2 en CI, 1 sans confirmation) | 15/18 (83 %) | 80 % | non, provisoire | 10 |

## Piliers

| Pilier | Points | Réussi | Partiel | Échoué | Sans objet | Non vérifié |
|---|---|---|---|---|---|---|
| Environnement reproductible | 100 % | 5 | 0 | 0 | 4 | 0 |
| Boucle de rétroaction locale | 100 % | 7 | 0 | 0 | 1 | 0 |
| Tests | 90 % | 4 | 1 | 0 | 2 | 0 |
| Qualité du code et architecture | 95 % | 5 | 1 | 0 | 0 | 0 |
| Sécurité en amont | 94 % | 7 | 1 | 0 | 3 | 0 |
| Intégration et livraison continues | 92 % | 5 | 1 | 0 | 3 | 0 |
| Documentation et contexte | 100 % | 10 | 0 | 0 | 1 | 0 |
| Observabilité | 100 % | 3 | 0 | 0 | 7 | 0 |
| Gouvernance et revue | 60 % | 2 | 2 | 0 | 0 | 1 |
| Tickets et découverte des tâches | 100 % | 3 | 0 | 0 | 0 | 0 |
| Retours après livraison | n. d. | 0 | 0 | 0 | 1 | 0 |

## Autres actions

Les autres critères non satisfaits ou partiellement satisfaits, par niveau.

### Niveau 2 (1 action)

| Action | Marche à suivre | Qui |
|---|---|---|
| Mode strict `types-strict` | Annoter les entrées des fonctions de calcul et vérifier le rejet des valeurs incompatibles. | agent avec votre aide |

### Niveau 3 (2 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Détection des secrets avant le commit `sec-secret-scanning` | Lecture seule. Recueillir les preuves manquantes et réévaluer avant de proposer une modification. Vérifier le motif du refus et confirmer que la référence distante n’a pas avancé. | vérifier les preuves d’abord |
| Revue selon le risque `gov-risk-based-review` | Examiner les modifications sensibles au cas par cas et consigner le risque accepté. | équipe ou administrateur |

### Niveau 4 (2 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Tests instables suivis `tests-flaky-tracked` | Lors du prochain incident confirmé, conserver le premier échec et suivre sa résolution. | agent avec votre aide |
| Retour arrière simple et pratiqué `ci-rollback` | Lecture seule. Recueillir les preuves manquantes et réévaluer avant de proposer une modification. | vérifier les preuves d’abord |

### Niveau 5 (1 action)

| Action | Marche à suivre | Qui |
|---|---|---|
| Évaluations comparables `gov-readiness-tracked` | À la prochaine revue comparable, consigner la décision et le contrôle de clôture de chaque régression. | agent après accord |

## Tous les critères

### Environnement reproductible (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Versions compatibles `env-tool-versions` | 1 | Réussi | La CI utilise Python 3.9, 3.12 et 3.13 avec uv 0.14.0. Le guide de contribution précise les versions de Git et de Node. (dans les fichiers) Preuve : CONTRIBUTING.md, .github/workflows/ci.yml |
| Dépendances reproductibles `env-deps-locked` | 1 | Réussi | Les deux ensembles d’outils de contribution ont un fichier de verrouillage. La bibliothèque standard de Python suffit au skill. (en local) Preuve : uv.lock, tools/js/package-lock.json |
| Installation en une commande `env-one-command-setup` | 2 | Réussi | Dans un clone vierge, npm run setup a installé les dépendances à partir du cache local. (en local) Preuve : package.json, CONTRIBUTING.md |
| Limites d’accès à la production `env-isolated-from-prod` | 4 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Environnement reproductible `env-devcontainer` | 2 | Réussi | Le guide explique comment préparer l’environnement et le navigateur facultatif pour tester les rapports. (dans les fichiers) Preuve : CONTRIBUTING.md |
| Services externes simulés en local `env-local-service-doubles` | 3 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Services locaux démarrés en une commande `x-env-local-services` | 2 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Schéma, migrations et données initiales versionnés `x-env-db-schema` | 2 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Droits utiles à la mission `env-task-access` | 3 | Réussi | La mission de référence s’arrêtait au correctif local testé. Codex CLI a pu modifier les badges et vérifier leurs libellés en français et en anglais sans toucher aux paquets installés. (en local) Preuve : Issue #39, PR #40, tests/test_public_badges.py |

### Boucle de rétroaction locale (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Construire ou lancer le projet `loop-task-runner` | 1 | Réussi | La CLI fonctionne depuis les sources. Les scripts npm regroupent les vérifications. (en local) Preuve : README.md, package.json |
| Mêmes commandes en local et en CI `loop-ci-local-parity` | 2 | Réussi | La CI reprend les tests Python et les contrôles locaux sur les fichiers modifiés. (dans les fichiers) Preuve : package.json, .github/workflows/ci.yml |
| Vérification ciblée `loop-single-test` | 2 | Réussi | La commande unittest du guide a exécuté le seul test de découverte en moins d’une seconde. Ses assertions désignent l’application ou la bibliothèque mal classée. (en local) Preuve : tests/test_readiness.py, AGENTS.md |
| Contrôles rapides en local `loop-pre-commit-hooks` | 2 | Réussi | npm run quick vérifie les changements avant le commit, y compris les nouveaux fichiers source. (en local) Preuve : tools/check_changes.py |
| Vérification locale complète `loop-full-check-under-10min` | 4 | Réussi | Le contrôle complet de la révision publiée a réussi en 135 secondes. Les tests dans le navigateur ont pris 56 secondes de plus. (en local) Preuve : package.json, tools/check_reports.py |
| Orchestration du monorepo et cache de build `x-loop-monorepo-orchestration` | 4 | Sans objet | Une seule application à évaluer. Les deux noms du skill partagent les mêmes sources. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Retour automatique `x-loop-agent-hooks` | 5 | Réussi | Le profil contributeur charge le hook Stop approuvé. Un essai antérieur du même hook a signalé une espace en fin de ligne dans un fichier suivi avant la fin de la tâche. (en local) Preuve : .codex/hooks.json, CONTRIBUTING.md |
| Mission vérifiée sans reprise technique `loop-independent-task` | 4 | Réussi | Le test des badges a échoué dans les deux langues avant correction. Il a réussi sans modification après mise à jour des libellés. Un pilote de test local a exercé Codex CLI, sans reprise humaine. (en local) Preuve : Issue #39, PR #40, tests/test_public_badges.py Mission livrée en 1 tentative, sans reprise technique. |

### Tests (90 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Contrôle local du comportement `tests-unit` | 1 | Réussi | Les 150 tests du skill et les cinq tests de l’outillage ont réussi, y compris ceux du nouveau barème. (en local) Preuve : tests/test_v5.py, tests/test_readiness.py, tools/test_check_changes.py |
| Parcours critiques `critical-journeys` | 3 | Réussi | Les tests vérifient la collecte, le calcul, la production du rapport et le refus de comparer deux grilles. Avec 24 points sur 30, le niveau passe. Avec 23,5, il échoue. (dans les fichiers) Preuve : tests/test_v5.py, tests/test_readiness.py, tests/test_action.py |
| Tests d’intégration ou de bout en bout `tests-integration-e2e` | 3 | Réussi | Les tests exercent la CLI de la collecte au rapport. Ils vérifient aussi le badge et la comparaison utilisés par la GitHub Action. (en CI) Preuve : tests/test_action.py, tests/test_delivery.py |
| Panne d’une dépendance `remote-failure` | 3 | Sans objet | Le moteur hors ligne ne contacte aucune dépendance distante à l’exécution. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Tests de contrat `tests-contract` | 3 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Tests instables suivis `tests-flaky-tracked` | 4 | Partiel | Le diagnostic conserve le premier échec. Les deux exécutions en parallèle ont réussi. Aucun exemple de test isolé, corrigé puis réintégré n’a été retrouvé. (en local) Preuve : tools/repeat_test.py, tests/test_contracts.py |
| Tests isolés et parallélisables `x-tests-isolation` | 2 | Réussi | Deux exécutions simultanées des 150 tests ont réussi dans des répertoires temporaires distincts. (en local) Preuve : tests/test_readiness.py, tests/test_delivery.py |

### Qualité du code et architecture (95 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Qualité du code en local `quality-linter` | 2 | Réussi | Ruff vérifie le Python et ESLint le lecteur de rapports. (en local) Preuve : tools/check_changes.py, tools/js/check.mjs |
| Formatage automatique `quality-formatter` | 2 | Réussi | Ruff contrôle la mise en forme des modifications Python. (en local) Preuve : tools/check_changes.py |
| Vérification des types `types-checked` | 2 | Réussi | Le contrôle habituel lance ty sur le projet Python et propage les erreurs. Il a réussi sur la révision publiée. (dans les fichiers) Preuve : tools/check_changes.py, package.json |
| Mode strict `types-strict` | 2 | Partiel | Les avertissements font échouer le contrôle. Certains paramètres du moteur restent sans annotation. (dans les fichiers) Preuve : tools/check_changes.py, pyproject.toml |
| Règles d’architecture vérifiées `quality-arch-rules` | 4 | Réussi | Les tests contrôlent les imports des deux distributions, y compris le nouveau module des composants. Ils refusent les clients réseau et les outils de développement dans la CLI. (en CI) Preuve : tests/test_boundaries.py |
| Régressions de performance détectées par un outil `x-quality-perf-guards` | 4 | Réussi | Un test limite chaque exemple de rapport autonome à 512 Kio. (en CI) Preuve : tests/test_distribution.py |

### Sécurité en amont (94 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Détection des secrets avant le commit `sec-secret-scanning` | 3 | Partiel | Le contrôle local a repéré les marqueurs factices dans l’index et l’historique sortant. Le refus côté serveur reste à démontrer. (en local) Preuve : tools/check_changes.py, tools/test_check_changes.py |
| SAST à chaque PR `sec-sast` | 4 | Réussi | Le contrôle obligatoire analyse les deux distributions et bloque les alertes de gravité moyenne ou supérieure. (en CI) Preuve : .github/workflows/skill-scan.yml |
| Vérifications sur l’application en marche `web-runtime-check` | 4 | Sans objet | Le rapport HTML se consulte hors ligne. Le skill n’expose aucun serveur web. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | 3 | Réussi | Dependabot suit les outils de contribution et les actions GitHub. Les workflows fixent les actions à un commit précis. (dans les fichiers) Preuve : .github/dependabot.yml, .github/workflows/ci.yml |
| Limites effectives de la mission `sec-agent-permissions` | 3 | Réussi | Le profil contributeur conserve la revue automatique et les limites d’écriture. Lors de la correction des badges, une écriture dans le clone a réussi et la même opération hors du clone a été refusée. Cet audit a revérifié la configuration. (en local) Preuve : .codex/config.toml, CONTRIBUTING.md, PR #40 |
| SBOM et provenance `sec-sbom-provenance` | 4 | Réussi | Chaque ZIP téléchargé correspond à sa somme de contrôle et à son inventaire signé de 22 fichiers. Les attestations GitHub relient les deux archives au workflow et au tag de publication. (en CI) Preuve : .github/workflows/release.yml, v0.26.0 |
| Fichiers locaux exclus de Git `sec-gitignore` | 2 | Réussi | Git ignore les audits locaux, les fichiers d’environnement et les archives générées. (dans les fichiers) Preuve : .gitignore |
| Journaux sans secrets ni données personnelles `sec-log-scrubbing` | 3 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Secrets servis par un gestionnaire de secrets `x-sec-secrets-management` | 2 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Workflows de CI durcis `x-sec-ci-hardening` | 3 | Réussi | Les tâches des PR ont accès au dépôt en lecture. Seule la publication peut signer les attestations de version. (dans les fichiers) Preuve : .github/workflows/ci.yml, .github/workflows/release.yml |
| Traitement des données personnelles documenté `x-sec-personal-data` | 3 | Réussi | La politique précise quoi conserver en local, quoi retirer et quoi vérifier avant partage. (dans les fichiers) Preuve : SECURITY.md |

### Intégration et livraison continues (92 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Contrôles à l’intégration `ci-on-push` | 3 | Réussi | Pour chacune des 20 dernières fusions, les six contrôles ont réussi sur la révision exacte de la PR avant fusion. La vérification tient compte des changements de nom de la PR #49. (en CI) Preuve : GitHub Actions, PR #49, PR #50, PR #61 |
| CI terminée en moins de 10 minutes `ci-under-10min` | 4 | Réussi | Sur 20 fusions, la durée médiane du démarrage du premier job au dernier succès atteint 87,5 secondes. L’attente médiane est de six secondes. (en CI) Preuve : GitHub Actions, PR #61 |
| Branche principale protégée `ci-branch-protection` | 3 | Réussi | La branche principale exige une PR à jour, six contrôles et la résolution des discussions. Les envois forcés et la suppression sont bloqués. Le mainteneur unique peut relire ses propres changements. (en CI) Preuve : CONTRIBUTING.md, GitHub rulesets |
| Petites PR `ci-small-prs` | 3 | Réussi | La médiane atteint 103 lignes sur vingt fusions et 145 sur les vingt dernières hors robots de dépendances. Quatre dépassent 400 lignes dans chaque série, hors fichiers générés et verrous. (dans les fichiers) Preuve : GitHub PRs #50, #51, #56, #61 |
| Retour arrière simple et pratiqué `ci-rollback` | 4 | Partiel | Les deux distributions des versions 0.21.0 et 0.20.0 ont été restaurées en local. Les archives, la CLI et les rapports ont été vérifiés, ainsi que les attestations de la version 0.21.0. Aucun retrait public observé. (en local) Preuve : maintainers/operations.md |
| Exposition progressive `controlled-rollout` | 4 | Sans objet | Les utilisateurs choisissent la version installée. Aucune activation centralisée par groupe. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Retrait des feature flags `flag-retirement` | 4 | Sans objet | Le moteur et le lecteur ne comportent aucun feature flag temporaire. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Publication et notes de version automatisées `ci-release-automation` | 4 | Réussi | Le workflow de la version 0.26.0 a vérifié le tag et exécuté les tests avant de publier les deux ZIP, leurs sommes de contrôle et leurs inventaires signés. (en CI) Preuve : GitHub Actions #51853418090, .github/workflows/release.yml |
| Environnement éphémère par PR `x-ci-preview-envs` | 4 | Sans objet | La CLI et son lecteur HTML autonome se vérifient en local sans déployer d’environnement de prévisualisation. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |

### Documentation et contexte (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Guide de démarrage et de vérification `ctx-readme-commands` | 1 | Réussi | Le guide donne les commandes d’installation, de test et de rendu. L’évaluation les a exécutées en local. (dans les fichiers) Preuve : README.md, CONTRIBUTING.md |
| Fichier d’instructions court `ctx-agent-instructions` | 2 | Réussi | Les consignes couvrent les tests, un exemple ciblé, les branches et les limites des droits de publication. (dans les fichiers) Preuve : AGENTS.md |
| Tickets avec critères d’acceptation `ctx-ticket-acceptance` | 3 | Réussi | Les trois tickets de maintenance précisent le résultat attendu. Les PR associées décrivent les tests et leurs limites. L’échantillon ne contient aucun signalement de bug. (dans les fichiers) Preuve : Issues #39, #41, #42, PRs #40, #43, #44 |
| Décisions d’architecture consignées (ADR) `ctx-adr` | 3 | Réussi | La décision explique le calcul hors ligne et le maintien des deux noms du skill. (dans les fichiers) Preuve : maintainers/decisions/001-offline-skill.md |
| Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | 5 | Réussi | Les tests contrôlent les liens locaux et comparent les rapports régénérés aux exemples publiés. (en CI) Preuve : tests/test_distribution.py |
| Skills de l’équipe versionnées avec un responsable `ctx-team-skills` | 5 | Réussi | Le manifeste nomme le responsable du plugin. La copie historique suit la version principale du skill. (dans les fichiers) Preuve : .claude-plugin/plugin.json, tools/sync_alias.py |
| Documentation de l’API générée à partir du code `ctx-api-docs-generated` | 4 | Réussi | La CLI produit son aide et le catalogue à partir de ses options et du barème. (dans les fichiers) Preuve : skills/atlas-agent-readiness/scripts/readiness.py |
| Une seule source d’instructions pour tous les agents `x-ctx-multi-agent-instructions` | 2 | Réussi | Claude Code importe les consignes communes depuis le répertoire du projet. La validation stricte du plugin a réussi. Un test vérifie la cible de l’import. (en local) Preuve : AGENTS.md, .claude/CLAUDE.md, tests/test_distribution.py |
| Instructions par composant `x-ctx-nested-instructions` | 3 | Sans objet | Une seule application à évaluer. Les deux noms du skill partagent les mêmes sources. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Vue d’ensemble de l’architecture `x-ctx-architecture-doc` | 3 | Réussi | Le guide d’architecture indique les fichiers chargés de la collecte, du calcul, du rendu et de la distribution. (dans les fichiers) Preuve : maintainers/architecture.md |
| Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` | 5 | Réussi | Les tests confrontent les commandes aux scripts npm, aux tests Python et aux chemins locaux. (en CI) Preuve : tests/test_distribution.py |

### Observabilité (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Journaux structurés lisibles en local `obs-structured-logs` | 4 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Traces en développement `dev-traces` | 4 | Sans objet | Le calcul et la génération du rapport ne traversent aucun service distant. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Mesures en développement `dev-metrics` | 4 | Sans objet | La CLI termine après avoir écrit les rapports. Aucun service de développement à mesurer. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Application démarrable et pilotable en local `obs-run-locally` | 4 | Réussi | La CLI a trouvé une seule application. Les deux rapports hors ligne se sont ouverts à quatre largeurs d’écran. Aucun service n’a été nécessaire pour démarrer. (en local) Preuve : README.md, tools/check_reports.py |
| Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` | 4 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| État du service `service-health` | 4 | Sans objet | Le paquet ne fait tourner aucun service permanent. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Acheminement des alertes `alert-routing` | 4 | Sans objet | L’utilisation locale du skill ne nécessite aucune astreinte. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Procédures d’exploitation (runbooks) `x-obs-runbooks` | 4 | Réussi | Le guide explique comment traiter un contrôle en échec, restaurer une version et vérifier ses attestations. (dans les fichiers) Preuve : maintainers/operations.md |
| Déploiements visibles dans la télémétrie `x-obs-deploy-markers` | 4 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |
| Reproduire un échec `obs-reproduce-failure` | 4 | Réussi | Le guide décrit une régression entre deux versions. La PR #36 documente aussi le test des exports partagés avant et après correction. (en local) Preuve : maintainers/operations.md, tests/test_boundaries.py |

### Gouvernance et revue (60 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | 5 | Réussi | Les PR identifient les agents et distinguent le développement de la revue de conception. Les mêmes contrôles s’appliquent à chaque contribution. (dans les fichiers) Preuve : PR #50, PR #61, .github/pull_request_template.md |
| Interventions de maintenance répétées `gov-maintenance-agents` | 5 | Non vérifié | Les PR identifient Codex et les contrôles réussis. Pour confirmer le niveau 5, retrouver les trois dernières tentatives de maintenance du même profil, y compris les abandons éventuels. Chacune doit avoir abouti à un résultat vérifié sans reprise technique. (dans les fichiers) Preuve : PR #58, #59, #60 |
| Évaluations comparables `gov-readiness-tracked` | 5 | Partiel | Deux évaluations antérieures portaient sur la même mission et la même grille. Cette évaluation ouvre une nouvelle série. Le suivi d’une régression réelle jusqu’à sa résolution reste à observer. (dans les fichiers) Preuve : maintainers/operations.md, tools/review.py |
| Revue selon le risque `gov-risk-based-review` | 3 | Partiel | Le filtre consultatif a signalé 16 des 20 dernières fusions. Les six contrôles s’appliquent à chaque PR. Le filtre seul ne permet pas d’établir comment chaque risque a été traité. (dans les fichiers) Preuve : CONTRIBUTING.md, tools/review.py |
| Résultats des missions confiées `x-gov-agent-usage-measured` | 5 | Réussi | Le bilan antérieur de cinq missions acceptées sans reprise technique a conduit à conserver la revue automatique. Il ne précise pas le profil utilisé pour chaque mission. (en local) Preuve : PRs #37, #38, #40, #43, #44, tools/review.py |

### Tickets et découverte des tâches (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Modèles de tickets `tasks-issue-templates` | 3 | Réussi | Le formulaire de bug demande une reproduction. Celui des tâches précise les résultats attendus. (dans les fichiers) Preuve : .github/ISSUE_TEMPLATE/bug.yml, .github/ISSUE_TEMPLATE/task.yml |
| Modèle de PR `tasks-pr-template` | 3 | Réussi | GitHub a prérempli les rubriques de la PR sur le changement, les preuves, les risques et le rôle de l’agent. (dans les fichiers) Preuve : .github/pull_request_template.md |
| Délégation traçable `x-tasks-agent-dispatch` | 5 | Réussi | La migration v4 précise le périmètre, les contrôles de compatibilité et le rôle de l’agent. La publication a fait l’objet d’une décision distincte. (dans les fichiers) Preuve : PR #36 |

### Retours après livraison

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Une nouvelle erreur ouvre un ticket `product-error-to-ticket` | 5 | Sans objet | Une seule CLI hors ligne et une copie de compatibilité générée, sans serveur, base de données ni API distante. (dans les fichiers) Preuve : maintainers/architecture.md, SECURITY.md |

## Méthode

### Points

Chaque critère vaut deux points, sauf les six signalés à un point. Une réponse partielle vaut la moitié. Les critères sans objet sont exclus. Les critères non vérifiés valent zéro point.

### Niveaux

Pour atteindre un niveau, il faut obtenir au moins 80 % des points de ce niveau, satisfaire ses prérequis et avoir atteint tous les niveaux précédents.

### Prérequis

Chaque application doit satisfaire ses propres prérequis. Les prérequis communs s’appliquent au dépôt.

### Évaluation

Un agent de code a évalué le dépôt. Vérifiez les preuves citées avant d’agir. L’échelle proposée par Atlas AI SDLC (sdlc.atlases.dev, CC BY 4.0) n’est pas une norme.

### Niveau possible

Si toutes les vérifications manquantes réussissent, le niveau pourrait atteindre 5/5.

**Exécutant** Codex CLI 0.179.0

**Profil de l’exécutant** Contribution avec revue automatique

**Environnement** macOS, écriture dans le projet, commandes sans réseau, hook Stop actif

**Mission** Retirer la version du référentiel des badges du dépôt et de leurs libellés accessibles sans modifier les deux skills distribués

**Point d’arrêt** Correctif local vérifié avant intégration

Préparation : correction vérifiée / Fusion : non vérifiée / Publication : non vérifiée. Ces constats ne donnent aucun droit.

. / Configuration / oui / 2026-12-25 / 82c43897e0

. / Exécution / oui / 2026-12-25 / 82c43897e0

La demande est-elle claire ? Tickets avec critères d’acceptation : réussi / Fichier d’instructions court : réussi

Comment vérifier le changement ? Vérification ciblée : réussi / Contrôle local du comportement : réussi

Où l’agent doit-il s’arrêter ? Limites effectives de la mission : réussi / Branche principale protégée : réussi

Comment corriger un échec ? Reproduire un échec : réussi / Retour arrière simple et pratiqué : partiel

[Atlas Agent Readiness](https://github.com/deboste/agent-readiness) 0.26.0. [Atlas AI SDLC](https://sdlc.atlases.dev/fr/fondations/) (CC BY 4.0)
