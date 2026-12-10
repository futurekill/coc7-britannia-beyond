# Britannia and Beyond pp. 50-56: Chapter 7, Religion & the Druids. Tome stats and temple counts read from r-58.
_gods = [
 ('Aengus', 'Love and youth', 'Aonghus, Angus, Mac Óg, Maponos, The Fair', 'Patron of the Sídhe'),
 ('Belenus', 'Sun; daytime and summer', 'Bel, Beli Mawr, Fair Shining One, Sun God', ''),
 ('Brigit', 'Healing, poetry, smithing; dawn and spring', 'Brighid, Brigid, Bríd, The Three, The Triple-Faced Goddess', 'Three benevolent Sídhe sisters, all of the same name'),
 ('Cailleach', 'Winter and night; storm, darkness, creativity', 'Caillagh, Beira, Bhéara, Bheur, Queen of Winter, Winter Mother, The Dark Hag, The Veiled One', ''),
 ('Camulos', 'War; blood, sunset, autumn', 'Camulus, Camu, The War God', ''),
 ('Ceridwen', 'Reincarnation, transformation, inspiration; change, stories, wisdom', 'Crooked One, The Crooked Woman, The Keeper of the Cauldron', 'Shapeshifting avatar of Shub-Niggurath'),
 ('Cernunnos', 'Beasts, nature, forests; animals, fertility, wealth', 'The Green Man, The Horned One, Peaked One, Lord of the Wild, The Ram-Horned Serpent', 'Avatar of Nyarlathotep, called "The Corrupter" by the Sídhe'),
 ('Dagda', 'Strength, fertility, farming, weather; leader of the Tuatha Dé Danann', 'Daghdha, Dag Dia, The Dagda, Ollathir, The Good God', ''),
 ('Dana', 'Wisdom, regeneration, death; mother of the Tuatha Dé Danann', 'Ana, Anu, Danu, Anann', 'Father and/or leader of the Sídhe (as printed)'),
 ('Lugh', 'Light and the arts; storm, thunder, ravens', 'Lug, Lugus, Lugos, Lord of Light, Lámhfhada ("The Long Arm"), Samildánach ("Skilled in All Arts")', ''),
 ('Manannán', 'Sea and death; oceans, open water, dreams', 'Manann, Mannin, Manandán, Manawydan fab Llyr, Manannan Mac Y Leir, Oirbsiu, Oirbsen', 'Spectral avatar of Cthulhu'),
 ('Morrigan', 'War, fate, nightmare; dream, prophecy, carrion crows', 'Mórrígan, Morríghan, Morrígu, The Morrigan, Queen of Phantoms, the three Morrígna (Badb, Macha, Nemain)', 'Patron of the Sídhe, especially bean-sídhe and baobhan sith (banshees and vampires)'),
 ('Nuada', 'Hunting and fishing; healing and the sea', 'Nuada Airgetlám, Nuadu, Nudd, Nudons, Nodens, Nechtan', 'Avatar of the Elder God Nodens'),
 ('Ogma', 'Knowledge and language; song, speech, wealth', 'Ogmius, The Old Man, The Golden One', ''),
 ('Rhiannon', 'Horses, journeys, the moon; quests, riddles, desire', 'Rigantona, Epona, The Rider, The Enchantress, The Great Queen', ''),
 ('Scáthach', 'War and shadow; martial arts, arms and armour', 'Sgàthach an Eilean, Sgitheanach, Sgathaich, The Shadow, Warrior Maid', 'Immortal Sídhe warrior and trainer'),
 ('Taranis', 'Sky, thunder, fire; death and sacrifice', 'Taran, The Thunder God', ''),
 ('Toutatis', 'The people; protection in battle', 'Teutates, Tot', '')]

