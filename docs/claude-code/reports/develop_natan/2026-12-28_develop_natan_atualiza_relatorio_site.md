# Relatório de Tarefa — Atualização do Relatório do Site (`/update-relatorio` v0.0.28)

**Data:** 2026-12-28
**Branch:** `develop_natan`
**Skill:** `update-relatorio` (sessão `/grill-with-docs /update-relatorio Atualize o relatorio v0.0.28`)

## Resumo

Os 5 arquivos do relatório de status do site (`public/content/relatorio.md`, `.pt_br.md`,
`.pt_pt.md`, `.es.md`, `.fr.md`) receberam o delta do fonte
`gitpr/docs/reports/relatorio_estado_v0.0.28.md` em `0862e45` (diff `9132bf5..0862e45`:
**28 hunks, 44 inserções / 33 remoções, 16 seções**). A versão do relatório **não mudou**
(v0.0.28 (2026-12-26)) — o fonte foi editado no lugar em `ee792aa` (27/12) e `0862e45` (28/12).
As adições de links de 27/12 já pendentes na working tree (16 links de subcomandos no bullet
`CLI Framework` + 43 bullets `Documentação`/`Documentation`) foram preservadas; 5 seções que
não tinham o bullet (`§11`, `§13`, `§31`, `§32`, `§35`) foram completadas com o par
"Documentado em 5 idiomas" + "Documentação". Caminhos `docs/<tópico>.*` dos trechos novos
viraram links inline `[docs/<tópico>](/docs/<tópico>?lang=<idioma do arquivo>)`. Sem commit.

## Versão

