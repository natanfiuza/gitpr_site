# Relatório de Tarefa: Atualização dos Relatórios de Status do Site (v0.0.28)

**Data:** 2026-12-26  
**Branch:** `develop_natan`  
**Skill executada:** `/update-relatorio`  
**Origem:** `C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr\docs\reports\relatorio_estado_v0.0.28.md`

---

## Resumo das Alterações

Os cinco arquivos de relatório de status do site em `public/content/` foram atualizados de **v0.0.27 (2026-12-20)** para **v0.0.28 (2026-12-26)**, preservando integralmente a estrutura, separadores, emojis, blocos de código, identificadores técnicos e traduções de cada idioma:

- `public/content/relatorio.pt_br.md` — atualizado diretamente a partir de `relatorio_estado_v0.0.28.md`.
- `public/content/relatorio.md` (en) — atualizado e traduzido para `v0.0.28 (2026-12-26)`.
- `public/content/relatorio.pt_pt.md` (pt-pt) — atualizado e adaptado para `v0.0.28 (2026-12-26)`.
- `public/content/relatorio.es.md` (es) — atualizado e traduzido para `v0.0.28 (2026-12-26)`.
- `public/content/relatorio.fr.md` (fr) — atualizado e traduzido para `v0.0.28 (2026-12-26)`.

---

## Principais Atualizações Refletidas (v0.0.28)

- **Releases:** `1.10.0` publicada no PyPI (`81a015c`, PR #348, tag `v1.10.0`, `[1.10.0] - 2026-12-24`); `1.10.1` preparada localmente (em staging, sem tag, `[1.10.1] - 2026-12-26`).
- **Sub-issues nativas no GitHub e limpeza de Project boards:** `--parent N|#N|URL`, `--remove-from-projects`, `GITPR_ISSUE_SUBISSUE` / `issue.sub_issue_enabled`, `resolve_issue_subissue_enabled()`, `IssueApp` (`#create_sub_issue` / `#parent_issue`), `GitHubProvider.add_sub_issue()` (GraphQL `addSubIssue` + fallback REST), `parse_issue_url()` e `remove_issue_from_projects()` (GraphQL paginado + `deleteProjectV2Item`), documentados em `docs/sub-issues.*` (5 idiomas).
- **Botão 📚 Documentation na `ConfigApp`:** `ConfigField.doc` e botões `#docopen_<key>` / `#docurl_<key>` via `get_doc_url()`.
- **i18n e SSOT:** dívida de 37 chaves faltantes + 1 órfã zerada; 6 dicionários com **1896 chaves** (`__lang_version__ = v0.0.47`), guarda AST `tests/test_displayed_text_uses_i18n.py` (3 cenários) e `tests/unit/test_version_consistency.py` 5/5 verde.
- **Documentação e ADRs:** **54 tópicos canônicos** (270 arquivos), **35 ADRs** consolidados em `docs/adr/0001`–`0035`, `_PARITY_EXCEPTIONS` reduzido de 7 para 5 dívidas (`ARCHITECTURE` e `skill-template` removidos) e `tests/unit/test_docs_relative_links.py` (4 cenários).
- **Suíte de testes:** **3554 cenários em 171 módulos** (`3551 passed, 3 skipped, 252 subtests passed in 810.03s`, saída 0, 0 falhas).

---

## Verificação

Verificação cruzada executada via Python nos 5 arquivos confirmando:
- Cabeçalho H1 localizado com `v0.0.28 (2026-12-26)` em todos os 5 arquivos.
- Presença de todos os marcos e identificadores (`1.10.1`, `v0.0.47`, `3554`, `171`, `1896`, `add_sub_issue`, `GITPR_ISSUE_SUBISSUE`, `ConfigField.doc`).
- Contagem idêntica de seções `### **` (`48`) e separadores `---` (`9`) nos 5 arquivos, sem referências residuais de ADRs antigos pré-consolidação.
