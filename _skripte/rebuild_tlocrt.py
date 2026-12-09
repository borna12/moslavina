import fitz, io
from PIL import Image, ImageDraw

doc = fitz.open('Crkveni jarak_poucni infopaneli.pdf')
info = doc.extract_image(152)
base = Image.open(io.BytesIO(info['image'])).convert('RGB')
m = Image.open(io.BytesIO(doc.extract_image(info['smask'])['image'])).convert('L')
if m.size != base.size:
    m = m.resize(base.size)
img = Image.composite(base, Image.new('RGB', base.size, (255, 255, 255)), m)
img = img.crop((14, 14, 600, 562))
ImageDraw.Draw(img).rectangle([440, -1, 600, 85], fill=(255, 255, 255))
ImageDraw.Draw(img).rectangle([-1, -1, 18, 80], fill=(255, 255, 255))

g = img.convert('L')
a = g.point(lambda v: 0 if v >= 205 else min(255, int((205 - v) * 255 / 95)))
bbox = a.getbbox()
pad = int(max(bbox[2] - bbox[0], bbox[3] - bbox[1]) * 0.02)
box = (max(0, bbox[0] - pad), max(0, bbox[1] - pad),
       min(a.width, bbox[2] + pad), min(a.height, bbox[3] + pad))
a = a.crop(box)
out = Image.new('RGBA', a.size, (17, 43, 34, 255))
out.putalpha(a)
out.thumbnail((1200, 1200), Image.LANCZOS)

p = Image.new('P', out.size)
p.putdata(list(out.getchannel('A').getdata()))
pal = []
for _ in range(256):
    pal += [17, 43, 34]
p.putpalette(pal)
p.info['transparency'] = bytes(range(256))
p.save('assets/img/ilustracije/samostan-tlocrt.png', optimize=True)
print(out.size)
