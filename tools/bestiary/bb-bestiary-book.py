# Britannia & Beyond bestiary, read from 150 dpi renders (PDF page = book page + 2).
# Same shape as bestiary-book.py. chars: {key: (value, formula)}; attacks: (name, skill, %, damage, addb, ranged, note)
B = {}
MM = 'Malleus Monstrorum Volume I: Monsters of the Mythos'
DOG_MAUL = ('Maul', 'With a successful bite the jaws lock on: 1D2 + DB damage each round after. The victim escapes only by '
            'injuring the animal (2+ damage); a trained dog may let go on its master\'s command.')
PACK = ('Pack Hunter', 'Animals in a pack harry prey together. An investigator attacked by two or more must make a DEX check '
        'with a penalty die or be knocked down; a mounted investigator whose horse is attacked by two or more makes a '
        'Ride or Drive check with a penalty die to keep the horse on its feet.')

# ── Chapter 8: The Wildlife of Britannia (pp. 58-63) ─────────────────────────
B['Badger'] = dict(page=58, type='Wildlife', region='Britannia',
  chars=dict(str=(35,'(1D6+4)*5'), con=(55,'(2D6+4)*5'), siz=(35,'(1D6+4)*5'), dex=(50,'3D6*5'), pow=(50,'3D6*5')),
  hp=9, db='-1', build=-1, mp=10, move=dict(walk=7), apr='1',
  attacks=[('Claws and Teeth', 'Fighting (Brawl)', 30, '1D6', True, False, 'Large, defensive claws and teeth.')],
  dodge=25, skills={'Listen': 40, 'Scent Prey': 75}, armor='1', armor_note='1 point of fur and hide.',
  san=('',''), habitat='Throughout Britannia, mostly in low hills and light woodland.',
  desc='The largest British member of its family: a short-legged, stocky animal of 10 to 13 kg with silver-grey fur and a '
       'black-and-white striped face. Mostly nocturnal and shy of people, but fiercely territorial and able to hold off '
       'much larger predators.',
  powers=[])
B['Celtic (Scottish) Wildcat'] = dict(page=58, type='Wildlife', region='Britannia and Caledonia',
  chars=dict(str=(30,'(1D6+3)*5'), con=(50,'3D6*5'), siz=(10,'(1D2+1)*5'), dex=(80,'(3D6+6)*5'), pow=(70,'(3D6+4)*5')),
  hp=6, db='-2', build=-2, mp=14, move=dict(walk=12), apr='1',
  attacks=[('Claws and Bite', 'Fighting (Brawl)', 30, '1D4', True, False, '')],
  dodge=35, skills={'Climb': 60, 'Stealth': 70}, armor='', armor_note='',
  san=('',''), habitat='Throughout Britannia and Caledonia.',
  desc='A wild cat twice the size of a house cat, with heavier bones and longer legs, striped tabby fur and a thick ringed '
       'tail with a black tip. It hunts birds, voles and mice and can interbreed with domestic cats.',
  powers=[])
B['Roe Deer'] = dict(page=59, type='Wildlife', region='Britannia (more common in the south)',
  chars=dict(str=(80,'(3D6+6)*5'), con=(65,'(3D6+3)*5'), siz=(50,'3D6*5'), dex=(65,'(3D6+3)*5'), pow=(50,'3D6*5')),
  hp=11, db='+1D4', build=1, mp=10, move=dict(walk=12), apr='1',
  attacks=[('Kick, Stomp or Gore', 'Fighting (Brawl)', 25, '1D6', True, False, 'Kicking, stomping or goring with antlers.')],
  dodge=32, skills={'Listen': 50, 'Spot Hidden': 45, 'Stealth': 45}, armor='1', armor_note='1 point of hide.',
  san=('',''), habitat='Throughout Britannia, often in woodland.',
  desc='The smaller of Britannia\'s two native deer, reddish to grey-brown. Common in the south of the province.',
  powers=[])
B['Red Deer'] = dict(page=59, type='Wildlife', region='Britannia, Caledonia and Hibernia',
  chars=dict(str=(90,'(4D6+4)*5'), con=(65,'(3D6+3)*5'), siz=(65,'(3D6+3)*5'), dex=(60,'(3D6+2)*5'), pow=(50,'3D6*5')),
  hp=13, db='+1D4', build=1, mp=10, move=dict(walk=12), apr='1',
  attacks=[('Kick, Stomp or Gore', 'Fighting (Brawl)', 25, '1D6', True, False, 'Kicking, stomping or goring with antlers.')],
  dodge=30, skills={'Listen': 50, 'Spot Hidden': 45, 'Stealth': 45}, armor='1', armor_note='1 point of hide.',
  san=('',''), habitat='Throughout Britannia, often in high valleys and hills.',
  desc='The larger native deer: reddish-brown with a grey face, growing a shaggy neck mane in the cold months. More '
       'numerous in the north, in Caledonia and across the sea in Hibernia.',
  powers=[])
DOG_DESC = ('Britannia\'s dogs are among the province\'s most valuable exports and are prized across the Empire as the '
            'finest in the world: intelligent, hardy and loyal, bred and trained for hunting, guarding and war.')
B['Hunting Dog (Britannia)'] = dict(page=59, type='Wildlife (domestic)', region='Britannia and across the Empire',
  chars=dict(str=(40,'(2D6+1)*5'), con=(60,'(3D6+2)*5'), siz=(35,'2D6*5'), dex=(70,'(3D6+4)*5'), pow=(60,'(3D6+2)*5')),
  hp=9, db='-1', build=-1, mp=12, move=dict(walk=12), apr='1',
  attacks=[('Bite', 'Fighting (Brawl)', 50, '1D4', True, False, 'Mostly bites; may rake with its nails. A successful bite allows a maul.')],
  dodge=42, skills={'Listen': 75, 'Track (by scent)': 60}, armor='', armor_note='',
  san=('',''), habitat='Throughout Britannia and across the Empire (widely exported).', source_note=f'Some material from {MM}, p. 189.',
  desc=DOG_DESC, powers=[DOG_MAUL, PACK])
B['Guard Dog (Britannia)'] = dict(page=60, type='Wildlife (domestic)', region='Britannia and across the Empire',
  chars=dict(str=(50,'3D6*5'), con=(50,'3D6*5'), siz=(60,'(3D6+2)*5'), dex=(60,'(3D6+2)*5'), pow=(60,'(3D6+2)*5')),
  hp=11, db='0', build=0, mp=12, move=dict(walk=10), apr='1',
  attacks=[('Bite', 'Fighting (Brawl)', 60, '1D4', True, False, 'Mostly bites; may rake with its nails. A successful bite allows a maul.')],
  dodge=42, skills={'Listen': 75, 'Track (by scent)': 60}, armor='', armor_note='',
  san=('',''), habitat='Throughout Britannia and across the Empire (widely exported).', source_note=f'Some material from {MM}, p. 189.',
  desc=DOG_DESC, powers=[DOG_MAUL, PACK])
B['War Dog (Britannia)'] = dict(page=60, type='Wildlife (domestic)', region='Britannia and across the Empire',
  chars=dict(str=(60,'(3D6+2)*5'), con=(70,'(3D6+4)*5'), siz=(50,'3D6*5'), dex=(65,'(3D6+3)*5'), pow=(60,'(3D6+2)*5')),
  hp=12, db='0', build=0, mp=12, move=dict(walk=12), apr='1',
  attacks=[('Bite', 'Fighting (Brawl)', 70, '1D4', True, False, 'Mostly bites; may rake with its nails. A successful bite allows a maul.')],
  dodge=42, skills={'Listen': 75, 'Track (by scent)': 60}, armor='', armor_note='',
  san=('',''), habitat='Throughout Britannia and across the Empire (widely exported).', source_note=f'Some material from {MM}, p. 189.',
  desc=DOG_DESC, powers=[DOG_MAUL, PACK])
