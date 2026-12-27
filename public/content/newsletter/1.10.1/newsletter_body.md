# GitPR 1.10.1 — What's New

## What's New in This Version

- **Native GitHub sub-issues and paginated Project board cleanup:** `gitpr -is` now links newly created issues as sub-issues of a parent issue (`--parent N|#N|URL`, including cross-repository URLs). The option is **opt-in** (`GITPR_ISSUE_SUBISSUE` / `issue.sub_issue_enabled`, exposed in `IssueApp` via the `Create as Sub-issue?` switch `#create_sub_issue` and `#parent_issue`). `remove_issue_from_projects()` paginates through `projectItems` and cleans up automated GitHub Projects v2 boards (`--remove-from-projects`, up to 2 passes with a 2.5 s delay); unsupported forges degrade with a warning.
- **Full i18n coverage guarded by AST (`v0.0.47`):** **1,896 keys** across all six dictionaries (**0 missing, 0 orphans**), with `TestDisplayedTextUsesI18n` ensuring every displayed literal routes through `__()`.
- **35 ADRs consolidated & documentation parity (`54` topics):** all ADRs were unified in chronological order under `docs/adr/0001`–`0035`, `docs/sub-issues.*` was added in 5 languages, `docs/ARCHITECTURE.*` was rewritten cleanly across all languages, and `TestDocsRelativeLinks` validates top-level relative links.
- **Release status:** `1.10.0` is live on PyPI (`81a015c`, PR #348), and `1.10.1` is prepared locally in `CHANGELOG.md` (`## [1.10.1] - 2026-12-26`).

## How to Use

Update GitPR via pip (once `1.10.1` is tagged and published, or upgrade to the latest `1.10.0` release):

```bash
pip install --upgrade gitpr-cli
```

Create an issue linked to a parent issue and remove it from automated GitHub Projects v2 boards:

```bash
gitpr -is --parent 14387 --remove-from-projects
```

Link to a parent issue in another repository using its full GitHub URL:

```bash
gitpr -is --parent https://github.com/owner/repo/issues/14387 --remove-from-projects
```

## Useful Tips

- Organizing work under a GitHub epic? `gitpr -is --parent 14387 --remove-from-projects` links your new issue as a native GitHub sub-issue (even cross-repo via a full GitHub issue URL) and removes it from automated GitHub Projects v2 Kanban boards — without rolling back the issue if either step warns.
