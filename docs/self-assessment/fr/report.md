# agent-readiness : préparation aux agents

**Niveau 2 sur 5, Vérifiable en local.** L’agent isole un test et vérifie sa correction avant de partager le code.

Score global : 72 % des points sur 52 critères pris en compte. Niveau 3 (Encadré) : 67 % des points, pour un seuil de 80 %. Il manque 4 points. Prérequis à vérifier : Permissions de l’agent fixées dans la configuration.

Évaluation réalisée par Hermes, auto-évaluation (gpt-6.3-astra) le 14 décembre 2026 au commit 7efd0f44fb. Profil : Atlas. Accès : fichiers du dépôt, forge et exécution de commandes.

**État des vérifications**

- Installation : exécution locale réussie
- Compilation ou lancement : exécution locale réussie
- Test de comportement : exécution locale réussie
- Test ciblé : exécution locale réussie

Avant de déléguer, vérifiez les écarts de sécurité signalés.

## Prochaines actions

Ces actions ne suffisent pas à elles seules. Les critères non vérifiés de ce niveau comptent aussi.

| Action | Marche à suivre | Qui |
|---|---|---|
| Option pour atteindre le seuil : Branche principale protégée `ci-branch-protection` | Étudier la possibilité de rendre les tests existants obligatoires et vérifier l’effet sur une PR d’essai. Vérifier qu’un test en attente empêche la fusion. | équipe ou administrateur |
| Option pour atteindre le seuil : Détection des secrets avant le commit `sec-secret-scanning` | Examiner un contrôle avant envoi et le tester avec un marqueur fictif. Un essai doit bloquer un secret fictif et accepter un fichier sans secret. Vérifier les protections existantes. L’agent peut préparer le contrôle local. Confirmer que le contrôle distant bloque les fuites et solliciter un administrateur si les droits manquent. | agent avec votre aide |
| Option pour atteindre le seuil : Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | Vérifier le processus de mise à jour sur un changement de dépendance réel. | agent après accord |

Vérifications à faire pour le niveau 3 : Permissions de l’agent fixées dans la configuration (`sec-agent-permissions`, fichiers du dépôt), Tickets avec critères d’acceptation (`ctx-ticket-acceptance`, outils externes). Si l’un de ces contrôles échoue, le plan risque de ne plus suffire.

## Comparer les scénarios

Chaque scénario part du résultat actuel et suppose que les corrections indiquées fonctionnent. Les critères non vérifiés le restent. Relancez l’évaluation pour confirmer le niveau.

### Plan partiel : insuffisant pour changer de niveau

Niveau inchangé (2). N3 : de 67 % à 80 %.

- Branche principale protégée
- Détection des secrets avant le commit
- Dépendances analysées, épinglées et mises à jour

Demandez à votre agent d’expliquer un point, de vérifier les preuves, de proposer une correction sur une branche ou de préparer des tickets. Choisissez le périmètre avant toute modification ou publication.

## Niveaux

| Niveau | Nom | Points | Seuil | Atteint | Critères |
|---|---|---|---|---|---|
| 1 | Exécutable (2 dans les fichiers, 3 en local) | 100 % | 80 % | oui | 5 |
| 2 | Vérifiable en local (1 dans les fichiers, 10 en local) | 91 % | 80 % | oui | 15 |
| 3 | Encadré (10 dans les fichiers, 2 en local, 1 en CI, 2 sans confirmation) | 67 % | 80 % | non, provisoire | 20 |
| 4 | Rapide et observable (5 dans les fichiers, 6 en local, 1 en CI) | 71 % | 80 % | non | 20 |
| 5 | Auto-entretenu (6 dans les fichiers, 2 en local, 1 sans confirmation) | 44 % | 80 % | non | 10 |

## Piliers

