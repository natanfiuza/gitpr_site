# Relatório de Tarefa: Atualização de Dicas da Newsletter (`tip_tools.json`)

**Data:** 2026-12-26  
**Branch:** `develop_natan`  
**Skills executadas:** `/grill-with-docs` + `/update-tip-tools`  
**Survey gerado:** `docs/survey/20261226_update_tip_tools_surveyfacts.md`

---

## Resumo das Alterações

Atualizado [public/content/tip_tools.json](../../../public/content/tip_tools.json) nos **5 idiomas** (`en`, `pt_br`, `pt_pt`, `fr`, `es`), preservando todas as **18** dicas com `used: true`:

- **Dicas `used: false` atualizadas in-place (2):**
  - `tip_9` (`docs/auto-update.md`): corrigido o TTL do cache de `24h` para `1h`.
  - `tip_39` (`docs/badge.md`): atualizado de `shields.io` para **BadgeForge** e incluído exemplo com `--style plastic`.
- **Novas dicas adicionadas com `used: false` (6):**
  - `tip_48` (`docs/sub-issues.md`): sub-issues nativas no GitHub (`--parent`) e limpeza de Project boards (`--remove-from-projects`).
  - `tip_49` (`docs/issue-by-pr.md`): issues retroativas a partir de PRs existentes (`gitpr -is --pr [N]`, seletor `PrPickerApp`, `record_in_registry=False`).
  - `tip_50` (`docs/issue-transfer.md`): transferência de issues entre repositórios (`issue.transfer_enabled`, fechamento por URL completa).
  - `tip_51` (`docs/issue-autoclose.md`): auto-fechamento de issues (`--close-issue` / `--no-close-issue`) e remoção segura do registro somente após publicação real.
  - `tip_52` (`docs/review-pr.md`): review remoto de PRs via API (`gitpr review-pr <number>`, somente leitura por padrão, `--post-comment` opt-in).
  - `tip_53` (`docs/config-tui.md`): busca `/`, `Ctrl+R` e novo botão **📚 Documentation** (`ConfigField.doc`) na `gitpr config`.

---

## Verificação

- JSON válido com **53 dicas** (`18` `used: true`, `35` `used: false`).
- Todas as 53 dicas possuem os 5 idiomas (`en`, `pt_br`, `pt_pt`, `fr`, `es`) preenchidos.
- Nenhuma dica com `used: true` foi alterada ou regredida.
- `public/content/menu.json` permaneceu inalterado.
