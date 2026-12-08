"""Buang hiasan kecil yang menempel pada teks contoh (garis pemisah, ikon tombol, ikon menu ≡)
di area cover, supaya tidak bertabrakan dengan teks undangan yang ditampilkan ulang.
Pakai: python3 clean_text_decor.py in.svg out.svg cover_height
"""
import asyncio, sys
from playwright.async_api import async_playwright

JS = r"""
([coverH, minY, maxX, maxY]) => {
  const svg = document.documentElement;
  const vb = svg.viewBox.baseVal; const W = vb.width;
  const H = coverH;
  const R = el => { const r = el.getBoundingClientRect(); return {x:r.left, y:r.top, w:r.width, h:r.height}; };
  const texts = Array.from(svg.querySelectorAll('text')).map(R).filter(b => b.y < H && b.w > 0 && b.y > H * 0.06 && b.y >= minY && b.x < W * maxX);
  const dx = W * 0.02, dy = H * 0.035;
  let zones = texts.map(b => ({x1:b.x - dx, y1:b.y - dy, x2:b.x + b.w + dx, y2:b.y + b.h + dy}));
  if (W < 600 && texts.length) {
    // versi HP: satu kolom teks di tengah
    const top = Math.min(...texts.map(b => b.y)), bot = Math.max(...texts.map(b => b.y + b.h));
    zones = [{x1: W * 0.15, y1: top - dy, x2: W * 0.85, y2: Math.min(bot + dy, maxY)}];
  }
  const inZone = b => { const cx = b.x + b.w/2, cy = b.y + b.h/2; return zones.some(z => cx >= z.x1 && cx <= z.x2 && cy >= z.y1 && cy <= z.y2); };
  const SKIP = new Set(['svg','defs','style','text','tspan','clipPath','mask','linearGradient','radialGradient','stop','pattern','filter','symbol','image','title','desc','metadata']);
  const removed = [];
  const all = Array.from(svg.querySelectorAll('*')).filter(el => !SKIP.has(el.tagName) && !el.closest('defs,clipPath,mask,pattern,symbol'));
  for (const el of all) {
    if (!el.isConnected) continue;
    if (el.querySelector('image,text')) continue;
    const b = R(el);
    if (b.w === 0 && b.h === 0) continue;
    if (b.y > H) continue;
    const small = b.w < W * (W < 600 ? 0.55 : 0.4) && b.h < H * 0.06;
    const navIcon = W < 600 && b.y < H * 0.07 && b.w < W * 0.12 && b.h < H * 0.04 && b.x > W * 0.8;
    if ((small && inZone(b)) || navIcon) { removed.push(el.tagName + ' ' + Math.round(b.x) + ',' + Math.round(b.y) + ' ' + Math.round(b.w) + 'x' + Math.round(b.h)); el.remove(); }
  }
  return {removed, svg: new XMLSerializer().serializeToString(svg)};
}
"""

async def main(src, out, h, miny, maxx, maxy):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 1200})
        await pg.goto('file://' + src); await pg.wait_for_timeout(300)
        r = await pg.evaluate(JS, [h, miny, maxx, maxy])
        open(out, 'w').write(r['svg'])
        print(src.split('/')[-1], 'removed', len(r['removed']), r['removed'][:6])
        await b.close()

asyncio.run(main(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 0, float(sys.argv[5]) if len(sys.argv) > 5 else 1.0, int(sys.argv[6]) if len(sys.argv) > 6 else 99999))
