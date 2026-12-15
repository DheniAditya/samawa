"""Render SVG dengan Chrome. python3 render.py <dpr> in.svg out.(png|jpg) ...  (tinggi diambil dari viewBox)"""
import asyncio, sys, os, re
from playwright.async_api import async_playwright


async def main(dpr, pairs):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        for src, out in pairs:
            head = open(src).read(3000)
            w, h = [float(x) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', head).groups()]
            pg = await b.new_page(viewport={'width': int(w), 'height': min(int(h), 4000)}, device_scale_factor=dpr)
            open('/tmp/_r.html', 'w').write(f'<html><body style="margin:0"><img src="file://{os.path.abspath(src)}" style="display:block;width:{w}px;height:{h}px"></body></html>')
            await pg.goto('file:///tmp/_r.html'); await pg.wait_for_timeout(700)
            kw = dict(path=out, full_page=True)
            if out.endswith('.jpg'): kw.update(type='jpeg', quality=84)
            await pg.screenshot(**kw); await pg.close()
        await b.close()

a = sys.argv[1:]
asyncio.run(main(float(a[0]), [(a[i], a[i + 1]) for i in range(1, len(a), 2)]))