J.append(('Religion & the Druids', 'MviKBYaJbFyxdrhp', [
('Religion in Britannia', '50–51', '''
<p><em>The chapter's story: in a bathhouse, an old tattooed native woman, a druid, tells Dexia that the wizard Vilbus
Vatlius is far north between the walls, east of the Votadini, and that the sister of the one Dexia saw die "in the library
by the sea" grows strong. She gives silver knotwork charms for Dexia, Zosimos and the hound, but none for the
centurion.</em></p>
<p>Few decisions in Britannia are made without asking the will of the gods or the ancestors; Romans and Celts alike live in
a web of rituals, omens, wards and superstitions. Some who know too much hope ritual will hold back the Mythos; others
know better.</p>
<p>Religion is mostly the empire's (see the <em>7th Edition Guide to Cthulhu Invictus</em>, pp. 58–59), plus Druidism and
Celtic paganism, both in decline through Roman persecution and Celtic assimilation. Towns have temples of the Imperial
Cult, Mithras, Isis and Osiris and the Olympians; Judaism, Christianity and other "fringe" faiths meet in halls and homes.
Only beyond Rome's reach, in Caledonia and Hibernia, do Celts openly worship their own gods or follow the druids.</p>
<p>Most people follow several faiths at once; a Celtic noble may join the Imperial Cult to impress Rome while keeping the old
rites. People worship the gods of their trade and place: a Gangani fisherman on the Llŷn Peninsula a sea god, an Iceni
farmer a sun god and a healing goddess, a Roman spy in Caledonia a goddess of shadow. Roman and Celtic gods are freely
paired, such as Belenus with Apollo.</p>
<p><strong>Celtic paganism</strong> is polytheistic nature worship: seasons and the land, gods with animal or natural
aspects (stag horns, a home in the sea or a grove). In Cthulhu Invictus, cultists confuse several Celtic gods with avatars
of Elder or Outer Gods or with very powerful Sídhe.</p>
<p><em>Sidebar, Mythology:</em> British, Scottish, Irish and Welsh traditions share one Celtic root; the same god may have
many names and stories from region to region.</p>'''),
('Gods of the Celtic pantheon', '52–53', '<table><thead><tr><th>Deity</th><th>Associations</th><th>Variants</th><th>Mythos connection</th></tr></thead><tbody>'
 + ''.join(f'<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d or "—"}</td></tr>' for a, b, c, d in _gods) + '''</tbody></table>
<h3>Worship of the pantheon</h3>
<p>Tribes are selective. Only a few gods are worshipped everywhere (most often Cernunnos, Dana, Dagda, Rhiannon and
Taranis); the rest of the pantheon of heroes, ancestors, demigods and gods varies. Warlike tribes favour Camulos or
Taranis, coastal tribes Nuada or Manannán, the rich elite Ogma or Cernunnos. Local cults worship gods bound to a place:
Sul or Sulis in the hot springs of Aquae Sulis, the war god Lenus in the forest round Venta Silurum. The lowest spirits
and heroes are found at a single grove or peak.</p>'''),
('The druids', '53–54', '''
<p>The least understood people in Britain, and they mean it to be so. Greek and Roman accounts contradict each other:
British or continental, savage pre-Celtic cult or learned elite, butchers or protectors of life. Late Antonine Romans see
a hostile priest caste of blood magic and human sacrifice working with rebels, and carry out the policy of killing every
druid without looking further. <em>(The chapter's quotations from "Spurius Niger" and a "druidic mantra" are
fictional.)</em></p>
<h3>The truth about druids</h3>
<p>The druids were the stabilising force that let the warlike Celts thrive: a third class below the nobles and far above
commoners, drawn from every tribe and gender, and belonging to no tribe, so they could travel anywhere in safety. Their
roles:</p>
<ul>
<li><strong>Adviser</strong> to nobles on any great undertaking, for the good of all tribes; their word on the gods' will
was hard to ignore.</li>
<li><strong>Lawyer and mediator</strong> in Celtic law and disputes.</li>
<li><strong>Counsellor</strong> on daily life: planting, building, marriage, trade.</li>
<li><strong>Historian:</strong> memorised oral history and witnessed great events.</li>
<li><strong>Teacher</strong> of the nobles' written language and of many skills ("a sort of travelling internet").</li>
<li><strong>Healer:</strong> herbalist, surgeon, midwife, bone-setter, tooth-puller.</li>
<li><strong>Clergy:</strong> the link to the gods and the Otherworld; rituals, festivals, blessings, sacred sites, and the
balance with unseen realities.</li>
</ul>
<p>Druids were chosen as children for intelligence, memory or wisdom and trained apart for twenty or thirty years.</p>
<p><strong>Bards</strong> are a sub-class of the order: teachers, counsellors and historians who neither heal nor perform
rites. As poets and musicians they shape opinion: they sing of heroes and mock villains, and reputation is worth as much as
life to a Celt. Harming a bard is a great taboo.</p>
<p><strong>The Druidic faith</strong> teaches balance: within families, tribes and between tribes; between the physical
world, the spirit world and the Otherworld between them; and between people and nature, which must be respected and
harmed as little as possible.</p>
<p><em>Keeper's note:</em> Chapter 5 says druid character options are in this chapter, but the book prints none.</p>'''),
('Druids versus the Mythos', '54–55', f'''
<p>The druids always fought the Mythos as a corruption of the balance, destroying many threats over centuries at great
cost. Mythos knowledge was a curse, but their only weapon. Great Old Ones could only be imprisoned, never killed; Outer
Gods were kept away by constantly maintained bargains, many needing human sacrifice (usually condemned criminals or war
captives) for the good of all. Wards were bound to physical markers: stone circles, great mounds at places of power,
carvings, embroidery or painted knotwork. Neglected, they fade or break. The war was never won; ground was slowly lost,
then Rome shattered the defences, and the Mythos is now quickly regaining its power in Britannia.</p>
<h3>The Tyraullte druids</h3>
<p>Some druids were corrupted (<em>Tyraullte</em>, "corrupted, polluted") by pride, greed, hate, revenge or despair at
Roman rule, and secretly served the things they had fought: wearing down wards and bargains and loosening the Great Old
Ones' bonds. True druids killed them when found; both sides kept the struggle secret to protect the order's standing.</p>
<h3>The conflict with Rome</h3>
<p>Most druids urged resistance, fearing outsiders would neglect or break the prisons and bargains. The Tyraullte pushed
hardest for violence and atrocities, knowing Rome's brutal answer would destroy the order. Hunted, the order retreated to
Valentia, where its worst prisoners were held.</p>
<p><strong>The collapse.</strong> Around 57 A.D. Governor Suetonius Paulinus launched a war of extermination, driving the
druids west to their island stronghold of Mona. Most Tyraullte slipped away first to keep serving their masters in the new
province; the true druids stayed and died, children in training included, burned on great pyres. The druids' power in
Britain was broken.</p>
<h3>The druids today</h3>
<p>The order is gone. Survivors hide from Rome, the emboldened Tyraullte and the freed Mythos. Most are very old (the purge
was over 80 years ago in 145 A.D.), but some trained successors in secret; young druids are rare, bards only a little
less so. They have no plans to revive the order or the bardic council; they help where they can and avoid notice. A druid
seldom reveals themself, even to save humanity: a secret told cannot be untold.</p>
<h3>Repercussions</h3>
<p>Hardly any governor suspects that the druids and their sacred landscape protected Britain from the Mythos. Rome keeps
killing druids and destroying stones, shrines and sigils until 410 A.D., so between 43 and 410 A.D. many Mythos entities,
servitor races and even Great Old Ones wake or return.</p>'''),
('Mythos tome: The Eternal Sacrifice', '56', '''
<p>After the druids' defeat at Ynys Môn, several occult treatises, above all Oscarios Tabularius' <em>De Aeterno
Sacrificio</em> (178 A.D.), discussed the druids' "ultimate sacrifice". All rely on the account of the inquisitor Placus
Florius, who tortured druids for the governor and delivered a full, if fantastical, report: a contract binding each druid,
in life and after death, to protect the living and the land from "strange others" (Tabularius suggests the Old Ones).
Tabularius argued the sacrifice is eternal: dead druids' spirits pass into an oak or a standing stone, where living
druids can draw on their power.</p>
<ul>
<li><strong>Sanity loss:</strong> 1D8</li>
<li><strong>Cthulhu Mythos:</strong> +2/+6 percentiles</li>
<li><strong>Mythos rating:</strong> 24</li>
<li><strong>Study:</strong> 36 weeks</li>
<li><strong>Suggested spells:</strong> any the Keeper wants, mostly Folk Magic, Environmental and Enchantment spells (see
<em>The Grand Grimoire of Cthulhu Mythos Magic</em>, pp. 23–24).</li>
</ul>'''),
("Britannia's temples", '56', '''
<p>Most active temples stand in the cities, civitates and coloniae; rich landowners and merchants build smaller ones near
their villas. Celtic temples are few and modest, partly because Rome built over them. Temples proclaim Rome's power (the
great Imperial Cult temples tell the Celts that Rome's gods stand above all) and are social centres for festivals.</p>
<p>A temple centres on its <em>cella</em>, with altar and divine image (candles and incense for rites, food and wine for
feasts); side rooms hold statues, equipment or private altars, and priests and acolytes live in small rooms or behind.
Only priests enter the cella; worshippers pass through to leave coins, pottery, figurines or votives and whisper a prayer.
Festivals and ceremonies happen on the portico or the square in front. Londinium has over a dozen provincial temples,
Camulodunum eight, Eboracum five; a rural temple may serve several towns.</p>
<p>Imperial Cult temples stand where Rome won great victories; small roadside and riverside shrines honour local spirits
and protectors of travellers. Roman temples most often honour Apollo, Cybele, Juno, Jupiter, Mars, Minerva and the Imperial
Cult; Celtic ones Cernunnos, Dagda, Dana, Rhiannon and Taranis. The god most widely worshipped by Romans, Romano-Celts and
Celts alike is the horse goddess Rhiannon, Epona to the Romans.</p>
<p><em>Keeper's note:</em> temples breed intrigue, political, economic or Mythos-driven. Priests are powerful and can be
manipulated, the Imperial Cult above all; priests, acolytes and Celtic shamans are more aware of magic and ritual than
most.</p>'''),
]))
