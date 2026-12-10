#!/usr/bin/env python3
"""Rebuild coc7-britannia-beyond/packs/bestiary/_source from bb-bestiary-book.py (read from 150 dpi renders).
Same build rules as phase3.py (Invictus bestiary). Existing actor _ids are kept by name.
Usage: python3 -I bb-build.py <britanniaModuleDir> <invictusModuleDir>
"""
import glob, hashlib, json, os, re, shutil, sys

S = os.path.dirname(os.path.abspath(__file__))
MOD, INV = sys.argv[1], sys.argv[2]
MID = 'coc7-britannia-beyond'
BOOK = 'Britannia and Beyond'
STATS = {"compendiumSource": None, "duplicateSource": None, "coreVersion": "13", "systemId": "CoC7",
         "systemVersion": "9.2", "createdTime": None, "modifiedTime": None, "lastModifiedBy": None}
B62 = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
exec(open(os.path.join(S, 'bb-bestiary-book.py')).read())

# Third-party Mythos entities: placeholders only until the GGP licence is confirmed (user decision 2026-12-09).
PLACEHOLDER = {
    "Byatis, The Serpent-Bearded": (90, 'Byatis'), "Eihort, Beast of the Labyrinth": (91, 'Eihort'),
    "Gla'aki and Servants": (91, "Gla'aki"), "Y'golonac": (92, "Y'golonac"),
    "Yegg-ha, Scourge of the Legions": (93, 'Yegg-ha'), "Aphoom Zhah": (109, 'Aphoom Zhah'),
}
OLD_NAME = {}  # new name -> old name, when renamed
ART = f'modules/{MID}/assets/art/bestiary'
TOK = f'modules/{MID}/assets/tokens/bestiary'
PLACEHOLDER_IMG = f'modules/{MID}/assets/art/bestiary/mythos-placeholder.webp'


def fid(key):
    n = int(hashlib.sha1(('britannia-bestiary:' + key).encode()).hexdigest(), 16)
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


def embedded(aid, name, typ, img, system, cid, sort):
    iid = fid(aid + ':' + cid + ':' + name)
    doc = {'_id': iid, '_key': f'!actors.items!{aid}.{iid}', 'name': name, 'type': typ, 'img': img, 'system': system,
           'effects': [], 'folder': None, 'sort': sort, 'ownership': {'default': 0}, '_stats': dict(STATS),
           'flags': {'CoC7': {'cocidFlag': {'id': cid, 'lang': 'en', 'priority': 1, 'eras': {'invictus': True}}}}}
    return doc


SKILL_IMG = {}
for f in glob.glob(os.path.join(INV, 'packs', 'skills', '_source', '*.json')):
    d = json.load(open(f))
    SKILL_IMG[d['flags']['CoC7']['cocidFlag']['id']] = d['img']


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


def base_doc(name, aid, typ, img, token, sort):
    return {'_id': aid, '_key': f'!actors!{aid}', 'name': name, 'type': typ, 'img': img,
            'prototypeToken': {'name': name, 'displayName': 20, 'actorLink': False, 'texture': {'src': token},
                               'disposition': -1, 'displayBars': 20, 'bar1': {'attribute': 'attribs.hp'},
                               'bar2': {'attribute': 'attribs.mp'}},
            'effects': [], 'folder': None, 'sort': sort, 'ownership': {'default': 0}, 'flags': {}, '_stats': dict(STATS)}


