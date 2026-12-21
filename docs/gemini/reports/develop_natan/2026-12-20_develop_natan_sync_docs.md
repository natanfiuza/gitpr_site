# Relatório de Tarefa — Sincronização da Documentação Técnica (`/sync-docs`)

- **Data:** 2026-12-20
- **Branch:** `develop_natan`
- **Fonte:** `C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr\docs` e `C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr\README*.md`
- **Destino:** `public/content/docs/` e `public/content/menu.json`

## Resumo da Execução

A documentação técnica do site (`public/content/docs/`) foi sincronizada com o repositório `gitpr`. Foram adicionados **2 novos tópicos** (`issue-by-pr` e `issue-transfer`, totalizando **10 arquivos** novos + entradas nos 5 idiomas em `public/content/menu.json`) e atualizados **9 tópicos** existentes (**45 arquivos**), totalizando **55 arquivos** copiados da fonte e **115 links cruzados** reescritos em **40 arquivos** via `rewrite_doc_links.py`.

## Tópicos Adicionados (2 tópicos / 10 arquivos + `menu.json`)

| Tópico | Arquivos Adicionados |
| --- | --- |
| `issue-by-pr` | `issue-by-pr.md`, `issue-by-pr.pt_br.md`, `issue-by-pr.pt_pt.md`, `issue-by-pr.es.md`, `issue-by-pr.fr.md` |
| `issue-transfer` | `issue-transfer.md`, `issue-transfer.pt_br.md`, `issue-transfer.pt_pt.md`, `issue-transfer.es.md`, `issue-transfer.fr.md` |

Ambos os tópicos foram adicionados em `public/content/menu.json` nos 5 idiomas (`en`, `pt_br`, `pt_pt`, `fr`, `es`) sob a seção de Documentação Técnica.

## Tópicos Existentes Atualizados (9 tópicos / 45 arquivos)

| Tópico | Variantes Atualizadas |
| --- | --- |
| `badge` | `.md`, `.pt_br.md`, `.pt_pt.md`, `.es.md`, `.fr.md` |
| `gitpr-issue-option` | `.md`, `.pt_br.md`, `.pt_pt.md`, `.es.md`, `.fr.md` |
| `install-wizard` | `.md`, `.pt_br.md`, `.pt_pt.md`, `.es.md`, `.fr.md` |
| `issue-autoclose` | `.md`, `.pt_br.md`, `.pt_pt.md`, `.es.md`, `.fr.md` |
| `issue-tui-help` | `.md`, `.pt_br.md`, `.pt_pt.md`, `.es.md`, `.fr.md` |
| `marketplace-publishing-guide` | `.md`, `.pt_br.md`, `.pt_pt.md`, `.es.md`, `.fr.md` |
| `smart-excludes` | `.md`, `.pt_br.md`, `.pt_pt.md`, `.es.md`, `.fr.md` |
| `version-markers` | `.md`, `.pt_br.md`, `.pt_pt.md`, `.es.md`, `.fr.md` |
| `readme` | `.md`, `.pt_br.md`, `.pt_pt.md`, `.es.md`, `.fr.md` |

## Diagnóstico de Cobertura e Anomalias

- **Variantes faltando disponíveis na fonte:** nenhuma (`[]`).
- **Arquivos legados `.es_es.md` / `.fr_fr.md` no site:** nenhum (`[]`).
- **Tópicos exclusivos do site:** `caveman-commit`, `chat-interativo` (intencionalmente fora do menu), `como_reverter_commit_git_localmente`, `github-issue-prompt-com-gh`, `testar_sem_usar_pypi`.
- **Lacunas de idioma (apenas `.md` no site e sem traduções na fonte):** `caveman-commit`, `como_reverter_commit_git_localmente`, `github-issue-prompt-com-gh`.

## Verificação

- `python .claude/skills/sync-docs/rewrite_doc_links.py`: **40 arquivo(s) reescrito(s), 115 link(s)**.
- `python .claude/skills/sync-docs/rewrite_doc_links.py --check`: **exit 0** — **283** arquivos varridos, **0** desatualizados.
- `python .claude/skills/sync-docs/rewrite_doc_links.py --check --source C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr`: **exit 0** — **270** arquivos comparados, **0** divergências.
