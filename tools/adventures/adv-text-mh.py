# A Mortal Harvest (Britannia and Beyond pp. 126-141), Keeper's guide paraphrased from the book.
# Gla'aki and its servants are third-party Mythos (placeholders): the guide covers the scenario's own events and
# points to the book for the entity itself.
MH_TITLE = 'A Mortal Harvest'
MH_PAGES = '126–141'
MH_CAPTION = 'A harvest-time scenario for Roman Britannia by Oscar Rios.'
MH_DESC = ('<p>A thousand Cornovii abandon their villages just before harvest and march on Viroconium, driven south by '
           'the songs of a mysterious Dark Harper. <em>Britannia and Beyond</em>, pp. 126–141.</p>'
           '<p><strong>Placeholder notice:</strong> the scenario\'s Mythos antagonist and its undead servants are '
           'third-party intellectual property. This module includes them as placeholders only; you need the book '
           '(pp. 126, 136–139, 141) to run them.</p>')
PH = ('<p><em>Placeholder: the entity and its servants are third-party Mythos material. See</em> Britannia and '
      'Beyond<em>, p. {p}, for the details this module leaves out.</em></p>')

MH_GUIDE = [
('Introduction', '126', '''
<p>Autumn, in a quiet year: the tribes are busy with their harvest. <strong>Viroconium Cornoviorum</strong> (modern
Wroxeter), a former legionary camp turned civilian town since Legio XX left, is thriving, with a new forum and a
bathhouse due in spring. Then travellers report nearly a thousand Celts moving on the town from the north. There is no
time to evacuate or bring in reinforcements. These are the <strong>Cornovii</strong>, friends of Rome; even if they pass
the town, they will collide with the <strong>Dobunni</strong>, their rivals to the south. Why leave home just before
a good harvest?</p>
<p><strong>Involving the investigators.</strong> They should be in Viroconium that morning. Problem-solvers or
officials are ordered to investigate by the prefect, <strong>Cnaeus Herius Salvian</strong>; otherwise their patron
sends them, or they volunteer.</p>
<h3>The cast</h3>
<ul>
<li><strong>Romans:</strong> Prefect Cnaeus Herius Salvian; Tulius Vitalis, his slave and scribe; Centurion Pontius
Viridio, commander of an expeditionary force (if granted).</li>
<li><strong>Britons:</strong> Alban, Judoc, Peredur and Catigern, Cornovii chieftains; Piran, Vindex and Delcan,
Dobunni chieftains ({{ref:Cornovii / Dobunni Chieftain}}); Ibor, a bitter old Dobunni; Myrna, a young Hibernian woman,
Lord Amroth's mortal companion.</li>
<li><strong>Otherworldly:</strong> {{ref:Carden, the Dark Harper}}; Del'Zelaria, handmaiden of {{ref:Queen Maranwe}};
Queen Maranwe, holder of the {{ref:Amulet of Ludd}}; Lord Amroth, her former lover.</li>
</ul>'''),
("Keeper's Information", '126–127', '''
<p>Viroconium lies between Cornovii and Dobunni land, near the future Severn valley, a centre of Mythos activity. About
ten leagues north of Cornovii territory is a crater lake the tribes shun: <strong>Cythraul Llyn</strong>, the "Lake of
the Demon". In it dwells the Mythos entity the locals call <strong>Andras Alltud</strong>, "Alien Devil"
({{ref:Gla'aki}}, placeholder).</p>
<p>For centuries it has made the people it captures into an army of undead servants ({{ref:Servant of Gla'aki}},
placeholder) that lairs in caverns near the lake. The servants last about sixty years; after that, bright light makes
them rot away completely (the <strong>Green Decay</strong>). The land around the lake is now empty, so when the servants
near that point the entity sends them out to abduct a whole village to replace them. This has happened at least three
times in two centuries, and the next "harvest" is due.</p>
<p>Two harvests ago, a hundred people of the Cornovii village of <strong>Collfarna</strong> were taken. Ninety-nine
became servants. The bard <strong>Carden</strong> did not: he rose undead but with his own mind and free will. To escape
the rot he sank himself in a peat bog for a decade, becoming a black, leathery bog mummy. His attempt to stop the last
harvest failed. This time, with the decay near and the Cornovii villages the closest targets, he has used his music to
drive the nearest clans south, out of reach. That pushes them towards the Dobunni and towards Viroconium.</p>''' + PH.format(p='126')),
('Part One: The Refugees', '127–128', '''
<h3>Meeting the prefect</h3>
<p>Herius Salvian, 42, a retired officer of Legio XX with large estates around the town, travels everywhere with his
capable slave and scribe <strong>Tulius Vitalis</strong>, through whom later meetings are arranged. He wants the
Cornovii home for the harvest and fears a war between the two tribes. He warns against heavy-handed threats: these
people are friends of Rome. His orders: find out what they are doing, why, and whether they are a threat. He pays
well, possibly in land: auxiliaries have cleared several large parcels outside town over the summer and dug four
wells (to be auctioned in spring; see <em>The Cornovii solution</em>).</p>
<h3>The Cornovii</h3>
<p>About a thousand men, women and children from half a dozen neighbouring clans, with about a hundred ox wagons and
two hundred carts, and only a week's supplies. About 450 warriors (200 mounted), mostly in hardened leather, some in
leather and rings, a few elite in mail, armed with long seaxes, hand axes, spears and bows: no match for the garrison or
the Dobunni ({{ref:Cornovii / Dobunni Warrior (Infantry)}}, {{ref:Cornovii / Dobunni Warrior (Mounted)}}). They are
camped about two miles west of town, watering their animals; visible a mile off. They are frightened and on edge but
courteous, especially to Romans, and fight back if threatened.</p>
<h3>The chieftains</h3>
<p>A tent is raised for the parley; the investigators wait on deer pelts under silent guard. Four chiefs arrive,
armed for show: <strong>Alban, Judoc, Peredur and Catigern</strong>, four of the camp's six clan chiefs. They apologise
for having nothing to offer. Some facts they give freely; others need a <strong>Persuade</strong> roll (a bonus die for
speaking Brythonic or being of Celtic blood).</p>
<p><strong>Open facts:</strong> they want no trouble and only seek to move peacefully south; they will return in
midwinter (too late to harvest: famine); their villages are unsafe because of a coming disaster (which they will not
name); they want somewhere to camp for a few weeks; they have some money and will otherwise hunt, trap, fish and forage
(and likely steal); they will not go home until the danger has passed.</p>
<p><strong>Omitted facts:</strong> a figure they call the <strong>Dark Harper</strong> has visited each village over the
last few nights, seen by more than a hundred people; he keeps to the shadows, dressed in black, playing a harp
superbly; no one has seen him clearly; his song foretold a doom of "the Walking Dead" and urged them to go at least four
Roman leagues south; he seemed friendly and concerned, and some think him a kindly sídhe lord or a ghost; the chiefs
fear for their people's winter and would go home sooner if they believed it safe.</p>
<h3>The prefect's concerns</h3>
<ul>
<li><strong>Politics:</strong> the two tribes have never got on; hotheads on both sides may use this. Salvian has only a
few hundred soldiers, too few to keep the peace.</li>
<li><strong>Folklore:</strong> Rome has provoked risings before by mocking native beliefs. Call it superstition if you
must, but not to their faces.</li>
<li><strong>Rabble-rousers:</strong> he blames the Dark Harper and wants him caught and his motives uncovered.</li>
<li><strong>The harvest:</strong> unless the Cornovii are home within two weeks, the crop fails; perhaps a third would
die before spring, more if they turn to raiding.</li>
<li><strong>Stores:</strong> their food lasts a week; then the town's emergency stores, at great cost, buy three weeks
more. Starvation within six weeks: a stopgap at best.</li>
</ul>
<p><strong>The Cornovii solution.</strong> The best temporary home is the cleared land outside town; the Cornovii gladly
accept if offered, and Salvian approves at once, dictating orders to a scribe.</p>
<p><strong>The orders.</strong> Escort the refugees to the cleared land and wait for auxiliaries to "help" organise the
camp; then go north, find the Dark Harper, disprove or prevent the disaster, and persuade the chiefs to go home.</p>'''),
('Part One: Battle Lines', '128–130', '''
<p>Returning to the camp, the investigators find about 400 Cornovii warriors lined up facing south, women and children
behind a wagon barricade, and about 600 Dobunni warriors two hundred yards away, trading insults and working themselves
up to charge. This must be settled first. Troops sent for from town arrive too late.</p>
<p><strong>The peacemaker's stand.</strong> Standing between the lines works best: neither side wants to make an enemy
of Rome, and Roman citizens on the field make talks possible. The gesture grants <strong>+5% Status</strong>.</p>
<p><strong>The Cornovii</strong> say the Dobunni arrived half an hour ago looking for a fight, and they do not know why.
An <strong>Insight</strong> roll shows this is true and that they do not want to fight. No Cornovii will cross to
parley; they expect to be seized (they are probably right).</p>
<p><strong>The Dobunni.</strong> Parleyers are not attacked. Ordinary warriors just answered a call to arms; a few (found
with a <strong>Luck</strong> roll) repeat rumours that the Cornovii are invading and have raided northern Dobunni farms
for women and cattle. A <strong>Charm, Fast Talk, Persuade, Oratory or Status</strong> roll calms them and gets the
investigators to their chiefs: <strong>Piran, Vindex and Delcan</strong>, capable warriors, angry and confused, who
assume the investigators are envoys from Viroconium. They do not want a battle at harvest time but feel bound to defend
their rights (Insight).</p>
<p><strong>The cause.</strong> A <strong>Persuade</strong> roll calms them enough to piece it together: <strong>Ibor</strong>,
of Vindex's clan, reported a Cornovii raid at dawn that took six of his cattle and said the Cornovii were moving south in
force; Vindex called on Piran and Delcan; 600 warriors gathered and arrived to find the Cornovii indeed coming south. At
Ibor's name the chiefs change (Insight): he is a bitter old man famous for hating the Cornovii, and they suspect he made
it up. They agree to negotiate.</p>
<h3>Negotiations</h3>
<p>The chiefs will not speak to each other; the investigators go back and forth (Charm, Fast Talk, Oratory, Persuade).
The Dobunni first demand the six cattle, an apology to Ibor and a pledge of no more raids. The Cornovii call Ibor a liar,
deny any raid and refuse any pledge. It emerges that Ibor's daughter married a Cornovii without his consent and died in
childbirth two years later; Ibor says her husband killed her, the widower that they did all they could. The Dobunni
come to see what Ibor has done but cannot prove it, and offer to leave peacefully if Ibor gets six cattle. The Cornovii
refuse to give anything.</p>
<p><strong>Resolutions.</strong> Six cattle from anyone ends it. Asked, the prefect hands over a purse to buy six cattle
at market, on condition that the Dobunni come no further north and the Cornovii no further south. A cleverer ploy is a
contest of bravery: put to both sides that a doom threatens the Cornovii villages and the Romans are marching north;
let each send warriors to prove who is right. This face-saving way out gives a bonus die to the Persuade roll and
yields about six rival warriors from each tribe, eager to be the ones who end the menace.</p>
<p><strong>Failure.</strong> The tribes fight for about an hour: over a hundred dead and twice that wounded on each
side. Then both withdraw, and years of raids and bloodshed follow.</p>
<p><strong>Closing.</strong> Either way, auxiliaries escort the Cornovii to the cleared land; the four wells give water
and the prefect sends supplies (and healers, and burial parties, after a battle). The mood is grim.</p>'''),
('Part Two: The Dark Harper', '130–132', '''
<p>The investigators (and any allies) head north to the four abandoned villages, east to west: <strong>Amgen Gosoda,
Braidd, Pellaf</strong> and <strong>Certh Dodi</strong>. Each held about 250 people in 1D6+6 houses and 1D3+4 farms. Not a
soul remains; livestock left behind with extra food will mostly be dead by midwinter. The people took their valuables;
anyone who loots should make an Idea roll to realise the Cornovii will trace any theft to them. Searching finds nothing.</p>
<p>To draw the Harper (an Idea roll may suggest this), the investigators must either stay in Amgen Gosoda, Braidd or
Pellaf after dark with a fire lit in a house, or stay in <strong>Certh Dodi</strong>, the westernmost and first-visited
village, where he spends most nights.</p>
<h3>Carden</h3>
<p>By day Carden hides in a hollow just outside Certh Dodi under a large stone; each night he comes out, tidies
himself and keeps watch over the village for the servants. His plan is only to follow them and warn whoever is in
their way; his better plans need help.</p>
<p>If he sees activity in a village he investigates. From the shadows, near an escape route, he sings, recites and
tells tales urging the investigators to flee the doom of the Walking Dead. He wishes no harm but will not be killed
yet. If they try to catch or attack him, he flees into the nearest woods and uses his Stealth. He fights only to avoid
capture, and if about to die pleads that he is the only one who knows the truth.</p>
<p>If they keep their distance and talk, a <strong>Persuade</strong> roll wins his trust: 1 bonus die (2 if several apply)
for speaking Brythonic, Celtic blood, deep courtesy, or explaining that they are helping the Cornovii. Then he warns
them about his appearance, keeps under his cloak, introduces himself as a bard of the old ways cursed to a living
death, and asks for a pledge of peace (harming a bard was once forbidden) and a darkened house before sunrise.</p>
<h3>Carden's story</h3>
<p>Accompanied on his harp, he tells how, a lifetime ago, just after Rome came, over a hundred shambling, half-rotted
undead surrounded Collfarna at harvest festival, killed those who resisted and beat the rest unconscious; how they
carried them to the forbidden lake, where the thing in the lake rose and made each captive one of its undead slaves;
how it failed with him, so he crawled away, died hours later and rose undead but free (see the book, p. 132, for the
entity's part). He knows bright light will end him, that the other servants know it too, and that they
took Collfarna to make replacements. Soon they will come again, which is why he drove off the nearest villages.</p>
<p>His plan so far is to keep the land near the lake empty. He wants Collfarna to be the last village taken and asks
for help. If they agree, go to Part Three.</p>
<p><strong>If Carden dies</strong> before telling his story: the Cornovii go home, Certh Dodi is taken within days, word
spreads, and the whole tribe rises against Rome. Nearly 3,000 Roman citizens and twice as many Cornovii die. No Sanity
rewards; the scenario ends in failure.</p>'''),
('Part Three: Plans and Options', '132–134', '''
<p>Carden expects the attack within days, a week at most, and offers two plans he cannot carry out alone. The
investigators may make their own; the Keeper should react flexibly.</p>
<p><strong>Plan A: the cave assault.</strong> The servants' lair is a cave system a quarter mile west of the lake. Carden
has explored part of it: it leads down to a heavy door, and intruders are detected by mirrors and sound pipes. He
proposes blocking the pipes with wet rags, beating the door guards, opening the door, and turning the mirrors to send
sunlight down into the lair. It is very dangerous: the servants are intelligent, know the lair and fight from
prepared positions. See <strong>Part Four: Lair of the Walking Dead</strong>.</p>
<p><strong>Plan B: the Amulet of Ludd.</strong> Carden located the {{ref:Amulet of Ludd}} in the Otherworld of the sídhe,
but its owner, <strong>Queen Maranwe</strong>, refused him and banished him as a cursed undead thing. He still knows the
way. He does not mention that sídhe can be cruel and resent mortals (an <strong>Occult</strong> roll knows they are
mercurial and alien). The amulet can be combined with Plan A. See <strong>The Otherworld</strong>.</p>
<p><strong>Plan C: the village ambush.</strong> Certh Dodi, closest to the lake and the lair, is the likely target. Made
to look inhabited (perhaps by the rival warriors from the contest), it draws the horde. Alone, the investigators would be
overwhelmed by ninety-nine servants; with the amulet, troops, or enough oil to burn the village, they may win.</p>
<h3>Calling in the troops</h3>
<p>Herius Salvian does not believe in the walking dead and will not weaken the town's guard without proof. With a
<strong>Hard Persuade</strong> success he hedges: bring him one of the creatures in its "accursed state" and he assigns
<strong>thirty legionaries and sixty auxiliaries</strong>. Proof is hard: a servant must be captured (snares, pits, nets,
ropes, chains, cages, even a heavy rug) and carried to town without sunlight destroying it; servants are rarely alone,
try to rescue captives, and a captive seeks the light to end itself. Carden refuses to go to Viroconium after a lifetime
of watching Rome crush his people; he will only lead the way to the caverns.</p>
<p>The force is led by <strong>Centurion Pontius Viridio</strong>: hard, humourless, calm, courteous, follows the
investigators' lead but commands his men and refuses foolish or reckless orders; a good tactician. In battle, seven
legionaries and nine auxiliaries go temporarily insane, but discipline holds and the horde is cut to pieces for the loss
of four legionaries and a dozen auxiliaries. The investigators must take part: first aid, missile support, or a place in
the line.</p>'''),
('The Otherworld', '134–136', '''
<p>Carden leads the investigators to a hilltop grove of ancient oaks, "one the Romans have not burned yet". They lie
against the oaks and listen to his harp; after a while they find themselves beyond the veil, in a mirror of the world
made paradise: brighter colours, sharper smells, sweeter air.</p>
<p>A flock of <strong>pixies</strong> flits about, lands on them, giggles, and gives directions to Queen Maranwe's hilltop
castle; a <strong>Spot Hidden</strong> roll sees half of them fly off towards it. The walk takes three pleasant hours
through a forest full of fruit, nuts, springs and animals; a <strong>Luck</strong> roll glimpses a white hart, a unicorn
and a cath-shee (a lion-like wildcat). The castle stands among rolling hills: dozens of towers, crystal windows, silk
pennants.</p>
<p><strong>The gate.</strong> Six {{ref:Sídhe Guard}}s ask names and business and, if an audience is requested, ask them to
leave their weapons in a box behind a curtain and follow; six more take their place. Forcing the gate brings twelve
guards.</p>
<h3>Queen Maranwe</h3>
<p>In a luxurious room the handmaiden <strong>Del'Zelaria</strong> serves wine, cheese, fruit and bread while three
sídhe play flute, drum and harp. The queen enters (a dozen warriors hidden by magic stay with her): red-haired, playful,
in a glittering white gown and jewelled gold tiara. The pixies warned her; Carden came the same way. She asks why they
want her father's amulet, looking over the male investigators and smiling at the one with the highest APP (if none are
male, the woman with the highest APP).</p>
<p>If they tell the truth, she explains matter-of-factly that she knows of the being in the lake, that it fell to Earth
in a fiery boulder, is wholly alien, and is not the only one of its kind in either world. Hearing this gives
<strong>+1% Cthulhu Mythos and −1 SAN</strong>. She will lend the amulet for a price.</p>
<p><strong>The bargain.</strong> The chosen investigator must be her companion at tonight's harvest ball; the others take
the amulet home now. Once used, it returns to her and the deal is done. Refuse and there is no amulet; argue too much and
she snaps her fingers: they are home, the way is closed, and Plan B fails.</p>
<p><strong>A bargain made.</strong> Del'Zelaria brings the amulet on a cushion; the others are sent home. On arrival an
<strong>Idea</strong> roll notices they feel more tired and lined, a <strong>Spot Hidden</strong> roll sees it in the others:
they have aged <strong>two years</strong> in a few hours.</p>
<h3>The Harvest Ball</h3>
<p>Del'Zelaria bathes and dresses the companion in silk. Maranwe's usual partner, <strong>Lord Amroth</strong>, is
"being foolish" with a Hibernian girl, and she wants him back. A <strong>male</strong> guest plays her adoring mortal
lover to make Amroth jealous, and should flirt with the girl, perhaps steal a kiss where Amroth can see; she gives him a
{{ref:Ring of Maranwe}} so he can talk to her. A <strong>female</strong> guest flirts with Amroth to break the pair up;
the heartbroken girl accepts Maranwe's offer to go home with the investigator and the same ring, and probably resents
the investigator for it.</p>
<p>The party, in a lantern-hung grove, is endless music, dancing, food and wine; dancers wear out their shoes and are
given new ones. A <strong>Charm, Fast Talk or Persuade</strong> roll plays the part well. Failure makes them stand out
and shames the queen: back home they are cursed with <strong>two penalty dice to Luck rolls for 1D20 days</strong>.</p>
<p>The girl, <strong>Myrna</strong>, red-haired and eighteen, either falls for the investigator or comes to despise
Amroth. By dawn Amroth and Maranwe are together again.</p>
<p><strong>After the party.</strong> The companion and Myrna arrive at the same grove three hours after the others, keeping
the ring. The companion has aged <strong>five years</strong> (apply ageing). Myrna has aged sixty: an old woman of nearly
eighty. She screams, sees her reflection in a stream, and dies of a heart attack. Witnesses lose <strong>1/1D4 SAN</strong>.</p>'''),
('Part Four: The Harvest Begins', '136–137', '''
<p>However they go about it, the investigators must eventually face the horde. Going to the lake itself is unlikely to
end well.</p>
<p><strong>The horde.</strong> Ninety-nine servants, too decayed to pass as living within fifty feet, wholly bound to their
master's will, and now vulnerable to the Green Decay.</p>
<p><strong>On the move.</strong> About twenty in newer cloaks and boots scout ahead. They travel by night and conceal their
approach (see the book, p. 136). Each carries an empty sack, a hammer, sickle or small axe
for breaking barriers, and six lengths of rope for captives.</p>
<p><strong>Attacking a village.</strong> They surround a place where people are, conceal their approach and move in, beating
people unconscious; victims are stored and guarded nearby until the attack ends. Targets range from a farm to a small
village. Those who fight back, especially anyone who destroys a servant, may be killed instead.</p>''' + PH.format(p='136')),
('Part Four: Lair of the Walking Dead', '137–138', '''
<p>The servants spend most of their time in their underground temple: a cave mouth on a wooded hillside, then four steep
stairways and two spiral stairs cut in the rock down several hundred feet into natural caverns, dug over centuries.</p>
<p><strong>The tubes.</strong> Sound pipes with funnels link the upper guardroom, the lower guardroom and the temple.
Each funnel has a bell with a rope on its clapper. A loud disturbance is heard in the linked rooms 20% of the time, a
rung bell 70%; halved (10% and 35%) between the upper guardroom and the temple. Blocking the funnel by the bell (wet rags,
balls of wax) stops it.</p>
<p><strong>The mirrors.</strong> Twenty polished metal mirrors (about 20 lb each, hung on spikes) reflect from the entrance
down to the temple doors. The complex is completely dark; any artificial light that enters alerts creatures near any of
the mirrors 50% of the time.</p>
<p><strong>Upper guardroom.</strong> Six to twelve servants (more if they know they are being hunted), in heavy cloaks
against sunlight; they warn the level below.</p>
<p><strong>Lower guardroom.</strong> Eight to sixteen servants stand against the walls under soil-caked cloaks (hidden 50% of
the time). They surround intruders and cut off the way back, and ring the bell to warn the temple.</p>
<p><strong>The temple.</strong> A stout oak door, openable only from inside, with a closable spy slot, guarded by nine to
eighteen servants. Forcing it: opposed STR against STR 200, or 60 damage. The slot: opposed STR against STR 50, or 20
damage, and an activated amulet can be dropped through. Inside are the other 53 to 76 servants (all except guards, unless
the horde is out), six huge pillars and five statues of the entity, 15 to 20 feet tall. A filthy tapestry on the east wall
hides a passage.</p>
<p><strong>The passage.</strong> About a mile, fairly straight, to a soil-covered trapdoor (opposed STR against STR 20) on
the misty shore of Cythraul Llyn.</p>
<h3>Inflicting the Green Decay</h3>
<p>Speed and silence matter: a fully alerted lair can swamp the investigators with nearly a hundred servants. The amulet
(or reflected sunlight) must be used in the temple to catch the bulk of the horde, and it lasts only minutes: too early
is a disaster. If the temple is warned, the servants escape down the passage to the lake, and the
investigators find it empty.</p>
<p>To surprise them, the investigators must reach the temple quickly and quietly and open the door (or use the slot) in
<strong>under three rounds</strong>. Then the light cripples many at once and dooms the rest, ending the harvest and the
threat to the Cornovii and Viroconium.</p>'''),
('Cythraul Llyn', '138–139', '''
<p>A crater lake made by a meteor that slowly filled with water. Mist often rises from it. Legends call it evil because
so many people vanish nearby; no one lives within miles. Its name means "Lake of the Demon". If the servants are driven
from their lair or bring home a new crop of victims, they come here.</p>
<p>The locals' name for the thing in the lake, Andras Alltud ("Alien Devil"), suggests whoever named it knew it came
with the meteor. The scenario's encounter with it, and the risks of camping near the lake or fighting it, are
third-party material: see the book and {{ref:Gla'aki}}.</p>''' + PH.format(p='138–139')),
('Rewards and Repercussions', '139', '''
<p>Once the servants are destroyed, the Cornovii are safe. They believe it only if they see it, so Carden makes a final
appearance, spreading word that the Walking Dead were destroyed by noble heroes: <strong>+5% Status</strong> to the
investigators. The Cornovii go home, bring in the harvest and winter well. If Cornovii and Dobunni warriors fought side
by side, the tribes begin a path to friendship. Herius Salvian pays the agreed reward.</p>
<p><strong>Carden's last night.</strong> He asks them to meet him at twilight on a sacred hilltop and sings, recites and
tells secrets all night: <strong>+10% Occult, +10% Other Kingdoms (Caledonia), +10% Other Kingdoms (Hibernia), +5%
Cthulhu Mythos</strong>. His last song, <em>The Tale of the Mortal Harvest</em>, about their deeds, is burned into their
memories for life and restores <strong>3D6 Luck</strong>.</p>
<p><strong>Parting gifts.</strong> At dawn he embraces each investigator and gives: his {{ref:Carden's Harp}} to the one with
the highest DEX (or any musical skill); his {{ref:Carden's Short Sword}} to another, the best with a sword; and a
{{ref:Silver Chalice}} to the kindest or most generous. The Keeper may add gifts for a larger group. Then he sends them away,
saying some journeys are made alone, takes off his cloak and lets the sunrise end him.</p>
<h3>Sanity rewards</h3>
<ul>
<li>Preventing a battle between the Cornovii and Dobunni: <strong>+1D3 SAN</strong>.</li>
<li>Destroying the servants: <strong>+1D10 SAN</strong>.</li>
<li>Returning the Cornovii to their lands in time for the harvest: <strong>+1D3 SAN</strong>.</li>
<li>Helping Carden find a peaceful end: <strong>+1D3 SAN</strong>.</li>
</ul>
<h3>Other effects in the scenario</h3>
<ul>
<li>The peacemaker's stand: +5% Status (p. 129).</li>
<li>Maranwe's explanation: +1% Cthulhu Mythos, −1 SAN (p. 135).</li>
<li>The Otherworld: those who return with the amulet age 2 years; the ball guest ages 5 (p. 135–136).</li>
<li>Failing to play a part at the ball: two penalty dice to Luck rolls for 1D20 days (p. 136).</li>
<li>Seeing Myrna die: 1/1D4 SAN (p. 136).</li>
<li>Carden killed before telling his story: no Sanity rewards, failure (p. 132).</li>
</ul>'''),
]