B['Eurasian Brown Bear'] = dict(page=60, type='Wildlife', region='Britannia and Caledonia',
  chars=dict(str=(120,'(4D6+10)*5'), con=(75,'(2D6+8)*5'), siz=(120,'(4D6+10)*5'), dex=(55,'(2D6+4)*5'), pow=(50,'3D6*5')),
  hp=19, db='+2D6', build=3, mp=10, move=dict(walk=12, swim=7), apr='2',
  attacks=[('Paws and Bite', 'Fighting (Brawl)', 50, '0', True, False, 'Powerful paws, large claws and teeth. The book gives the damage as DB only.')],
  dodge=27, skills={'Climb': 40, 'Listen': 70, 'Scent Prey': 65, 'Swim': 80}, armor='4', armor_note='4 points of fur and gristle.',
  san=('',''), habitat='Throughout Britannia, mostly in hills and mountains near rivers or lakes.', source_note=f'Stats from {MM}, p. 186.',
  desc='Britannia\'s largest predator and its only bear: dark to yellowish brown, a metre or more at the shoulder, 250 to 300 kg, '
       'and over 3 m tall on its hind legs. It fights with brute force and 10 cm claws. Bears, above all the larger '
       'Caledonian ones, are hunted and shipped to the arenas of the Empire.',
  powers=[])
B['Eurasian Auroch'] = dict(page=61, type='Wildlife', region='Britannia',
  chars=dict(str=(190,'(5D6+20)*5'), con=(125,'(4D6+11)*5'), siz=(190,'(5D6+20)*5'), dex=(45,'(2D6+2)*5'), pow=(45,'(2D6+2)*5')),
  hp=31, db='+4D6', build=5, mp=7, move=dict(walk=12), apr='1',
  attacks=[('Charge, Gore and Trample', 'Fighting (Brawl)', 35, '2D6', True, False, '')],
  dodge=23, skills={'Scent Threat': 65}, armor='5', armor_note='5 points of hide and muscle.',
  san=('',''), habitat='Remote grassland and wetland near forests.', source_note=f'Stats from {MM}, p. 193.',
  desc='The wild ancestor of domestic cattle: a massive long-legged bovine with forward-curving horns and a reddish coat, '
       'the bull up to five and a half feet at the shoulder and well over a tonne. Dangerous and aggressive, above all '
       'bulls in the autumn rut. Already rare in Britannia.',
  powers=[])
B['Eurasian Elk'] = dict(page=61, type='Wildlife', region='Britannia',
  chars=dict(str=(150,'(4D6+16)*5'), con=(90,'(4D6+4)*5'), siz=(160,'(4D6+18)*5'), dex=(45,'(2D6+2)*5'), pow=(55,'(3D6+1)*5')),
  hp=25, db='+3D6', build=4, mp=11, move=dict(walk=10), apr='1',
  attacks=[('Smash (Antlers)', 'Fighting (Smash)', 45, '2D6', False, False, ''),
           ('Trample', 'Fighting (Trample)', 45, '1D6', True, False, '')],
  dodge=22, skills={'Scent Threat': 65}, armor='4', armor_note='4 points of thick hide.',
  san=('',''), habitat='Throughout Britannia, mostly in forests near water.',
  desc='The largest of all deer (the moose), nearly seven feet at the shoulder, with broad hand-shaped antlers. It grazes in '
       'forest and wades for water plants. Usually docile, but a bull that feels threatened tramples and batters.',
  powers=[])
B['Eurasian Lynx'] = dict(page=62, type='Wildlife', region='Britannia and the northern provinces',
  chars=dict(str=(35,'2D6*5'), con=(50,'3D6*5'), siz=(15,'(1D4+1)*5'), dex=(95,'(2D6+12)*5'), pow=(35,'2D6*5')),
  hp=6, db='-2', build=-2, mp=7, move=dict(walk=12), apr='1',
  attacks=[('Claws and Teeth', 'Fighting (Brawl)', 40, '1D4', True, False, '')],
  dodge=47, skills={'Climb': 80, 'Stealth': 90}, armor='', armor_note='',
  san=('',''), habitat='Britannia and the northern provinces, mostly forest and mountains.',
  desc='Britannia\'s only large wild cat, about 20 kg, reddish-brown with black spots, tufted ears and a bobbed tail. A '
       'solitary night hunter able to bring down deer, trapped for its fur and hated by farmers.',
  powers=[])
B['Eurasian Wolf'] = dict(page=62, type='Wildlife', region='Britannia',
  chars=dict(str=(95,'(2D6+12)*5'), con=(65,'(2D6+6)*5'), siz=(80,'(3D6+6)*5'), dex=(80,'(3D6+6)*5'), pow=(50,'3D6*5')),
  hp=14, db='+1D6', build=2, mp=10, move=dict(walk=10), apr='1',
  attacks=[('Bite', 'Fighting (Brawl)', 60, '2D6', True, False, 'Mostly bites; may rake with its claws. A successful bite allows a maul.')],
  dodge=40, skills={'Listen': 20, 'Scent Prey': 80, 'Spot Hidden': 50, 'Stealth': 25}, armor='2', armor_note='2 points of coarse fur and thick skin.',
  san=('',''), habitat='Throughout Britannia, mostly in forests or near large migrating herds.', source_note=f'Some material from {MM}, p. 189.',
  desc='The most feared natural predator in the British Isles: bigger than its grey cousins, 50 to 60 kg, with a long '
       'broad skull and a prized coat from black to cream. It follows the deer, goat and boar herds and hunts alone or in '
       'packs of 1D6+4.',
  powers=[DOG_MAUL[:1] + ('With a successful bite the jaws lock on: 1D2 + DB damage each round after. The victim escapes only '
                         'by injuring the animal (2+ damage).',), PACK])
B['White-tailed Eagle'] = dict(page=63, type='Wildlife', region='Britannia (coasts, more in the north)',
  chars=dict(str=(60,'(2D6+5)*5'), con=(65,'(2D6+6)*5'), siz=(50,'3D6*5'), dex=(95,'(2D6+12)*5'), pow=(65,'(2D6+6)*5')),
  hp=11, db='0', build=0, mp=13, move=dict(walk=6, fly=12), apr='1',
  attacks=[('Beak and Talons', 'Fighting (Brawl)', 45, '1D6', True, False, '')],
  dodge=50, skills={'Spot Hidden': 95}, armor='1', armor_note='1 point of feathers.',
  san=('',''), habitat='Throughout Britannia, mostly on the coast and more in the north.',
  desc='Britannia\'s largest bird of prey, the sea eagle: a wingspan over two metres, white fan-shaped tail, pale head and '
       'yellow bill. Wild ones attack people only near the nest, but trained eagles do real harm with beak and talons.',
  powers=[])
B['Wild Boar'] = dict(page=63, type='Wildlife', region='Britannia (more common in the south)',
  chars=dict(str=(100,'(3D6+10)*5'), con=(80,'(3D6+6)*5'), siz=(100,'(3D6+10)*5'), dex=(50,'3D6*5'), pow=(50,'3D6*5')),
  hp=18, db='+1D6', build=2, mp=10, move=dict(walk=10), apr='1',
  attacks=[('Charge and Tusks', 'Fighting (Brawl)', 40, '1D6', True, False, 'Charging, bashing and goring with its tusks.')],
  dodge=25, skills={'Listen': 50}, armor='3', armor_note='3 points of thick hide and muscle.',
  san=('',''), habitat='Throughout Britannia, far more common in the dense southern forests.',
  desc='Shy and nocturnal, with few natural enemies besides wolves, so boars grow huge: 80 to 100 kg and up to two metres '
       'long, with grey-brown, often striped fur. Cornered, a boar gores with its tusks and tramples the fallen.',
  powers=[])

# ── Chapter 9: The Monsters of Britannia & Beyond (pp. 64-77) ─────────────────
IRON = ('Iron Susceptibility (p. 64)', 'Immune to mundane weapons; full damage from enchanted weapons and spells. Iron weapons '
        'do only half damage: the corruption of the Underworld gives these sídhe some resistance to iron.')
