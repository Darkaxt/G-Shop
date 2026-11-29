"""Give country editions with no box or label of their own the English edition's,
with the country's flag stuck on a corner.

Owner ruling 2026-11-29: "Regarding versions with missing boxes and similar, you can
just reuse for now the english version and paste a language flag sticker on a corner".

For each official census gap whose archive names a non-English market (Japan,
Spain, France, ...), the donor is an English edition (USA, Europe, World, UK,
Australia, Canada) of the same game, which means the same ScreenScraper game id. The donor
must ship the missing faces in its own published catalogue folder. Only the
roles the target lacks are copied:
  - no carton: the donor's front (with the flag), back and spine;
  - a front but no back: the donor's back (and spine, if the target has none);
  - no label: the donor's cartridge label (with the flag).
European countries prefer a Europe donor; other markets prefer a USA donor.

Provenance stays honest: each resource keeps the donor's source (sourceId, URL,
source digest), records sourceRegion = the donor's region with
reconstruction=regionalPackaging, and a stickered face adds
`overlay: languageSticker`. Bodies are the donor's published files.

Inputs are copies, never live files being written:
  --census      census JSON (official gaps)
  --store-db    read-only copy of the store's metadata.sqlite
  --projection  read-only copy of the catalogue projection (game/edition JSON)
  --catalogue   published catalogue root (donor folders and bodies, read-only)

Usage: python -I prepare_language_pack.py --platform gba --census C --store-db S
       --projection P --catalogue "H:/My Drive/R-Shop Metadata" --output DIR/language-gba.zip
       [--preview DIR] [--dry-run]
"""
import argparse
import collections
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sqlite3
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coverage_census as cc  # noqa: E402
from prepare_packaging_resources import (  # noqa: E402
    normalize_role_image, owner_key, write_packaging_batches)

ENGLISH = {'USA': 'us', 'Europe': 'eu', 'World': 'wor', 'United Kingdom': 'uk',
           'Australia': 'au', 'Canada': 'ca'}
COUNTRY = {'Japan': 'jp', 'France': 'fr', 'Germany': 'de', 'Spain': 'sp', 'Italy': 'it',
           'Netherlands': 'nl', 'Sweden': 'se', 'Denmark': 'dk', 'Norway': 'no', 'Finland': 'fi',
           'Portugal': 'pt', 'Korea': 'kr', 'China': 'cn', 'Taiwan': 'tw', 'Brazil': 'br'}
EUROPEAN = {'fr', 'de', 'sp', 'it', 'nl', 'se', 'dk', 'no', 'fi', 'pt'}
DONOR_ORDER = {True: ['eu', 'uk', 'wor', 'us', 'au', 'ca'], False: ['us', 'wor', 'ca', 'eu', 'uk', 'au']}
FILES = {'box-2D': 'box.png', 'box-2D-back': 'box-back.png', 'box-2D-side': 'box-spine.png',
         'support-texture': 'cartridge.png'}
STICKERED = {'box-2D', 'support-texture'}
REISSUE = re.compile(r'Virtual Console|Switch|GameCube|Evercade|Collection|Namco Museum|Retro-Bit|'
                     r'Classic|Wii|3DS|Limited Run|LRG|iam8bit|Disk Writer|Rev \d|Alt')


def regions_of(name):
    """Market of a No-Intro name: the first all-region parenthesised group."""
    for group in re.findall(r'\(([^()]*)\)', name.split('/')[-1]):
        parts = [p.strip() for p in group.split(',')]
        if all(p in ENGLISH or p in COUNTRY for p in parts):
            return parts
    return []


def languages_of(name):
    """Languages of a No-Intro name ("(En,Fr+De)"), or [] when untagged."""
    for group in re.findall(r'\(([^()]*)\)', name.split('/')[-1]):
        parts = [p.strip() for p in re.split(r'[,+]', group)]
        if all(re.fullmatch(r'[A-Z][a-z]', p) for p in parts):
            return parts
    return []


def placeholder(path):
    """A published face that is one flat colour (e.g. a green-screen stub), not art."""
    with Image.open(path) as face:
        face = face.convert('RGB')
        face.thumbnail((48, 48))
        return face.getcolors(maxcolors=8) is not None


# Flags, drawn here (simplified; no coats of arms). Each painter fills a w x h image.
def _stripes(colours, vertical):
    def paint(d, w, h):
        n = len(colours)
        for i, c in enumerate(colours):
            box = (w * i / n, 0, w * (i + 1) / n, h) if vertical else (0, h * i / n, w, h * (i + 1) / n)
            d.rectangle(box, fill=c)
    return paint


