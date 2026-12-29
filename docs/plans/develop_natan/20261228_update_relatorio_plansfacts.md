# Plano — `/update-relatorio` v0.0.28 (2026-12-28, branch `develop_natan`)

- **Data:** 2026-12-28
- **Branch:** `develop_natan`
- **Origem:** sessão `/grill-with-docs /update-relatorio Atualize o relatorio v0.0.28`
- **Task:** `update_relatorio`

## Context

O relatório de status do site (`public/content/relatorio.md` + `.pt_br` / `.pt_pt` / `.es` / `.fr`) foi sincronizado em 26/12 com o fonte `gitpr/docs/reports/relatorio_estado_v0.0.28.md` (H1 `v0.0.28 (2026-12-26)`). A versão do fonte **não mudou**, mas o conteúdo foi editado no lugar em dois commits posteriores do `gitpr`:

- `ee792aa` (27/12) — 5 tópicos novos de módulos em 5 idiomas, atualização de índices.
- `0862e45` (28/12) — reescrita de `review-pr.*`, correções em docs vizinhos e reconciliação de números do relatório.

Diff `9132bf5..0862e45` do fonte: **44 linhas novas / 33 removidas, 28 hunks em 16 seções**. O site está exatamente no conteúdo de `9132bf5` (pt_br idêntico ao fonte, exceto links) e ainda tem, na working tree (não commitado), as adições de 27/12: links nos 16 subcomandos do bullet `CLI Framework` e 43 bullets `* **Documentação:** [docs/<tópico>](/docs/<tópico>?lang=<lang>)`. A regra da skill "versão igual → parar" é sobreposta pelo pedido explícito do usuário (`Atualize o relatorio v0.0.28`).

Objetivo: aplicar o delta do fonte nos 5 arquivos do site, traduzido no estilo de cada idioma, preservando as adições de links de 27/12, completando as 5 seções que ficaram sem bullet `Documentação` e convertendo em links localizados os caminhos `docs/<tópico>.*` dos trechos novos. **Sem commit.**

## Decisões confirmadas (grill)

Rodada 1:

| Q | Decisão | Escolha |
| --- | --- | --- |
| Q1 | Estratégia | **Delta cirúrgico** mantendo os links de 27/12 (não retraduzir tudo) |
| Q2 | 5 seções sem `Documentação` (§11, §13, §31, §32, §35) | **Sim, completar** com o bullet no padrão das outras |
| Q3 | Caminhos `docs/...` citados no texto novo | **Linkar inline** (exceto caminhos só-de-repositório) |
| Q4 | Commit | **Não commitar** |

Rodada 2:

| Q | Decisão | Escolha |
| --- | --- | --- |
| Q1 | Quais menções viram link inline | **Só caminhos `docs/<tópico>`** de página do site; caminhos de repositório (`docs/adr/...`, `docs/extra/`, `docs/plans/`, `docs/survey/`, `docs/reports/`, `docs/claude-code/`, `docs/gemini/`) e nomes soltos em backtick (`animated-spinner`, `README.*`, `check-ci.*`, `risk-scoring.*`, `ARCHITECTURE.*`, `baseline-suppressions.*`, `testing-and-ci.*`) continuam code spans |
| Q2 | Formato do link inline | Texto canônico sem curinga: `[docs/<t>/](/docs/<t>/...)` — na prática `[docs/<tópico>](/docs/<tópico>?lang=<idioma do arquivo>)`, sem backtick, removendo `.*` / `.md` |
| Q3 | Lista de variantes no §26 (`docs/review-pr.md`, `.pt_br.md`, `.pt_pt.md`, `.es_es.md`, `.fr_fr.md`) | **Uma por idioma**: `.md`→`?lang=en`, `.pt_br.md`→`?lang=pt_br`, `.pt_pt.md`→`?lang=pt_pt`, `.es_es.md`→`?lang=es`, `.fr_fr.md`→`?lang=fr`; texto visível = o nome do arquivo como no fonte |

Fronteira esgotada; entendimento compartilhado confirmado.

## Seções e trechos do delta (fonte `9132bf5..0862e45`)

