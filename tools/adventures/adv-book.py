# Scenario stat blocks, read from 150 dpi renders of Britannia and Beyond (PDF page = book page + 2).
# The Long Dark: book pp. 124-125 (r-126, r-127). A Mortal Harvest: pp. 140-141 (r-142, r-143).
# Attack tuple: (item name, skill, %, damage or None, adds DB, ranged, keeper note) - same as bb-bestiary-book.py.
A = {}


def npc(page, kind, ch, hp, db, build, mp, move, san_value, attacks, dodge, skills, armor_note, desc,
        errata=(), age=None, luck=None, actor_type='npc', san=('', ''), san_note='', spells='', powers=(), chars_note='',
        apr='1', apr_note=''):
    return dict(age=age, luck=luck, page=page, type=kind, region='', actor_type=actor_type, san_value=san_value,
                chars={k: (v if not isinstance(v, tuple) else v[0], '' if not isinstance(v, tuple) else v[1])
                       for k, v in ch.items()},
                hp=hp, db=db, build=build, mp=mp, move=dict(walk=move), apr=apr, apr_note=apr_note,
                attacks=list(attacks), dodge=dodge, skills=skills, armor='', armor_note=armor_note, san=san,
                san_note=san_note, spells=spells, desc=desc, powers=list(powers), errata=list(errata),
                chars_note=chars_note)


# ---------------------------------------------------------------- The Long Dark (pp. 115-125)
LD = {}
LD['Captio Lupis'] = npc(124, 'Retired Legionary of Legio VI Victrix',
    dict(str=70, con=75, siz=60, dex=70, int=60, pow=70, app=55, edu=45), 13, '+1D4', 1, 14, 7, 60,
    [('Brawl', 'Fighting (Brawl)', 65, '1D3', True, False, ''),
     ('Gladius', 'Fighting (Gladius)', 70, '1D6+1', True, False, ''),
     ('Pilum (thrown)', 'Fighting (Pilum)', 45, '1D8', False, False,
      'Thrown, but the book lists it under Fighting with no damage bonus. Kept as printed.'),
     ('Medium Shield', 'Fighting (Medium Shield)', 40, '1D4', True, False, '')], 35,
    {'Climb': 40, 'Empire': 40, 'Jump': 45, 'Language (Brythonic)': 45, 'Language (Latin)': 45, 'Ride': 45,
     'Spot Hidden': 55, 'Status': 40, 'Tactics': 40, 'Throw': 45},
    'Lorica segmentata (1D8+2), medium helmet (1D2) and medium shield (1D4).',
    'Retired centurion of Legio VI Victrix, born in Britannia to a Roman father and a Demetae mother. He keeps a foot '
    'in both worlds: he speaks Latin and Brythonic, drinks wine and beer, and fights in formation but sometimes '
    'roars a war cry and charges. Newly married to Carra, he farms cattle in Neidr Aberfa.',
    errata=['Brawl is printed 65% (32/12); a fifth of 65 is 13. Kept as printed.'], age=41, luck=55)
SPRITE_DESC = ('A local branch of the worms of the earth, born of prehistoric interbreeding between serpent people and '
               'humans (a variant of the type C worms of the earth). Under five feet tall, scrawny, with large heads, '
               'flaking mottled skin, reptile eyes and teeth; they see well in near darkness, speak a hissing tongue, '
               'use stone, wood and bone weapons and wear loincloths of black viper skin. Folklore calls them the '
               'Little People, sprites and pixies. The tribe has 24 members: 12 smaller sorcerers and 12 larger warriors.')
SPRITE_ATT = lambda pct: [
    ('Bite', 'Fighting (Bite)', 30, '1D4', False, False,
     'Poison: the victim must pass an Extreme CON roll or take 1D4 more damage.'),
    ('Brawl or weapon', 'Fighting (Brawl)', pct, '1D4', True, False,
     'Or by weapon: stone club or axe 1D6+1+DB, spear 1D6+DB, stone knife 1D4+DB.'),
    ('Spear (thrown)', 'Fighting (Spear, thrown)', pct, '1D6', False, False, 'Thrown: adds half DB (book: 1D6+1/2 DB).'),
    ('Rock (thrown)', 'Fighting (Rock, thrown)', pct, '1D6', False, False, 'Thrown: adds half DB (book: 1D6+1/2 DB).')]
