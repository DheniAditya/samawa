"""Pisahkan cover SVG menjadi lapisan latar (bg) dan lapisan ornamen hidup (orn).

Pakai Chrome (Playwright) untuk mengukur kotak setiap elemen, lalu mengelompokkan ornamen
berdasarkan posisinya dan memberi kelas gerak. Hasil per desain di folder keluaran:
  bg.svg      cover tanpa ornamen bergerak (dirender jadi bg.jpg)
  orn.svg     hanya ornamen, sudah berisi CSS animasi
  corner-l.svg / corner-r.svg  ornamen samping untuk hiasan sudut section
  report.json
"""
import asyncio, json, sys, pathlib
from playwright.async_api import async_playwright

JS = r"""
(cfg) => {
  const svg = document.documentElement;
  const vb = svg.viewBox.baseVal; const W = vb.width, H = vb.height;
  const SKIP = new Set(['defs','style','metadata','title','desc','clipPath','mask','linearGradient','radialGradient','pattern','filter','symbol']);
  const box = el => { const r = el.getBoundingClientRect(); return {x:r.left, y:r.top, w:r.width, h:r.height}; };
  const hasImage = el => el.tagName === 'image' || !!el.querySelector('image') || /url\(#/.test(el.getAttribute('fill')||'') && false;
  const decided = []; let id = 0;
  function visit(el, depth) {
    for (const c of Array.from(el.children)) {
      if (SKIP.has(c.tagName)) continue;
      const b = box(c);
      if (b.w === 0 && b.h === 0) continue;
      const tag = 'orn' + (id++); c.setAttribute('data-k', tag);
      const outside = b.y >= H || b.y + b.h <= 0;
      if (outside) { decided.push({k:tag, kind:'outside'}); continue; }
      const img = hasImage(c);
      const wr = b.w / W, hr = b.h / H;
      const big = wr > 0.5 || hr > 0.75;
      if (c.tagName === 'g' && (big || img) && c.children.length > 1 && depth < 6) {
        // terlalu besar/berisi foto: telusuri isinya
        if (!img || c.querySelectorAll('*').length > c.querySelectorAll('image').length) { visit(c, depth + 1); continue; }
      }
      const isLine = (el) => { const ps = el.tagName === 'g' ? Array.from(el.querySelectorAll('path,line,polyline,circle,ellipse')) : [el];
        return ps.length > 0 && ps.length < 40 && ps.every(p => { const cs = getComputedStyle(p); return (cs.fill === 'none' || cs.fillOpacity === '0') && cs.stroke !== 'none'; }); };
      if (!img && big && c.tagName !== 'rect' && isLine(c)) { decided.push({k:tag, kind:'orn', zone:'xx', draw:true, area: wr * hr}); continue; }
      if (img || big) { decided.push({k:tag, kind:'static', why: img ? 'image' : 'big'}); continue; }
      const cx = (b.x + b.w/2) / W, cy = (b.y + b.h/2) / H;
      const area = wr * hr;
      if (area < 0.00015) { decided.push({k:tag, kind:'static', why:'tiny'}); continue; }
      // bingkai di tengah tetap diam
      if (c.tagName === 'rect' || (Math.abs(cx - 0.5) < 0.12 && (hr > 0.45 || wr > 0.45))) { decided.push({k:tag, kind:'static', why:'frame'}); continue; }
      // jenis gerak
      const paths = c.tagName === 'path' ? [c] : Array.from(c.querySelectorAll('path,line,polyline,circle,ellipse'));
      const strokeOnly = paths.length > 0 && paths.filter(p => { const cs = getComputedStyle(p); return (cs.fill === 'none' || cs.fillOpacity === '0') && cs.stroke !== 'none'; }).length / paths.length > 0.7;
      const col = cx < 0.34 ? 'l' : cx > 0.66 ? 'r' : 'c';
      const row = (b.y < H * 0.06 || cy < 0.28) ? 't' : (b.y + b.h > H * 0.94 || cy > 0.72) ? 'b' : 'm';
      decided.push({k:tag, kind:'orn', zone: row + col, draw: strokeOnly, area});
    }
  }
  visit(svg, 0);
  return {W, H, decided};
}
"""

