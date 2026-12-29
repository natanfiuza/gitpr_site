# Survey de fatos — grill da skill `/update-relatorio` (2026-12-28)

- **Data**: 2026-12-28
- **Repo**: `gitpr_site` (c:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr_site)
- **Branch**: `develop_natan`
- **Task**: `update_relatorio`
- **Skill acionada**: `/grill-with-docs` → grilling + domain-modeling, com argumento `/update-relatorio Atualize o relatorio v0.0.28`
- **Objeto**: executar a skill `update-relatorio` sobre `public/content/relatorio*.md` (5 idiomas) a partir do fonte `gitpr/docs/reports/relatorio_estado_v0.0.28.md`
- **Arquivo**: gerado por regra de auto-save do `grill-with-docs` (formato `{YYYYMMDD}_{task_name}_surveyfacts.md`)

---

## 1. Contexto da tarefa

O relatório do site estava sincronizado em 26/12 com o fonte `relatorio_estado_v0.0.28.md`
(H1 `v0.0.28 (2026-12-26)`), mas o fonte foi editado no lugar em dois commits posteriores do
repo `gitpr`:

| Commit | Conteúdo |
| --- | --- |
| `ee792aa` (27/12) | 5 tópicos novos de módulos em 5 idiomas (`animated-spinner`, `sast-bridges`, `secret-scanning`, `smart-cache`, `testing-and-ci`), atualização de índices e docs vizinhos |
| `0862e45` (28/12) | reescrita de `review-pr.*` nas 5 línguas, correções em docs vizinhos e reconciliação de números do relatório |

Diff do fonte `9132bf5..0862e45`: **44 linhas novas / 33 removidas, 28 hunks em 16 seções**.
A versão do relatório não mudou (v0.0.28) — a regra da skill "versão igual → parar" foi
sobreposta pelo pedido explícito do usuário ("Atualize o relatorio v0.0.28").

Estado da working tree antes da tarefa (fora do escopo, não tocado): 5
`public/content/relatorio*.md` já modificados com as adições de links de 27/12 — **16 links
de subcomandos no bullet `CLI Framework`** e **43 bullets `Documentação`/`Documentation`** —;
`public/content/docs/**` e `public/content/menu.json` modificados/novos pelo `sync-docs` da
mesma data; artefatos de 27/12 (2 reports Gemini + 2 surveys) e do sync-docs (report, survey,
plano) não commitados.

---

## 2. Decisões do grill

### Rodada 1

| Q | Decisão | Resposta |
| --- | --- | --- |
| Q1 | Estratégia | **Delta cirúrgico** — aplicar só os 28 hunks do fonte, mantendo os links de 27/12 (não retraduzir tudo) |
| Q2 | 5 seções sem bullet `Documentação` (§11, §13, §31, §32, §35) | **Sim, completar** com o bullet no padrão das outras seções |
| Q3 | Caminhos `docs/...` citados no texto novo | **Linkar caminhos inline** (escolha do usuário, sobrepondo a recomendação de manter code span) |
| Q4 | Commit | **Não commitar** |

### Rodada 2

| Q | Decisão | Resposta |
| --- | --- | --- |
| Q1 | Escopo dos links inline | **Só caminhos `docs/<tópico>`** de página do site; caminhos de repositório e nomes soltos em backtick continuam code spans |
| Q2 | Formato do link inline | **Texto canônico sem curinga**: `[docs/<tópico>](/docs/<tópico>?lang=<idioma do arquivo>)`, sem backtick e sem `.*`/`.md` |
| Q3 | Lista de variantes do §26 (`docs/review-pr.md`, `.pt_br.md`, `.pt_pt.md`, `.es_es.md`, `.fr_fr.md`) | **Uma por idioma**: `.md`→`?lang=en`, `.pt_br.md`→`?lang=pt_br`, `.pt_pt.md`→`?lang=pt_pt`, `.es_es.md`→`?lang=es`, `.fr_fr.md`→`?lang=fr`; texto visível = nome do arquivo como no fonte |

Fronteira esgotada ao final da rodada 2; entendimento compartilhado confirmado e plano aprovado pelo usuário.

---

## 3. Relatório de fatos levantados

### 3.1 Delta do fonte (28 hunks, 16 seções)

