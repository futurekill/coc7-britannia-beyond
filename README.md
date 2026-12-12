# Cthulhu Invictus: Britannia & Beyond — Foundry VTT Module

An expansion module for **Cthulhu Invictus** set in the Roman province of **Britannia**, the barbarian lands of **Caledonia**, and **Hibernia** during the reign of Antoninus Pius (145 A.D.).

Based on *Britannia & Beyond* by Golden Goblin Press.

## Requirements

- **Foundry VTT** v13+
- **Call of Cthulhu 7th Edition** system (`CoC7`) 9.0+ (tested with 9.2)
- **Cthulhu Invictus** module (`coc7-cthulhu-invictus`) 0.5.1+ — *required dependency*

## Features

This module adds content only — no new mechanical systems. All optional rules from Module 1 work seamlessly with Britannia content.

### Bestiary (45 actors)

Rebuilt from the book: every stat block is read from the page and cites its page number. Each actor has its
skills, Dodge and attacks as embedded items (attacks roll from the sheet), the special powers on the sheet, and
Keeper notes (source page, habitat, armour, spells, Sanity-loss conditions and any printed-value oddities).
Book creatures have painted portraits and round tokens.

- **Wildlife of Britannia (14, ch. 8):** Badger, Celtic Wildcat, Roe Deer, Red Deer, Hunting / Guard / War Dog,
  Eurasian Brown Bear, Auroch, Elk, Lynx and Wolf, White-tailed Eagle, Wild Boar.
- **Monsters of Britannia & Beyond (14, ch. 9):** Agassian, Baobhan Sith, Bean Sídhe, Beithir, Changeling,
  Hag (Cailech), Kelpie, Leannan Sídhe, Llamhigyn Y Dwr, the three sea monsters (Thalassomedon, Os Ora,
  Leviathan), Selkie, Torc Triath.
- **Warriors (5, ch. 13-14):** Pict Warrior (Commoner, Noble, Raider) and Hibernian Warrior (Commoner, Noble).
- **Named NPCs (6, ch. 13-14):** Kertigerna of the Caledonii, Eoganan of the Vacomagi, Gartnait of the Dumnonii, Alpin of the Taexali (ch. 13); Auitoriga the Druid, Cunovali of the Ebdani (ch. 14).
- **Mythos placeholders (6):** Byatis, Eihort, Gla'aki, Y'golonac, Yegg-ha and Aphoom Zhah are third-party
  intellectual property. These entries hold only the name and the book page until the digital licence for them is
  confirmed. The book itself gives them no statistics.

The sídhe of Tír na nÓg are in the Cthulhu Invictus bestiary.

### Lore Journals (12 entries, 69 pages)

A paraphrased reference to the setting chapters, in book order. Each page starts with its book page; tables and
rules are kept. See the wiki page *Lore*.

- Introduction & Glossary (pp. 4-8)
- A History of Britannia (pp. 9-13, timeline and governors)
- Life in Roman Britannia (ch. 3: rule, legions, auxiliaries, client kingdoms)
- Geography, Economy & Trade (ch. 4: features, routes, distances, economy)
- The People of Britannia (ch. 5: status, character-creation options, the tribes)
- A Tour of the Province of Britannia (ch. 6: the South, Valentia, the North, the Frontier)
- Religion & the Druids (ch. 7: gods, druids, *The Eternal Sacrifice*, temples)
- Folklore & the Mythos (ch. 10)
- The Mythos in Britannia (ch. 12: creatures, gods, serpent people, the sídhe and their stat block)
- Caledonia, the Land of the Picts (ch. 13: history, tribes, Pict warriors, Mythos hooks, notable Picts)
- Hibernia, the Land of Winter (ch. 14: tribes, gods, warriors, chariot rules, Mythos hooks)
- The Shadow War of Britannia (overview, with links to the related journals)

### Patrons & Organizations (11, chapter 11)

