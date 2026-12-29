# Plano — `/sync-docs` (2026-12-28, branch `develop_natan`)

- **Data:** 2026-12-28
- **Branch:** `develop_natan`
- **Origem:** sessão `/grill-with-docs /sync-docs`
- **Task:** `sync_docs`

## Context

A documentação técnica do site (`public/content/docs/`) ficou atrás da fonte (`C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr`): dois commits novos desde o último sync (26/12) — `ee792aa` (docs de módulos novos + índices) e `0862e45` (reescrita do `review-pr` + relatório de estado v0.0.28). Resultado de `rewrite_doc_links.py --check --source`: **65 arquivos divergentes** em 300 pares fonte×site — 5 tópicos novos (25 arquivos) e 8 tópicos atualizados (40 arquivos). Os 5 tópicos novos também não têm entrada em `public/content/menu.json` (5 idiomas), ficando inalcançáveis pela navegação.

Objetivo: espelhar a fonte no site nos 5 idiomas, reescrever os links cruzados, inserir as 5 entradas novas no menu e registrar o relatório da tarefa. Sem commit.

## Decisões confirmadas

| # | Decisão | Escolha |
| --- | --- | --- |
| 1 | Escopo | sync completo dos 65 arquivos divergentes |
| 2 | Menu — títulos | H1 de cada doc, sem emoji, prefixo `▸` + espaço, traduzido por idioma |
| 3 | Menu — posição | temática, por âncora (tabela abaixo) |
| 4 | Commit | não commitar; mudanças ficam na working tree |
| 5 | Relatório da tarefa | `docs/claude-code/reports/develop_natan/2026-12-28_develop_natan_sync_docs.md` (agente em execução = Claude Code) |

## Estado de partida (fatos)

- `rewrite_doc_links.py --check`: exit 0 (nenhum link pendente antes de copiar).
- Legados `.es_es`/`.fr_fr` no site: nenhum.
- Só no site (não tocar, só reportar): `caveman-commit`, `chat-interativo`, `como_reverter_commit_git_localmente`, `github-issue-prompt-com-gh`, `testar_sem_usar_pypi`; lacunas de idioma EN-only: `caveman-commit`, `como_reverter_commit_git_localmente`, `github-issue-prompt-com-gh`. `chat-interativo` fica fora do menu deliberadamente.
- Working tree do site já tem mudanças alheias ao sync (não tocar): 5 `public/content/relatorio*.md` modificados, 2 reports e 2 surveys em `docs/gemini/reports/…` / `docs/survey/` (27/12).
- Working tree do repo `gitpr` está limpa em `0862e45`.

## Passos

### 1. Copiar/atualizar os docs

```bash
PYTHONIOENCODING=utf-8 python docs/scripts/sync_docs_exec.py
```

- Copia os 5 tópicos novos (25 arquivos): `animated-spinner`, `sast-bridges`, `secret-scanning`, `smart-cache`, `testing-and-ci` (sufixos `.es_es`→`.es`, `.fr_fr`→`.fr`).
- Sobrescreve os 8 tópicos divergentes (40 arquivos): `ARCHITECTURE`, `baseline-suppressions`, `check-ci`, `linter-regras-customizadas`, `readme`, `review-pr`, `risk-scoring`, `version-markers`.

### 2. `public/content/menu.json` — 5 entradas novas × 5 idiomas

Lista plana por idioma (`en`, `pt_br`, `pt_pt`, `fr`, `es`); inserir **logo após** a âncora indicada em cada lista:

| Tópico novo | Depois de (`path` âncora) | Ordem |
| --- | --- | --- |
| `docs/sast-bridges` | `docs/linter-regras-customizadas` | 1º |
| `docs/secret-scanning` | `docs/sast-bridges` (logo após o item acima) | 2º |
| `docs/smart-cache` | `docs/fix-command` | — |
| `docs/testing-and-ci` | `docs/check-ci` | — |
| `docs/animated-spinner` | `docs/config-tui` | — |

