# **🚀 Project Status Report: GitPR CLI — v0.0.28 (2026-12-26)**

## **📌 Overview**

**GitPR** is an advanced CLI (Command Line Interface) tool for automating Git processes using Artificial Intelligence (Google Gemini / DeepSeek / Ollama). Its main goal is to act as a local intelligent assistant that performs Code Reviews, generates Pull Requests, semantic commit messages, audits technical debt, and injects best practices into the developer workflow (Shift Left).

**What's New in This Version (v0.0.28):**
- **Native GitHub sub-issues and paginated Project board cleanup:** `gitpr -is` can link the newly created issue as a sub-issue of a parent issue (`--parent N|#N|URL`, including from another repository). Linking is **opt-in** (`GITPR_ISSUE_SUBISSUE`, default `false`; project override `issue.sub_issue_enabled`, with `resolve_issue_subissue_enabled()`), exposed in `IssueApp` as the `Create as Sub-issue?` switch (`#create_sub_issue`) that reveals the `Parent Issue #` field (`#parent_issue`). `parse_issue_url()` (in `github_provider`, re-exported by `src.infrastructure.scm`) accepts a number, `#N` and full URLs; a parent in another repository skips `TransferIssueScreen`. `remove_issue_from_projects()` paginates over `projectItems` until `hasNextPage=false` and cleanup runs decoupled from the link, with retry (up to 2 passes, `project_cleanup_delay` of 2.5 s) to wait for GitHub Projects automation. Unsupported forges degrade with a warning, and `--parent`/`--remove-from-projects` without `-is` exit with `UsageError` (code 2).
- **i18n coverage of all displayed text:** **28 new keys** (1866 → **1896**) and `__lang_version__` **v0.0.47**. Displayed literals in `src/main.py`, `src/mcp_server.py`, `src/ui/config_app.py`, `src/ui/issue_app.py`, `src/blame_engine.py`, `sast_finding_mapper.py`, `junit_builder.py`, `bandit_bridge.py` and the SCM providers now go through `__()`; the dynamic key `__(item["status"])` left the blame engine (`ORIGIN`/`REFACTORING` remain in English as technical terms). An **AST** guard (`TestDisplayedTextUsesI18n` in `tests/test_i18n.py`) now fails the build if any displayed literal escapes i18n — **0 missing keys, 0 orphans** across all six dictionaries.
- **Previous i18n debt cleared:** the 37 missing keys and 1 orphan key from the previous report were fixed in `v0.0.46`, and `TestDocsRelativeLinks` (`tests/test_doc_links.py`) now validates all relative links across top-level documents.
- **35 ADRs consolidated into a single series:** ADRs scattered across `docs/plans/` (17), `docs/adr/` (11) and `docs/specs/issue-autoclose/adrs/` (7) became `docs/adr/0001`–`0035` in chronological order, with normalized H1 `# ADR-NNNN — <title>`, re-anchored links and updated references in `CLAUDE.md`, 5-language guides, `src/` and tests (`81a015c`).
- **Releases 1.10.0 and 1.10.1 published on PyPI:** 1.10.0 shipped in PR #348 (`81a015c`, bump + ADR consolidation), with the `v1.10.0` tag aligned at `81a015c`; 1.10.1 was generated locally (`gitpr release --version 1.10.1 --since v1.10.0`), with section `## [1.10.1] - 2026-12-26` in `CHANGELOG.md`, artifact `.gitpr/reports/release/develop_natan_20261226091153_RELEASE.md` and the `1.10.1` bump in `src/updater.py`/`CLAUDE.md`/`GEMINI.md`, and **closed the loop:** bump `9132bf5` ("chore: bump version to 1.10.1"), PR #358 merge (`fb8f1cc`), tag `v1.10.1` at `fb8f1cc` and **PyPI serves 1.10.1** (`release.yml` workflow).
- **New and rewritten documentation:** new topic [docs/sub-issues](/docs/sub-issues?lang=en) (5 languages) → **59 canonical topics** (295 files), now with **5 new topics on 27/12** (`animated-spinner`, `sast-bridges`, `secret-scanning`, `smart-cache`, `testing-and-ci`, 5 files each); [docs/ARCHITECTURE](/docs/ARCHITECTURE?lang=en) rewritten (486 lines on 24/12) and refreshed (26/12) with the same structural signature across all 5 languages, [docs/mcp-integration](/docs/mcp-integration?lang=en), [docs/skill-template](/docs/skill-template?lang=en) and [docs/gitpr-issue-option](/docs/gitpr-issue-option?lang=en) aligned to code, YAML fences closed in [docs/linter-regras-customizadas](/docs/linter-regras-customizadas?lang=en), and `ARCHITECTURE`/`skill-template` removed from `_PARITY_EXCEPTIONS`. On **28/12**, [docs/review-pr](/docs/review-pr?lang=en) was rewritten in the 5 languages (372 lines each; parity 29 headings / 106 table lines / 11 bullets / 9 code blocks) and the neighboring docs (`risk-scoring.*`, `ARCHITECTURE.*`, `baseline-suppressions.*`, `testing-and-ci.*`, `README.*`) were fixed against the code.
- **Current version:** 1.10.1 (**published on PyPI**, bump `9132bf5`, PR #358, tag `v1.10.1` at `fb8f1cc`; 1.10.0 shipped in PR #348, tag `v1.10.0` at `81a015c`)
- **Language dictionary version:** v0.0.47 (bumped from v0.0.44 → v0.0.45 → v0.0.46 → v0.0.47 in this window)
- **Hook scripts version:** v0.0.4 (unchanged)
- **Distribution:** PyPI (`pip install gitpr-cli`) — binary channel removed
- **Website:** [gitpr.natanfiuza.dev.br](https://gitpr.natanfiuza.dev.br/)
- **Repository:** [https://github.com/gitpr-cli/gitpr.git](https://github.com/gitpr-cli/gitpr.git)
- **License:** LGPL-2.1
- **Supported languages:** en_us, pt_br, pt_pt, es_es, fr_fr (5 languages, 6 dictionaries)

---

## **🏗️ Architecture and Base Libraries**

* **Language:** Python >= 3.10
* **CLI Framework:** Click (for commands, flags and terminal formatting) — **16 subcommands** ([`badge`](/docs/badge?lang=en), [`baseline`](/docs/baseline-suppressions?lang=en), [`check`](/docs/check-ci?lang=en), [`config`](/docs/config-tui?lang=en), [`demo`](/docs/demo?lang=en), [`explain`](/docs/explain-pr?lang=en), [`fix`](/docs/fix-command?lang=en), [`mentor`](/docs/mentor-mode?lang=en), [`metrics`](/docs/metricas-telemetria?lang=en), [`policy`](/docs/policy-packs?lang=en), [`release`](/docs/release-notes?lang=en), [`review-pr`](/docs/review-pr?lang=en), [`risk`](/docs/risk-scoring?lang=en), [`seed`](/docs/install-wizard?lang=en), [`split`](/docs/split-command?lang=en), [`tests`](/docs/tests-generate?lang=en)). Four of them are **groups**: `baseline` (6 subcommands), `metrics` (8), `policy` (7) and `tests` (1). **37 Click options at the root** 🆕 — `--parent` (accepts number, `#N` or URL) and `--remove-from-projects` entered alongside `-is`.
* **UI/Terminal:** Textual — TUI for interactive chat, issue editing, help screen, metrics dashboard, PR Publisher, **CommitApp** (`src/ui/commit_app.py`, 220 lines), linter errors (`LinterApp`), configuration (`ConfigApp`), the `NoticeScreen` modal, the `gitpr demo` tour (`src/ui/demo/`), the ledger migration assistant (`src/ui/metrics_migration_app.py`), `PrBaseApp` (`src/ui/pr_base_app.py`), the PR picker `PrPickerApp` (`src/ui/pr_picker_app.py`) and the issue transfer modal `TransferIssueScreen` (`src/ui/transfer_issue_screen.py`). `MetricsApp` retains the **Events** and **Charts & Trends** tabs with `1`/`2` bindings. 🆕 `ConfigApp` gained the **📚 Documentation** button per field (`#docopen_<key>` + URL `#docurl_<key>`) and `IssueApp` gained the `#create_sub_issue` switch and `#parent_issue` field.
* **Layered Architecture:** `src/domain/` (pure rules, no I/O) + `src/application/use_cases/` (orchestration, **15 use cases**) + presentation (CLI/TUI). **9 domain packages**: `baseline`, `check`, `finding`, `linter`, `mentor`, `policy`, `pr`, `risk`, `tests_generation`. Outside the domain: `src/issue_autoclose/` (issue closing flow over `ScmProvider` and the local registry), `src/project_config.py` (versioned configuration), `src/scm_settings.py` (forge and credential resolution per repository) and `src/ascii_chart.py` (pure 2D rendering, no I/O).
* **Editor Extension:** `extensions/vscode/` — thin TypeScript MCP client for **VS Code and Cursor** (Node.js 20+, `@modelcontextprotocol/sdk`, VSIX). Contains no business rules. 🆕 Localization went from four to **five bundles** (`package.nls.*` and `l10n/bundle.l10n.*`): `en`, `pt-br`, `es`, `fr` and **`pt-pt`**. Marketplace publishing remains decoupled from the package release.
* **Cryptography:** `cryptography.fernet` for local protection of API keys, GitHub tokens and SCM tokens for the forges.
* **Configuration:** `python-dotenv`, `pyyaml` (static linter and project configuration) + its own declarative schema (`src/config_schema.py`, **117 `ConfigField`** 🆕 and **18 categories**). `DEFAULT_CONFIG` is **derived** from the fields with `seeded=True` (**55 keys**) — unchanged. 🆕 The new `GITPR_ISSUE_SUBISSUE` field (like `GITPR_ISSUE_TRANSFER`) is not `seeded` (default `false`, `store=project`) and both carry `ConfigField.doc` for the documentation button. `packaging` powers the PEP 440 gate version comparison and policy pack compatibility.
* **AI Providers:** Integration via the official Google GenAI SDK, OpenAI SDK (DeepSeek) and OpenAI SDK (local Ollama). Configured defaults: `gemini-pro-latest` / `gemini-flash-lite-latest` and `deepseek-v4-pro` / `deepseek-v4-flash`. Map-Reduce limits resolved **per provider** in `src/config.py`.
* **Forge APIs:** `requests` (REST) — multi-forge abstraction in `src/infrastructure/scm/` (GitHub, GitLab, Bitbucket, Azure DevOps) + `web_links.py`; `src/github_api.py` kept as a deprecated shim. Issue transfer uses GraphQL (`transferIssue`, GitHub) and REST (`POST /projects/:id/issues/:iid/move`, GitLab); Bitbucket and Azure DevOps degrade with `ScmNotSupportedError`. 🆕 **Native sub-issues** use the GraphQL `addSubIssue` mutation (with optional `parent_repo` for cross-repo parents), `parse_issue_url()` and paginated `remove_issue_from_projects()` over `projectItems`.
* **Linter / SAST:** YAML regex + Checkstyle bridge + embedded secrets ruleset (`src/security_ruleset.py`) + 4 bridges in `src/infrastructure/linter/external/` (base + Semgrep, Gitleaks, Bandit), with a normalized model in `src/domain/linter/sast_finding_mapper.py` and the canonical finding in `src/domain/finding/`.
* **CI Infrastructure:** `src/infrastructure/ci/` — `sarif_builder.py` (SARIF 2.1.0), `junit_builder.py` (JUnit XML) and `masking.py` (credential masking before serializing any artifact).
* **Git Internals:** `src/infrastructure/git/` — `patch_applier.py`, `selective_stager.py`, `identity.py`, `risk_history_reader.py` and `test_matcher.py`.
* **Local Persistence:** `src/ledger.py` — SQLite (`~/.gitpr/metrics/telemetry.db`) with WAL, `PRAGMA user_version`, UUID keys and bundle transport. The price table lives in `src/config.py` (`DEFAULT_MODEL_PRICES`) and now accepts per-model and currency overrides.
* **Network:** `src/net.bounded_urlopen` (`UPDATE_FETCH_HARD_TIMEOUT = 3.0`) bounds the **wall clock including DNS** in the update gate. `get_issue()`/`get_default_branch()` use a **5 s** timeout (`GITPR_ISSUE_AUTOCLOSE_TIMEOUT`).
* **MCP:** [mcp](https://pypi.org/project/mcp/) >= 1.0.0 — **18 annotated tools**, **19 resources**, 7 prompts (count unchanged; in this window `src/mcp_server.py` only had displayed literals wrapped with `__()`, without changing the registry).
* **Tests:** Pytest + `unittest.mock` (**171 test modules** 🆕 — 68 at the root, 12 in `tests/application/use_cases/`, 10 in `tests/fix/`, **11 in `tests/scm/`**, 10 in `tests/infrastructure/` (baseline 1, ci 3, git 2, linter 4), 21 in `tests/domain/` (baseline 5, check 3, finding 1, linter 2, mentor 1, policy 4, pr 1, risk 2, tests_generation 2), 7 in `tests/badge/`, 6 in `tests/demo/`, 6 in `tests/split/`, 5 in `tests/issue_autoclose/`, 4 in `tests/review/`, 3 in `tests/integration/`, **8 in `tests/unit/`** —, **3554 collected scenarios** 🆕) + MCP server e2e tests via a real subprocess (JSON-RPC stdio) + real git repository fixtures (`tests/fix/`, `tests/split/`, `tests/test_full_diff_encoding.py`) + network isolation guards (`tests/demo/conftest.py`, `tests/badge/conftest.py`, `tests/integration/conftest.py`, `tests/split/conftest.py`). The extension has its own Mocha suite (7 tests against the real MCP server).
* **Packaging:** setuptools/build (PyPI) — `version = {attr = "src.updater.__version__"}`; embedded packs via `package-data`; `packaging>=23.0`. The extension is packaged separately (`vsce package`, VSIX).
* **CI/CD:** GitHub Actions — `pr-review.yml` + `action.yml` (calls `gitpr check`) + `tests.yml` (Python 3.10/3.13 matrix) + `extension.yml` (VSIX build, test and packaging; its own release on `ext-v*` and a granular per-marketplace gate) + `release.yml` (tests, tag/version verification via SSOT, sdist/wheel build, `twine check --strict`, Trusted Publishing OIDC to PyPI and GitHub Release creation on `v*` tags).

---

## **🧩 Implemented Modules and File Architecture**

### **1. Core and Git Operations (`src/core.py`)**

* **Structured Generation:** Communicates with the LLM requesting a strictly JSON response.
* **Map-Reduce (Giant Diffs):** When the diff exceeds the **provider trigger** (~90k tokens by default), it is automatically split into batches (`split_diff_into_chunks`), each part is processed (Map) and the summaries are unified (Reduce). Supports PRs, commits and Issues. The `provider`/`model` are aggregated across chunks and the `meta`/`modules` are forwarded to `log_command_metric`.
* **Per-Provider Thresholds:** `get_map_reduce_thresholds(provider)` (in `src/config.py`) resolves across three levels — `GITPR_MAP_REDUCE_MAX_TOKENS_<PROVIDER>` / `GITPR_MAP_REDUCE_MAX_PART_TOKENS_<PROVIDER>` → `GITPR_MAP_REDUCE_MAX_TOKENS` / `GITPR_MAP_REDUCE_MAX_PART_TOKENS` → defaults **90,000** (trigger) and **50,000** (batch). `_positive_int_from_raw` rejects invalid or non-positive values, and the `max_part_tokens <= max_tokens` invariant is enforced. `gitpr release` is unaffected; `src/issue_engine.py` and `src/review/remote_pr.py::_chunk_count` resolve through the same function.
* **Slicing Cascade:** `_split_giant_file` splits an individual file above the batch size at its hunks (`@@`); `_split_line_chunk` splits a monolithic hunk by lines/characters. Each sub-batch reattaches the **original header** of the file and the `# [file - part N]` marker, and the partitioner falls back to line-based splitting when the text has no `diff --git`.
* **Intermediate Pre-Reduce:** if the set of partial summaries still exceeds the trigger, `generate_pr_content` batches them up to `max_part_tokens` and reconsolidates via `call_ai_model` **before** final synthesis, aggregating telemetry metadata.
* **Local Tokenizer:** `tokenizer.json` for precise token estimation before sending to the AI.
* **Token Estimation:** Lightweight heuristic `len() // 4` via `estimate_token_count()` with a fallback to the local tokenizer.
* **Native Git Optimization:** Flags `-U1`, `-w`, `-M`, `-B` in the `get_git_diff` and `get_git_full_diff` commands.
* **`get_git_staged_diff()`:** runs `git diff --cached -U1 -w -M -B -- <SMART_EXCLUDES>` with `encoding="utf-8"`/`errors="replace"` and `stdin=DEVNULL`, returning `None` when git fails (never a disguised empty string). It is the preferred source of the commit message.
* **`get_split_diff()`:** `split`'s own diff, with `SPLIT_DIFF_ARGS` (`--binary -M -U3`), **deliberately without** reusing `get_git_diff()`.
* **Binary Hunk Guard:** every diff entry point (`get_git_diff`, `get_git_staged_diff`, `get_unstaged_diff`, `get_git_full_diff`, `current_diff`, `get_check_diff`, `tests_generate`, `risk`) applies `collapse_binary_hunks()` — hunks with contiguous runs of ≥8 `U+FFFD` (or ≥32 with density ≥10%) become `Binary files … differ`. The O(1) fast path returns the diff untouched when there is no `U+FFFD`, preserving legitimate Latin-1/Windows-1252 files.
* **Defensive Collapse in `generate_pr_content()`:** the function applies `collapse_binary_hunks(diff_text)` **before** timing and the AI call, also covering external callers that deliver the raw diff — not just the path that came from git.
* **Local Configuration Seed (`seed_project_configuration()`):** creates `.gitpr/conf/gitpr.config.yml`, `.gitpr/conf/gitpr.smart-excludes.json` and `.gitpr/skill/.gitpr.linter.yml`, returning a structured summary (`config`, `smart_excludes`, `linter`, `skills_downloaded`). It never overwrites without `force=True`.
* **Project Configuration Seed:** the root callback and `--install` call `ensure_project_config()` on every invocation inside a repository, except on help paths. `GITPR_SKIP_PROJECT_CONFIG_SEED` disables auto-seeding. 🆕 This behavior became required across all five languages by `tests/unit/test_project_config_seed_docs.py`.
* **`get_base_branch(quiet=)`:** base resolution delegates to `resolve_pull_request_base()`; `quiet` keeps the fallback warning from corrupting the TUI or the JSON-RPC stream.
* **Pre-Save (`--pre-save`):** Hidden debug flag that saves the full payload as JSON before every AI call.
* **Two-Layer Smart Excludes:** Global layer (`~/.gitpr/conf/`) + project-local (`./.gitpr/conf/`), merged at runtime. The global and local loaders were hardened against corrupted `.env` and unreadable paths.
* **Metrics with Time Tracking:** `log_command_metric()` in all flows, with `meta`, `modules` and `duration_ms`.
* **Centralized Output Resolution:** `resolve_output_path()` — defaults to `.gitpr/reports/{type}/`.
* **SCM Wizard (`run_scm_init_wizard()`)**: `gitpr --init` — detects the forge from the origin remote, requests per-forge extras, validates the token and persists **only on success**; it writes to the chosen forge's slot and only creates a project override when that forge differs from the detected one.
* **Release Skill Template (`ensure_release_skill_template()`)**: Downloads `templates/gitpr.release.*.md` on the first use of `gitpr release`.
* **Corrupted Skill Guard:** `_CORRUPTED_PR_SKILL_ARTIFACT` documents the JSON fragment that leaked into the `pt_br` template, and `get_skill_context()` removes it **in memory** when `action_type == "pr"`.
* **Shared Skill Registry:** `SKILL_FILES_BY_TYPE` / `SKILL_TYPES` / `DEFAULT_SKILL_TYPE` in `src/config.py`.
* **Review Engine with Cache Scope (`generate_pr_content`):** `cache_scope` and `store_diff`; the `cache_scope` also carries the active policy pack.
* **Co-authorship Trailer:** `COAUTHOR_TRAILER` + `append_coauthor_trailer()` — idempotent, preserves third-party trailers.
* **Hardened Git Output Capture:** the `subprocess.run` calls in `src/cache.py`, `src/core.py`, `src/issue_engine.py` and `src/main.py` that capture git output use `encoding="utf-8"` **with** `errors="replace"`.
* **Resilient `.env` Loading:** `load_dotenv()` in `core.py`, `i18n.py` and `spinner.py` runs inside `try/except`.
* **Git Failure ≠ Empty Diff:** `diff_text is None` exits with code 1; a genuinely empty diff exits **0**; in `--hook` the path is fail-open.
* **Armored Subprocesses:** `stdin=subprocess.DEVNULL` + `encoding='utf-8'`/`errors='replace'` in every `subprocess.run`; connection check via socket before network operations.
* **Documentation:** [docs/ARCHITECTURE](/docs/ARCHITECTURE?lang=en)

### **2. Global Plugin System (`src/plugins.py`)**

* **Plugin Architecture:** Loads plugins from `~/.gitpr/plugins/` applying to **all projects**.
* **Linter Plugins (`linter/`):** `.yml` files merged with the local `.gitpr.linter.yml`.
* **MCP Prompt Plugins (`prompts/`):** `.md` files that extend the system context.
* **Factory Closures:** `get_linter_plugins` and `get_prompt_plugins` isolate state between sessions.
* **`--plugins` Command:** Lists all installed global plugins with types and paths.
* **Multilingual Documentation:** `docs/plugins-system.md` in 5 languages.
* **Relationship with Policy Packs:** the pack is a **third** layer of rules — plugins belong to the machine, `.gitpr.linter.yml` belongs to the project and the pack is versioned and committed.
* **Documentation:** [docs/plugins-system](/docs/plugins-system?lang=en)

### **3. CLI Interface and Setup (`src/main.py` and `src/config.py`)**

* **Initial Setup:** Detects the first run, creates `~/.gitpr/` and interactively requests keys, preferences and language.
* **Command Routing:** Manages all flags and the **16 subcommands** — `release`, `config`, `fix`, `review-pr`, `demo`, `badge`, `split`, `tests`, `explain`, `mentor`, `metrics`, `policy`, `risk`, `baseline`, `check` and `seed`.
* **Default Behavior:** Running `gitpr` with no flags opens the PR Publisher TUI.
* **Flags (35 Click options at the root):** `-sd/--seed` seeds the project's local configuration and exits; `--close-issue`/`--no-close-issue` remain mutually exclusive, refused with exit code 1 before any prompt or write, with the rule that `-h` wins the conflict. The others (`--mentor`, `--explain`, `--init`, `--no-suggest-reviewers`, `--no-publish`, `--no-edit`, `--base <branch>`, `--plugins`, `--status`, `--no-unstaged-check`, `--linter-setup`, `--version` etc.) remain unchanged.
* **🆕 `--pr` Flag (retroactive issue):** `--pr` is `type=int, is_flag=False, flag_value=0, default=None`. Validations run **early** in `src/main.py`: requires `-is`, rejects negative numbers, is mutually exclusive with `--history`/`--blame` and skips the unstaged files check. Without a number (`gitpr -is --pr`), opens `PrPickerApp`; with a number, fetches the PR directly. A forge without `supports_reviewable_diff` (Azure) or raising `ScmNotSupportedError` degrades cleanly. `HELP_MAP["pr"]` points to `docs/issue-by-pr`.
* **`-c`/`--commit` branch:** `--hook` → silent, merge-aware behavior; without a hook → `CommitApp`. The hook-less path requires a TTY: routing checks `_may_ask_the_user()` and, in a script/CI/pipe, falls back to the console flow.
* **Issue Closing Flow:** `_prepare_close_issue(flags, base, may_ask)` runs **before** the Stage Selector, reuses the resolved SCM context and returns the decision (closing line + issue) plus the registry entry. The line enters `insert_close_line(pr_desc_body, decision)` at the single body-assembly point. `_publish_pr_directly` returns a **bool** so the registry entry is only cleared after a real publication (ADR-007).
* **PR Base Resolution:** the `--base` branch goes through `_resolve_pr_target()`, which repairs a stale value from the project file when the run is interactive and, outside it, reports the refusal. The `.gitpr/conf/gitpr.config.yml` file is seeded on every invocation inside a repository, except on help paths.
* **Update Gate in Subcommands:** the gate runs before the `return`, conditioned on `may_ask and not update and not help_flag and not _subcommand_help_in_argv()`. `_may_ask_the_user()` requires a **TTY on both ends** — CI, pipes, cron, hooks and the MCP server stay free.
* **`-h` Before the Subcommand Fixed:** `_subcommand_help_in_argv()` scans the raw `argv` and handles the `gitpr -h config` case, which previously opened the configuration TUI instead of the help. Covered by `tests/test_cli_help.py`.
* **`check` Subcommand — 8 options:** `--base <ref>`, `--format sarif|json|junit`, `-o/--output <path>`, `--fail-on …`, `--no-ia`, `--ia-only-high-risk`, `--baseline <path>` and `--policy <name>@<version>`.
* **`seed` Subcommand — 2 options:** `--force/-f` (overwrites existing files) and `--all/-a` (also downloads all AI skills).
* **`baseline` Group — 6 subcommands:** `create`, `show`, `validate`, `update`, `suppress` and `unsuppress`.
* **`policy` Group — 7 subcommands:** `list`, `show`, `validate`, `use`, `off`, `install` and `init`.
* **`metrics` Group — 8 subcommands:** `export`, `bundle`, `merge`, `dashboard`, `migrate`, `prune`, `purge` and the hidden `hook-event`.
* **`risk` Subcommand — 4 options:** `--file`, `--format text|json`, `--base`, `--no-history`.
* **`mentor` Subcommand — 2 options:** `--finding`, `--provider`.
* **Derived `DEFAULT_CONFIG`:** `src/config.py` imports `DEFAULT_CONFIG` from `src/config_schema.py`, built as `{field.key: field.default for field in FIELDS if field.seeded}` — **55 keys** (recount in this window; the previous figure of 56 was inflated).
* **Map-Reduce Limits in the Schema:** six fields `GITPR_MAP_REDUCE_MAX_TOKENS_{GEMINI,DEEPSEEK,OLLAMA}` and `GITPR_MAP_REDUCE_MAX_PART_TOKENS_{GEMINI,DEEPSEEK,OLLAMA}` in category `ai`, filtered by `show_if` on the active provider. They are **env-first**.
* **Prices and Currency in the Schema:** `GITPR_METRICS_CURRENCY` (default `USD`) and the eight `GITPR_METRICS_PRICE_<MODEL>_{INPUT,OUTPUT}` fields, all with `KIND_FLOAT` and an empty default.
* **Environment Variables:** the four `GITPR_BASELINE_*`, the two mentor ones, the two policy ones and `GITPR_RISK_INCLUDE_IN_REVIEW`. **Outside `DEFAULT_CONFIG`:** the six `GITPR_MAP_REDUCE_*`, `GITPR_METRICS_PRICE_<MODEL>_INPUT`/`_OUTPUT`, `GITPR_METRICS_CURRENCY`, the **9 `GITPR_CHECK_*`**, `GITPR_SKIP_UPDATE_CHECK`, `GITPR_ISSUE_AUTOCLOSE`, `GITPR_ISSUE_AUTOCLOSE_TIMEOUT`, 🆕 `GITPR_ISSUE_TRANSFER` (default `false`, `store=project`, non-seeded) and `GITPR_SKIP_PROJECT_CONFIG_SEED`.
* **Contextual Help:** `gitpr -h --explain` renders; `HELP_MAP["explain"]` and `HELP_PRIORITY["explain"]` point to `docs/explain-pr`, and `gitpr tests`/`gitpr tests generate` have their own `epilog=`. `HELP_MAP` includes `seed` and the `close_issue`/`no_close_issue` links point to `docs/issue-autoclose`.
* **`.env` Write Layer:** `read_env_file_values()` reads **only the file** via `dotenv_values`; `save_config_values()` with `set_key`; `remove_config_value()` with `unset_key`.
* **Baseline Gate in the Flow:** `main.py` resolves the baseline gate before lint, review, full review, file audit, remote review and risk.
* **Direct Publication Refactored:** `_publish_pr_directly` (`--no-edit`) delegates to the **`publish_pull_request_use_case`** — the same path as the `publish_pull_request` MCP tool — and returns whether the forge created the PR.
* **Documentation:** [docs/readme](/docs/readme?lang=en)

### **4. PR Publisher TUI (`src/ui/pr_publish_app.py` and `src/ui/pr_publish_help.py`)**

* **Complete Interactive Interface:** TUI to review, edit and publish Pull Requests straight from the terminal.
* **7 Modal Screens:** `StageFilesScreen`, `CommitConfirmScreen`, `CommitProgressScreen`, `CommitMessageScreen`, `LinterErrorScreen`, `ErrorScreen` and `NoticeScreen`.
* **Three of Them Also Serve the Commit:** `StageFilesScreen`, `CommitMessageScreen` and `CommitProgressScreen` are imported by `CommitApp` — no widget was duplicated, and the `_with_suppressed_stdout` helper is shared too.
* **`body_published` Distinguishes Creating from Opening:** `PrPublishApp` marks when the body was actually created/updated on the forge, not merely when an existing PR was opened. That is the signal that allows clearing the issue registry entry only after a real publication.
* **Badge in the PR Body:** `attach_pr_badge()` runs in `src/main.py` right after `pr_data` is complete — **single injection point**.
* **`_attach_reviewers` with resolution:** Resolves what the user typed **before** sending, reports what was dropped and, on a batch `422`, **retries one by one**. When a third-party provider follows the legacy contract and returns `None` on read-back, the log says `(no read-back)` instead of `attached None`.
* **Suggested Reviewers:** Queries the forge for suggested reviewers; `_reviewer_suggestion_view()` builds `resolutions` via `resolve_candidates`.
* **Bindings:** F1 (Help), F2 (Save local .md), F3 (Publish via forge), Esc (Quit).
* **Auto-Commit Flow:** Linter → AI message → confirmation → commit → push → publish PR.
* **Merge Progress Modal:** `CommitProgressScreen` with an optional `title` and `mark_finished(show_close=False)`; success displays `✅ PR #N merged successfully!`, conflicts and unexpected errors go through `_on_merge_failure`.
* **Existing PR Handling / Auto-Upstream / Merge Flow** — unchanged (`GITPR_AUTO_MERGE`).
* **Documentation:** [docs/pull-request-publication](/docs/pull-request-publication?lang=en)

### **5. GitHub API Module (`src/github_api.py`)**

* **Deprecated Shim:** `create_pull_request()`, `update_pull_request()`, `merge_pull_request()` and the other functions delegate to `src/infrastructure/scm/github_provider.py`; it emits a `DeprecationWarning` and keeps the legacy `(ok, data, status)` tuples — no new code may import it.
* **Documentation:** [docs/scm-multiforge](/docs/scm-multiforge?lang=en)

### **6. Static Analysis Engine / Linter (`src/linter_engine.py`)**

* **Offline Linter:** Statically analyzes the added (`+`) lines in the diff without spending AI quotas.
* **YAML Rules:** Reads `.gitpr.linter.yml` (created via `--skill` or `gitpr seed`).
* **Linter Plugins:** Additional rules from `~/.gitpr/plugins/linter/*.yml`.
* **Extension Wildcard:** `extensions: ["*"]` means **every** file, including those without a suffix and dotfiles.
* **Built-in Secrets Ruleset:** `load_linter_rules()` merges `src/security_ruleset.py` **after** the project rules and the plugins. Seven rules, all `extensions: ["*"]`: five `error` and two `warning`. The alert **never echoes the value**.
* **Policy Pack Layer:** `load_linter_rules()` applies the layered merge of the active pack and **overrides severities**.
* **Structured Findings (`findings_out`):** beyond the alert strings, the engine returns the normalized findings of the canonical type `src/domain/finding/`.
* **Opt-In SAST Bridges:** Semgrep, Gitleaks and Bandit run on the whole-file path **and** on the diff path, with `[Gitleaks + Regex]` dedup, value masking (`AKIA****`) and a warning when the tool is enabled but not on `PATH`.
* **`skip_external`:** `parse_diff_and_lint(..., skip_external=True)` in the remote flow.
* **Consolidated Report:** `generate_linter_report_content()` consolidates regex + external errors into `.gitpr/reports/linter/` — generated only when there are violations.
* **Baseline-aware:** alerts are annotated with the baseline status before they become a report.
* **Documentation:** [docs/github-ci-linter](/docs/github-ci-linter?lang=en)

### **7. Security and Authentication (`src/security.py`, `src/scm_settings.py`, `src/tui_issue.py`)**

* **Cryptography:** Generates the `secret.key` master key in `~/.gitpr/`.
* **Token Protection:** `encrypt_data`/`decrypt_data` for AI keys and for **each** forge's token (one slot per SCM provider).
* **Per-Forge Credential:** a GitLab token never answers for a GitHub repository. The raw `GITPR_SCM_TOKEN` remains the **single** global CI/CD override and is tried first on every forge.
* **Multi-Forge Validation:** `validate_or_request_scm_token(provider, repo_display, allow_prompt=True)` — 401 → reauthentication loop preserving the draft. `allow_prompt=False` (hooks, MCP, CI) never asks, never deletes the stored token and returns the "run `gitpr --init`" instruction.
* **Secrets in the Configuration TUI:** `KIND_SECRET` fields are edited masked, **never** display the value in the clear and are encrypted with Fernet before writing.
* **Secrets Scanning in the Flow:** The linter — which runs in the pre-commit hook — is a credential gate with identical rules on every machine.
* **Masking in CI:** `src/infrastructure/ci/masking.py` removes private keys, AWS access key ID/secret, GitHub, Google, OpenAI and Slack tokens, `Bearer`, basic-auth in URLs and generic password assignments **before** the artifact is serialized. The extension has a TypeScript mirror (`masking.ts`).
* **Documentation:** [docs/github-pat-integration](/docs/github-pat-integration?lang=en)

### **8. Auto-Updater (`src/updater.py`)**

* **PyPI as the Single Source:** `get_latest_remote_version()` queries `https://pypi.org/pypi/gitpr-cli/json` and writes the cache. It accepts `force=True`, used by `--update` to **always** go to the network.
* **Rolling 1-Hour Window (`UPDATE_CACHE_TTL_SECONDS = 3600`):** the document is `{"checked_at": <ISO>, "version": ...}`; `_cache_is_fresh()` accepts an age in `[0, 3600)` seconds.
* **Validation on Read:** a real `dict`, a parseable timestamp, a non-empty string version. A timestamp **in the future** counts as expired, and the legacy format with `date` is treated as expired and rewritten.
* **Atomic Write:** `tempfile.NamedTemporaryFile` in the same directory + `os.replace`, with cleanup of the temporary file on failure.
* **Hardened Fetch (`bounded_urlopen`):** a non-JSON body and a payload without a version are **rejected before entering the cache**. A 3 s wall-clock ceiling, DNS included.
* **PEP 440 Comparison:** `_coerce_version()` uses `packaging.version.Version`, tolerating the leading `v` and PEP 440 suffixes; `parse_version()` keeps the tuple contract for external callers. `_is_newer()` **ignores a remote pre-release** on a stable installation and treats an unreadable version on either side as unknown.
* **Mandatory Gate (`enforce_update_required()`):** Returns `True` (after printing both versions and the pip command) when the published version is newer; `False` when it is up to date, when the remote version is **unknown (offline)** or when the check is disabled.
* **Strict Escape Hatch Semantics:** `GITPR_SKIP_UPDATE_CHECK` is parsed against `_SKIP_TRUTHY_VALUES` (`1`, `true`, `yes`, `on`, `y`), formalized in [ADR-0034](docs/adr/0034-strict-boolean-update-check-migration.md), and `tests/unit/test_auto_update_docs_parity.py` locks the notice across all five languages.
* **`check_and_update()`:** Only queries and **informs**, never installs.
* **Centralized Versioning:** `__version__` (**1.10.1**, committed in `9132bf5` and published on PyPI — tag `v1.10.1` at `fb8f1cc`, PR #358), `__lang_version__` (**v0.0.47**), `__scripts_version__` (**v0.0.4**), `SMART_EXCLUDES_VERSION`, `THINKING_WORDS_VERSION`, `LINTER_PRESETS_VERSION`. The package SSOT is an explicit contract ([ADR-0019](docs/adr/0019-canonical-package-version-ssot.md)).
* **✅ Release status — 1.10.1 published on PyPI:** PyPI serves **1.10.1**; `CHANGELOG.md` has `## [1.10.1] - 2026-12-26` (generated by `gitpr release --version 1.10.1 --since v1.10.0`, with artifact `.gitpr/reports/release/develop_natan_20261226091153_RELEASE.md`) and `## [1.10.0] - 2026-12-20` (`7e6697e`). The 1.10.1 bump (`src/updater.py`, `CLAUDE.md`, `GEMINI.md`) was committed in `9132bf5` ("chore: bump version to 1.10.1"), merged in PR #358 (`fb8f1cc`, 2026-12-26) and the `v1.10.1` tag points to `fb8f1cc`; the `v1.10.0` tag is aligned at `81a015c` (1.10.0 bump + ADR consolidation, PR #348), `v1.9.0` remains at `3bb8ec6` and `v1.8.0` at `6cc0508`. ⚠️ The `v1.7.0` tag still points to `b2688c4` (pre-bump, `__version__` 1.6.0) — inherited pending item, still open.
* **✅ SSOT Consistency restored:** `CLAUDE.md` and `GEMINI.md` were aligned to **1.10.0** in `81a015c` and to **1.10.1** in commit `9132bf5` alongside `src/updater.py`; `tests/unit/test_version_consistency.py` passes all 5 scenarios (1.10.1 bump verification).
* **Documentation:** [docs/auto-update](/docs/auto-update?lang=en)

### **9. Interactive Chat Interface (`src/ui/chat_app.py`)**

* **Complete TUI:** Message history, multi-line input, status bar with visible bindings. `ENABLE_COMMAND_PALETTE = False`.
* **Per-Branch Memory (`src/chat_memory.py`):** History persisted per branch, with continuity between sessions.
* **Slash Commands:** `/explain`, `/tests`, `/optimize`, `/clear`. `/tests` (and the localized aliases) delegates to the **same use case** the CLI uses.
* **Auto-Patching (F5), Diff Refresh (F2), Session Export (F6).**
* **Shared Extractor:** F5 and `ctrl+s` call `patch_extractor.extract_code_blocks()` — identical visible behavior, with no duplicated logic.
* **Genuinely Localized Help:** `ChatHelpScreen` assembles each line via `__()`. Help links go through `doc_url()`, with the site's `?lang=` contract (`es_es`→`es`, `fr_fr`→`fr`) — formalized in [ADR-0030](docs/adr/0030-documentation-site-language-fallback.md).
* **Documentation:** [docs/chat-interativo](/docs/chat-interativo?lang=en)

### **10. Internationalization — i18n (`src/i18n.py`)**

* **Laravel-Inspired System:** `__()` function with named placeholders (`{count}`, `{file}`, etc.).
* **Automatic Detection:** Detects the OS language on first run and saves it to `GITPR_LANG`; the profile directory is created **before** persisting.
* **5 Languages, 6 Dictionaries:** en_us (default/fallback), pt_br, pt_pt, es/es_es, fr/fr_fr.
* **Versioned Files:** `__lang_version__` (**v0.0.47**) controls package updates (`langs/*.json`) — bumped from v0.0.44 → v0.0.45 → v0.0.46 → v0.0.47 in this window.
* **✅ Key coverage:** the **six** files have **1896 keys** each, with **0 missing and 0 orphans**. 🆕 `tests/test_i18n.py` increased to **27 scenarios**, including the AST guard `TestDisplayedTextUsesI18n`.
* **✅ Previous i18n debt cleared (v0.0.46):** the **37 missing keys** used by the code in `a68aa7d`/`86af6ed` and the **1 orphan key** in `pt_br.json` were fixed across all six dictionaries, along with the new keys for the sub-issues feature (`__lang_version__` v0.0.46).
* **🆕 Display coverage (v0.0.47):** **28 new keys** (1866 → 1896) for displayed literals that still escaped `__()` — SCM error messages, `IssueApp` subtitle, `config` counter, CSV/JSON/policy/score lines in `main.py`, Gitleaks/Bandit suffixes, JUnit messages and MCP metadata. The dynamic key `__(item["status"])` left `blame_engine` (`ORIGIN`/`REFACTORING` remain in English); three technical identity keys (`CSV: {path}`, `JSON: {path}`, `Plugin: {name}`) entered the `ALLOWED_DISPLAY_LITERALS` allowlist, and the removed `Score:` key gave way to `| Score: {score}/100 (v{version})`. The **AST** guard fails if any displayed literal in `DISPLAY_SINKS`/`MCP_DECORATORS` does not go through `__()`. PR_DESC: `.gitpr/reports/pr_desc/develop_natan_20261226085623_PR_DESC.md` (close #354).
* **Environment Snapshot (`AMBIENT_ENV_KEYS`):** `frozenset(os.environ)` captured **immediately before** the module-level `load_dotenv()`.
* **Cache with Language Indexing:** Cached AI responses include the current language in the MD5 keying.
* **Translation Source in Lockstep:** a new key must exist in the code, in `langs/pt_br.json` (master list), in the FR/ES dicts of `scripts/sync_all_langs.py` and in the curated values of `scripts/fix_mangled_i18n_keys.py`; the extractor uses **AST**.
* **Documentation:** [docs/i18n_explanation](/docs/i18n_explanation?lang=en)

### **11. Animated Spinner (`src/spinner.py`)**

* **Braille + Thinking Words:** Background thread during AI calls with braille characters and "thinking" words.
* **264/263 entries per language:** the English list (`templates/gitpr.thinking-words.md`) has 264 words and the four translations have 263 (EN has the extra word `Wibbling`). `_load_thinking_words()` / `reload_thinking_words()` accept `force=`.
* **The Commit TUI Does Not Use the Spinner:** the TUI shows `CommitProgressScreen` with its own animated bar, and the AI call runs in a daemon `threading.Thread`. In `--hook` the classic spinner remains the only feedback.
* **Hardened `.env` Loading:** a read failure does not prevent the spinner from starting.
* **Documented in 5 languages:** [docs/animated-spinner](/docs/animated-spinner?lang=en) (5 files), with links in the README and in [docs/version-markers](/docs/version-markers?lang=en) (OTA features).
* **Documentation:** [docs/animated-spinner](/docs/animated-spinner?lang=en)

### **12. AI Providers (`src/ai_providers.py`)**

* **3 Supported Providers:** Google Gemini, DeepSeek and Ollama (local), with a primary/secondary per provider.
* **JSON Mode & Deterministic Parameters:** `temperature=0.0` and `top_p=0.1`; automatic fallback between configured providers.
* **AI Timeout:** default of **180s** (`GITPR_AI_TIMEOUT`).
* **Per-Provider Context Limits:** Map-Reduce reads each provider's dedicated ceiling and falls back to the generic one. The trigger and batch size are resolved **before** the first call, and pre-reduce uses the exact same batch size. 🆕 The cost and latency of this path became documented in `docs/metricas-telemetria.*`.
* **Calls with `quiet`:** release and the new features forward `quiet` down to the AI layer, so the spinner never corrupts a `--format json` output.
* **One Call at a Time, with Cache:** mentor and explain reuse the MD5 cache per prompt.
* **Already-Parsed Payload:** `parse_explain_payload()` and `generate_test_file` accept the **dict** the provider delivers, with a fallback to the raw JSON string (old cache responses).
* **Stdout Suppression in Commit:** `_generate_commit_msg()` redirects `sys.stdout` to `os.devnull` during the call, restoring it in `finally`.
* **Documentation:** [docs/providers-ia](/docs/providers-ia?lang=en)

### **13. Smart Cache (`src/cache.py`)**

* **MD5 + Metadata:** Keying by MD5 hash of the diff and prompt, with language indexing.
* **Last Review Selection (`resolve_last_review()`):** Picks the **newest** `review`/`fullreview` record for a repo+branch pair — it is the entry point of `gitpr fix` and of `gitpr mentor`.
* **Reviewed Diff (`reviewed_diff`):** Field at the top of the record that stores the diff that was actually reviewed.
* **Telemetry and Duration:** Persistence of `duration_ms` and `meta_raw`. Release now keys the cache by declared language, so changing the skill's language generates a new section instead of reusing the old one.
* **Dashboard Reading:** `scan_cache_files_for_dashboard()` is a **pre-migration bridge**.
* **Effect of Skill Sanitization:** since `get_skill_context()` removes the corrupted fragment from the PR prompt, the MD5 key changes and old contaminated responses are no longer reused.
* **`git config` Decoded Safely:** the `user.name`/`user.email` reads use `encoding="utf-8"` + `errors="replace"`.
* **The Commit Reuses the Cache:** the TUI calls `generate_pr_content("commit", "commit", diff_text, provider)`, so the same message for the same diff does not trigger a second AI call.
* **Documented in 5 languages:** [docs/smart-cache](/docs/smart-cache?lang=en) (5 files), with links in the README.
* **Documentation:** [docs/smart-cache](/docs/smart-cache?lang=en)

### **14. Issue Engine and TUI (`src/issue_engine.py`, `src/tui_issue.py`, `src/ui/issue_app.py`, `src/ui/pr_picker_app.py`, `src/ui/transfer_issue_screen.py`)**

* **4 Context Engines:** Current diff, branch history (`-ht`), Blame archaeology (`-b`) and 🆕 **existing PR** (`--pr [N]`), which generates a retroactive issue from the title, description and diff of an already open or merged PR.
* **🆕 Retroactive Issues from PR (`gitpr -is --pr [N]`):** `PullRequestResult` gained optional `title`/`description`, populated across all four providers (`body` on GitHub, `description` on the others; GitHub also now returns dates). `build_pr_issue_context(pr, pr_diff)` in `src/issue_engine.py` builds the context with `context_type="pr"`, participating in Map-Reduce. Without a number, `PrPickerApp` (`src/ui/pr_picker_app.py`) lists the **30 most recent PRs** (`state="all"`, newest-first) and filters by `#number`, title, branch and state (all/open/merged/closed); Enter selects, Esc exits. Validated early in `src/main.py` (`--pr` requires `-is`, no negative number, exclusive with `--history`/`--blame`).
* **🆕 `record_in_registry=False`:** the retroactively generated issue is not recorded in `.gitpr/conf/issue.yml` — it already exists in the forge's history and must not become a candidate for automatic closing.
* **🆕 "Learn more" link on creation:** `IssueApp` accepts `learn_more_doc: str | None = None` and, in `--pr` mode, appends `📖 Learn more: {doc_url}` to the final message (reusing the existing `Learn more:` key and `get_doc_url()`); `--pr` passes `learn_more_doc="issue-by-pr.md"`.
* **🆕 Issue Transfer after F3:** when `issue.transfer_enabled` (project file) or `GITPR_ISSUE_TRANSFER` (env, default `false`; precedence project → env) is enabled, creation opens the `TransferIssueScreen` modal (`src/ui/transfer_issue_screen.py`), with a `Select` that marks same-owner repositories with `★` and has "Do not transfer" as the default option. Bitbucket and Azure DevOps raise `ScmNotSupportedError` and creation degrades safely.
* **🆕 Native sub-issue on creation (opt-in):** with `issue.sub_issue_enabled`/`GITPR_ISSUE_SUBISSUE` enabled (default `false`; see section 48), `IssueApp` shows the **Create as Sub-issue?** switch (`#create_sub_issue`, off by default) that reveals the **Parent Issue #** field (`#parent_issue`). With the switch on and a missing/invalid parent, the issue is created without the link and with the warning "⚠️ Sub-issue requested, but the parent issue number is missing or invalid; the issue was created without the link." `--parent N` turns the switch on and pre-fills the field even when the config is off.
* **🆕 Parent by number, `#N` or URL:** `_parse_parent_value` accepts a number, `#N` or URL `https://github.com/owner/repo/issues/N`; a URL of the repository itself is normalized to the same-repo flow (`_normalize_parent_repo`), and a valid parent from **another repository** is loaded into `_pending_parent_repo`. In that case, `TransferIssueScreen` is **not** opened (even if the link fails) and messages display the parent as `owner/repo#N`.
* **🆕 Sub-issue CLI wiring:** `--parent` is now `type=str` (accepts number or URL) and `--remove-from-projects` is a flag; using either without `-is` raises `click.UsageError` (exit code 2). `HELP_MAP["parent"]` and `HELP_PRIORITY` now document the flag.
* **Multi-Forge Publishing:** F3 creates the issue on the forge **resolved for the repository** via `provider.create_issue` — Azure DevOps raises `ScmNotSupportedError`.
* **Map-Reduce for Issues:** Context above the provider trigger is split and unified via the same `get_map_reduce_thresholds()` as the PR flow.
* **401 Handling:** Reauthentication signaling without closing the application.
* **`git remote -v` Decoded Safely:** the call uses `encoding="utf-8"` + `errors="replace"`.
* **Provider-Agnostic Registry:** after a successful creation on any supported forge, `register_created_issue()` writes the number **and provider** to `.gitpr/conf/issue.yml`. Bookkeeping failures are swallowed — a local problem never turns a successful creation into an error — and the first write adds the file to `.gitignore`.
* **Per-Forge Metric:** the creation event is derived dynamically (`issue:<provider>_create`) instead of being fixed to GitHub.
* **Documentation:** [docs/gitpr-issue-option](/docs/gitpr-issue-option?lang=en)

### **15. Code Archaeologist (`src/blame_engine.py`)**

* **Git Blame + AI:** Tracks evolution and historical authorship with commit classification (`ORIGIN` vs `REFACTORING`).
* **Blame Metrics:** Events via `log_blame_metric()` with depth and number of commits analyzed.
* **It now also feeds risk:** the score's history reader (`risk_history_reader.py`) uses the same 90-day window and classifies bugs/reverts by pattern, without calling the AI.
* **Feeds Reviewer Suggestions:** a PR's blame analysis classifies files into `files_with_blame`/`files_without_blame`, consumed by section 27's summary.
* **Documentation:** [docs/blame-arqueologo](/docs/blame-arqueologo?lang=en)

### **16. MCP Server and Direct CLI Invocation (`src/mcp_server.py`)**

* **18 Annotated MCP Tools:** `get_git_context`, `analyze_diff`, `list_unstaged_files`, `analyze_unstaged_diff`, `get_full_diff`, `generate_commit_message`, `review_code`, `full_review`, `generate_pr_description`, `run_linter`, `analyze_blame`, `generate_issue`, `list_fix_candidates`, `review_remote_pr`, `get_baseline_status`, `get_usage_metrics`, `run_check` and `publish_pull_request`.
* **🆕 Complete `--install` Message:** `_install_for_editor` now lists `vscode, cursor, claude-code, claude, zed, auto` in the unknown-editor error — previously it omitted `claude-code`, an option that the CLI itself accepts. All six `langs/` translations were synchronized and `test_install_for_unknown_editor_lists_all_valid_options` locks the list.
* **Opt-In Parameters in the Contract:** `review_code` and `full_review` accept `mentor: bool = False`; `generate_pr_description` accepts `explain: bool = False`. They are **purely per parameter** — they never OR with the `.env` defaults.
* **19 Resources + 7 Templated Prompts:** `skill://list` + `skill://{pr,commit,review,filereview,issue,blame,release,fix}` + `linter://config` + `baseline://summary` + `prompt://list` + 7 prompts.
* **Aligned Skill Registry:** `mcp_server.SKILL_FILES` has **11 entries** (`tests`, `explain` and `mentor` included); `TestSkillRegistryAgreement` passes.
* **Direct CLI Invocation:** `gitpr-mcp --tool <name> [--tool-args '<json>']` invokes any tool without starting the stdio server; `gitpr-mcp --list` prints the full registry as JSON.
* **Real Stdout Isolation:** `_write_real_stdout()` writes to the original `sys.__stdout__`, with a fallback to `buffer` or re-encoding with `errors='replace'` on legacy Windows code pages.
* **Event Loop Offload:** the `_offload` decorator (`anyio.to_thread.run_sync`) on every tool — decorator order matters (`@mcp.tool` **above** `@_offload`).
* **Failures as Structured Error:** tools return failure **as data** instead of raising.
* **`get_usage_metrics` with Charts:** the payload includes `token_trend` (window of up to 14 days) and `latency` (mean/median/P95) — the same numbers as the CLI and the dashboard, now also displayed in ASCII in the TUI.
* **Credential per Repository:** every SCM resolution goes through `src.scm_settings`; without a token, the tool responds with the fixing command (`gitpr --init`) instead of trying to ask — a tool call cannot stop and wait for the user.
* **MCP Metrics:** `run_check` and `publish_pull_request` write local rows (`mcp:check`, `mcp:publish_pr`).
* **The MCP server is never blocked by the gate:** `--mcp`/`gitpr-mcp` has been on the exemption list since the gate's first version.
* **Documentation:** [docs/mcp-integration](/docs/mcp-integration?lang=en)

### **17. Metrics Dashboard TUI (`src/ui/metrics_app.py`)**

* **Repository Scope:** `📁 Repository: owner/repo` label and strict filtering by project.
* **Asynchronous Scan with Overlay:** background worker thread with `ProgressBar`; the tests await `workers.wait_for_complete()` before asserting.
* **Two Tabs:** `MetricsApp` was reorganized into `TabbedContent` with **Events** (the existing textual sections) and **Charts & Trends** (the latency and token panels). The `1` and `2` bindings and `action_switch_tab` jump between them.
* **ASCII Chart Engine (`src/ascii_chart.py`):** pure functions, no Textual and no new dependencies — `render_vertical_histogram` (latency histogram with Y ticks, full/half block bars, count and percentage per bucket), `render_token_timeseries` (daily series with date labels, compact tokens and an optional sparkline) and `render_empty_card` (framed empty state), plus the formatters `_fmt_tokens` (`1.2M`/`45.0k`) and `_duration_ms_label` (`ms`/`s`/`min`).
* **A Single Read Pass:** `_load_sections` returns `(rendered_sections, chart_data)`, capturing the raw `latency` and `token_trend` payloads while rendering the textual sections — with no second query to the ledger. `_finish_scan` propagates `chart_data` to `_render_sections`, with a fallback that re-queries the reports when the data is missing.
* **Instructional Empty State:** with no ledger, the charts tab shows a card pointing to `gitpr metrics migrate` instead of an empty panel.
* **Ledger Reading:** the dashboard queries `telemetry.db` on the worker thread, rendering the sections (cost, quality, modules, providers, cycle) from the same renderers the CLI uses.
* **Migration Assistant (`src/ui/metrics_migration_app.py`):** offers to import the legacy files, import **and** rebuild from the AI cache, or "not now".
* **Untracked Export Artifacts:** `.gitignore` is the single source about `.gitpr/metrics/export/`.
* **Synchronized Documentation:** the **Charts & Trends** tab, latency histogram and token series are described across all **five languages** of `docs/metricas-telemetria.*`.
* **Tests:** `tests/test_ascii_chart.py` (**9 scenarios**) covers formatters, empty states, populated histogram/series, tab composition and tab switching.
* **Documentation:** [docs/metricas-telemetria](/docs/metricas-telemetria?lang=en)

### **18. Metrics and Telemetry System (`src/metrics.py`)**

* **Per-Repository Scope:** All events indexed by `repo_name`, resolved by `src/infrastructure/git/identity.py`.
* **Hook, Linter and Blame Events:** `log_hook_event()`, `log_linter_metric()`, `log_blame_metric()`. `gitpr check` writes `command="check"` with `findings_total`/`findings_errors` and the exit code.
* **`issue_autoclose` Event:** one line per closing decision, with `asked`, `accepted` and `skipped_reason` in the `meta`.
* **Token Trend (`TOKEN_TREND_MAX_DAYS = 14`):** a continuous daily series (days without usage enter as zero) with a sparkline and horizontal bars per day; it picks the side (input/output) with more movement.
* **Latency Histogram:** distribution by buckets with **mean, median and P95**; events without a measured duration are left out so they neither pull the statistics toward zero nor inflate the `< 1s` bucket.
* **`duration_ms` is no longer lost:** the ledger uses `meta["duration_ms"]` as a fallback before writing `0`.
* **Configurable Cost per Model:** `DEFAULT_MODEL_PRICES` (in `src/config.py`) prices the four models and the aliases `gemini-pro-latest` (**1.25 / 10.00** per 1M tokens) and `gemini-flash-lite-latest` (**0.10 / 0.40**). The `GITPR_METRICS_PRICE_<MODEL>_INPUT`/`_OUTPUT` overrides still beat the table; **both rates are mandatory**.
* **Configurable Currency:** `GITPR_METRICS_CURRENCY` (default `USD`) labels the total and, when it is not USD, discards the embedded table instead of mislabeling a dollar price. A total that leaves models out still reads `Total (partial)`.
* **🆕 Map-Reduce Documented:** all five languages of `docs/metricas-telemetria.*` now explain the cost and latency impact of `GITPR_MAP_REDUCE_MAX_TOKENS` / `GITPR_MAP_REDUCE_MAX_PART_TOKENS` (and the per-provider variants), including the `map_reduce`/`chunks_count`/`duration_ms` columns; [ADR-0035](docs/adr/0035-map-reduce-per-provider-token-partitioning.md) references metrics.
* **Export and Cleanup:** `gitpr metrics export` (CSV/JSON), `prune`, `purge` with interactive confirmation, `bundle`/`merge` to transport and merge windows.
* **Interactive Commit Also Measures:** the `commit` path keeps recording the command line with `meta` and `modules`.
* **Documentation:** [docs/metricas-telemetria](/docs/metricas-telemetria?lang=en)

### **19. Git Hooks Language Synchronization**

* **Independent Versioning:** `__scripts_version__` (**v0.0.4**, unchanged).
* **Templates rewritten in the v0.0.17 window:** `post-checkout`, `post-merge` and `pre-push` call `gitpr --quiet metrics hook-event <name>`, guarded by `command -v gitpr` and `|| true`.
* **Suffix Mapping (`HOOK_SCRIPT_SUFFIXES`):** UI codes (`es_es`, `fr_fr`) translated to the published suffixes (`.es`, `.fr`).
* **Choice vs. State (`SCRIPTS_LANG` / `SCRIPTS_INSTALLED_LANG`):** Allows **detecting a language switch**.
* **`effective_hook_lang()`:** Resolves the effective language; `--lang` is no longer discarded on that path.
* **Merge-Source Skip:** `prepare-commit-msg` skips the `message|merge|squash|commit` sources.
* **`prepare-commit-msg` Remains Non-Interactive:** the hook runs with `--hook`, so it **never** opens `CommitApp` — the TUI only exists in human use of `gitpr -c`, and only when a TTY is present.
* **The hooks run with `--quiet` and `--hook`, so they are never blocked by the update gate.**
* **Documentation:** [docs/hooks-versioning](/docs/hooks-versioning?lang=en)

### **20. External Linter Bridge and Interactive Assistant (`src/linter_wizard.py`, `src/ui/linter_app.py`)**

* **`--linter-setup` Wizard:** Wizard with numbered presets (PHP_CodeSniffer, ESLint, Stylelint) and injection of the `external_linters` block.
* **Remote Presets:** `templates/gitpr.linter-presets.json` with a local → download → stale → embedded fallback chain.
* **Linter Error TUI:** `src/ui/linter_app.py` (Textual) displays critical errors and warnings; in hook/quiet mode it prints and calls `sys.exit(1)`. `ENABLE_COMMAND_PALETTE = False`.
* **Markdown Report:** Consolidated in `.gitpr/reports/linter/` only when there are violations.
* **The SAST Layer is a Sibling, Not a Replacement:** the Semgrep/Gitleaks/Bandit bridges feed the **same** report pipeline — and also `gitpr check`.
* **Documentation:** [docs/linter-regras-customizadas](/docs/linter-regras-customizadas?lang=en)

### **21. Multi-Forge SCM (`src/infrastructure/scm/`)**

* **Single Abstraction (`ScmProvider` ABC):** `base.py` defines the contract (dataclasses `RepoRef`, `PullRequestDraft` etc. and `ScmProviderError(provider, http_status, message)` — `http_status` 0 = network failure). The contract gained **issue transfer** operations (from the previous window): dataclass `TransferTargetRepo`, `closing_line_for_url()`, `list_transferable_repos()` (up to 100 non-archived repositories, excluding the source) and `transfer_issue()` — GitHub via GraphQL `transferIssue` (same owner/org), GitLab via REST `POST /projects/:id/issues/:iid/move` (same namespace first); Bitbucket and Azure DevOps raise `ScmNotSupportedError`.
* **🆕 Sub-issues in the contract:** `add_sub_issue(issue_number, parent_number, parent_repo: RepoRef | None = None)` — the ABC returns `ScmNotSupportedError` by default; `GitHubProvider` resolves the parent node in `parent_repo or repo` and the child in `repo` via GraphQL `addSubIssue`, and `remove_issue_from_projects()` paginates `projectItems` (`pageInfo { hasNextPage endCursor }`) until `hasNextPage=false`. `parse_issue_url()` (in `github_provider.py`, re-exported by `src/infrastructure/scm/__init__.py`) converts `https://github.com/owner/repo/issues/N` (with `www.`, query, fragment and trailing slash tolerated) into `(RepoRef, number)`; non-GitHub or malformed URLs return `None`.
* **🆕 `PullRequestResult` with `title`/`description`:** both optional fields are populated across all four providers (`body` on GitHub, `description` on the others), paving the way for retroactive PR issues (`src/ui/pr_picker_app.py`).
* **`IssueInfo` with `is_open`:** the boolean flag removes fragile state-string comparisons from the decision layer.
* **Issue Operations Belong to Every Forge:** GitLab normalizes `opened` → `open` and emits `Closes #N`; Bitbucket normalizes `new`/`open`/`on hold` → `open` and emits `close #N`; Azure DevOps raises `ScmNotSupportedError` (Work Items are not issues).
* **`list_pull_requests(repo, state, since, until)` — paginated and canonical:** all four providers translate the canonical states (`open`/`merged`/`closed`/`all`) to the native vocabulary, paginate on each API's cursor and filter by an inclusive date window.
* **Why the filter is by state date:** three of the four forges return something broader for a merged PR, so each one filters its own response against the date the state implies.
* **`supports_merged_dates`:** class attribute, `False` on Bitbucket Cloud, which publishes `merged_at` **empty**.
* **`web_links.py`:** pure functions (`repo_web_base`, `commit_url`, `pull_request_url`, `user_url`) normalize any remote format.
* **`get_pull_request(repo, pr_id)` — concrete method of the ABC:** the default raises `ScmNotSupportedError` and each forge implements it.
* **Forge Detection:** `detect_provider_from_remote(remote, default=None)` evaluates the `github` match **before** returning the default; a host that does not name a forge receives an explicit warning from `resolve_scm_settings`.
* **🆕 `parse_repo_ref` Accepts Custom Domains:** the regex anchored to `github.com` was replaced by `_REMOTE_RE` — optional `user@`, host with optional port, `:` (SSH) or `/` (HTTPS) separator, scheme stripped before matching and **exactly two** non-empty path segments (`workspace`/`name`), otherwise raising `ValueError`. **GitHub Enterprise Server** remotes (`github.acme.com`, HTTP/SSH/port/embedded credential) are now accepted; paths with depth other than two (nested subgroups) and malformed URLs remain rejected. `raw`, `workspace`, `name` and `provider` of `RepoRef` remain intact, and `GITHUB_BASE_URL` remains what points to the Enterprise API.
* **Per-Repository Resolution:** the registry does not read `GITPR_SCM_PROVIDER`; `resolve_scm_provider(config)` receives the provider already resolved by `src/scm_settings.py` (section 46).
* **GitHub:** `GET /repos/{o}/{r}/issues/{n}` (marking `pull_request` and falling back to the requested number when absent), `GET /repos/{o}/{r}` for `default_branch` (empty string when absent) and the `close #N` keyword.
* **Synthesized GitLab Headers:** `changes[].diff` is a loose hunk; `old_path`/`new_path` build the `diff --git a/… / --- / +++` headers, honoring `/dev/null`. And `overflow: true` **raises** instead of reviewing half of a truncated diff.
* **`request_pull_request_reviewers` returns `list[str]`:** Returns the logins **actually attached**, read from the body of the `201`. The contract break is documented in [ADR-0018](docs/adr/0018-reviewer-attach-returns-read-back.md) and in `docs/suggested-reviewers.*`/`docs/scm-multiforge.*`.
* **Read-Only GitHub Helpers:** `get_commit_author_login` and `get_user_login`.
* **Fail-Fast per Forge:** Azure requires `GITPR_SCM_ORGANIZATION`/`GITPR_SCM_PROJECT`; Bitbucket requires `GITPR_SCM_USERNAME`; `create_issue` on Azure raises `ScmNotSupportedError`.
* **Release Publication:** `provider.create_release()` used by `gitpr release --publish`.
* **Shared PR Publication:** `src/application/use_cases/publish_pull_request.py`, used by `--no-edit` and by the MCP tool. Validates title/body, **requires `provider.token` only when `check_remote_state=True`**, optionally checks for an existing PR and an unpushed branch, masks error messages and returns `PublishPrOutcome`.
* **Artifacts:** Glossary + ADRs in `docs/adr/` (single series `0001`–`0035`: `0001-scm-abstraction`, `0028-per-provider-scm-settings`, `0033-per-repo-scm-provisioning-migration`); `docs/scm-multiforge.*.md` family in 5 languages; **11 test files, 407 scenarios** 🆕 (`test_github_provider.py` 83 with `TestParseRepoRef`, `test_scm_settings.py` 28, `test_init_wizard.py` 21, `test_factory.py` 15, 🆕 `test_github_subissues.py` **34**); transfer is covered at the root by `tests/test_transfer_issue.py` (**18 scenarios** 🆕) and documented in `docs/issue-transfer.*` (5 languages); 🆕 sub-issues have `docs/sub-issues.*` (5 languages).
* **Documentation:** [docs/scm-multiforge](/docs/scm-multiforge?lang=en)

### **22. `gitpr release` Subcommand — Changelog / Release Notes (`src/release_engine.py`)**

* **Flow:** `git log` between `--since` and `HEAD` → classification by Conventional Commits → suggested semantic bump → changelog assembly → optional AI executive summary → *prepend* to `CHANGELOG.md`.
* **The Range No Longer Comes from `git describe`:** the origin of the range is the **previous section of the changelog itself**, via two anchors: the newest hash of that section and, as a fallback, the version tag of the section.
* **`_drop_released()` — the second line of defense:** any commit whose short hash appears in **another** version section is discarded, with a count.
* **Every bullet became a link:** `- {subject} ([{short_hash}]({commit_url})) — {scope} · [#{n}]({pr_url}) · {YYYY-MM-DD}`.
* **The merged-PR-by-merge-commit failure:** a second pass (`git log --merges`) builds `hash → PR` by ancestry.
* **Contributors resolved by the same ladder as reviewers:** `get_commit_author_login` first, then `email_to_handle`, cached in `~/.gitpr/cache/contributors.json`.
* **The Section Boundary Was a Latent Bug:** `upsert_changelog(force=True)` replaces from the `## [x.y.z]` line up to the next **level-2** heading.
* **Front Matter Declares the Skill's Language:** `src/skill_frontmatter.py` (`split_front_matter()`) reads an initial YAML block with `language: <code>` (allowlist `en_us`, `pt_br`, `pt_pt`, `es_es`, `fr_fr`), **removes the block** before the body becomes a system instruction and swaps the i18n language for the duration of the generation — headings, labels **and** the language requested from the AI, even with the summary disabled.
* **Classifier (`src/commit_classifier.py`)** and **Builder with Translatable Sections (`src/changelog_builder.py`)**.
* **Semantic Bump (`src/version_bump.py`)** and **Publication** (`--publish`, `--draft`, `--format markdown|json`, `--force`). **6 options on the subcommand.**
* **✅ Release status:** **1.10.0 and 1.10.1 were published on PyPI**; the `v1.10.0` tag is aligned at `81a015c` (1.10.0 bump + ADR consolidation, PR #348) and section `## [1.10.0] - 2026-12-20` (`7e6697e`) remains in `CHANGELOG.md`. 🆕 Section `## [1.10.1] - 2026-12-26` was generated with `python run.py release --version 1.10.1 --since v1.10.0` (Features `c0cce58`, `db0b1c3`, `07e67fb`; Fixes `e765050`, `bb7c35b`; Docs `52a1f2d`; contributors `@natanfiuza` and `@nicollasfigueredodelima`) and artifact `.gitpr/reports/release/develop_natan_20261226091153_RELEASE.md` was written; the 1.10.1 bump was committed in `9132bf5`, merged in PR #358 (`fb8f1cc`) and the `v1.10.1` tag points to `fb8f1cc`. ⚠️ Section 1.10.0's **summary** still ends with "The release also includes a version bump to 1.9.0" — `_summarize_batch` does not receive the target version in the prompt (1.10.1's summary was not affected).
* **The subcommand goes through the update gate** when run in an interactive terminal.
* **Artifacts:** `docs/release-notes.*.md` in 5 languages, ADR and `tests/test_web_links.py`.
* **Documentation:** [docs/release-notes](/docs/release-notes?lang=en)

### **23. `gitpr config` Subcommand — Configuration TUI**

* **Master-Detail Screen (`src/ui/config_app.py`):** Categories on the left, fields on the right, edited inline. Header with search (`/`) and a pending counter; footer `F1 Help · F2 Save · ^R Restore · / Search · Esc`. `ENABLE_COMMAND_PALETTE = False`.
* **Declarative Schema (`src/config_schema.py`) — the single source of truth:** **18 categories** and **117 `ConfigField`** 🆕, of which **7 advanced** and **55 `seeded`** (unchanged).
* **🆕 Sub-issue in the Schema:** `GITPR_ISSUE_SUBISSUE` in category `issue` (last row of the Issue tab), label **Ask to Create as Sub-issue**, `KIND_BOOL`, default `false`, `store=STORE_PROJECT`, `doc="sub-issues.md"` — the default lives in the schema while the key is not seeded in `.env`. `resolve_issue_subissue_enabled()` in `src/project_config.py` decides by precedence `issue.sub_issue_enabled` (project file) → `GITPR_ISSUE_SUBISSUE` (env/`.env`), mirroring `GITPR_ISSUE_TRANSFER`.
* **Issue Transfer in the Schema:** `GITPR_ISSUE_TRANSFER` in category `issue`, `KIND_BOOL`, default `false`, `store=STORE_PROJECT`; `resolve_issue_transfer_enabled()` decides by precedence `issue.transfer_enabled` → `GITPR_ISSUE_TRANSFER`, mirroring the `GITPR_ISSUE_AUTOCLOSE` pattern.
* **🆕 Documentation Links per Field (`ConfigField.doc`):** fields with a dedicated page stopped embedding the URL in the description — `FieldRow` renders a **📚 Documentation** line (`#docopen_<key>` + URL `#docurl_<key>`) below the description, and the button opens `doc_url(field.doc)` with the active language's `?lang=`. `GITPR_ISSUE_TRANSFER` uses `doc="issue-transfer.md"` and `GITPR_ISSUE_SUBISSUE` uses `doc="sub-issues.md"`; the test ensures the line disappears along with `FieldRow` on search.
* **Derived `DEFAULT_CONFIG`:** the dictionary is built from `seeded=True`, so a new key in the schema is either born seeded or deliberately not seeded.
* **`check` Category:** the nine `GITPR_CHECK_*` (`BASE`, `FORMAT`, `OUTPUT`, `FAIL_ON`, `NO_IA`, `IA_ONLY_HIGH_RISK`, `BASELINE_PATH`, `POLICY`, `TIMEOUT_SECONDS`) now appear here, with the same defaults as the pipeline.
* **`smart_excludes` Category:** replaces the old `Diff Filters` label; `SMART_EXCLUDES_VERSION` changed group and the category has its own panel (see below).
* **Smart Excludes Panel:** list of sources (project, global core, global docs), editing `TextArea`, project-file creation button, status/note and dirty tracking. `F2` saves the project file through the same save plan.
* **`project` Category and the `store` Attribute:** fields declare where they live (`env` vs `project`). The three project fields are the file path (read-only), the target branch (editable) and the effective base with origin (read-only). `KIND_BRANCH` renders the branch choice.
* **`scm` Category per Forge:** gained the editable `PROJECT_SCM_PROVIDER` line, the read-only `PROJECT_EFFECTIVE_PROVIDER` line (forge in use and origin) and a `gitlab` group; tokens and base URLs of **all** forges are always listed, and the token test uses the slot's own host.
* **`issue` Category:** `GITPR_ISSUE_AUTOCLOSE`, `GITPR_ISSUE_AUTOCLOSE_TIMEOUT`, `GITPR_ISSUE_TRANSFER` and 🆕 `GITPR_ISSUE_SUBISSUE` appear here.
* **`KIND_FLOAT` Type:** the schema's first float field is `GITPR_METRICS_CURRENCY`, alongside the eight per-model price fields. Validation accepts empty and refuses a negative or non-numeric value with the message "Use a number greater than or equal to zero.".
* **`ai` Category with Prices:** the `*_INPUT`/`*_OUTPUT` fields are visible when the corresponding `DEFAULT_AI_PROVIDER` is selected. The six `GITPR_MAP_REDUCE_*` fields follow the same per-provider `show_if`.
* **Write by Store:** `ConfigApp` dispatches by `store`: project values **never** go through `save_config_values()`, are written first, support removal on emptying, refuse the current branch and never overwrite unreadable YAML. The effective base line is updated in place after saving.
* **`policy` and `baseline` Categories:** the pack fields and the four baseline ones.
* **Aligned Skills Section:** `SKILL_LABELS` has **11 entries** (`tests`, `explain`, `mentor`).
* **Context Filtering (`show_if`):** `GEMINI_*`/`DEEPSEEK_*`/`OLLAMA_*` according to `DEFAULT_AI_PROVIDER`; `GITPR_SCM_USERNAME` under `[Bitbucket]`; `GITPR_SCM_ORGANIZATION`/`PROJECT` under `[Azure DevOps]`.
* **Global Search (`/`):** matches key or label across all categories and **ignores the visibility filter**.
* **Two-Layer Validation:** **Offline** blocks `F2` with an inline error; **online** (only credentials changed in the session) runs in a worker with a 10s timeout and only blocks on `401`/`403`.
* **Restore (`Ctrl+R`):** Removes the line from `.env` instead of rewriting the default; `Esc` with pending changes asks for confirmation.
* **Project-Scoped Sections:** Edits `.gitpr/skill/*.md`, `.gitpr/conf/gitpr.config.yml` and the project's smart-excludes, writing atomically and preserving CRLF/LF.
* **Forced Downloads:** Buttons that force re-download of smart-excludes, translations, presets and thinking words via `force=`.
* **Lightweight Links Module (`src/doc_links.py`):** `doc_url()` moved out of `core.py` so the UI can get the link without importing AI SDKs. `DOC_LANG_PARAMS` maps `es_es`→`es` and `fr_fr`→`fr`.
* **🆕 Translated Documentation:** the seed/CI and opt-out (`GITPR_SKIP_PROJECT_CONFIG_SEED`) notes reached all four variants of `docs/config-tui.*`, with a cross-anchor validated by test against `pull-request-publication`.
* **Tests:** `test_config_app.py` (**100** 🆕), `test_config_schema.py` (**59** 🆕), `test_config_validation.py` (40), `test_config_store.py` (22), `test_config_cli.py` (9) and `test_config_issue_autoclose.py` (10).
* **Documentation:** [docs/config-tui](/docs/config-tui?lang=en)

### **24. General Usage Log (`src/usage_log.py`)**

* **One Line per Command:** Writes `~/.gitpr/logs/<uuid5>.log`, **one file per day**, with command, arguments, repository, user and timestamp.
* **Date-Derived Name:** `uuid5(NAMESPACE_DNS, f"gitpr.usage.{YYYY-MM-DD}")`.
* **Synchronous Write (explicit decision):** Unlike `log_local_metric`, which used a daemon thread and lost the record if the process exited first.
* **Never Prints:** The MCP server reserves stdout for JSON-RPC; the module also never raises an exception.
* **A Single Git Spawn:** `git config --get-regexp '^(remote\.origin\.url|user\.name|user\.email)$'` — ~40 ms instead of ~150 ms on Windows, on *every* execution.
* **Control:** `GITPR_SHOW_LOGS` (default `"true"`); disabled in `tests/conftest.py`.
* **Artifacts:** `docs/usage-log.*.md` in 5 languages; `tests/test_usage_log.py` (27 scenarios).
* **Documentation:** [docs/usage-log](/docs/usage-log?lang=en)

### **25. `gitpr fix` Subcommand — Review Findings as Reviewable Patches (`src/fix/`)**

* **The Real Pipeline:** last review from the cache (`resolve_last_review`) → **one** AI call → unified diff extraction and validation → `git apply --check` → deterministic classification → dry run or write → history.
* **An 8-file bundle:** `patch_provenance.py`, `patch_extractor.py` (shared with the chat), `patch_safety_classifier.py` (pure, no I/O), `patch_applier.py` (shim), `fix_history.py`, `apply_fix.py`, `rollback_fix.py`, `__init__.py`.
* **Deterministic Classification:** Refuses a patch that crosses more than one file or hunk, touches a sensitive path, blows the line budget, **deletes a line that looks like a call**, comes marked as low confidence or fails `git apply --check`. `--force` **never** bypasses applicability, only the classification.
* **Opt-In Writing:** Dry run is the default; any mutation requires `--apply` (or a typed phrase with `--force`).
* **Tests:** 10 files in `tests/fix/` (**204 scenarios**) with real git repository fixtures.
* **Documentation:** [docs/fix-command](/docs/fix-command?lang=en)

### **26. `gitpr review-pr` Subcommand — Remote PR Review (`src/review/`)**

* **What it is:** Orchestration, **not** a second review engine — the existing engine, the linter and the renderer fed with a diff that came from elsewhere.
* **A 5-file bundle:** `diff_source.py`, `diff_normalizer.py`, `render.py`, `remote_pr.py`, `__init__.py`.
* **Read-Only by Default:** `--post-comment` is the **only** path that writes to the forge. The `review_remote_pr` MCP tool does not even receive the argument.
* **The baseline is resolved before the first network call**, and the gate warnings are merged into the report/comment.
* **`render.py` and risk:** `compose_review_content` / `render_review_result` **place** the `⚡ Risk Assessment` section above the linter alerts when `GITPR_RISK_INCLUDE_IN_REVIEW` is on.
* **🆕 Chunk count follows the provider:** `remote_pr.py::_chunk_count` resolves the trigger via `get_map_reduce_thresholds(provider)` instead of the 90k constant.
* **Complete documentation in the 5 languages:** [docs/review-pr.md](/docs/review-pr?lang=en), [.pt_br.md](/docs/review-pr?lang=pt_br), [.pt_pt.md](/docs/review-pr?lang=pt_pt), [.es_es.md](/docs/review-pr?lang=es) and [.fr_fr.md](/docs/review-pr?lang=fr) — 🆕 **rewritten on 28/12** (372 lines each, structural parity 29 headings / 106 table lines / 11 bullets / 9 code blocks), covering policy/baseline before the network, risk assessment, supported forges (Azure DevOps refused), diff endpoints per forge, cache scope, comment content, skill + policy, read-only `review_remote_pr` MCP, 18 environment variables and `Related Documentation` (9 links). The neighboring docs `risk-scoring.*` (`--review-pr` → `review-pr`), `ARCHITECTURE.*` and `README.*` (Azure DevOps removed from review-pr) and `baseline-suppressions.*` (row of `gitpr review-pr`) were fixed in the same languages.
* **Binary Hunk in the Remote Diff:** `filter_excluded_sections` always applies `collapse_binary_hunks()`, including on early exits without patterns/sections.
* **Tests:** 4 files in `tests/review/` (**97 scenarios**).
* **Documentation:** [docs/review-pr](/docs/review-pr?lang=en)

### **27. Reviewer Identity Resolution (`src/reviewer_resolution.py`)**

* **The Bug (two chained silent failures):** (1) **Empty prefill** — `handles` only with `email_to_handle()`; (2) **Unverified attach** — values passed *verbatim*, GitHub answered **201 without attaching anyone** and `_request()` returned without raising.
* **Module:** Pure, with no I/O of its own, **that never raises**. `resolve_candidates()` (before the TUI) and `resolve_typed_reviewers()` (in the attach); `match_candidate()` matches exactly and normalized by login, name or email.
* **Resolution Ladder:** known handle (no request) → exact match with a suggested person → lookup by email → validation of the login on the forge.
* **What does not resolve is never sent:** It leaves in `ResolutionOutcome.dropped` as `(value, reason_i18n)` and is discarded with a visible warning.
* **The Same Ladder Serves the Release:** `release_engine` reuses `get_commit_author_login` + `email_to_handle`.
* **Legacy Companion:** if a third-party provider returns `None` (old contract), the log says `(no read-back)` and the flow continues — a missing read-back is **never** treated as a failure.
* **Blame Summary:** `ReviewerSuggestionResult` has `files_with_blame`/`files_without_blame`; the engine separates the files and the CLI prints **one** consolidated line (`ℹ️ Blame analysis: X file(s) with blame, Y without blame`) — only when there are files without blame.
* **Tests:** `tests/test_reviewer_resolution.py` (18) + `test_github_provider.py` (86), `test_pr_publish_app.py` (59), `test_suggest_reviewers.py` (19), `test_reviewer_suggestion.py` (18) and `test_main_suggest_reviewers.py` (8).
* **Documentation:** [docs/suggested-reviewers](/docs/suggested-reviewers?lang=en)

### **28. `gitpr demo` Subcommand — Guided Tour over Recorded Examples (`src/demo/`)**

* **What it is:** An interactive tour that shows GitPR's three main outputs — commit message, review and PR description — **without an API key, without a git repository and without a network**.
* **Real Pipeline, Fake Response:** `FakeAIProvider` mirrors `src.ai_providers.call_ai_model` **argument by argument**; `demo_pipeline()` patches `src.core` and `src.metrics` so the production pipeline runs **untouched**.
* **Isolation Is a Requirement, Not a Detail:** The tour **cannot** touch the user's `~/.gitpr` or the network — guaranteed by `tests/demo/conftest.py`.
* **Bundle:** `demo_runner.py`, `fake_ai_provider.py`, `scenarios/` (two examples localized in the 5 languages). The scenarios are **Python modules, not JSON**, so they travel inside the wheel.
* **TUI:** `src/ui/demo/` with a help modal; the diff is fenced as ```` ```diff ````.
* **CLI:** `gitpr demo` with `--scenario`, `--lang` and `--no-tui`.
* **Tests:** 6 files in `tests/demo/` (**155 scenarios**).
* **Artifacts:** `docs/demo.*.md` in 5 languages, `README.*` (5) and the tour's example metrics.
* **Documentation:** [docs/demo](/docs/demo?lang=en)

### **29. GitPR Badge and the `gitpr badge` Command (`src/branding/`)**

* **What it is:** A public badge that certifies that a pull request went through a local quality check, and a command that prints the adoption snippet for the project README.
* **🆕 Static URL on Purpose (BadgeForge):** the badge Markdown is built in `src/branding/badge_builder.py` over `https://devtools.natanfiuza.dev.br/api/badges/static/GitPR/...svg?logo=gitpr` — a static badge service that GitPR **never** fetches; publishing a pull request cannot depend on a third party being up. Migration from shields.io to BadgeForge landed in `78ed60c` (issue #338, PR #339).
* **🆕 New Styles and Escaping:** styles are `flat`, `flat-square`, 🆕 `plastic` and `for-the-badge` (the command's `--style` and help in all 6 languages were updated). The new `_escape` encodes `_`→`__`, space→`_` and `/`→`%252F` — the `.svg` suffix is mandatory. `has_badge()` recognizes the legacy marker (`img.shields.io/badge/GitPR`) so old PRs do not get duplicate badges.
* **Honest Measurement (`badge_data.py`):** `collect_linter_counts()` returns `None` when there are no linter rules configured, because an empty list means "nothing was checked", not "nothing was found".
* **The Badge Never Blocks a Publish:** Every failure path is captured and degrades to "no badge".
* **Single Injection Point:** `attach_pr_badge()` in `src/main.py`. Idempotent append by marker.
* **`gitpr badge` Command:** `--readme` and `--style`. **Only prints** — the README is never modified.
* **Configuration:** `GITPR_BADGE` (default `true`) — **read-only** opt-out.
* **Tests:** 7 files in `tests/badge/` (**85 scenarios** 🆕; +2 — `test_badge_append.py` 10, `test_badge_cli.py` 16, `test_badge_builder.py` 19).
* **Artifacts:** `docs/badge.*.md` in 5 languages, the updated `README*`, and the `20261119_badgeforge_migration_*` plan/survey.
* **Documentation:** [docs/badge](/docs/badge?lang=en)

### **30. `gitpr split` Subcommand — Atomic Commits by Hunk (`src/split/`)**

* **What it is:** A working tree with several concerns stops becoming a commit blob. `split` reads the uncommitted diff, asks the AI to partition the hunks by **logical intent** and proposes one atomic commit per concern. The tree is never rewritten.
* **A 6-file bundle:** `split_plan.py`, `hunk_parser.py` (pure), `hunk_grouper.py`, `generate_split_plan.py` (read-only), `apply_split_plan.py` (**the only one that mutates**) and `__init__.py`.
* **The Intact-Tree Guarantee Is Structural:** `selective_stager.py` pre-validates **every** group against a temporary index at HEAD and uses a throwaway `GIT_INDEX_FILE`.
* **Destructive to the Index, Not to the Tree:** `--apply` resets the index to HEAD before staging.
* **Configuration:** `GITPR_SPLIT_MAX_GROUPS` (5), `GITPR_SPLIT_MAX_HUNKS` (50) and `GITPR_SPLIT_REQUIRE_CONFIRMATION` (`true`). Zero or negative values are **ignored in favor of the default**.
* **Relationship with the Commit TUI:** `split` and `-c` attack the same problem at different heights — `split` proposes **several** commits from the tree; `CommitApp` organizes **one** commit from the index.
* **Tests:** 6 files in `tests/split/` (**101 scenarios**).
* **Artifacts:** `docs/split-command.md` in 5 languages, ADR-006, `glossary-gitpr-split.md`, spec/plan and survey.
* **Documentation:** [docs/split-command](/docs/split-command?lang=en)

### **31. Embedded Secrets Scan (`src/security_ruleset.py`)**

* **What it is:** Seven rules that run on **every** linter invocation, merged at the end of `load_linter_rules()` after the project rules and the plugins.
* **The Seven Rules:** five blocking `error` — AWS access key ID, GitHub token, Slack token, Google API key and private key block — and two `warning`: database connection URL with credentials and generic credential assignment, the latter behind a placeholder filter (`changeme`, `xxxxxx`, `example`, `dummy`, `sample`, `your_password_here`, `sua_senha`).
* **Coverage:** assignment **without quotes**, **`ASIA…`**, **`github_pat_…`** and **`xoxc-`/`xoxd-`** prefixes, **left boundary** on the key name (`bypassword` does not match) and suppression of runtime false positives (`os.getenv(...)`, `process.env.X`).
* **Why in the Package and Not in the Template:** A secrets gate needs to behave **the same** on every machine and in every CI.
* **Configuration:** `GITPR_LINTER_SECURITY` (default `true`; fail-open opt-out) and `GITPR_LINTER_SECURITY_DISABLED_RULES` (`;`-separated).
* **Tests:** `tests/test_security_ruleset.py` (**77 scenarios**) — regex matrix, placeholders, level, wildcard, merge and translations; the "the alert never echoes the value" invariant still holds.
* **Artifacts:** [ADR-0008](docs/adr/0008-secret-ruleset-location-and-severity.md), [ADR-0017](docs/adr/0017-secret-ruleset-coverage-extension.md), `glossary-gitpr-secret-scanning.md`, spec/plan/survey and task reports.
* **Documented in 5 languages:** [docs/secret-scanning](/docs/secret-scanning?lang=en) (5 files), with links in the README, in [docs/linter-regras-customizadas](/docs/linter-regras-customizadas?lang=en) and [docs/check-ci](/docs/check-ci?lang=en).
* **Documentation:** [docs/secret-scanning](/docs/secret-scanning?lang=en)

### **32. SAST Bridges — Semgrep, Gitleaks and Bandit (`src/infrastructure/linter/external/`)**

* **What it is:** An **opt-in** layer that plugs third-party security scanners into the existing linter pipeline.
* **Bounded Scope:** They run **only** when enabled and **only** over the files touched by the diff.
* **Common Contract:** `ExternalLinterBridge` (ABC) with hardened `subprocess` execution (`shell=False`, strict timeout, `stdin=DEVNULL`, UTF-8 with `errors='replace'`).
* **Deduplication Is the Point:** `deduplicate_secret_findings()` merges Gitleaks and regex ruleset findings in the same file and line into a **single** confirmed entry, with source `gitleaks+regex` (rendered `[Gitleaks+regex:<rule_id>]`) and the suffix `(Confirmed by Gitleaks + Static Regex)`.
* **Masked Secrets:** `mask_secret_value()` guarantees the value never reaches the finding, the log or the telemetry.
* **Three-Layer Resolution:** `load_sast_config()` reads defaults → `.gitpr.linter.yml` (`sast` block, falling back to `linter.external`) → `GITPR_SAST_*` variables. **All default `false`**.
* **Graceful Degradation:** A tool enabled but missing from `PATH` emits a warning and execution continues.
* **Tests:** 4 files in `tests/infrastructure/linter/external/` (**14 scenarios**) + `tests/domain/linter/test_sast_finding_mapper.py` (2) + `tests/domain/linter/test_structured_findings.py` (44).
* **🆕 Localized Displayed Texts:** Gitleaks confirmation suffix and Bandit confidence suffix now go through `__()` in `v0.0.47`; the parsing contract did not change.
* **Documented in 5 languages:** [docs/sast-bridges](/docs/sast-bridges?lang=en) (5 files), with links in the README, in [docs/secret-scanning](/docs/secret-scanning?lang=en), [docs/linter-regras-customizadas](/docs/linter-regras-customizadas?lang=en) and [docs/check-ci](/docs/check-ci?lang=en).
* **Documentation:** [docs/sast-bridges](/docs/sast-bridges?lang=en)

### **33. `gitpr tests generate` Subcommand — AI Suite Generation (`src/domain/tests_generation/`, `src/application/`)**

* **What it is:** Generates complete, runnable test files from the current diff, a specific file or a review finding, **respecting the repository's convention** (Pest, PHPUnit, Jest, Vitest, Pytest).
* **Domain Layer:** `TestFramework` (enum) and the `TestGenerationTarget`, `TestScaffold`, `GeneratedTest` dataclasses; `detect_test_framework()` detects from the configuration files, manifests and test directory contents; `build_test_scaffold()` computes the conventional destination path per framework.
* **Application Layer (`generate_test_file.py`):** Orchestrates detection, scaffold resolution, prompt, AI, JSON parsing and optional writing. `validate_test_syntax()` runs the local toolchain (`php -l`, `node --check`, `python -m py_compile`) — validation failure is a **warning**, not an error.
* **Presentation:** `tests` group with `generate` (`--file`, `--finding`, `--framework`, `--apply`, `--provider`); dry run is the default and overwriting an existing test asks for confirmation with **No** pre-selected.
* **Documented in 5 languages:** `docs/tests-generate.*.md` (5 files), with a link in `gitpr tests generate` (epilog) and in the README.
* **Skill:** `.gitpr.tests.md` in `SKILL_LABELS`, `mcp_server.SKILL_FILES` and `SKILL_FILES_BY_TYPE`.
* **Documentation:** [docs/tests-generate](/docs/tests-generate?lang=en)

### **34. `gitpr explain` Subcommand and the `--explain` Flag — Reviewer Guide (`src/domain/pr/`)**

* **What it is:** A guide centered on whoever will **review** — what changes, why it changes, where to focus and what the regression risk is.
* **Domain Layer (`explain_section_builder.py`):** `PrExplanation` / `ReviewerFocusPoint`, the renderer `build_explain_markdown()` and `parse_explain_payload()`, which tolerates non-JSON output and **detects placeholders** `[FILL]`/`[TODO]`.
* **`parse_explain_payload()` Accepts `dict | str | None`:** the provider delivers the JSON **already parsed**; the function accepts all three forms and normalizes `None` fields.
* **Missing-Key Branch:** `generate_pr_explanation` prints the standard missing-key error and exits with **1**.
* **Application Layer (`generate_pr_explanation.py`):** Provider resolution, key validation, skill context loading (`explain`), prompt, invocation and parsing.
* **Two Entry Doors:** `gitpr explain` (`--provider`, missing-diff detection before any AI) and the `--explain` flag on the root CLI. The extension exposes the same path in `GitPR: Generate PR Draft (with Reviewer Guide)`.
* **`-h --explain` Fixed:** the option used dest `explain_flag`, but the `HELP_MAP` looked for `explain` — the contextual help renders again.
* **Documented in 5 languages:** `docs/explain-pr.*.md` (5 files), with a link in `HELP_MAP["explain"]`, in the command epilog and in the README.
* **Configuration:** `GITPR_EXPLAIN_BY_DEFAULT` (default `false`).
* **Documentation:** [docs/explain-pr](/docs/explain-pr?lang=en)

### **35. Deterministic Suite and CI (`.github/workflows/tests.yml`, `release.yml`)**

* **What it is:** The workflow that runs the suite on **Python 3.10** (the floor declared in `pyproject.toml`) and **3.13**, with `fail-fast: false`.
* **Hermetic `tests/conftest.py`:** Pins `GITPR_LANG=en_us`, `GITPR_LINTER_SECURITY=false` and `LANG_VERSION` to the code version, plus `GITPR_SHOW_LOGS=false`, `GITPR_SKIP_UPDATE_CHECK=true` and `GITPR_SKIP_PROJECT_CONFIG_SEED=true`.
* **Autouse Fixtures Against Profile Leakage:** `english_interface` and `no_hook_script_sync` prevent the developer profile's language, linter flags and hook auto-sync from leaking between CLI tests.
* **Order Matters:** `src.updater` is imported **before** the language variables are defined.
* **Worker-Test Stability:** `test_config_app.py` and `test_metrics.py` wait for `workers.wait_for_complete()` before asserting.
* **Workflow Dependency:** The clean runner has no `~/.gitpr`, and `test_demo_isolation.py` asserts that the profile exists — the job explicitly creates the directory and the empty `.env`.
* **🆕 In this window the suite gained 2 modules and 56 net scenarios:** `tests/scm/test_github_subissues.py` (**34 scenarios**, native sub-issues and Project board cleanup) and `tests/test_subissue_config.py` (**4 scenarios**, `GITPR_ISSUE_SUBISSUE`) entered; `test_transfer_issue.py` went from 17 to **18**, `test_issue_by_pr.py` from 8 to **7**, `test_config_app.py` from 94 to **100** (📚 Documentation button), `test_config_schema.py` from 55 to **59**, `test_i18n.py` from 22 to **27** (AST guard) and `test_doc_links.py` from 11 to **14** (`TestDocsRelativeLinks`). **Total: 3554 scenarios in 171 files.**
* **The documentation parity family shrank to five debts:** `_EN_ONLY = {}` and `_PARITY_EXCEPTIONS` retains `check-ci`, `git-hooks-locais`, `git-status`, `linter-regras-customizadas` and `mentor-mode` — `ARCHITECTURE` and `skill-template` left the list after the doc rewrite/refresh (24/12 and 26/12), and the generic `TestDocsTranslationParity` guard stopped exempting them. The new `TestDocsRelativeLinks` guard scans **all** top-level `docs/*.md` and fails on broken relative links.
* **✅ i18n and version failures cleared:** `tests/test_i18n.py` is green (0 missing keys, 0 orphans; AST guard `TestDisplayedTextUsesI18n` with 5 scenarios) and `tests/unit/test_version_consistency.py` is green with `CLAUDE.md`/`GEMINI.md` at 1.10.1 = `src.updater.__version__`. 🆕 **The full suite ran on this generation: `3551 passed, 3 skipped, 252 subtests passed in 810.03s (0:13:30)` (exit 0, 12 expected deprecation warnings from the `github_api` shim).**
* **Extension workflow:** `.github/workflows/extension.yml` runs `npm install`, compiles, tests and packages the VSIX. The `github-release` job attaches the `.vsix` to the GitHub Releases of `ext-v*` tags; the `publish-marketplaces` job evaluates each PAT independently and is non-blocking.
* **Release Workflow:** `release.yml` runs the tests, checks tag ↔ `src.updater.__version__` consistency, builds sdist/wheel, validates with `twine check --strict`, publishes via Trusted Publishing (OIDC) and creates the GitHub Release. The version SSOT also has its own test (`tests/unit/test_version_consistency.py`).
* **Documented in 5 languages:** [docs/testing-and-ci](/docs/testing-and-ci?lang=en) (5 files), with links in the README. 🆕 On 28/12 the 5 docs started reflecting the `.github/workflows/pr-review.yml` workflow with the `deepseek` provider and the `DEEPSEEK_API_KEY` secret (`action.yml` already maps `GEMINI_API_KEY`/`DEEPSEEK_API_KEY` according to `inputs.provider`).
* **Documentation:** [docs/testing-and-ci](/docs/testing-and-ci?lang=en)

### **36. SQLite Telemetry Ledger (`src/ledger.py`, `src/infrastructure/git/identity.py`)**

* **The Problem Was Not the Format, It Was the Join:** events were written as JSON files per command, from a **daemon thread**, and later reconnected to the AI cache by a heuristic match of `(repo, branch, action, minute)`.
* **The Write Is Synchronous, and That Is the Decision:** `log_command_metric()` resolves the git context **once per process** and writes the row right away.
* **Versioned Schema:** `SCHEMA_VERSION` + `PRAGMA user_version`, UUID keys, WAL + `synchronous=FULL`, and `LedgerVersionError` to refuse a newer bundle **before** `ATTACH`.
* **"Never Born Empty" Invariant:** `ensure_ledger()` only creates the database **together** with the absorption of the legacy JSON.
* **One Window, One Meaning:** `--since`/`--until`/`--days` narrow **every** reading surface; the cycle section assumes the last 30 days and **names the window**.
* **Each Metric Is Computed Once and Rendered Once:** the `(style, text)` pairs make the CLI and the Textual dashboard tell the **same** story.
* **Cost with Embedded Table and Override:** list prices of the four models, overridden by `GITPR_METRICS_PRICE_<MODEL>_INPUT`/`_OUTPUT`. **Both rates are mandatory**. The Gemini aliases also have a price and `GITPR_METRICS_CURRENCY` controls the label.
* **Normalized `modules`:** paths become two segments (`src/fix`), `(root)` and `(no module)`.
* **Bundle Transport:** `bundle` writes the window as a standalone `.db`; `merge` attaches it and inserts by UUID.
* **`cache_backfill` Stays Out:** rows rebuilt from the cache are excluded from the execution aggregates.
* **`issue_autoclose` Enters the Ledger:** one row per decision, with `asked`, `accepted` and `skipped_reason`.
* **`duration_ms` with `meta` Fallback:** events that only carried the duration in `meta["duration_ms"]` are no longer recorded as `0`.
* **Git Identity Without Forge (`identity.py`):** repo label, branch and author in a **single** subprocess call.
* **The Cycle Section Is the Only One the Ledger Does Not Answer:** lists merged PRs via `ScmProvider.list_pull_requests`; every failure degrades to a line — `Not read: <reason>`.
* **Complete Presentation:** `gitpr metrics` group with 8 subcommands, a dashboard reading the ledger on a worker thread and the three-option migration assistant.
* **Tests:** `tests/test_metrics.py` (**175 scenarios**).
* **Documentation:** [docs/metricas-telemetria](/docs/metricas-telemetria?lang=en)

### **37. `gitpr mentor` Subcommand and the `--mentor` Flag — Mentor Mode (`src/domain/mentor/`)**

* **What it is:** A review says *what* is wrong and almost never *why that matters*. Mentor Mode enriches findings with **what is happening**, **why it matters**, an everyday **analogy** and the **concepts to study**.
* **Pure Domain Layer (`mentor_explanation_builder.py`):** no I/O, converts the AI payload into a validated `MentorExplanation` and enforces **epistemic honesty**: without enough evidence, the explanation **says so**; hallucinated URLs are **removed**; unknown IDs are **rejected**.
* **Application Layer (`generate_mentor_explanation.py`):** collects candidates, **batches of at most 10 findings**, sorted by severity, reusing the MD5 cache by prompt hash.
* **Two Entry Doors:** `gitpr mentor [--finding <id>] [--provider <name>]` and the `--mentor` flag, which attaches the section to the normal review.
* **Strict Opt-In:** `GITPR_REVIEW_MENTOR_MODE` (default `false`) and `GITPR_MENTOR_INCLUDE_ANALOGY` (default `true`), editable in the configuration TUI.
* **Skill and Registry:** `.gitpr.mentor.md` registered in `SKILL_FILES_BY_TYPE`, in `mcp_server.SKILL_FILES` and in `SKILL_LABELS`, with templates in **5 languages**.
* **Tests:** `tests/domain/mentor/test_mentor_explanation_builder.py` (8), `tests/application/use_cases/test_generate_mentor_explanation.py` (5) and `tests/test_mentor_cli.py` (4) — **all green**.
* **Artifacts:** `docs/mentor-mode.*.md` in **5 languages**, ADR-009, `glossary-gitpr-mentor.md`, spec and task reports.
* **Documentation:** [docs/mentor-mode](/docs/mentor-mode?lang=en)

### **38. `gitpr risk` Subcommand — Deterministic Risk Score (`src/domain/risk/`)**

* **What it is:** A **0–100** score with a `LOW`/`MEDIUM`/`HIGH`/`CRITICAL` level, computed **without AI** from local signals.
* **Pure Domain Layer (`risk_types.py`, `risk_rules.py`, `risk_calculator.py`, `risk_explanation.py`):** enums and dataclasses; weights, thresholds, critical path patterns, glob matching and test/non-executable detection loaded from YAML; per-file calculation with a **0–100 clamp** and 50/30/20 aggregation.
* **The Formula Is Declared, Not Learned:** **50%** the highest-risk file, **30%** the line-weighted average and **20%** critical evidence.
* **Infrastructure Adapters:** `risk_history_reader.py` reads `git log` and extracts commits, bug fixes and reverts in a **90-day** window; `test_matcher.py` matches test file ↔ production by convention.
* **Use Case (`calculate_risk.py`):** correlates diff sections, findings, test matching and history into `FileRisk`/`PullRequestRisk`, **degrading with a warning** when a signal is unavailable.
* **Tolerant Path:** the `check` aggregation accepts `path` **or** `file_path` — the risk report does not degrade silently.
* **Three Consumptions:** the `gitpr risk` command, the `⚡ Risk Assessment` section attached to reviews and to the remote PR review, and the **AI prompt** as **read-only** context. `gitpr check` uses the same `execute_calculate_risk`.
* **Opt-Out:** `GITPR_RISK_INCLUDE_IN_REVIEW` (default `true`).
* **Per-Project Configuration:** `templates/gitpr.risk.yml` (or `.gitpr/skill/gitpr.risk.yml`) overrides weights, thresholds and critical paths.
* **Tests:** `tests/domain/risk/` (2 files, 10), `tests/application/use_cases/test_calculate_risk.py` (5), `tests/infrastructure/git/test_risk_history_reader.py` (4), `tests/infrastructure/git/test_test_matcher.py` (5) and `tests/test_risk_cli.py` (4).
* **Artifacts:** `docs/risk-scoring.*.md` in **5 languages**, ADR-0011, `glossary-gitpr-risk-scoring.md` and task reports.
* **Documentation:** [docs/risk-scoring](/docs/risk-scoring?lang=en)

### **39. `gitpr policy` Subcommand — Versioned Policy Packs (`src/domain/policy/`, `src/infrastructure/policy/`)**

* **What it is:** A **versioned YAML pack** that carries, in a single artifact, a repository's quality decisions: skills, linter rules, severities, critical paths, risk weights and PR/commit conventions.
* **Domain Layer (`policy_types.py`, `policy_manifest.py`, `policy_checksum.py`, `policy_compatibility.py`, `policy_resolver.py`):** manifest parsing with a **closed schema**, compatibility and credential verification, **SHA-256 checksum** and a graph resolver with precedence and composition.
* **Infrastructure Layer:** `local_policy_repository.py` resolves the pack from **three origins** (`.gitpr/policies`, `~/.gitpr/policies` and the embedded package) and `policy_pack_loader.py` loads it.
* **Use Cases:** `activate_policy_pack`, `install_policy_pack`, `resolve_effective_policy` and `validate_policy_pack`.
* **Four Embedded Packs:** `laravel-quality`, `node-quality`, `php-security` and `vue-quality`, each with `policy.yml` and `linter.yml`, distributed via **`package-data`**.
* **Consumption Integrated at Four Points:** `calculate_risk`, `config.load_linter_rules`, `core.get_skill_context` and the **PR cache key** (`cache_scope`). `gitpr check` resolves the pack **before everything** and exits with code 2 if it is invalid.
* **CLI:** `gitpr policy {list, validate, show, use, off, install, init}`, with confirmation (`--yes`/`--force`), stack detection on `init` and the choice written to `.gitpr/policy.lock.yml`.
* **Configuration:** `GITPR_POLICY_ENABLED` and `GITPR_POLICY_CONTEXT_MAX_CHARACTERS`.
* **Backward Compatibility:** with no active pack, the behavior is **preserved** — covered by an integration test.
* **Dependency:** `packaging>=23.0` (SemVer/PEP 440).
* **Tests:** `tests/domain/policy/` (4 files, 126), `tests/application/use_cases/` (4 policy files, 89), `tests/test_policy_cli.py` (26) and `tests/integration/test_policy_effect_on_review_linter_risk.py` (31).
* **Artifacts:** `docs/policy-packs.*.md` in **5 languages**, ADR-0012, `glossary-policy-packs.md`, spec/plan/survey.
* **Documentation:** [docs/policy-packs](/docs/policy-packs?lang=en)

### **40. `gitpr baseline` Subcommand — Baseline and Auditable Suppressions (`src/domain/baseline/`)**

* **What it is:** Linters and reviews re-report the same pre-existing findings on every run. The baseline records the **snapshot of the findings the repository already knows** in `.gitpr/baseline.json`, fingerprints each one stably across runs and lets the pipeline classify what is new — **only `new` blocks**.
* **Domain Layer (`baseline_fingerprint.py`, `baseline_types.py`, `baseline_manifest.py`, `baseline_comparator.py`, `suppression_policy.py`):**
  * **Stable fingerprint:** rule identity, normalized path, lines and **sha256 of the line with whitespace collapsed** — the raw line is **never** stored.
  * **Canonical manifest:** canonical JSON with checksum, validation that refuses an unknown key, schema/fingerprint version outside the supported range, a broken suppression/debt invariant, a duplicate fingerprint and an invalid line range.
  * **Comparator:** classification, counts per status and entry resolution — `resolved` and then `back` reads as **new**, the conservative reading.
  * **Suppression Policy:** suppressions, accepted debt, overrides and validators, with layered matching by **specificity and precedence**, plus overdue debt tracking.
* **Five Use Cases:** `baseline_gate`, `baseline_summary`, `compare_against_baseline`, `create_baseline` and `suppress_finding`.
* **Integration with Policy Pack:** the pack can carry a `baseline:` block, validated by the **same** validators.
* **Repository Is the Only One That Writes:** `local_baseline_repository.py` is the **only** reader/writer of `.gitpr/baseline.json` and `.gitpr/baseline.overrides.yml`.
* **Configuration:** `GITPR_BASELINE_ENABLED`, `GITPR_BASELINE_PATH`, `GITPR_BASELINE_REQUIRE_LOCKFILE_CHECKSUM_MATCH` and `GITPR_BASELINE_ALLOW_LOCAL_OVERRIDES`.
* **Opt-In and No-Op:** disabled or with no existing baseline, the feature **reads no file and prints nothing**.
* **⚠️ The Deliberate Exception:** a baseline file that exists but **cannot be applied** makes lint, review, full review, file audit, remote review and risk **abort with exit code 1**. In `gitpr check`, a corrupted baseline exits with **code 2**.
* **The Contract Became a Test:** `tests/integration/test_baseline_exit_code_contract.py` (8 scenarios) locks both codes.
* **Reach:** CLI (6 subcommands, all with `--format json`), MCP (`get_baseline_status` + `baseline://summary`), remote PR review and the lint flow.
* **Refactoring the Feature Required:** `NormalizedFinding` became a canonical type in `src/domain/finding/`.
* **Tests:** `tests/domain/baseline/` (5 files, **126**), `tests/application/use_cases/` (5 files, **141**), `tests/infrastructure/baseline/test_local_baseline_repository.py` (24), `tests/domain/finding/test_finding_types.py` (3), `tests/domain/linter/test_structured_findings.py` (44), `tests/test_baseline_cli.py` (54) and `tests/integration/test_baseline_effect_on_review_linter_risk.py` (34) + `tests/integration/test_baseline_exit_code_contract.py` (8).
* **Artifacts:** `docs/baseline-suppressions.*.md` in **5 languages**, ADR-0013, `glossary-baseline.md`, spec/plan/survey and task report.
* **Documentation:** [docs/baseline-suppressions](/docs/baseline-suppressions?lang=en)

### **41. `gitpr check` Subcommand — Unified CI Gate (`src/domain/check/`, `src/infrastructure/ci/`)**

* **What it is:** A **single entry point** for CI pipelines that orchestrates static analysis, SAST bridges, secrets scanning, optional AI review, risk score and baseline classification, and emits **one standardized artifact** with a deterministic exit code.
* **The Pipeline Order Is Contract:** (1) policy resolution — invalid exits with `2`; (2) diff extraction with smart excludes; (3) regex linter + secrets + external bridges; (4) preliminary risk score; (5) **optional AI review**; (6) baseline classification; (7) `--fail-on` threshold evaluation; (8) artifact generation with **secret masking**.
* **Domain Layer (`src/domain/check/`):** `check_types.py` (severity normalized into three levels with spec aliases); `check_config.py` (**CLI > env > defaults** precedence); `check_output.py` (format dispatch and atomic write).
* **Infrastructure Layer (`src/infrastructure/ci/`):** `sarif_builder.py` (SARIF 2.1.0), `junit_builder.py` (testsuites with `<failure>` and `<system-out>`) and `masking.py`.
* **Use Case (`run_check.py`):** `resolve_diff_base()` (explicit → `GITHUB_BASE_REF` → `origin/main` → `HEAD`), running the linter and the bridges, risk score, optional review, baseline and the final envelope. Stdout emits **only the artifact**. The risk aggregation accepts `path` **or** `file_path`.
* **Exit Codes:** `0` success; `1` countable finding at the threshold; `2` execution error.
* **CLI:** `gitpr check` with 8 options and 9 `GITPR_CHECK_*` variables, also in the configuration TUI (`check` category).
* **GitHub Action Rewritten:** `action.yml` became a single `gitpr check` step. **Declared break** for workflows that relied on `--linter` + `--fullreview`. The `action.yml` header carries the migration note and the link to `docs/check-ci#7-migration-guide`; the decision is formalized in [ADR-0029](docs/adr/0029-action-unified-check-migration.md).
* **The Migration Note Became a Test:** `tests/unit/test_check_ci_docs_parity.py` requires the 5 language variants of `docs/check-ci.*`, the 7 `## 1.`–`## 7.` sections and the terms `action.yml`, `--linter`, `--fullreview`, `gitpr check` and `SARIF` in the migration section — plus the **Legacy CI action contract** term in `CONTEXT.md`, ADR-0029 and the references in `action.yml`.
* **Tests:** `test_run_check.py` (8), `test_check_types.py` (8), `test_check_config.py` (3), `test_check_output.py` (3), `test_masking.py` (6), `test_sarif_builder.py` (2), `test_junit_builder.py` (2), `test_check_cli.py` (5), `test_baseline_exit_code_contract.py` (8) and `test_check_ci_docs_parity.py` (3).
* **MCP:** the `run_check` tool returns the JSON envelope of the same pipeline, with `no_ia` default `true`.
* **🆕 Localized JUnit Messages:** both incomplete-execution messages in `junit_builder` now go through `__()` in `v0.0.47`; `test_junit_builder.py` remains at 2 scenarios.
* **Artifacts:** `docs/check-ci.*.md` in **5 languages**, ADR-0014 + ADR-0029, `glossary-check-ci.md`, spec, `plansfacts` and survey.
* **Documentation:** [docs/check-ci](/docs/check-ci?lang=en)

### **42. Editor Extension — VS Code and Cursor (`extensions/vscode/`)**

* **What it is:** A **thin client** extension that brings GitPR's flows into the editor without reimplementing anything: it starts `gitpr-mcp` over stdio and calls the existing tools. Keys, tokens, prompts and cache stay in `~/.gitpr/`, encrypted with Fernet.
* **Architecture:** `GitPrMcpClient` over `@modelcontextprotocol/sdk` + `SessionManager` with **one session per folder** (multi-root) + connection contract check: the 7 mandatory tools must exist; otherwise `MissingMcpToolsError` instructs `pip install --upgrade gitpr-cli`.
* **8 Commands:** `gitpr.commit`, `gitpr.review`, `gitpr.fullReview`, `gitpr.reviewMentor`, `gitpr.generatePr`, `gitpr.generatePrExplain`, `gitpr.publishPr` and `gitpr.check`.
* **Two-Step Publication:** `generatePr` opens an editable Markdown document; `publishPr` asks for modal confirmation and handles `success`, `needs_push`, `already_exists`, `auth_required` and `error`.
* **Diagnostics in the Problems Panel:** `run_check` is converted into `DiagnosticCollection("gitpr")`.
* **Double-Depth Masking:** `masking.ts` mirrors `src/infrastructure/ci/masking.py`.
* **🆕 Complete Localization in Five Languages:** besides `en`, `pt-br`, `es` and `fr`, `extensions/vscode/package.nls.pt-pt.json` (14 keys: `displayName`, `description`, command titles and configuration descriptions `mcpCommand`, `mcpArgs`, `provider`, `checkUseAI`) and `extensions/vscode/l10n/bundle.l10n.pt-pt.json` (26 runtime keys: commit generation, review, PR draft/publication, auth prompts and GitPR Check notifications) entered. The GitPR UI remains at 5 languages and the extension matches it.
* **Marketplace Metadata:** `package.json` has `icon` (`images/icon.png`), `homepage` and `bugs.url`; the package carries `LICENSE` (LGPL-2.1).
* **Decoupled VSIX Release:** `extension.yml` has a dedicated `github-release` job that attaches the compiled `.vsix` to the official GitHub Releases of `ext-v*` tags.
* **Granular Marketplace Gate:** the `publish-marketplaces` job evaluates `VSCE_PAT` and `OVSX_PAT` **independently**, does not block the rest of the workflow and reports each result in `$GITHUB_STEP_SUMMARY`.
* **Marketplace Guide in 5 Languages:** `docs/marketplace-publishing-guide.*` across all five languages, with a parity test locking tokens, steps and links.
* **Credentials Wizard (`scripts/marketplace-setup-wizard.sh`):** 5-stage interactive CLI — prerequisites (`gh`, `npx`) → Azure DevOps PAT creation → `VSCE_PAT` validation via `npx @vscode/vsce verify-pat` → Open VSX namespace registration → `OVSX_PAT` validation via `npx ovsx verify-pat`. It is **re-runnable**, performs idempotent upsert in `.env` and lists at the end what still depends on manual action.
* **What the Extension Does Not Do:** it does not commit, push or publish without confirmation. The extension's `gitpr.commit` command calls the `generate_commit_message` MCP tool — it does **not** open the TUI.
* **Tests:** its own Mocha suite (7 scenarios, including real stdio) + `tests/test_mcp_server.py` (**118 scenarios**). 🆕 There is currently no test comparing the key set of the `pt-pt` bundles with English — Stage 8 validation was manual.
* **Artifacts:** `docs/editor-extension.*` in **5 languages**, `docs/marketplace-publishing-guide.*` in **5 languages**, [ADR-0015](docs/adr/0015-editor-extension-thin-client.md), `glossary-editor-extension.md`, specs, `plansfacts` and reports.
* **Documentation:** [docs/editor-extension](/docs/editor-extension?lang=en)

### **43. Interactive Commit TUI (`src/ui/commit_app.py`)**

* **What it is:** `gitpr -c`/`--commit` stopped being a silent pipeline — it validated the tree, asked the AI for the message and committed immediately, without letting you choose files, review the text or refuse a bad suggestion. Now it is a `CommitApp(App)` with **4 steps** that keeps the developer in control until the `git commit`.
* **Bundle:** a single module, `src/ui/commit_app.py` (220 lines). The three modals are **imported** from `src/ui/pr_publish_app.py` (`StageFilesScreen`, `CommitMessageScreen`, `CommitProgressScreen`) along with `_with_suppressed_stdout` — **zero duplicated widget**.
* **The 4 Steps:**
  1. **Stage Selector:** if there are files outside the index, it opens `StageFilesScreen` with checkboxes, "Select All", "Deselect All", "Stage Selected", "Skip Staging" and "Cancel". Index already complete → the step is skipped.
  2. **Generation:** reads `get_git_staged_diff()`, falls back to `get_git_diff()` when nothing is staged, and calls `generate_pr_content("commit", "commit", diff_text, provider)` in a daemon `threading.Thread` while `CommitProgressScreen` animates.
  3. **Review:** `CommitMessageScreen` shows the message, which can be edited before confirming — the **edited** message is the one that goes to git.
  4. **Execution:** a new `CommitProgressScreen` runs `execute_git_commit(append_coauthor_trailer(msg))` and records the SHA in the log.
* **Every Failure Becomes State, Not an Exception:** a broken AI falls back to `__("Code update")`; a commit that raises becomes `failed` with the captured output. Terminal states: `no_changes`, `cancelled`, `committed`, `failed`.
* **Auto-Exit on Success:** `log.mark_finished(False)` removes the button, and `_schedule_auto_exit()` schedules `set_timer(0.6, self.exit)` — the user returns to the prompt without clicking anything. **On error the Close is kept**, because that is where the failure log stays readable.
* **`--hook` Untouched:** the hook path continues without a TUI and merge-aware (`is_merge_in_progress()` → silent `return`). `prepare-commit-msg` never opens the application.
* **TTY Guard:** without `--hook`, routing now consults `_may_ask_the_user()`; with a TTY, it opens `CommitApp`; without a TTY (CI, pipe, cron), it falls back to the silent console flow.
* **Configuration:** `GITPR_SKIP_UNSTAGED_CHECK` (skips the Stage Selector) and `GITPR_AUTO_STAGE` (stages everything and proceeds), both in `DEFAULT_CONFIG` and in the configuration TUI schema.
* **Textual Details:** `ENABLE_COMMAND_PALETTE = False`; `on_button_pressed` handles `#btn_close`; `_on_commit_progress_dismissed` reads `_commit_success` instead of assuming success when the modal closes.
* **Windows Stability:** the full headless flow test is skipped on `win32`; TTY/non-TTY routing mocks the internet check.
* **Tests:** `tests/test_commit_app.py` (**17 scenarios**) — every state transition and callback, a complete headless flow and `TestCliCommitRouting` (routing with and without TTY).
* **Domain:** `CONTEXT.md` keeps the **Stage selector** and **Commit flow** terms.
* **Artifacts:** `docs/commit-message-ia.*` in the **5 languages** and the Gemini task report.
* **Documentation:** [docs/commit-message-ia](/docs/commit-message-ia?lang=en)

### **44. Automatic Issue Closing (`src/issue_autoclose/`) — Multi-Forge**

* **What it was:** the issue created with `gitpr -is` was orphaned — the number existed only inside the issue TUI and was lost the instant it closed. Every PR had to be linked by hand, and the merge closed nothing.
* **A 5-file bundle:** `issue_registry.py`, `register_created_issue.py`, `resolve_close_issue.py`, `insert_close_line.py` and `__init__.py`. Each one is a responsibility: persist, register on creation, decide on the next execution and insert into the body.
* **Provider-Neutral Registry (`IssueRegistry`):** the file moved from `.gitpr/conf/github.yml` to **`.gitpr/conf/issue.yml`**, with a `provider` field (default `github`). The legacy `github.yml` is **read** transparently when the new one does not exist and is deleted on the next write/cleanup — migration without user intervention.
* **Self-Ignoring with Precision:** `record()` runs `git check-ignore` before the first write and appends exactly one line to `.gitignore` when the file is not covered — `.gitpr/conf/` is **not** ignored as a whole, because `gitpr.config.yml` is versioned on purpose ([ADR-0016](docs/adr/0016-project-local-pr-base.md)).
* **Registration on Creation:** `register_created_issue()` records the number **and provider** of any supported forge and swallows bookkeeping failures — a local write problem never turns a successful creation into an error. The old `not-github` outcome became `no-provider`.
* **Decision (`resolve_close_issue`):** gates by flags and configuration, but **no longer** by forge; each forge without support degrades to `skipped_reason="not-supported"` instead of being ignored. It checks that the issue is still **open** and **is not a PR** (preferring `IssueInfo.is_open`), deletes dead records (404, closed, PR number) and asks **once**, warning when the PR targets a branch other than the default. 🆕 For a **transferred** issue, the check happens on the **target repository** (`origin_repo`) and the closing line uses the **full URL** of the issue (`closing_line_for_url`).
* **🆕 Transferred Issues in the Registry:** `RegisteredIssue` gained optional `origin_repo` — omitted from YAML when `None`, so old records remain valid. `register_created_issue(origin_repo=...)` receives the source repository when the issue was born in another repository and transferred after F3.
* **Idempotent Line (`insert_close_line`):** detects any existing keyword (`close/closes/closed`, `fix/fixes/fixed`, `resolve/resolves/resolved`, with an optional `owner/repo#N` prefix, case-insensitive) and never duplicates the line; 🆕 dedup also recognizes the **full URL** of the issue.
* **CLI:** `--close-issue` and `--no-close-issue` — mutually exclusive, refused before any prompt or write; `-h` wins the conflict.
* **Wiring in the PR Flow:** `_prepare_close_issue` runs **before** the Stage Selector and reuses the resolved SCM context; `_publish_pr_directly` returns whether the forge actually published; `PrPublishApp.body_published` distinguishes create/update from merely opening an existing PR. The registry is only cleared after a real publication (ADR-007).
* **SCM Contract:** `IssueInfo` (state in the forge's vocabulary, `is_open` and `is_pull_request`), `get_issue()`, `get_default_branch()`, `closing_line()` and 🆕 `closing_line_for_url()` are concrete defaults of the ABC; GitHub, GitLab and Bitbucket implement them (`Closes #N` syntax on GitLab, `close #N` on GitHub/Bitbucket), and Azure DevOps raises `ScmNotSupportedError`.
* **Configuration:** `GITPR_ISSUE_AUTOCLOSE` (default `true`, opt-out), `GITPR_ISSUE_AUTOCLOSE_TIMEOUT` (default `5`, positive int) and 🆕 `GITPR_ISSUE_TRANSFER` (default `false`, opt-in; project override `issue.transfer_enabled` in `.gitpr/conf/gitpr.config.yml`, precedence project → env), exposed in the `issue` category of the TUI.
* **Telemetry:** one `issue_autoclose` row per decision (`asked`, `accepted`, `skipped_reason`).
* **Tests:** 5 files in `tests/issue_autoclose/` (**126 scenarios**) + `tests/test_transfer_issue.py` (**18 scenarios**, at the root) + 🆕 `tests/scm/test_github_subissues.py` (**34 scenarios**, sub-issues and Project board cleanup) + 🆕 `tests/test_subissue_config.py` (**4 scenarios**).
* **Artifacts:** [ADR-0027](docs/adr/0027-multiforge-issue-autoclose.md), `docs/specs/issue-autoclose/` (12 files), `docs/issue-autoclose.*` in **5 languages**, 🆕 `docs/issue-transfer.*` in **5 languages**, `docs/issue-tui-help.*`, `docs/config-tui.*` and `docs/metricas-telemetria.*`, README in the 5 languages and task reports.
* **Documentation:** [docs/issue-autoclose](/docs/issue-autoclose?lang=en)

### **45. PR Base per Project (`src/project_config.py`, `src/ui/pr_base_app.py`)**

* **What it was:** the PR target branch lived only in the machine's `~/.gitpr/.env` (`PR_DEFAULT_BASE`) or was guessed from `origin/HEAD`. A repository targeting `develop` depended on every developer configuring the same variable, and the error (a PR opened against the wrong branch) only showed up on the forge.
* **What it is:** `.gitpr/conf/gitpr.config.yml` — a file **versioned with the project** that carries the PR base, edited by the configuration TUI and validated before any commit/push. A single resolver serves CLI and MCP, so every entry point agrees on precedence and failure rules.
* **Resolver (`src/project_config.py`):** `resolve_pull_request_base()` — `--base` → project file → `PR_DEFAULT_BASE` → `origin/HEAD` detection → `main`. YAML reading/writing preserves foreign keys; idempotent seeding; branch listing; detection of the current branch; verification against the remote.
* **Second Section (`scm:`):** the file also carries `scm.provider` (read/write), with the two sections independent, and it refuses to overwrite an `scm` block that is not a mapping. That override is what wins over remote detection (section 46).
* **Failure Before the PR Is Born:** `BaseBranchError`/`CurrentBranchError`; the base must exist on `origin/<branch>` and differ from the current branch — without `origin` or with a missing ref, the flow stops with an actionable hint instead of opening a doomed PR.
* **Configuration TUI:** `project` category with a `store` attribute (`env` vs `project`), `KIND_BRANCH` and three fields: file path (read-only), target branch (editable) and effective base with origin (read-only).
* **Repair Modal (`src/ui/pr_base_app.py`, 98 lines):** when the target is the current branch itself and the run is interactive, a focused modal asks for the replacement branch and writes it to the project file.
* **CLI:** `--base` goes through `_resolve_pr_target()`; the file is seeded on every invocation inside a repository (help excepted), announced only on the root's interactive path; `GITPR_SKIP_PROJECT_CONFIG_SEED` disables the seed. `gitpr seed` does the same explicitly and idempotently (section 47).
* **Formalized Boundary:** [ADR-0032](docs/adr/0032-project-configuration-seed-segregation.md) separates the **runtime auto-seed** from **explicit provisioning**. 🆕 This boundary became required by test across all five language variants (`test_project_config_seed_docs.py`).
* **MCP:** `publish_pull_request` uses the shared resolver, returns an error envelope for `BaseBranchError` and exposes `warnings` in the payload and in the catalog.
* **Declared Side Effect:** running `gitpr` in a repository now creates the file on first execution. An existing file is never overwritten; if `.gitignore` excludes the path, a warning explains that the value will not be versioned.
* **Tests:** `tests/test_project_config.py` (**49**), `tests/test_project_config_cli.py` (7), `tests/test_pr_base_app.py` (12) + extensions in `test_config_app.py` (94), `test_config_schema.py` (55), `test_config_store.py` (22), `test_mcp_server.py` (118) and `test_core.py` (49).
* **Artifacts:** [ADR-0016](docs/adr/0016-project-local-pr-base.md), [ADR-0032](docs/adr/0032-project-configuration-seed-segregation.md), `docs/plans/develop_natan/20261030_project_pr_base_plansfacts.md`, `docs/survey/20261030_project_pr_base_surveyfacts.md`, and `docs/config-tui.*`/`docs/install-wizard.*`/`docs/pr-descricao-padrao.*`/`docs/pull-request-publication.*` in the 5 languages.
* **Documentation:** [docs/pull-request-publication](/docs/pull-request-publication?lang=en)

### **46. SCM Configuration per Repository and per Forge (`src/scm_settings.py`)**

* **What it was:** the forge (`GITPR_SCM_PROVIDER`), the token (`GITPR_SCM_TOKEN_ENCRYPTED`) and the base URL were **machine-global** settings in `~/.gitpr/.env`. One machine could no longer serve more than one forge at a time, the wrong credential went to the wrong host when a repository's remote changed, and any unrecognized self-hosted host was silently mapped to GitHub.
* **What it is:** the forge and the credential became **properties of the repository** ([ADR-0028](docs/adr/0028-per-provider-scm-settings.md)). A single resolver answers "which forge, which token, which base URL apply here?" for all surfaces.
* **Resolution Order (`resolve_provider_choice`):** project override (`scm.provider` in `.gitpr/conf/gitpr.config.yml`) → `detect_provider_from_remote(origin, default=None)` → `github`. An unknown forge value in the project file is **ignored with a warning**, never fatal; `default=None` lets the wizard distinguish "recognized as GitHub" from "not recognized" and **ask** instead of assuming.
* **Fixed Regression:** `detect_provider_from_remote` returned `default` **before** testing `github`, so every `github.com` remote was "unknown" when the caller requested `default=None`. A regression test covers HTTPS and SSH.
* **Explicit Fallback Warning:** `_default_provider_warning()` is emitted by `resolve_scm_settings` when a remote exists but the forge came from the default. Without a remote, the warning does **not** appear, and a project override silences it.
* **One Slot per Forge:** `GITHUB_TOKEN_ENCRYPTED`, `GITLAB_TOKEN_ENCRYPTED`, `BITBUCKET_TOKEN_ENCRYPTED`, `AZURE_DEVOPS_TOKEN_ENCRYPTED` (Fernet) and the corresponding `*_BASE_URL`. The raw `GITPR_SCM_TOKEN` remains the global CI/CD override and is tried first on every provider.
* **Single Idempotent Migration (`migrate_legacy_scm_config`, under a lock):** moves `GITPR_SCM_PROVIDER` + `GITPR_SCM_TOKEN_ENCRYPTED` + `GITPR_SCM_BASE_URL` into the slot of the forge they name, **never overwrites** an already filled slot, removes the legacy lines and keeps working when `.env` is read-only (degrades to the process environment, `persisted=False`).
* **🆕 The Fallback Path Is Documented:** [ADR-0033](docs/adr/0033-per-repo-scm-provisioning-migration.md) and all five variants of `docs/scm-multiforge.*` explicitly describe that, when the credentials file cannot be written (`PermissionError`), the value lives in `os.environ` and the migration reports `persisted=False` — instead of pretending it wrote. An operator on CI/read-only containers is no longer surprised.
* **Wizard (`gitpr --init`):** persists **only on success**, writes to the chosen forge's slot, offers the stored base URL as the prompt default (non-GitHub) and only writes `scm.provider` in the project file when the chosen forge differs from the detected one — the file is committed and shared with the team.
* **Configuration TUI:** editable `PROJECT_SCM_PROVIDER` line and read-only `PROJECT_EFFECTIVE_PROVIDER` line (forge in use + origin), tokens and base URLs of all forges always listed, token test against the slot's own host and a `gitlab` group.
* **Converted Surfaces:** `src/main.py`, `src/metrics.py`, `src/release_engine.py` and `src/mcp_server.py` resolve through `get_scm_settings()` and propagate the resolver's warnings.
* **Non-Interactive Never Asks:** `validate_or_request_scm_token(..., allow_prompt=False)` in hooks, MCP and CI returns "run `gitpr --init`", does not delete the saved credential and still uses a validated token that could not be persisted.
* **Tests:** `tests/scm/test_scm_settings.py` (**28 scenarios** 🆕, was 24) + `tests/scm/test_factory.py` (**15** 🆕, was 14) + `tests/scm/test_init_wizard.py` (**21** 🆕, was 20) + extensions in `test_azure_devops_provider.py` (51), `test_bitbucket_provider.py` (49), `test_gitlab_provider.py` (56) and `tests/test_tui_issue_token.py` (8).
* **Artifacts:** [ADR-0028](docs/adr/0028-per-provider-scm-settings.md), [ADR-0033](docs/adr/0033-per-repo-scm-provisioning-migration.md), `docs/plans/develop_natan/20261107_per_provider_scm_settings_plansfacts.md`, `docs/plans/develop_natan/20261110_scm_per_repo_migration_note_plansfacts.md`, `docs/scm-multiforge.*` (5 languages) and the `docs/plans/glossary-scm-multiforge.md` glossary.
* **Documentation:** [docs/scm-multiforge](/docs/scm-multiforge?lang=en)

### **47. `gitpr seed` Subcommand — Local Configuration Bootstrap (`src/core.py`, `src/main.py`)**

* **What it was:** the project's local configuration (PR base, smart excludes, linter rules) was born **as a side effect** of the root callback and of the skill download. There was no way to seed explicitly, repeatably and idempotently — and a CI that depended on those files only found out on the second run.
* **What it is:** `gitpr seed` (and the global `-sd/--seed` flag) promote the bootstrap to a first-class operation. `seed_project_configuration()` creates:
  * `.gitpr/conf/gitpr.config.yml` (PR base, via `ensure_project_config`);
  * `.gitpr/conf/gitpr.smart-excludes.json` (project exclusions);
  * `.gitpr/skill/.gitpr.linter.yml` (local linter rules).
* **Never Destroys Without a Request:** an existing file is **never** overwritten; `--force/-f` overwrites on purpose, and `--all/-a` also includes the download of all AI skills. The function returns a structured summary (`config`, `smart_excludes`, `linter`, `skills_downloaded`) and the command records the `seed` metric.
* **Boundary with the Auto-Seed:** [ADR-0032](docs/adr/0032-project-configuration-seed-segregation.md) formalizes the segregation: the root callback/`--install` keeps seeding **only** `gitpr.config.yml` on first use, while the complete provisioning is always explicit through `gitpr seed`. The `GITPR_SKIP_PROJECT_CONFIG_SEED` opt-out covers CI and monorepos.
* **🆕 Documented and Translated in All 5 Languages:** all four variants of `docs/config-tui.*` and `docs/pull-request-publication.*` now describe the opt-out and the migration note, with structural parity verified by test.
* **5-Step Installation Wizard:** **1)** Project Local Configuration, **2)** Skill Templates, **3)** Git Hooks, **4)** MCP Configuration, **5)** API Key. Skipping became explicit.
* **Compatibility:** `generate_skill_template()` keeps auto-seeding the smart-excludes; `ensure_project_config()` and `download_skill_file()` gained the `force` parameter while keeping the no-clobber default.
* **Help:** `HELP_MAP["seed"]` points to `docs/install-wizard.md` and describes `--force`/`--all`.
* **Tests:** `tests/test_seed_command.py` (**8 scenarios**) + 🆕 `tests/unit/test_project_config_seed_docs.py` (**4 scenarios**, ADR-0032 contract parity).
* **Artifacts:** `docs/install-wizard.*` (5 languages), [ADR-0032](docs/adr/0032-project-configuration-seed-segregation.md), `docs/plans/develop_natan/20261105_seed_local_conf_plansfacts.md`, survey and walkthrough, and the **Project configuration seed** term in `CONTEXT.md`.
* **Documentation:** [docs/install-wizard](/docs/install-wizard?lang=en)

---

### **48. Native GitHub Sub-issues and Project Board Cleanup (`src/infrastructure/scm/`, `src/ui/issue_app.py`, `src/project_config.py`)**

* **What it is:** when creating an issue via the TUI (`-is`), GitPR can link it as a **sub-issue** of a parent issue on GitHub (GraphQL `addSubIssue`) and optionally **remove the issue from the Project boards** it became part of after linking.
* **Two-level opt-in:** `GITPR_ISSUE_SUBISSUE` (env/`.env`, default `false`, not seeded) and `issue.sub_issue_enabled` in `.gitpr/conf/gitpr.config.yml`; `resolve_issue_subissue_enabled()` in `src/project_config.py` decides with **project → env** precedence, mirroring `GITPR_ISSUE_TRANSFER`. The `--parent N` flag turns the flow on even when the configuration is off.
* **Flag `--parent` (`-is --parent N|#N|URL`):** accepts a number, `#N` or the full URL `https://github.com/owner/repo/issues/N` — `parse_issue_url()` in `github_provider.py` (re-exported by `src/infrastructure/scm/__init__.py`) returns `(RepoRef, number)` and ignores `www.`, query, fragment and trailing slash. `--remove-from-projects` requests Project board cleanup. Using either flag without `-is` raises `click.UsageError` (exit 2); `HELP_MAP["parent"]` and `HELP_PRIORITY` document the pair.
* **🆕 Cross-repo parent:** when the URL points to another `owner/repo`, `_normalize_parent_repo()`/`_pending_parent_repo` store the parent's `RepoRef` and the link is created with `add_sub_issue(issue_number, parent_number, parent_repo=...)`; even if linking fails, `TransferIssueScreen` is **not** opened — the issue remains in the creation repository and the warning is shown.
* **TUI (`src/ui/issue_app.py`):** the **Create as Sub-issue?** switch (`#create_sub_issue`, off by default) reveals the **Parent Issue #** field (`#parent_issue`); `--parent` turns the switch on and pre-fills the field. An invalid value yields the warning "⚠️ Sub-issue requested, but the parent issue number is missing or invalid; the issue was created without the link." and the issue is created without a link. Messages render `owner/repo#N` for cross-repo parents.
* **SCM Contract:** `ScmProvider.add_sub_issue(issue_number, parent_number, parent_repo: RepoRef | None = None)` gained the optional `parent_repo` (the parent node is resolved in `parent_repo or repo`); unsupported forges raise `ScmNotSupportedError`, and the flow degrades with the warning "sub-issue linking is not supported".
* **Paginated and decoupled Project board cleanup:** `remove_issue_from_projects()` iterates `projectItems` with `pageInfo { hasNextPage endCursor }` until `hasNextPage=false` (fixing removal that stopped at the first page) and runs in its own block, with independent `try/except` and warning from linking ("failed to remove from Project boards"). Retry waits `project_cleanup_delay` (default **2.5 s**) for GitHub Projects automation to complete, runs up to **2 passes** and stops when a pass after a removal returns 0, accumulating total `removed`.
* **Schema field and Configuration TUI:** `GITPR_ISSUE_SUBISSUE` lives in category `issue`, last row of the Issue tab, label **Ask to Create as Sub-issue**, `KIND_BOOL`, default `false`, `store=STORE_PROJECT`, `doc="sub-issues.md"` — `FieldRow` gained the **📚 Documentation** line (`#docopen_<key>` + URL `#docurl_<key>`), opening `doc_url(field.doc)` with the active `?lang=`.
* **Tests:** `tests/scm/test_github_subissues.py` (**34 scenarios**), `tests/test_subissue_config.py` (**4 scenarios**), plus the contract in `tests/scm/test_contract.py` (44) and configuration in `tests/test_config_app.py` (100) and `tests/test_config_schema.py` (59).
* **Artifacts:** `docs/sub-issues.*` in **5 languages** (new topic), `docs/issue-tui-help.*`, `docs/config-tui.*`, `docs/gitpr-issue-option.*`, `docs/issue-autoclose.*`, `README*` (5), `.gitpr/reports/pr_desc/develop_natan_20261225165556_PR_DESC.md` (close #352) and task reports from 2026-12-23 to 2026-12-26.
* **Documentation:** [docs/sub-issues](/docs/sub-issues?lang=en)

---

## **📊 Tests and Quality**

| Test File | Scenarios | Focus |
|-----------|-----------|-------|
| `tests/test_ascii_chart.py` | 9 | Compact formatting, empty states, histogram, time series, tabs and tab switching |
| `tests/test_blame_engine_ranges.py` | 7 | Blame by line range in a file |
| `tests/test_blame_metrics.py` | 7 | Blame metrics: depth, commits, duration |
| `tests/test_baseline_cli.py` | 54 | `baseline` group: create/show/validate/update/suppress/unsuppress |
| `tests/test_changelog_builder.py` | 22 | Changelog builder: sections, translatable headings, contributors, links and dates |
| `tests/test_chat_backend.py` | 19 | Chat memory, persistence, slash commands |
| `tests/test_check_cli.py` | 5 | `check` CLI: options, formats, exit codes |
| `tests/test_cli_help.py` | 9 | `-h` before the subcommand: help rendered, TUI never opened |
| `tests/test_commit_app.py` | 17 | `CommitApp`: mount, Stage Selector, auto-stage, skip, cancel, confirm, success/failure, auto-exit, headless flow (skipped on Windows) and routing with/without TTY |
| `tests/test_commit_classifier.py` | 30 | Conventional Commits classification + `pr_number_from_merge()` on all 4 forges |
| `tests/test_config_app.py` | 100 🆕 | Configuration TUI: mount, categories, dirty tracking, F2 blocked, Ctrl+R, search, secrets, `project` stores, Smart Excludes panel and the 📚 Documentation button per field |
| `tests/test_config_cli.py` | 9 | `config` subcommand registration, `-h`, lazy import, clean stdout |
| `tests/test_config_issue_autoclose.py` | 10 | Configuration getters and issue autoclose schema fields |
| `tests/test_config_schema.py` | 59 🆕 | Derived `DEFAULT_CONFIG` coverage, no duplicates, categories/kinds (including `KIND_FLOAT`), `seeded`, skills section, banner, palette and `ConfigField.doc`/`GITPR_ISSUE_SUBISSUE` |
| `tests/test_config_store.py` | 22 | Round-trip in the temporary `.env`, comments and order preserved, idempotent `remove_config_value()` |
| `tests/test_config_suggest_reviewers.py` | 8 | Suggested reviewers configuration (keys and defaults) |
| `tests/test_config_validation.py` | 40 | Types, enums, templates, `validate_ai_key()` with mocked SDK (401 vs. network vs. ollama) |
| `tests/test_core.py` | 49 | Main flows, git diff, PR generation, timing, staging, co-authorship, hook language, PR base |
| `tests/test_diff_failure_cli.py` | 3 | Exit code 1 on git failure, 0 on empty diff, fail-open on `--hook` |
| `tests/test_diff_parser.py` | 26 | Line/hunk diff parser, `summarize_patch()` and `split_patch_sections()` |
| `tests/test_doc_links.py` | 14 🆕 | Site `?lang=` contract, dynamic `doc_url()`, TUI links, 5-language parity and `TestDocsRelativeLinks` (scans all top-level `docs/*.md`) |
| `tests/test_explain_command.py` | 4 | `explain` CLI: success, missing key, empty diff, contextual help |
| `tests/test_external_linters.py` | 33 | Checkstyle bridge: XML parser, subprocess, diff crossing, report |
| `tests/test_full_diff_encoding.py` | 9 | Real repository with a Latin-1 file + binary hunk guard (fast path, collapse, density, defensive collapse in `generate_pr_content`) |
| `tests/test_i18n.py` | 27 🆕 | Parity between languages, missing/orphan keys, identity and the AST guard `TestDisplayedTextUsesI18n` (5 scenarios) — ✅ green, 0 missing, 0 orphans |
| `tests/test_install_wizard.py` | 3 | Interactive installation assistant (5 steps) |
| `tests/test_issue_by_pr.py` | 7 🆕 | Retroactive PR issue: `title`/`description` in providers, `build_pr_issue_context`, `PrPickerApp`, `record_in_registry`, `learn_more_doc`, CLI validations and transfer flow |
| `tests/test_issue_engine.py` | 4 | Structured issue draft |
| `tests/test_linter_metrics.py` | 4 | Linter metrics: errors, warnings, duration |
| `tests/test_linter_presets.py` | 5 | Linter presets: resolution and forced re-download |
| `tests/test_main_suggest_reviewers.py` | 8 | `--no-suggest-reviewers` flag in the CLI and in the contextual help |
| `tests/test_map_reduce_chunking.py` | 10 | Per-provider threshold resolution, env precedence, cap, invalid input and the three cascade levels |
| `tests/test_mcp_prompts.py` | 11 | MCP prompt templates and language fallback |
| `tests/test_mcp_server.py` | 118 🆕 | MCP tools (18), resources (19), annotations, patching, direct CLI, offload, extension contract, PR base and the complete editor list in the `--install` error |
| `tests/test_mcp_server_e2e.py` | 6 | Real MCP server via subprocess + JSON-RPC stdio |
| `tests/test_mentor_cli.py` | 4 ✅ | `mentor` CLI and `--mentor` opt-in — patches in `src.main` |
| `tests/test_metrics.py` | 175 | **Ledger**: synchronous write, export, bundle/merge, migration, renderers, cost, currency, quality, modules, providers, cycle, Token Trend and Latency Histogram |
| `tests/test_net_timeouts.py` | 12 | Network/AI timeouts — aligned with the real 180s default |
| `tests/test_plugins.py` | 17 | Plugin discovery, linter rule merge, MCP prompts |
| `tests/test_policy_cli.py` | 26 | `policy` group: list/show/validate/use/off/install/init, confirmation and lockfile |
| `tests/test_pr_base_app.py` | 12 | PR base switch modal: headless mount, choice and cancellation |
| `tests/test_pr_publish_app.py` | 59 | PR Publisher TUI: screens, flows, suggested reviewers, `NoticeScreen`, merge modal, `body_published` |
| `tests/test_pr_publish_linter_modal.py` | 4 | Linter error modal: abort, no-verify |
| `tests/test_pre_save.py` | 3 | --pre-save flag and JSON payload |
| `tests/test_project_config.py` | 49 | `project_config`: path, YAML, seed, base resolver, `scm` section, validation against the remote |
| `tests/test_project_config_cli.py` | 7 | Project base wiring in the CLI |
| `tests/test_release_cli.py` | 4 | Release CLI: options, help with documented epilog |
| `tests/test_release_engine.py` | 61 | **Changelog-anchored cutoff, `_drop_released()`, links, PR map by merge commit**, language front matter |
| `tests/test_reviewer_resolution.py` | 18 | Resolution ladder, partial-name rejection, dedup, failure tolerance |
| `tests/test_reviewer_suggestion.py` | 18 | Reviewer suggestion logic (ranking, exclusion, top-N, `last_commit_hash`) |
| `tests/test_risk_cli.py` | 4 | `risk` CLI: `--file`, `--format json`, `--base`, `--no-history` |
| `tests/test_security_ruleset.py` | 77 | Embedded ruleset matrix: regex, placeholders, level, wildcard, merge, translations |
| `tests/test_seed_command.py` | 8 | `gitpr seed`/`--seed`: creation, idempotency, force, `--all`, metrics |
| `tests/test_skill_command.py` | 10 | Skill template download and validation |
| `tests/test_skill_context.py` | 20 | `get_skill_context()` with `quiet=True`, fallbacks, PR artifact guard |
| `tests/test_skill_frontmatter.py` | 11 | `split_front_matter()`: BOM, CRLF, malformed YAML, language allowlist |
| `tests/test_skill_templates.py` | 99 | Parametrized sweep of **every published template** against embedded references |
| `tests/test_smart_excludes.py` | 17 | Smart pathspec filter, forced re-download, binary families |
| `tests/test_subissue_config.py` | 4 🆕 | `GITPR_ISSUE_SUBISSUE` and `issue.sub_issue_enabled`: schema, default, project → env precedence |
| `tests/test_suggest_reviewers.py` | 19 | Suggested reviewers in the PR flow + blame summary |
| `tests/test_tests_command.py` | 4 | `tests` group and `generate` CLI, `--finding` and epilog with link |
| `tests/test_thinking_words.py` | 5 | Loading, parsing with `;` separator and forced reload |
| `tests/test_transfer_issue.py` | 18 🆕 | `TransferTargetRepo`, `list_transferable_repos`/`transfer_issue` (GitHub GraphQL/GitLab REST), config/env, `TransferIssueScreen`, `origin_repo`, full URL in autoclose and the cross-repo parent path |
| `tests/test_tui_issue_token.py` | 8 | `allow_prompt=False`: never asks, never deletes, points to `gitpr --init` |
| `tests/test_updater.py` | 55 | **PyPI gate**: elapsed TTL, legacy/corrupted cache, atomic write, `force`, `bounded_urlopen`, PEP 440 comparator, pre-release, strict skip switch and subcommand gate |
| `tests/test_usage_log.py` | 27 | Usage log: date-derived name, synchronous write, silence, multi-forge `_repo_label()` |
| `tests/test_version_bump.py` | 17 | Semantic bump: major/minor/patch, targets and validation |
| `tests/test_web_links.py` | 26 | Remote normalization (https/ssh/scp/credentials/port) and URL patterns per forge |
| `tests/application/use_cases/test_activate_policy_pack.py` | 27 | Pack activation, lockfile, refusals |
| `tests/application/use_cases/test_baseline_gate.py` | 40 | Gate: load, classification, annotation, layers and abort |
| `tests/application/use_cases/test_baseline_summary.py` | 12 | Read-only baseline view for MCP/IDE |
| `tests/application/use_cases/test_calculate_risk.py` | 5 | Diff/findings/tests/history correlation, degradation |
| `tests/application/use_cases/test_create_baseline.py` | 30 | Creation/update with provenance and preservation of decisions |
| `tests/application/use_cases/test_generate_mentor_explanation.py` | 5 | Batches, severity, cache hit, missing key |
| `tests/application/use_cases/test_generate_pr_explanation.py` | 3 | Explain use case: provider dict and missing key |
| `tests/application/use_cases/test_generate_test_file.py` | 5 | Test generation use case: provider dict and raw string |
| `tests/application/use_cases/test_install_policy_pack.py` | 10 | Pack installation, origins and conflicts |
| `tests/application/use_cases/test_run_check.py` | 8 | Check orchestration: order, degradation, exit codes |
| `tests/application/use_cases/test_suppress_finding.py` | 29 | Suppression/removal in the four scopes |
| `tests/application/use_cases/test_validate_policy_pack.py` | 23 | Validation: closed schema, checksum, compatibility |
| `tests/badge/test_badge_append.py` | 10 🆕 | Idempotent badge append to the PR body (BadgeForge marker and legacy shields.io) |
| `tests/badge/test_badge_builder.py` | 19 | BadgeForge Markdown composition (`?logo=gitpr`, `.svg`), new `_escape` (`_`→`__`, space→`_`, `/`→`%252F`), color rule and `flat`/`flat-square`/`plastic`/`for-the-badge` styles |
| `tests/badge/test_badge_cli.py` | 16 🆕 | `gitpr badge` command: snippet, `--readme`, `--style` (including `plastic`) |
| `tests/badge/test_badge_data.py` | 7 | Alert counting; `None` with no rules configured |
| `tests/badge/test_badge_offline.py` | 6 | Offline guard (network forbidden, loopback excepted) |
| `tests/badge/test_badge_optout.py` | 17 | `GITPR_BADGE=false` on every publication path |
| `tests/badge/test_badge_paths.py` | 10 ✅ | Single injection point in both publishers |
| `tests/demo/test_demo_app.py` | 22 | Tour TUI: navigation, screens, help modal |
| `tests/demo/test_demo_isolation.py` | 14 | The tour touches neither `~/.gitpr` nor the network |
| `tests/demo/test_demo_runner.py` | 33 | `DemoState` state machine: advance, back, completed, text mode |
| `tests/demo/test_demo_scenarios.py` | 47 | Integrity of the recorded scenarios (hunk arithmetic) in the 5 languages |
| `tests/demo/test_demo_text_mode.py` | 18 | Plain-text output (`--no-tui`) for CI and recordings |
| `tests/demo/test_fake_ai_provider.py` | 21 | Fake provider contract: mirrors `call_ai_model` argument by argument |
| `tests/domain/baseline/test_baseline_comparator.py` | 21 | Classification, status counts, `resolved`→`new` |
| `tests/domain/baseline/test_baseline_fingerprint.py` | 12 | Golden digest, raw line never stored, stability |
| `tests/domain/baseline/test_baseline_manifest.py` | 26 | Canonical JSON, checksum, unknown keys, invariants |
| `tests/domain/baseline/test_baseline_types.py` | 15 | Persisted statuses, scopes and precedence |
| `tests/domain/baseline/test_suppression_policy.py` | 52 | Layers, specificity, overrides, overdue debt |
| `tests/domain/check/test_check_config.py` | 3 | CLI > env > defaults precedence |
| `tests/domain/check/test_check_output.py` | 3 | Format dispatch and atomic write |
| `tests/domain/check/test_check_types.py` | 8 | Severity in 3 levels, spec aliases, summary |
| `tests/domain/finding/test_finding_types.py` | 3 | Canonical finding type: `snippet_hash`, `rule_version` |
| `tests/domain/linter/test_sast_finding_mapper.py` | 2 | Uniform formatting and `[Gitleaks + Regex]` deduplication |
| `tests/domain/linter/test_structured_findings.py` | 44 | `findings_out`: structured findings and the new-side line counter |
| `tests/domain/mentor/test_mentor_explanation_builder.py` | 8 | Pure builder: epistemic honesty, URLs removed, order preserved |
| `tests/domain/policy/test_policy_checksum.py` | 15 | Pack SHA-256 and manual-edit detection |
| `tests/domain/policy/test_policy_compatibility.py` | 22 | Version and credential compatibility |
| `tests/domain/policy/test_policy_manifest.py` | 42 | Closed schema, `baseline:` block, manifest errors |
| `tests/domain/policy/test_policy_resolver.py` | 47 | Precedence, layered composition, active pack × base |
| `tests/domain/pr/test_explain_section_builder.py` | 6 | Markdown rendering, tolerant parsing, `[FILL]`, dict payload and `None` |
| `tests/domain/risk/test_risk_calculator.py` | 5 | 50/30/20 formula, 0–100 clamp, mandatory elevation |
| `tests/domain/risk/test_risk_rules.py` | 5 | Weights, thresholds, critical path glob, override YAML |
| `tests/domain/tests_generation/test_framework_detector.py` | 11 | Detection by config, manifest and directory; override; warned failure |
| `tests/domain/tests_generation/test_scaffold_builder.py` | 7 | Conventional path per framework (Laravel, Pytest, JS/TS) |
| `tests/fix/test_apply_fix.py` | 53 | Full use case: review → AI → validate → classify → dry-run/apply |
| `tests/fix/test_chat_shared_extractor.py` | 8 | Extractor shared between chat and `fix` |
| `tests/fix/test_fix_cli.py` | 31 | Subcommand routing, options, dry-run default, `--force` |
| `tests/fix/test_fix_history.py` | 21 | `.gitpr/fix_history.json` ledger: atomic write, read |
| `tests/fix/test_fix_settings.py` | 10 | The five `GITPR_FIX_*` and the invalid-value fallbacks |
| `tests/fix/test_patch_applier.py` | 19 | `git apply` wrapper: check/apply/reverse, branch, status |
| `tests/fix/test_patch_extractor.py` | 13 | Fenced blocks → validated unified diff |
| `tests/fix/test_patch_safety_classifier.py` | 22 | safe/review_required/experimental matrix and reason codes |
| `tests/fix/test_resolve_last_review.py` | 13 | Last review selection, exclusion of file reviews |
| `tests/fix/test_rollback_fix.py` | 14 | `--rollback`: reverse and the three refusals |
| `tests/infrastructure/baseline/test_local_baseline_repository.py` | 24 | Single reader/writer: atomic write, checksum, repair |
| `tests/infrastructure/ci/test_junit_builder.py` | 2 | JUnit XML: failure/system-out |
| `tests/infrastructure/ci/test_masking.py` | 6 | Credential masking before serializing |
| `tests/infrastructure/ci/test_sarif_builder.py` | 2 | SARIF 2.1.0 and `tool.driver.rules` |
| `tests/infrastructure/git/test_risk_history_reader.py` | 4 | Safe `git log`: commits, bugs and reverts over 90 days |
| `tests/infrastructure/git/test_test_matcher.py` | 5 | Test ↔ production matching by convention |
| `tests/infrastructure/linter/external/test_bandit_bridge.py` | 3 | Bandit bridge: availability, parsing, mapping |
| `tests/infrastructure/linter/external/test_base_bridge.py` | 4 | ABC: hardened subprocess, timeout, missing binary |
| `tests/infrastructure/linter/external/test_gitleaks_bridge.py` | 4 | Gitleaks bridge: secret masking, per-file scope |
| `tests/infrastructure/linter/external/test_semgrep_bridge.py` | 3 | Semgrep bridge: JSON parsing, severity, non-Python skip |
| `tests/integration/test_baseline_effect_on_review_linter_risk.py` | 34 | Real baseline effect on review, lint and risk in a real repository |
| `tests/integration/test_baseline_exit_code_contract.py` | 8 | Exit code 1 for an inapplicable baseline and 2 in `check` |
| `tests/integration/test_policy_effect_on_review_linter_risk.py` | 31 | Real pack effect on review, lint and risk (with an autouse network guard) |
| `tests/issue_autoclose/test_close_issue_wiring.py` | 26 | PR flow wiring: flags, prompt, real publication, registry cleanup |
| `tests/issue_autoclose/test_insert_close_line.py` | 19 | Idempotent insertion and recognition of closing keywords |
| `tests/issue_autoclose/test_issue_registry.py` | 26 | Local registry: round-trip, atomicity, corruption, `.gitignore`, repo match, `github.yml` migration |
| `tests/issue_autoclose/test_register_created_issue.py` | 13 | Post-creation registration: multi-forge, persisted provider, swallowed failures |
| `tests/issue_autoclose/test_resolve_close_issue.py` | 42 | Decision tree: gates, `is_open`, PR, dead records, `not-supported`, confirmation |
| `tests/review/test_diff_normalizer.py` | 20 | Newlines, diff validation, smart-excludes in Python |
| `tests/review/test_diff_source.py` | 12 | `DiffOrigin`/`DiffSource`: provenance, `cache_scope`, `is_remote` |
| `tests/review/test_remote_pr.py` | 40 | Orchestration: gates, PR, diff, linter, optional comment |
| `tests/review/test_review_pr_cli.py` | 25 | `review-pr` CLI: options, rejections before the AI, `--post-comment` |
| `tests/scm/test_azure_devops_provider.py` | 51 | Azure DevOps provider: org/project, PRs, `ScmNotSupportedError`, issue read-back |
| `tests/scm/test_bitbucket_provider.py` | 49 | Bitbucket provider: Basic auth, workspace, PRs, `close #N` |
| `tests/scm/test_contract.py` | 44 | `ScmProvider` contract: signatures, dataclasses, errors, issue defaults |
| `tests/scm/test_factory.py` | 15 | `resolve_scm_provider()` + `detect_provider_from_remote()` with `default=None` and GitHub recognized |
| `tests/scm/test_github_api_shim.py` | 18 | Deprecated `github_api` shim → delegates to the provider |
| `tests/scm/test_github_provider.py` | 83 🆕 | GitHub provider: REST, headers, PRs, issues, releases, reviewer read-back and **`TestParseRepoRef`** (github.com HTTPS/SSH, Enterprise HTTP/SSH/port/credential and rejection of malformed paths) |
| `tests/scm/test_github_subissues.py` | 34 🆕 | Native sub-issues (`addSubIssue`, `parent_repo`), `parse_issue_url()`, pagination and retry of `remove_issue_from_projects()`, degradation on unsupported forges |
| `tests/scm/test_gitlab_provider.py` | 56 | GitLab provider: API v4, namespace, synthesized headers, `overflow`, `Closes #N` |
| `tests/scm/test_init_wizard.py` | 21 | `--init` wizard: forge detection, per-forge slot, validation, persistence, real GitHub without override |
| `tests/scm/test_release_publish.py` | 8 | Release publication per forge (GitHub/GitLab) |
| `tests/scm/test_scm_settings.py` | 28 | Forge/credential resolver: precedence, legacy migration, fallback warning, read-only |
| `tests/split/test_apply_split_plan.py` | 11 | The only mutating module: selective staging, one commit per group |
| `tests/split/test_generate_split_plan.py` | 12 | Diff → units → groups → conflict pre-validation → messages |
| `tests/split/test_hunk_grouper.py` | 18 | Prompt, budget/trimming, AI call, response validation |
| `tests/split/test_hunk_parser.py` | 18 | `parse_units()`/`build_patch()`: text ↔ model, pure |
| `tests/split/test_selective_stager.py` | 11 | Subset staging, check against HEAD, clean index |
| `tests/split/test_split_cli.py` | 31 | Split CLI: options, dry run default, `--apply` |
| `tests/unit/test_version_consistency.py` | 5 ✅ | Version SSOT: `pyproject.toml`, `CLAUDE.md` and `GEMINI.md` against `src.updater.__version__` — ✅ green, docs at 1.10.1 |
| `tests/unit/test_check_ci_docs_parity.py` | 3 | 5-language and 7-section parity of `docs/check-ci.*` + ADR-0029 + references in `action.yml` |
| `tests/unit/test_auto_update_docs_parity.py` | 4 | Notice, accepted literals, `GITPR_SKIP_UPDATE_CHECK` and ADR-0034 across all 5 languages |
| `tests/unit/test_docs_translation_parity.py` | 3 | Generic structural parity guard: `_EN_ONLY` empty and no exception for `pull-request-publication` |
| `tests/unit/test_marketplace_publishing_guide_docs_parity.py` | 4 | Marketplace guide in 5 languages: tokens, stages and credentials wizard |
| `tests/unit/test_marketplace_wizard_syntax.py` | 3 | Presence/shebang, wizard markers and stages, static `bash -n` |
| `tests/unit/test_project_config_seed_docs.py` | 4 🆕 | Section `9.4`, `[!IMPORTANT]` and `GITPR_SKIP_PROJECT_CONFIG_SEED` in all 5 variants of `pull-request-publication` and `config-tui`, GitHub-slug anchor, ADR-0032 and terms in `CONTEXT.md` |
| `tests/unit/test_scm_multiforge_docs_parity.py` | 3 | SCM provisioning note in 5 languages + `persisted=False`/`os.environ`/`PermissionError` in §3.1 and ADR-0033 |
| `tests/sync_i18n.py` | — | i18n coverage verification script (scaffold; never executed) |

**Total:** **3554 scenarios collected in 171 test modules** (68 at the root + 12 in `tests/application/use_cases/` + 10 in `tests/fix/` + 11 in `tests/scm/` + 10 in `tests/infrastructure/` + 21 in `tests/domain/` + 7 in `tests/badge/` + 6 in `tests/demo/` + 6 in `tests/split/` + 5 in `tests/issue_autoclose/` + 4 in `tests/review/` + 3 in `tests/integration/` + **8 in `tests/unit/`**; **+56 scenarios, +2 files** since the previous report).

**Quality notes for this version:**
- **🆕 Two new modules covering native sub-issues:** `tests/scm/test_github_subissues.py` (34 scenarios) for `addSubIssue`, `parse_issue_url()`, Project board cleanup pagination/retry and degradation on unsupported forges, and `tests/test_subissue_config.py` (4) for `GITPR_ISSUE_SUBISSUE`/`issue.sub_issue_enabled` — born in commits `07e67fb`, `e765050`, `bb7c35b` and `db0b1c3`.
- **🆕 The `TestDisplayedTextUsesI18n` AST guard entered `tests/test_i18n.py`:** 5 scenarios that fail if any displayed literal in `DISPLAY_SINKS`/`MCP_DECORATORS` does not go through `__()`; the `ALLOWED_DISPLAY_LITERALS` allowlist covers the three technical identity keys.
- **🆕 `tests/test_doc_links.py` gained `TestDocsRelativeLinks`:** 3 scenarios that scan **all** top-level `docs/*.md` and reject broken relative links — accompanying the ADR consolidation into `docs/adr/0001`–`0035`.
- **✅ All 4 failures from the previous report were cleared:** the 37 missing keys and 1 orphan key were fixed across all six dictionaries (`__lang_version__` v0.0.46), and `CLAUDE.md`/`GEMINI.md` were aligned to 1.10.1 = `src.updater.__version__` in the bump commit (`9132bf5`).
- **✅ Full suite green on this generation:** `python -m pytest -q` → **3551 passed, 3 skipped, 252 subtests passed in 810.03s (0:13:30)**, exit 0, 12 warnings (expected `DeprecationWarning` from the `github_api` shim); `pytest --collect-only -q` confirms **3554 scenarios in 171 modules**.
- **✅ Release 1.10.1 published:** PyPI serves **1.10.1**; the `v1.10.0` tag is aligned at `81a015c` (PR #348) and 1.10.1 closed the loop — section `## [1.10.1] - 2026-12-26` in `CHANGELOG.md`, artifact `.gitpr/reports/release/develop_natan_20261226091153_RELEASE.md`, bump `9132bf5`, PR #358 merge (`fb8f1cc`) and tag `v1.10.1` at `fb8f1cc`.
- **✅ Documentation parity shrank to 5 debts:** `_EN_ONLY = {}` and `_PARITY_EXCEPTIONS` retains `check-ci`, `git-hooks-locais`, `git-status`, `linter-regras-customizadas` and `mentor-mode` — `ARCHITECTURE` and `skill-template` left after the doc rewrite/refresh (24/12 and 26/12). Any new document at the root of `docs/` needs all four translations, or CI intentionally fails.
- **⚠️ No parity test for the extension bundles:** the `pt-pt` files were verified by manual script (keys and `{n}` placeholders); nothing in the suite prevents a new `package.nls.*` from being born incomplete. This window did not touch the extension.
- **`tests/conftest.py` remains hermetic:** `GITPR_SHOW_LOGS=false`, `GITPR_SKIP_UPDATE_CHECK=true`, `GITPR_LANG=en_us`, `GITPR_LINTER_SECURITY=false`, `LANG_VERSION` at the code version and `GITPR_SKIP_PROJECT_CONFIG_SEED=true`.
- **Network guard in several places:** `tests/demo/conftest.py`, `tests/badge/conftest.py`, `tests/integration/conftest.py` and `tests/split/conftest.py`.
- **Real git fixtures:** `tests/fix/git_fixture.py`, `tests/split/git_fixture.py` and `tests/test_full_diff_encoding.py`.
- **The extension suite is separate:** 7 Mocha scenarios in `extensions/vscode/src/test/mcp_client.test.ts`, of which 1 really integrates with the Python MCP server over stdio; it does not enter the pytest count.
- **CI runs on Python 3.10 and 3.13** with `fail-fast: false`, and the release has its own workflow with Trusted Publishing.

---

## **🌐 Internationalization and Documentation**

* **i18n coverage:** **1896 keys** in **all six** dictionaries (`es.json`, `es_es.json`, `fr.json`, `fr_fr.json`, `pt_br.json`, `pt_pt.json`), with **0 missing and 0 orphans** — ✅ `tests/test_i18n.py` has **27 scenarios** (was 22), including the AST guard `TestDisplayedTextUsesI18n`, and is green. The 37 missing keys + 1 orphan from the previous report were synchronized in `v0.0.46`, and `v0.0.47` added 28 display keys.
* **`__lang_version__` rose to v0.0.47:** from v0.0.44 → v0.0.45 → v0.0.46 → v0.0.47 in this window.
* **Translation sources in lockstep:** a new key must exist in the code (source), in `langs/pt_br.json` (**master list**), in the FR/ES dicts of `scripts/sync_all_langs.py` and in the curated values of `scripts/fix_mangled_i18n_keys.py`; the key extractor is **AST** on both sides.
* **🆕 New topics:** [docs/sub-issues](/docs/sub-issues?lang=en) (**5 files** — native sub-issue link, opt-in and Project board cleanup), created on 26/12, and, on 27/12, [docs/animated-spinner](/docs/animated-spinner?lang=en) (80 lines), [docs/sast-bridges](/docs/sast-bridges?lang=en) (76), [docs/secret-scanning](/docs/secret-scanning?lang=en) (84), [docs/smart-cache](/docs/smart-cache?lang=en) (89) and [docs/testing-and-ci](/docs/testing-and-ci?lang=en) (65) — **5 files each**.
* **🆕 The root of `docs/` rose to 59 topics:** **59 canonical topics** × 5 languages = **295 files**, with no partial topic. All new topics were already born in all five languages.
* **`CONTEXT.md` remains at 56 terms** (unchanged in this window).
* **🆕 Topics updated in this window:**
  - `docs/ARCHITECTURE.*` (**5 files**) — full rewrite (24/12, 486 lines) and refresh (26/12) with the same structural signature across all 5 languages (36 headings, 53 table rows, 153 bullets, 4 fences); removed from `_PARITY_EXCEPTIONS`.
  - `docs/mcp-integration.*` (**5 files**) — 18 tools / 19 resources aligned to the registry.
  - `docs/skill-template.*` (**5 files**) — 11 skills; removed from `_PARITY_EXCEPTIONS`.
  - `docs/gitpr-issue-option.*` (**5 files**) — `--parent TEXT` and `--remove-from-projects`.
  - [docs/linter-regras-customizadas](/docs/linter-regras-customizadas?lang=en) (**5 files**) — closed YAML fences; on 27/12 the secrets ruleset table (`ASIA…`, `gh[pousr]_…`/`github_pat_…`, `xox[baprscd]-…`), the placeholder/runtime filters and the coverage notes were updated.
  - `docs/issue-tui-help.*`, `docs/issue-autoclose.*`, `docs/config-tui.*`, `docs/map-reduce-diff.*`, `docs/auto-update.*`, `docs/baseline-suppressions.*` (**5 files each**) and `README*` (5) — ADR links repointed to `docs/adr/`, sub-issues documentation and `gitpr metrics`.
  - `README.*` (5), [docs/ARCHITECTURE](/docs/ARCHITECTURE?lang=en) (5), [docs/check-ci](/docs/check-ci?lang=en) (5) and [docs/version-markers](/docs/version-markers?lang=en) (5) — on 27/12, links to the new topics (`secret-scanning`, `sast-bridges`, `testing-and-ci`, `animated-spinner`, `smart-cache`) and `## 8. Related Documentation` in `check-ci.*`.
  - [docs/review-pr](/docs/review-pr?lang=en) (**5 files**) — full rewrite on 28/12 (372 lines each; parity 29 headings / 106 table lines / 11 bullets / 9 code blocks).
  - [docs/risk-scoring](/docs/risk-scoring?lang=en) (5), [docs/ARCHITECTURE](/docs/ARCHITECTURE?lang=en) (5), [docs/baseline-suppressions](/docs/baseline-suppressions?lang=en) (5), [docs/testing-and-ci](/docs/testing-and-ci?lang=en) (5) and `README.{md,pt_br,pt_pt,es_es}` (4) — fixes on 28/12: `--review-pr` → `review-pr`, Azure DevOps removed from review-pr, `gitpr review-pr` row and `deepseek`/`DEEPSEEK_API_KEY` provider.
* **Documentation in 5 languages:** **59 canonical topics** (🆕 **59 complete, 0 partial**) + **6 entries in `docs/extra/`** (`como_reverter_commit_git_localmente.md`, `deepseek_v3_tokenizer/`, `github-issue-prompt-com-gh.md`, `gitpr_sintese_monetizacao.md`, `progit.pdf`, `testar_sem_usar_pypi.md`), explicitly outside the contract.
* **🆕 ADRs consolidated into a single series:** all **35 ADRs** that lived scattered across `docs/plans/ADR-*.md` (17), `docs/adr/*.md` (11) and `docs/specs/issue-autoclose/adrs/ADR-*.md` (7) were moved to `docs/adr/0001`–`0035` in chronological order (`NNNN-slug.md`), with normalized H1 `# ADR-NNNN — <title>`, re-rooted links and rewritten references in `CLAUDE.md`, 5-language docs, docstrings, tests, glossaries, specs and `.claude/memory/github-api-shared-module.md` (`81a015c`).
* **Claude Code local skills:** `.claude/skills/` with **29 skills** (count unchanged).
* **Memory Index:** `.claude/memory/MEMORY.md` with **40 patterns** (unchanged).
* **Task reports:** `docs/claude-code/reports/develop_natan/` (**137**; **+13**) + `docs/claude-code/reports/feat/` (**13 files**, **+1**) + `docs/claude-code/reports/main/` (**1**) and `docs/gemini/reports/` (**76**; **+1**: 1.10.0 bump), plus `docs/gemini/walkthrough/` (**47**; **+0**).
* **Status reports:** `docs/reports/` — this is the **28th report** (v0.0.28), updated in place on 27/12 (module docs, `ee792aa`) and on 28/12 (review-pr documentation and number reconciliation); v0.0.27 is never overwritten.
* **Development plans:** **194** files in `docs/plans/` + **51 files in `docs/gemini/plans/`** + **81 files in `docs/survey/`** (+13).

---

## **🔄 Distribution Pipeline**

1. **PyPI (single channel):** `python -m build` → `twine upload dist/*` → `pip install gitpr-cli`
2. **Mandatory update with an elapsed window:** execution checks PyPI at startup and **blocks with exit code 1** if there is a newer version, printing `pip install --upgrade gitpr-cli`. The response is cached for **1 hour** and `--update` **always** queries the network. The comparison is PEP 440: a remote pre-release does not block a stable install, an unreadable version counts as unknown. The gate covers subcommands when there is a TTY; CI, pipes, hooks, MCP and `-h` remain exempt.
3. **GitHub Releases:** production automated by `release.yml` on `v*` tags — build, validation, Trusted Publishing and release creation with artifacts.
4. **GitHub Actions:** `pr-review.yml` workflow + `action.yml` (installs via pip) + `tests.yml` (Python 3.10 and 3.13 matrix) + `extension.yml` (VSIX; `github-release` job on `ext-v*` and `publish-marketplaces` job with a granular per-PAT gate) + `release.yml` (PyPI + GitHub Release on `v*`). `action.yml` calls a single `gitpr check` step — a **declared break** for those who used `--linter` + `--fullreview`, covered by the documentation parity test and by ADR-0029. 🆕 The `pr-review.yml` workflow uses the `deepseek` provider with the `DEEPSEEK_API_KEY` secret (`action.yml` already maps `GEMINI_API_KEY`/`DEEPSEEK_API_KEY` according to `inputs.provider`), reflected in [docs/testing-and-ci](/docs/testing-and-ci?lang=en) in the 5 languages.
5. **MCP Server:** `gitpr-mcp` entry point via `pyproject.toml`
6. **Editor Extension:** independent VSIX package (`natanfiuza.gitpr`), with VS Code Marketplace and Open VSX channels; requires Node.js 20+ only for the build, not for use. 🆕 The VSIX now carries **five** locales; the workflow must include both `pt-pt` files in the package.
7. **Templates and OTA languages:** `templates/` and `langs/*.json` served from GitHub (main) — `__lang_version__` **v0.0.47** (bumped from v0.0.44 → v0.0.45 → v0.0.46 → v0.0.47 in this window) and `__scripts_version__` **v0.0.4** (unchanged) refresh the local copies in `~/.gitpr/langs/` and the hooks.
8. **Version derived from the code:** `pyproject.toml` uses `version = {attr = "src.updater.__version__"}` — `__version__` is the **single** source, guaranteed by [ADR-0019](docs/adr/0019-canonical-package-version-ssot.md) and by `tests/unit/test_version_consistency.py`.
9. **`package-data` matters:** the four embedded packs (`src/policy_packs/*`) travel in the wheel.
10. **✅ Release status — 1.10.1 published on PyPI:** PyPI serves **1.10.1**; section `## [1.10.0] - 2026-12-20` is in `CHANGELOG.md` (`7e6697e`) and the `v1.10.0` tag is **aligned** at `81a015c` (1.10.0 bump + ADR consolidation, PR #348); tag `v1.9.0` remains at `3bb8ec6` and `v1.8.0` at `6cc0508`. 🆕 Section `## [1.10.1] - 2026-12-26` was generated with `--version 1.10.1 --since v1.10.0` and artifact `.gitpr/reports/release/develop_natan_20261226091153_RELEASE.md` was written; the 1.10.1 bump in `src/updater.py`/`CLAUDE.md`/`GEMINI.md` was committed in `9132bf5` ("chore: bump version to 1.10.1"), merged in PR #358 (`fb8f1cc`) and the `v1.10.1` tag points to `fb8f1cc` — `release.yml` requires `tag == v{src.updater.__version__}` and the publication went out through Trusted Publishing. ⚠️ Section 1.10.0's summary ends with "version bump to 1.9.0" (the `_summarize_batch` prompt does not receive the target version); 1.10.1's was not affected.
11. **⚠️ 1.7.0 tag remains misaligned (inherited):** live `v1.7.0` points to `b2688c4`, a commit **prior** to the bump, where `__version__` was 1.6.0. It does not block 1.10.0, but the 1.7.0 GitHub Release still does not reflect the published code.
12. **⚠️ Local repository state:** local `develop_natan` = `ee792aa` = `origin/develop_natan` (module docs in the 5 languages); `origin/main` = `fd4d5d3` (PR #359 merge, 2026-12-27, from `develop_natan`); local `main` remains at `b221643` (PR #347 merge, behind origin) and local `feat/issue-by-pr` is at `19eae54`; `feat/transfer-issue` at `a68aa7d` and `feat/issue-autoclose` at `2589338`. 🆕 `origin/fix/pin-mcp-lt2` = `091ae5a` (commits `d10f115` "fix: pin mcp<2 (mcp 2.x renamed FastMCP)" and `091ae5a` "fix: pin mcp<2 in Pipfile", 2026-12-27) has not been merged yet. The working tree has 30 modified files (rewrite of `docs/review-pr.*` ×5, fixes in neighboring docs and `.github/workflows/pr-review.yml`) and the docs task artifacts as untracked, with **nothing staged**.

---

## **📈 Evolution since the Previous Report (v0.0.27)**

| Area | v0.0.27 (previous) | v0.0.28 (current) |
|------|-------------------|-----------------|
| **GitPR Version** | 1.9.0 published; ⚠️ 1.10.0 prepared (changelog section, `v1.10.0` tag at `f6708cc`) with bump/`__version__`/PyPI pending | **1.10.0 and 1.10.1 published on PyPI**: 1.10.0 with the `v1.10.0` tag aligned at `81a015c` (PR #348) and 1.10.1 with bump `9132bf5` (PR #358, `fb8f1cc`) and tag `v1.10.1` at `fb8f1cc` |
| **Language Version** | v0.0.44 (unchanged; v0.0.45 planned in the 1.10.0 bump) | **v0.0.47** (v0.0.44 → v0.0.45 → v0.0.46 → v0.0.47) |
| **Hook Scripts Version** | v0.0.4 (unchanged) | v0.0.4 (unchanged) |
| **AI Providers** | Unchanged | Unchanged |
| **Languages** | Unchanged | Unchanged |
| **Subcommands** | 16 — unchanged | 16 — unchanged |
| **CLI Flags** | **35** — 🆕 `--pr` (retroactive issue) | **37** — 🆕 `--parent` (`N`/`#N`/URL) and `--remove-from-projects` (with `-is`) |
| **Issues TUI / context engines** | 🆕 **4 engines** (`--pr` + `PrPickerApp`) and **issue transfer** (`TransferIssueScreen`, opt-in) | 4 engines and transfer + 🆕 **native GitHub sub-issues** (opt-in, `#create_sub_issue` switch, `#parent_issue` field, cross-repo parent) and Project board cleanup |
| **Badges** | 🆕 **BadgeForge** (`?logo=gitpr`, `plastic` style), legacy marker recognized | Unchanged (BadgeForge) |
| **SCM Configuration** | 🆕 **issue transfer** in the SCM contract (GitHub GraphQL, GitLab REST; Bitbucket/Azure `ScmNotSupportedError`) | + 🆕 **native sub-issues** (`add_sub_issue(..., parent_repo=...)`, `parse_issue_url()`) and paginated Project board cleanup; unsupported forges degrade |
| **GitHub Enterprise** | Unchanged | Unchanged |
| **Issue Closing** | + 🆕 **transferred issues** (optional `origin_repo`, closing line by full URL) | Unchanged |
| **Configuration Seed** | Unchanged in code | Unchanged in code |
| **Layers** | Unchanged | Unchanged |
| **Map-Reduce** | + 🆕 retroactive issue context (`build_pr_issue_context`) participates in Map-Reduce | Unchanged |
| **MCP Tools** | Unchanged (`src/mcp_server.py` was not touched) | 18 tools / 19 resources / 7 prompts — unchanged (only displayed literals wrapped with `__()`) |
| **`DEFAULT_CONFIG`** | 55 — unchanged | 55 — unchanged |
| **Config Schema** | 🆕 **116 `ConfigField`** (+`GITPR_ISSUE_TRANSFER`, `issue` category, `store=project`) / 18 / 55 | 🆕 **117 `ConfigField`** (+`GITPR_ISSUE_SUBISSUE`, `issue` category, `store=project`, `doc="sub-issues.md"`) + `ConfigField.doc` (📚 Documentation button) / 18 / 55 |
| **i18n (keys per file)** | 1807 × 6 — ⚠️ **37 used keys missing + 1 orphan** (2 failures) | ✅ **1896 × 6 — 0 missing, 0 orphans**, `__lang_version__` v0.0.47, `TestDisplayedTextUsesI18n` AST guard |
| **Update Gate** | Unchanged | Unchanged |
| **Linter** | Unchanged | + 🆕 displayed literals (Gitleaks/Bandit suffixes, JUnit messages) go through `__()` |
| **Diff / Smart Excludes** | Unchanged | Unchanged |
| **Git Hooks** | Unchanged | Unchanged |
| **SCM Layer** | + 🆕 **issue transfer** (`TransferTargetRepo`, `list_transferable_repos`, `transfer_issue`) and `PullRequestResult` with `title`/`description`; 373 scenarios in `tests/scm/` + 17 at the root | + 🆕 **native sub-issues** (`add_sub_issue(parent_repo=...)`, `parse_issue_url()`, paginated `remove_issue_from_projects()` with retry); 407 scenarios in `tests/scm/` (11 files, +34) + 18 at the root |
| **Release engine** | 🆕 `[1.10.0] - 2026-12-20` section (`7e6697e`); ⚠️ summary cites 1.9.0; `v1.10.0` tag **prior** to changelog; bump pending | ✅ **1.10.0 and 1.10.1 published**; 🆕 `[1.10.1] - 2026-12-26` section generated with `--since v1.10.0` (artifact `develop_natan_20261226091153_RELEASE.md`), bump `9132bf5`, PR #358 and tag `v1.10.1` at `fb8f1cc`; ⚠️ 1.10.0 summary still cites 1.9.0 |
| **Metrics** | Unchanged | Unchanged |
| **Commit TUI** | Unchanged | Unchanged |
| **Extension** | Unchanged | Unchanged (no parity test for the bundles) |
| **Documentation** | 🆕 **53 topics (53 complete + 0 partial — 265 files)** + `docs/extra/` outside the contract | 🆕 **59 topics (59 complete + 0 partial — 295 files)** + `ARCHITECTURE` rewritten/refreshed + **ADRs consolidated** (35 in `docs/adr/0001`–`0035`) + 5 new module topics (27/12) + `review-pr.*` rewritten (28/12) |
| **Documentation parity** | Unchanged (7 debts) | 🆕 **5 debts** (`ARCHITECTURE` and `skill-template` removed) + `TestDocsRelativeLinks` scanning all `docs/*.md` |
| **Domain agenda** | 🆕 **56 terms** (+ **Retroactive PR issue**) | 56 terms (unchanged) |
| **CI** | Unchanged | Unchanged |
| **Test Suite** | 🆕 **3498 scenarios (169 files) — +27 scenarios, +2 files** | 🆕 **3554 scenarios (171 files) — +56 scenarios, +2 files** |
| **Suite Stability** | ⚠️ **4 failures** — 2 version (docs at 1.8.0) + 2 i18n (37 missing + 1 orphan) | ✅ **0 failures** — `3551 passed, 3 skipped` (810 s); all 4 previous failures cleared |
| **Dependencies** | None new | None new |
| **Commits since the report** | **10 commits, 5 merges** | **15 commits** (+4 on mainline: `9132bf5`, `fb8f1cc`/PR #358, `ee792aa`, `fd4d5d3`/PR #359; +2 in `origin/fix/pin-mcp-lt2`: `d10f115`, `091ae5a`), **6 explicit merges** (PRs #348, #350, #351 + merge from `main` + PRs #358 and #359) + 2 merges into `origin/main` (PRs #353 and #355) |
| **Referenced PRs** | **5 new PRs** (#339, #341, #343, #345, #346); issues #338, #340, #342, #344 | 🆕 **7 new PRs** (#348, #350, #351, #353, #355, #358, #359); issues #352, #354, #357 |
| **Pending-items roadmap** | Unchanged (Stage 8 still unmarked) | Unchanged (Stage 8 still unmarked; `docs/prompts/relatorio_pendencias_proximos_passos_i18n.md` untouched since 2026-11-15) |
| **Memory Index** | 40 patterns (unchanged) | 40 patterns (unchanged) |
| **Task reports** | **124 claude-code (+12 feat, +1 main), 75 gemini, 47 walkthrough** | **137 claude-code (+13 feat, +1 main), 76 gemini, 47 walkthrough** |
| **Development plans** | **198 plans, 51 gemini, 68 surveys** | **194 plans** (17 ADRs moved to `docs/adr/`, +13 new), 51 gemini, **81 surveys** |

---

## **🚧 Next Steps**

* **🆕 Merge `origin/fix/pin-mcp-lt2` (`091ae5a`):** two commits from 2026-12-27 pin `mcp<2` (`d10f115` "fix: pin mcp<2 (mcp 2.x renamed FastMCP)" and `091ae5a` "fix: pin mcp<2 in Pipfile") — fix still outside `origin/main`; open a PR and merge.
* **🆕 Review, commit and open a PR for the 28/12 docs:** the rewrite of `docs/review-pr.*` ×5, the fixes in `risk-scoring.*`, `ARCHITECTURE.*`, `baseline-suppressions.*`, `testing-and-ci.*` and `README.*`, the `.github/workflows/pr-review.yml` (`provider: 'deepseek'`, `DEEPSEEK_API_KEY` secret) and this task's artifacts are in the working tree, nothing staged.
* **⚠️ Fix the `[1.10.0]` changelog section summary and the release engine prompt:** 1.9.0 ends with "The release is version 1.8.0" and 1.10.0 ends with "version bump to 1.9.0" — `_summarize_batch` does not receive the target version in the prompt. Fix the texts of both sections and inject the header version as a fact (1.10.1's summary was not affected, but the next one could be).
* **Mark Stage 8 as completed in the roadmap:** `docs/prompts/relatorio_pendencias_proximos_passos_i18n.md` still shows `P8` as pending and the Stage 8 heading without `✅`, even though `5b44c0b` delivered both `pt-pt` bundles. The file remains untouched since 2026-11-15.
* **Create a parity test for the extension bundles:** Stage 8 was validated by a manual script. A test comparing the key set and `{n}` placeholders of `package.nls.pt-pt.json`/`bundle.l10n.pt-pt.json` with the English files would prevent a new locale from being born incomplete.
* **Reduce the 5 `_PARITY_EXCEPTIONS` debts:** `check-ci`, `git-hooks-locais`, `git-status`, `linter-regras-customizadas` and `mentor-mode` remain divergent in headings, tables or fences. Each one closed is one less line in the list — `ARCHITECTURE` and `skill-template` already left in this window.
* **🆕 Keep display coverage under the AST guard:** `TestDisplayedTextUsesI18n` only sees the sinks in `DISPLAY_SINKS`/`MCP_DECORATORS`; Textual widgets and dynamically assembled lines must be added to the list when born, and any new technical literal should go into `ALLOWED_DISPLAY_LITERALS` with justification.
* **Align the `v1.7.0` tag (inherited):** the tag on origin points to `b2688c4` (pre-bump). Moving/recreating the tag on the bump commit makes the 1.7.0 GitHub Release match PyPI.
* **Publish the extension to the marketplaces:** the granular gate already evaluates `VSCE_PAT` and `OVSX_PAT`, the VSIX is already attached to the GitHub Release and the credentials wizard already validates both tokens — what remains is running the wizard with the real credentials and triggering `ext-v*`.
* **Track the unrecognized self-hosted host:** the fallback warns and points to `gitpr --init`; hosts with `github` in the name already parse. An arbitrary domain (`git.acme.com`) still depends on `scm.provider` in the project file — documented behavior, not automatic.
* **More providers:** OpenAI direct, additional local providers. **Inherited item, still open (M3 of the roadmap).**
* **Document the release operation in `docs/`:** the pattern "bump changes only `src/updater.py`, and docs fall behind" appeared in three consecutive releases (1.8.0 → 1.9.0 → 1.10.0) and 1.10.1 closed the loop (bump `9132bf5`, PR #358, tag `v1.10.1`, PyPI), but the module docs only came later, in `ee792aa`; a checklist (or a test running on `release`) would prevent the next lag.
* **Keep `origin/main` and local branches synchronized:** local `main` is at `b221643` (PR #347 merge), behind `origin/main` = `fd4d5d3` (PR #359); local `develop_natan` is synchronized with `origin/develop_natan` = `ee792aa`; local `feat/issue-by-pr` at `19eae54`; `origin/fix/pin-mcp-lt2` at `091ae5a` (not merged).

### ✅ Completed in this window (2026-12-26)

* ~~**The 1.10.0 bump, tag and PyPI publication were pending**~~ 🆕 — `81a015c` / PR #348: `1.10.0` bump + consolidation of 35 ADRs into `docs/adr/0001`–`0035` (`NNNN-slug.md`, re-rooted links, rewritten references), `CLAUDE.md`/`GEMINI.md` aligned; `v1.10.0` tag realigned and 1.10.0 published on PyPI.
* ~~**i18n debt (37 missing keys + 1 orphan) and version-consistency failures**~~ 🆕 — `db0b1c3` and `c0cce58` (`v0.0.46`/`v0.0.47`): all six dictionaries at **1896 keys** (0 missing, 0 orphans), `test_i18n.py` at 27 scenarios with the `TestDisplayedTextUsesI18n` AST guard; `test_version_consistency.py` green with docs at 1.10.1.
* ~~**No native GitHub sub-issue link or Project board cleanup existed**~~ 🆕 — `07e67fb`, `e765050`, `bb7c35b`, `db0b1c3` / issue #352, PRs #350/#351: `add_sub_issue(parent_repo=...)`, `parse_issue_url()`, paginated and decoupled `remove_issue_from_projects()` with retry (`project_cleanup_delay` 2.5 s, up to 2 passes), opt-in `GITPR_ISSUE_SUBISSUE`/`issue.sub_issue_enabled`, `--parent N|#N|URL`, `--remove-from-projects`, `docs/sub-issues.*` in 5 languages and 38 new scenarios.
* ~~**`ARCHITECTURE` and `skill-template` caused parity debt**~~ 🆕 — rewrite/refresh of `ARCHITECTURE.*` (486 lines, same signature across all 5 languages), alignment of `mcp-integration.*`/`skill-template.*`/`gitpr-issue-option.*`, closed YAML fences in `linter-regras-customizadas.*`, `_PARITY_EXCEPTIONS` from 7 → 5 and `TestDocsRelativeLinks`.
* ~~**Section `[1.10.1]` and the local release did not yet exist**~~ 🆕 — task report `2026-12-26_bump_version_1_10_1`: bump `src/updater.py` → 1.10.1, `## [1.10.1] - 2026-12-26` in `CHANGELOG.md` (Features `c0cce58`, `db0b1c3`, `07e67fb`; Fixes `e765050`, `bb7c35b`; Docs `52a1f2d`) and artifact `.gitpr/reports/release/develop_natan_20261226091153_RELEASE.md`, staged without tag.
* ~~**1.10.1 was prepared locally, without commit or tag**~~ 🆕 — `9132bf5` ("chore: bump version to 1.10.1"), PR #358 (`fb8f1cc`) and tag `v1.10.1` at `fb8f1cc`: **1.10.1 published on PyPI**.
* ~~**The 5 new module topics and the review-pr rewrite did not exist yet**~~ 🆕 — `ee792aa` (27/12, PR #359 / `fd4d5d3`): `animated-spinner`, `sast-bridges`, `secret-scanning`, `smart-cache` and `testing-and-ci` in 5 languages, with links in `README`/`ARCHITECTURE`/`check-ci`/`version-markers`; on 28/12 (working tree), rewrite of `docs/review-pr.*` ×5 and fixes in neighboring docs.

---

**Report generated on:** 2026-12-26  
**Branch:** `develop_natan`  
**Author:** Natan Fiuza ([contato@natanfiuza.dev.br](mailto:contato@natanfiuza.dev.br))
