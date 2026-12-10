# Britannia and Beyond pp. 97-105: Chapter 13, Caledonia. Numbers and stat blocks read from r-100..r-106.
def _pict(title, ch, der, attacks, armor, skills):
    rows = ''.join(f'<tr><td>{k}</td><td>{v}</td></tr>' for k, v in ch)
    return (f'<h3>Average Pict warrior: {title}</h3><table><thead><tr><th>Char.</th><th>Value</th></tr></thead>'
            f'<tbody>{rows}</tbody></table><p><strong>Derived:</strong> {der}</p>'
            f'<p><strong>Attacks per round:</strong> 1. {attacks}</p><p><strong>Armor:</strong> {armor}</p>'
            f'<p><strong>Skills:</strong> {skills}</p>')

J.append(('Caledonia, the Land of the Picts', 'TKEbZSawLtAjVr3z', [
('Caledonia at a glance', '97–98', '''
<p><em>The chapter's story: nine days north of the Antonine Wall, Zosimos helps the Caledonian bard Dulcinea close a
doorway between worlds while Dexia's iron-tipped arrows, Rufus and Dulcinea's kin hold off baobhan sith. The Decantae
celebrate, and their chieftain gives the trio the information they sought. "People were people, after all."</em></p>
<p>North of the walls lies a land Rome never conquered. To Romans, everything south of Hadrian's and the Antonine Wall is
civilisation; everything north is the savage land of the Picts, and going there means death. To its people it is the
Kingdom of Caledonia.</p>
<p><em>Note (book sidebar):</em> much Roman "knowledge" of Caledonia is propaganda. "Picts" (painted) is a Roman slur not
used until the third century, and "Caledonia" names only one of many peoples. The setting follows history where it can and
departs from it for the sake of the story.</p>
<h3>Geography</h3>
<ul>
<li>All the land north of the Antonine Wall: just over 30,000 square miles, over 40% of the island.</li>
<li>Three regions: the <strong>Highlands</strong> (mountains, north), the <strong>Uplands</strong> (high hills and valleys,
south) and the <strong>Lowlands</strong> between them.</li>
<li>Cooler than Britannia; the west is warmer and wetter (ocean currents, storms). Harsher winters, with heavy snow in the
Lowlands and on high ground. Mostly moorland with conifer and deciduous woods.</li>
<li>Very few large settlements and no proper roads, which would only help an invader. People live in countless hillforts
and villages, many hidden, because Rome destroyed those it found; the survivors are hardened by decades of war.</li>
</ul>'''),
('Brief history', '98–99', '''
<p>Caledonia's dealings with Rome (see also <em>A History of Britannia</em>):</p>
<ul>
<li><strong>43 A.D.</strong> The Cornavii chieftain submits to Claudius as one of eleven British chieftains; the bond is too
distant to last.</li>
<li><strong>71 A.D.</strong> Governor Quintus Petellius Cerialis invades; the Votodini (as printed) come under Roman control,
the Selgovae are nearly encircled, the Venicones hold, and their border becomes the frontier.</li>
<li><strong>78 A.D.</strong> Governor Gnaeus Julius Agricola fortifies the frontier, including a large fortress on the north
bank of the Tay.</li>
<li><strong>82 A.D.</strong> Agricola invades. Legio IX Hispana is nearly destroyed in a night attack, saved by cavalry. The
Picts turn to raids until Roman troops are sent to Germania, then rival tribes unite for an offensive.</li>
<li><strong>83 A.D.</strong> Battle of Mons Graupius: 30,000 Picts under Calgacus ("the most distinguished for birth and
valor" even to Romans) against Agricola's 20,000 with naval support. The Picts lose 10,000, Rome 360; two-thirds of the
Picts escape into the Highlands. The fleet sails round the north, proving Britain an island; Rome claims total
pacification.</li>
<li><strong>85 A.D.</strong> Agricola is recalled to acclaim, falls from the emperor's favour, holds no further post, and
dies in 93 A.D. aged 53, perhaps poisoned.</li>
<li><strong>87 A.D.</strong> Too costly after troops leave for the Dacian Wars, Rome pulls back to the Uplands.</li>
<li><strong>122 A.D.</strong> Hadrian's Wall begun: 80 miles from the Mare Germanicum to the Mare Hibernicum, with linked
forts of nearly 600 men and towers of 12 to 20. Completed 128 A.D.</li>
<li><strong>139–142 A.D.</strong> Antoninus Pius reverses Hadrian's containment and orders governor Quintus Lollius Urbicus,
a veteran general and former governor of Germania Inferior, to conquer Caledonia.</li>
<li><strong>143 A.D.</strong> Urbicus retakes much of the Lowlands abandoned in 87, conquers the Votadini, Selgovae,
Novantae and Dumonii, and begins the Antonine Wall. Rome again claims total victory.</li>
<li><strong>155 A.D.</strong> The Antonine Wall is completed. (Beyond the usual period: in 163 A.D. it and the lands south of
it are abandoned and Hadrian's Wall is the border again.)</li>
</ul>'''),
('People, language and culture', '99–100', '''
<p>There is no "Pictish" people: the word is a Roman slur for everyone in Caledonia. They are Celts, close in culture and
language to the southern Celts: light-skinned, tall and sturdy, often red-haired; men usually bearded and long-haired; men
and women often bear large tattoos on arms, chest and sometimes face.</p>
<h3>Tribes (south to north)</h3>
<ul>
<li><strong>Verturiones:</strong> closest to the Antonine Wall, in the lower Spey valley.</li>
<li><strong>Venicones:</strong> the isthmus between the Tay and Forth bays.</li>
<li><strong>Caledonii:</strong> central Caledonia, north of the Verturiones; Rome named the whole land after them.</li>
<li><strong>Cerones:</strong> the west coast, around the coastal hillfort of Credigone.</li>
<li><strong>Decantae:</strong> north of the Caledonii in central Caledonia; the name means "the Noble Ones"; they fought
Agricola early on.</li>
<li><strong>Vacomagi:</strong> the west coast, around the hillfort of Tamia; the name may mean "Those who share a bond".</li>
<li><strong>Taexali:</strong> northern coast, around the large seaside hillfort town of Devana; defeated early but never
occupied.</li>
<li><strong>Carnonacae:</strong> the north-west coast; they have never met Roman forces.</li>
<li><strong>Caernii and Cornavii:</strong> the far north; unknown to Rome, and other Picts speak of them only in
whispers.</li>
</ul>
<p>A tribe's wealth often rests on successful raids. Tribes always raided each other for cattle and treasure; the legions
gave them a common enemy and rich plunder, and Roman coin and luxuries now reach the far north and the islands.</p>
<h3>Language</h3>
<p>"Pictish" is close to Brythonic, structurally like the Brythonic of Valentia (Wales). A Brythonic speaker understands
Pictish fully with a successful roll with one penalty die (and the reverse); on a failure they still get the general
idea.</p>
<h3>Culture</h3>
<p>Celtic culture without a century of Roman rule: the same art, music, religion, myths, traditions and moral code as
the south. Noble chieftains agree the laws; bards memorise and recite them and advise chieftains on what is lawful, and a
chieftain who breaks the law risks public dishonour. Druids keep the people in balance with nature and guard them from
mystical dangers. Strong family ties and a warrior culture; proud, defiant, quick to anger, slow to forgive. Defending their
homeland has become part of their identity.</p>'''),
("Caledonia's defenders", '100–101',
'''<p>Every man able to fight, and many women, are trained to defend home and family. Men must keep their arms in repair and
answer the chieftain's muster. All women learn to fight with knife, feet and fists; children learn to evade danger or help
from a distance.</p>
<ul>
<li>Every man, woman and child in Caledonia has at least <strong>35% Brawl</strong>.</li>
<li>Men: at least +10% in two of Spear (30%), Axe (25%), Sword (30%), Bow (25%), Throw (20%), or a good reason not to.</li>
<li>Non-warrior women and children (12 or younger): +10% in Dodge (35%), Stealth (20%) and Throw (20%).</li>
</ul>
<p>Pict warriors are hardy runners, stealthy, fearless and fierce but not reckless: they strike hard and fast and vanish,
refusing to stand toe to toe with armoured legionaries. Rome calls it cowardice; Caledonia remains free.</p>
<p><strong>Weapons and armour:</strong> spear or axe plus a knife; some carry knives and bows; elite troops carry a seax or
a gladius. Shields are medium (oval, Celtic) or large (square, often captured Roman or copied). Most wear hardened leather;
nobles may have leather and rings, scale or mail, if they wear armour at all. Many charge barefoot and bare-chested in
woollen trousers (or less) for speed, footing and shock.</p>'''
+ _pict('Commoner', [('STR', 60), ('CON', 60), ('SIZ', 60), ('DEX', 50), ('INT', 45), ('POW', 55), ('APP', 45), ('EDU', 45), ('SAN', 55)],
        'Hit Points 12, Damage Bonus 0, Build 0, Magic Points 11, Move 8.',
        'Fighting (Brawl) 50% (25/10), 1D3+DB; Fighting (Large Shield) 35% (17/7), 1D4+1+DB; Fighting (Long Spear) 50% (25/10), '
        '1D10+1+DB; Fighting (Short Sword: Seax or Gladius) 50% (25/10), 1D6+DB; Dodge 45% (22/9).',
        'Soft leather (1D3), Light Helmet (+1).',
        'Charm 20%, Climb 35%, Insight 35%, Intimidate 40%, Language (Other): Latin 35%, Language (Own): Pictish 45%, Listen 40%, '
        'Own Kingdom: Britannia 25%, Oratory 25%, Persuade 40%, Ride 35%, Spot Hidden 45%, Stealth 30%, Throw 30%, Track 30%.')
+ _pict('Raider', [('STR', 65), ('CON', 60), ('SIZ', 65), ('DEX', 50), ('INT', 80), ('POW', 70), ('APP', 30), ('EDU', 95), ('SAN', 70)],
        'Hit Points 12, Damage Bonus +1D4, Build 1, Magic Points 14, Move 8. (INT 80 and EDU 95 as printed, the same as the Noble.)',
        'Fighting (Brawl) 65% (32/13), 1D3+DB; Fighting (Spear) 40% (20/8) or Fighting (Axe) 45% (22/9); Fighting (Short Sword: '
        'Seax or Gladius) 40% (20/8), 1D6+DB; Fighting (Bow) 35% (17/7), 1D8; Dodge 40% (20/8).',
        'Hard Leather (1D4) or nude (+1 bonus die to Intimidate).',
        'Appraise 20%, Climb 45%, Empire 10%, First Aid 35%, Intimidate 45%, Language (Other): Latin 35%, Language (Own): '
        'Pictish 95%, Listen 40%, Own Kingdom: Britannia 25%, Spot Hidden 45%, Stealth 40%, Throw 40%, Track 30%.')
+ _pict('Noble', [('STR', 65), ('CON', 60), ('SIZ', 65), ('DEX', 50), ('INT', 80), ('POW', 70), ('APP', 55), ('EDU', 95), ('SAN', 70)],
        'Hit Points 12, Damage Bonus +1D4, Build 1, Magic Points 14, Move 8.',
        'Fighting (Brawl) 50% (25/10), 1D3+DB; Fighting (Large Shield) 35% (17/7), 1D4+1+DB; Fighting (Long Spear) 50% (25/10), '
        '1D10+1+DB; Fighting (Short Sword: Seax or Gladius) 50% (25/10), 1D6+DB; Dodge 45% (22/9).',
        'Chainmail (1D8), Medium Helmet (1D2) and Medium Shield (1D4).',
        'Charm 20%, Climb 35%, Empire 10%, Insight 35%, Intimidate 40%, Language (Other): Latin 35%, Language (Own): Pictish 95%, '
        'Listen 40%, Own Kingdom: Britannia 35%, Oratory 25%, Persuade 40%, Ride 35%, Spot Hidden 45%, Stealth 30%, Throw 30%, '
        'Track 30%.')),
('Government and attitudes', '101–103', '''
<h3>Government</h3>
<p>Clan chieftains rule territories round hilltop strongholds; most people in a domain are kin. Clans may be friends or
rivals, and cattle raids still start wars, but neighbours try to stay on good terms for mutual defence. A strong chieftain
sometimes leads others in a confederation, usually only for one crisis; attempts to make it lasting, or to crown a high king,
usually fail, as proud warriors will not hand over control for long.</p>
<h3>Attitudes towards Rome and Celtic Britons</h3>
<p>To the Picts, Romans are evil invaders hungry for land, lives and blood; they may respect Roman order and strength but
nothing else. There may be quiet, but never true peace until Rome leaves and lost land is regained. Romanised Celts in the
south are thought worse: to share tongue, gods and stories and yet adopt the invader's dress, language and culture is
disgraceful, and those who grow rich on imperial trade are collaborators. Southern Celts who resist are kin, so many
fugitives and rebels vanish north, and bring useful intelligence about Rome; but Mythos sorcerers, dark druids and disguised
alien things have also found sanctuary this way and repaid it with horror.</p>
<p><strong>Roman and Caledonian ties (sidebar):</strong> even enemies keep quiet channels (unofficial diplomacy, prisoner
exchanges, the black market) that neither admits to. In the Shadow War, those fighting the Mythos share information when
they can, whether Roman, Caledonian or Hibernian.</p>
<h3>The Lost Legion (sidebar)</h3>
<p>In or around 108 A.D. Legio IX Hispania (as printed) vanished from Eboracum. Some say it went to the Rhine; legend says
it died in Caledonia. Only a handful on each side know the truth, and they never speak of it.</p>
<p><em>Keeper:</em> in late 109 A.D. the legion raided north to burn the interior villages and crops of the Verturiones,
Venicones and Caledonii. North of the River Tummel it burned Pit Cloich Aire, the Place of the Sentinel Stone. Elpin, a
widow and once a powerful druid who had just seen her children die, offered her body as a vessel, praying to Erecura;
Shub-Niggurath answered and burst through her as the <strong>Keeper of the Moon Lens</strong> (<em>Malleus Monstrorum
Volume II</em>, p. 197). It killed thousands, its dark young sealed every escape, and in one night the whole legion was
dead or devoured. For every five Romans eaten it regurgitated one living victim in a wad of jelly and buried it; a month later,
packs of goat-like mutants emerged from these "seeds". It has happened every new moon for about forty years since, and more
Picts than legionaries have now died. The area round the Sentinel Stone is shunned; nearby villagers bar their doors at
night, above all at the new moon.</p>'''),
('Mythos forces at work', '102–103', '''
<h3>The Dogs of War</h3>
<p>The Venicones warrior <strong>Taran</strong> leads a band that raids south of the wall and returns with coin and captives,
never losing or even wounding a raider. The few captives who escape speak of savagery and cannibalism. Livestock and people
vanish on full-moon nights, and huge wolf tracks are found; the band now lives apart, feared even by their families.
<em>Keeper:</em> Taran, the band and their druid adviser <strong>Bridei</strong> are werewolves; they recruit the best
fighters and kill any who refuse the final rites. Their raids will soon bring Roman reprisals on the Venicones, and Taran
now covets the chieftainship.</p>
<h3>The High King</h3>
<p>Chieftains and warriors scheme to unite the clans under a high king, with shifting alliances, secret pacts, knives and
poison. Each candidate believes the Phantom Queen, Morrigan (in Caledonia, <strong>Muicheartach</strong>), chose them; she
appears to whisper of assassins and traitors and promises a great destiny once they are purged. <em>Keeper:</em> she is one of
Nyarlathotep's masks. Posing as a force for unity, she is the clans' greatest source of division; in some years as many die
in this strife as against Rome, and the Crawling Chaos finds the irony too amusing to stop.</p>
<h3>The Shadow over Caledonia</h3>
<p>For decades the <strong>Cornavii</strong> have withdrawn from the other clans, grown rich on fishing, and worship only
Cliodna, goddess of sea and afterlife. Outsiders find them surly; there are tales of strange gold jewellery and of youths
with wide unblinking eyes, thick lips, greasy hair, mottled skin and a smell of low tide, who are now starting to marry. Deep
ones have a foothold, and it is spreading to the <strong>Caernii</strong>. The worried <strong>Taexali</strong> and
<strong>Carnonacae</strong> have sent envoys south of the wall: a Sicilian slave spoke of similar towns at home, so perhaps
Romans know what to do, and hiring "southern experts" keeps the tribes' own hands clean and avoids breaking alliances.</p>
<h3>The Dragon of the North</h3>
<p>After a great landslide in Decantae land, a creature a dozen feet long, a huge serpent with strong clawed forelegs and a
giant head, haunts the heights. Hunters have not returned, livestock vanish, and land, cattle, coin and status are offered to
any hero who ends it. <em>Keeper:</em> it is a monstrous worm of the earth, freed by the landslide, joyfully bringing food,
treasure and captives to its nest mates: smaller worms with human-like torsos on long snake bodies, cleverer, speaking a
little Brythonic/Pictish (40%), defensive and wishing to avoid a fight. The "dragon" can no longer speak. The ending is up to
the investigators.</p>'''),
('Notable Picts', '103–105', '''
<p>Each has a full stat block in the book (pp. 104–105). Actors in the Bestiary compendium: @UUID[Compendium.coc7-britannia-beyond.bestiary.Actor.Zm9peaiQ3W8kCJGH]{Kertigerna of the Caledonii}, @UUID[Compendium.coc7-britannia-beyond.bestiary.Actor.B6ZTZBiQncOCdCvM]{Eoganan of the Vacomagi}, @UUID[Compendium.coc7-britannia-beyond.bestiary.Actor.77nuz2dkE6meozNe]{Gartnait of the Dumnonii}, @UUID[Compendium.coc7-britannia-beyond.bestiary.Actor.OQ1aIyNvAJfNpozv]{Alpin of the Taexali}.</p>
<ul>
<li><strong>Kertigerna of the Caledonii</strong> (age 26): red-haired daughter and granddaughter of chieftains, schooled in
law, lore and history; learned Latin from a Roman slave. Curious to see Romans, she strayed onto a patrol route; her
bodyguards were killed and she was taken south. She blinded a would-be abuser with her bare hands and was slashed and
stabbed; an officer protected her, and the man got twenty-five lashes and a dishonourable discharge (<em>misso
ignominosa</em>, as printed). Through her, Rome made a treaty: she and 50 cattle returned, and no threat to Caledonii land for 10 years,
in return for no raids or ambushes. Now she advises chieftains and translates in dealings with Rome; respected by both sides,
she always serves the Picts.</li>
<li><strong>Eoganan of the Vacomagi</strong> (age 30; "Vagomagi" in the heading): explorer who has seen the Orkneys and the
Giant's Causeway, raised near Pinnata Castra. He guides Caledonian raiders south and Roman parties north and sells each to
the other, driven only by a passion for new places; he knows ancient forts, lost sites and sídhe stone rings. Governor
Caerellius Priscus, who has plans for Caledonia, wants his maps; Eoganan means to sell what he learns to everyone.</li>
<li><strong>Gartnait of the Dumnonii</strong> (age 32): lost family, clan and people to a Roman night attack in the
south-west and fled north. A raider in many skirmishes, called <em>picta insania</em> ("the painted madman") by the
garrisons, with a bounty no one has collected. Hearing that many of his tribe's slaves are in Londinium, he plans an
unprecedented raid and seeks allies who can get him in or his kin out.</li>
<li><strong>Alpin of the Taexali</strong> (age 40): Highland merchant who bought an old Roman slave, Aliburnus, to learn
Latin, and runs a secret overland trade with raiders and with Roman merchants at Habitancum. The route is growing dangerous
and his partners hard to hide. He plans coastal shipping to Londinium and wants people to show his tribe, who think Roman
goods are plunder, that peaceful trade pays.</li>
</ul>'''),
]))
