# Art manifest: (id, kind, subject). kind: portrait | icon | effect. Output paths are derived in run.py.
STYLE = ("Painterly fantasy RPG illustration, rich oil-paint brushwork, soft directional candle-like lighting, dark "
 "vignette edges, faint aged-parchment texture. Ancient Roman Empire world (1st-2nd century AD) with a dark Lovecraftian "
 "undercurrent. Palette: antique gold #C4A035, deep oxblood red #8B1A1A, aged parchment #E8DCC8, dark brown #2C1810, "
 "steel blue #8899AA; eldritch purple #4A2066 and sickly green #2E5A2E only for supernatural things. Not flat, not "
 "cartoon, not photoreal. No text, no letters, no inscriptions, no watermark, no border, no frame. No nudity: any "
 "humanoid is clothed, draped, or covered by hair, scales or shadow. No fasces, no raised-arm salutes.")
KIND = {
 "npc": "Square character portrait of a real person. Head and shoulders, centred, filling most of the frame, so it "
   "still reads when cropped to a small circle. Dark atmospheric background suited to their life. Dignified and "
   "realistic, not a caricature, not a monster.",
 "portrait": "Square creature portrait. The creature is centred and fills most of the frame, head and upper body clearly "
   "visible, so it still reads when cropped to a small circle. Dark atmospheric background suited to its lair. "
   "Menacing and alien, not cute.",
 "icon": "Square inventory icon. A single centred subject on a plain dark brown radial background. Clean bold "
   "silhouette readable at 40 pixels.",
 "effect": "Square status-effect icon. A single centred subject on a plain very dark background. Bold simple silhouette "
   "readable at 32 pixels.",
}
ITEMS = [
# ---- Britannia & Beyond bestiary (descriptions from the book, pp. 58-111); Roman Britain, 145 AD
("bestiary/badger","portrait","A EURASIAN BADGER: stocky, short-legged, silver-grey fur, a bold black-and-white striped face, bared teeth, defending its sett at night under the roots of a British oak. Fierce, not cute."),
("bestiary/celtic-scottish-wildcat","portrait","A CELTIC WILDCAT: a heavy-boned wild cat twice the size of a house cat, striped tabby fur, thick ringed tail with a black tip, ears flattened, hissing on a mossy rock in a Caledonian pine forest at dusk."),
("bestiary/roe-deer","portrait","A ROE DEER buck: small reddish to grey-brown deer with short forked antlers, alert in a misty southern British woodland clearing at dawn."),
("bestiary/red-deer","portrait","A RED DEER stag: large reddish-brown deer with a grey face and shaggy winter neck mane, wide branching antlers, bellowing in a high Highland valley under storm clouds."),
("bestiary/hunting-dog-britannia","portrait","A BRITISH HUNTING HOUND of Roman Britannia: a lean, intelligent, muscular hound with a brass-studded leather collar, nose to the ground on a scent, autumn forest and a hunter's spear in the background."),
("bestiary/guard-dog-britannia","portrait","A BRITISH GUARD DOG of Roman Britannia: a large heavy mastiff-like dog with a thick spiked leather collar, hackles raised, snarling in front of the gate of a Roman villa at night, torchlight."),
("bestiary/war-dog-britannia","portrait","A BRITISH WAR DOG of the Roman legions: a powerful muscular hound wearing a leather and bronze-scale protective coat and a spiked collar, charging across a smoky battlefield. Savage."),
("bestiary/eurasian-brown-bear","portrait","A EURASIAN BROWN BEAR: huge, dark brown shaggy fur, rearing up on its hind legs with long claws out, roaring, beside a mountain river in Caledonia at twilight."),
("bestiary/eurasian-auroch","portrait","AN AUROCH bull: a massive wild ox with long forward-curving horns, a reddish-black coat and a curl of pale hair on its brow, lowering its head to charge across a misty wetland at the forest edge."),
("bestiary/eurasian-elk","portrait","A EURASIAN ELK (moose) bull: towering, with broad open-hand-shaped antlers, standing knee-deep in a dark forest lake, water streaming from its muzzle, threatening."),
("bestiary/eurasian-lynx","portrait","A EURASIAN LYNX: reddish-brown coat with black spots, tufted black ears, a bobbed tail, crouched on a pine branch in a snowy northern forest, staring with amber eyes."),
("bestiary/eurasian-wolf","portrait","A EURASIAN WOLF: large grey-brown wolf with a long broad skull, teeth bared, ears back, the eyes of its pack glowing in the dark British forest behind it."),
("bestiary/white-tailed-eagle","portrait","A WHITE-TAILED SEA EAGLE: huge brown eagle with a pale head, a heavy yellow bill and a white fan-shaped tail, talons spread, swooping over a grey rocky British coast."),
("bestiary/wild-boar","portrait","A WILD BOAR: massive barrel-bodied boar with bristling grey-brown striped fur and long curved tusks, charging through dense southern British forest undergrowth."),
("bestiary/agassian","portrait","AN AGASSIAN HOUND: a thin, shaggy grey mongrel-like dog with dull grey eyes, a wide head full of close-set teeth, venomous fangs, cat-like grey claws extended, and a broad wet black nose, hissing like a snake. Faint sickly green aura. Standing stones in Caledonia at night."),
("bestiary/baobhan-sith","portrait","A BAOBHAN SITH, a fairy vampire: a tall, eerily beautiful pale woman in a long trailing green dress, blood on her lips and long claw-like nails, deer hooves just visible under the hem, a raven on a gnarled ancient oak behind her, dark misty forest at night."),
("bestiary/bean-sidhe","portrait","A BEAN SIDHE, the woman of the fairy mound: a gaunt deathly pale woman with long red hair in a tattered white burial dress, mouth open in a mournful keening wail, standing on a grassy burial mound at twilight, cold blue mist."),
("bestiary/beithir","portrait","A BEITHIR, the lightning serpent: a fourteen-foot alien serpent with deep indigo scales, small curved horns, a row of spines, frilled ear openings and a venomous spike on its tail, electric arcs crackling between its fangs, coiled in a Caledonian glen under a thunderstorm."),
("bestiary/changeling","portrait","A CHANGELING: a pale, sickly, sullen-eyed Romano-British child in a woollen tunic, but its shadow shows a lumpy sack figure stitched together from sacking, twigs, dry leaves and mismatched button eyes. A dim Roman house by an oil lamp. Uncanny."),
("bestiary/hag-cailech","portrait","A HAG (Cailech): a monstrous old woman grown huge, long arms with sharp claws, jagged teeth, glowing eyes, bog mud and moss on her gaunt body, a torn veil and ragged shawl, rising from a peat bog under a cold moon. Horrifying."),
("bestiary/kelpie","portrait","A KELPIE in water-horse form: a soaking-wet, shaggy black horse with weed in its mane and the sharp teeth of a dog, eyes gleaming, rising out of a dark loch at dusk."),
("bestiary/leannan-sidhe","portrait","A LEANNAN SIDHE, the dark muse, in its enraged true form: a gaunt figure of blackened bones and glowing red eyes wrapped in a tattered burial shroud, holding an ornate enchanted dagger, a poet's scrolls scattered at its feet, misty forest."),
("bestiary/llamhigyn-y-dwr","portrait","A LLAMHIGYN Y DWR, the water leaper: a large greenish-tan frog-like creature with bulbous eyes, a wide toothy mouth, membranous bat-like wings and no hind legs, its body tapering to a tail with a sharp venomous stinger, leaping out of a dark marsh pool at a fisherman's line."),
("bestiary/thalassomedon","portrait","THALASSOMEDON, the sea lord: an immense plesiosaur with a twenty-foot serpentine neck, a snake-like head full of sharp teeth, flippers, rising from a storm-tossed grey sea beside a small Roman galley."),
("bestiary/os-ora","portrait","OS ORA, the bone jaws: a colossal armoured prehistoric fish (dunkleosteus) with a massive plated head and bony shearing jaws instead of teeth, bursting up from dark green ocean water beneath a wooden ship's hull."),
("bestiary/leviathan","portrait","LEVIATHAN: a vast prehistoric sperm whale (Livyatan) with a huge head and jaws full of foot-long teeth, breaching from a grey northern sea and crashing down beside a Roman ship."),
("bestiary/selkie","portrait","A SELKIE: a dark-haired, dark-eyed fisherwoman in a woollen cloak sitting on a sea rock, a grey sealskin draped over her shoulders, half-transformed, a seal's face showing in the wave beside her. Misty northern shore at dusk."),
("bestiary/torc-triath","portrait","A TORC TRIATH, cruel swine of the dark demon: an enormous monstrous boar with huge tusks and a ridge of iron-hard spiked bristles dripping with poison along its spine, red eyes, trampling through a stone circle at night."),
("bestiary/pict-warrior-commoner","portrait","A PICTISH WARRIOR of Caledonia, 2nd century AD: a clothed man in soft leather and a light helmet, blue tattoos on his face and arms, holding a long spear and a large painted wooden shield, a hilltop fort behind. No Roman insignia."),
("bestiary/pict-warrior-noble","portrait","A PICTISH NOBLE WARRIOR of Caledonia, 2nd century AD: a proud chieftain in a mail shirt and helmet, a gold torc, blue face tattoos, a round shield and a short sword, a hilltop stronghold behind."),
("bestiary/pict-warrior-raider","portrait","A PICTISH RAIDER of Caledonia, 2nd century AD: a wiry fighter in hard leather with blue tattoos, a bow over the shoulder and an axe in hand, crouched in heather at dusk ready to ambush."),
("bestiary/hibernian-warrior-commoner","portrait","A HIBERNIAN (ancient Irish) WARRIOR, 2nd century AD: a clothed man in a linen tunic, a woollen mantle and soft leather, a large whitened wooden shield with a metal boss, a leaf-bladed thrusting spear, limewashed spiky hair. Green Irish hills."),
("bestiary/hibernian-warrior-noble","portrait","A HIBERNIAN (ancient Irish) NOBLE WARRIOR, 2nd century AD: a moustached aristocrat in a colourful embroidered tunic and mantle with a gold torc and ornate brooch, a large decorated shield, javelins and a short sword. Green Irish hills and a ringfort."),
("bestiary/mythos-placeholder","portrait","An unnamed sealed horror: a great ancient stone door set into a hillside in Britain, carved with abstract spirals, sealed with iron bands, a faint sickly green light leaking around its edges and coils of darkness pressing against it from inside. No figure, no face, no text."),
# ---- Named NPCs, chapters 13-14 (descriptions from the book, pp. 103-105, 114)
("bestiary/kertigerna-of-the-caledonii","npc","KERTIGERNA of the Caledonii, a Pictish noblewoman of 26, 2nd century AD: fair skin, a thick flowing mane of red hair, an old healed scar across one cheek, intelligent steady eyes, a fine woollen cloak with a bronze brooch. Misty Caledonian hills and a distant Roman wall."),
("bestiary/eoganan-of-the-vacomagi","npc","EOGANAN of the Vacomagi, a Caledonian explorer and guide of 30, 2nd century AD: weathered face, sharp watchful eyes, a hunter's fur cloak over leather and ring armour, a spear and a bow on his back. A wild northern coast with standing stones behind."),
("bestiary/gartnait-of-the-dumnonii","npc","GARTNAIT of the Dumnonii, a Briton raider of 32 who fled north, 2nd century AD: fierce scarred face painted with blue woad, wild hair, leather scale armour, a great axe over his shoulder, burning hatred in his eyes. Smoky dusk over heather."),
("bestiary/alpin-of-the-taexali","npc","ALPIN of the Taexali, a prosperous Caledonian merchant of 40, 2nd century AD: shrewd friendly face, neat beard, good woollen clothes with a mix of Celtic and Roman jewellery, a short sword at his belt, bales of furs and Roman amphorae behind, a grey northern harbour."),
("bestiary/auitoriga-the-druid","npc","AUITORIGA the druid, a Hibernian woman of almost forty, 2nd century AD: one vivid blue eye and one deep brown eye, flaming red hair with a single snow-white streak, long black robes, a sickle-shaped knife, frost on her shoulders. Frozen lake and bare trees in Ireland at dusk."),
("bestiary/cunovali-of-the-ebdani","npc","CUNOVALI of the Ebdani, a Hibernian prince of 20, 2nd century AD: tall and handsome, a long moustache, blonde hair stiffened with lime into a spiky mane, a gold torc, a colourful embroidered tunic and mantle, javelins in hand, a light two-horse war chariot behind on green Irish hills."),
]
