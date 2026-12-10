# Build the journal and patrons-and-organizations pack sources from the lore-NN-*.py chapter files.
# Usage: python3 -I lore-build.py <britanniaModuleDir> [--write]   (without --write it only runs the checks)
import glob, hashlib, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MID = 'coc7-britannia-beyond'
PACKS = os.path.join(sys.argv[1], 'packs')
PH = ' <em>(third-party Mythos; placeholder)</em>'
STATS = {'compendiumSource': None, 'duplicateSource': None, 'coreVersion': '13', 'systemId': 'CoC7',
         'systemVersion': '9.2.0', 'createdTime': None, 'modifiedTime': None, 'lastModifiedBy': None}
STUBS = ['refer to the Britannia', 'Content for', 'Lorem']
THIRD_PARTY = ['Byatis', 'Eihort', "Gla'aki", "Y'golonac", 'Yegg-ha', 'Tsathoggua', 'Aphoom Zhah', 'Ylidheem',
               'Yhoundeh', 'Valusia', 'Green Decay', 'Campbell']

g = {'J': [], 'P': [], 'PH': PH}
order = []  # (pack, chapter, entry) in book order
for f in sorted(glob.glob(os.path.join(HERE, 'lore-[0-9][0-9]-*.py'))):
    chap = int(os.path.basename(f)[5:7])
    nj, np_ = len(g['J']), len(g['P'])
    exec(open(f, encoding='utf-8').read(), g)
    order += [('journal', chap, e) for e in g['J'][nj:]] + [('patrons-and-organizations', chap, e) for e in g['P'][np_:]]


def new_id(*parts):
    h = int(hashlib.sha256('|'.join(parts).encode()).hexdigest(), 16)
    a = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
    return ''.join(a[(h >> (6 * i)) % 62] for i in range(16))


def slug(s):
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s.lower())).strip('-')


old = {}
for pack in ('journal', 'patrons-and-organizations'):
    for f in glob.glob(f'{PACKS}/{pack}/_source/*.json'):
        d = json.load(open(f, encoding='utf-8'))
        old[d['_id']] = (pack, f, d)

errors = []
# Entry ids, then the link table.
entries = []
for pack, chap, (name, eid, pages) in order:
    if eid:
        if eid not in old: errors.append(f'{name}: id {eid} not in the pack')
        elif old[eid][0] != pack: errors.append(f'{name}: id {eid} is in pack {old[eid][0]}')
        elif old[eid][2]['name'] != name: errors.append(f'{name}: existing name is {old[eid][2]["name"]}')
    entries.append((pack, chap, name, eid or new_id(MID, pack, name), pages))
links = {name: (pack, eid) for pack, _, name, eid, _ in entries}
missing_old = set(old) - {e[3] for e in entries}
if missing_old: errors.append(f'existing entries not rebuilt: {sorted(missing_old)}')


def page_ids(eid, name, pages):
    """Keep the old page ids: a one-page entry's id goes to the first page, the others follow PAGE_MAP."""
    names = [p[0] for p in pages]
    ids = [None] * len(pages)
    if eid in old:
        olds = old[eid][2]['pages']
        if any(p['name'] in names for p in olds):  # already rebuilt: keep ids by page name
            byname = {p['name']: p['_id'] for p in olds}
            return [byname.get(n) or new_id(MID, eid, n) for n in names]
        if len(olds) == 1: ids[0] = olds[0]['_id']
        for p in olds[1:] if len(olds) == 1 else olds:
            target = PAGE_MAP.get(p['_id'])
            if target not in names: errors.append(f'{name}: old page "{p["name"]}" has no target page'); continue
            if ids[names.index(target)]: errors.append(f'{name}: two old pages map to "{target}"'); continue
            ids[names.index(target)] = p['_id']
    return [i or new_id(MID, eid, p[0]) for i, p in zip(ids, pages)]


# Old multi-page entries: old page id -> new page with the closest topic (unrelated leftovers take a spare page).
PAGE_MAP = {
    # Life in Roman Britannia
    'scbToFrayC7F8y0G': 'Romanization and infrastructure',      # Roman settlements and cities
    'b5QJBa2dgWsuqCWu': 'Client kingdoms',                      # Celtic tribes and their integration
    'iIv3dzAYlXIZYFSi': 'Roman rule: governor and procurator',  # Social structure and hierarchy
    'UnIk6yOFQmVyN5OU': 'A diverse province',                   # Role of women in Britannia
    'ED4DctDbgJk6htfx': 'Civil authority',                      # Religion (now its own entry)
    'aLigvhp6tROPCBOi': 'The military in Britannia',            # Druids (now in Religion & the Druids)
    # Geography, Economy & Trade
    'IGnejvk2sAxwlQZJ': 'Major geographical features', 'oVcQBl8etOcVak2c': 'Climate',
    '1kxsONkqE4DOXQ0x': 'The economy', 'Tgmd0kDuriBEGQ2H': 'Travel and trade routes',
    'HlxtRhDo3kJtLbWr': 'Commodities, coinage and alcohol', 'yK5IGfkl1bYuVC4y': 'Destinations and distances',
    # The People of Britannia
    'FoNZdXzmgUAcocrj': 'Population and status', 'zeaP6Sh7Z6xGL96u': 'Tribes of the South',
    'bKUe3fQW8rFgR75a': 'Tribes of Valentia', 'h95TVAM4ByrCKoin': 'Northern Tribes',
    'hjAVyPEH5jOstM9b': 'Character creation options', 's4lCoiR2OSs1vnLl': 'Celtic tribes and names',
    # A Tour of the Province of Britannia
    'p4OhPsUeZs87qYz7': 'The South: cities', 'AP5cF674LU1CbW0D': 'The South: towns and sites',
    'Nc5DksqxBRYfJVuu': 'The Frontier', 'eFiOb6OlGqBZZLRK': 'Valentia', 'c7hVF1oU3qr0CyJT': 'The North',
    'a9CaKAwJfOtRrt9Z': 'The North: sites of interest',
}


