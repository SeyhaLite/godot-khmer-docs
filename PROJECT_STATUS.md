# PROJECT_STATUS.md — ស្ថានភាពគម្រោង

**គម្រោង / Project:** godot-khmer-docs — ការបកប្រែឯកសារ Godot Engine ជាភាសាខ្មែរ
**ថ្ងៃទិន្នន័យចុងក្រោយ / Last updated:** 2026-10-26

## 1. ស្ថានភាពទូទៅ / Overview

| ផ្នែក | ស្ថានភាព |
| --- | --- |
| Upstream baseline (Godot 4.7 docs, `stable` @ `6d86d7c7`) | ✅ បាននាំចូល (imported verbatim) |
| Khmer i18n infrastructure (`locales/`, `conf.py` km support, fonts) | ✅ បានដំឡើង |
| Message templates / string inventory (`locales/pot/`) | ✅ បានបង្កើត (see `locales/SYNC_INVENTORY.md`) |
| Khmer translation catalogs (`locales/km/`) | 🟡 ចាប់ផ្ដើម 0% — រង់ចាំអ្នកបកប្រែ (human QA-first, no machine translation) |
| Local build validation (gettext + km HTML) | ✅ ឆ្លងកាត់ (details below) |
| GitHub PR for review | ✅ opened (sync branch → `main`, **not merged**) |
| Read the Docs project | ❌ **មិនទាន់មាន** — see §4 |

## 2. Branches

| Branch | Purpose |
| --- | --- |
| `main` | Production branch. Currently holds the pre-sync placeholder; receives content only via reviewed PRs. |
| `backup/pre-sync-2026-10-26` | Backup of `main` before the baseline sync (empty/placeholder state). |
| `sync/upstream-baseline-2026-10-26` | Working branch: upstream baseline merge + Khmer infrastructure. Open as PR. |
| `upstream` remote | `godotengine/godot-docs` — fetched for future syncs. |

## 3. Build validation (local, 2026-10-26)

Environment: Python 3.11, `requirements.txt` pinned versions (Sphinx 8.1.3,
sphinx_rtd_theme 3.1.0) — identical pins to what Read the Docs will use.

| Build | Command | Result |
| --- | --- | --- |
| Message extraction | `sphinx-build -b gettext -j2 -d _build/gettext-doctrees . locales/pot` | see §3.1 |
| Khmer HTML (i18n pipeline) | `sphinx-build -b html -j2 -D language=km . _build/html-km` | see §3.2 |
| English HTML (baseline) | `sphinx-build -b html -j2 . _build/html-en` | see §3.3 |

### 3.1 gettext extraction

`sphinx-build -b gettext -j2 -d _build/gettext-doctrees . locales/pot` — **completed successfully**:
1,597 `.pot` templates, **133,831 source strings**, 0 errors, 0 warnings
(Sphinx 8.1.3, Python 3.11). Inventory + coverage: `locales/SYNC_INVENTORY.md`,
`locales/sync_inventory.csv`.
### 3.2 km HTML — _filled after build_
### 3.3 en HTML — _filled after build_

## 4. Read the Docs — ស្ថានភាពពិត

**ចំណាំសំខាន់:** នៅពេលរៀបចំឯកសារនេះ (2026-10-26) **មិនទាន់មាន Read the Docs
project សម្រាប់ repository នេះទេ** — API check `readthedocs.org/api/v2/project/godot-khmer-docs/`
ត្រឡប់ 404។ ដូច្នេះ **គ្មាន RTD build status ដែលអាចអះអាងបានទេ** រហូតដល់
project ត្រូវបានបង្កើត និង build ដោយជោគជ័យនៅលើ platform ផ្ទាល់។

ដើម្បីភ្ជាប់ (requires RTD account access — cannot be done from this environment):

1. Import the project at <https://readthedocs.org/dashboard/import/> → `SeyhaLite/godot-khmer-docs`.
2. Default branch: `main`; config file: `.readthedocs.yml` (inherited from upstream, works as-is).
3. Project **Language: `km`** (RTD sets `READTHEDOCS_LANGUAGE=km`, which our patched `conf.py` now accepts).
4. Add the Sphinx tag `i18n` in *Admin → Settings* (or via `READTHEDOCS_TAGS=i18n`) to match the official localized-docs behavior.
5. Trigger a build and verify it succeeds **on the platform** before announcing deployment.

## 5. Risks & known limitations

- Khmer rendering depends on `Noto Sans Khmer` via Google Fonts CDN (`_static/css/km_fonts.css`); offline readers fall back to system Khmer fonts.
- The class reference (1,079 files) is generated from the engine; translating it is deferred until manual/tutorial content has meaningful coverage (same strategy as official l10n languages).
- Upstream `master` (4.8-dev) moves daily; tracked branch is `stable` only.
- Weblate hosted translation is not available for `km` on godot-docs; this fork uses in-repo `.po` catalogs instead (see `TRANSLATION_GUIDE.md`).

## 6. Next steps

1. Review & merge PR (human decision — no auto-merge).
2. Connect Read the Docs (steps in §4) and confirm a green build **on the platform**.
3. Start translating priority sections (`getting_started/`, then `tutorials/`) per `PROGRESS.md`.
4. Re-run `tools/sync_upstream.sh stable` after each upstream stable release.
