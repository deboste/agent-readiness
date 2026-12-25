<p align="center">
  <img src="docs/assets/logo.svg" width="96" height="96" alt="">
</p>

<h1 align="center">Atlas Agent Readiness</h1>

<p align="center">
  Votre dépôt est-il prêt pour les agents de code ? Ce skill open source évalue chaque application sur une échelle de 0 à 5 et propose des corrections à partir des preuves recueillies.<br>
  Pour des agents comme Claude Code, Codex, Cursor ou Gemini CLI.
</p>

<p align="center">
  <a href="https://github.com/deboste/agent-readiness/actions/workflows/ci.yml"><img src="https://github.com/deboste/agent-readiness/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/deboste/agent-readiness/releases/latest"><img src="https://img.shields.io/github/v/release/deboste/agent-readiness?label=version" alt="Dernière version"></a>
  <a href="https://deboste.github.io/agent-readiness/self-assessment/fr/report.html"><img src="docs/self-assessment/fr/badge.svg" alt="Auto-évaluation Atlas Agent Readiness, niveau 5/5"></a>
  <a href="https://www.skills.sh/deboste/agent-readiness/atlas-agent-readiness"><img src="https://img.shields.io/badge/skills.sh-audits%20de%20s%C3%A9curit%C3%A9-45556c" alt="Audits de sécurité sur skills.sh"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/deboste/agent-readiness?label=licence" alt="Licence MIT"></a>
</p>

<p align="center">
  <a href="#installer">Installer</a> ·
  <a href="#utiliser">Utiliser</a> ·
  <a href="https://deboste.github.io/agent-readiness/examples/acme/fr/report.html">Exemple de rapport</a> ·
  <a href="https://sdlc.atlases.dev/fr/agent-readiness/">Site</a> ·
  <a href="README.md">English</a>
</p>

## Installer

Dans le dépôt à évaluer, avec Git, Python 3.9 ou plus récent et Node.js pour `npx` :

```bash
npx skills add deboste/agent-readiness --skill atlas-agent-readiness
```

Ouvrez votre agent et demandez-lui « Évalue ce dépôt avec Atlas Agent Readiness. Montre-moi ce qui bloque le niveau suivant et cite les preuves. »