B['Agassian'] = dict(page=64, type='A Remarkable and Dangerous Breed', region='Caledonia and Hibernia (north of Hadrian\'s Wall)',
  chars=dict(str=(60,'(3D6+2)*5'), con=(75,'(2D6+8)*5'), siz=(30,'(2D3+2)*5'), dex=(75,'(2D6+8)*5'), int=(35,'(2D6+5)*5'), pow=(65,'(2D6+6)*5')),
  hp=10, db='0', build=0, mp=13, move=dict(walk=12), apr='2', apr_note='Bite and claw.',
  attacks=[('Claws', 'Fighting (Claws)', 50, '1D4', False, False, 'Pins the victim with its claws.'),
           ('Venomous Bite', 'Fighting (Bite)', 50, '1D4', False, False, 'Plus venom: a further 1D10 damage over the next 1D3 hours; a Regular CON check halves it.')],
  dodge=40, skills={'Climb': 80, 'Jump': 70, 'Listen': 75, 'Spot Hidden': 60, 'Track': 90}, skills_note='Track by scent; once a day it adds a bonus die by tracking the quarry\'s spiritual aura.',
  armor='', armor_note='None, but takes minimum possible damage from non-magical weapons and heals 1 HP an hour.',
  san=('0','1D3'), san_note='For encountering an Agassian dog.',
  desc='A rare hunting dog bred by the tattooed tribes beyond the Wall, praised by Oppian as the best tracker there is. It '
       'looks like a thin, shaggy grey mongrel with dull grey eyes, a wide head full of teeth, grey claws and a broad black '
       'snout. The serpent people made the breed from hunting dogs, venomous snakes and a touch of Tindalosian hound. Few '
       'clans still breed pure Agassians; they are hard to train, bond only with a handful of people from weaning, seldom '
       'bark but hiss when angry, and are fiercely loyal once bonded.',
  powers=[('Retractable Claws', 'Claws like a big cat\'s make it an excellent climber and dangerous in close combat.'),
          ('Venom', 'Its hollow lower fangs deliver a fast toxin: 1D10 damage over 1D3 hours (pain, swelling, nausea, blurred vision). A Regular CON success halves it.'),
          ('Aura Tracking', 'Once it has a scent it seldom gives up. Once a day it adds a bonus die to Track by following the quarry\'s spiritual aura.'),
          ('Preternatural Blood', 'Takes minimum possible damage from non-magical weapons and heals 1 HP an hour.')])
B['Baobhan Sith'] = dict(page=65, type='Fairy Lover', region='Britannia, Caledonia and Hibernia',
  chars=dict(str=(90,'(4D6+4)*5'), con=(75,'(2D6+8)*5'), siz=(65,'(2D6+6)*5'), dex=(75,'(2D6+8)*5'), int=(50,'3D6*5'), pow=(65,'(2D6+6)*5'), app=(95,'(2D6+12)*5'), edu=(75,'(3D6+5)*5')),
  hp=14, db='+1D4', build=1, mp=13, move=dict(walk=9, fly=12), apr='3', apr_note='2 claws, 1 bite.',
  attacks=[('Claws and Bite', 'Fighting (Brawl)', 65, '1D4', True, False, 'Rakes with clawed hands and bites. Never carries weapons.')],
  dodge=37, skills={'Charm': 80, 'Listen': 65, 'Persuade': 50, 'Stealth': 70},
  armor='', armor_note='None, but immune to mundane weapons; half damage from iron weapons; full damage from enchanted weapons and spells.',
  spells='50% know 2-4 spells (Keeper\'s choice).', san=('1','1D6'), san_note='For seeing a baobhan sith and knowing what it truly is.',
  desc='A sídhe vampire corrupted by the mists of the Underworld that hunts the World of Iron by night for human blood. '
       'It appears as a tall, very beautiful woman in a long, usually green dress that hides deer hooves, and crosses between '
       'worlds at standing stones, fairy rings and ancient oaks. It can become a raven or hooded crow to travel far. Sunlight '
       'does not harm it, but dissolves its body and sends it back to the Dreamlands for a hundred days. A few cast spells.',
  powers=[('Deadly Seduction', 'Anyone who sees one makes a POW check; on a failure the victim is enchanted and willingly enters its embrace (but will not do drastic things such as walk into fire or attack friends). The charm is constant: a success gives immunity to every baobhan sith\'s charm for five minutes only. The Keeper may give a bonus die to those not attracted to women, to those deeply committed to someone else, and to those with a loyal dog, which also attacks the creature.'),
          ('Blood Draining', 'It bites the neck of an enchanted victim and drains 1D3 CON a combat round; at 0 CON the victim dies. When the victim has lost half its CON, it gets a second POW check with a bonus die: success breaks the enchantment and gives immunity to every baobhan sith until dawn. It sometimes tears open the chest and eats the organs.'),
          ('Shape Changing', 'Becomes a raven or hooded crow at will; in that form its beak does 1D2 + DB.'),
          ('Invulnerability', 'Immune to mundane weapons; half damage from iron weapons; full damage from enchanted weapons and spells.')])
B['Bean Sídhe'] = dict(page=66, type='Woman of the Fairy Mound', region='Burial mounds of Britannia, Caledonia and Hibernia',
  chars=dict(str=(50,'3D6*5'), con=(75,'(2D6+8)*5'), siz=(65,'(2D6+6)*5'), dex=(50,'3D6*5'), int=(50,'3D6*5'), pow=(55,'(3D6+1)*5'), app=(95,'(2D6+12)*5'), edu=(75,'(3D6+5)*5')),
  hp=14, db='0', build=0, mp=11, move=dict(walk=9), apr='1', apr_note='One icy touch a round.',
  attacks=[('Icy Touch', 'Fighting (Brawl)', 55, '1D6', False, False, 'Ignores all armour; only a dodge or a shield parry stops it.')],
  dodge=None, skills={'Art/Craft (Singing)': 80, 'Listen': 50, 'Persuade': 50, 'Stealth': 70},
  armor='', armor_note='None, but immune to mundane weapons; half damage from iron weapons; full damage from enchanted weapons and spells.',
  spells='25% know 1-3 spells (Keeper\'s choice).', san=('1','1D6'), san_note='For seeing a bean sídhe.',
  desc='A sídhe driven mad by grief. When the Milesians, armed with iron, defeated the sídhe and the survivors withdrew to '
       'the Dreamlands, some who had lost loved ones slipped into the Underworld and were corrupted. The Milesians buried '
       'the fallen sídhe in great mounds, and the bean sídhe, women of the fairy mound, are drawn there to mourn, above all '
       'when they sense a death nearby. She appears as a pale woman in white with red hair, keening at twilight and dawn. She '
       'is no omen and mostly ignores people, but turns on those who interrupt her mourning.',
  powers=[('Keening Wail', 'Once every three rounds. Everyone within 30 feet who hears it makes a POW check: fumble, the hearer dies; failure, lose 1D8 Sanity; Regular success, 1D6; Hard success, 1D4; Extreme success, 1D3.'),
          ('Icy Touch', 'Penetrates all armour; only dodging or blocking with a shield avoids it.'),
          ('Invulnerability', 'Immune to mundane weapons; half damage from iron weapons; full damage from enchanted weapons and spells.'),
          ('Reasoning with a Bean Sídhe', 'Someone who survives a Keening Wail sane and then makes a Hard Persuade roll can talk with her: she tells her story for an hour (1D4 Sanity to listen). If no one attacks her, she leaves and promises never to return, but after 2D8 years grief takes her again and she comes back.')])
