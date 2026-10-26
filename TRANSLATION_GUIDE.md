# TRANSLATION_GUIDE.md — មគ្គុទ្ទេសក៍សម្រាប់អ្នកបកប្រែ

សូមស្វាគមន៍! This guide explains how the Khmer translation of the Godot docs works
in this repository.

## រចនាសម្ព័ន្ធ / Repository layout

```
locales/
├── pot/                     # Message templates (source truth), regenerated on every sync
│   ├── index.pot
│   ├── getting_started/…
│   └── …
├── km/LC_MESSAGES/          # Khmer catalogs (.po) — same layout as pot/
├── images/                  # Optional localized images (same paths as img/, name.km.png)
├── classes/                 # Optional localized class reference
├── SYNC_INVENTORY.md        # Human-readable inventory & coverage
└── sync_inventory.csv       # Machine-readable inventory (diff between syncs)
tools/
├── sync_upstream.sh         # Guided upstream sync (backup branch + merge + checklist)
└── gen_inventory.py         # Regenerates inventory/coverage from pot + km catalogs
```

## របៀបបកប្រែ / How to translate

1. **Setup**

   ```bash
   python3 -m pip install -r requirements.txt sphinx-intl polib
   ```

2. **Create/update the Khmer catalogs** from the templates (safe to re-run;
   changed source strings become `fuzzy`, never silently overwritten):

   ```bash
   sphinx-intl update -p locales/pot -l km -d locales
   ```

3. **Translate** the `.po` files under `locales/km/LC_MESSAGES/` with any
   gettext editor — [Poedit](https://poedit.net/), Virtaal, or VS Code +
   gettext extension. Start with `getting_started/` (see `PROGRESS.md`).

4. **Build locally to QA** (Khmer HTML with your translations):

   ```bash
   sphinx-build -b html -j2 -D language=km . _build/html-km
   # then open _build/html-km/index.html
   ```

5. **Refresh the inventory** and commit `.po` + inventory changes:

   ```bash
   python3 tools/gen_inventory.py
   ```

## ច្បាប់មាតិកា / Content rules

- **កុំបកប្រែ / Do NOT translate:** code blocks, GDScript/C# identifiers, node names,
  file paths, UI element names *inside code*, `|substitution|` names,
  `:ref:`/`:doc:`/`:class:` role targets, URLs, license headers.
- **រក្សាទុក / Preserve exactly:** placeholders `{0}`, `%s`, reST markup
  (`` ` ` ``, `**`, `.. note::`), trailing punctuation style, leading/trailing spaces
  flagged in the po editor.
- Keep English technical terms in parentheses on first use where helpful,
  e.g. កន្សោម (expression), ថ្នាំង (node)។
- Terminology consistency: prefer terms already used in the Khmer Godot community;
  record new decisions in the glossary section below.

## QA checklist (before committing a batch)

- [ ] `sphinx-intl update` ran cleanly; fuzzy entries reviewed, not blanket-unfuzzied
- [ ] Local `km` HTML build succeeds; spot-check rendered pages (fonts, layout, code blocks)
- [ ] No machine-translated strings committed without human review (instruction #9)
- [ ] `tools/gen_inventory.py` output committed; `PROGRESS.md` numbers updated
- [ ] Commits reference the po file scope, e.g. `i18n(km): getting_started/first_look (N strings)`

## វប្បនធម៌ Review / Review culture

Every merged batch should pass one reviewer other than the translator where
possible. Mark uncertain strings with the po editor's "needs work" flag rather
than guessing.

## Glossary (seed — extend as translation proceeds)

| English | Khmer | Notes |
| --- | --- | --- |
| node | ថ្នាំង | Scene tree unit |
| scene | ឆាក | |
| script | ស្គ្រីប | Keep code terms in English when ambiguous |
| project | គម្រោង | |
| editor | កម្មវិធីកែសម្រួល | |
| engine | ម៉ាស៊ីនហ្គេម / engine | Community often keeps "engine" |
| signal | សញ្ញា | |
| property | លក្ខណសម្បត្តិ | |
| method | វិធីសាស្ត្រ | In classref context may stay "method" |
| documentation | ឯកសារ | |