def _nordic(field, cross, inner=None):
    def paint(d, w, h):
        d.rectangle((0, 0, w, h), fill=field)
        t = h * (0.25 if inner else 0.2)
        x = w * 0.36
        d.rectangle((x - t / 2, 0, x + t / 2, h), fill=cross)
        d.rectangle((0, h / 2 - t / 2, w, h / 2 + t / 2), fill=cross)
        if inner:
            t2 = t * 0.5
            d.rectangle((x - t2 / 2, 0, x + t2 / 2, h), fill=inner)
            d.rectangle((0, h / 2 - t2 / 2, w, h / 2 + t2 / 2), fill=inner)
    return paint


def _star(d, cx, cy, r, fill, rotation=0.0):
    import math
    pts = []
    for i in range(10):
        a = rotation - math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.382
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)


def _japan(d, w, h):
    d.rectangle((0, 0, w, h), fill=(255, 255, 255))
    r = h * 0.3
    d.ellipse((w / 2 - r, h / 2 - r, w / 2 + r, h / 2 + r), fill=(188, 0, 45))


def _spain(d, w, h):
    d.rectangle((0, 0, w, h), fill=(170, 21, 27))
    d.rectangle((0, h / 4, w, h * 3 / 4), fill=(241, 191, 0))


def _china(d, w, h):
    d.rectangle((0, 0, w, h), fill=(238, 28, 37))
    u = h / 20
    _star(d, 5 * u, 5 * u, 3 * u, (255, 255, 0))
    for x, y in ((10, 2), (12, 4), (12, 7), (10, 9)):
        _star(d, x * u, y * u, u, (255, 255, 0))


def _korea(d, w, h):
    import math
    d.rectangle((0, 0, w, h), fill=(255, 255, 255))
    r = h / 4
    cx, cy = w / 2, h / 2
    tilt = math.atan2(2, 3)
    box = (cx - r, cy - r, cx + r, cy + r)
    deg = math.degrees(tilt)
    d.pieslice(box, 180 + deg, 360 + deg, fill=(205, 46, 58))
    d.pieslice(box, deg, 180 + deg, fill=(0, 71, 160))
    ox, oy = r / 2 * math.cos(tilt), r / 2 * math.sin(tilt)
    d.ellipse((cx - ox - r / 2, cy - oy - r / 2, cx - ox + r / 2, cy - oy + r / 2), fill=(205, 46, 58))
    d.ellipse((cx + ox - r / 2, cy + oy - r / 2, cx + ox + r / 2, cy + oy + r / 2), fill=(0, 71, 160))
    # Four trigrams as short black bars in the corners.
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        bx, by = cx + sx * w * 0.33, cy + sy * h * 0.3
        for k in range(3):
            y = by + (k - 1) * h * 0.06
            d.rectangle((bx - w * 0.07, y - h * 0.02, bx + w * 0.07, y + h * 0.02), fill=(0, 0, 0))


def _taiwan(d, w, h):
    d.rectangle((0, 0, w, h), fill=(254, 0, 0))
    d.rectangle((0, 0, w / 2, h / 2), fill=(0, 0, 149))
    r = h * 0.12
    _star(d, w / 4, h / 4, r * 1.6, (255, 255, 255))
    d.ellipse((w / 4 - r, h / 4 - r, w / 4 + r, h / 4 + r), fill=(255, 255, 255))


def _brazil(d, w, h):
    d.rectangle((0, 0, w, h), fill=(0, 156, 59))
    d.polygon([(w * 0.08, h / 2), (w / 2, h * 0.1), (w * 0.92, h / 2), (w / 2, h * 0.9)], fill=(255, 223, 0))
    r = h * 0.25
    d.ellipse((w / 2 - r, h / 2 - r, w / 2 + r, h / 2 + r), fill=(0, 39, 118))


def _portugal(d, w, h):
    d.rectangle((0, 0, w, h), fill=(255, 0, 0))
    d.rectangle((0, 0, w * 0.4, h), fill=(0, 102, 0))
    r = h * 0.22
    d.ellipse((w * 0.4 - r, h / 2 - r, w * 0.4 + r, h / 2 + r), fill=(255, 255, 0))


FLAGS = {
    'jp': _japan, 'sp': _spain, 'cn': _china, 'kr': _korea, 'tw': _taiwan, 'br': _brazil, 'pt': _portugal,
    'fr': _stripes([(0, 35, 149), (255, 255, 255), (237, 41, 57)], True),
    'it': _stripes([(0, 140, 69), (244, 245, 240), (205, 33, 42)], True),
    'de': _stripes([(0, 0, 0), (221, 0, 0), (255, 206, 0)], False),
    'nl': _stripes([(174, 28, 40), (255, 255, 255), (33, 70, 139)], False),
    'dk': _nordic((200, 16, 46), (255, 255, 255)),
    'se': _nordic((0, 106, 167), (254, 204, 2)),
    'fi': _nordic((255, 255, 255), (0, 47, 108)),
    'no': _nordic((186, 12, 47), (255, 255, 255), (0, 32, 91)),
}