| Pilier | Points | Réussi | Partiel | Échoué | Sans objet | Non vérifié |
|---|---|---|---|---|---|---|
| Environnement reproductible | 100 % | 4 | 0 | 0 | 4 | 0 |
| Boucle de rétroaction locale | 83 % | 5 | 0 | 1 | 1 | 0 |
| Tests | 75 % | 3 | 0 | 1 | 1 | 0 |
| Qualité du code et architecture | 75 % | 2 | 2 | 0 | 1 | 0 |
| Sécurité en amont | 62 % | 4 | 2 | 1 | 2 | 1 |
| Intégration et livraison continues | 58 % | 2 | 3 | 1 | 1 | 0 |
| Documentation et contexte | 83 % | 7 | 1 | 0 | 2 | 1 |
| Observabilité | 100 % | 3 | 0 | 0 | 5 | 0 |
| Gouvernance et revue | 30 % | 0 | 3 | 1 | 0 | 1 |
| Tickets et découverte des tâches | 67 % | 2 | 0 | 1 | 0 | 0 |
| Retours de production | n. d. | 0 | 0 | 0 | 1 | 0 |

## Autres actions

Les autres critères non satisfaits ou partiellement satisfaits, par niveau.

### Niveau 2 (2 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Qualité du code en local `quality-linter` | Vérifier sur un exemple que le contrôle du lecteur détecte les variables non définies. | agent après accord |
| Typage statique strict `quality-strict-types` | Typer les entrées du calcul et vérifier le rejet d’un type incorrect. | agent avec votre aide |

### Niveau 3 (2 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Petites PR `ci-small-prs` | Séparer les refactorisations des changements de comportement et mesurer le prochain échantillon. | équipe ou administrateur |
| Revue adaptée au risque `gov-risk-based-review` | Comparer la règle aux revues de changements sensibles. | équipe ou administrateur |

### Niveau 4 (5 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Tests instables suivis `tests-flaky-tracked` | Recenser les échecs intermittents par test et consigner leur résolution. | agent avec votre aide |
| SBOM et provenance `sec-sbom-provenance` | Vérifier que les deux documents correspondent à l’empreinte de la même archive avant publication. Contrôler la validité de la signature et le contenu du ZIP par rapport à l’inventaire. | agent après accord |
| Retour arrière simple et pratiqué `ci-rollback` | Consigner le résultat de la prochaine restauration réelle. | équipe ou administrateur |
| Publication et notes de version automatisées `ci-release-automation` | Comparer la version et les notes proposées aux changements intégrés. | agent après accord |
| Documentation de l’API générée à partir du code `ctx-api-docs-generated` | Comparer les options documentées dans les deux langues à l’aide de la CLI. | agent après accord |

### Niveau 5 (5 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Agents de maintenance `gov-maintenance-agents` | Tester une tâche de maintenance bien délimitée et examiner les modifications proposées. | agent avec votre aide |
| Hooks de l’agent pour les contrôles rapides `x-loop-agent-hooks` | Si nécessaire, examiner un hook de fin de session et le tester à part. | agent après accord |
| Tickets assignables à un agent `x-tasks-agent-dispatch` | Définir un transfert validé par une personne et le tester sur un ticket fictif. | agent avec votre aide |
| PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | Utiliser une mention uniforme et comparer les exigences de revue. | agent avec votre aide |
| Préparation aux agents mesurée dans le temps `gov-readiness-tracked` | Conserver des audits comparables et vérifier qu’une régression est signalée. | agent après accord |

## Tous les critères