CURSE = ('The Curse of the Little People',
         'Only sprites with POW 70 or more. One round and 1D3 magic points per use. Tricks that affect a person '
         '(trip, push, pinch, a moment of delusion) work on anyone in sight and need the caster to win an opposed '
         'POW roll. Tricks on things (food spoils, even milk in the cow; wine sours; plants wither; grain goes bad) '
         'need the caster to touch the thing or its container. A tripped or pushed victim makes a Regular DEX roll: '
         'on a failure 1 damage, on a fumble 1D3.')
LD['Sprite (Magic User)'] = npc(124, 'Lesser independent race (worm of the earth, sorcerer)',
    dict(str=(50, '(2D6+3)*5'), con=(55, '(3D6+1)*5'), siz=(35, '2D6*5'), dex=(65, '(2D6+6)*5'),
         int=(35, '2D6*5'), pow=(70, '4D6*5')), 9, '0', 0, 14, 8, None, SPRITE_ATT(30), 32,
    {'Climb': 80, 'Language (Brythonic)': 40, 'Language (Aklo)': 50, 'Stealth': 80, 'Throw': 30},
    'None.', SPRITE_DESC, actor_type='creature', san=('0', '1D6'), apr='1 or 2',
    apr_note='1 bite, 2 claws, or 1 weapon.', powers=[CURSE],
    san_note='0/1D6 to see this kind of worm of the earth.',
    chars_note='Values are the printed averages.',
    errata=['The book prints Language (Other): broken Brythonic 40% and Language (Own): debased Aklo 50%.'])
LD['Sprite (Warrior)'] = npc(125, 'Lesser independent race (worm of the earth, warrior)',
    dict(str=(55, '(3D6+1)*5'), con=(70, '4D6*5'), siz=(35, '2D6*5'), dex=(65, '(2D6+6)*5'),
         int=(25, '(1D6+2)*5'), pow=(50, '3D6*5')), 10, '0', 0, 10, 8, None, SPRITE_ATT(40), 32,
    {'Climb': 80, 'Language (Brythonic)': 40, 'Language (Aklo)': 50, 'Stealth': 80, 'Throw': 40},
    'None.', SPRITE_DESC + ' The warriors are larger and fight better, but have lost the curse.',
    actor_type='creature', san=('0', '1D6'), apr='1 or 2', apr_note='1 bite, 2 claws, or 1 weapon.',
    san_note='0/1D6 to see this kind of worm of the earth.', chars_note='Values are the printed averages.',
    errata=['The bite is printed 30% (15/6) while the other attacks are 40%. Kept as printed.'])
LD['Vipera Berus (Black Viper)'] = npc(125, 'The common viper (melanistic, Neidr Aberfa)',
    dict(str=35, con=35, siz=15, dex=90, pow=50), 5, '-2', -2, 10, 8, None,
    [('Bite', 'Fighting (Bite)', 40, '1D4', True, False, 'Plus severe poison (1D10).')], 45,
    {'Stealth': 90}, 'None.',
    "Britain's only venomous snake. In Neidr Aberfa, where the serpent people held them sacred, they are all "
    "black (melanistic): a Natural World roll knows this is rare but natural. Snakebite is common in the valley.",
    actor_type='creature')
LD['Bresal'] = npc(125, 'Cornovii noble, rejected suitor and troublemaker',
    dict(str=80, con=75, siz=80, dex=65, int=65, pow=60, app=55, edu=45), 15, '+1D4', 1, 12, 7, 60,
    [('Brawl', 'Fighting (Brawl)', 65, '1D3', True, False, ''),
     ('Bow', 'Fighting (Bow)', 50, '1D8', False, True, 'The book lists the bow under Fighting. Kept as printed.'),
     ('Seax', 'Fighting (Seax)', 65, '1D4+2', True, False, ''),
     ('Long Seax', 'Fighting (Long Seax)', 70, '1D8', True, False, ''),
     ('Medium Shield', 'Fighting (Medium Shield)', 40, '1D4', True, False, '')], 45,
    {'Fast Talk': 60, 'Intimidate': 35, 'Listen': 50, 'Language (Latin)': 25, 'Language (Brythonic)': 45,
     'Ride': 50, 'Spot Hidden': 50, 'Status': 45, 'Stealth': 60},
    'Leather and rings (1D4+1), light helmet (1) and medium shield (1D4).',
    "A proud Cornovii noble whom Carra turned down before she married Lupis. He stays with his cousin Findgall "
    "for Samhain and, with four warriors, tries to make Lupis look foolish.",
    age=37, luck=40, errata=['The stat block heading spells the name "Breasal"; the text uses "Bresal".'])