CSS = """
.orn{transform-box:fill-box;animation-fill-mode:both}
.orn-swing{transform-origin:50% 0;animation:o-in 1.6s ease-out both,o-swing 6s ease-in-out infinite alternate}
.orn-grow{transform-origin:50% 100%;animation:o-grow 1.8s cubic-bezier(.2,.7,.2,1) both,o-breathe 7s ease-in-out infinite alternate}
.orn-sway-l{transform-origin:0 100%;animation:o-in 1.6s ease-out both,o-sway 6.5s ease-in-out infinite alternate}
.orn-sway-r{transform-origin:100% 100%;animation:o-in 1.6s ease-out both,o-sway-r 6.5s ease-in-out infinite alternate}
.orn-breathe{transform-origin:50% 50%;animation:o-in 1.6s ease-out both,o-breathe 6s ease-in-out infinite alternate}
.orn-top{animation:none}
.orn-still{animation:o-in .8s ease-out both}
.orn-soft{transform-origin:50% 50%;animation:o-in .7s ease-out both,o-soft 8s ease-in-out infinite alternate}
.orn-float{transform-origin:50% 50%;animation:o-in 1.2s ease-out both,o-float 4.5s ease-in-out infinite alternate}
.orn-draw path,.orn-draw rect,.orn-draw line,.orn-draw polyline,.orn-draw circle,.orn-draw ellipse{stroke-dasharray:1;stroke-dashoffset:1;animation:o-draw 4s ease-in-out forwards}
@keyframes o-in{from{opacity:0}to{opacity:1}}
@keyframes o-grow{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:scale(1)}}
@keyframes o-swing{from{transform:rotate(-2.2deg)}to{transform:rotate(2.2deg)}}
@keyframes o-sway{from{transform:rotate(-1.8deg)}to{transform:rotate(1.6deg)}}
@keyframes o-sway-r{from{transform:rotate(1.8deg)}to{transform:rotate(-1.6deg)}}
@keyframes o-breathe{from{transform:scale(1)}to{transform:scale(1.035)}}
@keyframes o-float{from{transform:translateY(0) rotate(0)}to{transform:translateY(-6px) rotate(4deg)}}
@keyframes o-soft{from{transform:scale(1)}to{transform:scale(1.012)}}
@keyframes o-draw{to{stroke-dashoffset:0}}
@media (prefers-reduced-motion:reduce){.orn,.orn *{animation:none!important;stroke-dasharray:none!important}}
"""

BUILD = r"""
([decided, css, mode]) => {
  const svg = document.documentElement;
  const ns = 'http://www.w3.org/2000/svg';
  const q = k => svg.querySelector('[data-k="' + k + '"]');
  const TYPE = {tl:'swing', tc:'swing', tr:'swing', ml:'sway-l', mr:'sway-r', mc:'soft', bl:'grow', bc:'grow', br:'grow', xx:'still', zz:'top'};
  const PROPS = ['fill','fill-opacity','fill-rule','stroke','stroke-width','stroke-opacity','stroke-linecap','stroke-linejoin','stroke-miterlimit','stroke-dasharray','font-family','font-size','color'];
  const zones = {}; const order = [];
  const prep = [];
  let seenOrn = false;
  for (const d of decided) {
    const el = q(d.k); if (!el) continue;
    if (d.kind === 'outside') { prep.push([el, 'rm']); continue; }
    // elemen diam yang berada DI ATAS ornamen (urutan dokumen) ikut lapisan atas supaya tumpukan tetap benar
    const above = d.kind === 'static' && seenOrn && d.why !== 'image';
    if (d.kind === 'orn') seenOrn = true;
    if (mode === 'bg') { if (d.kind === 'orn' || above) prep.push([el, 'rm']); continue; }
    if (above) { const chain = []; for (let a = el.parentNode; a && a !== svg; a = a.parentNode) chain.unshift(a); prep.push([el, 'orn', {zone: 'zz', draw: false}, chain]); continue; }
    if (d.kind !== 'orn') { prep.push([el, 'rm']); continue; }
    // simpan rantai leluhur (transform, clip, mask, filter, gaya) sebelum dipindah
    const chain = []; for (let a = el.parentNode; a && a !== svg; a = a.parentNode) chain.unshift(a);
    prep.push([el, 'orn', d, chain]);
  }
  for (const [el, act, d, chain] of prep) {
    if (act === 'rm') { el.remove(); continue; }
    if (!zones[d.zone]) { const z = document.createElementNS(ns, 'g'); z.setAttribute('class', 'orn orn-' + TYPE[d.zone]); z.dataset.zone = d.zone; zones[d.zone] = z; order.push(d.zone); }
    let top = null, cur = null;
    for (const a of chain) {
      const sh = a.cloneNode(false); sh.removeAttribute('id'); sh.removeAttribute('data-k');
      if (sh.getAttribute('style') && /display:\s*none/.test(sh.getAttribute('style'))) sh.style.removeProperty('display');
      if (cur) cur.appendChild(sh); else top = sh; cur = sh;
    }
    const inner = document.createElementNS(ns, 'g');
    if (d.draw) { inner.setAttribute('class', 'orn-draw'); [el, ...el.querySelectorAll('path,line,polyline,circle,ellipse')].forEach(p => { if (/^(path|line|polyline|circle|ellipse)$/.test(p.tagName)) p.setAttribute('pathLength', '1'); }); }
    inner.appendChild(el);
    if (cur) { cur.appendChild(inner); zones[d.zone].appendChild(top); } else zones[d.zone].appendChild(inner);
  }
  if (mode === 'orn') {
    // buang semua isi selain defs, lalu pasang zona
    for (const c of Array.from(svg.children)) if (!['defs','style'].includes(c.tagName)) c.remove();
    svg.querySelectorAll('image').forEach(n => n.remove());
    const rank = z => z === 'zz' ? 9 : (z === 'xx' || z === 'mc') ? 0 : 1;
    order.sort((a, b) => rank(a) - rank(b));
    order.forEach((z, i) => { const g = zones[z]; const delay = rank(z) === 0 ? 0 : Math.min(i * 0.3, 1.5); g.setAttribute('style', 'animation-delay:' + delay.toFixed(2) + 's,' + (delay + 1.8).toFixed(2) + 's'); svg.appendChild(g); });
    const st = document.createElementNS(ns, 'style'); st.textContent = css; svg.insertBefore(st, svg.firstChild);
  }
  svg.querySelectorAll('[data-k]').forEach(n => n.removeAttribute('data-k'));
  return new XMLSerializer().serializeToString(svg);
}
"""

