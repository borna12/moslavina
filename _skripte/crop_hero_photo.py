from PIL import Image

src = Image.open('slike/IMG_20211017_115435.jpg')
W, H = src.size
target_ratio = 560 / 520
crop_w = round(H * target_ratio)
x0 = (W - crop_w) // 2
im = src.crop((x0, 0, x0 + crop_w, H)).resize((1120, 1040), Image.LANCZOS)
im.save('assets/img/hero-gora.jpg', quality=86, optimize=True, progressive=True)
print('saved', im.size)