def flag_sticker(image, country, label=False):
    """Paste a small bordered flag, slightly tilted, on the top-right corner."""
    image = image.convert('RGBA')
    side = min(image.width, image.height * 0.9)
    w = round(side * (0.26 if label else 0.2))
    h = round(w * 2 / 3)
    scale = 4  # draw large, then downsample, for clean edges
    flag = Image.new('RGB', (w * scale, h * scale))
    FLAGS[country](ImageDraw.Draw(flag), w * scale, h * scale)
    flag = flag.resize((w, h), Image.Resampling.LANCZOS)
    border = max(2, round(h * 0.07))
    seal = Image.new('RGBA', (w + 2 * border, h + 2 * border), (255, 255, 255, 255))
    seal.paste(flag, (border, border))
    seal = seal.rotate(-7, resample=Image.Resampling.BICUBIC, expand=True)
    shadow = Image.new('RGBA', seal.size, (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 100), mask=seal.getchannel('A'))
    x = image.width - seal.width - round(image.width * 0.035)
    y = round(image.height * 0.03)
    offset = max(2, round(h * 0.05))
    image.alpha_composite(shadow, (x + offset, y + offset))
    image.alpha_composite(seal, (x, y))
    out = io.BytesIO()
    image.convert('RGB').save(out, format='PNG')
    return out.getvalue()