B['Beithir'] = dict(page=68, type='The Lightning Serpent', region='Caledonia (far north)',
  chars=dict(str=(95,'(2D6+12)*5'), con=(80,'(3D6+6)*5'), siz=(100,'(4D6+6)*5'), dex=(65,'(2D6+6)*5'), int=(50,'3D6*5'), pow=(50,'3D6*5')),
  hp=18, db='+1D6', build=2, mp=10, move=dict(walk=6, swim=4), apr='2', apr_note='Sting and bite in the same round.',
  attacks=[('Bite', 'Fighting (Bite)', 45, '1D6', True, False, 'If it spends a charge, also a Deadly (2D10) electrical shock; see Lightning.'),
           ('Sting', 'Fighting (Sting)', 60, '1D3', True, False, 'Plus venom (see Poison Sting).')],
  dodge=None, skills={'Listen': 60, 'Spot Hidden': 50, 'Swim': 60, 'Stealth': 40}, armor='3', armor_note='3 points of thick scales.',
  san=('1','1D6'), san_note='For seeing a beithir.', source_note='The book reprints this creature from Shoggoth.net with permission.',
  errata=['Lightning: the Special Powers text gives 1D3+1 charges; the stat block gives 1D3. Both are kept.'],
  desc='Feared in the far north of Caledonia and almost unknown elsewhere. Legend says a snake whose cut-off head rejoins its '
       'body becomes a beithir, and it is seen most after thunderstorms. In truth it is an alien predator summoned by magic '
       'ages ago and now wild, often near ruins of the Fallen Kingdoms. Adults are about fourteen feet long (up to twenty), '
       'pale blue, indigo or near-black, with many curved teeth, two fangs, small horns, a row of spines, frilled ears, a '
       'venomous tail spike, and organs that store (but do not make) electricity. It breeds only once a century or two.',
  powers=[('Poison Sting', 'Lethal venom (4D10) that takes full effect in about two minutes; an Extreme CON success halves it. If the victim immerses the wound in natural water before then, the venom drops to Mild (1D10) and a Hard CON success resists it fully. The Picts know this; the beithir tries to keep victims from water.'),
          ('Lightning', 'It absorbs electricity in thunderstorms and can discharge it through its fangs 1D3+1 times after a storm (stat block: 1D3). A charged bite adds a Deadly (2D10) shock, an Other Form of Damage that CON checks do not reduce. It hunts with the sting and defends itself with charged bites. Immune to electricity, even a lightning strike.'),
          ('Immortality / Regeneration', 'While it holds at least one charge it does not age and, resting, heals 5 HP an hour (this does not use a charge). It spends its last charge only as a last resort.')])
B['Changeling'] = dict(page=69, type='A Sídhe-Swapped Imposter', region='Britannia, Caledonia and Hibernia',
  chars=dict(str=(50,'3D6*5'), con=(50,'3D6*5'), siz=(50,'3D6*5'), dex=(50,'3D6*5'), int=(50,'3D6*5'), pow=(50,'3D6*5'), app=(50,'3D6*5'), edu=(50,'3D6*5')),
  chars_note='Use the characteristics of the person it replaced, where known.',
  hp=10, db='0', build=0, mp=10, move=dict(walk=10), apr='1', apr_note='Unarmed or weapon.',
  attacks=[('Fighting', 'Fighting (Brawl)', 45, '1D3', True, False, 'Or by weapon type, as humans do.')],
  dodge=35, skills={'Fast Talk': 50, 'Intimidate': 50, 'Listen': 60, 'Stealth': 70}, skills_note='Plus any skills the Keeper chooses (those of the person it replaced).',
  armor='', armor_note='None, but armour may be worn.', spells='Only if the person it copies knew spells, or it learned them itself.',
  san=('0','0'), san_note='None to see it. 1/1D6 to see its body return to its true material.',
  desc='When the sídhe carry someone off to Tír na nÓg, most often a child, they may leave a changeling: a simulacrum made '
       'from sacks, twigs, leaves, buttons and twine, animated by magic into a perfect copy with all the person\'s memories. '
       'It believes it is that person, but it feels its memories as things it only read about; anger, spite and jealousy '
       'come easily and joy hardly at all, so it makes Sanity checks and Sanity recovery rolls with a penalty die. Most become '
       'bitter, violent, drunken or cruel (they are infertile). The Iron Society hunts changelings.',
  powers=[('Perfect Mimicry', 'A perfect physical copy with all the memories of the person; it believes it is that person, and Insight rolls reflect this.'),
          ('Strength of 20 Men', 'Once a day it rages for 1D4+1 rounds: its damage bonus doubles (with no damage bonus, it gains +1D4), and it ignores pain and wounds, so it may drop dead when the rage ends.'),
          ('Truth Revealed in Death', 'When it dies, or travels more than five Roman leagues (about seven miles) from the shores of Britannia, it turns back into the stuffed sack it was made from, which crumbles to dust within minutes. Caledonia and Hibernia do not count: the sídhe go there too.')])
B['Hag (Cailech)'] = dict(page=70, type='Deadly Witch of the Wilds', region='Britannia',
  chars=dict(str=(110,'(4D6+8)*5'), con=(105,'(4D6+7)*5'), siz=(90,'(4D6+4)*5'), dex=(80,'(4D6+2)*5'), int=(65,'(2D6+6)*5'), pow=(125,'(6D6+4)*5'), app=(35,'2D6*5'), edu=(75,'(3D6+5)*5')),
  hp=19, db='+1D6', build=2, mp=25, move=dict(walk=12), apr='3', apr_note='Two claws and a bite.',
  attacks=[('Claws', 'Fighting (Claws)', 45, '1D6', True, False, ''),
           ('Bite', 'Fighting (Bite)', 45, '1D4', True, False, '')],
  dodge=40, skills={'Climb': 75, 'Jump': 55, 'Listen': 65, 'Spot Hidden': 50, 'Stealth': 65},
  armor='3', armor_note='3 points of thick leathery skin; half damage from non-enchanted weapons.',
  spells='2-5 spells (Keeper\'s choice), often folkloric and tied to how she died (Breath of the Deep, Raise Night Fog, Freak Weather).',
  san=('1','1D8'), san_note='For encountering a hag.',
  desc='Called Cailech, Caile, Cailagh or Buach, and appeased at harvest festivals as the spirit of want and hunger. A hag '
       'was once a woman of the land (farmer, herder, herbalist, midwife) who died wrongly: murdered, or cast out to die of '
       'exposure, drowning or accident. A dark power offered her vengeance, and she rose from her grave a year and a day '
       'later, no longer human. She looks like a frail, veiled old woman until angered or near prey, when she grows huge, '
       'with long arms, claws, jagged teeth, glowing eyes and the marks of her death (seaweed, bog mud, moss). She hungers '
       'for human flesh.',
  powers=[('Filthy Wounds', 'With the optional infection rules (Invictus guide p. 49), CON checks against wounds she inflicts take a penalty die.'),
          ('Tough Hide', 'Half damage from mundane weapons.'),
          ('Lair Healing', 'If she returns to her lair (often near where she died), she regains all lost HP at the next sunset, so she retreats there when badly hurt.'),
          ('Dark Gifts', 'Each hag knows 2-5 spells chosen by the Keeper, usually tied to how she died.')])
B['Kelpie'] = dict(page=71, type='Fearsome Water Horse', region='The waterways of Britannia',
  chars=dict(str=(140,'(3D6+18)*5'), con=(65,'(2D6+6)*5'), siz=(130,'(4D6+12)*5'), dex=(65,'(2D6+6)*5'), int=(50,'3D6*5'), pow=(65,'(2D6+6)*5'), edu=(50,'3D6*5')),
  chars_note='Horse form shown. Human form: STR 80 (3D6+6)x5, CON 65, SIZ 65 (2D6+6)x5, DEX 65, INT 50, EDU 50, POW 65, APP 95 (2D6+12)x5; HP 13, DB +1D4, Build 1.',
  hp=19, db='+2D6', build=3, mp=13, move=dict(walk=8, swim=12), apr='2',
  attacks=[('Kick, Bite and Stamp (horse form)', 'Fighting (Brawl)', 60, '0', True, False, 'Horse form: damage is DB only, as printed.'),
           ('Fists or Weapon (human form)', 'Fighting (Brawl)', 60, '1D3', True, False, 'Human form: 1D3 + DB, or by weapon type (clubs, sickles).')],
  dodge=32, skills={'Scent': 75, 'Stealth': 60, 'Swim': 100}, armor='2', armor_note='2 points of thick shaggy hide in horse form.',
  spells='INT% chance to know 1D4 spells, usually about water or shaping its surroundings.',
  san=('1','1D6'), san_note='1/1D6 to see a kelpie in horse form once its nature is known; 1/1D3 in human form if the hooves are noticed; 0/1D2 to see it change form.',
  desc='Either a tall, attractive, naked person with horse hooves, or a soaking, shaggy horse with a dog\'s teeth; it switches '
       'at will. Kelpies guard Britannia\'s waterways against deep ones and other aquatic threats. They lurk submerged or in '
       'reeds, or pose as a lost, lame horse, and attack at once anyone tainted by the Mythos. Some druids say they carry the '
       'worthy to Tír na nÓg to serve the sídhe against the Great Old Ones; others that they were once human families sworn '
       'to the sídhe. In human form they speak Brythonic in guttural monosyllables. Slain, a kelpie dissolves into a greenish, '
       'oily jelly that smells of damp earth.',
  powers=[('Buffet (Maneuver)', 'Uses its weight to buffet a foe; on a success the foe is thrown to the ground.'),
          ('Gate', 'Fully submerged, it can open a gate to Tír na nÓg for 1 MP, plus 5 MP to take a rider.'),
          ('Drown', 'Breathes underwater. In human form it tackles foes into the water and holds them under; in horse form an opposed POW roll compels a target to climb on its back. A mounted target cannot dismount (unless others help, then a Hard POW roll), and is carried into the water to drown or be torn apart.')])
