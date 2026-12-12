# QA Plan — coc7-britannia-beyond

Manual test plan. This module is content only; setup, pack compile and the smoke checks are in
`coc7-cthulhu-invictus/docs/QA-PLAN.md` (run them with both modules enabled).

Last runs, on Foundry 13.351, CoC7 9.2, Invictus 0.5.2:

- 2026-12-11, for 1.1.0: B1, B2, B4 and B5 (counts and `invalid`), B5a, B7.
- 2026-12-09: B1, B2a, B2b, B3, B4, B5 (script and Codex page check).

| # | Check | Pass when |
|---|-------|-----------|
| B1 | Open all 5 compendiums | All entries load, `invalid` is 0, no 404s in the network log. |
| B2 | Drag 3 bestiary creatures to a scene | Tokens have art; sheets open; attacks roll. |
| B2a | Open a warrior (Pict Noble) and a placeholder (Byatis) | The warrior sheet shows skills, attacks, Age and Luck; the placeholder shows only the name, page and notice. |
| B2b | Spot-check 3 stat blocks against the book (page in the Keeper notes) | Every value matches the printed page. |
| B3 | Open the lore (12) and patron (11) journals | `invalid` is 0; every page starts with its book page; *Caledonia* page 4 shows the three Pict warrior tables; every `@UUID` link on *The Shadow War of Britannia* opens its entry. |
| B4 | Import *The Long Dark* | One import creates 6 actors, 2 items, 2 journals (guide, handout), 5 scenes and 5 folders (Journal, Scenes, NPCs, Creatures, Items); `invalid` is 0; every `@UUID` link and scene note opens its target; the handout is visible to players. |
| B5 | Import *A Mortal Harvest* | One import creates 8 actors (2 placeholders), 5 items, 1 journal, 6 scenes and 5 folders; same checks as B4. |
| B5a | Roll Captio Lupis' Gladius from his sheet | The attack uses Fighting (Gladius) 70%. |
| B6 | Disable Cthulhu Invictus | Foundry warns that this module needs it. |
| B7 | Load a world that last ran an older version | CoC7's *Update required* prompt does not list Britannia & Beyond. |

## Known failures

- None open. Fixed on 2026-12-09: B4/B5 (each pack held empty Adventure documents) and the bestiary 404s.
- CoC7 9.2 shows an empty weapon-skill list on unlocked NPC sheets (see the wiki page *Known Issues*). Roll B2 and B5a
  with the sheet locked.
