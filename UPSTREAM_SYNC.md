# UPSTREAM_SYNC.md — កំណត់ត្រា Sync ជាមួយ Upstream

គម្រោងនេះតាមដាន (tracks) ឯកសារផ្លូវការរបស់ Godot ពី
[`godotengine/godot-docs`](https://github.com/godotengine/godot-docs)។
ឯកសារនេះកត់ត្រា source commit ដែលកំពុងតាមដាន ការផ្លាស់ប្ដូររបស់ upstream
និង local patches របស់ fork ដែលត្រូវរក្សាទុករាល់ពេល merge។

## Tracked source (បច្ចុប្បន្ន)

| ព័ត៌មាន | តម្លៃ |
| --- | --- |
| Upstream repository | `godotengine/godot-docs` |
| Tracked branch | `stable` (matches the current stable Godot release docs) |
| **Current source commit** | `6d86d7c7f3b8f4f56c71e113022d72fe80b2c84d` (2026-08-05) |
| Docs version | Godot **4.7** (`version`/`godot_version` in `conf.py`) |
| Previous source commit | — (none; repository was empty before the initial baseline) |
| Merge commit in this repo | `sync/upstream-baseline-2026-10-26` branch, parents: initial `main` + upstream tip |

## Upstream state observed at last check (2026-10-26)

| Ref | Tip commit | Date | Notes |
| --- | --- | --- | --- |
| `stable` | `6d86d7c7` | 2026-08-05 | **Tracked.** Godot 4.7 docs, what docs.godotengine.org serves as "stable". |
| `4.7` | `9adca4c1` | 2026-09-21 | Content differs from `stable` by exactly 1 line (`tutorials/editor/game_embedding.rst`); 146 commits ahead (cherrypick merges/reverts). Not tracked. |
| `master` | `26e5388e` | 2026-10-25 | 4.8-dev docs, 251 commits ahead of `stable`. Not tracked (unreleased engine version). |
| Tags | — | — | The upstream repository publishes **no tags**; releases are tracked by branch (`2.1` … `4.7`, `stable`, `master`). |

**Conclusion of this check:** no new upstream *release* exists beyond the 4.7
docs already captured; `stable` has not moved since 2026-08-05. `master`
(4.8-dev) moves daily but is intentionally not tracked until 4.8 is released.

## Source structure snapshot (baseline @ `6d86d7c7`)

- **3,508 files** total; **1,596 `.rst`** documents (of which **1,079** are the
  class reference under `classes/`), plus `img/` (figures), `_static/`,
  `_templates/`, `_tools/`, `_styleguides/`, `.github/` CI.
- Top-level sections: `about/`, `classes/`, `community/`, `engine_details/`,
  `getting_started/`, `tutorials/`, `img/`, `index.rst`, `404.rst`.
- **No `.po` translation catalogs exist in the upstream repository.** Official
  translations are exported by Weblate into the separate
  [`godotengine/godot-docs-l10n`](https://github.com/godotengine/godot-docs-l10n)
  repository (`sphinx/po/<lang>/LC_MESSAGES/**.po`, `images/`, `classes/<lang>/`).
- **Khmer (`km`) is NOT among the official l10n languages** (checked
  2026-10-26: cs, de, es, fr, it, ja, ko, pl, pt_BR, ru, uk, zh_CN, zh_TW only).
  There is therefore no pre-existing Khmer catalog to overwrite — this project
  starts at 0% coverage and must not auto-translate (QA-first policy).

## Build system inventory (baseline)

| Component | Version / Value |
| --- | --- |
| Python (RTD) | 3.11, `ubuntu-22.04` (`.readthedocs.yml`, unchanged from upstream) |
| Sphinx | `8.1.3` (`needs_sphinx = "8.1"`) |
| Theme | `sphinx_rtd_theme 3.1.0` |
| Extensions (pip) | `sphinx-tabs 3.5.0`, `sphinx-copybutton 0.5.2`, `sphinx-notfound-page 1.1.0`, `sphinxext-opengraph 0.13.0`, `sphinxcontrib-video 0.4.2`, `pygments 2.20.0` |
| Extensions (in-repo `_extensions/`) | `gdscript.py` (GDScript lexer), `godot_descriptions.py`, `override_jobs.py` |
| i18n mechanism | gettext: `locale_dirs` + `gettext_compact = False`; localized images via `figure_language_filename` hack; localized classref via symlink swap under the `i18n` Sphinx tag |
| Lint/QA tooling | `.pre-commit-config.yaml`, ruff + codespell config in `pyproject.toml`, `_tools/` scripts |

## Fork-local patches (MUST be preserved on every future merge)

All fork edits are tagged with the comment marker `FORK(godot-khmer-docs)`.
Search for it when resolving conflicts.

| File | Change | Why |
| --- | --- | --- |
| `conf.py` | Add `"km"` to `supported_languages` | Upstream does not support Khmer; build falls back to `en` otherwise |
| `conf.py` | `locale_dirs = ["locales/"]` (was `["../sphinx/po/"]`) | Self-contained fork: catalogs live in-repo, no sibling l10n repo |
| `conf.py` | Localized-image path `../images/` → `locales/images/` | Same reason |
| `conf.py` | Localized classref path `../classes/` → `locales/classes/` | Same reason |
| `conf.py` | Weblate badge neutral for `km` | No official Weblate `godot-docs` component for Khmer (badge would 404) |
| `conf.py` | Load `css/km_fonts.css` when `language == "km"` | Theme fonts (Lato/Roboto) lack Khmer glyphs → tofu |
| `_static/css/km_fonts.css` | New file | Noto Sans/Serif Khmer webfont stack + line-height |
| `README.md` | Fork header prepended | Project landing info; upstream content untouched below |
| `locales/**`, `tools/**`, `*.md` (project docs) | New files | Translation infrastructure & reporting |

**Conflict-resolution policy (instruction #11):**
1. `.rst` sources, images, `_extensions/`, `requirements.txt`, `.readthedocs.yml`
   → always take **upstream** (source truth).
2. `conf.py` → take upstream, then **re-apply the `FORK(godot-khmer-docs)` hunks**.
3. `README.md` → take upstream, re-prepend the fork header block.
4. `locales/**` (Khmer catalogs) → **never** take upstream; merge by regenerating
   templates (`sphinx-build -b gettext -j2 -d _build/gettext-doctrees . locales/pot`) and running
   `sphinx-intl update` so changed msgids become fuzzy (flagged for review),
   never silently overwritten.

## Sync procedure

```bash
git fetch upstream stable
git branch backup/pre-sync-$(date -u +%F)          # step: backup branch
git checkout -b sync/upstream-stable-$(date -u +%F)
git merge upstream/stable                          # resolve per policy above
sphinx-build -b gettext -j2 -d _build/gettext-doctrees . locales/pot          # refresh templates
python3 tools/gen_inventory.py                     # refresh inventory + coverage
# update UPSTREAM_SYNC.md / PROJECT_STATUS.md / PROGRESS.md, then:
git push origin HEAD                               # open a PR — never auto-merge
```

A helper implementing most of this lives in `tools/sync_upstream.sh`.

## Sync log

| Date | Old source commit | New source commit | Upstream Δ | Action | Result |
| --- | --- | --- | --- | --- | --- |
| 2026-10-26 | — (empty repo) | `6d86d7c7` (stable, 2026-08-05) | initial baseline: 3,508 files / 1,596 rst | baseline import + Khmer i18n infrastructure | branch pushed; **PR prepared but not opened** — the provided PAT lacks `Pull requests: write` (GitHub API 403). Open it here: <https://github.com/SeyhaLite/godot-khmer-docs/pull/new/sync/upstream-baseline-2026-10-26> · local builds validated · RTD not yet connected |