MH_CAST = [
    ('Prefect Cnaeus Herius Salvian', '126–128, 133', 'Administrator of Viroconium; 42, retired officer of Legio XX, '
     'large landowner. Wants peace and the Cornovii home for the harvest; sceptical of the supernatural.'),
    ('Tulius Vitalis', '126–127', "The prefect's slave and scribe; capable and intelligent. Arranges meetings."),
    ('Centurion Pontius Viridio', '126, 134', 'Commands the expeditionary force (30 legionaries, 60 auxiliaries) if granted. '
     'Hard, humourless, calm and professional.'),
    ('Alban, Judoc, Peredur and Catigern', '126–127', 'Cornovii clan chieftains. Use the Cornovii / Dobunni Chieftain actor.'),
    ('Piran, Vindex and Delcan', '126, 129', 'Dobunni clan chieftains. Use the Cornovii / Dobunni Chieftain actor.'),
    ('Ibor', '126, 129–130', 'A bitter old Dobunni of Vindex\'s clan who started the crisis with a false raid story.'),
    ('Myrna', '126, 135–136', 'A young red-haired Hibernian woman, Lord Amroth\'s mortal companion in the Otherworld.'),
    ("Del'Zelaria", '126, 135', "Queen Maranwe's sídhe handmaiden."),
    ('Lord Amroth', '126, 135–136', "A sídhe lord, Queen Maranwe's former lover."),
]

