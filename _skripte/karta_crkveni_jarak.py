"""Izrađuje web-kartu staze Crkveni jarak iz službenog PDF-a.

Pokretanje:  python _skripte/karta_crkveni_jarak.py

Rezultat: assets/img/karta-crkveni-jarak.jpg (2400 px širine)
te ispis postotnih koordinata hotspotova za assets/js/trail.js.
"""
import fitz
import numpy as np
from PIL import Image

SRC = 'Crkveni jarak_karta staze_za 3 ulaza.pdf'
OUT = 'assets/img/karta-crkveni-jarak.jpg'

# Isječak karte bez naslova i donjeg informativnog bloka.
CROP = fitz.Rect(70, 700, 3410, 3130)
DPI = 160

# Boja podloge u PDF-u i ciljna boja portala.
BG = np.array([151, 217, 231], dtype=np.float32)
TARGET = np.array([217, 239, 228], dtype=np.float32)

# (naziv, x, y) u PDF koordinatama; točke pročitane iz vektorskih lidera karte.
# U trail.js neke su točke pomaknute do 1 % radi preklapanja oznaka na malom zaslonu.
POINTS = {
    '1 prizemni': (1206, 2666),
    '2 granit': (1372, 2528),
    '3 strukture': (1561, 2353),
    '4 samostan': (1870, 2250),
    '5 grmlje': (2045, 1981),
    '6 drveće': (2082, 1663),
    '7 geodinamika': (2045, 1314),
    '8 vis': (1911, 2353),
    'H humka': (2073, 1190),
    'J jezero': (925, 2522),
    'Z zakloniste': (1401, 2433),
}


def main():
    doc = fitz.open(SRC)
    page = doc[0]
    pix = page.get_pixmap(dpi=DPI, clip=CROP)
    im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)

    arr = np.asarray(im).astype(np.float32)
    dist = np.linalg.norm(arr - BG, axis=2)
    alpha = np.clip(1.0 - dist / 42.0, 0.0, 1.0)[..., None]
    arr = arr * (1 - alpha) + TARGET * alpha
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    target_w = 2400
    im = im.resize((target_w, round(im.height * target_w / im.width)), Image.LANCZOS)
    im.save(OUT, quality=90, optimize=True, progressive=True)
    print('Spremljeno:', OUT, im.size)

    print('Hotspotovi (left %, top %):')
    for name, (x, y) in POINTS.items():
        left = (x - CROP.x0) / CROP.width * 100
        top = (y - CROP.y0) / CROP.height * 100
        print(f'  {name}: {left:.2f}, {top:.2f}')


if __name__ == '__main__':
    main()