men = dict(LD['Bresal'])
men.update(type="Bresal's warriors (Ardar, Iucharba, Dowan and Adwen)",
           chars={**LD['Bresal']['chars'], 'edu': (35, '')},
           skills={**LD['Bresal']['skills'], 'Status': 15, 'Fast Talk': 5},
           desc="Bresal's four warriors: Ardar, Iucharba, Dowan and Adwen. Use one copy per warrior.",
           errata=["The book gives these men Bresal's statistics with EDU 35, Status 15% and Fast Talk at base "
                   "(5%). Age and Luck are Bresal's."])
LD["Bresal's Men"] = men

# ---------------------------------------------------------------- A Mortal Harvest (pp. 126-141)
MH = {}
INF_SK = {'Insight': 30, 'Intimidate': 35, 'Language (Latin)': 20, 'Language (Brythonic)': 45, 'Listen': 40, 'Spot Hidden': 50}
MOUNT_SK = {'Insight': 30, 'Intimidate': 50, 'Language (Latin)': 20, 'Language (Brythonic)': 45, 'Ride': 60,
            'Spot Hidden': 50, 'Throw': 60}
MOUNT_ATT = [('Brawl', 'Fighting (Brawl)', 65, '1D3', True, False, ''),
             ('Spear / Lance', 'Fighting (Spear/Lance)', 55, '1D6', True, False, ''),
             ('Long Seax', 'Fighting (Long Seax)', 50, '1D8', True, False, ''),
             ('Seax', 'Fighting (Seax)', 65, '1D4+2', True, False, '')]
TRIBE = 'A warrior of the Cornovii or the Dobunni, the two rival tribes on either side of Viroconium.'
MH['Cornovii / Dobunni Warrior (Infantry)'] = npc(140, 'Cornovii or Dobunni warrior, on foot',
    dict(str=70, con=70, siz=70, dex=70, int=60, pow=65, app=55, edu=35), 14, '+1D4', 1, 13, 8, 60,
    [('Brawl', 'Fighting (Brawl)', 60, '1D3', True, False, ''),
     ('Spear', 'Fighting (Spear)', 45, '1D6', True, False, ''),
     ('Bow', 'Fighting (Bow)', 45, '1D8', False, True, 'The book lists the bow under Fighting. Kept as printed.'),
     ('Axe', 'Fighting (Axe)', 45, '1D6', True, False, ''),
     ('Seax', 'Fighting (Seax)', 60, '1D4+2', True, False, '')], 35, INF_SK,
    'Hardened leather (1D4), or (25% chance) leather and rings (1D4+1).', TRIBE, age='20s', luck=50)
MH['Cornovii / Dobunni Warrior (Mounted)'] = npc(140, 'Cornovii or Dobunni warrior, mounted',
    dict(str=70, con=70, siz=70, dex=70, int=60, pow=70, app=55, edu=35), 14, '+1D4', 1, 14, 8, 65,
    MOUNT_ATT, 35, MOUNT_SK, 'Chainmail (1D8) and light helmet (1).', TRIBE, age='20s', luck=55)
MH['Cornovii / Dobunni Chieftain'] = npc(140, 'Cornovii or Dobunni clan chieftain',
    dict(str=70, con=70, siz=70, dex=70, int=60, pow=70, app=55, edu=35), 14, '+1D4', 1, 14, 8, 65,
    MOUNT_ATT, 35, MOUNT_SK, 'Chainmail (1D8) and light helmet (1).',
    'A clan chief of the Cornovii (Alban, Judoc, Peredur, Catigern) or the Dobunni (Piran, Vindex, Delcan). '
    'Use one copy per chieftain.', age='30s', luck=55,
    errata=["The chieftain's attacks, armour and skills are printed the same as the mounted warrior's."])
