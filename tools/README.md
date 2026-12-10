# Build tools

These scripts generate the pack sources in `packs/*/_source/` from data files. Edit the data files, run the build,
then compile. Run them from the repo root. Every build reads only its own folder and the two module folders. It
never reads the book. Values were read from page renders of *Britannia & Beyond*; each entry cites its page.
The release zip does not include `tools/`.

| Folder | Data | Build | Output |
|--------|------|-------|--------|
| `bestiary/` | `bb-bestiary-book.py` | `python3 -I tools/bestiary/bb-build.py . ../coc7-cthulhu-invictus` | `packs/bestiary/_source` |
| `lore/` | `lore-NN-*.py` (one per chapter) | `python3 -I tools/lore/lore-build.py . --write` | `packs/journal/_source`, `packs/patrons-and-organizations/_source` |
| `adventures/` | `adv-book.py`, `adv-text-ld.py`, `adv-text-mh.py` | `python3 -I tools/adventures/adv-build.py . ../coc7-cthulhu-invictus` | `packs/the-long-dark/_source`, `packs/a-mortal-harvest/_source` |
| `art/` | `bbmanifest.py` (prompts; also in `docs/ART.md`) | `ART_RAW=<folder outside the repo> python3 -I tools/art/run.py` | raw PNGs; then `tools/art/mktoken.sh in.png out.webp` for tokens |

The bestiary and adventure builds need the Cthulhu Invictus module next to this one (they read its skill icons).
Existing document ids are kept by name, so links into the packs stay valid. `lore-build.py` without `--write` only
runs its checks: links, ids, stub text, and the third-party Mythos placeholder rule.

## Compile

Close Foundry first (LevelDB locks). The Foundry CLI is not a dependency of this repo; install it elsewhere:

```bash
cd <folder outside the repo> && npm i @foundryvtt/foundryvtt-cli
FVTT_CLI=<that folder> node tools/pack.mjs .
python3 -I tools/check-assets.py
```

## Rules for the data

- Third-party Mythos (Byatis, Eihort, Gla'aki, Y'golonac, Yegg-ha, Tsathoggua, Aphoom Zhah, Ylidheem, Yhoundeh,
  Valusia): the name, `PH` and a book page only. `lore-build.py` checks this.
- Book prose is paraphrased, never copied. Printed oddities are kept as printed, with a note.
