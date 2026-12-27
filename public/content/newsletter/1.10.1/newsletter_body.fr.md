# GitPR 1.10.1 — Nouveautés

## Nouveautés de cette version

- **Sous-issues GitHub natives et nettoyage paginé des Project boards :** `gitpr -is` associe désormais l'issue créée comme sous-issue d'une issue parente (`--parent N|#N|URL`, y compris dans un autre dépôt). L'option est **opt-in** (`GITPR_ISSUE_SUBISSUE` / `issue.sub_issue_enabled`, exposée dans `IssueApp` via le switch `Create as Sub-issue?` `#create_sub_issue` et `#parent_issue`). `remove_issue_from_projects()` pagine sur `projectItems` et nettoie les tableaux GitHub Projects v2 (`--remove-from-projects`, jusqu'à 2 passes avec un délai de 2,5 s) ; les forges sans support se dégradent avec un avertissement.
- **Couverture i18n complète protégée par AST (`v0.0.47`) :** **1 896 clés** dans les six dictionnaires (**0 manquante, 0 orpheline**), avec `TestDisplayedTextUsesI18n` garantissant que tout texte affiché passe par `__()`.
- **35 ADRs consolidés et parité documentaire (`54` sujets) :** les ADRs ont été unifiés par ordre chronologique sous `docs/adr/0001`–`0035`, `docs/sub-issues.*` a été ajouté dans les 5 langues, `docs/ARCHITECTURE.*` a été réécrit uniformément et `TestDocsRelativeLinks` valide les liens relatifs de premier niveau.
- **État de la release :** la `1.10.0` est publiée sur PyPI (`81a015c`, PR #348), et la `1.10.1` est préparée en local dans `CHANGELOG.md` (`## [1.10.1] - 2026-12-26`).

## Comment utiliser

Mettez à jour GitPR via pip (dès que la `1.10.1` sera taguée et publiée, ou passez à la version `1.10.0` actuelle) :

```bash
pip install --upgrade gitpr-cli
```

Créez une issue rattachée à une issue parente et retirez-la des tableaux automatiques GitHub Projects v2 :

```bash
gitpr -is --parent 14387 --remove-from-projects
```

Rattachez à une issue parente d'un autre dépôt via son URL GitHub complète :

```bash
gitpr -is --parent https://github.com/owner/repo/issues/14387 --remove-from-projects
```

## Astuces utiles

- Vous organisez vos tâches sous un epic GitHub ? `gitpr -is --parent 14387 --remove-from-projects` rattache la nouvelle issue comme sous-issue native GitHub (même cross-repo via une URL complète) et la retire des tableaux Kanban GitHub Projects v2 — sans annuler l'issue créée en cas d'avertissement.
