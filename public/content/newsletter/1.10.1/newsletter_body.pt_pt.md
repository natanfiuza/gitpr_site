# GitPR 1.10.1 — Novidades

## Novidades desta versão

- **Sub-issues nativas do GitHub e limpeza paginada de Project boards:** o `gitpr -is` passa a associar a issue criada como sub-issue de uma issue pai (`--parent N|#N|URL`, inclusive de outro repositório). A opção é **opt-in** (`GITPR_ISSUE_SUBISSUE` / `issue.sub_issue_enabled`, exposta na `IssueApp` pelo switch `Create as Sub-issue?` `#create_sub_issue` e `#parent_issue`). `remove_issue_from_projects()` pagina sobre `projectItems` e limpa quadros do GitHub Projects v2 (`--remove-from-projects`, até 2 passagens com intervalo de 2,5 s); forges sem suporte degradam com aviso.
- **Cobertura i18n completa protegida por AST (`v0.0.47`):** **1.896 chaves** nos seis dicionários (**0 em falta, 0 órfãs**), com `TestDisplayedTextUsesI18n` a garantir que todo o texto exibido passe por `__()`.
- **35 ADRs consolidados e paridade documental (`54` tópicos):** os ADRs foram unificados por ordem cronológica em `docs/adr/0001`–`0035`, `docs/sub-issues.*` foi adicionado nos 5 idiomas, `docs/ARCHITECTURE.*` foi reescrito de forma uniforme e `TestDocsRelativeLinks` valida as ligações relativas de topo.
- **Estado da release:** a `1.10.0` está publicada no PyPI (`81a015c`, PR #348), e a `1.10.1` está preparada localmente no `CHANGELOG.md` (`## [1.10.1] - 2026-12-26`).

## Como usar

Atualize o GitPR via pip (assim que a `1.10.1` receber tag e publicação, ou atualize para a `1.10.0` atual):

```bash
pip install --upgrade gitpr-cli
```

Crie uma issue associada a uma issue pai e remova-a dos quadros automáticos do GitHub Projects v2:

```bash
gitpr -is --parent 14387 --remove-from-projects
```

Associe a uma issue pai noutro repositório utilizando o URL completo do GitHub:

```bash
gitpr -is --parent https://github.com/owner/repo/issues/14387 --remove-from-projects
```

## Dicas úteis

- A organizar tarefas sob um épico no GitHub? `gitpr -is --parent 14387 --remove-from-projects` associa a nova issue como sub-issue nativa do GitHub (mesmo cross-repo através de URL completa) e remove-a dos quadros Kanban do GitHub Projects v2 — sem reverter a issue criada se algum passo der aviso.
