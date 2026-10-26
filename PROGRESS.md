# PROGRESS.md — វឌ្ឍនភាពការបកប្រែជាភាសាខ្មែរ

**ភាសា / Language:** ខ្មែរ (km) · **ប្រភព / Source:** godot-docs `stable` @ `6d86d7c7` (Godot 4.7)
**គោលការណ៍ / Policy:** គ្មានការបកប្រែដោយស្វ័យប្រវត្តិដោយគ្មាន QA — human-reviewed translations only (instruction #9).

## ស្ថានភាពរួម / Overall coverage

| សូចនាករ | តម្លៃ |
| --- | --- |
| Message templates (`.pot`) | 1,597 files |
| Source strings (msgids) | **133,831** |
| Khmer translated | 0 |
| Coverage | **0.00%** |
| Files needing review | **1,597** (all — baseline, nothing translated yet) |

> មូលហេតុដែល coverage = 0%៖ ភាសាខ្មែរមិនមាននៅក្នុង Weblate ផ្លូវការរបស់
> godot-docs ទេ (គ្មាន catalog ចាស់ដែលត្រូវនាំចូល) — ការងារបកប្រែចាប់ផ្ដើមពីសូន្យ។

## ផែនការអាទិភាព / Priority roadmap

| ដំណាក់កាល | ផ្នែក | Files (≈) | ស្ថានភាព |
| --- | --- | ---: | --- |
| P0 | `getting_started/` (step-by-step, first steps) | 40 | ⬜ មិនទាន់ចាប់ផ្ដើម |
| P1 | `tutorials/` (manual, core workflows) | ~300 | ⬜ |
| P2 | `about/`, `community/`, `engine_details/` | ~60 | ⬜ |
| P3 | `classes/` (class reference — auto-generated, translate last) | 1,079 | ⬜ deferred |

## Milestones

- [x] 2026-10-26 — Repository initialized; upstream `stable` baseline imported @ `6d86d7c7`
- [x] 2026-10-26 — Khmer (`km`) language support patched into `conf.py`; Khmer webfont CSS added
- [x] 2026-10-26 — Message templates extracted (`locales/pot/`), inventory tooling in place
- [x] 2026-10-26 — Local builds validated: gettext full corpus (0 warnings); scoped en+km HTML parity (identical warning sets). Full HTML OOM-limited in sandbox — deferred to Read the Docs
- [x] 2026-10-26 — **Release v4.7-baseline.1**: owner-approved merge to `main` (`30caf78`) + tag + GitHub Release (Stage 5 part 2)
- [ ] Read the Docs project created & first platform build green (see `PROJECT_STATUS.md` §4)
- [ ] `locales/km/LC_MESSAGES/getting_started/**` first human translations reviewed & committed
- [ ] 10% / 25% / 50% coverage checkpoints (update table above at each)

## ចំណាំការ review / Review notes

- រាល់ string ដែល upstream ផ្លាស់ប្ដូរនៅ sync ក្រោយ នឹងត្រូវ `sphinx-intl` ដាក់ជា **fuzzy**
  ដោយស្វ័យប្រវត្តិ → ត្រូវ review មុន publish (កុំដក fuzzy flag ដោយមិនបានពិនិត្យ)។
- Inventory ដែលអាច diff បានសម្រាប់ sync នីមួយៗ៖ `locales/sync_inventory.csv`
  (newly added / modified / moved / deleted strings — instruction #7)។