Títulos (`{"title": "▸ <título>", "path": "docs/<tópico>"}`), tirados do H1 de cada variante:

| Tópico | en | pt_br | pt_pt | es | fr |
| --- | --- | --- | --- | --- | --- |
| animated-spinner | Animated Spinner and Thinking Words | Spinner Animado e Thinking Words | Spinner Animado e Thinking Words | Spinner Animado y Thinking Words | Spinner Animé et Thinking Words |
| sast-bridges | SAST Bridges — Semgrep, Gitleaks and Bandit | Bridges SAST — Semgrep, Gitleaks e Bandit | Bridges SAST — Semgrep, Gitleaks e Bandit | Bridges SAST — Semgrep, Gitleaks y Bandit | Bridges SAST — Semgrep, Gitleaks et Bandit |
| secret-scanning | Built-in Secret Scanning | Varredura de Segredos Embutida | Deteção de Segredos Embutida | Escaneo de Secretos Integrado | Détection de Secrets Intégrée |
| smart-cache | Smart Cache (MD5) | Cache Inteligente (MD5) | Cache Inteligente (MD5) | Caché Inteligente (MD5) | Cache Intelligent (MD5) |
| testing-and-ci | Testing and CI | Testes e CI | Testes e CI | Pruebas y CI | Tests et CI |

### 3. Reescrever links cruzados

```bash
PYTHONIOENCODING=utf-8 python .claude/skills/sync-docs/rewrite_doc_links.py
```

### 4. Verificação

- `rewrite_doc_links.py --check` → exit 0.
- `rewrite_doc_links.py --check --source "C:/Users/nataniel/projetos/pessoal/gitpr_projeto/gitpr"` → exit 0, 0 divergências (300 pares).
- Re-rodar `sync_docs_exec.py` (idempotência): `ADDED_TOPICS: []`, `UPDATED_FILES_COUNT: 0`.
- Confirmar por script: nenhum `.es_es.md`/`.fr_fr.md` em `public/content/docs/`; os 5 tópicos novos presentes nas 5 listas do `menu.json`; `git status --short` só mostra `public/content/docs/**`, `public/content/menu.json` e os artefatos novos — sem tocar em `relatorio*.md` nem nos arquivos do Gemini.

### 5. Artefatos (sem commit)

- Relatório da tarefa: `docs/claude-code/reports/develop_natan/2026-12-28_develop_natan_sync_docs.md`
- Survey do grill: `docs/survey/20261228_sync_docs_surveyfacts.md`
- Plano: `docs/plans/develop_natan/20261228_sync_docs_plansfacts.md`

## Resultado da execução (2026-12-28)

- `sync_docs_exec.py`: 5 tópicos adicionados (25 arquivos), 40 arquivos atualizados em 8 tópicos; `LEGACY_FILES: []`.
- `menu.json`: +25 linhas (5 entradas × 5 idiomas); 71 → 76 itens por idioma.
- `rewrite_doc_links.py`: 60 arquivos reescritos, 760 links.
- `--check`: exit 0 (313 arquivos, 0 desatualizados).
- `--check --source`: exit 0 (300 arquivos comparados, 0 divergências).
- Re-execução de `sync_docs_exec.py`: nada a copiar/atualizar (idempotente).
- Sem commit, conforme decisão 4.
- Anomalia pré-existente registrada no relatório: `NO_MENU` do `sync_docs_exec.py` não lê a lista plana do `menu.json` (sempre lista todos os tópicos); não corrigida (fora do escopo).

## Fora de escopo (não fazer)

- Não commitar / não dar push.
- Não tocar em `public/content/relatorio*.md` nem nos reports/surveys do Gemini já presentes na working tree.
- Não remover nem traduzir tópicos só do site; não inventar variantes de idioma.
- Não normalizar fim de linha dos arquivos copiados (working tree é CRLF nos dois lados; o git normaliza no commit).
