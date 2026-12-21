# GitPR 1.10.0 — Nouveautés

## Nouveautés de cette version

- **Les issues peuvent être transférées entre dépôts :** le contrat SCM a gagné `TransferTargetRepo`, `closing_line_for_url()`, `list_transferable_repos()` et `transfer_issue()` — prenant en charge GitHub via GraphQL `transferIssue` (même owner/org) et GitLab via REST `POST /projects/:id/issues/:iid/move` (Bitbucket et Azure DevOps lèvent `ScmNotSupportedError`). La fonctionnalité est **opt-in** (`GITPR_ISSUE_TRANSFER`, défaut `false` ; surcharge projet `issue.transfer_enabled`), affiche `TransferIssueScreen` après F3 et `src/issue_autoclose/` gère désormais les issues transférées (`origin_repo`, ligne de clôture avec URL complète).
- **Issues rétroactives depuis des PR existantes (`gitpr -is --pr [N]`) :** le **4ᵉ moteur de contexte** de l'issue engine construit le contexte à partir de n'importe quelle PR existante (`build_pr_issue_context` avec Map-Reduce) et introduit `PrPickerApp`, listant les 30 PR les plus récentes avec des filtres par numéro, titre, branche et état. L'issue générée n'entre pas dans `.gitpr/conf/issue.yml` (`record_in_registry=False`) et affiche le lien `📖 Learn more:` vers `docs/issue-by-pr.*`.
- **Migration des badges de shields.io vers BadgeForge :** `src/branding/badge_builder.py` génère désormais `https://devtools.natanfiuza.dev.br/api/badges/static/GitPR/...svg?logo=gitpr`, ajoutant le style `plastic` aux côtés de `flat`, `flat-square` et `for-the-badge`, avec un nouvel `_escape` (`_`→`__`, espace→`_`, `/`→`%252F`). `has_badge()` reconnaît toujours les marqueurs hérités de shields.io pour éviter les doublons, tout en restant 100 % local.
- **État de la release 1.10.0 :** préparée dans `CHANGELOG.md` (`## [1.10.0] - 2026-12-20`), avec le bump de version depuis `1.9.0` sur PyPI et la synchronisation i18n (`37` nouvelles clés) en attente de finalisation.

## Comment utiliser

Mettez à jour GitPR via pip (une fois la `1.10.0` publiée, ou consultez la version actuelle `1.9.0`) :

```bash
pip install --upgrade gitpr-cli
```

Générez une issue rétroactive depuis une PR existante (sélecteur interactif ou numéro spécifique) :

```bash
gitpr -is --pr
gitpr -is --pr 42
```

Activez le transfert d'issue après création dans `~/.gitpr/.env` ou `.gitpr/conf/gitpr.config.yml` :

```bash
GITPR_ISSUE_TRANSFER=true gitpr -is
```

Générez ou prévisualisez un badge de qualité BadgeForge avec le nouveau style `plastic` :

```bash
gitpr badge --style plastic
```

## Conseils utiles

- Dans le chat interactif, F5 extrait les blocs de code vers un fichier de patch et F6 exporte toute la session en Markdown ; F7/F8 déplacent le focus entre les messages de l'IA pour que Ctrl+Shift+S applique le patch de n'importe quelle réponse antérieure, pas seulement la dernière. La mémoire est par branche : changer de branche fait table rase, y revenir restaure la session.