MH_ITEMS = [
    ('Amulet of Ludd', '135', 'A sídhe amulet holding the power of the sun, the property of Queen Maranwe (once her '
     'father\'s). <strong>Activation:</strong> a mental command while touching it. It fills a quarter-mile radius, '
     'centred on the amulet and moving with it, with light equal to the noonday summer sun. The light lasts ten '
     'minutes, then dims rapidly and ends in about two minutes. Then the amulet vanishes and returns to Maranwe in the '
     'Otherworld. Its light triggers the Green Decay in the lake entity\'s undead servants.'),
    ('Ring of Maranwe', '135–136', 'A silver ring. The wearer speaks and understands any human language at '
     '<strong>85%</strong>, and spoken Mythos languages at <strong>35%</strong>. It gives no ability to read, only the '
     'spoken word. The ball guest may keep it.'),
    ("Carden's Harp", '139', 'A beautiful Celtic half harp, worth 2,000 sesterces. Carden gives it to the investigator with '
     'the highest DEX, or one who plays an instrument: "Learn to play her."'),
    ("Carden's Short Sword", '131, 139', 'A Celtic short sword with a beautiful anthropomorphic hilt, handed down from '
     'Carden\'s father and grandfather. Given to the investigator most skilled with a sword. Carden fights with it as a '
     'seax (1D4+2+DB).'),
    ('Silver Chalice', '139', 'A gift Carden received for performing at a beautiful queen\'s wedding in his mortal life; he '
     'drank from it once a year since, in memory of that day. Given to the kindest or most generous investigator.'),
]

MH_SCENES = [
    ('Viroconium and the Refugee Camp', 'Part One: The Refugees'),
    ('The Battle Lines', 'Part One: Battle Lines'),
    ('Certh Dodi', 'Part Two: The Dark Harper'),
    ("The Otherworld: Maranwe's Castle", 'The Otherworld'),
    ('Lair of the Walking Dead', 'Part Four: Lair of the Walking Dead'),
    ('Cythraul Llyn', 'Cythraul Llyn'),
]
