#!/usr/bin/env python3
"""Rebuild the two Britannia & Beyond Adventure packs, one Adventure document each (PLAN.md, Codex-approved).
Usage: python3 -I adv-build.py <britanniaModuleDir> <invictusModuleDir>
"""
import glob, hashlib, json, os, re, shutil, sys

S = os.path.dirname(os.path.abspath(__file__))
MOD, INV = sys.argv[1], sys.argv[2]
MID = 'coc7-britannia-beyond'
BOOK = 'Britannia and Beyond'
STATS = {"compendiumSource": None, "duplicateSource": None, "coreVersion": "13", "systemId": "CoC7",
         "systemVersion": "9.2", "createdTime": None, "modifiedTime": None, "lastModifiedBy": None}
B62 = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
for f in ('adv-book.py', 'adv-text-ld.py', 'adv-text-mh.py'):
    exec(open(os.path.join(S, f)).read())
MAP = f'modules/{MID}/assets/scenes/placeholder-map.webp'
PLACEHOLDER_IMG = f'modules/{MID}/assets/art/bestiary/mythos-placeholder.webp'
NPC_IMG, CREATURE_IMG, ITEM_IMG = 'icons/svg/mystery-man.svg', 'icons/svg/terror.svg', 'icons/svg/item-bag.svg'


def fid(key):
    n = int(hashlib.sha1(('britannia-adventure:' + key).encode()).hexdigest(), 16)
    return ''.join(B62[(n >> (6 * i)) % 62] for i in range(16))


def kebab(s):
    s = s.replace('í', 'i').replace('Í', 'I').replace('ó', 'o')
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def p(text):
    return f'<p>{text}</p>'


def norm_db(x):
    return {'0': '0', '': '0', '+0': '0'}.get(str(x), str(x))


KR_ROWS = [(64, '-2', -2), (84, '-1', -1), (124, '0', 0), (164, '+1D4', 1), (204, '+1D6', 2), (284, '+2D6', 3), (364, '+3D6', 4),
           (444, '+4D6', 5), (524, '+5D6', 6)]