def render(html_src, where):
    def sub(m):
        n = html.unescape(m.group(1))
        if n not in links:
            errors.append(f'{where}: unknown link [[{n}]]'); return m.group(0)
        pk, i = links[n]
        return f'@UUID[Compendium.{MID}.{pk}.JournalEntry.{i}]{{{m.group(1)}}}'
    return re.sub(r'\[\[([^\]]+)\]\]', sub, html_src)


docs = {'journal': [], 'patrons-and-organizations': []}
all_page_ids = []
for n, (pack, chap, name, eid, pages) in enumerate(entries):
    pids = page_ids(eid, name, pages)
    all_page_ids += pids
    out_pages = []
    for k, ((pname, bp, body), pid) in enumerate(zip(pages, pids)):
        where = f'{name} / {pname}'
        pp = 'pp.' if re.search(r'[–,-]', bp) else 'p.'
        content = f'<p class="source"><em>Britannia and Beyond, {pp} {bp}</em></p>\n' + render(body.strip(), where)
        for s in STUBS:
            if s in content: errors.append(f'{where}: stub text "{s}"')
        if '[[' in content or ']]' in content: errors.append(f'{where}: unresolved link marker')
        plain = content.replace(PH, '\0')
        for t in THIRD_PARTY:
            for m in re.finditer(re.escape(t), plain):
                if '\0' not in plain[m.end():m.end() + 260]:
                    errors.append(f'{where}: "{t}" at {m.start()} has no placeholder notice after it')
        out_pages.append({'_id': pid, 'name': pname, 'type': 'text',
                          'text': {'content': content, 'format': 1, 'markdown': ''},
                          'title': {'show': True, 'level': 1}, 'image': {}, 'video': {'controls': True, 'volume': 0.5},
                          'src': None, 'sort': (k + 1) * 100000, 'ownership': {'default': -1}, 'flags': {},
                          '_stats': dict(STATS), '_key': f'!journal.pages!{eid}.{pid}'})
    if pack == 'journal':
        chapter = 2 if name == 'A History of Britannia' else ('overview' if chap == 15 else chap)
        flags = {MID: {'chapter': chapter, 'category': 'lore'}}
    else:
        kind = 'rules' if name.startswith('Patronage') else ('organization' if n >= [e[2] for e in entries].index('Praefectura Civilis VII') else 'patron')
        flags = {MID: {'chapter': 11, 'orgType': kind}}
    docs[pack].append({'_id': eid, '_key': f'!journal!{eid}', 'name': name, 'pages': out_pages, 'folder': None,
                       'sort': (len(docs[pack]) + 1) * 1000, 'flags': flags, 'ownership': {'default': 0},
                       '_stats': dict(STATS)})

ids = [e[3] for e in entries] + all_page_ids
if len(ids) != len(set(ids)): errors.append('duplicate ids')
if any(not re.fullmatch(r'[A-Za-z0-9]{16}', i) for i in ids): errors.append('bad id format')

for pack, ds in docs.items():
    print(pack, len(ds), 'entries,', sum(len(d['pages']) for d in ds), 'pages')
    for d in ds:
        kept = [p['_id'] for p in d['pages'] if d['_id'] in old and p['_id'] in {q['_id'] for q in old[d['_id']][2]['pages']}]
        print(f'  {d["name"]}: {len(d["pages"])} pages, {len(kept)} old page ids kept')
if errors:
    print('ERRORS:'); [print(' ', e) for e in errors]; sys.exit(1)

if '--write' in sys.argv:
    for pack, ds in docs.items():
        src = f'{PACKS}/{pack}/_source'
        for f in glob.glob(f'{src}/*.json'): os.remove(f)
        for d in ds:
            with open(f'{src}/{slug(d["name"])}_{d["_id"][:8]}.json', 'w', encoding='utf-8') as fh:
                json.dump(d, fh, ensure_ascii=False, indent=2); fh.write('\n')
    print('written')
