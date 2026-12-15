"""Siapkan foto sumber: perkecil (sisi panjang 1800 px) + samarkan area wajah/merek/tulisan (spec 'blur', pecahan 0-1).
python3 prep.py /folder/foto  (foto bernama 01.jpg ... 20.jpg sesuai urutan kiriman)  ->  photos/<slug>.jpg"""
import os, sys
from PIL import Image, ImageFilter, ImageDraw, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from specs_foto6 import SPECS

src = sys.argv[1]
os.makedirs(f'{HERE}/photos', exist_ok=True)
for sp in SPECS:
    im = ImageOps.exif_transpose(Image.open(f"{src}/{sp['src']:02d}.jpg")).convert('RGB')
    k = 1800 / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    W, H = im.size
    for x0, y0, x1, y1 in sp['blur']:
        bl = im.filter(ImageFilter.GaussianBlur(W * .035))
        m = Image.new('L', im.size, 0)
        ImageDraw.Draw(m).rectangle([x0 * W, y0 * H, x1 * W, y1 * H], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(W * .03))
        im = Image.composite(bl, im, m)
    im.save(f"{HERE}/photos/{sp['slug']}.jpg", quality=84, optimize=True)
    print(sp['slug'], im.size)