- **Patronage in Britannia**: the patronage rules (p. 81).
- **Patrons**: Amulius Drusus Elvorix, Julia Sabellia, Sergius "The Smile" Veldius, Calvinis Netacius, Cammius
  Fimbria Trenico, each with their patron bonus (p. 86).
- **Organizations**: Praefectura Civilis VII, Centuria VII Munerum Extraordinariorum, the Cohort of the Red Oak,
  the Fellowship of the Silver Spear and the Iron Society.

## Third-Party IP Advisory

*Britannia & Beyond* uses creatures and elements by Ramsey Campbell (Byatis, Eihort, Gla'aki, Y'golonac), Brian Lumley (Yegg-ha), the Clark Ashton Smith estate (Tsathoggua), the Lin Carter estate (Aphoom Zhah), and Robert E. Howard's estate via Cabinet Licensing LLC (Valusia) under separate permissions. Until Golden Goblin Press confirms that the digital licence covers them, this module keeps them as placeholders without their text or statistics.

### Adventure Scenarios (2)

Each scenario is one Foundry Adventure: import it from its compendium and everything is created in its own folders.
Each has a paraphrased Keeper's Guide (every part of the scenario, the cast, rewards, book pages), the scenario's
stat blocks as actors, its items, and placeholder scenes. People the book gives no statistics are cast entries in the
guide, not actors.

**The Long Dark** (pp. 115-125) — Samhain in Neidr Aberfa. 6 actors (Captio Lupis, sprites, black viper, Bresal and
his men), handout *The Long Dark Papers #1*, 2 items, 5 scenes.

**A Mortal Harvest** (pp. 126-141) — the Cornovii flee south before the harvest. 8 actors (warriors, chieftains,
Carden the Dark Harper, sídhe guard, Queen Maranwe, and Gla'aki and its servants as placeholders), 5 items (Amulet of
Ludd, Ring of Maranwe, Carden's gifts), 6 scenes.

*Maps: the scenes use one placeholder image with a note that opens the right guide page; there are no book maps.*

## Installation

1. Install the base **coc7-cthulhu-invictus** module first
2. In Foundry, *Add-on Modules → Install Module*, paste the manifest URL:
   `https://github.com/futurekill/coc7-britannia-beyond/releases/latest/download/module.json`
3. Activate both modules in your CoC7 world

## Project Structure

```
coc7-britannia-beyond/
├── module.json                              # Manifest (depends on coc7-cthulhu-invictus)
├── assets/art/bestiary/                     # Creature portraits (512 px webp)
├── assets/tokens/bestiary/                  # Round tokens (400 px webp)
├── assets/scenes/placeholder-map.webp       # Shared placeholder scene background
├── tools/check-assets.py                    # CI: every referenced module file exists
├── tools/{bestiary,lore,adventures,art}/    # Pack-source builds and art prompts (see tools/README.md)
├── tools/pack.mjs                           # Compile every pack (Foundry CLI installed outside the repo)
├── docs/QA-PLAN.md, docs/ART.md, docs/wiki/ # Test plan; art prompts; wiki pages (copied to the GitHub Wiki)
├── lang/en.json                             # English localization
├── styles/britannia.css                     # Supplementary styles
├── packs/
│   ├── bestiary/_source/                    # 45 creature and NPC Actors
│   ├── journal/_source/                     # 12 lore JournalEntries
│   ├── patrons-and-organizations/_source/   # 11 patron and organization JournalEntries
│   ├── the-long-dark/_source/               # 1 Adventure (The Long Dark)
│   └── a-mortal-harvest/_source/            # 1 Adventure (A Mortal Harvest)
└── .gitignore
```

## Credits

- **Setting**: *Britannia & Beyond* by Oscar Rios, published by Golden Goblin Press
- **System**: Call of Cthulhu 7th Edition for Foundry VTT by the Miskatonic Investigative Society
- **Module Development**: Built with assistance from Claude (Anthropic)

## License

Fan-made digital implementation for personal use. All intellectual property belongs to respective rights holders. Confirm licensing before public distribution.