| Item | Valor |
| --- | --- |
| Versão anterior publicada | **v0.0.28 (2026-12-26)** — H1/data inalterados |
| Versão nova | **v0.0.28 (2026-12-26)** — mesmo cabeçalho, conteúdo reconciliado |
| Fonte | `gitpr/docs/reports/relatorio_estado_v0.0.28.md` em `0862e45` |
| Delta fonte | `9132bf5..0862e45` — 44 inserções / 33 remoções, 28 hunks, 16 seções |
| CLI no relatório | 1.10.1 publicada no PyPI (tag `v1.10.1` em `fb8f1cc`, PR #358; bump `9132bf5`) |

## Arquivos alterados (5 idiomas)

| Arquivo | Idioma | Linhas (antes → depois) | Diff backup→final | Método |
| --- | --- | --- | --- | --- |
| `public/content/relatorio.md` | EN | 1091 → 1107 | +49 / −33, 28 blocos | Delta traduzido do EN atualizado |
| `public/content/relatorio.pt_br.md` | PT-BR | 1089 → 1105 | +49 / −33, 28 blocos | Delta no estilo do arquivo (referência PT-BR) |
| `public/content/relatorio.pt_pt.md` | PT-PT | 1094 → 1110 | +49 / −33, 28 blocos | Delta traduzido do EN atualizado, terminologia PT-PT |
| `public/content/relatorio.es.md` | ES | 1083 → 1099 | +49 / −33, 28 blocos | Delta traduzido do EN atualizado, terminologia ES |
| `public/content/relatorio.fr.md` | FR | 1076 → 1096 | +49 / −29, 27 blocos | Delta adaptado ao FR condensado (ver observações) |

Backups dos 5 arquivos em `C:/Users/nataniel/AppData/Local/Temp/relatorio.<lang>.backup.md`.

## Delta aplicado (28 hunks em 16 seções)

| Seção | Mudança aplicada nos 5 arquivos |
| --- | --- |
| 📌 Visão Geral | Bullet de release reescrito (1.10.0 e 1.10.1 publicadas; bump `9132bf5`, PR #358, `fb8f1cc`, tag `v1.10.1`); bullet "Documentação nova e reescrita" (59 tópicos / 295 arquivos, 5 tópicos novos em 27/12, `review-pr.*` reescrito em 28/12); "Versão atual: 1.10.1 publicada no PyPI" |
| 8. Auto-Updater | `__version__` 1.10.1 commitada em `9132bf5` e publicada; "Estado do release — 1.10.1 publicada no PyPI"; "Consistência do SSOT" no commit `9132bf5` |
| 11. Spinner Animado | "263 entradas" → "264/263 entradas" (EN com `Wibbling`); novo bullet "Documentado em 5 idiomas" + `Documentação` (`animated-spinner`) |
| 13. Cache Inteligente | Novo bullet "Documentado em 5 idiomas" + `Documentação` (`smart-cache`) |
| 22. `gitpr release` | "Estado do release": 1.10.0 e 1.10.1 publicadas; bump `9132bf5`, PR #358 (`fb8f1cc`), tag `v1.10.1` |
| 26. `gitpr review-pr` | Lista de variantes vira 5 links (um por idioma) + acréscimo 🆕 da reescrita em 28/12 (372 linhas; 29 headings / 106 linhas de tabela / 11 bullets / 9 blocos de código) e correções nos docs vizinhos |
| 31. Varredura de Segredos | `ADR-007` → `[ADR-0008](docs/adr/0008-secret-ruleset-location-and-severity.md)`; novo bullet "Documentado em 5 idiomas" + `Documentação` (`secret-scanning`) |
| 32. Bridges SAST | Deduplicação: fonte `gitleaks+regex` (`[Gitleaks+regex:<rule_id>]`) + sufixo `(Confirmed by Gitleaks + Static Regex)`; novo bullet "Documentado em 5 idiomas" + `Documentação` (`sast-bridges`) |
| 35. Suíte Determinística | Novo bullet "Documentado em 5 idiomas" + `Documentação` (`testing-and-ci`; provedor `deepseek`/`DEEPSEEK_API_KEY`) |
| 📊 Testes e Qualidade | Bump no commit `9132bf5`; bullet "Release 1.10.1 publicada" |
| 🌐 Internacionalização e Documentação | "Tópicos novos" (sub-issues + 5 tópicos de 27/12 com linhas 80/76/84/89/65); "59 tópicos" (295 arquivos); `linter-regras-customizadas` (tabela do ruleset de segredos); "Tópicos atualizados" + linhas `README/ARCHITECTURE/check-ci/version-markers` (27/12), `review-pr.*` (28/12), `risk-scoring/ARCHITECTURE/baseline-suppressions/testing-and-ci/README` (28/12); "Documentação em 5 idiomas" 59/0 parciais; "Relatórios de tarefas" 137 (+13); "Relatórios de status" (atualizado no lugar em 27/12 e 28/12); "Planos de desenvolvimento" 194/81 (+13) |
| 🔄 Pipeline de Distribuição | Item 4 (`pr-review.yml` com provedor `deepseek`/`DEEPSEEK_API_KEY`, refletido em `docs/testing-and-ci.*`); item 10 (1.10.1 publicada; bump commitado/mesclado/tag `fb8f1cc`); item 12 (estado do repositório local: `develop_natan` = `ee792aa`, `origin/main` = `fd4d5d3`, `origin/fix/pin-mcp-lt2` = `091ae5a`, 30 arquivos modificados, nada staged) |
| 📈 Evolução desde v0.0.27 | Linhas da tabela: Versão GitPR, Release engine, Documentação (59 tópicos), Commits (15), PRs (7), Relatórios de tarefas (137), Planos (194/81) |
| 🚧 Próximos Passos | Integrar `origin/fix/pin-mcp-lt2` (`091ae5a`); revisar/commitar/abrir PR dos docs de 28/12; "Documentar a operação de release" reescrito; manter `origin/main` e branches locais sincronizadas |
| ✅ Concluídos nesta janela | 2 linhas riscadas novas: 1.10.1 publicada; 5 tópicos novos e reescrita do `review-pr` |

## Links inline e bullets novos

- **Decisão do grill (rodada 1, Q3):** caminhos `docs/<tópico>` dos trechos novos viraram links inline `[docs/<tópico>](/docs/<tópico>?lang=<idioma do arquivo>)`, sem curinga (`.*` / `.md` removidos do texto visível).
- **Só caminhos de página do site** (rodada 2, Q1): caminhos só-de-repositório (`docs/adr/...`, `docs/extra/`, `docs/plans/`, `docs/survey/`, `docs/reports/`, `docs/claude-code/`, `docs/gemini/`) e nomes soltos em backtick (`animated-spinner`, `README.*`, `check-ci.*`, `risk-scoring.*`, `ARCHITECTURE.*`, `baseline-suppressions.*`, `testing-and-ci.*`) continuam code spans. `[ADR-0008](docs/adr/...)` segue o padrão dos links `docs/adr/...` já existentes.
- **§26 (`review-pr`)**: lista de 5 variantes → 5 links, um por idioma, com texto visível = nome do arquivo do fonte: `docs/review-pr.md` → `?lang=en`, `.pt_br.md` → `?lang=pt_br`, `.pt_pt.md` → `?lang=pt_pt`, `.es_es.md` → `?lang=es`, `.fr_fr.md` → `?lang=fr` (em todos os arquivos).
- **5 seções completadas** (`§11 animated-spinner`, `§13 smart-cache`, `§31 secret-scanning`, `§32 sast-bridges`, `§35 testing-and-ci`): novo bullet "Documentado em 5 idiomas" na posição do fonte + bullet `Documentação`/`Documentation` logo depois, como último bullet da seção (padrão de 27/12):
  - EN `* **Documentation:** [docs/<tópico>](/docs/<tópico>?lang=en)`
  - pt_br/pt_pt `* **Documentação:** [docs/<tópico>](/docs/<tópico>?lang=pt_br|pt_pt)`
  - es `* **Documentación:** [docs/<tópico>](/docs/<tópico>?lang=es)`
  - fr `* **Documentation :** [docs/<tópico>](/docs/<tópico>?lang=fr)` (espaço antes dos dois-pontos, como no arquivo)

## Verificação

Script somente-leitura sobre os 5 arquivos:

| Checagem | EN | PT-BR | PT-PT | ES | FR |
| --- | --- | --- | --- | --- | --- |
| Linhas | 1107 | 1105 | 1110 | 1099 | 1096 |
| CRLF preservado | sim | sim | sim | sim | sim |
| Headings (`#`…) | 58 | 58 | 58 | 58 | 58 |
| H1 intacto (v0.0.28, 2026-12-26) | sim | sim | sim | sim | sim |
| Linhas em branco duplas | 0 | 0 | 0 | 0 | 0 |
| Bullets `Documentation`/`Documentação`/`Documentación` | 48 | 48 | 48 | 48 | 48 |
| Bullets "Documentado em 5 idiomas" (7 = 2 prévios + 5 novos) | 7 | 7 | 7 | 7 | 7 |
| Links `/docs/<tópico>?lang=<x>` | 103 | 106 | 103 | 103 | 103 |
| Destinos inexistentes em `public/content/docs/` | 0 | 0 | 0 | 0 | 0 |
| `lang=` divergente do idioma do arquivo | 0 | 0 | 0 | 0 | 0 |
| Links `/docs/...` sem `lang=` | 0 | 0 | 0 | 0 | 0 |
| Links de site para `docs/adr/...` | 0 | 0 | 0 | 0 | 0 |
| Links no bullet `CLI Framework` (16 subcomandos) | 16 | 16 | 16 | 16 | 16 |
| Variantes do §26 (esperado `en, pt_br, pt_pt, es, fr`) | ok | ok | ok | ok | ok |
| Fatos novos presentes (`59`, `295`, `fb8f1cc`, `9132bf5`, `264/263`, `Wibbling`, `gitleaks+regex`, `DEEPSEEK_API_KEY`, `137`, `194`, `81`) | sim | sim | sim | sim | sim |

- **Resquícios das frases antigas:** todos os hits encontrados são legítimos — bullets riscados (`~~...~~`) no histórico de "Concluídos nesta janela", o trecho `264/263` (substring de "263 entradas por idioma"), e a coluna antiga da tabela de evolução ("5 novos PRs"/"5 nouveaux PRs").
- **Paridade dos bullets `Documentação`:** 48 por arquivo = 43 pré-existentes (com repetições legítimas de tópico entre seções: `pull-request-publication` 2×, `scm-multiforge` 3×, `metricas-telemetria` 3×, iguais em todos os idiomas) + 5 novos.
- **Bullet `CLI Framework`** (links de 27/12): byte-idêntico ao backup em todos os 5 arquivos (`framework_same=True`).
- **`git status --short`:** as 5 alterações desta tarefa são apenas `public/content/relatorio*.md`; `public/content/docs/**`, `public/content/menu.json` e os artefatos de 27/12/sync-docs na working tree não foram tocados. Sem commit, sem push.

## Observações

- **`relatorio.fr.md` é uma tradução condensada** e tem diferenças estruturais em relação a EN/ES/PT: não existia o bullet "Documentation nouvelle et réécrite" na visão geral, a lista "Sujets mis à jour" era menor, não havia bullets "Documenté dans 5 langues" em §31/§32/§35, nem linhas de release nas notas de testes, nem o bullet "Maintenir origin/main". O delta foi adaptado ao estilo FR (frases adicionadas nas linhas equivalentes e traduzidas no estilo do arquivo: `Documenté dans 5 langues :`, `Documentation :`, "fournisseur", "en staging", "arbre de travail", "sujets canoniques", "enquête", "décalage") mantendo o número de headings (58) e sem retraduzir trechos não afetados.
- **Correção pós-edição:** na 1ª passada, o primeiro link de variante do §26 (`[docs/review-pr.md]`) apontava para o próprio idioma em `pt_pt`, `es` e `fr`; corrigido para `?lang=en` (decisão da rodada 2: `.md` → `en`).
- Scripts de edição em `C:/Users/nataniel/AppData/Local/Temp/update_relatorio_<lang>.py` (35–38 âncoras por idioma, cada âncora exigindo exatamente 1 ocorrência); `verify_relatorios.py` no mesmo diretório (somente leitura).
- Nenhum arquivo de `public/content/docs/**` ou `public/content/menu.json` foi alterado; nenhum commit foi feito (decisão do grill).