B['Leannan Sídhe'] = dict(page=72, type='The Dark Muse, Bane of Bards, Fairy Lover', region='Britannia, Caledonia and Hibernia',
  chars=dict(str=(80,'(4D6+2)*5'), con=(65,'(2D6+6)*5'), siz=(50,'3D6*5'), dex=(75,'(2D6+8)*5'), int=(65,'(2D6+6)*5'), pow=(100,'(4D6+6)*5'), app=(95,'(2D6+12)*5'), edu=(75,'(3D6+5)*5')),
  hp=11, db='+1D4', build=1, mp=20, move=dict(walk=12), apr='2', apr_note='2 strikes, or 1 strangle.',
  attacks=[('Claws', 'Fighting (Brawl)', 60, '1D4', True, False, 'Long nails or bony claws.'),
           ('Enchanted Dagger', 'Fighting (Knife)', 60, '1D6', True, False, 'See Enchanted Dagger.')],
  dodge=40, skills={'Charm': 70, 'Fast Talk': 50, 'Insight': 50, 'Listen': 60, 'Oratory / Rhetoric': 65, 'Persuade': 40, 'Stealth': 50},
  armor='', armor_note='None, but immune to mundane weapons; half damage from iron weapons; full damage from enchanted weapons and spells.',
  spells='2D4 (2-8) spells chosen by the Keeper.', san=('0','1'), san_note='0/1 for its otherworldly beauty; 1/1D6 to see an enraged leannan sídhe.',
  desc='A sídhe corrupted by the Underworld and the lure of the Mythos, also called ihiannan shee or leannan sith. The first '
       'loved a human poet and drove him to ever greater work until he stopped eating and sleeping and died; addicted to the '
       'nectar of his art, she sought others. She inspires artists and feeds on them as they burn out, loving and hating '
       'them. Most are female. Some pose as human companions, others stay invisible to all but the lover. Beautiful in true '
       'form, when angered she becomes a gaunt figure of blackened bones and glowing red eyes in a burial shroud. She fights '
       'only to protect her lover or keep him; the bond ends only with the death of one of them.',
  powers=[('Strangle (Maneuver)', 'Locks both hands round a throat: 1D4 + DB damage a round until the victim is dead or incapacitated, or she is pulled away or takes 4+ HP damage. The victim may break free with an opposed STR roll.'),
          ('The Dark Muse', 'Once a day she gives her chosen lover two bonus dice to an artistic skill. On a Hard success or better the work is a masterpiece, but the lover loses 1D6 Sanity and 1D6 CON. At 0 Sanity the artist takes their own life or stops eating and drinking until death; at 0 CON the artist dies of neglect.'),
          ('Enchanted Dagger', 'Bound to her; she makes it appear in her hand or vanish at will, and calls a thrown blade back. It vanishes when she dies.'),
          ('Invisibility', 'Invisible at will for as long as she likes, but cannot cast spells or attack while invisible; she may stay visible to her lover. When angry the power fails: those nearby glimpse her with a POW success.'),
          ('Invulnerability', 'Immune to mundane weapons; half damage from iron weapons; full damage from enchanted weapons and spells.')])
B['Llamhigyn Y Dwr'] = dict(page=73, type='The Dreaded Water Leaper', region='Britannia, Caledonia and Hibernia (most of all the waters of Valentia)',
  chars=dict(str=(35,'2D6*5'), con=(45,'(2D6+2)*5'), siz=(5,''), dex=(55,'(3D6+1)*5'), int=(35,'2D6*5'), pow=(55,'(3D6+1)*5')),
  hp=5, db='-2', build=-2, mp=11, move=dict(walk=4, swim=8, fly=6), move_note='Walk is crawling. It flies for up to three rounds at a time.', apr='2', apr_note='Bite and sting at one target in the same round.',
  attacks=[('Bite', 'Fighting (Bite)', 50, '1D6', True, False, ''),
           ('Sting', 'Fighting (Sting)', 50, '1', False, False, '1 point plus paralytic venom within 1D4 minutes; see Sting.')],
  dodge=27, skills={'Climb': 40, 'Spot Prey': 70, 'Stealth (in water)': 80, 'Swim': 85}, armor='1', armor_note='1 point of thick slimy hide.',
  san=('',''), san_note='Special: see Seeing a Water Leaper.',
  desc='Pronounced hlam-ig-in ee door. It looks like a big tan or greenish frog with bulbous eyes and bat-like wings, no '
       'hind legs, and a tapering tail with a venomous sting. Alone, in families of 2D4 or in schools of 1D12+8, it swims '
       'with its wings and leaps out to fly briefly at prey on banks and boats: fish, sheep at the water\'s edge, fishermen. '
       'It absorbs magic through its skin, so it lurks near temples, artifacts or a slumbering Great Old One, which feeds it '
       'and keeps it from ageing. Its origin is unknown.',
  powers=[('Seeing a Water Leaper', 'Anyone who sees one makes a Sanity roll: fumble, struck dead; failure, lose 1D8 Sanity; Regular success, 1D6; Hard success, 1D4; Extreme success, 1D3.'),
          ('Screech', 'Once a day. Hearers make a Sanity check (1/1D6); those driven insane are stunned, immobile and helpless for 1D8 minutes.'),
          ('Sting', 'A fast paralytic, no damage; the victim goes numb within 1D4 minutes and makes a CON check: fumble, heart attack and death; failure, total paralysis; Regular success, 2 penalty dice to physical tasks; Hard success, 1 penalty die; Extreme success, no penalty but numb hands and feet. Effects last 1D6x10 minutes. Two stings a day.'),
          ('Death by Drowning', 'It drags helpless prey into deep water to drown. One can drag off a youth or small sheep; several together take adult humans.')])
SEA = ('In the days when the serpent people held Britannia, they enchanted great ocean predators, made them immortal and bound '
       'them to sleep in the depths and rise to smash human invasion fleets. One by one the invaders killed them; three '
       'survive, mostly asleep but sometimes waking to feed. Most of the spells and artifacts to command them were lost when '
       'the serpent kingdom fell, but cults and sorcerers seek them.')
B['Thalassomedon'] = dict(page=74, type='Gwddf Hir, the Sea Lord of Mare Britannicum', region='Mare Britannicum',
  chars=dict(str=(225,''), con=(220,''), siz=(250,''), dex=(70,''), pow=(65,'')),
  hp=47, db='+5D6', build=6, mp=13, move=dict(swim=12), apr='1',
  attacks=[('Bite', 'Fighting (Bite)', 50, '1D8', True, False, '')],
  dodge=35, skills={'Stealth': 80}, armor='8', armor_note='8 points of thick hide.',
  san=('1','1D6'), san_note='For seeing Thalassomedon.',
  desc='Gwddf Hir ("long neck" in Brythonic), Thalassomedon ("sea lord" in Greek): a magically enhanced plesiosaur about 38 '
       'feet long, 20 of them neck, with an oval body, two pairs of flippers, a short tail and a snake-like head full of '
       'sharp teeth. ' + SEA,
  powers=[])