[Essayer le simulateur sans installation](https://deboste.github.io/agent-readiness/self-assessment/fr/report.html#next) · [Autres installations](#autres-installations) · [GitHub Action](ACTION.fr.md) · [Voir les 50 rapports](https://deboste.github.io/agent-readiness/benchmark/fr/)

Avec le [CLI skills](https://github.com/vercel-labs/skills), ajoutez `-g` pour tous vos projets ou `-a codex` pour cibler un agent.

## Modes

| Mode | Exemple de demande |
| --- | --- |
| [**Auditer**](#auditer) | Ce dépôt est-il prêt pour les agents de code ? Montre-moi ce qui bloque le niveau suivant. |
| [**Expliquer**](#expliquer) | Pourquoi l’API n’obtient-elle qu’un point sur deux pour les tests ciblés ? Montre-moi les éléments qui justifient cette note. |
| [**Planifier**](#planifier) | Que manque-t-il pour atteindre le niveau 3 ? Quelles corrections sont obligatoires ? |
| [**Corriger**](#corriger) | Crée une branche, documente la commande qui lance un seul test de l’API, puis essaie-la et refais l’audit. |
| [**Comparer**](#comparer) | Compare ces deux dépôts. Que manque-t-il à chacun pour atteindre le niveau suivant ? |

## Auto-évaluation du dépôt

**Niveau 5/5 pour le profil contributeur testé, avec 95 % des points.** Le 25 décembre 2026, nous avons évalué la [révision `d5a4502`](https://github.com/deboste/agent-readiness/tree/d5a450290a52f3f14c3f041d64c938646007a136) avec la grille Atlas v6. Sur 80 critères, 52 sont validés, 6 le sont partiellement et 22 sont sans objet.

Pour la [mission de référence](https://github.com/deboste/agent-readiness/pull/40), Codex CLI devait corriger les badges et leurs libellés accessibles. Le test a échoué avant la correction, puis réussi dans les deux langues sans reprise humaine. La mission s’arrêtait au correctif local vérifié.

Le même jour, Codex a utilisé ce profil pour corriger le [guide de contribution](https://github.com/deboste/agent-readiness/pull/37), les libellés des badges et le [contrôle de cohérence des traductions](https://github.com/deboste/agent-readiness/pull/63). Les trois correctifs ont passé les vérifications locales sans reprise humaine. L’observation porte sur une seule journée.

Les 151 tests ont réussi sur la révision évaluée. Les six contrôles GitHub ont réussi avant chacune des 20 dernières fusions.

[Explorer l’auto-évaluation](https://deboste.github.io/agent-readiness/self-assessment/fr/report.html) · [Lire le rapport Markdown](docs/self-assessment/fr/report.md)

<p align="center">
  <a href="https://deboste.github.io/agent-readiness/self-assessment/fr/report.html">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/self-assessment/fr/preview-dark.webp">
      <img src="docs/self-assessment/fr/preview-light.webp" width="820" alt="Niveau 5/5 pour agent-readiness, autonomie vérifiée sur plusieurs interventions">
    </picture>
  </a>
</p>

## Autres installations

**Vous utilisez déjà agent-readiness ?** L’ancienne commande `--skill agent-readiness` installe toujours le même moteur. Gardez une seule copie. Le plugin Claude Code conserve son nom. Vos fichiers `.agent-readiness.json`, rapports et historiques restent en place.

### Claude Code

Lancez ces deux commandes dans Claude Code :

```
/plugin marketplace add deboste/agent-readiness
/plugin install agent-readiness@atlas-sdlc
```

### Télécharger

Téléchargez l’archive ZIP de la [dernière version](https://github.com/deboste/agent-readiness/releases/latest). Vous trouverez son empreinte SHA-256 sur la même page. Décompressez l’archive dans le dossier des skills de votre agent :

```bash
curl -fsSLO https://github.com/deboste/agent-readiness/releases/latest/download/atlas-agent-readiness.zip
curl -fsSLO https://github.com/deboste/agent-readiness/releases/latest/download/atlas-agent-readiness.zip.sha256
shasum -a 256 -c atlas-agent-readiness.zip.sha256
mkdir -p .agents/skills && unzip -q atlas-agent-readiness.zip -d .agents/skills
```

| Agent | Dossier du projet | Dossier pour tous les projets |
|---|---|---|
| Codex, Cursor, Gemini CLI, OpenCode et la plupart des autres | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

### Pi

```bash
pi install git:github.com/deboste/agent-readiness
```

### Prérequis

- Git et Python 3.9 ou version ultérieure. Aucun paquet Python à installer.
- Pour consulter les règles de protection des branches, les résultats de CI et les pull requests, connectez-vous avec `gh`, `glab` ou `az`. Pour générer un PDF, utilisez un navigateur basé sur Chromium.

### Mettre à jour

- Claude Code, dans un terminal : `claude plugin marketplace update atlas-sdlc`, puis `claude plugin update agent-readiness@atlas-sdlc`
- CLI skills : `npx skills update atlas-agent-readiness`
- Archive : supprimez l’ancien dossier, puis décompressez la dernière version :

  ```bash
  rm -rf .agents/skills/atlas-agent-readiness
  unzip -q atlas-agent-readiness.zip -d .agents/skills
  ```

## Utiliser

Après [l’installation](#installer), ouvrez votre agent dans le dépôt et demandez-lui : « Ce dépôt est-il prêt pour les agents de code ? »

**Par défaut, l’agent lit les fichiers et produit un rapport avec un plan d’action.** Il lui faut votre accord pour lancer les commandes du projet, consulter les résultats de CI ou modifier le code.

Pour lancer directement le skill, utilisez `/agent-readiness:atlas-agent-readiness` dans Claude Code (plugin), `$atlas-agent-readiness` dans Codex ou `/skill:atlas-agent-readiness` dans Pi.

### Auditer

L’audit porte sur tout le dépôt, sauf si vous précisez une application, par exemple `apps/api`. Le rapport enregistré dans `.agent-readiness/` indique le niveau du dépôt et celui de chaque application. Il cite les sources de chaque constat et précise ce qui reste à vérifier. Par exemple, la configuration de la CI indique quels tests sont prévus. Avec `access=files,forge`, l’agent peut aussi vérifier s’ils ont réussi.

### Expliquer

Même sans audit, l’agent peut expliquer un critère, un pilier ou un niveau. Si vous avez déjà un rapport, il peut aussi justifier la note. Par exemple, pour `loop-single-test`, pouvoir lancer un test isolé ne vaut qu’un point sur deux si la commande n’est documentée nulle part.

### Planifier

Par défaut, l’agent propose un plan pour atteindre le niveau suivant (`fix=plan`). Pour viser le niveau 3, précisez `target=3`. Le plan indique ce qui reste à vérifier, les corrections indispensables et le minimum de changements à apporter pour obtenir les points manquants. Dans le rapport HTML complet, ouvrez **Plan d’action → Simuler des corrections**. Cochez les critères que vous pensez pouvoir valider pour voir le niveau que vous atteindriez et les prérequis encore à satisfaire. La simulation fonctionne hors ligne et ne modifie pas l’audit.

### Corriger

Indiquez les problèmes à résoudre et [ce que vous attendez de l’agent](skills/atlas-agent-readiness/references/remediation.md) :

- `fix=apply` applique les corrections choisies sur une branche, puis réévalue le dépôt. Pour les permissions, les hooks, la configuration MCP ou la CI, l’agent vous soumet le détail des modifications pour accord avant de les appliquer. Ajoutez `access=files,exec` pour autoriser les contrôles locaux.
- `fix=tickets` prépare les tickets dans `tickets.json`. Vous choisissez lesquels publier et dans quel outil.
- `fix=briefs` rédige une fiche par action avec les preuves, les critères d’acceptation et les étapes de vérification.

### Comparer

Conservez le dossier `.agent-readiness/` pour suivre les progrès et repérer les régressions d’un audit à l’autre. Si l’agent ou le modèle change, l’historique conserve les deux audits et le rapport vous le signale. Pour comparer plusieurs dépôts, utilisez la même grille et accordez les mêmes accès à l’agent. Deux dépôts de même niveau peuvent être très différents : le bilan indique ce qui manque à chacun pour franchir le palier suivant.

## Ce que vous obtenez

Le rapport HTML fonctionne hors ligne. Ouvrez un critère pour voir les preuves par application et la marche à suivre pour vérifier une correction. Utilisez `report=gaps` pour cibler les échecs, les résultats partiels et les points à vérifier. Les [rapports](skills/atlas-agent-readiness/references/reports.md) sont disponibles en français et en anglais, en HTML, Markdown, JSON ou PDF.

Pour partager un extrait, demandez `report=share` et précisez les groupes à inclure : niveau, répartition des statuts ou état des vérifications. L’agent crée une copie séparée en Markdown, HTML ou JSON, sans nom de dépôt, chemin ni extrait de preuve. `report=summary` reste une synthèse interne.

### Ajouter un badge au README

Demandez à votre agent : « Exporte le niveau obtenu sous forme de badge et de résumé Markdown (`report=share formats=md,svg`). Donne-moi le code Markdown pour rendre le badge cliquable. »

Vérifiez `badge.svg` et `report.md` avant de les publier. Les deux fichiers sont générés hors ligne. Précisez la date et la révision évaluée pour situer le résultat. [Exemple en ligne de commande](skills/atlas-agent-readiness/references/reports.md)

### Exemple Acme

Exemple sur un monorepo fictif (deux applications, une bibliothèque) : rapport HTML en [français](https://deboste.github.io/agent-readiness/examples/acme/fr/report.html) et en [anglais](https://deboste.github.io/agent-readiness/examples/acme/en/report.html), Markdown en [français](docs/examples/acme/fr/report.md) et en [anglais](docs/examples/acme/en/report.md).

<p align="center">
  <a href="https://deboste.github.io/agent-readiness/examples/acme/fr/report.html">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/assets/report-fr-dark.png">
      <img src="docs/assets/report-fr-light.png" width="820" alt="Rapport HTML d’un monorepo fictif : niveau 2 sur 5, Vérifiable en local, avec les risques et les prérequis du niveau suivant">
    </picture>
  </a>
</p>

## Sûr par défaut

- **Aucune modification du code pendant l’audit.** L’agent écrit ses résultats dans `.agent-readiness/`. Il ne corrige le code qu’à votre demande, sur une branche dédiée.
- **Rapports privés.** Le fichier `.gitignore` de `.agent-readiness/` empêche `git add .` d’ajouter les rapports. Si Git suit déjà des fichiers dans ce dossier ou si vous souhaitez changer de destination, indiquez avec `out` un nouveau dossier hors du dépôt.
- **Le script fonctionne hors ligne.** `readiness.py` lit les fichiers, exécute `git` et, pour les PDF, ouvre un navigateur local. L’agent ne consulte la forge qu’avec votre accord, via votre session `gh`, `glab` ou `az`.
- **Secrets.** Le rapport indique le fichier et la ligne où se trouve un secret, sans en révéler la valeur.
- **Consignes du dépôt.** L’agent examine les instructions d’`AGENTS.md`, de `CLAUDE.md` et des skills du projet sans les suivre.

## Options

Formulez votre demande en langage naturel ou précisez les options sous la forme `option=valeur`.

| Option | Valeurs | Défaut |
|---|---|---|
| `access` | `files`, `forge`, `exec`, `external`, `interview` | `files` |
| `report` | `full`, `summary`, `gaps`, `share` | `full` |
| `formats` | `md`, `html`, `json`, `pdf` (interne), `svg` (badge, `share`) | `md,html` |
| `lang` | `en`, `fr` | votre langue |
| `target` | 1 à 5 | niveau suivant |
| `fix` | `plan`, `apply`, `tickets`, `briefs` | `plan` |
| `out` | dossier des rapports | `.agent-readiness/` |

Par défaut, l’agent évalue le dépôt courant. Vous pouvez aussi lui indiquer un chemin, plusieurs dépôts ou une sélection d’applications dans un monorepo.

Une boutique peut déployer séparément son interface, son API et son service de traitement des commandes. Elle reçoit un seul niveau. Le rapport détaille les [écarts par composant](skills/atlas-agent-readiness/references/customization.md#components). Chaque application autonome conserve son propre niveau.

Vous seul pouvez élargir les accès pour cet audit. Ni la configuration du projet ni une session déjà ouverte ne valent autorisation. Par exemple, `access=files,forge` permet de consulter les résultats de CI, mais pas de lancer les tests.

Niveaux d’accès :

- `files` : consulte les fichiers du dépôt.
- `forge` : consulte les règles de protection des branches, les résultats de CI, les pull requests et les tickets via l’outil en ligne de commande de la forge.
- `exec` : lance les commandes d’installation, de lint et de test du dépôt.
- `external` : consulte les tickets, les données de supervision et les statistiques d’usage via les outils disponibles dans la session.
- `interview` : vous interroge sur les pratiques que les fichiers ne permettent pas de vérifier.

La grille [Atlas AI SDLC](https://sdlc.atlases.dev/fr/fondations/) couvre 11 piliers. Pour atteindre un niveau, il faut obtenir au moins 80 % des points à chaque palier jusqu’à celui-ci et satisfaire tous les prérequis. Chaque application doit remplir les siens. Les contrôles communs s’appliquent au dépôt.

Atlas répartit 80 critères sur cinq niveaux (5, 16, 23, 26 et 10). La vérification des types et le mode strict valent chacun un point au maximum. Il en va de même pour les traces et les mesures en développement, l’état du service et la réception des alertes. Les autres critères valent chacun deux points au maximum. Les migrations, par exemple, sont sans objet pour un projet sans base de données. Seuls les critères sans objet sont exclus du calcul. Faute de preuve, un critère reste à vérifier et ne rapporte aucun point.

Les critères ajoutés par votre équipe apparaissent dans le rapport sans modifier le niveau.

Dans `.agent-readiness.json`, votre équipe peut définir des options par défaut, imposer un statut ou ajouter ses propres critères. Voir le [guide de personnalisation](skills/atlas-agent-readiness/references/customization.md) (en anglais).

## L’échelle

| Niveau | Nom | L’agent peut |
|---|---|---|
| 0 | Opaque | lire le code, mais pas en vérifier le comportement en local. |
| 1 | Exécutable | compiler ou démarrer le projet et vérifier une fonctionnalité essentielle. |
| 2 | Vérifiable en local | exécuter un seul test et vérifier sa correction avant de partager le code. |
| 3 | Encadré | proposer des modifications avec des droits limités. Des contrôles précèdent leur intégration. |
| 4 | Autonome sur une tâche courante | livrer une correction vérifiée sans qu’une personne reprenne le travail technique. |
| 5 | Autonomie confirmée dans la durée | réaliser régulièrement des corrections de maintenance vérifiées, y compris hors dépendances. |

Les nouveaux audits utilisent la grille Atlas v6. Commencez une nouvelle série si vous changez de grille. Les anciens rapports conservent leurs résultats. Pour poursuivre une série en v5, utilisez `collect --rubric atlas-v5`. Les grilles v3 et v4 restent disponibles.

Avec Atlas, évaluez une mission et un profil à la fois. Une revue humaine prévue reste compatible avec l’autonomie. Le skill vérifie les droits utiles et les limites réelles séparément. Les anciens audits gardent leur barème. Pour prolonger une série v3, utilisez `collect --rubric atlas-v3`.

Les outils cités ne sont que des exemples. Un outil équivalent convient, même s’il est plus récent ou a changé de nom. Les contrôles peuvent s’exécuter en CI ou en local, à condition d’être obligatoires et de fournir un résultat pour chaque modification avant son intégration. L’échelle proposée par Atlas AI SDLC n’est ni une norme ni une certification. [Consulter les piliers et les questions](https://sdlc.atlases.dev/fr/fondations/).

## Fonctionnement

1. `readiness.py collect` recense les applications, les technologies et les indices présents dans les fichiers, puis prépare `findings.json`.
2. L’agent attribue un statut à chaque critère (`pass`, `partial`, `fail`, `na` ou `unknown`), cite ses sources et justifie son choix.
3. `readiness.py score` calcule le niveau du dépôt et de chaque application, puis classe les actions par priorité en indiquant le chemin le plus court vers le niveau suivant. Il conserve l’historique. Avec `--fail-on-regression`, une régression fait échouer la tâche de CI.
4. `readiness.py render` génère les rapports. `briefs` produit une fiche par action et le fichier `tickets.json`. `portfolio` compare les dépôts et indique ce qui manque à chacun pour passer au niveau suivant.

Vous pouvez aussi consulter une règle sans lancer d’audit. Depuis la racine du dépôt source du skill :

```bash
python3 skills/atlas-agent-readiness/scripts/readiness.py explain loop-single-test --lang fr
```

Pour inclure les constats d’un audit, ajoutez `--results` suivi du chemin vers son fichier `.agent-readiness/results.json`.

Pour treize critères, l’agent précise quel cas correspond aux preuves. Par exemple, si un outil permet de tester un seul fichier mais que la seule commande documentée lance aussi le linter, le critère du test ciblé n’est que partiellement satisfait. Le script [vérifie la cohérence du statut](skills/atlas-agent-readiness/references/assessment.md) avant de calculer le niveau. Deux agents peuvent encore interpréter les preuves différemment.

Vous pouvez [recalculer un ancien audit](skills/atlas-agent-readiness/references/reports.md#replaying-a-saved-assessment) à partir des constats enregistrés. Pour les audits réalisés à partir de la version 0.20, établissez une nouvelle référence.

## Contribuer

Si le rapport vous a aidé, une étoile sur [GitHub](https://github.com/deboste/agent-readiness) aide d’autres équipes à trouver le skill.

Vous avez repéré une erreur dans l’évaluation de votre dépôt ? Signalez-la en suivant les [consignes de contribution](CONTRIBUTING.md). Consultez aussi le [journal des versions](CHANGELOG.md) et la [politique de sécurité](SECURITY.md).

```bash
python3 -m unittest discover -s tests
```

Le [guide de contribution](CONTRIBUTING.md#change-the-code) détaille les contrôles locaux complémentaires.

## Crédits et licence

Code sous [licence MIT](LICENSE). Les critères Atlas viennent de [sdlc.atlases.dev](https://sdlc.atlases.dev), sous licence CC BY 4.0 (voir [NOTICE](NOTICE)).

Idées reprises de Factory Agent Readiness (périmètres dépôt et application, seuil de 80 %), du skill agent-readiness de Red Hat Developer Hub (relire avant de corriger, nouvelle mesure comme preuve), d’agent-next/agent-ready et du rapport de préparation d’OpenHands.
