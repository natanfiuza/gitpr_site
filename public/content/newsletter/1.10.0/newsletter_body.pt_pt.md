# GitPR 1.10.0 — Novidades

## Novidades desta versão

- **Issues podem ser transferidas entre repositórios:** o contrato SCM ganhou `TransferTargetRepo`, `closing_line_for_url()`, `list_transferable_repos()` e `transfer_issue()` — suportando GitHub via GraphQL `transferIssue` (mesmo owner/org) e GitLab via REST `POST /projects/:id/issues/:iid/move` (Bitbucket e Azure DevOps levantam `ScmNotSupportedError`). A funcionalidade é **opt-in** (`GITPR_ISSUE_TRANSFER`, predefinição `false`; substituição do projeto `issue.transfer_enabled`), apresenta `TransferIssueScreen` após o F3 e o `src/issue_autoclose/` passa a compreender issues transferidas (`origin_repo`, linha de fecho com URL completo).
- **Issues retrógradas a partir de PRs existentes (`gitpr -is --pr [N]`):** o **4.º motor de contexto** do issue engine constrói o contexto a partir de qualquer PR existente (`build_pr_issue_context` com Map-Reduce) e introduz o `PrPickerApp`, listando os 30 PRs mais recentes com filtros por número, título, branch e estado. A issue gerada não entra em `.gitpr/conf/issue.yml` (`record_in_registry=False`) e imprime a ligação `📖 Learn more:` para `docs/issue-by-pr.*`.
- **Badges migrados de shields.io para BadgeForge:** `src/branding/badge_builder.py` gera agora `https://devtools.natanfiuza.dev.br/api/badges/static/GitPR/...svg?logo=gitpr`, adicionando o estilo `plastic` ao lado de `flat`, `flat-square` e `for-the-badge`, com um novo `_escape` (`_`→`__`, espaço→`_`, `/`→`%252F`). `has_badge()` continua a reconhecer marcadores legados do shields.io para evitar duplicados, mantendo-se 100% local.
- **Estado da release 1.10.0:** preparada no `CHANGELOG.md` (`## [1.10.0] - 2026-12-20`), com o bump de versão a partir da `1.9.0` no PyPI e a sincronização de i18n (`37` novas chaves) previstos na finalização.

## Como utilizar

Atualize o GitPR via pip (após a publicação da `1.10.0`, ou consulte a versão atual `1.9.0`):

```bash
pip install --upgrade gitpr-cli
```

Gere uma issue retrógrada a partir de um PR existente (seletor interativo ou número específico):

```bash
gitpr -is --pr
gitpr -is --pr 42
```

Ative a transferência de issue após a criação em `~/.gitpr/.env` ou `.gitpr/conf/gitpr.config.yml`:

```bash
GITPR_ISSUE_TRANSFER=true gitpr -is
```

Gere ou pré-visualize um badge de qualidade BadgeForge com o novo estilo `plastic`:

```bash
gitpr badge --style plastic
```

## Dicas úteis

- No chat interativo, F5 extrai blocos de código para um ficheiro de patch e F6 exporta a sessão inteira para Markdown; F7/F8 movem o foco entre mensagens da IA para o Ctrl+Shift+S aplicar o patch de qualquer resposta antiga, não apenas da última. A memória é por branch: mudar de branch limpa o contexto, voltar restaura a sessão.
