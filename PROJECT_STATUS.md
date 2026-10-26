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
| Release to `main` | ✅ **Released** 2026-10-26 — owner-approved merge (`30caf78`), tag `v4.7-baseline.1`, GitHub Release published |
| Read the Docs project | ❌ **មិនទាន់មាន** — see §4 |

## 2. Branches

| Branch | Purpose |
| --- | --- |
| `main` | Production branch. **Now holds the released baseline** (merge commit `30caf78`, tag `v4.7-baseline.1`). Receives content only via reviewed merges. |
| `backup/pre-sync-2026-10-26` | Backup of `main` before the baseline sync (empty/placeholder state). |
| `sync/upstream-baseline-2026-10-26` | Working branch of the baseline sync — **merged into `main`** (kept for history; no PR was possible because the automation PAT lacked `pull_requests:write`; owner approved the merge directly, Stage 5 part 2). |
| `upstream` remote | `godotengine/godot-docs` — fetched for future syncs. |

## 3. Build validation (local, 2026-10-26)

Environment: Python 3.11, `requirements.txt` pinned versions (Sphinx 8.1.3,
sphinx_rtd_theme 3.1.0) — identical pins to what Read the Docs will use.

| Build | Command | Result |
| --- | --- | --- |
| Message extraction | `sphinx-build -b gettext -j2 -d _build/gettext-doctrees . locales/pot` | ✅ succeeded, 0 warnings (full corpus incl. classref) — §3.1 |
| Khmer HTML (i18n pipeline) | `READTHEDOCS_LANGUAGE=km sphinx-build -b html -j1 -t i18n . _build/html-km` | ⚠️ full scope OOM-killed in sandbox; scoped run **succeeded** with exact en parity — §3.2 |
| English HTML (baseline) | `sphinx-build -b html -j1 . _build/html-en` (same scope) | ✅ succeeded — §3.3 |

### 3.1 gettext extraction

`sphinx-build -b gettext -j2 -d _build/gettext-doctrees . locales/pot` —
**completed successfully** on the full corpus (all 1,596 documents incl. class
reference): 1,597 `.pot` templates, **133,831 source strings**, 0 errors,
0 warnings (Sphinx 8.1.3, Python 3.11). Inventory + coverage:
`locales/SYNC_INVENTORY.md`, `locales/sync_inventory.csv`.

### 3.2 km HTML build (i18n pipeline)

- **Full-scope attempt failed — real error recorded:** the process was
  OOM-killed at ~49% of the reading phase (while parsing `classes/*`):
  `dmesg`: `Out of memory: Killed process … (python3) total-vm:987660kB,
  anon-rss:946608kB` — this sandbox has ≈1 GB total RAM and no swap. A full
  godot-docs HTML build needs several GB; this is an **environment limit, not a
  source/config error** (the full-corpus gettext build passed cleanly).
- **Remedy tried:** scoped validation build excluding the 1,079 auto-generated
  class-reference files (temporary `exclude_patterns` patch to `conf.py`,
  reverted afterwards; not committed):
  `READTHEDOCS_LANGUAGE=km sphinx-build -b html -j1 -t i18n . _build/html-km`
  → **build succeeded, 2,673 warnings** — all are `undefined label: class_*`
  cross-references plus 1 excluded-toctree entry, i.e. direct consequences of
  the scoping, none from the i18n layer.
- Output checks: `<html lang="km">`, `<title>` = `ឯកសារ Godot Engine (4.7) ជាភាសាខ្មែរ`
  (our `supported_languages` entry), `km_fonts.css` linked in pages, 0 image
  warnings (localized-image fallback to English works).
- Note: `loading translations [km]... not available for built-in messages` —
  Sphinx's own UI strings have no Khmer catalog upstream; cosmetic only.

### 3.3 en HTML build (same scope) + parity report

- `sphinx-build -b html -j1 . _build/html-en` → **build succeeded, 2,673 warnings**.
- **Parity:** sorted warning sets of km and en builds are **byte-identical**
  (`diff` clean) → the Khmer/i18n layer introduces **zero** regressions.
- Remaining validation (full HTML incl. classref) is deferred to Read the Docs,
  whose build machines have sufficient RAM — and per checklist #15, no
  deployment success is claimed until the platform shows a green build.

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

1. ~~Review & merge PR (human decision — no auto-merge).~~ ✅ Done 2026-10-26 — owner approved the release; merged to `main` (`30caf78`), tag `v4.7-baseline.1` + GitHub Release.
2. Connect Read the Docs (steps in §4) and confirm a green build **on the platform**.
3. Start translating priority sections (`getting_started/`, then `tutorials/`) per `PROGRESS.md`.
4. Re-run `tools/sync_upstream.sh stable` after each upstream stable release.