### Environnement reproductible (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Versions compatibles `env-tool-versions` | 1 | Réussi | Le guide précise les versions de Python, Git, Node.js avec npm et uv. (dans les fichiers) Preuve : CONTRIBUTING.md · pyproject.toml |
| Dépendances reproductibles `env-deps-locked` | 1 | Réussi | Les outils de développement sont verrouillés. Le skill ne dépend d’aucun paquet tiers. (en local) Preuve : uv.lock · npm run setup |
| Installation en une commande `env-one-command-setup` | 2 | Réussi | Une commande prépare les contrôles locaux sans variable d’environnement à définir. (en local) Preuve : package.json · npm run setup |
| Environnement de l’agent isolé de la production `env-isolated-from-prod` | 3 | Sans objet | La CLI ne se connecte à aucun environnement de production. |
| Environnement reproductible `env-devcontainer` | 2 | Réussi | Le guide détaille les prérequis et l’installation du navigateur pour les tests facultatifs. (en local) Preuve : CONTRIBUTING.md |
| Services externes simulés en local `env-local-service-doubles` | 3 | Sans objet | Les tests ne dépendent d’aucun service réseau. |
| Services locaux démarrés en une commande `x-env-local-services` | 2 | Sans objet | Il n’y a aucun service à lancer. |
| Schéma, migrations et données initiales versionnés `x-env-db-schema` | 2 | Sans objet | Le skill n’utilise pas de base de données. |

### Boucle de rétroaction locale (83 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Construire ou lancer le projet `loop-task-runner` | 1 | Réussi | Une commande regroupe les contrôles locaux et les tests. (en local) Preuve : package.json · npm run check |
| Mêmes commandes en local et en CI `loop-ci-local-parity` | 2 | Réussi | La même commande unittest est passée en local et dans la CI sur trois versions de Python. (en local) Preuve : .github/workflows/ci.yml · PR #21 |
| Vérification ciblée `loop-single-test` | 2 | Réussi | La commande du guide a lancé uniquement le test de détection des applications, avec succès. (en local) Preuve : python3 -m unittest tests.test_readiness.Monorepo.test_apps_discovered |
| Contrôles rapides en local `loop-pre-commit-hooks` | 2 | Réussi | La commande prévue avant fusion exécute les contrôles rapides sans installer de hook. (en local) Preuve : AGENTS.md · npm run quick |
| Vérification locale complète en moins de 10 minutes `loop-full-check-under-10min` | 4 | Réussi | Le contrôle local complet a pris 20,3 secondes, outils déjà installés. Les tests navigateur s’exécutent à part. (en local) Preuve : npm run check · Linux x86_64 · Python 3.14.9 |
| Orchestration du monorepo et cache de build `x-loop-monorepo-orchestration` | 4 | Sans objet | Le dépôt distribue un seul skill. |
| Hooks de l’agent pour les contrôles rapides `x-loop-agent-hooks` | 5 | Échoué | Aucun hook versionné ne lance les contrôles en fin de session. (dans les fichiers) Preuve : AGENTS.md · .claude-plugin/ |

### Tests (75 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Contrôle local du comportement `tests-unit` | 1 | Réussi | Les 88 tests couvrent notamment le calcul et les prérequis sans service externe. Les trois tests des outils de contribution passent aussi. (en local) Preuve : tests/test_readiness.py · npm run check |
| Tests d’intégration ou de bout en bout `tests-integration-e2e` | 3 | Réussi | La CI teste la CLI de la collecte au rendu. Six parcours navigateur ont aussi réussi en local. (en local) Preuve : tests/test_readiness.py · PR #21 · npm run reports |
| Tests de contrat `tests-contract` | 3 | Sans objet | Aucun contrat entre services n’est en jeu. |
| Tests instables suivis `tests-flaky-tracked` | 4 | Échoué | Le guide explique comment reproduire les échecs intermittents, sans en suivre la fréquence. (dans les fichiers) Preuve : tests/ · maintainers/operations.md |
| Tests isolés et parallélisables `x-tests-isolation` | 2 | Réussi | Les 43 scénarios sont passés dans un ordre aléatoire avec des répertoires temporaires. (en local) Preuve : tests/test_readiness.py · Monorepo · seed 404 |