| Seção (PT-BR) | Mudança no fonte |
| --- | --- |
| 📌 Visão Geral | 3 bullets: release 1.10.0 e 1.10.1 publicadas no PyPI (`9132bf5`, PR #358, `fb8f1cc`, tag `v1.10.1`); documentação nova e reescrita (59 tópicos / 295 arquivos; 5 novos em 27/12; `review-pr.*` em 28/12); versão atual 1.10.1 publicada no PyPI |
| 8. Auto-Updater | `__version__` commitada em `9132bf5` e publicada; "Estado do release — 1.10.1 publicada no PyPI"; "Consistência do SSOT" no commit `9132bf5` |
| 11. Spinner Animado | "263 entradas" → "264/263 entradas" (EN com `Wibbling`); novo bullet "Documentado em 5 idiomas" |
| 13. Cache Inteligente | Novo bullet "Documentado em 5 idiomas" |
| 22. `gitpr release` | "Estado do release": 1.10.0 e 1.10.1 publicadas; bump `9132bf5`, PR #358 (`fb8f1cc`), tag `v1.10.1` |
| 26. `gitpr review-pr` | Lista de variantes + acréscimo 🆕 da reescrita em 28/12 (372 linhas, 29 headings / 106 linhas de tabela / 11 bullets / 9 blocos de código) e correções nos docs vizinhos |
| 31. Varredura de Segredos | `ADR-007` → `[ADR-0008](docs/adr/0008-...)`; novo bullet "Documentado em 5 idiomas" |
| 32. Bridges SAST | Deduplicação: fonte `gitleaks+regex` (`[Gitleaks+regex:<rule_id>]`) + sufixo `(Confirmed by Gitleaks + Static Regex)`; novo bullet "Documentado em 5 idiomas" |
| 35. Suíte Determinística | Novo bullet "Documentado em 5 idiomas" (`testing-and-ci`; provedor `deepseek`/`DEEPSEEK_API_KEY`) |
| 📊 Testes e Qualidade | Bump no commit `9132bf5`; "Release 1.10.1 publicada" |
| 🌐 Internacionalização e Documentação | "Tópicos novos" (sub-issues + 5 de 27/12 com linhas 80/76/84/89/65); "59 tópicos" (295 arquivos); `linter-regras-customizadas`; "Tópicos atualizados" + linhas `README/ARCHITECTURE/check-ci/version-markers` (27/12), `review-pr.*` (28/12), `risk-scoring/ARCHITECTURE/baseline-suppressions/testing-and-ci/README` (28/12); "Documentação em 5 idiomas" 59/0 parciais; "Relatórios de tarefas" 137 (+13); "Relatórios de status" (atualizado no lugar em 27/12 e 28/12); "Planos de desenvolvimento" 194/81 (+13) |
| 🔄 Pipeline de Distribuição | Item 4 (`pr-review.yml` com provedor `deepseek`/`DEEPSEEK_API_KEY`); item 10 (1.10.1 publicada; bump commitado/mesclado/tag `fb8f1cc`); item 12 (estado local: `develop_natan` = `ee792aa`, `origin/main` = `fd4d5d3`, `origin/fix/pin-mcp-lt2` = `091ae5a`, 30 arquivos modificados, nada staged) |
| 📈 Evolução desde v0.0.27 | 7 linhas da tabela: Versão GitPR, Release engine, Documentação (59), Commits (15), PRs (7), Relatórios de tarefas (137), Planos (194/81) |
| 🚧 Próximos Passos | Integrar `origin/fix/pin-mcp-lt2` (`091ae5a`); revisar/commitar/abrir PR dos docs de 28/12; "Documentar a operação de release" reescrito; manter `origin/main` e branches locais sincronizadas |
| ✅ Concluídos nesta janela | 2 linhas riscadas novas (1.10.1 publicada; 5 tópicos novos e reescrita do `review-pr`) |

### 3.2 Estado dos 5 arquivos do site antes da tarefa

| Arquivo | Linhas | Headings | Docs links | Bullets `Documentação` |
| --- | --- | --- | --- | --- |
| `relatorio.md` (EN) | 1091 | 58 | — (43 documentados + 16 no `CLI Framework`) | 43 |
| `relatorio.pt_br.md` | 1089 | 58 | — | 43 |
| `relatorio.pt_pt.md` | 1094 | 58 | — | 43 |
| `relatorio.es.md` | 1083 | 58 | — | 43 |
| `relatorio.fr.md` | 1076 | 58 | — | 43 |

- Todos em CRLF; H1 e data `v0.0.28 (2026-12-26)` em cada idioma.
- §11, §13, §31, §32 e §35 não tinham bullet `Documentação` (43 em vez de 48).
- `relatorio.fr.md` é uma tradução **condensada**: não tem o bullet "Documentation nouvelle et réécrite" na visão geral, a lista "Sujets mis à jour" é menor, faltam bullets "Documenté dans 5 langues" em §31/§32/§35, faltam linhas de release nas notas de testes e o bullet "Maintenir origin/main" nos próximos passos; "Documenté dans 5 langues :" e "Documentation :" (com espaço antes dos dois-pontos) são o padrão do arquivo.
- Convenções de terminologia por idioma: ES `proveedor`, `archivos`, `commiteada`; PT-PT `ficheiros`, `barreira`, `deteção`; FR `fournisseur`, `secret`, `enquête`/`survey`, `en staging`, `arbre de travail`, `sujets canoniques`, `décalage`; PT-BR `arquivos`, `commitada`.

### 3.3 Regras de link decididas

- **Inline:** `docs/<tópico>.*` / `docs/<tópico>.*.md` → `[docs/<tópico>](/docs/<tópico>?lang=<idioma do arquivo>)`.
- **Code span (não linkar):** `docs/adr/...`, `docs/extra/`, `docs/plans/`, `docs/survey/`, `docs/reports/`, `docs/claude-code/`, `docs/gemini/` e nomes soltos em backtick (`animated-spinner`, `README.*`, `check-ci.*`, `risk-scoring.*`, `ARCHITECTURE.*`, `baseline-suppressions.*`, `testing-and-ci.*`).
- `[ADR-0008](docs/adr/0008-secret-ruleset-location-and-severity.md)` mantém o padrão dos links `docs/adr/...` já existentes.
- **§26:** 5 links de variante, um por idioma, em todos os arquivos (texto visível = nome do arquivo do fonte).
- **5 seções novas:** bullet "Documentado em 5 idiomas" na posição do fonte + bullet `Documentação`/`Documentation` como último bullet da seção; tópicos: §11 `animated-spinner`, §13 `smart-cache`, §31 `secret-scanning`, §32 `sast-bridges`, §35 `testing-and-ci`.
- FR usa `* **Documentation :** [docs/<tópico>](/docs/<tópico>?lang=fr)`.

### 3.4 Execução (pós-aprovação do plano)

- 5 scripts de edição (`C:/Users/nataniel/AppData/Local/Temp/update_relatorio_<lang>.py`), cada um com backup em `relatorio.<lang>.backup.md`: EN/pt_br/pt_pt/ES com **38 âncoras**, FR com **35 âncoras** (estrutura condensada); toda âncora exigiu exatamente 1 ocorrência; CRLF preservado.
- Diff backup→final: EN/pt_br/pt_pt/ES **+49 / −33, 28 blocos**; FR **+49 / −29, 27 blocos** (condensado).
- Correção pós-edição: 1º link de variante do §26 (`[docs/review-pr.md]`) em `pt_pt`, `es` e `fr` estava com o `lang` do próprio arquivo → ajustado para `?lang=en` (decisão da rodada 2).
- Script de verificação somente-leitura `C:/Users/nataniel/AppData/Local/Temp/verify_relatorios.py` sobre os 5 arquivos.

### 3.5 Resultado da verificação

| Checagem | EN | PT-BR | PT-PT | ES | FR |
| --- | --- | --- | --- | --- | --- |
| Linhas | 1107 | 1105 | 1110 | 1099 | 1096 |
| CRLF / headings / H1 / brancos duplos | ok / 58 / ok / 0 | ok / 58 / ok / 0 | ok / 58 / ok / 0 | ok / 58 / ok / 0 | ok / 58 / ok / 0 |
| Bullets `Documentação` | 48 | 48 | 48 | 48 | 48 |
| Bullets "Documentado/Documented/Documenté in 5 languages" | 7 | 7 | 7 | 7 | 7 |
| Links `/docs/<tópico>?lang=` | 103 | 106 | 103 | 103 | 103 |
| Destinos inexistentes / `lang=` divergente / links sem `lang=` / links de site p/ `docs/adr/` | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |
| Links no bullet `CLI Framework` | 16 | 16 | 16 | 16 | 16 |
| Variantes §26 (`en, pt_br, pt_pt, es, fr`) | ok | ok | ok | ok | ok |
| Fatos novos (`59`, `295`, `fb8f1cc`, `9132bf5`, `264/263`, `Wibbling`, `gitleaks+regex`, `DEEPSEEK_API_KEY`, `137`, `194`, `81`) | todos | todos | todos | todos | todos |

- Hits de frases antigas: apenas em bullets riscados (`~~...~~`), no trecho `264/263` e na coluna antiga da tabela "5 novos PRs"/"5 nouveaux PRs" — todos legítimos.
- `CLI Framework` byte-idêntico ao backup nos 5 arquivos.
- `git status --short`: apenas os 5 `relatorio*.md` alterados nesta tarefa (+ os 3 artefatos novos); documentos do sync-docs, `menu.json` e artefatos de 27/12 intocados. Sem commit.