B['Os Ora'] = dict(page=75, type='Gialla Cnamh, the Bone Jaws of Mare Hibernicum', region='Mare Hibernicum',
  chars=dict(str=(240,''), con=(250,''), siz=(275,''), dex=(55,''), pow=(65,'')),
  hp=52, db='+5D6', build=6, mp=13, move=dict(swim=14), apr='1',
  attacks=[('Bite', 'Fighting (Bite)', 50, '1D12', True, False, ''),
           ('Ram', 'Fighting (Ram)', 50, '1D10', True, False, 'Usually against ships, to break the hull.')],
  dodge=27, skills={'Stealth': 95}, armor='10', armor_note='10 points of thick armoured scales.',
  san=('1','1D6'), san_note='For seeing Os Ora.',
  desc='Gialla Cnamh or Os Ora ("bone jaws" in Hibernian and Latin): a magically enhanced armoured fish (a dunkleosteus) '
       'just over 28 feet long, whose huge head has bony plates instead of teeth. Its bite is crushing; it rams hulls from '
       'below with its armoured head. ' + SEA,
  powers=[])
B['Leviathan'] = dict(page=75, type='The Beast of Mare Germanicum', region='The seas around Britannia',
  chars=dict(str=(275,''), con=(295,''), siz=(365,''), dex=(55,''), pow=(55,'')),
  hp=66, db='+7D6', build=8, mp=11, move=dict(swim=12), apr='1',
  attacks=[('Bite', 'Fighting (Bite)', 50, '1D10', True, False, ''),
           ('Ram / Tail Slap', 'Fighting (Ram/Tail Slap)', 50, '1D12', True, False, 'Usually against ships, to break the hull.'),
           ('Crush', 'Fighting (Crush)', 50, '1D20', True, False, 'It breaches at speed and lands on a ship.')],
  dodge=27, skills={'Stealth': 80}, armor='12', armor_note='12 points of thick hide.',
  san=('1','1D6'), san_note='For seeing Leviathan.',
  desc='A magically enhanced relative of the sperm whale (Livyatan melvillei), just under 60 feet long, with a huge head and '
       'jaws of teeth, some over a foot long. It rams ships with its head or smashes them with its tail. ' + SEA,
  powers=[])
B['Selkie'] = dict(page=75, type='Shape-Shifting Seal Folk', region='Coasts of Britannia',
  chars=dict(str=(75,'(4D6+1)*5'), con=(75,'(4D6+1)*5'), siz=(65,'(2D6+6)*5'), dex=(75,'(4D6+1)*5'), int=(65,'(2D6+6)*5'), pow=(75,'(4D6+1)*5'), app=(50,'3D6*5'), edu=(60,'(2D6+5)*5')),
  chars_note='Human form shown. Seal form: STR 100 (4D6+6)x5, CON 100 (4D6+6)x5, SIZ 80 (4D6+2)x5, DEX 75, INT 65, EDU 60, POW 75, no APP; HP 18, DB +1D6, Build 2, Move 6 / 14 swimming.',
  hp=14, db='+1D4', build=1, mp=15, move=dict(walk=9, swim=6), move_note='Seal form: 6, swimming 14.', apr='1',
  attacks=[('Fighting', 'Fighting (Brawl)', 40, '1D4', True, False, 'Both forms; or by weapon type in human form.')],
  dodge=37, skills={'Art/Craft (Fishing)': 85, 'Natural World': 85, 'Pilot (Boat)': 85, 'Swim': 75}, skills_note='Swim 95% in seal form.',
  armor='', armor_note='None in human form; 3 points of thick hide in seal form.',
  spells='Those in control of their power often learn spells to command local animals (such as Call Fish) and others such as Control Weather.',
  san=('0','0'), san_note='None to see either form; 1/1D6 to see the change between them.',
  desc='Human on land, seal at sea. The sídhe noticed human sailors who dreamed of the sea, let a few live a day as seals, '
       'and offered a pact: serve the sídhe as agents and messengers, guard Britannia\'s shores against the Old Ones and their '
       'allies, and pass the gift to their children. Selkies may never harm a seabird or seal (breaking this geas: 2 penalty '
       'dice to all rolls and 1 POW lost every 10 minutes until they die or atone). They sicken and lose 1D10 CON a day when '
       'more than a day from the sea. Most are solitary fishermen. They feel driven to attack Mythos creatures, above all sea '
       'creatures, and sense their nature 50% of the time within 100 yards; a POW check resists the urge, and they get a '
       'bonus die to Sanity checks against such creatures. Heirs may reject the pact by shedding their seal skin, losing '
       'their powers and the geas; harm to the shed skin wounds them alike, and spells needing the victim\'s presence work '
       'through it.',
  powers=[('Higher POW', 'Otherwise a normal human, with a higher than average POW.'),
          ('Shapechange', 'For 6 MP, changes between human and giant seal. Below 6 MP, it is stuck in its current form.'),
          ('Sídhe Touched', 'Spells that affect or block sídhe magic also affect a selkie.')])
B['Torc Triath'] = dict(page=77, type='Cruel Swine of the Dark Demon', region='Britannia',
  chars=dict(str=(110,'(4D6+8)*5'), con=(130,'(4D6+12)*5'), siz=(110,'(4D6+8)*5'), dex=(35,'2D6*5'), int=(50,'3D6*5'), pow=(35,'2D6*5')),
  hp=24, db='+2D6', build=3, mp=7, move=dict(walk=10), apr='1', apr_note='Bash, bite or gore.',
  attacks=[('Bash or Bite', 'Fighting (Brawl)', 60, '1D6', True, False, 'Charges and bashes with its full weight, or bites.'),
           ('Gore', 'Fighting (Gore)', 60, '1D8', True, False, '')],
  dodge=35, skills={'Intimidate': 40, 'Scent': 50}, armor='', armor_note='Can be harmed only by enchanted weapons or spells.',
  san=('0','1D6'), san_note='For seeing a torc triath moccus.',
  desc='Also torc triath moccus, torc moccus, the King of the Boars. Early in the Roman occupation a desperate druid circle '
       'sacrificed twelve Roman captives and their twelve executioners around a wild boar and prayed to Cernunnos the Hunter '
       'to make it Britannia\'s defender. The Dark Demon, an avatar of Nyarlathotep, answered instead and made it a huge, '
       'poison-bristled engine of ruin. The first Moccus was destroyed, but it sired young on wild and domestic sows; a '
       'normal-looking boar of its blood changes for good at the last full moon of autumn, doubling in size and growing the '
       'envenomed bristles, and rampages until slain.',
  powers=[('Poisoned Bristles', 'Its spine bristles ooze poison that runs down its flanks and sprays when it shakes. Anyone who fights it with a short weapon (pugio, saex) or is hurt by it is exposed; a medium or longer weapon is safe unless it wins and injures the wielder. 1D2 hours after exposure: six hours of fever, vomiting, temporary blindness and spasms, 2D10 damage, halved with an Extreme CON roll.'),
          ('Enchanted Hide', 'Harmed only by enchanted weapons or spells.')])

# ── Chapters 13-14: generic warriors (human NPCs; named NPCs are left for the lore work) ──
def warrior(page, kind, region, ch, hp, db, build, mp, move, san_value, attacks, dodge, skills, armor_note, desc, errata=(), age=None, luck=None):
    return dict(age=age, luck=luck, page=page, type=kind, region=region, actor_type='npc', san_value=san_value,
                chars={k: (v, '') for k, v in ch.items()}, hp=hp, db=db, build=build, mp=mp, move=dict(walk=move), apr='1',
                attacks=attacks, dodge=dodge, skills=skills, armor='', armor_note=armor_note, san=('', ''), desc=desc,
                powers=[], errata=list(errata))
PICT = ('A typical warrior of the Pictish clans of Caledonia, ruled by chieftains from hilltop strongholds. Picts see Rome as '
        'a foreign evil hungry for their land and people; there may be quiet, but never true peace.')
