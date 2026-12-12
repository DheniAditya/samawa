"""Buat foto latar section (photo-m.jpg 780x1688 untuk HP, photo.jpg 1440x900 untuk laptop)
dari foto cover, mengambil bagian foto di luar panel teks cover supaya panel tidak ikut tampil.
Jalankan dari root repo: python3 tools/photos/section_photo.py"""
from PIL import Image, ImageFilter
T = 'public/templates/'
# slug: (file sumber, kotak potong (x0,y0,x1,y1) untuk HP, kotak untuk laptop atau None = kotak HP)
SRC = {
    'garden-cream':          ('bg.jpg',   (0, 120, 390, 964), None),
    'blue-purple-garden':    ('bg.jpg',   (520, 0, 936, 900), (0, 0, 1440, 900)),
    'garden-lilac':          ('bg.jpg',   (20, 60, 435, 900),  None),
    'white-full-of-flowers': ('bg.jpg',   (512, 0, 928, 900), (0, 0, 1440, 900)),
    'beach-sunset':          ('bg.jpg',   (900, 0, 1339, 950), (470, 0, 1440, 950)),
    'velvet-rose':           ('bg.jpg',   (20, 0, 435, 900),  None),
    'ivory-panel':           ('bg.jpg',   (0, 250, 300, 900), None),
    'white-peony':           ('bg-m.jpg', None, None),
    'blue-ribbon':           ('bg-m.jpg', None, None),
    'terracotta':            ('cover-m.jpg', None, None),
}
def cover(im, W, H):
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))
for slug, (f, bm, bd) in SRC.items():
    im = Image.open(T + slug + '/' + f).convert('RGB')
    if bm is None:  # sumber HP: ambil bagian foto di atas/bawah panel tengah lalu diperbesar + blur
        h = im.height
        bm = {'white-peony': (0, 0, im.width, int(h * .17)), 'blue-ribbon': (0, int(h * .70), im.width, h),
              'terracotta': (0, int(h * .52), im.width, h)}[slug]
    m = cover(im.crop(bm), 780, 1688)
    up = max(780 / (bm[2] - bm[0]), 1688 / (bm[3] - bm[1]))
    if up > 1.6: m = m.filter(ImageFilter.GaussianBlur(min(10, up * 1.6)))
    m.save(T + slug + '/photo-m.jpg', quality=78, optimize=True)
    d = cover(im.crop(bd or bm), 1440, 900)
    b2 = bd or bm
    upd = max(1440 / (b2[2] - b2[0]), 900 / (b2[3] - b2[1]))
    if upd > 1.3: d = d.filter(ImageFilter.GaussianBlur(min(14, upd * 2.2)))
    d.save(T + slug + '/photo.jpg', quality=78, optimize=True)
    print(slug, round(up, 2), round(upd, 2))