CORNER = r"""
([css, zone, pad]) => {
  const src = document.documentElement;
  const z = src.querySelector('[data-zone="' + zone + '"]'); if (!z) return null;
  const r = z.getBoundingClientRect();
  const svg = src.cloneNode(false);
  src.querySelectorAll('defs').forEach(df => svg.appendChild(df.cloneNode(true)));
  const st = document.createElementNS('http://www.w3.org/2000/svg', 'style'); st.textContent = css; svg.appendChild(st);
  const g = z.cloneNode(true); g.setAttribute('style', 'animation-delay:0s,1.8s'); svg.appendChild(g);
  svg.setAttribute('viewBox', [r.left - pad, r.top - pad, r.width + pad * 2, r.height + pad * 2].map(v => Math.round(v)).join(' '));
  svg.setAttribute('width', Math.round(r.width + pad * 2)); svg.setAttribute('height', Math.round(r.height + pad * 2));
  svg.removeAttribute('preserveAspectRatio');
  return {svg: new XMLSerializer().serializeToString(svg), w: r.width, h: r.height};
}
"""

async def run(slugs, root, out):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 1200})
        report = {}
        for slug in slugs:
            src = 'file://' + str(pathlib.Path(root) / slug / 'cover.svg')
            od = pathlib.Path(out) / slug; od.mkdir(parents=True, exist_ok=True)
            await pg.goto(src); await pg.wait_for_timeout(300)
            dec = (await pg.evaluate(JS, {}))['decided']
            (od / 'bg.svg').write_text(await pg.evaluate(BUILD, [dec, CSS, 'bg']))
            orns = [d for d in dec if d['kind'] == 'orn']
            zones = {}
            for d in orns: zones[d['zone']] = zones.get(d['zone'], 0) + 1
            corners = {}
            if orns:
                await pg.goto(src); await pg.wait_for_timeout(300)
                dec = (await pg.evaluate(JS, {}))['decided']
                (od / 'orn.svg').write_text(await pg.evaluate(BUILD, [dec, CSS, 'orn']))
                await pg.goto('file://' + str(od / 'orn.svg')); await pg.wait_for_timeout(200)
                for side, cand in (('l', ['ml', 'bl', 'tl']), ('r', ['mr', 'br', 'tr'])):
                    best = None
                    for z in cand:
                        r = await pg.evaluate(CORNER, [CSS, z, 8])
                        if r and r['w'] > 60 and r['h'] > 60 and (not best or r['w'] * r['h'] > best[1]['w'] * best[1]['h']):
                            best = (z, r)
                    if best:
                        (od / f'corner-{side}.svg').write_text(best[1]['svg']); corners[side] = best[0]
            report[slug] = {'orn': len(orns), 'zones': zones, 'draw': sum(1 for d in orns if d['draw']), 'corners': corners}
            print(slug, report[slug], flush=True)
        (pathlib.Path(out) / 'report.json').write_text(json.dumps(report, indent=1))
        await b.close()

if __name__ == '__main__':
    asyncio.run(run(sys.argv[3:], sys.argv[1], sys.argv[2]))
