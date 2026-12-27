"""Brings the owner's Excel list and photo folder into the website.

Run: python3 tools/import_products.py LIST.xlsx PHOTO_FOLDER   then: python3 build.py
Needs openpyxl and Pillow. Writes data/products.json and site/photos/.
Prices, costs and any other unknown columns are never written, because the repository is public.
"""
import io, json, pathlib, re, shutil, sys
from openpyxl import load_workbook
from PIL import Image, ImageCms, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAMES = {
    'sku': ('sku', 'sku code', 'item code', 'product code', 'code'),
    'name': ('name', 'product name', 'item name', 'product', 'title'),
    'category': ('category', 'type', 'product type', 'jewellery type'),
    'material': ('material', 'materials', 'metal'),
    'size': ('size', 'dimensions', 'length'),
    'weight': ('weight', 'net weight'),
    'colour': ('colour', 'color'),
    'description': ('description', 'desc', 'details', 'product description'),
    'photos': ('photos', 'photo', 'images', 'image', 'photo names', 'image names', 'photo file names'),
}
PICTURES = {'.jpg', '.jpeg', '.png', '.webp'}

def text(v):
    if v is None: return ''
    if isinstance(v, float) and v.is_integer(): v = int(v)
    return re.sub(r'[ \t]+', ' ', str(v)).strip()

def read_rows(path):
    for sheet in load_workbook(path, data_only=True, read_only=True).worksheets:
        columns = None
        for row in sheet.iter_rows(values_only=True):
            cells = [text(c) for c in row]
            if columns is None:
                heads = [re.sub(r'\([^)]*\)|[^a-z ]', '', c.lower()).strip() for c in cells]
                found = {k: next((heads.index(n) for n in names if n in heads), None) for k, names in NAMES.items()}
                if found['sku'] is not None and found['name'] is not None:
                    columns = found
                    known = set(found.values())
                    grams = found['weight'] is not None and re.search(r'\bg(ms?|rams?)?\b', cells[found['weight']].lower())
                    print('Columns left out:', ', '.join(c for i, c in enumerate(cells) if c and i not in known) or 'none')
            elif any(cells):
                item = {k: cells[i] if i is not None and i < len(cells) else '' for k, i in columns.items()}
                if grams and re.fullmatch(r'[\d.]+', item['weight']): item['weight'] += ' g'
                yield item
        if columns: return
    sys.exit('No row with both a SKU and a Name heading was found in the Excel file.')

def shrink(source, target):
    im = Image.open(source)
    profile = im.info.get('icc_profile')
    im = ImageOps.exif_transpose(im)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        im = Image.alpha_composite(Image.new('RGBA', im.size, 'white'), im)
    if profile and im.mode == 'RGB':
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(profile)), ImageCms.createProfile('sRGB'))
    im = im.convert('RGB')
    im.thumbnail((1400, 1400))
    clean = Image.new('RGB', im.size)  # a new image carries no location or camera data
    clean.paste(im)
    clean.save(target, 'WEBP', quality=82)
    return clean.size

def owner(photo, codes):
    if photo.parent.name.lower() in codes: return photo.parent.name.lower()
    return max((c for c in codes if re.match(re.escape(c) + r'(?![a-z0-9])', photo.stem.lower())), key=len, default=None)

def main(excel, folder):
    files = sorted(p for p in pathlib.Path(folder).rglob('*') if p.is_file() and not p.name.startswith('.'))
    pictures = [p for p in files if p.suffix.lower() in PICTURES]
    notes = [f'{p.name}: not a JPG, PNG or WebP photo' for p in files if p.suffix.lower() not in PICTURES | {'.xlsx'}]
    items, slugs, used, jobs = [], set(), set(), []
    rows = list(read_rows(excel))
    codes = {r['sku'].lower() for r in rows if r['sku']}
    for row in rows:
        if not row['sku'] or not row['name']:
            notes.append(f'Row skipped, SKU or name is missing: {row["sku"] or row["name"]}'); continue
        slug = re.sub(r'[^a-z0-9]+', '-', row['sku'].lower()).strip('-')
        if not slug or slug in slugs: sys.exit(f'SKU repeated or not usable: {row["sku"]}')
        slugs.add(slug)
        wanted = [w.strip().lower() for w in re.split(r'[,;\n]', row.pop('photos')) if w.strip()]
        code = row['sku'].lower()
        if wanted:
            mine = []
            for w in wanted:
                hit = [p for p in pictures if w in (p.name.lower(), p.stem.lower())]
                if hit: mine.append(hit[0])
                else: notes.append(f'{row["sku"]}: photo "{w}" not found')
        else:  # NM-1 must not pick up the photos of NM-10
            mine = [p for p in pictures if owner(p, codes) == code]
        if not mine: notes.append(f'{row["sku"]}: no photo')
        for k in ('material', 'size', 'description'):
            if not row[k]: notes.append(f'{row["sku"]}: {k} is empty')
        if re.fullmatch(r'[\d.]+', row['weight']): notes.append(f'{row["sku"]}: weight has no unit')
        used.update(mine)
        jobs.append(mine)
        items.append({**row, 'slug': slug})
    if not items: sys.exit('The Excel file has no products.')
    out, fresh = ROOT/'site/photos', ROOT/'site/photos.new'
    shutil.rmtree(fresh, ignore_errors=True)
    fresh.mkdir(parents=True)
    for item, mine in zip(items, jobs):
        item['photos'] = []
        for i, p in enumerate(mine, 1):
            name = f'{item["slug"]}-{i}.webp'
            w, h = shrink(p, fresh/name)
            item['photos'].append({'file': name, 'w': w, 'h': h})
    shutil.rmtree(out, ignore_errors=True)
    fresh.rename(out)
    (ROOT/'data/products.json').write_text(json.dumps(items, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    notes += [f'{p.name}: photo does not match any SKU' for p in pictures if p not in used]
    print(f'{len(items)} products, {sum(map(len, jobs))} photos')
    print('\n'.join(['To check:'] + notes) if notes else 'Nothing to check.')

if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
