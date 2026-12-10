# Britannia and Beyond pp. 30-38: Chapter 5, The People of Britannia. Tribe blocks read from renders r-38..r-40.
def _tribes(rows):
    h = '<table><thead><tr><th>Tribe (meaning)</th><th>Modern region</th><th>Major settlements</th><th>Notable figures</th><th>Relationship to Rome</th></tr></thead><tbody>'
    return h + ''.join(f'<tr><td><strong>{a}</strong> ({b})</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in rows) + '</tbody></table>'

_south = [
 ('Atrebates', 'Owners of the Soil', 'Hampshire, West Sussex, Berkshire', 'Calleva, Noviomagus Reginorum', 'Kings Commius, Cogidubnus, Verica', 'Client kingdom from 43 B.C.; occupied since 75 A.D.'),
 ('Belgae (printed "Belgea")', 'The People Who Swell With Fury', 'Hampshire, Somerset, Avon', 'Venta Belgarum, Clausentum, Aquae Sulis', 'King Galba', 'Occupied since 80 A.D.'),
 ('Cantii (Cantiaci)', 'The Host of Singers', 'Kent, East Sussex', 'Durovernum Cantiacorum', 'Kings Dubnovellanus, Eppillus, Cunobelinus', 'Client kingdom from 43 A.D.; occupied since 69 A.D.'),
 ('Dumnonii', 'Deep Valley Dwellers', 'Cornwall, Devon, West Somerset', 'Isca Dumnoniorum', 'Chieftain Vatucolcos', 'Occupied since 43 A.D.'),
 ('Durotriges', 'Dwellers of the Hill Top', 'Dorset, South Wiltshire, South Somerset, Devon', 'Durnovaria', 'Chieftain Anerotolcus', 'Occupied since 60 A.D.'),
 ('Regni (Regnenses)', 'The Proud Ones', 'Sussex, Hampshire', 'Noviomagus Reginorum', 'King Cogidubnus', 'Client kingdom from 43 A.D.; occupied since 75 A.D.'),
 ('Trinovantes', 'The Lively Newcomers', 'Essex, South Suffolk', 'Camulodunum', 'King Cunobelinus', 'Occupied since 43 A.D.')]
_valentia = [
 ('Cornovii', 'People of the Horn', 'Shropshire, plus Staffordshire, Herefordshire, Cheshire, Clwyd, eastern Powys', 'Viroconium', 'King Volisios', 'Occupied since 44 A.D.'),
 ('Demetae', 'The Children of Dagda', 'Pembrokeshire, Carmarthenshire', 'Moridunum', 'King Vortiporius', 'Occupied since 60 A.D.'),
 ('Ordovices', 'Those of the Hammer', 'Gwynedd, Powys', 'Hilltop fortress of Dinorwig', 'Chieftain Catamagus', 'Occupied since 77 A.D.'),
 ('Silures', 'Kindred of the Grain', 'South Wales from Swansea to Newport and Blaenau Gwent, and southern Powys', 'Hilltop fortress of Llanmelin', 'King Caratacus', 'Occupied since 75 A.D.')]
_north = [
 ('Brigantes', 'The High Ones', 'Yorkshire, Lancashire, Northumberland, Durham', 'Isurium Brigantum', 'Queen Cartimandua', 'Client kingdom from 43 A.D.; occupied since 69 A.D.'),
 ('Catuvellauni (printed "Catuvallauni")', 'The Chiefs of War', 'Mainly Bedfordshire, Buckinghamshire, Hertfordshire; parts of Berkshire, Cambridgeshire, Essex, Greater London, Oxfordshire', 'Camulodunum', 'King Volisios', 'Occupied since 50 A.D.'),
 ('Cotitani (Corieltauvi)', 'The Howling Army', 'Leicestershire, Nottinghamshire, Lincolnshire, lower South Yorkshire', 'Ratae Cortianorum', 'King Volisios', 'Client kingdom since 43 A.D.'),
 ('Dobunni', 'The Victorious Ones', 'West Oxfordshire, Gloucestershire, Monmouthshire, North Somerset, Bristol, South Herefordshire, Warwickshire, Wiltshire, Worcester, Breconshire', 'Corinium', 'Kings Antedios and Boduacos', 'Client kingdom since 43 A.D.'),
 ('Iceni', 'The Oxen Tribe', 'Norfolk, Suffolk, the Lincolnshire and Cambridgeshire Fens', 'Venta Icenorum', 'Kings Antedios and Prasutagus, Queen Boudicca', 'Client kingdom from 43 A.D.; occupied since 62 A.D.'),
 ('Parisi', 'The Commanders', 'East Yorkshire', 'Eboracum', 'Chieftain Drachus', 'Occupied since 55 A.D.')]
_frontier = [
 ('Damnonii', 'Those Who Deepen the Earth', 'Strathclyde', 'Camelon', 'Chieftain Altrocus', 'Occupied since 122 A.D.'),
 ('Novantae', 'The Vigorous Leaders', 'Galloway and Carrick, south-west Scotland', 'Locopibium (military camp)', 'Chieftains Dedullos, Cartovico, Terviscus', 'Occupied since 74 A.D.'),
 ('Selgovae', 'The Hunters', 'Dumfries and Galloway, southern Scotland', 'Trimontium', 'Chieftain Vortordi', 'Occupied since 125 A.D.'),
 ('Votadini (printed "Votodini"; also Otadini)', 'People of the Broad Place', 'South-east Scotland, north-east England', 'Hill fort of Dunpelder', 'King Martorunus', 'Client kingdom since 140 A.D.')]

_names = {
 'A': 'Aboacus, Adatuucus, Adixoui, Aesu, Aedic, Age, Alatucca, Alauna, Albiso, Amb, Amminus, Andangiv, Andecarus, Andoc, Ario, Atavacus, Atined, Atto, Aucissa, Aun, Austus',
 'B': 'Banna, Bel, Belcasti, Belicianus, Bellator, Bellicus, Biccus, Birginus, Bitius, Bitucus, Blatero, Bodeni, Bodicacia, Boduoc, Bori, Boud, Brituenda, Briginus, Brigio, Bruceti, Bucaddus, Burcterda, Butu',
 'C': 'Calgacus, Callisuni, Camb, Camulogeni, Cara, Caranti, Caratacus, Carnucus, Cassouna, Catus, Cennosus, Cingetorix, Codon, Cogidumnus, Comitinus, Commios, Cor, Cost, Cunittus, Cunobelinus, Cunovendus',
 'D': 'Dagobiti, Dagvalda, Deiana, Deieda, Demoeiorix, Diatoua, Divixtus, Docca, Docigenius, Docimedis, Dubnovellaunos, Dubnus, Dumnocoveros, Dumnovellaunos, Duro',
 'E': 'Eburacio, Eburus, Ecen, Eisia, Eisu, Enemnogenus, Enestinus, Enica, Epaticcus, Epillicus, Epillus, Esico, Esup, Excingus, Exsibuus, Exuperatus',
 'F': 'Fracus, Frid, Frymiacus', 'G': 'Gamigoni, Gauorignus, Gavo, Glav, Gleva, Gnal, Gotto', 'H': 'Hathus, Held, Hisauus, Horix',
 'I': 'Iamcilla, Iatiso, Icostagus, Illomarus, Illica, Inam, Isarninus, Isxarnicus, Iulla, Iullavius, Iuti, Iviacus',
 'K': 'Kandianus, Kandus, Kuna, Kunaris',
 'L': 'Lanuccus, Lestinus, Linditus, Linu, Litegenus, Litullus, Locinna, Lossio, Loubus, Lousico, Lovernisca, Lucanus, Luccus, Luci, Lucianus, Lucillus, Lucius, Lucon, Luc, Lugotorix, Lugracus',
 'M': 'Maccis, Magl, Maglorius, Magunna, Malledo, Mallianus, Mandubracius, Manduorix, Map, Mato, Matugenus, Maviloduus, Med, Metti, Miccio, Miconis, Minoveni, Minura, Moguntius, Morirex, Moxius',
 'N': 'Narina, Nectovelius, Nemmonius, Netacius, Neuuassius, Nini, Noutani', 'O': 'Oconea, Oilocus, Olondus, Orbiotalus, Ovincus',
 'P': 'Paltucca, Pertacus, Petiacus, Pisso, Prasto, Prasutagus', 'Q': 'Qunavo, Quorro',
 'R': 'Regalis, Rentius, Ria, Racus, Rianorix, Riomandus, Riovassus, Ritici, Rosula, Rues, Ruul',
 'S': 'Santunus, Satavacus, Scoruilos, Scotius, Searagillus, Searigis, Sedebelia, Sego, Sen, Senaculus, Seneca, Senecio, Senedo, Senicianus, Senna, Senorix, Senovarus, Senoviri, Sentica, Serano, Solidu, Solinus, Suagrius, Sualinos, Suasso, Suetius, Sulinus, Suoicenus, Surenus, Syragrius',
 'T': 'Tam, Tamesubugus, Tancorix, Tasulus, Taximagulus, Tincommius, Titumus, Tocitamus, Togodumnos, Tota, Trenico, Trenus, Trinnus, Troua, Troucisso',
 'U': 'Uccu, Uricalus, Urilucolus, Experus',
 'V': 'Valaunecus, Vallaunius, Vannus, Varasuis, Varcillus, Vassedo, Vassinus, Vassu, Vastini, Vatiaucus, Vatta, Vatto, Veda, Vedauonis, Velbutena, Veldicca, Vellocatus, Veloriga, Verica, Vetinus, Vinda, Vindacianus, Vindiorix, Vinoma, Vipsassuus, Virucius, Vodenos, Volisios, Vorvena, Vrca, Vrocata'}

J.append(('The People of Britannia', 'kwKjN0a8uJ5M6T3V', [
('Population and status', '30–31', '''
<p><em>The chapter's story: in Glevum, Rufus picks out Atrebates, Dobunni and Silures in the crowd: Britannia's tribes
are not one colour but a mosaic.</em></p>
<p>The population grows from about 2.25 million at the start of the century to nearly three million by its end. Forests
give way to farms, roads and towns, and more people move to the towns; Londinium alone has over 30,000 (it will double
twice before Rome leaves).</p>
<p>Up to a quarter of a million Romans live among the Britons: about half with the legions and auxilia (soldiers, veterans
and families), half in government and trade (officials, clerks, merchants, skilled workers and families). Another
hundred thousand or more are slaves, Celtic or from across the empire. Romano-Celts in the cities adopt Roman dress,
customs and names; client kingdoms live much as before, shaped by Rome; most Britons, the conquered Iron Age tribes,
live watched and unfree. Beyond the frontier, free tribes, Caledonians and Hibernians raid and make war.</p>
<p><em>Sidebar, Imperial attitudes:</em> physically Romans and Celts are the same; culturally, to be Roman is to be
civilised, and everything else is barbarian and inferior.</p>
<h3>The occupiers and the occupied</h3>
<p>The period is called peaceful, but it is not calm: open war is mostly on the northern frontier and in rare southern
risings, while tension runs everywhere. More tribes submit, Romanise and intermarry, yet hostility does not fade.</p>
<h3>Status and role</h3>
<p>About 5% are rich (nearly all Romans) and under 1% truly wealthy (all Roman); a third are poor by Roman standards;
the rest are middle class (see the <em>7th Edition Guide to Cthulhu Invictus</em>, pp. 15–17). Natives, Celtic or
Romano-Celtic, meet many subtle barriers to advancement; only Romans and the richest Romano-Celtic citizens reach the
top. <em>Sidebar:</em> Tacitus describes how Agricola won the Britons over with temples, baths, Latin and the toga, a
"civilisation" that was really part of their enslavement.</p>'''),
('Character creation options', '32–33', '''
<p>Options for Roman, Romano-Celtic and Celtic investigators. Druid investigators are in <em>Religion &amp; the
Druids</em> (Chapter 7).</p>
<h3>Roman characters</h3>
<ul>
<li><strong>Birthplace and language:</strong> anywhere in the empire. May learn Brythonic (Celtic) as Language (Other).</li>
<li><strong>Common occupations:</strong> Apothecary, Archer, Artisan/Craftsman, Astrologer, Auxiliary, Bard, Bathhouse
Attendant, Bodyguard/Lictor, Caravanner, Cavalry, Centurion/Legionary, Charioteer (Military), Courier, Criminal Collegium
Member, Engineer/Builder, Entertainer, Farmer, Finder, Gaesatae, Horse Breeder/Trainer, Hunter, Laborer, Merchant, Miner,
Overseer, Physician, Slave, Slaver, Slinger, Soothsayer, Teacher, Thief, Vigilis.</li>
<li><strong>Uncommon occupations:</strong> Advocate/Jurisconsult, Augur, Banker, Courtesan, Gladiator, Magus/Saga,
Newsreader, Patrician, Philosopher, Prefect, Priest/Priestess, Publican, Sailor, Scholar, Senator, Surgeon, Writer.</li>
<li><strong>Optional skill bonuses:</strong> +10% to Empire and +10% to Natural World. An occupation in close contact
with a barbarian kingdom starts with 5% in Other Kingdom (Caledonia or Hibernia).</li>
<li><strong>Attitudes:</strong> Romans think themselves superior in every way. "Briton" (Brython) is their own scornful
word for anyone from the islands. They tolerate Romanised Celts, and accept Romano-Celtic citizens in society and the
army, but the elite see non-Romanised natives as tools or slaves. Free and resisting tribes are <em>brittunculi</em>
("dirty little Britons"), little better than animals; Celtic slaves are lower still.</li>
</ul>
<h3>Romano-Celtic characters</h3>
<ul>
<li><strong>Birthplace and language:</strong> anywhere in Britannia. Usually Brythonic as Language (Own) and Latin as
Language (Other).</li>
<li><strong>Common occupations:</strong> Apothecary, Archer, Artisan/Craftsman, Astrologer, Barbarian, Bard,
Bodyguard/Lictor, Courier, Engineer/Builder, Entertainer, Farmer, Finder, Horse Breeder/Trainer, Hunter, Laborer,
Merchant, Miner, Overseer, Physician, Slave, Slaver, Slinger, Soothsayer, Teacher, Thief, Vigilis.</li>
<li><strong>Uncommon occupations:</strong> Augur, Banker, Courtesan, Gladiator, Magus/Saga, Newsreader, Philosopher,
Scholar, Writer.</li>
<li><strong>Optional skill bonuses:</strong> +10% to one social skill of choice and +10% to Empire.</li>
<li><strong>Attitudes:</strong> caught between two worlds; most want to become more Roman, or citizens, and admire Rome
for its security and opportunity. A few opportunists milk both sides through charm, duplicity and manipulation.</li>
</ul>
<h3>Celtic characters</h3>
<ul>
<li><strong>Birthplace and language:</strong> anywhere in Britannia. Brythonic as Language (Own); may have Latin as
Language (Other), especially in an occupied civitas or region.</li>
<li><strong>Common occupations:</strong> Apothecary, Artisan/Craftsman, Astrologer, Bard, Caravanner, Courier,
Engineer/Builder, Entertainer, Farmer, Finder, Horse Breeder/Trainer, Hunter, Laborer, Miner, Physician, Slave, Slaver,
Soothsayer, Thief.</li>
<li><strong>Uncommon occupations:</strong> Augur, Courtesan, Magus/Saga, Merchant, Philosopher, Priest/Priestess,
Sailor.</li>
<li><strong>Optional skill bonuses:</strong> +10% to Natural World, +10% to Animal Handling, and +10% to either Ride
or Pilot Boat.</li>
<li><strong>Attitudes:</strong> occupied tribes accept Roman rule in silence as second- or third-class subjects;
subversion is rare and seldom lasts. Some prefer Rome's "security in a cage" to the endless tribal wars before it.</li>
</ul>
<p><em>Sidebar, The unoccupied:</em> free peoples of the north, Caledonia and Hibernia hate Romans (above all the army),
resent Romano-Celtic "traitors" and despise the conquered tribes as weak. There are exceptions: some take bribes, trade,
or work with Rome toward shared goals.</p>'''),
('Celtic tribes and names', '34–35', '''
<p>Before Rome, Britain was split into more than twenty warring kingdoms and domains; raiding was a way of life. Tacitus
notes that the tribes rarely act together, and so are conquered one by one. Brythonic, the shared language of trade,
diplomacy and culture, united them; with an oral tradition, little pre-Roman history survives except what Rome wrote.</p>
<p>Rome Latinised the tribes' names and lost the originals, often naming them for a trait: the Cornovii ("People of the
Horn") for horned Cernunnos; the Parisi for an oddly shaped cauldron; the painted Picti. Most Roman knowledge of the
tribes comes from Ptolemy (100–170 A.D.), who sailed round the islands in 149–150 A.D. and mapped the tribal lands. The
chapter follows his map.</p>
<h3>Celtic names</h3>
<p>Celts usually have a single name. No names start with J, W, X, Y or Z, and most below are masculine; make a feminine
form by adding a vowel ending such as "a" or "ae".</p>
<dl>''' + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in _names.items()) + '</dl>'),
('Tribes of the South', '35–36', '''
<p>Four tribes held the south-west: Atrebates, Belgae, Dumnonii and Durotriges. The Durotriges ("hillfort dwellers") were
the most populous and troublesome: Vespasian had to take twenty hillforts and two fortified towns in Dorset. The Dumnonii
were as many, but a loose alliance; the Belgae were small; the Atrebates were a client before 43 A.D. These farmers,
fishers and traders had long traded with the continent and Romanised quickly, except the Dumnonii, who kept their
traditions, so the army stays stronger in the far south-west. Today the south is quiet.</p>
<p>The south-east (Cantiaci, Catuvellauni, Iceni, Regni, Trinovantes) is rich, powerful through influence and trade rather
than warriors. Rebuilt on trade after Boudicca's revolt, it is the most Romanised region; many have taken Roman names and
gods. Londinium, at the Thames ford (later bridge) and road hub, is the largest and richest city.</p>''' + _tribes(_south)
 + '<p><em>The book prints Atrebates as a client from 43 B.C.; Chapter 3 gives 55 B.C.–75 A.D.</em></p>'),
('Tribes of Valentia', '36–37', '''
<p>Once fiercely resistant (the Ordovices and Silures above all), Valentia is now mostly pacified, and ironically among
the emperor's most loyal regions. The Ordovices and Silures are stronger than the Demetae. Wealth comes from farming and
above all mining (tin, lead, silver); the people of the Llŷn Peninsula fish. The Demetae hold the south-west coast, the
Silures the whole south coast along the Bristol Channel and Severn estuary, and the Ordovices much of the centre.</p>'''
 + _tribes(_valentia) + '''
<p><em>Sidebar, The last stand of the druids:</em> Roman persecution drove Valentia's many druids to the north-west,
above all Mona (Ynys Môn, Anglesey). Not a tribe, they were judges, record-keepers and priests with great influence. The
Ordovices fought to protect them and suffered under Gaius Suetonius Paulinus (58–61 A.D.) and later governors; Tacitus
calls Mona a haven for refugees. Later campaigns wiped the druids out, as Rome tried to kill them all.</p>'''),
('Northern Tribes', '37–38', '''
<p>The Brigantes, Carvetii and Parisi control the north. The Brigantes, an alliance like the others but the most
populous (Tacitus calls them the largest tribe in Britain), hold land on both sides of Hadrian's Wall, down to the Peak
District and from the Solway to the Tyne; they excel as farmers, fishers, merchants, miners and hunters. The smaller
Parisi, mostly farmers, bear Roman rule more quietly, helped by the legion and auxilia at Eboracum.</p>
<p>The Catuvellauni and Iceni allied with Rome early; the Catuvellauni are counted the most loyal tribe. The Iceni's
story changed with Prasutagus' death in 60 A.D. and Boudicca's revolt (see <em>A History of Britannia</em>).</p>'''
 + _tribes(_north) + '<p><em>As printed, King Volisios is listed for the Cornovii, Catuvellauni and Cotitani alike.</em></p>'),
('The Frontier tribes', '38', '''
<p>Four "tribes between the walls" hold the land between the Antonine Wall and Hadrian's Wall. The Votadini are by far the
strongest: aggressive hunters whose force keeps them dominant. The more peaceful Damnonii, renowned traders and craftsmen
and useful to everyone, could rival them but avoid it. The smaller Novantae and Selgovae are rural hunters, fishers and
farmers, loosely organised and slow to respond to threats; Hibernian raiders across the Irish Sea harried them until
Rome ended the threat, so they are less hostile to their occupiers. (See <em>Life in Roman Britannia</em> for the
Votadini client kingdom.)</p>''' + _tribes(_frontier)),
]))
