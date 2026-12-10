# Britannia and Beyond pp. 23-29: Chapter 4, Geography, Economy & Trade. Tables read from renders r-25..r-31.
def _t(head, rows):
    h = ''.join(f'<th>{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'

_rivers = [('Sabrina (Severn)', 220, 354), ('Tamesis (Thames)', 215, 346), ('Trivona (Trent)', 195, 314),
    ('Great Ouse', 143, 230), ('Wye', 134, 215), ('Ure', 129, 208), ('Nen (Nene)', 100, 160), ('Avon', 96, 154),
    ('Ituna (Eden)', 90, 145), ('Tina (Tyne)', 73, 117), ('Mersey', 70, 113), ('Tees', 70, 113), ('Exe', 60, 97)]
_lakes = [('Windermere', 6, 16), ('Ullswater', 3, 10), ('Derwentwater', 2, 5), ('Bassenthwaite', 2, 5),
    ('Llyn Tegid', 2, 5), ('Llangorse', 1, 2.5), ('Llyn Cowlyd', 0.5, 1.3), ('Llyn Padarn', 0.4, 1)]
_peaks = [('Snowdon', '3,560', '1,085'), ('Crib y Ddysgl', '3,496', '1,066'), ('Carnedd Llewelyn', '3,491', '1,064'),
    ('Carnedd Dafydd', '3,425', '1,044'), ('Glyder Fawr', '3,284', '1,001'), ('Glyder Fach', '3,262', 994),
    ('Scafell Pike', '3,209', 978), ('Helvellyn', '3,114', 949), ('Cross Fell', '2,930', 893)]
_bays = [('Cardigan Bay', '1,600', '4,144'), ('Lyme Bay', 312, 808), ('Ramsey Bay', 216, 559), ('Moricambe', 120, 311),
    ('Metaris Aestuarium (The Wash)', 100, 259)]
_isles = [('Monapia / Manavia Insula', 355, 919), ('Ynys Môn', 276, 715), ('Vectis', 147, 381),
    ('Isle of Sheppey', 58, 150), ('Hayling Island', 17, 44), ('Foulness Island', 16, 41)]
_south = [
    ('Aquae Sulis NE', 'Corinium (36 mi / 58 km)', 'Veronae, Lindum Colonia'),
    ('Aquae Sulis E', 'Calleva (78 mi / 126 km)', 'Londinium, Portus Dubris'),
    ('Aquae Sulis SW', 'Isca Dumnoniorum (102 mi / 164 km)', ''),
    ('Calleva NW', 'Corinium (59 mi / 95 km)', 'Veronae'),
    ('Calleva E', 'Londinium (50 mi / 80 km)', 'Portus Dubris'),
    ('Calleva S', 'Venta Belgarum (27 mi / 43 km)', 'Noviomagus Reginorum'),
    ('Calleva SW', 'Durnovaria (88 mi / 143 km)', 'Isca Dumnoniorum'),
    ('Calleva W', 'Aquae Sulis (78 mi / 126 km)', ''),
    ('Londinium N', 'Lindum Colonia (143 mi / 230 km)', "Eboracum, Isurium, Cataractonium, Hadrian's Wall"),
    ('Londinium NE', 'Camulodunum (67 mi / 108 km)', 'Venta Icenorum'),
    ('Londinium NW', 'Verulamium (25 mi / 40 km)', 'Veronae, Letocetum, Viroconium, Deva, Segontium'),
    ('Londinium S', 'Noviomagus Reginorum (81 mi / 130 km)', ''),
    ('Londinium SE', 'Durovernum Cantiacorum (62 mi / 100 km)', 'Rutupiae, Portus Dubris'),
    ('Londinium W', 'Calleva (50 mi / 80 km)', 'Durnovaria, Isca Dumnoniorum, Aquae Sulis, Corinium, Glevum, Isca Augusta')]
_north = [
    ('Deva NE', 'Mancunium (40 mi / 64 km)', 'Eboracum'),
    ('Deva SE', 'Viroconium (50 mi / 80 km)', 'Letocetum, Veronis, Londinium'),
    ('Deva W', 'Segontium (68 mi / 109 km)', ''),
    ('Eboracum N', 'Isurium (17 mi / 27 km)', "Luguvalium, Cataractonium, Hadrian's Wall"),
    ('Eboracum S', 'Lindum Colonia (80 mi / 129 km)', 'Londinium'),
    ('Eboracum SE', 'Mancunium (72 mi / 116 km)', 'Deva'),
    ('Lindum Colonia N', 'Eboracum (80 mi / 129 km)', "Luguvalium, Isurium, Cataractonium, Hadrian's Wall"),
    ('Lindum Colonia S', 'Londinium (143 mi / 230 km)', ''),
    ('Lindum Colonia SW', 'Veronis (130 mi / 209 km)', 'Corinium'),
    ('Veronae N', 'Lindum Colonia (130 mi / 209 km)', ''),
    ('Veronae SE', 'Londinium (75 mi / 121 km)', 'Portus Dubris'),
    ('Veronae SW', 'Corinium (65 mi / 105 km)', 'Aquae Sulis, Isca Dumnoniorum'),
    ('Veronae W', 'Viroconium (40 mi / 64 km)', 'Letocetum, Deva'),
    ('Viroconium N', 'Deva (50 mi / 80 km)', 'Segontium'),
    ('Viroconium E', 'Letocetum (28 mi / 45 km)', 'Veronis, Londinium'),
    ('Viroconium SW', 'Isca Augusta (94 mi / 151 km)', 'Moridunum')]

J.append(('Geography, Economy & Trade', 'cgbCfCJoPFtGcHk6', [
('Britannia at a glance', '23', '''
<p>Britain and Hibernia form a large archipelago. The misty isles off western and northern Caledonia, and northern
Hibernia, are still largely unknown to Rome, which is content to exploit the known mainland.</p>
<ul>
<li><strong>Total area:</strong> c. 60,000 sq mi / c. 155,400 sq km.</li>
<li><strong>Population:</strong> c. 2,600,000.</li>
<li><strong>Terrain:</strong> rugged hills and low mountains in the north, low hills in the middle, rolling hills and plains
in the south; heavily forested except in the south.</li>
<li><strong>Longest river:</strong> the Sabrina (Severn), 220 mi / 354 km.</li>
<li><strong>Largest lake:</strong> Windermere, 6 sq mi / 15.5 sq km (the lake table gives 16 sq km).</li>
<li><strong>Deepest lake:</strong> Wast Water, 249 ft / 76 m.</li>
<li><strong>Largest mountain range:</strong> the Pennines, c. 19,000 sq mi / c. 49,210 sq km, much of north Britannia.</li>
<li><strong>Highest peak:</strong> Snowdon in Valentia (north Wales), 3,560 ft / 1,085 m.</li>
<li><strong>Largest island:</strong> Monapia or Manavia Insula (Isle of Man), 355 sq mi / 919 sq km.</li>
<li><strong>Largest bay:</strong> Cardigan Bay, 1,600 sq mi / 4,144 sq km.</li>
</ul>
<p><em>The chapter's story: on a wet road the travellers watch an export caravan pass, with fleeces, long-horned cattle,
painted pottery and lumber, and at its rear a line of chained captives, women, and a cage of children bound for the
slave markets.</em></p>'''),
('Major geographical features', '25', '<h3>Rivers</h3>' + _t(['Name', 'Miles', 'Kilometres'], _rivers)
 + '<h3>Lakes</h3>' + _t(['Name', 'Sq miles', 'Sq km'], _lakes)
 + '<h3>Peaks</h3>' + _t(['Name', 'Feet', 'Metres'], _peaks)
 + '<h3>Bays</h3>' + _t(['Name', 'Sq miles', 'Sq km'], _bays)
 + '<h3>Islands</h3>' + _t(['Name', 'Sq miles', 'Sq km'], _isles) + '''
<p>Britannia is small (just under 60,000 sq mi) but rich, and only 21 mi / 34 km from Gaul. The south is fertile plain and
low chalk hills broken by thick forest; the eastern fens are drained for farmland; the western hills hold tin and other
metals; the northern uplands mix farming and mining. Forests teem with game and rivers with fish.</p>'''),
('Climate', '25–26', '''
<p>To a Roman, Britannia is gloomy, stormy, foggy and dreary, a storm-tossed island in Oceanus. Rain, mist and fog hide
the land, blur judgement and cost time; the weather favours whoever lives in the shadows, brigands or things older than
history. It is a climate made for the Shadow War.</p>
<ul>
<li><strong>Spring</strong> (March–May): cool and calm; snow possible in March. Warmer days bring downpours and
thunderstorms.</li>
<li><strong>Summer</strong> (June–August): warmest and sometimes sunniest; near-daily storms between sunny spells, very
heavy rain in the south, east and north; heatwaves of up to a week.</li>
<li><strong>Autumn</strong> (September–November): the most unsettled; weather changes by the hour and cannot be
predicted, broken by odd summery spells of a week or more.</li>
<li><strong>Winter</strong> (December–February): windy, wet, cold and cloudy; the wettest season. Snow is unusual
(commoner in Caledonia), but sudden blizzards can last days, especially in the north. Morning frosts and icy fogs.</li>
</ul>
<p><strong>Temperatures:</strong> summer highs near 30 °C / 86 °F in the south and Londinium, only 20 °C / 68 °F in the
far northern isles; winter lows of −10 °C / 14 °F in the south and −20 °C / −4 °F in the far north. The south and
Hadrian's Wall differ by about 6–8 degrees, and the south is sunnier.</p>
<p><strong>Severe weather:</strong> gales, cyclones and rarely hurricanes bring floods to low ground (especially the
south), flash floods near fast rivers and coastal mudslides; summer droughts are rare. Long extremes are unusual, but the
Keeper is encouraged to play up the weather for mood, drama and suspense.</p>'''),
('Travel and trade routes', '26–27', '''
<p>Before 43 A.D., trade moved by sea, river and winding Iron Age tracks; goods went by pony or ox-cart, slowly. Rome
built roads at once to move troops, messages and supplies, linking camps, depots and the empire. Over the occupation
more than 7,500 mi / 12,070 km of road are laid; legionaries and auxiliaries do the work under military engineers, and
there is always another project.</p>
<p><strong>Construction:</strong> layered stone and gravel form a raised bank (<em>agger</em>) with canted sides and
wide drainage ditches, topped with compacted gravel. A milestone marks every mile; the longest ways have up to 400. The
full width with ditches (used by walkers and animals when troops or caravans fill the road) is 20–40 ft / 6–12 m. Southern
roads are wider and better; frontier roads are rough, the worst a gravel agger barely 5 ft wide.</p>
<p><strong>The great roads</strong> of the period:</p>
<ul>
<li><strong>Watling Street</strong>, from Rutupiae (Richborough, Kent) to Viroconium Cornoviorum (Wroxeter), the artery
from the Thames and Londinium to the north-west; site of the battle that ended Boudicca's revolt.</li>
<li><strong>Fosse Way</strong>, from Lindum Colonia (Lincoln) to Isca Dumnoniorum (Exeter), an almost perfectly straight
200 mi / 322 km.</li>
<li><strong>Ermine Street</strong>, the longest, over 400 mi / 644 km, from Londinium through Eboracum (York) to Hadrian's
Wall and southern Caledonia.</li>
</ul>
<p>The book's road map (p. 26) also shows Stane Street, Dere Street, Akeman Street and the Portway.</p>
<p>Journeys of days or weeks now take a fraction of the time, opening trade and social and political ties between
tribes. Rebels use the roads too, so forts and fortlets guard the main ones. Once roads reach the ports, Britannia's
lumber, metals, livestock, horses, dogs and slaves flow out and Roman luxuries flow in.</p>
<p><strong>Roadside towns.</strong> Military resupply stations every 10–12 miles serve the legions and the <em>cursus
publicus</em> (imperial post). They grow into villages with <em>mansiones</em> (inns, taverns and brothels), smiths,
cartwrights, merchants and entertainers.</p>
<p><strong>By sea and river.</strong> Water is still cheaper for bulk goods, and boat plus road is often best for troops.
Canals extend river traffic and ports gain new docks. The only way to Rome is by ship; sailors, pilots and harbour
masters matter as much as legions.</p>'''),
('Destinations and distances', '27–28', '''
<p>Distances on the main routes. "For" is the first stop on that road; "Onto" lists places further along it.
Names are as printed (the book uses both Veronae and Veronis).</p>
<h3>South Britannia</h3>''' + _t(['Road departing', 'For', 'Onto'], _south)
 + '<h3>North Britannia</h3>' + _t(['Road departing', 'For', 'Onto'], _north)),
('The economy', '28–29', '''
<p>Rome invaded mainly to exploit Britain's resources. Celtic tribes had long grown rich exporting metals (above all
lead, silver, copper and tin), grain, livestock and hunting dogs to the continent, so Rome knew what it would gain, and
its hopes were soon exceeded.</p>
<h3>Primary exports and imports</h3>
<table><thead><tr><th>Industry</th><th>Exports</th><th>Imports</th></tr></thead><tbody>
<tr><td>Agriculture</td><td>Grain (esp. wheat, barley), livestock (esp. cattle, pigs, sheep), oysters, shellfish</td><td>Fruit (esp. cherries, dates, figs, lemons, grapes, plums), olives, spices, vegetables (esp. asparagus, cabbages, celery, cucumbers, onions, peas)</td></tr>
<tr><td>Arts / crafts</td><td>Art, jewellery, pottery</td><td>Art, glass, ivory, jewellery, literature, pottery</td></tr>
<tr><td>Forestry and wildlife</td><td>Dogs, fish, lumber (esp. oak and pine), wild boar</td><td>Pheasants, swans</td></tr>
<tr><td>Labour</td><td>Gladiators, slaves</td><td>Skilled labour</td></tr>
<tr><td>Manufacturing</td><td>Clothing (esp. woollen), leather, pewter, raw textiles</td><td>Arms and armour, coinage, olive oil, papyrus, salted fish, wine</td></tr>
<tr><td>Mining</td><td>Metals (esp. copper, gold, iron, lead, silver, tin), quarried rock (esp. chalk, flint, limestone, sandstone, slate), salt</td><td>Asbestos, marble, precious gems</td></tr>
</tbody></table>
<p>The procurator runs the economy: markets, trade policy, banks and credit, with silver coin and market prices. Like the
empire's, the economy suffers inflation and slumps with each emperor's whims, yet it flourishes. Romans in Britain grow
richer every year, more than elsewhere; senators, patricians and merchants often leave very wealthy. Romano-Celts gain
less, Celts least, but even they live better.</p>
<h3>Banking and taxation</h3>
<p>There is no provincial bank; the imperial one mostly moves military funds. Banking and lending go through an
<em>argentarius</em> (often a merchant turned banker) or a rich patron lending from their own fortune, unregulated and
uninsured.</p>
<p>Taxes: civic (poll and land), income or business, and travel and transport (at ports and borders). The system is
convoluted and impossible to dispute. Most pay 2–5% of their yearly income; rates drop to ease relations or soar in time
of war. Governors short of money often invent claims against rich Romano-Celts, or even Roman elites, to clear provincial
or personal debts.</p>'''),
('Commodities, coinage and alcohol', '29', '''
<p>Goods leave daily through Londinium, Rutupiae (Richborough) and Portus Dubris (Dover) for Gaul and the empire.
Exports far outweigh imports, which are mostly luxuries and food for Romans, soldiers and the Romanising elite. Oak and pine
go to shipyards and forts, livestock to slaughterhouses, grain to granaries, cloth to clothe soldiers and citizens; hunting
dogs and Celtic slaves serve legions and households.</p>
<p><strong>Mines</strong> matter most. Gold and silver add wealth, but lead is the most sought-after metal (pipes, baths,
and minting coins). Copper and tin make bronze and pewter; iron has many domestic and military uses, especially arms and
armour. Celtic jewellery with its interlaced knotwork is prized across the empire; Celtic slaves, and a few gladiators,
reach Carthage, Athens and Antioch.</p>
<h3>Coinage of Britannia</h3>
<p>Britannia uses the same currency as the rest of the empire.</p>
<table><thead><tr><th>Coin</th><th>Value</th></tr></thead><tbody>
<tr><td>Aureus (gold; pl. aurei)</td><td>100 sestertii</td></tr>
<tr><td>Denarius (silver; pl. denarii)</td><td>4 sestertii</td></tr>
<tr><td>Sestertius (brass; pl. sestertii)</td><td>1 sestertius</td></tr>
<tr><td>Dupondius (middle brass; pl. dupondii)</td><td>½ sestertius</td></tr>
<tr><td>As (low brass; pl. asses)</td><td>¼ sestertius</td></tr>
</tbody></table>
<h3>Alcohol</h3>
<p>After oak and pine, apples, wheat and hops are the most prized plants, for drink. Grapes are not native, so Britons
brew ale and cider, and mead from diluted honey is very popular; all have cooking and medicinal uses. Drink that has gone
off is spiced with pepper, black myrtle or wormwood, which leads to new drinks from other fruit and vegetables and to
dried fruit in brewing. Wine never goes out of fashion.</p>'''),
]))
