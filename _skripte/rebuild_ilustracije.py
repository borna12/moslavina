import fitz, io, os
from PIL import Image, ImageDraw

PDF = 'Crkveni jarak_poucni infopaneli.pdf'
OUT = 'assets/img/ilustracije'
os.makedirs(OUT, exist_ok=True)
doc = fitz.open(PDF)
COLOR = (17, 43, 34)

# name -> (page_index, xref)
RAW = {
    'zimzelen':       (1, 14),
    'kopitnjak':      (1, 16),
    'bujad':          (1, 18),
    'jelenja-paprat': (1, 22),
    'veprina':        (2, 30),
    'kuna':           (2, 32),
    'jelen':          (2, 34),
    'bukva':          (3, 50),
    'grab':           (3, 52),
    'mahovina':       (3, 54),
    'granit':         (4, 71),
    'turmalin':       (4, 79),
    'pavlinski-grb':  (8, 150),
    'hrast-grana':    (3, 48),
}


def composite(xref):
    info = doc.extract_image(xref)
    base = Image.open(io.BytesIO(info['image'])).convert('RGB')
    sm = info.get('smask')
    if sm:
        m = Image.open(io.BytesIO(doc.extract_image(sm)['image'])).convert('L')
        if m.size != base.size:
            m = m.resize(base.size)
        return Image.composite(base, Image.new('RGB', base.size, (255, 255, 255)), m)
    return base


def trim_luma(img, pad_frac=0.02, bg_thr=200, scale=255.0 / 150.0):
    g = img.convert('L')
    # alpha: bjeline prozirne, crte tamne
    a = g.point(lambda v: 0 if v >= bg_thr else min(255, int((bg_thr - v) * scale)))
    bbox = a.getbbox()
    if bbox:
        pad = int(max(bbox[2] - bbox[0], bbox[3] - bbox[1]) * pad_frac)
        box = (max(0, bbox[0] - pad), max(0, bbox[1] - pad),
               min(img.width, bbox[2] + pad), min(img.height, bbox[3] + pad))
        a = a.crop(box)
    out = Image.new('RGBA', a.size, COLOR + (255,))
    out.putalpha(a)
    out.thumbnail((1200, 1200), Image.LANCZOS)
    return out


def save(name, im):
    # paletni PNG: jedna boja + alfa u indeksu (puno manje od RGBA)
    a = im.getchannel('A')
    p = Image.new('P', im.size)
    p.putdata(list(a.getdata()))
    pal = []
    for _ in range(256):
        pal += list(COLOR)
    p.putpalette(pal)
    p.info['transparency'] = bytes(range(256))
    path = f'{OUT}/{name}.png'
    p.save(path, optimize=True)
    print(f'{name:16s} {im.size[0]}x{im.size[1]}')


for name, (pi, xref) in RAW.items():
    img = composite(xref)
    if name == 'hrast-grana':
        # grancica s zirovima: desni dio ilustracije, bez komadica debla
        img = img.crop((int(img.width * 0.345), int(img.height * 0.29),
                        img.width, int(img.height * 0.85)))
        ImageDraw.Draw(img).rectangle([-1, -1, 175, 220], fill=(255, 255, 255))
    save(name, trim_luma(img))

# granice-ploca: vektorski crtez s natpisima, render stranice
page = doc[5]
clip = fitz.Rect(55 * 1.6, 1488 * 1.6, 745 * 1.6, 2035 * 1.6)
pix = page.get_pixmap(dpi=260, clip=clip)
img = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
save('granice-ploca', trim_luma(img, pad_frac=0.015))

# samostan-tlocrt: skica iz biljeznice, bez hrpta i teksta
img = composite(152).crop((14, 14, 600, 562))
ImageDraw.Draw(img).rectangle([440, -1, 600, 85], fill=(255, 255, 255))
ImageDraw.Draw(img).rectangle([-1, -1, 18, 80], fill=(255, 255, 255))
save('samostan-tlocrt', trim_luma(img))
