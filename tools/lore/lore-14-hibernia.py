# Britannia and Beyond pp. 106-114: Chapter 14, Hibernia. Numbers, stat blocks and chariot rules read from r-109..r-116.
def _warrior(title, ch, der, attacks, armor, skills):
    rows = ''.join(f'<tr><td>{k}</td><td>{v}</td></tr>' for k, v in ch)
    return (f'<h3>Average Hibernian warrior: {title}</h3><table><thead><tr><th>Char.</th><th>Value</th></tr></thead>'
            f'<tbody>{rows}</tbody></table><p><strong>Derived:</strong> {der}</p>'
            f'<p><strong>Attacks per round:</strong> 1. {attacks}</p><p><strong>Armor:</strong> {armor}</p>'
            f'<p><strong>Skills:</strong> {skills}</p>')

J.append(('Hibernia, the Land of Winter', '5P4pGw2qFja3tr2g', [
('Hibernia and Rome', '106–107', '''
<p><em>The chapter's story: in a Britannian taberna the trio ask the Hibernian slave Rionach ("Meg"), taken in a raid by
the Eplani on her people the Nagnatae and sold through four masters in nine years, for her grandmother's tales: seal-folk
with magic caps, the Tuatha Dé Danann on giant elk fighting the Fomóire, and Cailleach Beara, the Mother of Hags. Next
morning Dexia lays hands on her (a Vestal's touch frees a slave) and Zosimos gives her silver for the voyage home.</em></p>
<p>Across the stormy Mare Hibernicum, Hibernia ("the land of winter") is a land of deep lakes, dark forests, bogs, misty
plains, storm-lashed cliffs and coastal mountains, home to a fierce and free people. Rome never conquered it.</p>
<ul>
<li>Agricola may have planned an invasion around 80–81 A.D. with an exiled Irish chieftain (perhaps Túathal Techtmar) as
puppet king; troops gathered round the Firth of Clyde, with two forts at Girvan Mains and camps on the road to the harbour
of Loch Ryan.</li>
<li>Tacitus says Agricola "crossed over in the first ship" to unknown peoples and subdued them: perhaps a small expedition
(the fort at Drumanagh is sometimes called a Roman bridgehead), or perhaps a raid on Islay, Jura, Arran and Mull, whose
people spoke Goidelic.</li>
<li>Any plan ended in 82 A.D. when a rising in Caledonia drew Agricola north. Three years later he was recalled (Domitian
feared his popularity); Legio XX Valeria Victrix returned to Deva and Legio II Adiutrix left Britain. Tacitus: "Britain was
subjugated, then immediately released."</li>
</ul>
<p>Hibernia's druids, warriors, petty kings and slavers remain untouched by Rome, free to keep their rites.</p>'''),
('Prehistory and geography', '107–108', f'''
<h3>Prehistory</h3>
<ul>
<li>In the elder things' age Hibernia lay at the heart of Pangaea; around 275 million B.C. the serpent people settled here. A few survive in the Antonine period, asleep in deep vaults or ruling petty kingdoms
in human guise.</li>
<li>Ireland reached its present position in the early Pleistocene (about two million B.C.); ice ages peaked about 18,000
years ago. Hyperborean refugees fled south with their grimoires; some settled here, and when the ice came they went
underground. Later farmers copied the earthworks and monoliths of these small, slender people, now known as the Tuatha
Dé Danann.</li>
<li>Around 13,000 B.C. the island was free of ice, but rising seas cut it off; it was one of the last parts of Europe
settled.</li>
<li>About 8,000 B.C. (Mesolithic), dark-skinned, blue-eyed foragers came by boat and kept to coasts and rivers, avoiding
the deep forests where eldritch horrors survived.</li>
<li>About 4,500 B.C. the first farmers cleared upland woods (creating the oldest bogs) and built passage tombs and stone
circles in imitation of Hyperborean works.</li>
<li>About 2,500 B.C. the Bell-Beaker people brought pottery and metalworking; about 500 B.C. the Celts arrived, more by
cultural spread than invasion, with iron. Their name for the island is <strong>Ériu</strong>.</li>
</ul>
<h3>Geography</h3>
<ul>
<li>About 27,133 square miles (70,273 km²): low midlands (forest, rivers, small hills, lakes and bogs up to 12 m / almost
40 ft deep) ringed by coastal mountains. The west coast is rugged, with cliffs, islands, bays and beaches.</li>
<li>The <strong>Duris</strong> (Shannon), edged by bogs and lakes, splits the western half; a fifth of the island drains
into it.</li>
<li>Climate mild, changeable and rainy; south-west winds bring heavy rain to the west; summer thunderstorms, winter gales
off the <strong>Mare Externum</strong> (Atlantic). Snow is rare except on high ground; winter frosts often freeze lakes and
ponds.</li>
<li>Glacial drumlins and <em>eiscirs</em> (gravel ridges); long earthworks such as <strong>Claí na Muice Duibhe</strong>
(Black Pig's Dyke), ditches and ramparts once topped by palisades, built about 400–100 B.C.</li>
<li>Neolithic megaliths (passage tombs, cairns, stone circles), raised in homage to Hyperborean monuments and now tied to
Celtic gods and heroes.</li>
</ul>
<h3>Bogs and bog bodies (sidebar)</h3>
<p>Bogs signal nearness to the supernatural and the Otherworld. <strong>Blanket bogs</strong> formed on upland Neolithic
farmland, averaging 5 to 10 ft (1.5 to 3 m) deep. <strong>Raised bogs</strong> (up to 12 m / 39 ft deep), almost only in the
midlands, grew from glacial lakes choked with sphagnum; liminal places that preserve the dead. Tribes throw swords, shields
and cauldrons into raised bogs, lakes and rivers for the gods' favour, and in crises sacrifice an important person: a last
meal of cereal gruel or griddlecake (sometimes with buttermilk), then a brutal triple death (for example stabbing,
beheading and cutting in half), and the body sunk in the bog.</p>
<p><em>Keeper:</em> Romans find human sacrifice repugnant (banned in the empire in 97 B.C.). Investigators may try to save a
victim who goes willingly, raised for it from birth; and what if stopping it is worse? How does an Old God react when its
sacrifice does not come?</p>'''),
('People and tribes', '108–110', '''
<p>Hibernians share the art, religion and customs of the Celts of Britannia and Gaul. Taller than Romans, fair-skinned,
often blonde or red-haired; Strabo called the Celts "war-mad, and both high-spirited and quick for battle". More relaxed
about sex than Romans, including with older peoples: Hyperboreans and serpent people have interbred with Celts for
centuries where small populations remain.</p>
<h3>Tribes and túatha</h3>
<ul>
<li><strong>Fine</strong> (plural <em>finte</em>): a multi-generation family. Groups of finte form a clan; finte sharing land
form a <strong>túath</strong> (plural <em>túatha</em>) of about 6,000 to 9,000 people, divided into <strong>trícha
cét</strong> (plural <em>trícha céta</em>) of about 100 finte of some 30 people each.</li>
<li>Tribal loyalty rules, but allied túatha fight together against a common foe.</li>
<li>Five provinces of petty kingdoms, each under a <strong>rí ruirech</strong> (overking), with ceremonial centres: Ulaid
(Ulster), Emain Macha; Mumu (Munster), Caseal; Connachta (Connacht), Crúachain; Laigin (Leinster), Dún Ailinne; Mide
(Meath), Temair (Tara). Provinces and kingdoms are almost always at war, with uneasy truces.</li>
</ul>
<p>Tribes on Ptolemy of Alexandria's map (about 145 A.D.):</p>
<ul>
<li><strong>Autini:</strong> west coast (Galway), near the mouth of the Ausoba (Corrib).</li>
<li><strong>Brigantes:</strong> south-east, round the Birgus (Waterford Harbour); strong links with Brigantia in Britain.</li>
<li><strong>Cauci:</strong> east coast (Dublin, Wicklow); trade with Britain, ties to the Belgic Menapii of Gaul.</li>
<li><strong>Coriondoi:</strong> north of the Brigantes (Wexford).</li>
<li><strong>Darini:</strong> notoriously warlike, round Loch Cuan (Strangford Lough, Down).</li>
<li><strong>Ebdani:</strong> famous horsemen on the east coast between the Bubindas (Boyne) and the flood-prone Oboca
(Liffey); their ráth Eblana is one of the island's major settlements.</li>
<li><strong>Erdini:</strong> north-west, south shore of Donegal Bay.</li>
<li><strong>Galengani</strong> (Gangani): south-west, at the mouth of the Duris; feud with the Autini and the Velabri.</li>
<li><strong>Iverni:</strong> south-west (Cork, Limerick); their ráth Ivernis is Cashel Hillfort (not the Rock of Cashel).</li>
<li><strong>Manapii:</strong> south-east (Wexford).</li>
<li><strong>Nagnatae:</strong> north-west (Sligo), with the Neolithic cemeteries of Carrowmore and Carrowkeel; their ráth
Nagnata (Sligo town) is the only notable west-coast settlement.</li>
<li><strong>Robogdi:</strong> north-east (north of Belfast).</li>
<li><strong>Usdiae:</strong> between the Iverni and the Brigantes, at the mouth of the Colligan (Dungarvan).</li>
<li><strong>Velabri</strong> (Vellabori): boastful; far south-west (Kerry).</li>
<li><strong>Vennicnii:</strong> wild, remote north-west (Donegal).</li>
<li><strong>Voluntii:</strong> east coast (Dundalk), between the Eblani and the Darini.</li>
</ul>
<p>Other tribes surely exist inland, beyond the knowledge of Ptolemy's sea-going sources.</p>'''),
('Royal sites and Katubutos', '109', f'''
<p><em>Sidebar.</em> Ptolemy's map shows no provinces but several "royal sites": Laberus (Tara) and Regia (probably Emain
Macha, Navan Fort). These and Crúachain (Rathcroghan), the Hill of Uisneach and Dún Ailinne (Knockaulin) were ceremonial
enclosures built about 100 B.C., not palaces. At Emain Macha a great wooden henge was filled with stones, burned and
covered into a mound like the ancient burial mounds: perhaps, as J. P. Mallory suggests, a ritual way into the Otherworld.
What if it worked?</p>
<p><em>Keeper:</em> the druid <strong>Katubutos</strong>, his life lengthened by ancient magic, entered a mound of the Tuatha
Dé Danann around 200 B.C. and glimpsed their Otherworld. Foreseeing Rome (which by 100 B.C. had taken Carthage and founded
Provincia Nostra in Gaul), he and his followers completed the mound at Emain Macha and performed a summoning;
the book links it to <strong>Aphoom Zhah</strong>{PH} (p. 109). Rome never came, but Ériu fell into a long
winter: from 200 B.C. to 200 A.D. the weather grew wetter and colder, farming declined and forests spread. The druids fear
the gateway under Emain Macha reopening, and that Katubutos still sleeps in the mound.</p>'''),
('Language, culture and gods', '110–111', '''
<h3>Language</h3>
<p>Hibernians speak <strong>Goidelic</strong>, harsher than Brythonic. A Goidelic speaker trying to follow Brythonic (or
the reverse) may roll Language (Own), but only a <strong>Hard success</strong> gives the gist; details such as directions
and distances are lost.</p>
<h3>Culture</h3>
<ul>
<li>Warriors brawl for the <strong>curadmír</strong> ("champion's portion", the best cut at a feast) yet revere poetry:
poets (<em>filí</em>, singular <em>file</em>) are among the most important people, with druids, bards and smiths.</li>
<li>They practise human sacrifice and display enemies' heads on chariots, saddles and ramparts.</li>
<li>The warrior aristocracy prizes Samian ware and wine, but cattle are the true measure of wealth.</li>
<li>The legions' need for leather drives trade: cattle, hides, grain (emmer, spelt), hunting dogs and slaves go to Britain
for wine, oil, crockery, glass, jewellery and ivory. Raiders also sack British coasts for slaves, dogs, wine, gold, jewellery
and silk.</li>
<li><strong>Fosterage:</strong> lower-status children are raised by local nobles, whose children are raised by the túath's
king or queen; it supplies hostages and loyalties stronger than blood.</li>
<li><strong>Brehon law:</strong> noblewomen and their property are independent of their husbands; a woman chooses her husband,
may fight beside him, divorce at will, and rule as queen if there is no male heir.</li>
<li><strong>Ráths:</strong> the petty kings' hilltop clusters of round huts behind palisades or stone walls and wide ditches:
the king's hall (family sleeping in wall niches round a central hearth), stables, houses, forge, cattle pens, stores, and a
shrine of severed heads.</li>
<li><strong>Hospitality</strong> is sacred; feasts with imported wine are prized, and one amphora is worth a slave. Kings
must share with their warriors, are bound to the land (one may be sacrificed in famine or crisis), and must be bodily
perfect: a maimed king steps down.</li>
<li><strong>Dress:</strong> linen tunic (knee- to ankle-length, belted, sometimes embroidered), a large wool mantle (also a
blanket), a cape or hooded cloak, often leather; colours green, grey, red, yellow; nobles wear torcs, brooches and clasps.
Men often wear trousers; high-status men favour thick moustaches, others are clean-shaven or wear small goatees. Hair long,
loose or braided, set with plant-oil and pine-resin gel; some warriors wash it in limewater to lighten and stiffen it.</li>
</ul>
<h3>The gods of Hibernia</h3>
<p>Close parallels to the gods of Britannia:</p>
<ul>
<li><strong>The Daghdha:</strong> chieftain of the gods; fertility and prosperity.</li>
<li><strong>Danu:</strong> mother of the gods; water and rivers.</li>
<li><strong>Oenghus:</strong> lovers, youth and music.</li>
<li><strong>Lugh:</strong> war, light and craft.</li>
<li><strong>Ériu:</strong> goddess of Ireland.</li>
<li><strong>Nuadu:</strong> weather, clouds and storms.</li>
<li><strong>The Morrigán:</strong> war and death.</li>
<li><strong>Goibhniu:</strong> smithcraft and hospitality.</li>
<li><strong>Boann:</strong> the River Boyne.</li>
<li><strong>Badb:</strong> war and crows; an aspect of the Morrigán.</li>
<li><strong>Brigit:</strong> healing, fertility (especially of domestic animals) and poetry.</li>
<li><strong>Manannán mac Lir:</strong> the sea; son of the previous sea god, Lir.</li>
<li><strong>Macha:</strong> battle and horses; an aspect of the Morrigán.</li>
<li><strong>Dian Cécht:</strong> craft and healing.</li>
</ul>'''),
('Warriors, weapons and chariots', '111–112',
_warrior('Commoner', [('STR', 70), ('CON', 65), ('SIZ', 75), ('DEX', 65), ('INT', 45), ('POW', 55), ('APP', 65), ('EDU', 45), ('SAN', 55)],
         'Age 25, Luck 55, Hit Points 14, Damage Bonus +1D4, Build 1, Magic Points 11, Move 7.',
         'Fighting (Brawl) 50% (25/10), 1D3+DB; Fighting (Large Shield) 35% (17/7), 1D4+1+DB; Fighting (Long Spear) 50% (25/10), '
         '1D10+1+DB; Fighting (Short Sword) 50% (25/10), 1D6+DB; Dodge 45% (22/9).',
         'Large Shield (1D6), Soft Leather (1D3).',
         'Animal Handling 40%, Insight 45%, Intimidate 50%, Language (Own): Goidelic 45%, Listen 45%, Natural World 80%, Occult 75%, '
         'Ride 45%, Spot Hidden 40%, Stealth 30%.')
+ _warrior('Noble', [('STR', 80), ('CON', 75), ('SIZ', 80), ('DEX', 70), ('INT', 55), ('POW', 65), ('APP', 75), ('EDU', 60), ('SAN', 65)],
         'Age 35, Luck 65, Hit Points 15, Damage Bonus +1D4, Build 1, Magic Points 13, Move 8.',
         'Fighting (Brawl) 65% (32/12), 1D3+DB; Fighting (Large Shield) 55% (27/11), 1D4+1+DB; Fighting (Long Spear) 65% (32/13), '
         '1D10+1+DB; Fighting (Javelin) 60% (30/12), 1D6+DB; Fighting (Short Sword) 70% (35/14), 1D6+DB; Dodge 55% (27/11).',
         'Large Shield (1D6), Soft Leather (1D3).',
         'Art &amp; Craft (Poetry) 30%, Insight 55%, Intimidate 60%, Language (Own): Goidelic 60%, Listen 40%, Natural World 40%, '
         'Occult 65%, Oratory/Rhetoric 45%, Ride 65%, Spot Hidden 50%, Stealth 35%, Status 80%.')
+ '''
<h3>Weapons and armour</h3>
<ul>
<li><strong>Short sword:</strong> about 60 cm (23.6 in), for thrusting, damage 1D6+1+DB (as printed in the text; the stat
blocks list 1D6+DB); bone, antler or wood hilt, ornate bronze scabbard. Slashing longswords are rare.</li>
<li><strong>Spears:</strong> several throwing javelins (1D6+DB) and a heavier thrusting spear (1D10+DB) with a broad leaf
blade. Barbed spears deal +1D3 when pulled out.</li>
<li>Slings and clubs are common; axes and bows rare (no evidence of bows in Ireland between 1500 B.C. and 800 A.D.).</li>
<li><strong>Shields:</strong> large (1D6 armour), rectangular or oval, leather-covered curved wood with a metal boss, often
chalk-whitened, painted or embossed; used to attack as well as defend.</li>
<li>They do not fight naked; war cries and curved bronze war trumpets unnerve foes. Raiding bands travel light and avoid
heavy armour.</li>
<li><strong>Single combat:</strong> champions win prestige (and the champion's portion) by challenge; a duel may stand for
the whole battle's result, or a series of duels may whip up the armies first.</li>
</ul>
<h3>Chariots and chariot combat</h3>
<p>Caesar was surprised to find chariots in Britain; their last recorded use there was at Mons Graupius (84 A.D., as
printed). Hibernian chariots are small and light: one charioteer, two horses, carrying a warrior into battle, as a platform
to harry and impress, to show heads after battle, and to escape. Charioteers of any gender are honoured, seated with the
musicians in a king's hall.</p>
<p><strong>Standard Hibernian chariot:</strong> a wood or leather platform about 1 m (3 ft 3 in) square on an axle with two
spoked, iron-rimmed wheels, pole and yoke to two horses; wicker or leather side panels, sometimes a seat, front and rear
open. <strong>Move</strong> 12, <strong>Build</strong> 2, <strong>Armor</strong> 1. Optional weapon: wheel spikes (2D6
damage). <strong>Passengers:</strong> 2 (including the driver).</p>
<h4>Spot rules for chariots</h4>
<ul>
<li><strong>Attacks:</strong> any attack on an occupant or on a specific part of the chariot (body, wheel, pole and yoke) needs
a Hard success. Ranged attacks also take a penalty die. If the chariot is moving at speed, all such attacks take one penalty
die: so one penalty die for hand-to-hand attacks, two for ranged attacks.</li>
<li><strong>Being dragged:</strong> 1D6 damage per round, or 3D6 per thousand yards out of combat. Armour protects, but for each
1D6 of damage the victim must make a Luck roll or the armour is ripped off. With hands free, a Luck roll cuts the victim
loose from the reins.</li>
<li><strong>Driverless chariots:</strong> the horses carry on at will, usually stopping in 1D10 rounds; terrified, they may
gallop for miles.</li>
<li><strong>Obstacles:</strong> a Drive/Teamster roll swerves round; on a failure, every occupant needs a DEX check or is thrown
out (a thrown driver means a driverless chariot). If it hits the obstacle, each 10 hit points of damage reduces Build by 1;
at 0 it is wrecked and needs extensive repair.</li>
<li><strong>Trampling:</strong> the driver needs a Drive roll to hit; the target should Dodge. If struck, the victim makes a
Luck check: Hard success, trampled by one horse (1D8 plus an average Damage Bonus of 2D6); normal success, both horses
(2D8+4D6); failure, both horses plus a wheel for an extra 2D6+6.</li>
</ul>'''),
('The Mythos in Hibernia', '112–113', f'''
<p>Unlike Britannia, where the druids' massacre broke the wards, Hibernia still keeps the old rites, and the worst horrors
are still bound, though not helpless.</p>
<ul>
<li><strong>Katubutos' summoning:</strong> the rite (see <em>Royal sites and Katubutos</em>) is an event involving Aphoom Zhah{PH} (book p. 112).</li>
<li><strong>Cailleach Béara:</strong> in Velabri land in the far south-west, her cult outwardly worships the Hag of Beara,
in truth an avatar of the Wind-Walker, the "Mother of Hags". Summoned, she is a one-eyed old woman with ice-white,
blue-tinged skin, skulls at her belt and a ragged veil, heralded by frost, storms, blizzards and winter-starved wolves. A goddess
of death; her cannibal worshippers want all Ériu frozen again.</li>
<li><strong>The Tuatha Dé Danann:</strong> the last Hyperboreans, who once rode giant elk to drive the Great Old Ones out. Memories of those beings survive as the monstrous <strong>Fomóire</strong>,
forces of chaos, darkness, death and blight. Favoured investigators may become their agents: a passage tomb sheltered in
during a storm may be one of the original gateways to the Hyperborean Otherworld, where time runs strangely: they may return
with old magic or new weapon training overnight, while decades pass in Hibernia.</li>
</ul>
<h3>Other Mythos threats</h3>
<ul>
<li><strong>Deep ones:</strong> tales of the <em>murúch</em> or merrow, half-fish folk needing a magic cap (<em>cohuleen
druith</em>) to cross between land and sea, hide uglier truths. Priests of Manannán mac Lir teach how to recognise deep ones.
They still cluster round Ur-Y'hlinai off north-east Caledonia, but their envoys eye Hibernia, and remote coastal ráths and
fishing villages may receive strangers bearing gold from the deep and seeking alliances.</li>
<li><strong>Dark young of Shub-Niggurath:</strong> British druids who fled the sack of Mona (61 and again 77 A.D.) still preach
hatred of Rome; some, in remote woods, were corrupted and turned villages to the Mythos. Dark young guard their corrupted
groves.</li>
<li><strong>Formless spawn:</strong> they wait, hungry, in tumuli raised over the first Hyperborean enclaves and the dark places below.</li>
<li><strong>Sea monsters:</strong> such as the <strong>Muirdris</strong> (Sínach), which swelled and shrank "like a smith's
bellows", in Loch Rudraige (Dundrum Bay), Darini land. The Keeper decides: shoggoth, star-spawn, or a giant squid or octopus
thrown up by a storm.</li>
<li><strong>Serpent people:</strong> the malignant, manipulative last serpent people of Hibernia, who claim the land their
ancestors ruled in Pangaea. Fewer and weaker than in Britain, the pure-blooded ones use Consume Likeness to rule remote
kingdoms as kings and queens, plotting humanity's end and the return of their empire, and fighting all who would bring back the ice,
such as the cult of the Cailleach Béara. A generous native patron in the Shadow War may be one of them,
using investigators as pawns.</li>
</ul>
<p><em>Placeholders (book pages):</em> Ylidheem{PH}, p. 113; Tsathoggua{PH}, p. 113; Y'golonac{PH}, p. 113; Yhoundeh{PH}, p. 112; Valusia{PH}, pp. 107, 113.</p>'''),
('Sample Hibernians', '114', '''
<p>Each has a full stat block in the book (p. 114). Actors in the Bestiary compendium: @UUID[Compendium.coc7-britannia-beyond.bestiary.Actor.FZ7tF9cynrVGMwVO]{Auitoriga the Druid}, @UUID[Compendium.coc7-britannia-beyond.bestiary.Actor.rFMBqksIBAFYDV3b]{Cunovali of the Ebdani}.</p>
<ul>
<li><strong>Auitoriga the Druid</strong> (age 39): a Nagnatae druid with one blue eye and one brown, and a white streak in
her red hair since fifteen; in black robes, "one eye on the future and the other on the Otherworld". Twenty years of training
in augury, sorcery, lore and ritual (spells include Alter Weather, Augury, Create Storm, Journey to the Other Side and
Warmth of Mind). She has seen visions of ever-crueller winters and ice that never melts, and wanders Ériu seeking the
companions fated to fight the returning cold with her.</li>
<li><strong>Cunovali of the Ebdani</strong> (age 20): tall, handsome prince with a long moustache and lime-stiffened blonde
hair; a near-supernatural rider and chariot fighter (Ride 95%) who will be king when his mother dies. He learned Latin from
a beloved Romanised slave and questions every merchant about Roman tactics and daily life. His enthusiasm turns to lasting
enmity if his people are challenged or he is insulted (denied the champion's portion, or rejected by another man; he wants
women only for a marriage and an heir). Beating him in single combat, saving his life, or a fine speech with a Hard Persuade
roll will grudgingly change his mind.</li>
</ul>'''),
]))
