# Changelog

All notable changes to the Britannia & Beyond Foundry VTT module are documented here.
Release notes come from this file.

## [Unreleased]

### Added
- Bestiary: Bean Sídhe, Beithir, Torc Triath, the three sea monsters (Thalassomedon, Os Ora, Leviathan), and the
  Pict (Commoner, Noble, Raider) and Hibernian (Commoner, Noble) warriors.
- Painted portraits and round tokens for every book creature and warrior.
- Release checks: every referenced asset must exist, and the release notes come from this file.
- Wiki pages in `docs/wiki/` (Home, Bestiary, Known Issues); the release copies them to the GitHub Wiki.

### Changed
- Bestiary rebuilt from the book (pp. 58-111): every value is read from the page and cites it. Skills, Dodge and
  attacks are embedded items, so attacks roll from the sheet. Powers are on the sheet; habitat, armour, spells,
  Sanity-loss conditions and printed-value oddities are in the Keeper notes.
- Third-party Mythos entities (Byatis, Eihort, Gla'aki, Y'golonac, Yegg-ha, Aphoom Zhah) are placeholders with
  the name and book page only, until their digital licence is confirmed.
- Requires CoC7 9.0+ and Cthulhu Invictus 0.5.1+.
- The release zip now includes `assets/`.
- Ignore LevelDB `LOCK` files from local pack compiles.

### Fixed
- Missing images: bestiary entries pointed at `assets/icons/bestiary/default-creature.webp` and the adventure
  entries at `assets/icons/adventures/default-*.webp`, which never existed. Adventure entries now use Foundry's core
  icons until the adventures are rebuilt.

## Earlier releases

v1.0.0–v1.0.3 (2026-03-15) predate this file. See the git tags and history.
