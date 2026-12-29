# Survey — Links de Documentação dos Subcomandos em `relatorio*.md` (2026-12-27)

> Levantamento automatico da sessao de grill (`/grill-with-docs`) — fronteira esgotada e entendimento compartilhado confirmado pelo usuario.

## 1. Contexto da tarefa
- **Pedido original:** `/grill-with-docs Adicione em relatorio.md o link para a documentação de cada subcomando`
- **Tela / Modulo:** `public/content/relatorio*.md` (5 idiomas), `resources/js/Components/MarkdownViewer.vue`, `app/Http/Controllers/DocsController.php`
- **Skill:** `/grill-with-docs` (grilling + domain-modeling) · branch `develop_natan`
- **Metodo:** 1 rodada, 3 decisões fechadas, inspeção direta de `public/content/docs/*.md`, `MarkdownViewer.vue` e das 48 seções de `relatorio.md`
- **Arquivos-chave lidos:** `public/content/relatorio.md`, `resources/js/Components/MarkdownViewer.vue`, `app/Http/Controllers/DocsController.php`

## 2. Decisoes das rodadas

### Rodada 1 — Localização, Formato de Link e Idiomas
| # | Decisao | Resolucao |
|---|---|---|
| Q1 | Onde adicionar os links dos subcomandos | **Na lista `**CLI Framework:**` (Architecture and Base Libraries) e em cada seção correspondente na seção `Implemented Modules and File Architecture` (§18, §22, §23, §25, §26, §28, §29, §30, §33, §34, §37, §38, §39, §40, §41, §47)** |
| Q2 | Formato de destino dos links | **Rota absoluta `/docs/<topico>?lang=<idioma>` (`en`, `pt_br`, `pt_pt`, `es`, `fr`)** |
| Q3 | Escopo de arquivos (idiomas) | **Todos os 5 idiomas (`relatorio.md`, `relatorio.pt_br.md`, `relatorio.pt_pt.md`, `relatorio.es.md`, `relatorio.fr.md`)** |

### Defaults assumidos (nao contestados)
- Parâmetro `lang=` explícito em todos os 5 idiomas (`?lang=en`, `?lang=pt_br`, `?lang=pt_pt`, `?lang=es`, `?lang=fr`), todos aceitos por `DocsController::show_document()`.
- Mapeamento dos 16 subcomandos para `public/content/docs/`: `badge`→`badge`, `baseline`→`baseline-suppressions`, `check`→`check-ci`, `config`→`config-tui`, `demo`→`demo`, `explain`→`explain-pr`, `fix`→`fix-command`, `mentor`→`mentor-mode`, `metrics`→`metricas-telemetria`, `policy`→`policy-packs`, `release`→`release-notes`, `review-pr`→`review-pr`, `risk`→`risk-scoring`, `seed`→`install-wizard`, `split`→`split-command`, `tests`→`tests-generate`.

## 3. Relatorio de fatos levantados
### Roteamento e Links (`DocsController.php` e `MarkdownViewer.vue`)
- `DocsController::show_document()` lê `$request->query('lang', 'en')` e carrega `public/content/{$page}.md` para `en` ou `public/content/{$page}.{$lang}.md` para os demais idiomas (com fallback para inglês).
- `MarkdownViewer.vue` não reescreve URLs iniciadas por `/` (`rewrite_md_target` retorna `null`), preservando literalmente `/docs/<topico>?lang=<idioma>`.

### Cobertura dos 16 Subcomandos
- Todos os 16 subcomandos listados em `**CLI Framework:**` possuem arquivo de documentação correspondente em `public/content/docs/` nos 5 idiomas e seção dedicada em *Implemented Modules and File Architecture*.
