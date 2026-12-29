# Survey — Cobertura de Documentação dos 48 Módulos em `relatorio*.md` (2026-12-27)

> Levantamento automatico da sessao de grill (`/grill-with-docs`) — fronteira esgotada e entendimento compartilhado confirmado pelo usuario.

## 1. Contexto da tarefa
- **Pedido original:** `/grill-with-docs Adicione tambem na seção "Implemented Modules and File Architecture" para os 48 itens a sua documentação, se nao tiver um documentação para o item gere um relatorio detalhado para que seja criado no repositorio do gitpr em C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr\docs\plans\develop_natan detalhando o que deve ser criado de forma que o claude code possa gerar a documentação`
- **Tela / Modulo:** `public/content/relatorio*.md` (5 idiomas), `C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr\docs\plans\develop_natan\20261227_missing_module_docs_plansfacts.md`
- **Skill:** `/grill-with-docs` (grilling + domain-modeling) · branch `develop_natan`
- **Metodo:** 1 rodada, 2 decisões fechadas, auditoria completa das 48 seções contra `public/content/docs/*.md`
- **Arquivos-chave lidos:** `public/content/relatorio.md`, listagem de `public/content/docs/*.md`

## 2. Decisoes das rodadas

### Rodada 1 — Escopo de Gaps e Formato do Plano no `gitpr`
| # | Decisao | Resolucao |
|---|---|---|
| Q1 | Critério para os 5 itens com cobertura apenas indireta (`§1`, `§3`, `§5`, `§27`, `§36`) | **Linkar à documentação guarda-chuva existente (`ARCHITECTURE`, `readme`, `scm-multiforge`, `suggested-reviewers`, `metricas-telemetria`) e incluir no plano de criação apenas os 5 itens realmente sem documentação em `docs/` (`§11`, `§13`, `§31`, `§32`, `§35`)** |
| Q2 | Formato do relatório/plano para o Claude Code no repositório `gitpr` | **Plano único consolidado (`20261227_missing_module_docs_plansfacts.md`) em `gitpr/docs/plans/develop_natan/`** |

### Defaults assumidos (nao contestados)
- Manter o formato `/docs/<topico>?lang=<idioma>` (`en`, `pt_br`, `pt_pt`, `es`, `fr`) nos 5 arquivos `relatorio*.md`.
- Não inserir links `/docs/...` para os 5 módulos sem documentação até que os arquivos sejam criados no `gitpr` (evitando links 404 no site).

## 3. Relatorio de fatos levantados
### Classificação Final dos 48 Módulos
- **16 subcomandos já linkados anteriormente:** `§18`, `§22`, `§23`, `§25`, `§26`, `§28`, `§29`, `§30`, `§33`, `§34`, `§37`, `§38`, `§39`, `§40`, `§41`, `§47`.
- **27 módulos adicionais com documentação existente/guarda-chuva:** `§1`, `§2`, `§3`, `§4`, `§5`, `§6`, `§7`, `§8`, `§9`, `§10`, `§12`, `§14`, `§15`, `§16`, `§17`, `§19`, `§20`, `§21`, `§24`, `§27`, `§36`, `§42`, `§43`, `§44`, `§45`, `§46`, `§48`.
- **5 módulos sem documentação dedicada em `docs/` (alvo do plano):**
  1. `§11` Animated Spinner (`src/spinner.py`) → sugerido `docs/animated-spinner.md` (+ 4 traduções)
  2. `§13` Smart Cache (`src/cache.py`) → sugerido `docs/smart-cache.md` (+ 4 traduções; migrar/expandir conteúdo de `cache.md` da raiz)
  3. `§31` Embedded Secrets Scan (`src/security_ruleset.py`) → sugerido `docs/secret-scanning.md` (+ 4 traduções)
  4. `§32` SAST Bridges — Semgrep, Gitleaks and Bandit (`src/infrastructure/linter/external/`) → sugerido `docs/sast-bridges.md` (+ 4 traduções)
  5. `§35` Deterministic Suite and CI (`.github/workflows/tests.yml`, `release.yml`) → sugerido `docs/testing-and-ci.md` (+ 4 traduções)
