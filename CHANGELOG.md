# Changelog

All notable changes to the Britannia & Beyond Foundry VTT module are documented here.
Release notes come from this file.

## [Unreleased]

## [1.1.0] - 2026-12-11

### Added
- Bestiary: Bean Sídhe, Beithir, Torc Triath, the three sea monsters (Thalassomedon, Os Ora, Leviathan), and the
  Pict (Commoner, Noble, Raider) and Hibernian (Commoner, Noble) warriors.
- Bestiary: the six named NPCs of chapters 13-14 (Kertigerna, Eoganan, Gartnait, Alpin, Auitoriga, Cunovali)
  with portraits and tokens; the Caledonia and Hibernia journals link to them.
- Painted portraits and round tokens for every book creature and warrior.
- Release checks: every referenced asset must exist, and the release notes come from this file.
- Build tools in `tools/` (bestiary, lore, adventures, art, pack compile) with `tools/README.md`.
- Wiki pages in `docs/wiki/` (Home, Bestiary, Adventures, Known Issues); the release copies them to the GitHub Wiki.
- Adventures: a paraphrased Keeper's Guide for each scenario (every part, cast, rewards, with book pages), the
  scenario stat blocks as actors (pp. 124-125 and 140-141), the scenario items with their rules, and placeholder
  scenes whose note opens the matching guide page.
- Lore: new journals *Introduction & Glossary* and *Folklore & the Mythos*; in Patrons & Organizations, the
  patronage rules, the five patrons (each with their p. 86 bonus), the Cohort of the Red Oak and the Fellowship of
  the Silver Spear. Wiki page *Lore*.

### Changed
- Bestiary rebuilt from the book (pp. 58-111): every value is read from the page and cites it. Skills, Dodge and
  attacks are embedded items, so attacks roll from the sheet. Powers are on the sheet; habitat, armour, spells,
  Sanity-loss conditions and printed-value oddities are in the Keeper notes.
- Third-party Mythos entities (Byatis, Eihort, Gla'aki, Y'golonac, Yegg-ha, Aphoom Zhah) are placeholders with
  the name and book page only, until their digital licence is confirmed.
- Requires CoC7 9.0+ and Cthulhu Invictus 0.5.1+.
- The release zip now includes `assets/`.
- The manifest declares the CoC7 9.0 data model (`flags.coc7Model`), so CoC7 no longer shows its *Update required*
  prompt for this module after each new version.
- Ignore LevelDB `LOCK` files from local pack compiles.
- Adventure NPCs that the book gives no statistics (for example Carra, Old Regol, the prefect) are now cast
  entries in the guide, not actors with invented statistics. Gla'aki and its servants are placeholders.
- Lore journals rebuilt from the book (chapters 1-14): every section of every chapter is a page, paraphrased, with
  its book page. Tables and rules are kept (distances, tribes, gods, legions, character-creation bonuses, the Pict
  and Hibernian warriors, the sídhe, chariot rules). The Shadow War entry links the related journals. Existing
  entry and page ids are kept, so old links still work. Journals that you already imported into a world do not
  change: import them again to get the new text.
- Third-party Mythos in the lore (also Tsathoggua and Valusia) is a name and the placeholder notice only.
- The Long Dark's farm list is a table in the guide, not an empty roll table. The invented "harvest festival
  garment" and "harps" items are removed.

### Fixed
- *The Long Dark* and *A Mortal Harvest* import again: each pack held one empty Adventure per NPC or item, so
  import created nothing. Each pack now holds one Adventure that imports everything in one step.
- Missing images: bestiary entries pointed at `assets/icons/bestiary/default-creature.webp` and the adventure
  entries at `assets/icons/adventures/default-*.webp`, which never existed.

## Earlier releases

v1.0.0–v1.0.3 (2026-03-15) predate this file. See the git tags and history.