def published(catalogue, platform):
    """edition id -> {role: (published file, media_key)} from each published folder."""
    folders = {}
    with os.scandir(Path(catalogue, platform)) as entries:
        for e in entries:
            m = Path(e.path, 'metadata.json')
            if not (e.is_dir() and m.is_file()):
                continue
            manifest = json.loads(m.read_text(encoding='utf-8'))
            edition = manifest.get('edition')
            edition = (json.loads(edition) if isinstance(edition, str) else edition or {}).get('id')
            roles = {}
            for a in manifest.get('assets', []):
                for role, name in FILES.items():
                    if a.get('remote_name') == name and Path(e.path, name).is_file():
                        roles[role] = (Path(e.path, name), a.get('media_key'))
            folders.setdefault(edition, {}).update(roles)
    return folders


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--platform', choices=sorted(cc.FOLDERS), required=True)
    for name in ('census', 'store_db', 'projection', 'catalogue', 'output'):
        parser.add_argument('--' + name.replace('_', '-'), dest=name, type=Path, required=True)
    parser.add_argument('--preview', type=Path)
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit(f'{args.output} exists')
    folder = cc.FOLDERS[args.platform] + '/'
    store = sqlite3.connect(f'file:{args.store_db.as_posix()}?mode=ro', uri=True)
    projection = sqlite3.connect(f'file:{args.projection.as_posix()}?mode=ro', uri=True)

    archives_of = collections.defaultdict(list)
    edition_of = {}
    for edition, artifacts in store.execute('SELECT edition_id, artifacts_json FROM identity_bindings'):
        for artifact in json.loads(artifacts):
            path = artifact.get('displayPath', '')
            if path.startswith(folder):
                edition_of[path[len(folder):]] = edition
                archives_of[edition].append(path[len(folder):])
    ss_game, media = {}, {}
    for edition, provider, record in store.execute(
            "SELECT edition_id, provider_id, record_json FROM records "
            "WHERE provider_id IN ('screenscraper','packaging','reference')"):
        record = json.loads(record)
        if provider == 'screenscraper' and record.get('providerGameId'):
            ss_game[edition] = str(record['providerGameId'])
        for m in record.get('media', []):
            media.setdefault(cc.media_key(m), m)
    siblings = collections.defaultdict(set)
    for edition, game in ss_game.items():
        siblings[game].add(edition)
    ships = published(args.catalogue, args.platform)

    def donor_rank(edition, european):
        names = archives_of.get(edition, [])
        best = None
        for name in names:
            if cc.release_class(name) != 'official':
                continue
            regions = regions_of(name)
            codes = [ENGLISH[r] for r in regions if r in ENGLISH]
            if not codes or len(codes) != len(regions):
                continue
            languages = languages_of(name)
            if languages and 'En' not in languages:
                continue  # e.g. Madagascar (Europe) (Fr,De,Pt): a European box without English
            order = DONOR_ORDER[european]
            rank = (bool(REISSUE.search(name)), min(order.index(c) for c in codes), name)
            if best is None or rank < best[0]:
                best = (rank, name, codes[0])
        return best

    census = json.loads(args.census.read_text(encoding='utf-8'))
    report = collections.Counter()
    games, payload, selected = [], {}, []
    for gap in census['systems'][args.platform]['gaps']:
        if gap['class'] != 'official' or not gap['bound']:
            continue
        name = gap['archive']
        regions = regions_of(name)
        countries = [COUNTRY[r] for r in regions if r in COUNTRY]
        if not countries or any(r in ENGLISH for r in regions):
            report['englishOrUntagged'] += 1
            continue
        country = countries[0]
        target = edition_of.get(name)
        have = set(ships.get(target, {}))
        need = set()
        if not gap['carton']:
            need |= ({'box-2D', 'box-2D-back', 'box-2D-side'} - have) if 'box-2D' not in have \
                else {'box-2D-back'} | ({'box-2D-side'} - have)
        if not gap['label']:
            need.add('support-texture')
        game = ss_game.get(target)
        if game is None:
            report['noScreenScraperGame'] += 1
            continue
        required = need - {'box-2D-side'}
        donors = []
        for sibling in siblings[game] - {target}:
            rank = donor_rank(sibling, country in EUROPEAN)
            if rank and required <= set(ships.get(sibling, {})):
                if any(placeholder(ships[sibling][role][0]) for role in required):
                    report['placeholderDonorFace'] += 1
                    continue
                donors.append((rank, sibling))
        if not donors:
            report['noEnglishDonor'] += 1
            continue
        (_, donor_name, donor_region), donor = min(donors)
        found = projection.execute('''SELECT g.record_json, e.record_json FROM library_editions e
            JOIN library_game_identities g ON g.game_id=e.game_id WHERE e.edition_id=?''',
            (target,)).fetchone()
        if found is None:
            report['notInProjection'] += 1
            continue
        game_json, edition_json = (json.loads(v) for v in found)
        resources = []
        for role in sorted(need & set(ships[donor])):
            path, key = ships[donor][role]
            raw = path.read_bytes()
            if role in STICKERED:
                with Image.open(io.BytesIO(raw)) as face:
                    raw_out = flag_sticker(face, country, label=role == 'support-texture')
            else:
                raw_out = raw
            data, rotation = normalize_role_image(role, raw_out)
            digest = hashlib.sha256(data).hexdigest()
            payload[digest] = data
            m = media.get(key) or {}
            original = m.get('importReference') or {}
            ref = m.get('providerReference') or {}
            reference = {
                'sourceId': original.get('sourceId', 'screenscraper'),
                'assetId': f'language/{donor}/{role}',
                'sourceUrl': original.get('sourceUrl') or
                    f"https://www.screenscraper.fr/gameinfos.php?gameid={ref.get('providerGameId') or game}",
                'sourceSha256': original.get('sourceSha256') or hashlib.sha256(raw).hexdigest(),
                'sha256': digest,
                'sourceRegion': original.get('sourceRegion') or m.get('region') or donor_region,
                'reconstruction': 'regionalPackaging'}
            if original.get('sourceLanguages'):
                reference['sourceLanguages'] = original['sourceLanguages']
            if rotation:
                reference['rotationDegrees'] = rotation
            if role in STICKERED:
                reference['overlay'] = 'languageSticker'
            resources.append({'type': role, 'importReference': reference})
            if args.preview:
                args.preview.mkdir(parents=True, exist_ok=True)
                (args.preview / f'{len(selected):03d}-{role}-{digest[:8]}.png').write_bytes(data)
        if not resources:
            report['nothingToAdd'] += 1
            continue
        games.append({'editionId': target, 'gameId': game_json['id'],
                      'identityKey': owner_key(game_json, edition_json), 'resources': resources})
        selected.append({'archive': name, 'donor': donor_name, 'country': country,
                         'roles': [r['type'] for r in resources],
                         'sha256': [r['importReference']['sha256'] for r in resources]})
        report['selected'] += 1
        report['labels'] += 'support-texture' in need
        report['cartons'] += bool(need - {'support-texture'})
    print(json.dumps(report))
    if args.dry_run or not games:
        print(json.dumps(selected, ensure_ascii=False, indent=1))
        return
    args.output.parent.mkdir(parents=True, exist_ok=True)
    packs = write_packaging_batches(args.output, {'version': 1, 'platform': args.platform,
                                                  'games': games}, payload)
    args.output.with_suffix('.selection.json').write_text(
        json.dumps(selected, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({**report, 'packs': packs}))


if __name__ == '__main__':
    main()
