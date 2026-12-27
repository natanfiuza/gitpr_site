# GitPR 1.10.1 — Novedades

## Novedades de esta versión

- **Sub-issues nativas de GitHub y limpieza paginada de Project boards:** `gitpr -is` ahora vincula la issue creada como sub-issue de una issue padre (`--parent N|#N|URL`, incluso de otro repositorio). La opción es **opt-in** (`GITPR_ISSUE_SUBISSUE` / `issue.sub_issue_enabled`, expuesta en `IssueApp` mediante el switch `Create as Sub-issue?` `#create_sub_issue` y `#parent_issue`). `remove_issue_from_projects()` pagina sobre `projectItems` y limpia tableros de GitHub Projects v2 (`--remove-from-projects`, hasta 2 pasadas con 2,5 s de espera); los forges sin soporte degradan con aviso.
- **Cobertura i18n completa protegida por AST (`v0.0.47`):** **1.896 claves** en los seis diccionarios (**0 faltantes, 0 huérfanas**), con `TestDisplayedTextUsesI18n` garantizando que todo literal mostrado pase por `__()`.
- **35 ADRs consolidados y paridad documental (`54` temas):** los ADRs se unificaron en orden cronológico en `docs/adr/0001`–`0035`, se añadió `docs/sub-issues.*` en los 5 idiomas, se reescribió `docs/ARCHITECTURE.*` de forma uniforme y `TestDocsRelativeLinks` valida los enlaces relativos principales.
- **Estado de la release:** la `1.10.0` está publicada en PyPI (`81a015c`, PR #348), y la `1.10.1` está preparada localmente en `CHANGELOG.md` (`## [1.10.1] - 2026-12-26`).

## Cómo usar

Actualiza GitPR vía pip (cuando `1.10.1` tenga tag y publicación, o actualiza a la `1.10.0` actual):

```bash
pip install --upgrade gitpr-cli
```

Crea una issue vinculada a una issue padre y quítala de los tableros automáticos de GitHub Projects v2:

```bash
gitpr -is --parent 14387 --remove-from-projects
```

Vincula a una issue padre en otro repositorio usando la URL completa de GitHub:

```bash
gitpr -is --parent https://github.com/owner/repo/issues/14387 --remove-from-projects
```

## Consejos útiles

- ¿Organizas trabajo bajo un epic en GitHub? `gitpr -is --parent 14387 --remove-from-projects` vincula la nueva issue como sub-issue nativa de GitHub (incluso cross-repo mediante URL completa) y la quita de los tableros Kanban de GitHub Projects v2 — sin revertir la issue creada si algún paso lanza aviso.
