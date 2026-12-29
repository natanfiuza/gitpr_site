# Relatório de Tarefa — Sincronização da Documentação Técnica (`sync-docs`)

**Data:** 2026-12-28
**Branch:** `develop_natan`
**Skill:** `sync-docs` (sessão `/grill-with-docs /sync-docs`)

## Resumo

`public/content/docs/` sincronizado com `C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr` (HEAD `0862e45`, dois commits à frente do último sync de 2026-12-26) via `docs/scripts/sync_docs_exec.py`, links cruzados reescritos com `rewrite_doc_links.py` e as 5 entradas novas adicionadas a `public/content/menu.json` nos 5 idiomas. Mudanças deixadas **sem commit** (decisão da sessão).

| Item | Resultado |
| --- | --- |
| Tópicos adicionados | 5 (25 arquivos) |
| Tópicos atualizados | 8 (40 arquivos) |
| Entradas novas no `menu.json` | 5 tópicos × 5 idiomas (25 linhas) |
| Links reescritos | 60 arquivos, 760 links |
| Legados `.es_es`/`.fr_fr` no site | nenhum |
| Commit | não feito (por decisão) |

## Tópicos Adicionados

- `animated-spinner` (5 variantes)
- `sast-bridges` (5 variantes)
- `secret-scanning` (5 variantes)
- `smart-cache` (5 variantes)
- `testing-and-ci` (5 variantes)

## Tópicos Atualizados (8 tópicos — 40 arquivos)

- `ARCHITECTURE`
- `baseline-suppressions`
- `check-ci`
- `linter-regras-customizadas`
- `readme`
- `review-pr`
- `risk-scoring`
- `version-markers`

## Menu (`public/content/menu.json`)

Títulos do H1 de cada doc (sem emoji, prefixo `▸ `), inseridos por tema em cada uma das 5 listas (`en`, `pt_br`, `pt_pt`, `fr`, `es`):

| Tópico novo | Inserido depois de | Títulos (en / pt_br / pt_pt / fr / es) |
| --- | --- | --- |
| `docs/sast-bridges` | `docs/linter-regras-customizadas` | SAST Bridges — Semgrep, Gitleaks and Bandit / Bridges SAST — Semgrep, Gitleaks e Bandit / Bridges SAST — Semgrep, Gitleaks e Bandit / Bridges SAST — Semgrep, Gitleaks et Bandit / Bridges SAST — Semgrep, Gitleaks y Bandit |
| `docs/secret-scanning` | `docs/sast-bridges` | Built-in Secret Scanning / Varredura de Segredos Embutida / Deteção de Segredos Embutida / Détection de Secrets Intégrée / Escaneo de Secretos Integrado |
| `docs/smart-cache` | `docs/fix-command` | Smart Cache (MD5) / Cache Inteligente (MD5) / Cache Inteligente (MD5) / Cache Intelligent (MD5) / Caché Inteligente (MD5) |
| `docs/testing-and-ci` | `docs/check-ci` | Testing and CI / Testes e CI / Testes e CI / Tests et CI / Pruebas y CI |
| `docs/animated-spinner` | `docs/config-tui` | Animated Spinner and Thinking Words / Spinner Animado e Thinking Words / Spinner Animado e Thinking Words / Spinner Animé et Thinking Words / Spinner Animado y Thinking Words |

## Lacunas e Anomalias Reportadas

- **Tópicos exclusivos do site (não tocados):** `caveman-commit`, `chat-interativo`, `como_reverter_commit_git_localmente`, `github-issue-prompt-com-gh`, `testar_sem_usar_pypi`.
- **Lacunas de tradução no site (monolíngues EN):** `caveman-commit`, `como_reverter_commit_git_localmente`, `github-issue-prompt-com-gh` (faltam `es`, `fr`, `pt_br`, `pt_pt`).
- **`chat-interativo`** continua deliberadamente fora do `menu.json` (a linha "Interactive Chat (TUI)" aponta para `docs/understanding_chat_functionality`).
- **Arquivos legados `.es_es.md`/`.fr_fr.md` no site:** nenhum encontrado.
- **Anomalia no helper (pré-existente, não corrigida):** `docs/scripts/sync_docs_exec.py` calcula `NO_MENU` iterando `sec.get("items", [])`, mas `public/content/menu.json` é uma lista plana por idioma (sem chaves `sections`/`items`); o `NO_MENU` impresso lista todos os tópicos e não reflete o menu real. A presença das 5 entradas novas foi verificada por script direto sobre `menu.json` (1 ocorrência por idioma, 76 itens por lista).
- **Nota de CRLF:** os arquivos copiados saem com CRLF da working tree da fonte (como o restante de `public/content/docs/` no disco); o git normaliza para LF no commit (`* text=auto eol=lf`).

## Verificação

- `python docs/scripts/sync_docs_exec.py` (1ª rodada): `ADDED_TOPICS` = os 5 tópicos novos, `COPIED_FILES` = 25, `UPDATED_FILES_COUNT` = 40, `UPDATED_TOPICS` = os 8 tópicos atualizados, `LEGACY_FILES: []`.
- `python .claude/skills/sync-docs/rewrite_doc_links.py`: `60` arquivo(s) reescrito(s), `760` link(s).
- `python .claude/skills/sync-docs/rewrite_doc_links.py --check`: exit `0` (`313` arquivos varridos, `0` desatualizados).
- `python .claude/skills/sync-docs/rewrite_doc_links.py --check --source C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr`: exit `0` (`300` arquivos comparados após transformação, `0` divergências).
- `python docs/scripts/sync_docs_exec.py` (2ª rodada, idempotência): `ADDED_TOPICS: []`, `COPIED_FILES: []`, `UPDATED_FILES_COUNT: 0`.
- Script de conferência: nenhum `.es_es.md`/`.fr_fr.md` em `public/content/docs/`; 65 tópicos no site; únicos tópicos com variantes faltando são os 3 monolíngues já conhecidos; 5 tópicos novos presentes nas 5 listas do `menu.json` (76 itens cada).
- `git status`: 40 arquivos de `public/content/docs/` modificados, 25 novos, `public/content/menu.json` modificado (+25 linhas); `relatorio*.md` e os reports/surveys do Gemini de 27/12 permanecem como estavam.