| Seção (PT-BR) | Mudança |
| --- | --- |
| 📌 Visão Geral | 3 bullets: "Release 1.10.0 e 1.10.1 publicadas no PyPI" (com `9132bf5`, PR #358, `fb8f1cc`, tag `v1.10.1`), "Documentação nova e reescrita" (59 tópicos/295 arquivos, 5 tópicos novos em 27/12, `review-pr.*` reescrito em 28/12), "Versão atual: 1.10.1 publicada no PyPI" |
| 8. Auto-Updater | `__version__` commitada em `9132bf5` e publicada; "Estado do release — 1.10.1 publicada no PyPI"; "Consistência do SSOT" no commit `9132bf5` |
| 11. Spinner Animado | "263 entradas por idioma" → "264/263 entradas por idioma" (EN com `Wibbling`); novo bullet "Documentado em 5 idiomas" (`docs/animated-spinner.*.md`) |
| 13. Cache Inteligente | novo bullet "Documentado em 5 idiomas" (`docs/smart-cache.*.md`) |
| 22. `gitpr release` | "Estado do release": 1.10.0 e 1.10.1 publicadas; bump `9132bf5`, PR #358 (`fb8f1cc`), tag `v1.10.1` |
| 26. `gitpr review-pr` | "Documentação completa nos 5 idiomas": acréscimo do 🆕 reescrita em 28/12 (372 linhas, 29 headings/106 linhas de tabela/11 bullets/9 blocos de código) e correções nos docs vizinhos |
| 31. Varredura de Segredos | "Artefatos": `ADR-007` → link `[ADR-0008](docs/adr/0008-secret-ruleset-location-and-severity.md)`; novo bullet "Documentado em 5 idiomas" (`docs/secret-scanning.*.md`) |
| 32. Bridges SAST | "Deduplicação é o Ponto": source `gitleaks+regex` (renderizada `[Gitleaks+regex:<rule_id>]`) + sufixo `(Confirmed by Gitleaks + Static Regex)`; novo bullet "Documentado em 5 idiomas" (`docs/sast-bridges.*.md`) |
| 35. Suíte Determinística | novo bullet "Documentado em 5 idiomas" (`docs/testing-and-ci.*.md`; provider `deepseek`/`DEEPSEEK_API_KEY`) |
| 📊 Testes e Qualidade | 2 bullets: bump no commit `9132bf5`; "Release 1.10.1 publicada" |
| 🌐 Internacionalização e Documentação | 4 blocos: "Tópicos novos" (sub-issues + 5 de 27/12 com linhas 80/76/84/89/65); "59 tópicos" (295 arquivos); "linter-regras-customizadas" (5 arquivos, tabela do ruleset de segredos); "Tópicos atualizados" + linha de `README/ARCHITECTURE/check-ci/version-markers`, `review-pr.*` (28/12), `risk-scoring/ARCHITECTURE/baseline-suppressions/testing-and-ci/README` (28/12); "Documentação em 5 idiomas" 59/0 parciais; "Relatórios de tarefas" 137 (+13); "Relatórios de status" (atualizado no lugar em 27/12 e 28/12); "Planos de desenvolvimento" 194/81 (+13) |
| 🔄 Pipeline de Distribuição | item 4 (workflow `pr-review.yml` com provider `deepseek`/`DEEPSEEK_API_KEY`, refletido em `docs/testing-and-ci.*`); item 10 ("1.10.1 publicada no PyPI", bump commitado/mesclado/tag `fb8f1cc`); item 12 (estado do repositório local) |
| 📈 Evolução desde v0.0.27 | 5 linhas da tabela: Versão GitPR, Release engine, Documentação (59 tópicos), Commits desde o relatório (15 commits), PRs referenciados (7), Relatórios de tarefas (137), Planos (194/81); e os 3 bullets de próximos passos/linhas alteradas indicados na tabela abaixo |
| 🚧 Próximos Passos | mesclar `origin/fix/pin-mcp-lt2` (`091ae5a`); revisar/commitar/abrir PR dos docs de 28/12; manter `origin/main` e branches locais sincronizadas |
| ✅ Concluídos nesta janela | 2 linhas riscadas (``~~...~~ 🆕 — ...``): 1.10.1 publicada; 5 tópicos novos e reescrita do `review-pr` |

Observações de execução:
- Ondas de edição: aplicar o delta primeiro em `relatorio.pt_br.md` (referência PT-BR, deve reproduzir o fonte + links), depois `relatorio.md` (EN, base da skill), depois `.pt_pt`, `.es`, `.fr` — cada um traduzindo do EN atualizado e conferindo terminologia contra o próprio arquivo (`git show HEAD:public/content/relatorio.<lang>.md`) conforme memória: ES `proveedor`/`puerta`, FR `Provider`/`fournisseur`, PT-PT `barreira`/`deteção`, etc.
- Linhas antigas a substituir localizam-se por trechos-âncora únicos de cada idioma (os 33 trechos removidos no fonte). Nenhuma linha do bullet `CLI Framework` (links de 27/12) é tocada pelo delta.
- Links inline nos trechos novos: substituir `` `docs/<tópico>.*` `` / `` `docs/<tópico>.*.md` `` por `[docs/<tópico>](/docs/<tópico>?lang=<idioma do arquivo>)`. No §26, a lista de 5 variantes de `review-pr` vira 5 links com o `?lang=` da variante (regra acima). Backticks/formatos restantes do fonte permanecem iguais.
- Bullets `Documento em 5 idiomas` (novos, traduzidos do fonte) entram no fim de cada seção, exatamente onde o fonte os colocou; **depois** deles, como último bullet da seção, entra o `Documentação` no padrão de 27/12:
  - EN: `* **Documentation:** [docs/<tópico>](/docs/<tópico>?lang=en)`
  - pt_br/pt_pt: `* **Documentação:** [docs/<tópico>](/docs/<tópico>?lang=pt_br|pt_pt)`
  - es: `* **Documentación:** [docs/<tópico>](/docs/<tópico>?lang=es)`
  - fr: `* **Documentation :** [docs/<tópico>](/docs/<tópico>?lang=fr)`
  Tópicos: §11 `animated-spinner`, §13 `smart-cache`, §31 `secret-scanning`, §32 `sast-bridges`, §35 `testing-and-ci`.
- O `[ADR-0008](docs/adr/0008-...)` novo do §31 segue o padrão dos links `docs/adr/...` já existentes (não é link de site; não reescrever).
- H1/data: inalterados (`v0.0.28 (2026-12-26)`) — o fonte não mudou o cabeçalho.

## Arquivos a modificar

- `public/content/relatorio.pt_br.md`
- `public/content/relatorio.md`
- `public/content/relatorio.pt_pt.md`
- `public/content/relatorio.es.md`
- `public/content/relatorio.fr.md`

## Verificação

- Script somente-leitura por stdin (`python -c`) conferindo nos 5 arquivos:
  - nenhum resquício das frases antigas: `1.10.0 publicada`, `preparada localmente`, `sem commit nem tag`, `54 tópicos`, `planejado`/`270 arquivos`, `staged`, `c0cce58`, `8b03bc3` (e equivalentes em cada idioma);
  - presença das frases novas: `59 tópicos` (e `59 topics`/`59 topics`/`59 tópicos`/`59 sujets`), `295 arquivos`, `pyPI`/`PyPI` 1.10.1, `fb8f1cc`, `9132bf5`, `264/263`, `Wibbling`, `gitleaks+regex`, `DEEPSEEK_API_KEY`;
  - contagem de headings por arquivo == 58 (mesma estrutura); H1 de cada idioma intacto;
  - todo link `/docs/<tópico>?lang=<x>` aponta para arquivo existente em `public/content/docs/` (`<tópico>.md` para `en`, `.pt_br.md`, `.pt_pt.md`, `.es.md`, `.fr.md`); o `lang=` confere com o idioma do arquivo (exceto os 5 links de variantes do §26);
  - nenhum `docs/adr/...` ou caminho de repositório convertido em link `/docs/`.
  - paridade de `Documentação`/`Documentation` bullets: 48 seções com doc dedicada em cada arquivo.
- Revisão visual dos diffs (`git diff --stat` + amostragem de trechos por arquivo) confirmando que o `CLI Framework` com links e os 43 bullets prévios permanecem intactos.

## Artefatos (sem commit)

- Relatório da tarefa (skill + CLAUDE.md): `docs/claude-code/reports/develop_natan/2026-12-28_develop_natan_atualiza_relatorio_site.md` — versão antiga→nova (v0.0.28 → v0.0.28, conteúdo reconciliado), data, arquivos/línguas, delta aplicado, links inline e 5 bullets novos, verificações.
- Survey do grill: `docs/survey/20261228_update_relatorio_surveyfacts.md` — contexto, decisões das 2 rodadas, fatos (diff 28 hunks, estado dos arquivos, estado de links de 27/12).
- Plano: `docs/plans/develop_natan/20261228_update_relatorio_plansfacts.md` — cópia deste plano com o resultado da execução.

## Resultado da execução (2026-12-28)

- **5 arquivos atualizados** (CRLF preservado, 58 headings cada, H1/data `v0.0.28 (2026-12-26)` intactos):

| Arquivo | Linhas | Diff backup→final |
| --- | --- | --- |
| `public/content/relatorio.md` (EN) | 1107 | +49 / −33, 28 blocos |
| `public/content/relatorio.pt_br.md` | 1105 | +49 / −33, 28 blocos |
| `public/content/relatorio.pt_pt.md` | 1110 | +49 / −33, 28 blocos |
| `public/content/relatorio.es.md` | 1099 | +49 / −33, 28 blocos |
| `public/content/relatorio.fr.md` | 1096 | +49 / −29, 27 blocos (tradução condensada) |

- **Delta aplicado:** 28 hunks / 16 seções; scripts com 38 âncoras (EN/pt_br/pt_pt/ES) e 35 âncoras (FR).
- **Links inline:** todos os caminhos `docs/<tópico>.*` dos trechos novos viraram `[docs/<tópico>](/docs/<tópico>?lang=<idioma do arquivo>)`; §26 com 5 links de variante (`en, pt_br, pt_pt, es, fr`) em todos os arquivos; `[ADR-0008](docs/adr/...)` mantido; nenhum `docs/adr/...` virou link `/docs/`.
- **5 seções completadas:** §11 `animated-spinner`, §13 `smart-cache`, §31 `secret-scanning`, §32 `sast-bridges`, §35 `testing-and-ci` — par "Documentado em 5 idiomas" + `Documentação` (FR `Documentation :`); bullets `Documentação`/`Documentation` = 48 por arquivo (43 prévios + 5).
- **Correção pós-edição:** 1º link de variante do §26 (`[docs/review-pr.md]`) em `pt_pt`, `es` e `fr` estava com o `lang` do próprio arquivo → corrigido para `?lang=en`.
- **Verificação final (`verify_relatorios.py`):** 0 destinos inexistentes, 0 `lang=` divergente, 0 links sem `lang=`, 0 links de site para `docs/adr/`; `CLI Framework` com 16 links byte-idêntico ao backup nos 5 arquivos; fatos novos (`59`, `295`, `fb8f1cc`, `9132bf5`, `264/263`, `Wibbling`, `gitleaks+regex`, `DEEPSEEK_API_KEY`, `137`, `194`, `81`) presentes em todos; hits de frases antigas apenas em bullets riscados, no `264/263` e na coluna antiga "5 novos PRs".
- Sem commit, conforme decisão Q4 da rodada 1; `public/content/docs/**`, `public/content/menu.json` e artefatos de 27/12/sync-docs intocados.

## Fora de escopo (não fazer)

- Não commitar nem dar push.
- Não tocar em `public/content/docs/**`, `public/content/menu.json` nem nos artefatos de 27/12/sync-docs já na working tree.
- Não alterar H1, data, estrutura de seções, nem retraduzir trechos não afetados pelo delta.
- Não converter em link caminhos de repositório (`docs/adr/...`, `docs/plans/`, `docs/extra/`, `docs/reports/`, `docs/survey/`, `docs/claude-code/`, `docs/gemini/`) nem nomes soltos de tópico em backtick.