SRC = os.path.join(MOD, 'packs', 'bestiary', '_source')
old = {json.load(open(f))['name']: json.load(open(f)) for f in glob.glob(os.path.join(SRC, '*.json'))}
docs, mismatch, errata_all = [], [], []
for sort, (name, e) in enumerate(sorted(B.items()), start=1):
    o = old.get(OLD_NAME.get(name, name))
    aid = o['_id'] if o else fid('actor:' + name)
    slug = kebab(name)
    d = base_doc(name, aid, e.get('actor_type', 'creature'), f'{ART}/{slug}.webp', f'{TOK}/{slug}.webp', sort * 1000)
    if e.get('actor_type') == 'npc':
        d['prototypeToken']['disposition'] = 0
    ch = {k: {'value': None, 'formula': ''} for k in ('str', 'con', 'siz', 'dex', 'app', 'int', 'pow', 'edu')}
    for k, (v, f) in e['chars'].items():
        ch[k] = {'value': v, 'formula': f.replace('x', '*').replace('×', '*') if f else ''}
    mv = e['move']
    main_mv = 'walk' if 'walk' in mv else next(iter(mv))
    s = {'characteristics': ch,
         'attribs': {'hp': {'value': e['hp'], 'max': e['hp'], 'auto': False}, 'mp': {'value': e['mp'], 'max': e['mp'], 'auto': False},
                     'mov': {'value': mv[main_mv], 'type': main_mv, 'auto': False},
                     'db': {'value': norm_db(e['db']), 'auto': False}, 'build': {'value': e['build'], 'auto': False},
                     'armor': {'notes': bool(e['armor_note']), 'value': e['armor'] or None}},
         'special': {'sanLoss': {'checkPassed': e['san'][0], 'checkFailled': e['san'][1]}, 'attacksPerRound': str(e['apr']),
                     'movement': [{'value': v, 'type': k} for k, v in mv.items() if k != main_mv]},
         'infos': {'type': e['type'], 'occupation': '', 'organization': '', 'age': ''},
         'biography': {'personalDescription': {'value': p(e['desc']) + ''.join(p(f'<strong>{n}:</strong> {t}') for n, t in e['powers'])}}}
    if e.get('age'):
        s['infos']['age'] = str(e['age'])
    if e.get('luck'):
        s['attribs']['lck'] = {'value': e['luck']}
    if e.get('san_value') is not None:
        s['attribs']['san'] = {'value': e['san_value'], 'max': 99, 'auto': False}
    keeper = [f'<strong>Source:</strong> {BOOK}, p. {e["page"]}.' + (f' {e["source_note"]}' if e.get('source_note') else '')]
    if e.get('region'):
        keeper.append(f'<strong>Found in:</strong> {e["region"]}.')
    if e.get('habitat'):
        keeper.append(f'<strong>Habitat:</strong> {e["habitat"]}')
    for key, label in (('chars_note', 'Characteristics'), ('move_note', 'Movement'), ('apr_note', 'Attacks per round'),
                       ('armor_note', 'Armour'), ('spells', 'Spells'), ('san_note', 'Sanity loss'), ('skills_note', 'Skills')):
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
                errata.append(f'{k.upper()} average is printed {v}, but the roll {f.replace("*", " x ")} averages {avg:g}. Both are kept as printed.')
    if errata:
        keeper.append('<strong>Printed values:</strong> ' + ' '.join(errata))
        errata_all.extend((name, x) for x in errata)
    c = e['chars']
    if c.get('str', (None,))[0] is not None and c.get('siz', (None,))[0] is not None:
        kdb, kb = kr_db(c['str'][0] + c['siz'][0])
        if norm_db(kdb) != norm_db(e['db']) or kb != e['build']:
            keeper.append(f'<strong>DB/Build:</strong> as printed ({e["db"]}, {e["build"]}); the Keeper Rulebook table gives {kdb}, {kb} for STR+SIZ {c["str"][0] + c["siz"][0]}.')
            mismatch.append((name, e['db'], e['build'], kdb, kb))
    s['description'] = {'keeper': ''.join(p(k) for k in keeper)}
    d['system'] = s
    items, isort = [], 100000
    if e['dodge'] is not None:
        items.append(skill(aid, 'Dodge', e['dodge'], isort)); isort += 1000
    for sk, v in e['skills'].items():
        items.append(skill(aid, sk, v, isort)); isort += 1000
    for an, sk, pct, dmg, addb, rngd, note in e['attacks']:
        full = sk
        if not any(i['name'] == full for i in items):
            items.append(skill(aid, full, pct, isort, {'ranged': True} if rngd else {'fighting': True})); isort += 1000
        if dmg is None:
            continue
        sysw = {'description': {'value': p(note) if note else '', 'keeper': ''},
                # CoC7 resolves weapon.skillMain by embedded item id only
                'skill': {'main': {'name': full, 'id': next(i['_id'] for i in items if i['name'] == full)}, 'alternativ': {'name': '', 'id': ''}},
                'range': {'normal': {'value': '0', 'damage': dmg}, 'long': {'value': '0', 'damage': ''}, 'extreme': {'value': '0', 'damage': ''}},
                'properties': {'rngd': rngd, 'thrown': False, 'impl': False, 'rare': False, 'ahdb': False, 'addb': addb},
                'usesPerRound': {'normal': '1', 'max': '1' if rngd else None, 'burst': None},
                'bullets': 1 if rngd else None, 'ammo': 1 if rngd else 0, 'malfunction': None, 'blastRadius': None, 'price': {}}
        items.append(embedded(aid, an, 'weapon', 'icons/svg/sword.svg', sysw, 'i.weapon.' + kebab(name + '-' + an), isort)); isort += 1000
    d['items'] = items
    d['flags'][MID] = {'source': 'britannia-bestiary', 'bookPage': e['page']}
    docs.append(d)

for n, (page, entity) in PLACEHOLDER.items():
    o = old[n]
    d = base_doc(n, o['_id'], 'creature', PLACEHOLDER_IMG, PLACEHOLDER_IMG, 900000 + len(docs))
    d['system'] = {'infos': {'type': 'Mythos entity (placeholder)', 'occupation': '', 'organization': '', 'age': ''},
                   'biography': {'personalDescription': {'value': p(
                       f'<strong>Placeholder.</strong> {entity} is third-party Mythos intellectual property that {BOOK} uses '
                       'under its own permission. This module does not include its text or statistics until the digital '
                       f'licence is confirmed. See {BOOK}, p. {page}.')}},
                   'description': {'keeper': p(f'<strong>Source:</strong> {BOOK}, p. {page}. The book gives no statistics.')}}
    d['items'] = []
    d['flags'][MID] = {'source': 'placeholder', 'bookPage': page}
    docs.append(d)

dropped = set(old) - {d['name'] for d in docs} - set(OLD_NAME.values())
assert not dropped, dropped
for b in docs:
    ids = {i['_id'] for i in b['items']}
    assert len(ids) == len(b['items']), b['name']
    assert all(i['system']['skill']['main']['id'] in ids for i in b['items'] if i['type'] == 'weapon'), b['name']
assert len({d['_id'] for d in docs}) == len(docs)
shutil.rmtree(SRC)
os.makedirs(SRC)
for d in docs:
    with open(os.path.join(SRC, f"{kebab(d['name'])}_{d['_id'][:8]}.json"), 'w') as fh:
        json.dump(d, fh, indent=2, ensure_ascii=False)
        fh.write('\n')
print('actors', len(docs), '| embedded items', sum(len(b['items']) for b in docs))
print('DB/Build mismatches:', mismatch)
print('Errata:', errata_all)
print('Art slugs:', sorted(kebab(n) for n in B))
