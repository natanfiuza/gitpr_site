# GitPR 1.10.0 — What's New

## What's New in This Version

- **Issues can be transferred across repositories:** the SCM contract gained `TransferTargetRepo`, `closing_line_for_url()`, `list_transferable_repos()`, and `transfer_issue()` — supporting GitHub via GraphQL `transferIssue` (same owner/org) and GitLab via REST `POST /projects/:id/issues/:iid/move` (Bitbucket and Azure DevOps raise `ScmNotSupportedError`). The feature is **opt-in** (`GITPR_ISSUE_TRANSFER`, default `false`; project override `issue.transfer_enabled`), displays `TransferIssueScreen` after F3, and `src/issue_autoclose/` now tracks transferred issues (`origin_repo`, closing line with full URL).
- **Retroactive issues from existing PRs (`gitpr -is --pr [N]`):** the **4th context engine** of the issue engine builds issue context from any existing PR (`build_pr_issue_context` with Map-Reduce) and introduces `PrPickerApp`, listing the 30 most recent PRs with filters by number, title, branch, and state. Generated issues stay out of `.gitpr/conf/issue.yml` (`record_in_registry=False`) and print a `📖 Learn more:` link to `docs/issue-by-pr.*`.
- **Badges migrated from shields.io to BadgeForge:** `src/branding/badge_builder.py` now generates `https://devtools.natanfiuza.dev.br/api/badges/static/GitPR/...svg?logo=gitpr`, adding the `plastic` style alongside `flat`, `flat-square`, and `for-the-badge`, with a new `_escape` (`_`→`__`, space→`_`, `/`→`%252F`). `has_badge()` still recognizes legacy shields.io markers to avoid duplicates, and the badge remains 100% local.
- **Release 1.10.0 status:** prepared in `CHANGELOG.md` (`## [1.10.0] - 2026-12-20`), with the PyPI/version bump from `1.9.0` and i18n sync (`37` new keys) queued for finalization.

## How to Use

Update GitPR via pip (once `1.10.0` is published, or check the current `1.9.0` release):

```bash
pip install --upgrade gitpr-cli
```

Generate a retroactive issue from an existing PR (interactive picker or specific PR number):

```bash
gitpr -is --pr
gitpr -is --pr 42
```

Enable post-creation issue transfer in `~/.gitpr/.env` or `.gitpr/conf/gitpr.config.yml`:

```bash
GITPR_ISSUE_TRANSFER=true gitpr -is
```

Generate or preview a BadgeForge quality badge with the new `plastic` style:

```bash
gitpr badge --style plastic
```

## Useful Tips

- In the interactive chat, F5 extracts code blocks to a patch file and F6 exports the whole session to Markdown; F7/F8 move focus between AI messages so Ctrl+Shift+S can patch any older answer, not just the last one. Memory is per-branch: switching branches gives a clean context, coming back restores the session.
