# QA Plan — coc7-britannia-beyond

Manual test plan. This module is content only; setup, pack compile and the smoke checks are in
`coc7-cthulhu-invictus/docs/QA-PLAN.md` (run them with both modules enabled).

Last run: 2026-12-09 — Foundry 13.351, CoC7 9.2, Invictus 0.5.2 (B1, B2a, B2b by script and Codex page check).

| # | Check | Pass when |
|---|-------|-----------|
| B1 | Open all 5 compendiums | All entries load, `invalid` is 0, no 404s in the network log. |
| B2 | Drag 3 bestiary creatures to a scene | Tokens have art; sheets open; attacks roll. |
| B2a | Open a warrior (Pict Noble) and a placeholder (Byatis) | The warrior sheet shows skills, attacks, Age and Luck; the placeholder shows only the name, page and notice. |
| B2b | Spot-check 3 stat blocks against the book (page in the Keeper notes) | Every value matches the printed page. |
| B3 | Open the lore and patron journals | Pages render; links resolve. |
| B4 | Import *The Long Dark* | One Adventure import creates its NPCs, creatures, items, handouts, journals and table. |
| B5 | Import *A Mortal Harvest* | Same as B4. |
| B6 | Disable Cthulhu Invictus | Foundry warns that this module needs it. |

## Known failures

- **B4/B5 fail.** Each adventure pack holds one *empty* Adventure document per NPC/item (21 and 18),
  not one Adventure that contains them. Import gives nothing. The adventures are not rebuilt yet.
- The bestiary 404s from 2026-12-05 are fixed (rebuilt bestiary with art; adventure entries use core icons).
