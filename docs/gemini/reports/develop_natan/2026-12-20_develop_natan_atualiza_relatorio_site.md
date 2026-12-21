# Relatório de Tarefa — Atualização do Relatório do Site para v0.0.27

**Data:** 2026-12-20  
**Branch:** `develop_natan`  
**Skill:** `update-relatorio`

## Resumo

Os arquivos de relatório de status do GitPR no site (`public/content/relatorio*.md`) foram atualizados da versão `v0.0.26 (2026-11-15)` para `v0.0.27 (2026-12-20)` com base no relatório fonte `C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr\docs\reports\relatorio_estado_v0.0.27.md`, mantendo todos os 5 idiomas sincronizados.

## Arquivos Atualizados

- `public/content/relatorio.md` (EN)
- `public/content/relatorio.pt_br.md` (PT-BR)
- `public/content/relatorio.pt_pt.md` (PT-PT)
- `public/content/relatorio.es.md` (ES)
- `public/content/relatorio.fr.md` (FR)

## Principais Atualizações Incluídas (`v0.0.27`)

- **Transferência de issues entre repositórios:** contrato SCM (`TransferTargetRepo`, `closing_line_for_url()`, `list_transferable_repos()`, `transfer_issue()`), suporte opt-in (`GITPR_ISSUE_TRANSFER` / `issue.transfer_enabled`), `TransferIssueScreen`, `origin_repo` e URL completo em `src/issue_autoclose/`.
- **Issues retroativas a partir de PRs existentes:** flag `--pr` (35 opções na raiz da CLI, 4.º motor de contexto com `build_pr_issue_context`), `PrPickerApp`, `PullRequestResult.title`/`description` e `record_in_registry=False`.
- **Migração de badges para BadgeForge:** URL próprio do BadgeForge (`?logo=gitpr`, `.svg`), estilo `plastic`, novo `_escape` e reconhecimento do marcador legado do shields.io em `has_badge()`.
- **Estado de release e i18n:** `1.9.0` publicada no PyPI e `1.10.0` preparada em `CHANGELOG.md` (tag `v1.10.0` em `f6708cc` anterior ao changelog, bump pendente); `__lang_version__` mantida em `v0.0.44` com nova dívida de 37 chaves em falta + 1 chave órfã em `pt_br.json`.
- **Documentação e testes:** 53 tópicos canónicos em 5 idiomas (265 ficheiros, + `issue-by-pr` e `issue-transfer`), 56 termos no `CONTEXT.md`, e **3498 cenários em 169 módulos de teste** (+ `tests/test_issue_by_pr.py`, `tests/test_transfer_issue.py` e ampliações em `tests/badge/`).

## Verificação

Script de verificação cruzada executado após todas as edições nos 5 arquivos confirmou:
- Título H1 localizado em `v0.0.27 (2026-12-20)` nos 5 arquivos;
- Contagem idêntica de subseções (`### **`: 47) e separadores horizontais (`---`: 8) nos 5 arquivos;
- Presença de todos os marcadores esperados (`v0.0.27`, `2026-12-20`, `1.10.0`, `v0.0.44`, `3498`, `169`, `TransferTargetRepo`, `PrPickerApp`, `BadgeForge`);
- Apenas as 3 referências históricas/evolutivas esperadas para `v0.0.26` em cada arquivo.
