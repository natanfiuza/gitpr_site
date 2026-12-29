# Survey de fatos — grill da skill `/sync-docs` (2026-12-28)

- **Data**: 2026-12-28
- **Repo**: `gitpr_site` (c:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr_site)
- **Branch**: `develop_natan`
- **Task**: `sync_docs`
- **Skill acionada**: `/grill-with-docs` → grilling + domain-modeling, com argumento `/sync-docs`
- **Objeto**: execução da skill `/sync-docs` (`.claude/skills/sync-docs/SKILL.md`) sobre o estado atual da working tree
- **Arquivo**: gerado por regra de auto-save do `grill-with-docs` (formato `{YYYYMMDD}_{task_name}_surveyfacts.md`)

---

## 1. Contexto da tarefa

A fonte (`C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr`) recebeu dois commits novos
desde o último sync (2026-12-26):

| Commit | Conteúdo |
| --- | --- |
| `ee792aa` | docs de módulos novos em 5 idiomas + índices (README, ARCHITECTURE, linter-regras-customizadas, version-markers) |
| `0862e45` | reescrita de `review-pr.*`, atualização de `risk-scoring`, `baseline-suppressions`, `check-ci`, índice do README e relatório de estado v0.0.28 |

O site (`public/content/docs/`) ficou 65 arquivos atrás. Além disso, 5 tópicos novos não têm
entrada em `public/content/menu.json`.

Working tree do site já estava suja antes desta sessão (fora do escopo, não tocada):
5 `public/content/relatorio*.md` modificados; 2 reports e 2 surveys de 27/12 gerados pelo
Gemini em `docs/gemini/reports/develop_natan/` e `docs/survey/`.

---

## 2. Decisões do grill

### Rodada 1

| Q | Decisão | Resposta |
| --- | --- | --- |
| Q1 | Escopo do sync | **Sync completo** — copiar os 5 tópicos novos (25 arquivos), sobrescrever os 8 tópicos atualizados (40 arquivos), reescrever links e adicionar as 5 entradas novas ao menu |
| Q2 | Título e posição das entradas no `menu.json` | **H1 + posição temática** — títulos do H1 de cada doc, sem emoji, prefixo `▸` seguido de espaço; inserção junto de entradas relacionadas |
| Q3 | Commit ao final | **Não commitar** — mudanças ficam na working tree junto do que já está pendente |

### Rodada 2

| Q | Decisão | Resposta |
| --- | --- | --- |
| Q1 | Âncoras exatas no `menu.json` (5 idiomas) | **Proposta temática**: `sast-bridges` e `secret-scanning` depois de `Custom Linter Rules`; `smart-cache` depois de `Fix Command`; `testing-and-ci` depois de `Unified CI Check (gitpr check)`; `animated-spinner` depois de `Interactive Config (TUI)` |

Fronteira esgotada ao final da rodada 2; plano aprovado pelo usuário.

---

## 3. Relatório de fatos levantados

### 3.1 Diagnóstico fonte × site (antes do sync)

- `rewrite_doc_links.py --check`: exit 0 (288 arquivos varridos, 0 links pendentes).
- `rewrite_doc_links.py --check --source <gitpr>`: exit 1; 300 pares comparados (275 existentes + 25 ausentes); **65 arquivos divergentes**:
  - **Ausentes no site (5 tópicos × 5 variantes = 25 arquivos):** `animated-spinner`, `sast-bridges`, `secret-scanning`, `smart-cache`, `testing-and-ci`.
  - **Divergentes (8 tópicos × 5 variantes = 40 arquivos):** `ARCHITECTURE`, `baseline-suppressions`, `check-ci`, `linter-regras-customizadas`, `readme`, `review-pr`, `risk-scoring`, `version-markers`.
  - Demais 235 pares iguais após a transformação de links (73 idênticos + 162 só com a reescrita de destino).
- A comparação normalizada (CRLF→LF) confirmou que as 40 divergências são de conteúdo real, não ruído de fim de linha.

### 3.2 Menu (`public/content/menu.json`)

- Estrutura: objeto com 5 chaves de idioma (`en`, `pt_br`, `pt_pt`, `fr`, `es`), cada uma uma **lista plana** de itens `{"title", "path"}` (71 itens por idioma antes do sync; a seção "Technical Documentation" é um item `{"title": ..., "type": "section"}` no índice 11).
- Tópicos sem entrada no menu antes do sync: `animated-spinner`, `sast-bridges`, `secret-scanning`, `smart-cache`, `testing-and-ci` (e `chat-interativo`, exceção deliberada).
- Âncoras existentes em todos os idiomas (índice 0-based na lista `en` de 71 itens): `docs/fix-command` 21, `docs/linter-regras-customizadas` 43, `docs/check-ci` 66, `docs/config-tui` 68.
- Títulos vindos dos H1 das variantes (sem emoji):

