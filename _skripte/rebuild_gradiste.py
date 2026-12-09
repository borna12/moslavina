import fitz
from PIL import Image
import numpy as np

doc = fitz.open('KUTINA_table_CMYK.pdf')
page = doc[3]
clip = fitz.Rect(172, 1680, 692, 2225)
pix = page.get_pixmap(dpi=220, clip=clip)
img = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
a = np.array(img).astype(np.int16)
r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
# zuta (krug i natpis) -> prozirno
yellow = (r > 170) & (g > 110) & (b < 120)
lum = (0.299 * r + 0.587 * g + 0.114 * b)
alpha = np.clip((lum - 120) * 255 / 100, 0, 255).astype(np.uint8)
alpha[yellow] = 0
al = Image.fromarray(alpha, 'L')
# bez tanke staze uz desni rub
al = al.crop((0, 0, 1390, al.height))
bbox = al.getbbox()
pad = int(max(bbox[2] - bbox[0], bbox[3] - bbox[1]) * 0.02)
box = (max(0, bbox[0] - pad), max(0, bbox[1] - pad),
       min(al.width, bbox[2] + pad), min(al.height, bbox[3] + pad))
al = al.crop(box)
out = Image.new('RGBA', al.size, (255, 255, 255, 255))
out.putalpha(al)
out.thumbnail((1100, 1100), Image.LANCZOS)

# paletni PNG: bijela + alfa
aa = out.getchannel('A')
p = Image.new('P', out.size)
p.putdata(list(aa.getdata()))
pal = []
for _ in range(256):
    pal += [255, 255, 255]
p.putpalette(pal)
p.info['transparency'] = bytes(range(256))
p.save('assets/img/turski-stol-gradiste.png', optimize=True)
out = p.convert('RGBA')
print(out.size)

bg = Image.new('RGBA', out.size, (17, 43, 34, 255))
Image.alpha_composite(bg, out).convert('RGB').save('_tekst/gradiste_new.png')