### Qualité du code et architecture (75 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Qualité du code en local `quality-linter` | 2 | Partiel | Ruff analyse le Python. Node ne vérifie que la syntaxe du JavaScript embarqué. (en local) Preuve : tools/check_changes.py · npm run quick |
| Formatage automatique `quality-formatter` | 2 | Réussi | Le contrôle local impose le formatage des nouveaux fichiers Python et des lignes modifiées. (en local) Preuve : tools/check_changes.py · ruff format --check |
| Typage statique strict `quality-strict-types` | 2 | Partiel | Les avertissements bloquent la validation, mais certaines signatures restent sans annotation. (en local) Preuve : pyproject.toml · ty check --error-on-warning |
| Règles d’architecture vérifiées `quality-arch-rules` | 4 | Sans objet | La CLI tient dans un module sans couches de services. |
| Régressions de performance détectées par un outil `x-quality-perf-guards` | 4 | Réussi | La CI limite chaque rapport autonome Acme à 512 Kio. (en local) Preuve : tests/test_distribution.py · PR #21 |

### Sécurité en amont (62 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Détection des secrets avant le commit `sec-secret-scanning` | 3 | Partiel | Le contrôle local fait partie d’une commande à lancer soi-même. Il ne se déclenche pas automatiquement avant un envoi. (dans les fichiers) Preuve : CONTRIBUTING.md · tools/check_changes.py |
| SAST à chaque PR `sec-sast` | 4 | Réussi | Cisco Skill Scanner a analysé le contenu du paquet. Une alerte de gravité moyenne ou supérieure fait échouer la tâche. (dans les fichiers) Preuve : .github/workflows/skill-scan.yml · PR #21 |
| Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | 3 | Partiel | Les actions ciblent des commits précis. L’échantillon ne montre pas de cycle automatisé de mise à jour des dépendances. (dans les fichiers) Preuve : .github/workflows/ci.yml · uv.lock |
| Permissions de l’agent fixées dans la configuration `sec-agent-permissions` | 3 | Non vérifié | Les consignes ne prouvent pas quelles opérations l’environnement de l’agent autorise réellement. (dans les fichiers) Preuve : SECURITY.md |
| SBOM et provenance `sec-sbom-provenance` | 4 | Échoué | La version publiée contient un ZIP et son empreinte, sans nomenclature logicielle ni attestation de provenance signée. (dans les fichiers) Preuve : .github/workflows/release.yml · v0.18.0 |
| Fichiers locaux exclus de Git `sec-gitignore` | 2 | Réussi | Aucun fichier suivi ne correspond aux règles d’exclusion. (en local) Preuve : .gitignore · git ls-files -ci --exclude-standard |
| Journaux sans secrets ni données personnelles `sec-log-scrubbing` | 3 | Sans objet | La CLI ne centralise pas de journaux. |
| Secrets servis par un gestionnaire de secrets `x-sec-secrets-management` | 2 | Sans objet | Les tests locaux ne nécessitent aucun identifiant. |
| Workflows de CI durcis `x-sec-ci-hardening` | 3 | Réussi | Les droits varient selon la tâche. Le contrôle hors ligne avec zizmor a réussi. (en local) Preuve : .github/workflows/ · npm run quick |
| Traitement des données personnelles documenté `x-sec-personal-data` | 3 | Réussi | Les tests vérifient que les exports de partage ne contiennent pas les chaînes privées. (dans les fichiers) Preuve : SECURITY.md · tests/test_readiness.py |

