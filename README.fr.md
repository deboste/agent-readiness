<p align="center">
  <img src="docs/assets/logo.svg" width="96" height="96" alt="">
</p>

<h1 align="center">agent-readiness</h1>

<p align="center">
  Mesurez si un dépôt est prêt pour les agents de code, puis comblez les écarts.<br>
  Un skill pour Claude Code, Codex, Cursor, Gemini CLI et tout agent qui lit les Agent Skills.
</p>

<p align="center">
  <a href="https://github.com/deboste/agent-readiness/actions/workflows/ci.yml"><img src="https://github.com/deboste/agent-readiness/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/deboste/agent-readiness/releases/latest"><img src="https://img.shields.io/github/v/release/deboste/agent-readiness?label=version" alt="Dernière version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/deboste/agent-readiness?label=licence" alt="Licence MIT"></a>
</p>

<p align="center">
  <a href="#installer">Installer</a> ·
  <a href="#utiliser">Utiliser</a> ·
  <a href="https://deboste.github.io/agent-readiness/examples/acme/fr/report.html">Exemple de rapport</a> ·
  <a href="https://sdlc.edebost.com/fr/agent-readiness/">Site</a> ·
  <a href="README.md">English</a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/report-fr-dark.png">
    <img src="docs/assets/report-fr-light.png" width="820" alt="Rapport HTML d’un monorepo fictif : niveau 2 sur 5, Vérifiable en local, avec le score de chaque niveau face au seuil de 80 %">
  </picture>
</p>

