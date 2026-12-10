# Britannia and Beyond pp. 39-49: Chapter 6, A Tour of the Province. Numbers read from renders r-42..r-51.
def _set(title, groups):
    s = f'<h3>{title}</h3><table><thead><tr><th>Settlement</th><th>Modern equivalent</th></tr></thead><tbody>'
    for g, rows in groups:
        s += f'<tr><th colspan="2">{g}</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows)
    return s + '</tbody></table>'

J.append(('A Tour of the Province of Britannia', 'Zy2N8kpLoIpPX4Sl', [
('About the tour', '39–40', '''
<p>In the Late Antonine era Britannia is one province in two regions, north and south (in the third century it splits
into Britannia Superior and Inferior). The tour divides it into four areas: <strong>the South, Valentia, the North and
the Frontier</strong>. Details vary with the historical record: the Keeper may change any town.</p>
<p><em>The chapter's story: the travellers have crossed the whole province, south, Valentia, north and Trimontium beyond
the frontier, and worn out their boots; Rufus admits there are lands beyond Britannia.</em></p>'''),
('The South: cities', '40–41', _set('Settlements of South Britannia', [
  ('Cities', [('Corinium', 'Cirencester'), ('Londinium', 'London')]),
  ('Towns', [('Aquae Sulis', 'Bath'), ('Calleva', 'Silchester'), ('Camulodunum', 'Colchester'), ('Clausentium', 'Southampton'),
    ('Durnovaria', 'Dorchester'), ('Durovernum Cantiacorum', 'Canterbury'), ('Isca Dumnoniorum', 'Exeter'), ('Lindinis', 'Ilchester'),
    ('Noviomagus Reginorum', 'Chichester'), ('Rutupiae', 'Richborough'), ('Venta Silurum', 'Caerwent, Wales'),
    ('Venta Belgarum', 'Winchester'), ('Veronae', 'High Cross'), ('Verulamium', 'St. Albans')]),
  ('Military installation', [('Portus Dubris', 'Dover')])]) + '''
<p>For nearly four centuries the south is one of the empire's richest regions (Constantius calls Britain the
<em>opulentissima insula</em>, "richest island"). Romanisation succeeded best here, and governors let the south largely
govern itself. By 180 A.D. most southern civitates and towns are run by Celtic kings and chieftains with Roman names and
titles; anti-Roman feeling survives only in the countryside and among the powerless.</p>
<h3>Corinium</h3>
<p>One of Britannia's largest cities (100–180 A.D.), on an Iron Age site settled by Rome around 50 A.D.; a wool-trade
centre that grows from 75 A.D. and is a city by 125. Inside the gated walls: a large forum, massive basilica,
extravagant temples, baths, markets, shops, a theatre and an arena. Outside: a big amphitheatre, rich villas and two
cemeteries. Merchants stream through the gates all day.</p>
<h3>Londinium</h3>
<p>Founded 47 A.D. on the north bank of the Thames at a natural crossing, near Neolithic settlements; a port that never
stops growing. Rebuilt after Boudicca (61 A.D.) and after the Hadrianic fire (c. 128 A.D.) on a Roman grid. Over 50,000
people (Chapter 5 gives over 30,000); the sound of masons' hammers is everywhere. Outside the stone-built centre, almost
everything is wood, and wealth falls off quickly; even poor buildings rise two or three storeys. The poor, in their
thousands, rarely visit the centre.</p>
<ul>
<li><strong>Amphitheatre:</strong> plays and meetings, but famous for gladiators, beast fights and executions; crowds of
over 6,000.</li>
<li><strong>Basilica:</strong> from 70 A.D., since extended; three storeys, over 215,000 sq ft (19,974.15 m²). The
administrative and legal heart of city and province: offices, assemblies, archives, law courts, shrines and the
treasury; the whole procurator's staff and most of the governor's. Bureaucracy at its most tangled.</li>
<li><strong>Forum:</strong> a walled two-storey square attached to the basilica, covered halls on three sides; deals,
market stalls, newsreaders calling the empire's news, provincial declarations, gossip and intrigue.</li>
<li><strong>Governor's palace:</strong> by the Thames, three storeys of fine stonework. Governor Gnaeus Papirius Aelianus
Aemilius Tuscillus (in office in 145 A.D.) added mosaics and a full theatre; pools, baths, gardens, shrines, said to be
riddled with secret doors and passages. Stables, barracks for his retinue, guesthouses and stores in the outer walls.</li>
<li><strong>Fort:</strong> in the north-west corner, for the governor's legion or visiting ones; entry needs military
credentials, status or a patron's reference.</li>
<li><strong>City walls:</strong> unfinished (complete mostly on the south and east); over 8 ft (2.4 m) thick, 10–15 ft
(3–4.5 m) high, nearly 2 mi (3.2 km) built.</li>
<li><strong>Mithraeum:</strong> on the Walbrook, paid for by wealthy eastern patrons and still serving them (see the
<em>7th Edition Guide to Cthulhu Invictus</em>, p. 59).</li>
</ul>'''),
('The South: towns and sites', '42–44', '''
<ul>
<li><strong>Aquae Sulis:</strong> baths and temple at the hot springs, begun 60 A.D.; the Great Bath (also the forum) and
temple of Minerva, where Celts worship Sulis. Small but rich: small basilica, amphitheatre, arena, lavish houses, many
statues and shrines. Walls c. 150 A.D., cemeteries outside them.</li>
<li><strong>Calleva (Calleva Atrebatum):</strong> Atrebates stronghold, now as large and rich as a city: high wall, grid,
forum and basilica, baths, temples, arena, amphitheatre, busy mansiones; a trade and travel hub.</li>
<li><strong>Camulodunum:</strong> Catuvellauni capital, colonia from 49 A.D.; burned by Boudicca in 60 A.D. and rebuilt
fully Roman: walls, forum, basilica, many baths, and a great Imperial Cult temple to Claudius.</li>
<li><strong>Clausentum (Clausentium):</strong> founded 70 A.D. on a bend of the Itchen as a military port for Venta
Belgarum, moving sea cargo onto river barges; earthworks and a ditch (stone walls later); mostly Belgae; a large
bathhouse built 170 A.D.</li>
<li><strong>Durnovaria:</strong> grew round a Legio II Augusta garrison fort beside the Durotriges' hill fort (until
70 A.D.); small but an important market: small forum and basilica, a temple of Epona, wooden walls, and an amphitheatre
adapted from a Neolithic henge.</li>
<li><strong>Durovernum Cantiacorum:</strong> Cantiaci seat, inhabited since the Iron Age (1200–600 B.C.); walled grid town
controlling travel and trade through Dubris and Rutupiae; small basilica, larger forum, mansiones, an Imperial Cult
temple to Claudius.</li>
<li><strong>Isca Dumnoniorum:</strong> Dumnonii capital taken by Legio II Augusta in 43 A.D.; fortress outside built
55 A.D.; both later walled in stone. A cattle and farming centre; forum and basilica built from the old fortress, markets,
baths, two mansiones on the Londinium road, a great Imperial Cult temple and a temple of Jupiter.</li>
<li><strong>Lindinis:</strong> timber fort of 60 A.D. where the Fosse Way crosses the River Ivel; its vicus grew to
30 acres (.12 km²) and was replaced by a planned town. By 100 A.D. a small industrial centre (iron, glass, pottery,
mosaicists); earthworks and stone gates by 180 A.D.</li>
<li><strong>Noviomagus Regensium (Reginorum):</strong> Regnenses capital, grew from a 43 A.D. invasion supply base; trade
and industry, small forum, basilica and market, baths, a small amphitheatre, a grand temple of Minerva and Neptune, a
few grand houses inside and villas outside.</li>
<li><strong>Rutupiae:</strong> Claudius' 43 A.D. bridgehead on a Neolithic site; now outshone by Portus Dubris and
Londinium but busy: small forum and basilica, baths, markets, temples including an Imperial Cult one, two large
mansions.</li>
<li><strong>Venonae:</strong> minor settlement founded around 70 A.D. where Fosse Way meets Watling Street; its small timber
fort (2 acres, 8,094 m²) was demolished for Watling Street by 100 A.D. A place to rest horses and trade news.</li>
<li><strong>Venta Belgarum:</strong> founded 90 A.D. on the Belgae capital; small and well defended (wooden walls, bank
and dyke), grid plan, large basilica and forum, temples, markets, a small arena, and unusually many rich houses of
marble, mosaic and tile.</li>
<li><strong>Venta Silurum:</strong> Silures capital from around 70 A.D.; small but with defences over six yards high round
a large temple (now Jupiter's), market, shops and insulae; strategically important and often home to legions.
<em>Sidebar, The mystery of Venta Silurum:</em> in Cthulhu Invictus the town first stood far to the north and east in
Valentia; it was utterly destroyed and rebuilt near the south coast. The original site is lost, rumoured a blasted ruin;
those who know are sworn to silence or dead. What happened there is for the Keeper to decide.</li>
<li><strong>Verulamium (St. Albans):</strong> Catuvellauni settlement, municipium in 50 A.D., razed by Boudicca a decade
later, rebuilt Roman-style between 100 and 180 A.D. (forum, basilica, theatre, wooden walls, baths, shops, a tavern), then
burned again in 155 A.D. and rebuilt once more.</li>
</ul>
<h3>Military installation: Portus Dubris</h3>
<p>On the south-eastern tip; the province's main link to the empire in the early centuries, and home of the <em>Classis
Britannica</em> (the fleet). Small but crowded with travellers and merchants: docks, a substantial basilica, smaller
forum, busy market, mansiones with taverns, few houses, one Imperial Cult temple to Claudius. A place to pass through.</p>
<h3>Sites of interest</h3>
<p>Chosen for adventures against the Mythos; the Keeper may add more.</p>
<ul>
<li><strong>Stonehenge:</strong> from c. 3100 B.C., on a plain two miles from Amesbury (a Roman camp 100–180 A.D.);
standing stones over 12 ft (3.7 m) high and 7 ft (2.1 m) wide with lintels. Once one of prehistoric Britain's most
potent ritual sites, used by Rome as a shrine; its true power is undiscovered and untapped.</li>
<li><strong>Glastonbury Tor:</strong> an Iron Age hillfort on a great hill above the fens, with seven symmetrical terraces
(Glastonbury is a village). In Cthulhu Invictus the peak (over 500 ft / 152.4 m) holds great magic: sídhe tunnels inside
the hill lead to a shifting gate to Tír na nÓg, physically reachable only with a magical trigger, otherwise only by
magic. The convergence makes a spike of power over a thousand feet high; spells and rituals cast on top far exceed their
normal limits.</li>
<li><strong>Wistman's Wood:</strong> an ancient oak wood on the Dumnonii moors; man-high oaks with trunks sprawling
sideways over mossy roots and stone, hard to cross and impassable at the centre. Rumours: a druid sorcerer-king lies
entombed at its heart; or a nameless, ageless monster was imprisoned there by elder druids. The Wild Hunt is said to
visit, or live there.</li>
</ul>'''),
('Valentia', '44–45', _set('Settlements of Valentia', [
  ('Towns', [('Deva', 'Chester'), ('Glevum', 'Gloucester'), ('Moridunum', 'Carmarthen'), ('Segontium', 'Caernarfon'),
    ('Viroconium Cornoviorum', 'Wroxeter')]),
  ('Military installation', [('Isca Augusta', 'Caerleon')])]) + f'''
<p>In Cthulhu Invictus, Valentia is Wales. One of the last druid strongholds; the tribes are mostly peaceful but the army
remains. Rolling hills, deep valleys, many rivers, and some of the empire's most dangerous Mythos threats (see <em>The
Mythos in Britannia</em>). To Shadow War fighters Valentia is a war zone, and the long valley of the Sabrina (Severn) is
its front line.</p>
<ul>
<li><strong>Deva:</strong> like Isca Augusta, a key military base, home to one or more legions 100–180 A.D.; stone walls
by 100 A.D. round barracks, offices, baths, shrines, stables and cookhouses; a small theatre, library and fine
amphitheatre; mansiones, insulae, shops and stalls outside. A brothel devoted to the "Blind Venus" is rumoured to be a
front for a Mythos cult (Y'golonac{PH}; unconfirmed).</li>
<li><strong>Glevum:</strong> grew from a legionary camp (c. 75–90 A.D.), expanded by Legio II Augusta veterans; a small
town a few miles east of the Severn: forum, small basilica, baths, small arena, temples including an Imperial Cult one,
a few large houses.</li>
<li><strong>Moridunum:</strong> a military staging post known for its mixed earth, timber and new stone defences; a small
civilian population of merchants and smiths serving the legion; tents as common as insulae, a transient feel, and an
oddly large amphitheatre.</li>
<li><strong>Segontium:</strong> founded 77 A.D. by Agricola, the northernmost fort in Wales; over a thousand soldiers,
most busy replacing timber walls with stone (100–180 A.D.). Spartan: baths, cookhouse, a few offices; few craftsmen,
little trade, few visitors.</li>
<li><strong>Viroconium Cornoviorum:</strong> Cornovii capital, by 100–180 A.D. Britannia's fourth largest town, half a
square mile (1.3 km²); walls up to ten yards high on Cornovii foundations; market hall, two fora, baths and latrines,
heated insulae, a rich merchant's house with a swimming pool; the marketplace (dedicated 130 A.D.) beside the imperial
temple.</li>
</ul>
<h3>Military installation: Isca Augusta</h3>
<p>Founded 74/75 A.D. during Governor Sextus Julius Frontinus' last campaigns against the Silures; headquarters of Legio II
Augusta until 300 A.D. Stone wall 5 ft (1.5 m) thick by 100 A.D.; granaries, workshops, barracks, hospital, bathhouse,
legates' and tribunes' houses, and unusually an amphitheatre inside the fort (burned early in the century, rebuilt 138 A.D.,
burns again 196 A.D.). From 120 A.D. its vexillations travel the province to put down unrest.</p>'''),
('The North', '45–47', _set('Settlements of the North', [
  ('City', [('Eboracum', 'York')]),
  ('Towns', [('Durobrivae', 'Water Newton'), ('Durovigitum', 'Godmanchester'), ('Isurium Brigantum (printed "Isca Brigantum")', 'Aldborough'),
    ('Letocetum (printed "Letocetum Wall")', 'Staffordshire'), ('Lindum Colonia', 'Lincoln'), ('Ratae Coritanorum', 'Leicester'),
    ('Venonis', 'High Cross'), ('Venta Icenorum', 'Caistor St Edmund')]),
  ('Military installations', [('Branodunum', 'Brancaster'), ('Cataractonium', 'Catterick'), ('Mamucium', 'Manchester')])]) + '''
<p>Where the south has wealth and peace, the north has hardship and war: legions still fight tribes and Caledonian
raiders, the army touches every part of life, and Roman culture barely reaches beyond Eboracum's walls. The north stays
Celtic, sometimes defiantly; old ways and language unite tribes that often fight each other, and that unity threatens
Rome daily. Almost every centre except Eboracum grew from a camp or a conquered hold; peace needs constant renegotiation.
Mythos threats are more frequent and varied here: cultists and servitor races in the misty forests and hill tunnels.</p>
<h3>Eboracum, the city of the north</h3>
<p>Founded 71 A.D. by Legio IX Hispana (the later "lost" Ninth), moving north from Lindum Colonia, where the Ouse and Foss
meet (supplies and trade) amid open meadows (early warning of attack). A mixed Roman, Romano-Celtic and Celtic town grew
across the Ouse to the south and west. A grid city, surprisingly cosmopolitan: small stages, gladiator games, lavish
parties; rougher fun in the mansiones, taverns and brothels at the edges. The last true bastion of civilisation before the
Wall: a safe staging post, resupply point and place to recover, and a hub where travellers from everywhere meet.</p>
<ul>
<li><strong>Multiangled tower:</strong> over 10 yards (9.1 m) near the fortress's west corner, being rebuilt from wood in
stone; spotters see 50 mi (80 km) by day. Military only; civilians think it odd and rumour an arcane purpose.</li>
<li><strong>Amphitheatre:</strong> nearly 3,000 seats; mostly gladiators, sometimes Greek tragedy, announcements and
concerts.</li>
<li><strong>Basilica:</strong> smaller than Londinium's and inside the fort: civil and military offices, records, law
courts, Imperial Cult shrines; base of visiting governors and procurators.</li>
<li><strong>Forum:</strong> across the Ouse from the fort; the civilian social centre. Fewer soldiers mean more agitators,
criminals and charlatans.</li>
</ul>
<h3>Towns of the north</h3>
<ul>
<li><strong>Durobrivae:</strong> garrison town in Corieltauvi land, founded around 69 A.D. where Ermine Street crosses the
Nene ("fort of the bridges"); famous by 100 A.D. for smooth, brilliant white pottery, a major export that has made some
residents rich.</li>
<li><strong>Durovigitum:</strong> civil town left by a demolished fort; burned by Boudicca, rebuilt. In 120 A.D. the
second-largest mansio in Britannia was built, with a lavish bathhouse; both richly decorated. A market town.</li>
<li><strong>Isurium Brigantum:</strong> Brigantes capital with walls a little over 4 yards (3.7 m) and many towers,
remodelled on a Roman grid; growing and rich, with fine mosaic-floored houses.</li>
<li><strong>Letocetum:</strong> fortress of 50 A.D. for Legio XIV Gemina against the Brigantes; poor farmland could not
feed it, so in 58 A.D. a smaller fort was built and the XIV moved to Viroconium. A trading post: amphitheatre and temple of
Minerva c. 70 A.D.; three successive mansiones (the second c. 100, the third c. 130 A.D. with a bathhouse and basilica).</li>
<li><strong>Lindum Colonia:</strong> founded c. 50 A.D., colonia in 83 A.D. for Legio IX Hispana veterans; walls with four
gates, small forum, water tower, temples with mosaics, two mansions; a market and transport hub.</li>
<li><strong>Ratae Coritanorum:</strong> Coritani capital, Roman from 80 A.D., run by its Romano-Celtic elite by 100 A.D.;
basilica, forum, great market, baths, gymnasium, mansiones, small aqueduct, shrines and a brothel; a key north–south
trade hub.</li>
<li><strong>Venonis:</strong> the same crossroads settlement described as Venonae under the South (the book lists it in
both).</li>
<li><strong>Venta Icenorum:</strong> Iceni civitas on the River Tas; grid laid c. 70 A.D., thriving by 150 A.D.; stone
wall and ditch, amphitheatre, basilica, forum, baths with cold rooms and saunas; exports Iceni gold and silverwork.</li>
</ul>
<h3>Military fortifications of the north</h3>
<ul>
<li><strong>Branodunum</strong> ("fort of the raven"): timber fort built after Boudicca's revolt, with a small village.</li>
<li><strong>Cataractonium:</strong> timber fort of 70 A.D. for Agricola's Caledonian campaigns, soon rebuilt in stone, with
a small town, an amphitheatre and temples to Veterus (a Germanic god), Ceres and Lugh (Brythonic god of war, arts and
crafts).</li>
<li><strong>Mamucium:</strong> turf and timber fort of 79 A.D. for an auxiliary cohort; a vicus by 100 A.D.; abandoned and
demolished in 140 A.D., rebuilt larger in timber in 160 A.D. with larger granaries and a new vicus (stone walls 200 A.D.).</li>
</ul>'''),
('The North: sites of interest', '47', '''
<ul>
<li><strong>Alderley Edge</strong> (Cheshire), "The Edge": a red sandstone escarpment 120 yards high that has drawn people
for tens of thousands of years with a strange exuberance. The land, and its people, are unusually fertile; some say the
druids trapped a god behind the cliff. <em>Keeper:</em> only the eldest druids know that an avatar of Shub-Niggurath
sleeps beneath it, held by powerful wards that still hold, perhaps not for long. Romans dreaming of the Magna Mater
are drawn here, and in 145 A.D. there is talk of mining the Edge.</li>
<li><strong>Castlerigg:</strong> stone circle near Keswick, c. 3200 B.C., used by druids (with earlier works) since 5000 B.C.;
in 145 A.D. its forty stones are a Roman muster and parade ground, with an overnight camp about 220 yards square nearby.
It sits where three ley lines cross: lightning often strikes the stones, and unnatural colours hover inside in mist or
rain. The Keeper may make it a gate to Tír na nÓg, or a nexus where spells cast inside are far more powerful or
successful.</li>
<li><strong>Ravenscar:</strong> one of the Yorkshire coast signal stations warning against Picts and Germanic raiders,
each manned by two soldiers year-round. Here more than forty soldiers have vanished between 100 and 145 A.D.; others went
mad or killed themselves. Inquiries bring confused tales of demons, sirens and dead men walking from the sea; one mad
soldier claimed local tribes are in league with tall "fish-men" who eat human flesh.</li>
</ul>'''),
('The Frontier', '48–49', '''
<p>Beyond the north lies the military zone, cut by two walls, with scattered villages living off the garrisons. Pictish war
parties, and worse, raid south on dark nights. Investigators come here chasing leads, advising the army, or defending a
wall against something far worse than painted barbarians.</p>
<ul>
<li><strong>The Antonine Wall:</strong> ordered by Antoninus Pius against Caledonian attacks; begun 142 A.D., 100 mi
(161 km) north of Hadrian's Wall; 39 mi (62.8 km) from the Firth of Forth to the Firth of Clyde. A raised earth bank 10 ft
high and 16 ft wide (3–4.9 m) with a steep ditch in front and a wooden palisade on top; sixteen small forts. Built over
12 years, used for only eight more, abandoned in 162 A.D. on Marcus Aurelius' order.</li>
<li><strong>Arbeia</strong> (Shields, Tyne and Wear): founded 160 A.D. at the Tyne mouth to guard the sea route to the
Wall; soon the Wall's main supply port and a cosmopolitan seaport.</li>
<li><strong>Camelon:</strong> fort a mile north of the Antonine Wall, built 83 A.D., earth ramparts and a double ditch,
guarding a harbour on the Forth; a fortified annexe holds baths and a large mansio.</li>
<li><strong>Coria (Corbridge):</strong> large turf and timber fort of 84 A.D. for the <em>Ala Gallorum Petriana</em>
(auxiliary cavalry); burned 105 A.D. and rebuilt, in stone c. 140 A.D.; after 163 A.D. abandoned as a fort and turned into
a civic centre with temples and granaries.</li>
<li><strong>Habitancum:</strong> 13 mi (21 km) north of Coria; small turf and timber fort of 4 acres (16,187 m²) with
ditches, held 122–180 A.D. by the <em>Cohors IV Gallorum Equitata</em> (Gallic cavalry); abandoned early in the third
century.</li>
<li><strong>Hadrian's Wall:</strong> begun 122 A.D.; 80 miles from the Tyne to the Solway Firth, 16–20 ft (4.9–6.1 m) high
and 8–10 ft (2.4–3 m) thick, a fort every five miles (8 km) with 1,000–1,500 soldiers each; a steep ditch to the north and
a shallower one to the south. Less vital once the Antonine Wall is built, it again becomes the empire's edge when Marcus
Aurelius, facing war in the East and on the German frontier and a spreading plague, withdraws in 162 A.D.</li>
<li><strong>Luguvalium (Carlisle):</strong> founded 72 A.D., the westernmost fort of Hadrian's Wall; a large town outside
its high stone walls: shops, stalls, temples, two mansiones, insulae.</li>
<li><strong>Trimontium (Newstead):</strong> turf and timber fort of 80 A.D., 60 mi (96.6 km) north of Hadrian's Wall.
Largely disused 105–c. 140 A.D. but an occasional trading post with the Caledonians; rebuilt from 140 with two-metre stone
walls as a logistics and manufacturing hub (civilians nearly 3,000). After 160 A.D. more barracks and fewer civilians;
abandoned in 180 A.D.</li>
</ul>'''),
]))
