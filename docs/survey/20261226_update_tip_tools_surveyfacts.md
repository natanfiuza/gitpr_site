# Survey — Atualização das Dicas da Newsletter (`update-tip-tools`) (2026-12-26)

> Levantamento automatico da sessao de grill (`/grill-with-docs`) — fronteira esgotada e entendimento compartilhado confirmado pelo usuario.

## 1. Contexto da tarefa
- **Pedido original:** `/grill-with-docs  /update-tip-tools`
- **Tela / Modulo:** `public/content/tip_tools.json`, documentação técnica em `public/content/docs/*.md`
- **Skill:** `/grill-with-docs` (grilling + domain-modeling) · branch `develop_natan`
- **Metodo:** 1 rodada, 3 decisões fechadas, inspeção direta do JSON e dos arquivos `.md` de origem
- **Arquivos-chave lidos:** `public/content/tip_tools.json`, `public/content/docs/sub-issues.md`, `public/content/docs/issue-by-pr.md`, `public/content/docs/issue-transfer.md`, `public/content/docs/issue-autoclose.md`, `public/content/docs/review-pr.md`, `public/content/docs/auto-update.md`, `public/content/docs/badge.md`, `public/content/docs/config-tui.md`

## 2. Decisoes das rodadas

### Rodada 1 — Escopo, Atualização de Dicas Não Usadas e Granularidade
| # | Decisao | Resolucao |
|---|---|---|
| Q1 | Escopo de varredura dos tópicos | **Focar nas novidades recentes e funcionalidades de uso direto (`sub-issues`, `issue-by-pr`, `issue-transfer`, `issue-autoclose`, `review-pr`, botão 📚 Documentation no `config-tui`, BadgeForge/`plastic` no `badge`)** |
| Q2 | Tratamento de dicas `used: false` desatualizadas | **Atualizar in-place dicas com `used: false` factualmente desatualizadas (`tip_9` 24h→1h, `tip_39` shields.io→BadgeForge), preservando `id` e `used: false`; manter `used: true` intactas** |
| Q3 | Volume de novas dicas nesta rodada | **Faixa enxuta de 5 a 7 novas dicas (`tip_48` a `tip_53`), evitando inflar o estoque já existente de 29 dicas não usadas** |

### Defaults assumidos (nao contestados)
- Preservar integralmente as 18 dicas com `used: true` e o esquema JSON (`id`, `used`, `source`, `content` com `en`, `pt_br`, `pt_pt`, `fr`, `es`).
- Não alterar `public/content/menu.json`.

## 3. Relatorio de fatos levantados
### Estado de `public/content/tip_tools.json`
- O arquivo continha `47` dicas (`tip_1` a `tip_47`): `18` com `used: true` e `29` com `used: false`, cobrindo `46` arquivos `source` distintos.
- `tip_9` (`docs/auto-update.md`, `used: false`) citava cache de `24h`, divergindo da documentação atual (`1 hour` / `1h`).
- `tip_39` (`docs/badge.md`, `used: false`) citava `shields.io`, substituído por **BadgeForge** (com suporte adicional ao estilo `plastic`).

### Tópicos cobertos pelas novas dicas (`tip_48`–`tip_53`)
- `docs/sub-issues.md`: `--parent N|#N|URL` (mesmo repo ou cross-repo) e `--remove-from-projects` (limpeza paginada de Project boards v2 no GitHub).
- `docs/issue-by-pr.md`: `gitpr -is --pr [N]`, seletor `PrPickerApp` (últimas 30 PRs) e `record_in_registry=False`.
- `docs/issue-transfer.md`: `issue.transfer_enabled` / `TransferIssueScreen` (GitHub GraphQL e GitLab REST) e linha de fechamento com URL completa.
- `docs/issue-autoclose.md`: `--close-issue` / `--no-close-issue`, remoção do registro apenas após publicação real do corpo da PR.
- `docs/review-pr.md`: `gitpr review-pr <number>` direto da API sem checkout local, somente leitura por padrão (`--post-comment` opt-in).
- `docs/config-tui.md`: botões **📚 Documentation** (`ConfigField.doc`), busca global `/` e restauração `Ctrl+R`.
