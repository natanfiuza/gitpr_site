# GitPR 1.10.0 — Novedades

## Novedades de esta versión

- **Las issues ahora pueden transferirse entre repositorios:** el contrato SCM incorporó `TransferTargetRepo`, `closing_line_for_url()`, `list_transferable_repos()` y `transfer_issue()` — con soporte para GitHub vía GraphQL `transferIssue` (mismo owner/org) y GitLab vía REST `POST /projects/:id/issues/:iid/move` (Bitbucket y Azure DevOps lanzan `ScmNotSupportedError`). La función es **opt-in** (`GITPR_ISSUE_TRANSFER`, por defecto `false`; override de proyecto `issue.transfer_enabled`), muestra `TransferIssueScreen` tras F3 y `src/issue_autoclose/` ahora soporta issues transferidas (`origin_repo`, línea de cierre con URL completa).
- **Issues retroactivas a partir de PRs existentes (`gitpr -is --pr [N]`):** el **4.º motor de contexto** del motor de issues construye el contexto desde cualquier PR existente (`build_pr_issue_context` con Map-Reduce) e introduce `PrPickerApp`, que lista las 30 PRs más recientes con filtros por número, título, rama y estado. La issue generada no entra en `.gitpr/conf/issue.yml` (`record_in_registry=False`) e imprime el enlace `📖 Learn more:` hacia `docs/issue-by-pr.*`.
- **Badges migrados de shields.io a BadgeForge:** `src/branding/badge_builder.py` ahora genera `https://devtools.natanfiuza.dev.br/api/badges/static/GitPR/...svg?logo=gitpr`, sumando el estilo `plastic` junto a `flat`, `flat-square` y `for-the-badge`, con un nuevo `_escape` (`_`→`__`, espacio→`_`, `/`→`%252F`). `has_badge()` sigue reconociendo marcadores legacy de shields.io para evitar duplicados, manteniéndose 100% local.
- **Estado de la release 1.10.0:** preparada en `CHANGELOG.md` (`## [1.10.0] - 2026-12-20`), con el bump de versión desde `1.9.0` en PyPI y la sincronización de i18n (`37` nuevas claves) pendientes de cierre.

## Cómo usar

Actualiza GitPR vía pip (una vez publicada la `1.10.0`, o consulta la versión actual `1.9.0`):

```bash
pip install --upgrade gitpr-cli
```

Genera una issue retroactiva desde una PR existente (selector interactivo o número específico):

```bash
gitpr -is --pr
gitpr -is --pr 42
```

Activa la transferencia de issues tras la creación en `~/.gitpr/.env` o `.gitpr/conf/gitpr.config.yml`:

```bash
GITPR_ISSUE_TRANSFER=true gitpr -is
```

Genera o previsualiza un badge de calidad BadgeForge con el nuevo estilo `plastic`:

```bash
gitpr badge --style plastic
```

## Consejos útiles

- En el chat interactivo, F5 extrae bloques de código a un archivo de patch y F6 exporta toda la sesión a Markdown; F7/F8 mueven el foco entre mensajes de la IA para que Ctrl+Shift+S aplique el patch de cualquier respuesta anterior, no solo de la última. La memoria es por rama: cambiar de rama limpia el contexto, volver restaura la sesión.
