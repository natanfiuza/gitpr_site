# Relatório de Tarefa: Links de Documentação dos Subcomandos em `relatorio*.md`

**Data:** 2026-12-27  
**Branch:** `develop_natan`  
**Skills executadas:** `/grill-with-docs`  
**Survey gerado:** `docs/survey/20261227_relatorio_links_subcomandos_surveyfacts.md`

---

## Resumo das Alterações

Adicionados links diretos no formato `/docs/<topico>?lang=<idioma>` para todos os **16 subcomandos** (`badge`, `baseline`, `check`, `config`, `demo`, `explain`, `fix`, `mentor`, `metrics`, `policy`, `release`, `review-pr`, `risk`, `seed`, `split`, `tests`) nos 5 arquivos de relatório do site:

- `public/content/relatorio.md` (`?lang=en`)
- `public/content/relatorio.pt_br.md` (`?lang=pt_br`)
- `public/content/relatorio.pt_pt.md` (`?lang=pt_pt`)
- `public/content/relatorio.es.md` (`?lang=es`)
- `public/content/relatorio.fr.md` (`?lang=fr`)

Em cada arquivo, os links foram aplicados em dois pontos:
1. Na lista de subcomandos do item **CLI Framework** (*Architecture and Base Libraries*).
2. Ao final de cada uma das **16 seções** correspondentes em **Implemented Modules and File Architecture** (`§18`, `§22`, `§23`, `§25`, `§26`, `§28`, `§29`, `§30`, `§33`, `§34`, `§37`, `§38`, `§39`, `§40`, `§41`, `§47`).

---

## Verificação

- Validado nos 5 arquivos que `cli_updated=1` e `secs_updated=16`, com cada link apontando para o tópico correto e com o parâmetro `lang=` do respectivo idioma.