### Intégration et livraison continues (58 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Contrôles à l’intégration `ci-on-push` | 3 | Réussi | Les tests ont réussi sur les 20 révisions finales avant fusion. Cela établit leur exécution, pas leur caractère obligatoire. (en CI) Preuve : GitHub · PR #2–#21 · ci.yml |
| CI terminée en moins de 10 minutes `ci-under-10min` | 4 | Réussi | Du début du premier contrôle à la fin du dernier, la durée médiane était de 30,5 secondes. (en CI) Preuve : GitHub · PR #2–#21 |
| Branche principale protégée `ci-branch-protection` | 3 | Échoué | Les tests ont précédé chaque fusion observée, sans constituer une condition obligatoire de fusion. (dans les fichiers) Preuve : GitHub · main |
| Petites PR `ci-small-prs` | 3 | Partiel | Sept changements dépassent 400 lignes ajoutées, hors exemples générés et fichier de verrouillage. (dans les fichiers) Preuve : git diff --numstat · PR #2–#21 |
| Retour arrière simple et pratiqué `ci-rollback` | 4 | Partiel | L’exercice documenté a rétabli une copie locale. Aucune version publique n’a fait l’objet d’un retour arrière. (en local) Preuve : maintainers/operations.md · v0.15.4 |
| Publication et notes de version automatisées `ci-release-automation` | 4 | Partiel | Un tag déclenche la création et la publication du paquet. La version et les notes restent manuelles. (dans les fichiers) Preuve : .github/workflows/release.yml |
| Environnement éphémère par PR `x-ci-preview-envs` | 4 | Sans objet | Acme est un exemple statique, sans service à déployer. |

### Documentation et contexte (83 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Guide de démarrage et de vérification `ctx-readme-commands` | 1 | Réussi | Les commandes d’installation et de test sont documentées. (dans les fichiers) Preuve : README.md · CONTRIBUTING.md |
| Fichier d’instructions court `ctx-agent-instructions` | 2 | Réussi | Le guide donne un test ciblé et précise que la présence d’un fichier ne suffit pas à valider un critère. (dans les fichiers) Preuve : AGENTS.md · npm run check |
| Tickets avec critères d’acceptation `ctx-ticket-acceptance` | 3 | Non vérifié | Les modèles existent, mais aucun ticket accepté ne permettait d’évaluer la pratique. (dans les fichiers) Preuve : .github/ISSUE_TEMPLATE/ |
| Décisions d’architecture consignées (ADR) `ctx-adr` | 3 | Réussi | La décision explique le choix du fonctionnement hors ligne. (dans les fichiers) Preuve : maintainers/decisions/001-offline-skill.md |
| Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | 5 | Réussi | La CI contrôle les liens relatifs de la documentation du skill et des contributeurs. (en local) Preuve : tests/test_distribution.py · test_local_references |
| Skills de l’équipe versionnées avec un responsable `ctx-team-skills` | 5 | Réussi | Le manifeste identifie le propriétaire et référence l’unique plugin. (dans les fichiers) Preuve : .claude-plugin/marketplace.json |
| Documentation de l’API générée à partir du code `ctx-api-docs-generated` | 4 | Partiel | La CLI génère son aide, mais les contrôles ne couvrent qu’une partie de la référence des commandes. (en local) Preuve : readiness.py --help · tests/test_distribution.py |
| Une seule source d’instructions pour tous les agents `x-ctx-multi-agent-instructions` | 2 | Sans objet | Les contributeurs utilisent un seul guide. |
| Instructions par composant `x-ctx-nested-instructions` | 3 | Sans objet | L’unique application n’a pas besoin de guides imbriqués. |
| Vue d’ensemble de l’architecture `x-ctx-architecture-doc` | 3 | Réussi | La carte relie les installateurs, le catalogue, le calcul, le rendu et le contenu du paquet. (dans les fichiers) Preuve : maintainers/architecture.md |
| Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` | 5 | Réussi | La suite vérifie les chemins et exécute le test ciblé indiqué dans AGENTS.md. (en local) Preuve : tests/test_distribution.py · test_guide_commands |

### Observabilité (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Journaux structurés lisibles en local `obs-structured-logs` | 4 | Sans objet | La CLI s’adresse directement à l’utilisateur. |
| Traces et métriques en local `obs-traces-metrics-dev` | 4 | Sans objet | Aucun processus serveur à instrumenter. |
| Application démarrable et pilotable en local `obs-run-locally` | 4 | Réussi | La CLI a indiqué la version 0.18.0 et détecté une application. (en local) Preuve : readiness.py --version · collect |
| Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` | 4 | Sans objet | Le client n’envoie pas de télémétrie. |
| Contrôle de santé et alertes `obs-health-alerts` | 4 | Sans objet | Aucun service en continu à superviser. |
| Procédures d’exploitation (runbooks) `x-obs-runbooks` | 4 | Réussi | Le guide couvre les échecs de contrôle, la vérification des versions et la restauration locale. (dans les fichiers) Preuve : maintainers/operations.md |
| Déploiements visibles dans la télémétrie `x-obs-deploy-markers` | 4 | Sans objet | La CLI s’installe localement, sans déploiement de service. |
| Reproduire un échec `obs-reproduce-failure` | 4 | Réussi | Le même test de régression a échoué sur la v0.15.3 puis réussi sur la v0.15.4. (en local) Preuve : maintainers/operations.md · test_briefs_and_tickets_keep_evidence_out_of_instructions |

