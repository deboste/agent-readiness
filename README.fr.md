# agent-readiness

Un skill pour agents de code. Il mesure si un dépôt est prêt pour les agents, puis aide à combler les écarts.

- **Référentiel** : les [fondations Atlas AI SDLC](https://sdlc.edebost.com/fr/fondations/). 11 piliers, 6 niveaux (0 à 5), 69 critères. Un niveau est atteint à 80 % de ses points, si tous les niveaux inférieurs le sont.
- **Extensions** : 25 critères en plus (harnais d'agent, monorepo, durcissement de la CI…). Évalués et affichés à part par défaut. Comptés avec `profile=extended`.
- **Périmètre** : une app, un monorepo avec plusieurs apps (un niveau par app), ou plusieurs dépôts (portefeuille).
- **Toute stack, tout outil** : les critères décrivent un résultat, pas un outil. Les noms d'outils sont des exemples, et un outil plus récent ou renommé compte pareil. L'agent lit le dépôt et juge. Un script (bibliothèque standard Python, aucun accès réseau) relève des indices et fait le calcul.
- **Preuves** : chaque statut cite un fichier et une ligne, un résultat de commande ou une URL.
- **Rapports** : Markdown, HTML autonome, JSON, PDF. Complet, synthèse ou écarts. Français ou anglais.
- **Explications** : pourquoi chaque critère compte pour un agent, pourquoi il a son statut, ce qui bloque le niveau suivant. Le demander à l'agent, ou lancer `readiness.py explain`.
- **Remédiation** : plan priorisé, corrections sur une branche, tickets, ou briefs pour d'autres agents.

## Installer

Claude Code (plugin) :

```
/plugin marketplace add deboste/agent-readiness
/plugin install agent-readiness@atlas-sdlc
```

Codex, OpenCode, Cursor, Gemini CLI, Claude Code et les autres agents qui lisent les Agent Skills :

```bash
npx skills add deboste/agent-readiness --skill agent-readiness
```

Pi :

```bash
pi install git:github.com/deboste/agent-readiness
```

À la main : copier `skills/agent-readiness/` dans `.agents/skills/` du dépôt (ou `~/.agents/skills/`). Claude Code lit `.claude/skills/`.

Prérequis : git et Python 3 (testé sur 3.12 et plus). En option : `gh`, `glab` ou `az` pour les données de la forge ; un navigateur de la famille Chromium pour le PDF.

## Utiliser

Demander à l'agent :

- « Mesure la préparation aux agents de ce dépôt. »
- « Agent readiness de `apps/api` seulement, piliers sécurité et CI, rapport des écarts. »
- « Qu'est-ce qui bloque le niveau 3 ? Corrige ce que tu peux sur une branche. »
- « Pourquoi le critère des hooks avant le commit échoue, et à quoi il sert ? »
- « Crée les tickets pour atteindre le niveau 2. »

Ou l'appeler par son nom : `/agent-readiness:agent-readiness` (plugin Claude Code), `$agent-readiness` (Codex), `/skill:agent-readiness` (Pi).

## Options

| Option | Valeurs | Défaut |
|---|---|---|
| `profile` | `atlas`, `extended` | `atlas` |
| `pillars` | `env,loop,tests,quality,sec,ci,ctx,obs,gov,tasks,product` | tous |
| `access` | `files`, `forge`, `exec`, `external`, `interview` | `files`, plus `forge` si son CLI est connecté |
| `report` | `full`, `summary`, `gaps` | `full` |
| `formats` | `md`, `html`, `json`, `pdf` | `md,html` |
| `lang` | `en`, `fr` | la langue de l'utilisateur |
| `target` | 1 à 5 | niveau suivant |
| `unknown` | `exclude`, `fail` | `exclude` |
| `fix` | `plan`, `apply`, `tickets`, `briefs` | `plan` |

Niveaux d'accès :

- `files` : lecture seule des fichiers.
- `forge` : lit les règles de branche, les exécutions de CI, les PR et les tickets avec le CLI de la forge.
- `exec` : lance les commandes d'installation, de lint et de test du dépôt.
- `external` : lit les tickets, l'observabilité et l'analytique avec les outils de la session.
- `interview` : pose à l'utilisateur les questions qu'aucun fichier ne tranche.

Les réglages d'équipe vont dans `.agent-readiness.json` : critères désactivés, statuts forcés, critères maison. Voir [customization](skills/agent-readiness/references/customization.md).

## Fonctionnement

1. `readiness.py collect` liste les apps, la stack et les indices de fichiers. Il écrit un gabarit de constats.
2. L'agent juge chaque critère : `pass`, `partial`, `fail`, `na`, `unknown`, avec une preuve et une phrase de justification.
3. `readiness.py score` calcule les niveaux, le niveau par app, le chemin le plus court vers le niveau suivant et le plan classé.
4. `readiness.py score` tient aussi un historique (`history.jsonl`) : le rapport suivant montre les progrès, les reculs et l'évolution, et `--fail-on-regression` peut bloquer un job de CI.
5. `readiness.py render` écrit les rapports. `briefs` écrit un brief par action et `tickets.json`. `portfolio` résume plusieurs dépôts.

Les fichiers sont écrits dans `.agent-readiness/` du dépôt évalué.

Exemple sur un monorepo fictif (deux apps, une bibliothèque) : [report.md](examples/acme/report.md), [report.html](examples/acme/report.html).

## L'échelle

| Niveau | Nom | Sens |
|---|---|---|
| 0 | Opaque | L'agent lit le code sans pouvoir le lancer ni le vérifier. |
| 1 | Exécutable | L'agent construit le projet et lance les tests. |
| 2 | Vérifiable en local | L'agent vérifie et corrige seul son travail, en local. |
| 3 | Encadré | L'agent livre des PR fusionnables sous garde-fous. |
| 4 | Rapide et observable | L'agent vérifie le comportement à l'exécution, sur plusieurs tâches en parallèle. |
| 5 | Auto-entretenu | Des agents corrigent la dérive en continu et suivent leurs changements jusqu'en production. |

Un contrôle compte qu'il tourne en CI ou dans une gate locale : une commande documentée et déterministe, obligatoire pour chaque changement. Chaque changement en donne le résultat : dans la PR, ou dans le commit pour une équipe qui travaille directement sur le tronc. Au moins 16 des 20 derniers changements doivent le donner. Le skill juge ce que la gate exécute, pas l'endroit où elle tourne. Le contrôle indépendant (checks requis sur la branche principale) est mesuré au niveau 3.

L'échelle est une proposition. Ce n'est ni une norme ni une certification.

## Licence

Code sous licence MIT. Les 69 critères Atlas viennent de [sdlc.edebost.com](https://sdlc.edebost.com) (CC BY 4.0).