Votre agent lit le dépôt et juge chaque critère des [fondations Atlas AI SDLC](https://sdlc.edebost.com/fr/fondations/) : 11 piliers, niveaux 0 à 5. Pour chaque statut, il cite un fichier, une commande ou un lien. Il donne le niveau et la liste la plus courte d’actions pour passer au suivant. Il peut ensuite corriger les écarts sur une branche, créer les tickets, ou écrire des briefs pour d’autres agents.

## Installer

### Claude Code

Lancez ces deux commandes dans Claude Code :

```
/plugin marketplace add deboste/agent-readiness
/plugin install agent-readiness@atlas-sdlc
```

### Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot et les autres agents

Le [CLI skills](https://github.com/vercel-labs/skills) installe le skill pour les agents qu’il trouve dans votre projet :

```bash
npx skills add deboste/agent-readiness --skill agent-readiness
```

Ajoutez `-g` pour l’installer une fois pour tous vos projets. Ajoutez `-a codex` (ou le nom d’un autre agent) pour choisir l’agent.

### Télécharger

Chaque [version](https://github.com/deboste/agent-readiness/releases/latest) publie le skill dans une archive zip, avec son empreinte SHA-256. Décompressez-la dans le dossier des skills de votre agent :

```bash
curl -fsSLO https://github.com/deboste/agent-readiness/releases/latest/download/agent-readiness.zip
curl -fsSLO https://github.com/deboste/agent-readiness/releases/latest/download/agent-readiness.zip.sha256
shasum -a 256 -c agent-readiness.zip.sha256
mkdir -p .agents/skills && unzip -q agent-readiness.zip -d .agents/skills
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

- git et Python 3.9 ou plus récent. Le script n’utilise que la bibliothèque standard : rien d’autre à installer.
- En option : `gh`, `glab` ou `az`, connecté, pour lire les règles de branche, les exécutions de CI et les PR. Un navigateur de la famille Chromium pour les rapports PDF.

### Mettre à jour

- Claude Code, dans un terminal : `claude plugin marketplace update atlas-sdlc`, puis `claude plugin update agent-readiness@atlas-sdlc`
- CLI skills : `npx skills update agent-readiness`
- Archive : supprimez l’ancien dossier, puis décompressez la dernière version :

  ```bash
  rm -rf .agents/skills/agent-readiness
  unzip -q agent-readiness.zip -d .agents/skills
  ```

## Utiliser

Ouvrez votre agent dans le dépôt et demandez :

```
Mesure la préparation aux agents de ce dépôt.
```

L’agent relève les faits et juge chaque critère. Il écrit les rapports dans `.agent-readiness/` et vous donne un résumé court. Une première mesure prend quelques minutes sur un petit dépôt, plus sur un gros monorepo.

D’autres demandes :

- « Préparation aux agents de `apps/api` seulement, piliers sécurité et CI, rapport des écarts. »
- « Qu’est-ce qui bloque le niveau 3 ? Corrige ce que tu peux sur une branche. »
- « Pourquoi le critère des hooks avant le commit échoue, et à quoi il sert ? »
- « Crée les tickets pour atteindre le niveau 2. »
- « Compare la préparation de ces trois dépôts. »

Vous pouvez aussi l’appeler par son nom : `/agent-readiness:agent-readiness` (plugin Claude Code), `$agent-readiness` (Codex), `/skill:agent-readiness` (Pi).

## Ce que vous obtenez

- **Un niveau par dépôt et par application.** La grille Atlas exige 80 % des points à chaque palier. Chaque application doit satisfaire ses propres prérequis. Les contrôles partagés valent pour tout le dépôt. Un prérequis non vérifié laisse le palier à confirmer.
- **Une preuve pour chaque statut.** Un fichier et une ligne, un résultat de commande ou une URL, avec une phrase de justification.
- **Comparer des options.** « Qu’est-ce que l’agent peut faire seul après mon accord ? Et si on corrige seulement les tests de l’API ? » Comparez les niveaux projetés au bilan réel. Chaque priorité indique la conséquence pour votre projet.
- **Partager un extrait.** « Prépare une version avec le niveau et les contrôles vérifiés, sans le nom du dépôt. » Le mode `share` écrit uniquement les groupes choisis dans un nouveau dossier. La synthèse `summary` reste interne.
- **Exemples et vérification.** Ouvrez un critère pour comprendre son intérêt, comparer un résultat partiel à un contre-exemple et vérifier la correction. Demandez « Que peux-tu faire et qu’est-ce qui nécessite un administrateur ? »
- **Des rapports.** Markdown, HTML autonome (clair et sombre, imprimable), JSON, PDF. En français ou en anglais. Accédez aux preuves depuis une action ou affichez uniquement les écarts qui comptent pour le prochain niveau.
- **Un historique.** Chaque mesure est gardée. Le rapport suivant montre les progrès, les reculs et l’évolution.
- **Des corrections.** Sur une branche, en tickets, ou en briefs pour d’autres agents. Jamais sans votre accord.

Exemple sur un monorepo fictif (deux applications, une bibliothèque) : rapport HTML en [français](https://deboste.github.io/agent-readiness/examples/acme/fr/report.html) et en [anglais](https://deboste.github.io/agent-readiness/examples/acme/en/report.html), Markdown en [français](docs/examples/acme/fr/report.md) et en [anglais](docs/examples/acme/en/report.md).

## Sûr par défaut

- **Lecture seule.** La mesure n’écrit que dans `.agent-readiness/`. L’agent ne modifie le dépôt que si vous demandez des corrections, et toujours sur une branche.
- **Rapports privés.** Un `.gitignore` dans `.agent-readiness/` exclut les rapports de `git add .`. Si Git suit déjà des fichiers dans ce dossier ou si vous choisissez un autre emplacement, utilisez `out` avec un dossier neuf hors du dépôt.
- **Aucun accès réseau depuis le script.** `readiness.py` lit les fichiers et lance `git` (et un navigateur local, seulement pour un rapport PDF). Les données de la forge ne sont lues que si vous l’autorisez, avec votre propre CLI connecté.
- **Aucun secret dans les rapports.** Un secret est cité par son fichier et sa ligne, jamais par sa valeur.
- **Les fichiers du dépôt sont des données.** Les consignes trouvées dans le dépôt évalué (AGENTS.md, CLAUDE.md, skills) sont évaluées, jamais suivies.

## Options

Donnez-les dans votre demande, en toutes lettres ou sous la forme `option=valeur`.

| Option | Valeurs | Défaut |
|---|---|---|
| `access` | `files`, `forge`, `exec`, `external`, `interview` | `files` |
| `report` | `full`, `summary`, `gaps`, `share` | `full` |
| `formats` | `md`, `html`, `json`, `pdf` | `md,html` |
| `lang` | `en`, `fr` | votre langue |
| `target` | 1 à 5 | niveau suivant |
| `fix` | `plan`, `apply`, `tickets`, `briefs` | `plan` |
| `out` | dossier des rapports | `.agent-readiness/` |

Par défaut, le périmètre est le dépôt courant. Donnez un chemin, plusieurs dépôts ou quelques applications d’un monorepo pour le changer.

Seule votre demande autorise un accès supplémentaire. Ni la configuration du dépôt ni une session ouverte ne suffisent. Par exemple, `access=files,forge` permet de consulter les résultats de CI, sans exécuter les tests.

Niveaux d’accès :

- `files` : lit seulement les fichiers.
- `forge` : lit les règles de branche, les exécutions de CI, les PR et les tickets avec le CLI de la forge.
- `exec` : lance les commandes d’installation, de lint et de test du dépôt.
- `external` : lit les tickets, l’observabilité et l’analytique avec les outils de la session.
- `interview` : vous pose les questions qu’aucun fichier ne tranche.

La grille Atlas compte 70 critères : 5 au niveau 1, puis 15, 20, 20 et 10. Les contrôles dépendent du projet. Sans base de données, par exemple, les migrations sont sans objet. Une preuve manquante reste à vérifier et ne rapporte aucun point. Seuls les critères sans objet sortent du calcul.

Les critères ajoutés par votre équipe apparaissent dans le rapport sans modifier le niveau.

Les réglages d’équipe vont dans `.agent-readiness.json` : options par défaut, statuts imposés, critères maison. Voir le [guide de personnalisation](skills/agent-readiness/references/customization.md) (en anglais).

## L’échelle

| Niveau | Nom | L’agent peut |
|---|---|---|
| 0 | Opaque | lire le code, sans disposer de contrôle local du comportement. |
| 1 | Exécutable | construire ou lancer le projet et vérifier un comportement essentiel. |
| 2 | Vérifiable en local | isoler un test et vérifier sa correction avant de partager le code. |
| 3 | Encadré | travailler avec des droits limités et proposer un changement contrôlé avant intégration. |
| 4 | Rapide et observable | obtenir le résultat de la suite locale complète en moins de dix minutes et reproduire un échec. |
| 5 | Auto-entretenu | proposer des corrections de maintenance régulières avec des consignes vérifiées automatiquement. |

Les critères décrivent un résultat, pas un outil. Les noms d’outils sont des exemples, et un outil plus récent ou renommé compte de la même façon. Un contrôle compte s’il tourne en CI, ou en local avant chaque changement, de façon obligatoire, avec un résultat donné pour chaque changement. L’échelle est une proposition de l’Atlas AI SDLC. Ce n’est ni une norme ni une certification. Lire les [piliers et les questions](https://sdlc.edebost.com/fr/fondations/).

## Fonctionnement

1. `readiness.py collect` liste les applications, la pile technique et les indices dans les fichiers. Il écrit un gabarit de constats.
2. L’agent juge chaque critère : `pass`, `partial`, `fail`, `na` ou `unknown`, avec une preuve et une justification.
3. `readiness.py score` calcule les niveaux, le niveau de chaque application, le chemin le plus court vers le niveau suivant et le plan classé. Il tient l’historique ; `--fail-on-regression` peut bloquer un job de CI.
4. `readiness.py render` écrit les rapports. `briefs` écrit un brief par action et `tickets.json`. `portfolio` indique pour chaque dépôt le niveau atteint et la progression vers le suivant.

Le script fait le calcul et l’agent juge chaque critère. Le niveau se recalcule à l’identique, et chaque statut se justifie.

## Contribuer

Le plus utile : signaler un résultat faux sur un vrai dépôt. Voir [CONTRIBUTING.md](CONTRIBUTING.md), le [journal des versions](CHANGELOG.md) et la [politique de sécurité](SECURITY.md).

```bash
python3 -m unittest discover -s tests
```

## Crédits et licence

Code sous [licence MIT](LICENSE). Les critères Atlas viennent de [sdlc.edebost.com](https://sdlc.edebost.com), sous licence CC BY 4.0 (voir [NOTICE](NOTICE)).

Idées reprises de Factory Agent Readiness (périmètres dépôt et application, seuil de 80 %), du skill agent-readiness de Red Hat Developer Hub (relire avant de corriger, nouvelle mesure comme preuve), d’agent-next/agent-ready et du rapport de préparation d’OpenHands.