B['Pict Warrior (Commoner)'] = warrior(101, 'Average Pict Warrior: Commoner', 'Caledonia',
  dict(str=60, con=60, siz=60, dex=50, int=45, pow=55, app=45, edu=45), 12, '0', 0, 11, 8, 55,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 50, '1D3', True, False, ''),
   ('Large Shield', 'Fighting (Large Shield)', 35, '1D4+1', True, False, ''),
   ('Long Spear', 'Fighting (Long Spear)', 50, '1D10+1', True, False, ''),
   ('Short Sword (Seax or Gladius)', 'Fighting (Short Sword)', 50, '1D6', True, False, '')], 45,
  {'Charm': 20, 'Climb': 35, 'Insight': 35, 'Intimidate': 40, 'Language (Latin)': 35, 'Language (Pictish)': 45, 'Listen': 40,
   'Own Kingdom (Britannia)': 25, 'Oratory / Rhetoric': 25, 'Persuade': 40, 'Ride': 35, 'Spot Hidden': 45, 'Stealth': 30,
   'Throw': 30, 'Track': 30}, 'Soft leather (1D3) and a light helmet (+1).', PICT)
B['Pict Warrior (Noble)'] = warrior(101, 'Average Pict Warrior: Noble', 'Caledonia',
  dict(str=65, con=60, siz=65, dex=50, int=80, pow=70, app=55, edu=95), 12, '+1D4', 1, 14, 8, 70,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 50, '1D3', True, False, ''),
   ('Large Shield', 'Fighting (Large Shield)', 35, '1D4+1', True, False, ''),
   ('Long Spear', 'Fighting (Long Spear)', 50, '1D10+1', True, False, ''),
   ('Short Sword (Seax or Gladius)', 'Fighting (Short Sword)', 50, '1D6', True, False, '')], 45,
  {'Charm': 20, 'Climb': 35, 'Empire': 10, 'Insight': 35, 'Intimidate': 40, 'Language (Latin)': 35, 'Language (Pictish)': 95,
   'Listen': 40, 'Own Kingdom (Britannia)': 35, 'Oratory / Rhetoric': 25, 'Persuade': 40, 'Ride': 35, 'Spot Hidden': 45,
   'Stealth': 30, 'Throw': 30, 'Track': 30}, 'Chainmail (1D8), medium helmet (1D2) and medium shield (1D4).', PICT)
B['Pict Warrior (Raider)'] = warrior(101, 'Average Pict Warrior: Raider', 'Caledonia',
  dict(str=65, con=60, siz=65, dex=50, int=80, pow=70, app=30, edu=95), 12, '+1D4', 1, 14, 8, 70,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 65, '1D3', True, False, ''),
   ('Spear', 'Fighting (Spear)', 40, None, False, False, 'The book gives no damage; use a spear from the weapons compendium.'),
   ('Axe', 'Fighting (Axe)', 45, None, False, False, 'The book gives no damage; use an axe from the weapons compendium.'),
   ('Short Sword (Seax or Gladius)', 'Fighting (Short Sword)', 40, '1D6', True, False, ''),
   ('Bow', 'Ranged Weapons (Bow)', 35, '1D8', False, True, '')], 40,
  {'Appraise': 20, 'Climb': 45, 'Empire': 10, 'First Aid': 35, 'Intimidate': 45, 'Language (Latin)': 35, 'Language (Pictish)': 95,
   'Listen': 40, 'Own Kingdom (Britannia)': 25, 'Spot Hidden': 45, 'Stealth': 40, 'Throw': 40, 'Track': 30},
  'Hard leather (1D4), or fights nude for a bonus die to Intimidate.', PICT,
  errata=['The Raider\'s characteristics except APP are printed the same as the Noble\'s (INT 80, EDU 95). Kept as printed.'])
HIB = ('A typical Hibernian warrior. They travel light in raiding war bands and shun heavy armour; every warrior carries '
       'javelins and a thrusting spear (some barbed, 1D3 more damage when pulled out), a short stabbing sword and a large '
       'shield (1D6 armour). Bows are almost unknown in Hibernia.')
B['Hibernian Warrior (Commoner)'] = warrior(111, 'Average Hibernian Warrior: Commoner', 'Hibernia',
  dict(str=70, con=65, siz=75, dex=65, int=45, pow=55, app=65, edu=45), 14, '+1D4', 1, 11, 7, 55,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 50, '1D3', True, False, ''),
   ('Large Shield', 'Fighting (Large Shield)', 35, '1D4+1', True, False, ''),
   ('Long Spear', 'Fighting (Long Spear)', 50, '1D10+1', True, False, ''),
   ('Short Sword', 'Fighting (Short Sword)', 50, '1D6', True, False, '')], 45,
  {'Animal Handling': 40, 'Insight': 45, 'Intimidate': 50, 'Language (Goidelic)': 45, 'Listen': 45, 'Natural World': 80,
   'Occult': 75, 'Ride': 45, 'Spot Hidden': 40, 'Stealth': 30}, 'Large shield (1D6) and soft leather (1D3).', HIB, age=25, luck=55)
B['Hibernian Warrior (Noble)'] = warrior(111, 'Average Hibernian Warrior: Noble', 'Hibernia',
  dict(str=80, con=75, siz=80, dex=70, int=55, pow=65, app=75, edu=60), 15, '+1D4', 1, 13, 8, 65,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 65, '1D3', True, False, ''),
   ('Large Shield', 'Fighting (Large Shield)', 55, '1D4+1', True, False, ''),
   ('Long Spear', 'Fighting (Long Spear)', 65, '1D10+1', True, False, ''),
   ('Javelin', 'Fighting (Javelin)', 60, '1D6', True, False, 'Thrown javelins; the book lists it under Fighting.'),
   ('Short Sword', 'Fighting (Short Sword)', 70, '1D6', True, False, '')], 55,
  {'Art/Craft (Poetry)': 30, 'Insight': 55, 'Intimidate': 60, 'Language (Goidelic)': 60, 'Listen': 40, 'Natural World': 40,
   'Occult': 65, 'Oratory / Rhetoric': 45, 'Ride': 65, 'Spot Hidden': 50, 'Stealth': 35, 'Status': 80},
  'Large shield (1D6) and soft leather (1D3).', HIB, age=35, luck=65)

# ── Chapters 13-14: named NPCs (read from r-105..r-107, r-116) ──
def npc(page, kind, region, ch, san, hp, db, build, mp, move, age, luck, attacks, dodge, skills, armor_note, desc, errata=(), spells=None):
    d = warrior(page, kind, region, ch, hp, db, build, mp, move, san, attacks, dodge, skills, armor_note, desc, errata, age, luck)
    if spells:
        d['spells'] = spells
    return d
BOW_NOTE = 'Printed as Fighting (Bow); a bow uses Ranged Weapons (Bow).'
B['Kertigerna of the Caledonii'] = npc(104, 'Caledonii noble, envoy and translator', 'Caledonia',
  dict(str=50, con=55, siz=45, dex=45, int=80, pow=65, app=45, edu=85), 60, 10, '0', 0, 13, 8, 26, 50,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 50, '1D3', True, False, '')], 60,
  {'Charm': 50, 'Empire': 20, 'Fast Talk': 50, 'Insight': 65, 'Language (Latin)': 50, 'Language (Pictish)': 95, 'Listen': 55,
   'Own Kingdom (Caledonia)': 65, 'Oratory / Rhetoric': 50, 'Persuade': 65, 'Ride': 40, 'Spot Hidden': 45},
  'Typically none; may wear soft leather (1D3) under her clothes.',
  'A fair-skinned young woman with a mane of red hair, daughter and granddaughter of chieftains, educated in law, lore and '
  'history. A Roman slave in her family taught her Latin. Captured near Hadrian\'s Wall, she blinded a captor who tried to abuse her '
  'and was scarred in return; she then talked the Romans into a ten-year treaty with the Caledonii. She now advises chieftains '
  'and translates for them. She respects Rome but serves the Picts, and both sides call on her for hard negotiations.',
  errata=['The skill list prints "Caeldonia"; read as Caledonia.'])