MH['Carden, the Dark Harper'] = npc(140, 'Undead bard (peat-bog mummy)',
    dict(str=55, con=115, siz=65, dex=80, int=75, pow=60, app=0, edu=95), 18, '0', 0, 12, 7, 45,
    [('Brawl', 'Fighting (Brawl)', 85, '1D3', True, False, ''),
     ('Seax', 'Fighting (Seax)', 85, '1D4+2', True, False, '')], 40,
    {'Art/Craft (Poetry)': 70, 'Art/Craft (Harp)': 70, 'Art/Craft (Singing)': 70, 'Art/Craft (Storytelling)': 70,
     'Charm': 80, 'Fast Talk': 65, 'Insight': 75, 'Language (Latin)': 70, 'Language (Brythonic)': 95, 'Listen': 55,
     'Oratory': 70, 'Persuade': 75, 'Status': 25, 'Stealth': 65, 'Spot Hidden': 55},
    '3 points of dense, leathery hide.',
    'Once the bard of Collfarna, a Cornovii village taken generations ago. Impaled but not enslaved, he rose undead '
    'with his own mind and will, and preserved himself in a peat bog: his skin is now black, wrinkled leather. He '
    'wears a long tunic, hooded cloak, boots and a silver torque, carries a Celtic short sword, a satchel and a half '
    'harp wrapped in velvet. Bright light would end him; he means to stop the next harvest first.',
    age='Ancient', luck=20, actor_type='npc', san=('1', '1D8'), san_note='1/1D8 to see Carden.',
    spells='Enthrall Victim, Siren\'s Song.',
    errata=['Status is printed "Status (Infamy) 25%".'])
SIDHE = ('The sídhe live in a part of the Dreamlands joined to Britannia, Caledonia and Hibernia, and sometimes cross '
         'into the waking world. Tall and beautiful, with smooth features, large almond eyes and long pointed ears, '
         'they can be generous or cruel, and are always alien and dangerous.')
SIDHE_ARMOR = ('They heal 1 HP per magic point spent. They are immune to mundane weapons; iron weapons, enchanted '
               'weapons, fire and spells affect them fully.')
MH['Sídhe Guard'] = npc(141, 'Sídhe warrior of Queen Maranwe',
    dict(str=70, con=70, siz=60, dex=60, int=70, pow=75, app=75, edu=95), 13, '+1D4', 1, 15, 10, 75,
    [('Brawl', 'Fighting (Brawl)', 65, '1D3', True, False, ''),
     ('Long Spear', 'Fighting (Long Spear)', 85, '1D10', True, False, ''),
     ('Long Sword', 'Fighting (Long Sword)', 85, '1D8', True, False, ''),
     ('Bow', 'Fighting (Bow)', 55, '1D8', False, True, 'The book lists the bow under Fighting. Kept as printed.')], 30,
    {'Charm': 50, 'Insight': 40, 'Intimidate': 45, 'Language (Latin)': 95, "Language (Tir'Sídhe)": 95,
     'Spot Hidden': 50},
    'Chainmail (1D8) and heavy helmet (2). ' + SIDHE_ARMOR, SIDHE + ' Guards wear glittering mail and silver helmets.',
    age='Timeless', luck=60, actor_type='creature', san=('0', '1D4'),
    san_note='0/1D4 to see a sídhe and realise its true nature.',
    errata=['Dodge is printed 30% under Weapons & Dodge and 50% under Skills. The sheet uses 30%.',
            "Tir'Sídhe is about 65% Hyperborean, with bits of other languages including Brythonic."])
MH['Queen Maranwe'] = npc(141, 'Sídhe noble, holder of the Amulet of Ludd',
    dict(str=60, con=75, siz=75, dex=80, int=80, pow=80, app=90, edu=95), 15, '+1D4', 1, 16, 10, 80,
    [('Brawl', 'Fighting (Brawl)', 50, '1D3', True, False, '')], 40,
    {'Charm': 80, 'Insight': 70, 'Language (Latin)': 95, "Language (Tir'Sídhe)": 95, 'Persuade': 85,
     'Status': 55, 'Stealth': 65},
    'None. ' + SIDHE_ARMOR.replace('They heal', 'She heals').replace('They are', 'She is').replace('affect them', 'affect her'),
    SIDHE + ' Maranwe is red-haired and playful, in a white gown and a jewelled gold tiara. She holds her father\'s '
    'Amulet of Ludd in her hilltop castle in the Otherworld.',
    age='Ancient', luck=60, actor_type='creature', san=('0', '1D4'),
    san_note='0/1D4 to see a sídhe and realise its true nature.',
    spells='Most Dreamlands spells, as the Keeper wishes.',
    errata=['Dodge is printed 40% under Weapons & Dodge and 60% under Skills. The sheet uses 40%.',
            'Status is printed "Status (Infamy) 55%".'])

# Third-party Mythos: placeholders (user decision 2026-12-09).
MH_PLACEHOLDERS = {"Gla'aki": 141, "Servant of Gla'aki": 141}