def kr_db(total):
    for top, db, build in KR_ROWS:
        if total <= top:
            return db, build
    extra = -(-(total - 524) // 80)
    return f'+{5 + extra}D6', 6 + extra


SKILL_IMG = {}
for f in glob.glob(os.path.join(INV, 'packs', 'skills', '_source', '*.json')):
    d = json.load(open(f))
    SKILL_IMG[d['flags']['CoC7']['cocidFlag']['id']] = d['img']


def embedded(aid, name, typ, img, system, cid, sort):
    return {'_id': fid(aid + ':' + cid + ':' + name), 'name': name, 'type': typ, 'img': img, 'system': system,
            'effects': [], 'folder': None, 'sort': sort, 'ownership': {'default': 0}, '_stats': dict(STATS),
            'flags': {'CoC7': {'cocidFlag': {'id': cid, 'lang': 'en', 'priority': 1, 'eras': {'invictus': True}}}}}


def skill(aid, full, value, sort, extra_props=None):
    m = re.fullmatch(r'(.+?) \((.+)\)', full)
    spec, sname = (m[1], m[2]) if m else ('', full)
    props = {'special': bool(m)}
    props.update(extra_props or {})
    sysk = {'skillName': sname, 'specialization': spec, 'description': {'value': '', 'keeper': ''}, 'base': str(value),
            'adjustments': {'base': value, 'personal': 0, 'occupation': 0, 'archetype': 0, 'experiencePackage': 0, 'experience': 0},
            'properties': props}
    cid = 'i.skill.' + kebab(full)
    img = SKILL_IMG.get(cid) or ('systems/CoC7/assets/game-icons/lorc/pocket-bow.svg' if (extra_props or {}).get('ranged')
                                 else 'systems/CoC7/assets/game-icons/lorc/sword-clash.svg' if (extra_props or {}).get('fighting')
                                 else 'icons/svg/item-bag.svg')
    return embedded(aid, full, 'skill', img, sysk, cid, sort)


MISMATCH, ERRATA = [], []


def build_actor(adv, name, e, folder, sort):
    """Same rules as the bestiary build (bb-build.py)."""
    aid = fid(f'{adv}:actor:{name}')
    typ = e.get('actor_type', 'creature')
    img = NPC_IMG if typ == 'npc' else CREATURE_IMG
    d = {'_id': aid, 'name': name, 'type': typ, 'img': img,
         'prototypeToken': {'name': name, 'displayName': 20, 'actorLink': False, 'texture': {'src': img},
                            'disposition': 0 if typ == 'npc' else -1, 'displayBars': 20,
                            'bar1': {'attribute': 'attribs.hp'}, 'bar2': {'attribute': 'attribs.mp'}},
         'effects': [], 'folder': folder, 'sort': sort, 'ownership': {'default': 0}, '_stats': dict(STATS),
         'flags': {MID: {'adventure': adv, 'bookPage': e['page']}}}
    ch = {k: {'value': None, 'formula': ''} for k in ('str', 'con', 'siz', 'dex', 'app', 'int', 'pow', 'edu')}
    for k, (v, f) in e['chars'].items():
        ch[k] = {'value': v, 'formula': f.replace('×', '*') if f else ''}
    mv = e['move']
    s = {'characteristics': ch,
         'attribs': {'hp': {'value': e['hp'], 'max': e['hp'], 'auto': False}, 'mp': {'value': e['mp'], 'max': e['mp'], 'auto': False},
                     'mov': {'value': mv['walk'], 'type': 'walk', 'auto': False},
                     'db': {'value': norm_db(e['db']), 'auto': False}, 'build': {'value': e['build'], 'auto': False},
                     'armor': {'notes': bool(e['armor_note']), 'value': None}},
         'special': {'sanLoss': {'checkPassed': e['san'][0], 'checkFailled': e['san'][1]}, 'attacksPerRound': str(e['apr']),
                     'movement': []},
         'infos': {'type': e['type'], 'occupation': '', 'organization': '', 'age': str(e['age'] or '')},
         'biography': {'personalDescription': {'value': p(e['desc']) + ''.join(p(f'<strong>{n}:</strong> {t}') for n, t in e['powers'])}}}
    if e.get('luck'):
        s['attribs']['lck'] = {'value': e['luck']}
    if e.get('san_value') is not None:
        s['attribs']['san'] = {'value': e['san_value'], 'max': 99, 'auto': False}
    keeper = [f'<strong>Source:</strong> {BOOK}, p. {e["page"]}.']
    for key, label in (('chars_note', 'Characteristics'), ('apr_note', 'Attacks per round'), ('armor_note', 'Armour'),
                       ('spells', 'Spells'), ('san_note', 'Sanity loss')):
        if e.get(key):
            keeper.append(f'<strong>{label}:</strong> {e[key]}')
    for a in e['attacks']:
        if a[6]:
            keeper.append(f'<strong>{a[0]}:</strong> {a[6]}')
    errata = list(e.get('errata', []))
    for k, (v, f) in e['chars'].items():
        m = re.fullmatch(r'\(?([0-9]+)D([0-9]+)(?:\+([0-9]+))?\)?\*([0-9]+)', f or '')
        if m and v is not None:
            avg = (int(m[1]) * (int(m[2]) + 1) / 2 + int(m[3] or 0)) * int(m[4])
            if abs(avg - v) > 10:
                errata.append(f'{k.upper()} average is printed {v}, but the roll averages {avg:g}. Kept as printed.')
    c = e['chars']
    kdb, kb = kr_db(c['str'][0] + c['siz'][0])
    if norm_db(kdb) != norm_db(e['db']) or kb != e['build']:
        errata.append(f'DB/Build printed {e["db"]}, {e["build"]}; the Keeper Rulebook table gives {kdb}, {kb} for STR+SIZ {c["str"][0] + c["siz"][0]}.')
        MISMATCH.append(name)
    hp_calc = (c['con'][0] + c['siz'][0]) // 10
    if hp_calc != e['hp']:
        errata.append(f'Hit points printed {e["hp"]}; (CON+SIZ)/10 gives {hp_calc}. Kept as printed.')
    if c.get('pow') and c['pow'][0] // 5 != e['mp']:
        errata.append(f'Magic points printed {e["mp"]}; POW/5 gives {c["pow"][0] // 5}. Kept as printed.')
    if errata:
        keeper.append('<strong>Printed values:</strong> ' + ' '.join(errata))
        ERRATA.extend((name, x) for x in errata)
    s['description'] = {'keeper': ''.join(p(k) for k in keeper)}
    d['system'] = s
    items, isort = [], 100000
    if e['dodge'] is not None:
        items.append(skill(aid, 'Dodge', e['dodge'], isort)); isort += 1000
    for sk, v in e['skills'].items():
        items.append(skill(aid, sk, v, isort)); isort += 1000
    for an, sk, pct, dmg, addb, rngd, note in e['attacks']:
        if not any(i['name'] == sk for i in items):
            items.append(skill(aid, sk, pct, isort, {'ranged': True} if rngd else {'fighting': True})); isort += 1000
        if dmg is None:
            continue
        sysw = {'description': {'value': p(note) if note else '', 'keeper': ''},
                'skill': {'main': {'name': sk, 'id': next(i['_id'] for i in items if i['name'] == sk)}, 'alternativ': {'name': '', 'id': ''}},
                'range': {'normal': {'value': '0', 'damage': dmg}, 'long': {'value': '0', 'damage': ''}, 'extreme': {'value': '0', 'damage': ''}},
                'properties': {'rngd': rngd, 'thrown': 'thrown' in an.lower(), 'impl': False, 'rare': False,
                               'ahdb': 'half DB' in note, 'addb': addb and 'half DB' not in note},
                'usesPerRound': {'normal': '1', 'max': '1' if rngd else None, 'burst': None},
                'bullets': 1 if rngd else None, 'ammo': 1 if rngd else 0, 'malfunction': None, 'blastRadius': None, 'price': {}}
        items.append(embedded(aid, an, 'weapon', 'icons/svg/sword.svg', sysw, 'i.weapon.' + kebab(adv + '-' + name + '-' + an), isort)); isort += 1000
    d['items'] = items
    return d


def placeholder_actor(adv, name, page, folder, sort):
    aid = fid(f'{adv}:actor:{name}')
    return {'_id': aid, 'name': name, 'type': 'creature', 'img': PLACEHOLDER_IMG,
            'prototypeToken': {'name': name, 'displayName': 20, 'actorLink': False, 'texture': {'src': PLACEHOLDER_IMG},
                               'disposition': -1, 'displayBars': 20, 'bar1': {'attribute': 'attribs.hp'}, 'bar2': {'attribute': 'attribs.mp'}},
            'system': {'infos': {'type': 'Mythos entity (placeholder)', 'occupation': '', 'organization': '', 'age': ''},
                       'biography': {'personalDescription': {'value': p(
                           f'<strong>Placeholder.</strong> {name} is third-party Mythos intellectual property that {BOOK} '
                           'uses under its own permission. This module does not include its text or statistics. '
                           f'See {BOOK}, p. {page}.')}},
                       'description': {'keeper': p(f'<strong>Source:</strong> {BOOK}, p. {page} (statistics in the book).')}},
            'items': [], 'effects': [], 'folder': folder, 'sort': sort, 'ownership': {'default': 0}, '_stats': dict(STATS),
            'flags': {MID: {'adventure': adv, 'bookPage': page, 'placeholder': True}}}


def folder(adv, title, kind, sort):
    return {'_id': fid(f'{adv}:folder:{kind}'), 'name': f'{title}: {kind_label(kind)}', 'type': 'Actor' if kind == 'Creature' else kind,
            'description': '',
            'folder': None, 'sorting': 'm', 'sort': sort, 'color': None, 'flags': {}, '_stats': dict(STATS)}


def kind_label(kind):
    return {'Actor': 'NPCs', 'Creature': 'Creatures', 'Item': 'Items', 'JournalEntry': 'Journal', 'Scene': 'Scenes'}[kind]


def page(adv, entry_key, name, html, sort):
    return {'_id': fid(f'{adv}:page:{entry_key}:{name}'), 'name': name, 'type': 'text',
            'title': {'show': True, 'level': 1}, 'image': {}, 'text': {'content': html.strip(), 'format': 1},
            'video': {'controls': True, 'volume': 0.5}, 'src': None, 'system': {}, 'sort': sort,
            'ownership': {'default': -1}, 'flags': {}, '_stats': dict(STATS)}


def entry(adv, key, name, pages, folder_id, sort, default=0):
    return {'_id': fid(f'{adv}:journal:{key}'), 'name': name, 'pages': pages, 'folder': folder_id, 'sort': sort,
            'ownership': {'default': default}, 'flags': {MID: {'adventure': adv}}, '_stats': dict(STATS)}


def build(adv, pack, title, pages_range, caption, desc, book, guide, cast, handout, items_src, scenes_src,
          placeholders=None, farms=None):
    f = {k: folder(adv, title, k, i * 1000) for i, k in enumerate(('JournalEntry', 'Scene', 'Actor', 'Creature', 'Item'), 1)}
    actors = [build_actor(adv, n, e, f['Actor' if e.get('actor_type') == 'npc' else 'Creature']['_id'], (i + 1) * 1000)
              for i, (n, e) in enumerate(book.items())]
    for n, pg in (placeholders or {}).items():
        actors.append(placeholder_actor(adv, n, pg, f['Creature']['_id'], 90000 + len(actors)))
    items = [{'_id': fid(f'{adv}:item:{n}'), 'name': n, 'type': 'item', 'img': ITEM_IMG,
              'system': {'description': {'value': p(t), 'keeper': p(f'<strong>Source:</strong> {BOOK}, p. {pg}.')}},
              'effects': [], 'folder': f['Item']['_id'], 'sort': (i + 1) * 1000, 'ownership': {'default': 0},
              'flags': {MID: {'adventure': adv}}, '_stats': dict(STATS)} for i, (n, pg, t) in enumerate(items_src)]
    gpages = [page(adv, 'guide', n, f'<p class="source"><em>{BOOK}, p. {pg}.</em></p>' + h, (i + 1) * 100000)
              for i, (n, pg, h) in enumerate(guide)]
    cast_html = ''.join(f'<h3>{n}</h3><p>{t} <em>(p. {pg})</em></p>' for n, pg, t in cast)
    cast_html = ('<p>People the book names without statistics. The module adds none; use a generic actor if one is '
                 'needed.</p>' + cast_html)
    gpages.insert(1, page(adv, 'guide', 'Cast', cast_html, 150000))
    if farms:
        rows = ''.join(f'<tr><td>{i}</td><td>{o}</td><td>{u}</td><td>{pr}</td><td>{po}</td></tr>' for i, (o, u, pr, po) in enumerate(farms, 1))
        gpages.append(page(adv, 'guide', 'The Eight Farms', '<p><em>' + BOOK + ', p. 116.</em> In order along the road, '
                           'from the valley mouth to its end.</p><table><thead><tr><th>#</th><th>Owner</th><th>Former unit</th>'
                           f'<th>Main product</th><th>Population</th></tr></thead><tbody>{rows}</tbody></table>', 350000))
    guide_e = entry(adv, 'guide', f"{title}: Keeper's Guide", sorted(gpages, key=lambda x: x['sort']), f['JournalEntry']['_id'], 1000)
    journal = [guide_e]
    if handout:
        hn, hp, hh = handout
        journal.append(entry(adv, 'handout', hn, [page(adv, 'handout', hn, hh, 100000)], f['JournalEntry']['_id'], 2000, default=2))
    # {{ref:Name}} links
    refs = {a['name']: f'Actor.{a["_id"]}' for a in actors}
    refs.update({i['name']: f'Item.{i["_id"]}' for i in items})
    refs.update({j['name']: f'JournalEntry.{j["_id"]}' for j in journal})

    def link(m):
        n = m[1]
        assert n in refs, (adv, n)
        return f'@UUID[{refs[n]}]{{{n}}}'
    for j in journal:
        for pg in j['pages']:
            pg['text']['content'] = re.sub(r'\{\{ref:([^}]+)\}\}', link, pg['text']['content'])
    desc = re.sub(r'\{\{ref:([^}]+)\}\}', link, desc)
    by_name = {pg['name']: pg for pg in guide_e['pages']}
    scenes = []
    for i, (sn, pn) in enumerate(scenes_src):
        pg = by_name[pn]
        sid = fid(f'{adv}:scene:{sn}')
        scenes.append({'_id': sid, 'name': sn, 'navigation': False, 'navOrder': i, 'navName': '', 'active': False,
                       'background': {'src': MAP}, 'foreground': None, 'thumb': None, 'width': 2000, 'height': 1400,
                       'padding': 0.25, 'initial': None, 'backgroundColor': '#999999',
                       'grid': {'type': 1, 'size': 100, 'style': 'solidLines', 'thickness': 1, 'color': '#000000',
                                'alpha': 0.2, 'distance': 5, 'units': 'ft'},
                       'tokenVision': False, 'fog': {'exploration': False}, 'environment': {'globalLight': {'enabled': True}},
                       'drawings': [], 'tokens': [], 'lights': [], 'notes': [{
                           '_id': fid(f'{adv}:note:{sn}'), 'entryId': guide_e['_id'], 'pageId': pg['_id'],
                           'x': 1000, 'y': 1050, 'elevation': 0, 'sort': 0,
                           'texture': {'src': 'icons/svg/book.svg', 'tint': '#5a3c23'}, 'iconSize': 64,
                           'text': pn, 'fontSize': 32, 'textAnchor': 1, 'textColor': '#FFFFFF', 'global': False, 'flags': {}}],
                       'sounds': [], 'regions': [], 'templates': [], 'tiles': [], 'walls': [], 'playlist': None,
                       'playlistSound': None, 'journal': guide_e['_id'], 'journalEntryPage': pg['_id'], 'weather': '',
                       'folder': f['Scene']['_id'], 'sort': (i + 1) * 1000, 'ownership': {'default': 0},
                       'flags': {MID: {'adventure': adv, 'placeholderMap': True}}, '_stats': dict(STATS)})
    aid = fid(f'{adv}:adventure')
    doc = {'_id': aid, '_key': f'!adventures!{aid}', 'name': title, 'img': MAP, 'caption': caption,
           'description': desc, 'actors': actors, 'combats': [], 'items': items, 'journal': journal, 'scenes': scenes,
           'tables': [], 'macros': [], 'cards': [], 'playlists': [], 'folders': list(f.values()), 'sort': 0,
           'flags': {MID: {'adventure': adv, 'bookPages': pages_range}}, '_stats': dict(STATS)}
    # self-checks
    ids = [x['_id'] for coll in ('actors', 'items', 'journal', 'scenes', 'folders') for x in doc[coll]]
    ids += [pg['_id'] for j in journal for pg in j['pages']] + [i['_id'] for a in actors for i in a['items']]
    assert len(ids) == len(set(ids)), 'duplicate id'
    blob = json.dumps(doc)
    assert '{{ref:' not in blob and '"_key"' not in blob.replace(f'"_key": "!adventures!{aid}"', '')
    for a in actors:
        iids = {i['_id'] for i in a['items']}
        assert all(i['system']['skill']['main']['id'] in iids for i in a['items'] if i['type'] == 'weapon'), a['name']
    for u in re.findall(r'@UUID\[([^\]]+)\]', blob):
        assert u.split('.')[1] in ids, u
    src = os.path.join(MOD, 'packs', pack, '_source')
    shutil.rmtree(src)
    os.makedirs(src)
    with open(os.path.join(src, f'{kebab(title)}_{aid[:8]}.json'), 'w') as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write('\n')
    print(f'{title}: actors {len(actors)} (embedded items {sum(len(a["items"]) for a in actors)}), items {len(items)}, '
          f'journal {len(journal)} (pages {sum(len(j["pages"]) for j in journal)}), scenes {len(scenes)}, folders {len(f)}')


build('the-long-dark', 'the-long-dark', LD_TITLE, LD_PAGES, LD_CAPTION, LD_DESC, LD, LD_GUIDE, LD_CAST, LD_HANDOUT,
      LD_ITEMS, LD_SCENES, farms=LD_FARMS)
build('a-mortal-harvest', 'a-mortal-harvest', MH_TITLE, MH_PAGES, MH_CAPTION, MH_DESC, MH, MH_GUIDE, MH_CAST, None,
      MH_ITEMS, MH_SCENES, placeholders=MH_PLACEHOLDERS)
print('DB/Build mismatches:', MISMATCH)
for n, x in ERRATA:
    print(' -', n, ':', x)