| Tópico | en | pt_br | pt_pt | fr | es |
| --- | --- | --- | --- | --- | --- |
| animated-spinner | Animated Spinner and Thinking Words | Spinner Animado e Thinking Words | Spinner Animado e Thinking Words | Spinner Animé et Thinking Words | Spinner Animado y Thinking Words |
| sast-bridges | SAST Bridges — Semgrep, Gitleaks and Bandit | Bridges SAST — Semgrep, Gitleaks e Bandit | Bridges SAST — Semgrep, Gitleaks e Bandit | Bridges SAST — Semgrep, Gitleaks et Bandit | Bridges SAST — Semgrep, Gitleaks y Bandit |
| secret-scanning | Built-in Secret Scanning | Varredura de Segredos Embutida | Deteção de Segredos Embutida | Détection de Secrets Intégrée | Escaneo de Secretos Integrado |
| smart-cache | Smart Cache (MD5) | Cache Inteligente (MD5) | Cache Inteligente (MD5) | Cache Intelligent (MD5) | Caché Inteligente (MD5) |
| testing-and-ci | Testing and CI | Testes e CI | Testes e CI | Tests et CI | Pruebas y CI |

### 3.3 Estado de links, legados e variantes

- Legados `.es_es.md`/`.fr_fr.md` no site: nenhum.
- Tópicos só no site (não tocar, só reportar): `caveman-commit`, `chat-interativo`, `como_reverter_commit_git_localmente`, `github-issue-prompt-com-gh`, `testar_sem_usar_pypi`.
- Tópicos do site com variantes faltando: `caveman-commit`, `como_reverter_commit_git_localmente`, `github-issue-prompt-com-gh` (faltam `es`, `fr`, `pt_br`, `pt_pt`).
- Fonte tem as 5 variantes de todos os tópicos do nível superior (60 tópicos + README).

### 3.4 Ferramentas e particularidades

- `docs/scripts/sync_docs_exec.py` (helper registrado na skill): lê a working tree da fonte, mapeia `.es_es`→`.es` / `.fr_fr`→`.fr`, compara contra `rewrite_text` e copia/sobrescreve; imprime `ADDED_TOPICS`, `SITE_ONLY_TOPICS`, `LEGACY_FILES`, `COPIED_FILES`, `UPDATED_FILES_COUNT`, `UPDATED_TOPICS`, `MISSING_LANGS`, `NO_MENU`.
  - **Anomalia pré-existente:** o cálculo de `NO_MENU` itera `sec.get("items", [])`, incompatível com a lista plana do `menu.json`; `NO_MENU` sempre lista todos os tópicos. Não corrigido nesta tarefa (fora do escopo).
- `rewrite_doc_links.py` precisa ser rodado depois da cópia; modo `--check` (links pendentes) e `--check --source` (paridade fonte×site após transformação).
- Working tree do site e da fonte usa CRLF nos `.md` (git normaliza para LF no commit; `.gitattributes` do site: `* text=auto eol=lf`; `core.autocrlf=true` no repo `gitpr`).
- Saídas de referência do último sync (relatório 2026-12-26, Gemini): `NO_MENU` não era usado como critério; a verificação se baseou nos dois `--check`.

### 3.5 Execução (pós-aprovação do plano)

1. `docs/scripts/sync_docs_exec.py`: `ADDED_TOPICS` = 5 novos; `COPIED_FILES` = 25; `UPDATED_FILES_COUNT` = 40; `UPDATED_TOPICS` = 8; `LEGACY_FILES` = [].
2. `menu.json`: 25 linhas adicionadas (5 entradas × 5 idiomas); lista passou de 71 → 76 itens em cada idioma.
3. `rewrite_doc_links.py`: 60 arquivos reescritos, 760 links.
4. `rewrite_doc_links.py --check`: exit 0 (313 arquivos varridos, 0 desatualizados).
5. `rewrite_doc_links.py --check --source <gitpr>`: exit 0 (300 arquivos comparados, 0 divergências).
6. Re-execução de `sync_docs_exec.py`: `ADDED_TOPICS: []`, `COPIED_FILES: []`, `UPDATED_FILES_COUNT: 0` (idempotente).
7. Conferência: 0 legados; 5 entradas novas em cada uma das 5 listas do menu; 3 tópicos monolíngues são os únicos com variantes faltando; `git status` com 40 modificados + 25 novos em `public/content/docs/` e `menu.json` +25 linhas; nada em `relatorio*.md` ou nos docs do Gemini foi alterado.