B['Eoganan of the Vacomagi'] = npc(104, 'Caledonian explorer and guide', 'Caledonia',
  dict(str=55, con=60, siz=50, dex=55, int=60, pow=55, app=40, edu=60), 50, 11, '0', 0, 11, 9, 30, 65,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 65, '1D3', True, False, ''),
   ('Spear', 'Fighting (Spear)', 55, '1D6', True, False, ''),
   ('Bow', 'Ranged Weapons (Bow)', 50, '1D8', False, True, BOW_NOTE)], 45,
  {'Charm': 25, 'Climb': 40, 'Empire': 25, 'Insight': 45, 'Language (Latin)': 50, 'Language (Pictish)': 95, 'Listen': 45,
   'Own Kingdom (Caledonia)': 55, 'Natural World': 55, 'Navigate': 60, 'Oratory / Rhetoric': 20, 'Persuade': 60, 'Ride': 30,
   'Spot Hidden': 40, 'Track': 45},
  'Leather and rings (1D4+1).',
  'A traveller and explorer of the cold lands: the Orkneys, the west, even the Giant\'s Causeway in Hibernia. Born to a rural '
  'family on Caledonia\'s east coast, he guides Caledonian raiders south and Roman parties north and sells each to the other, '
  'loyal only to his passion for new places. He knows ancient forts, lost places and old sídhe stone rings. The governor '
  'Caerellius Priscus now wants his knowledge of the terrain; Eoganan plans to sell what he learns to everyone.',
  errata=['The heading prints "Vagomagi" and the skill list "Caeldonia" and "Navagate"; read as Vacomagi, Caledonia and Navigate.'])
B['Gartnait of the Dumnonii'] = npc(105, 'Briton raider, "picta insania"', 'Caledonia',
  dict(str=70, con=75, siz=60, dex=65, int=55, pow=65, app=50, edu=50), 45, 13, '+1D4', 1, 13, 8, 32, 50,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 70, '1D3', True, False, ''),
   ('Bow', 'Ranged Weapons (Bow)', 45, '1D8', False, True, BOW_NOTE),
   ('Great Axe', 'Fighting (Great Axe)', 60, '1D10', True, False, ''),
   ('Long Sword', 'Fighting (Long Sword)', 50, '1D8', True, False, '')], 45,
  {'Climb': 55, 'Fast Talk': 40, 'Intimidate': 60, 'Language (Latin)': 35, 'Language (Pictish)': 95, 'Listen': 50,
   'Navigate': 30, 'Own Kingdom (Caledonia)': 35, 'Spot Hidden': 55, 'Stealth': 50, 'Swim': 40, 'Throw': 40, 'Track': 50},
  'Leather scales (1D6), or fights nude for a bonus die to Intimidate.',
  'A Dumnonian who lost family, clan and people in one night\'s Roman attack in the southwest, then fled north to the Picts. '
  'His battle frenzy and hatred of Rome won him their respect and the garrisons\' nickname "picta insania" (the painted '
  'madman); there is a bounty on his head. He has heard that many of his tribe\'s slaves are held in Londinium, and he and '
  'his raiders plan a raid on the city. He seeks allies who can get him in or his kin out.',
  errata=['Move is printed 8; STR and DEX above SIZ at age 32 give 9 by the Keeper Rulebook. Kept as printed.',
          'The skill list prints "Caeldonia" and "Navagate"; read as Caledonia and Navigate.'])
B['Alpin of the Taexali'] = npc(105, 'Caledonian merchant', 'Caledonia',
  dict(str=50, con=60, siz=50, dex=55, int=70, pow=60, app=55, edu=65), 55, 11, '0', 0, 12, 8, 40, 60,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 40, '1D3', True, False, ''),
   ('Short Sword', 'Fighting (Short Sword)', 60, '1D6', True, False, '')], 45,
  {'Accounting': 65, 'Charm': 45, 'Empire': 10, 'Insight': 55, 'Language (Latin)': 60, 'Language (Pictish)': 95, 'Listen': 45,
   'Own Kingdom (Caledonia)': 35, 'Oratory / Rhetoric': 40, 'Persuade': 50, 'Ride': 30, 'Spot Hidden': 55, 'Stealth': 40},
  'Soft leather (1D3).',
  'A Highland merchant who saw opportunity in Rome. He bought an old Roman slave, Aliburnus, to teach him Latin, and now runs '
  'a secret trade between raiders of Roman outposts and Roman merchants in Habitancum. His family has grown rich, but the '
  'overland route is dangerous and his people would hate to learn who his partners are. He plans coastal ships to Londinium '
  'and needs people who can show his tribes that peaceful trade pays.',
  errata=['Move is printed 8; age 40 gives 7 by the Keeper Rulebook. Kept as printed.',
          'The skill list prints "Caeldonia"; read as Caledonia.'])
B['Auitoriga the Druid'] = npc(114, 'Hibernian druid', 'Hibernia',
  dict(str=60, con=75, siz=55, dex=70, int=85, pow=90, app=60, edu=85), 65, 13, '0', 0, 18, 9, 39, 90,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 60, '1D3', True, False, ''),
   ('Large Knife', 'Fighting (Large Knife)', 60, '1D4+2', True, False, '')], 65,
  {'Animal Handling': 45, 'Art/Craft (Sing)': 65, 'Cthulhu Mythos': 15, 'Empire': 13, 'Insight': 70, 'Intimidate': 75,
   'Language (Brythonic)': 45, 'Language (Latin)': 20, 'Language (Goidelic)': 85, 'Listen': 60, 'Natural World': 75,
   'Occult': 80, 'Oratory / Rhetoric': 75, 'Other Kingdoms (Any)': 20, 'Own Kingdom (Hibernia)': 60, 'Ride': 95,
   'Science (Astrology)': 70, 'Science (Augury)': 75, 'Spot Hidden': 50, 'Stealth': 65, 'Status': 80},
  'None.',
  'Born to the Nagnatae with one blue and one brown eye; a snow-white streak appeared in her flaming red hair at fifteen. '
  'After twenty years of druidic training she is skilled in augury, sorcery, lore and ritual, but afraid: her visions show '
  'winters growing harsher until the ice never melts. The gods tell her she needs allies against the coming cold, so she '
  'wanders Ériu until fate leads her to them. She wears black robes.',
  spells='Alter Weather, Augury, Bat Form, Blight/Bless Crop, Charm Animal, Create Storm, Curse, Dismiss Spirit, Enchant Spear, '
         'Evil Eye, Healing, Journey to the Other Side, Raise Night Fog, Spirit Summoning, Wandering Soul, Warmth of Mind.')
B['Cunovali of the Ebdani'] = npc(114, 'Hibernian prince and charioteer', 'Hibernia',
  dict(str=70, con=75, siz=80, dex=80, int=65, pow=70, app=85, edu=60), 70, 15, '+1D4', 1, 14, 8, 20, 70,
  [('Fighting (Brawl)', 'Fighting (Brawl)', 68, '1D3', True, False, ''),
   ('Large Shield', 'Fighting (Large Shield)', 60, '1D4+1', True, False, ''),
   ('Long Spear', 'Fighting (Long Spear)', 70, '1D10', True, False, ''),
   ('Javelin', 'Fighting (Javelin)', 75, '1D6', True, False, 'Thrown javelins; the book lists it under Fighting.'),
   ('Short Sword', 'Fighting (Short Sword)', 75, '1D6', True, False, '')], 65,
  {'Animal Handling': 55, 'Art/Craft (Poetry)': 50, 'Drive / Teamster': 50, 'Empire': 20, 'Insight': 65, 'Intimidate': 65,
   'Language (Latin)': 30, 'Language (Goidelic)': 60, 'Listen': 50, 'Natural World': 50, 'Occult': 70,
   'Oratory / Rhetoric': 55, 'Other Kingdoms (Any)': 10, 'Own Kingdom (Hibernia)': 40, 'Ride': 95, 'Spot Hidden': 60,
   'Stealth': 40, 'Status': 90},
  'Large shield (1D6) and soft leather (1D3).',
  'A tall, handsome 20-year-old prince of the Ebdani with a long moustache and lime-stiffened blonde hair, raised a warrior '
  'and an almost uncanny horseman and charioteer. A Romanised slave taught him Latin, and he is endlessly curious about Rome, '
  'claiming it is to prepare for war. He will be king when his mother dies. An insult or a challenge to his people makes '
  'him an implacable enemy; beating him in single combat, saving his life, or a fine speech with a Hard Persuade roll '
  'changes his mind, grudgingly.')