### Gouvernance et revue (30 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | 5 | Partiel | La mention d’un outil dans la description ne suffit pas à identifier l’auteur du changement. (dans les fichiers) Preuve : .github/pull_request_template.md · PR #2–#21 |
| Agents de maintenance `gov-maintenance-agents` | 5 | Échoué | Aucune tâche récurrente de maintenance confiée à un agent n’apparaît dans l’échantillon. (dans les fichiers) Preuve : .github/workflows/ · PR #2–#21 |
| Préparation aux agents mesurée dans le temps `gov-readiness-tracked` | 5 | Partiel | La comparaison est documentée mais reste manuelle. (dans les fichiers) Preuve : maintainers/operations.md |
| Revue adaptée au risque `gov-risk-based-review` | 3 | Partiel | Le guide distingue les changements sensibles. L’application de cette règle reste partielle. (dans les fichiers) Preuve : CONTRIBUTING.md |
| Résultats du travail des agents `x-gov-agent-usage-measured` | 5 | Non vérifié | Les mentions d’outils ne permettent pas de mesurer les résultats du travail des agents. (dans les fichiers) Preuve : GitHub · PR #2–#21 |

### Tickets et découverte des tâches (67 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Modèles de tickets `tasks-issue-templates` | 3 | Réussi | Le formulaire de défaut demande les étapes et le comportement attendu. (dans les fichiers) Preuve : .github/ISSUE_TEMPLATE/ |
| Modèle de PR `tasks-pr-template` | 3 | Réussi | Le modèle demande les contrôles et leurs résultats. (dans les fichiers) Preuve : .github/pull_request_template.md |
| Tickets assignables à un agent `x-tasks-agent-dispatch` | 5 | Échoué | Aucun mécanisme ne confie un ticket à un agent. (dans les fichiers) Preuve : .github/ISSUE_TEMPLATE/ · .github/workflows/ |

### Retours de production

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Une nouvelle erreur ouvre un ticket `product-error-to-ticket` | 5 | Sans objet | Le skill hors ligne n’utilise aucun service de remontée automatique des erreurs. |

## Méthode

### Points

Un critère rapporte 2 points s’il est satisfait, 1 s’il l’est en partie et 0 sinon. Les critères sans objet sont exclus. Les critères non vérifiés valent zéro point.

### Niveaux

Pour atteindre un niveau, il faut obtenir au moins 80 % des points de ce niveau, satisfaire ses prérequis et avoir atteint tous les niveaux précédents.

### Prérequis

Chaque application doit satisfaire ses propres prérequis. Les prérequis communs s’appliquent au dépôt.

### Évaluation

Un agent de code a évalué le dépôt. Vérifiez les preuves citées avant d’agir. L’échelle proposée par Atlas AI SDLC (sdlc.edebost.com, CC BY 4.0) n’est pas une norme.

[Agent Readiness](https://github.com/deboste/agent-readiness) 0.18.0. [Atlas AI SDLC](https://sdlc.edebost.com/fr/fondations/) (CC BY 4.0)
