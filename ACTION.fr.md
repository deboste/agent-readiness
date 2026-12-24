# Comparer deux audits Atlas Agent Readiness dans GitHub Actions

[English](ACTION.md) · [Installer le skill](README.fr.md#installer)

Lancez le skill sur deux révisions du même dépôt. Conservez les fichiers
`work/findings.json` remplis dans un espace privé. Dans une tâche de confiance,
récupérez-les dans le répertoire de travail sous les noms `audit/current.json` et
`audit/previous.json`. Cette étape calcule les résultats hors ligne sous Linux
avec Python 3.9 ou plus récent et la grille Atlas par défaut. Elle ne lance aucun
agent et ne parcourt pas le dépôt.

```yaml
# Dans jobs.<job>.steps, après récupération des deux fichiers privés
- uses: deboste/agent-readiness@v0.20.0
  id: readiness
  with:
    findings: audit/current.json
    baseline: audit/previous.json
    lang: fr
- name: Vérifier la présence du badge
  env:
    BADGE: ${{ steps.readiness.outputs.badge }}
  run: test -s "$BADGE"
```

Omettez `baseline` pour un seul audit. Utilisez des fichiers findings@4 pour le
même dépôt, les mêmes applications, le même profil, les mêmes accès et la même
couverture des preuves. Indiquez des chemins relatifs sans lien symbolique.
La limite est de 32 Mio par fichier. L’action ne lit ni critères personnalisés ni
configuration du projet.

L’étape échoue si les preuves sont invalides, si les audits sont incompatibles
ou si un critère comptabilisé régresse, même à niveau constant. Le résumé affiche
le niveau. Les sorties sont `level` (0 à 5 ou unknown), `regressed` (true, false ou
unchecked) et `badge` (chemin du SVG local qui affiche le niveau seul). Relisez
le badge avant publication. L’action ne transfère aucun fichier. Limitez les
permissions à la lecture. Gardez les audits privés hors des tâches issues de forks.
Ne fondez pas une autorisation de publication sur les déclarations de l’auteur d’une PR.

[Voir le test dans la CI avec des données fictives](.github/workflows/ci.yml)
