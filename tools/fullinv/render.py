"""render.py file.svg… → /home/claude/fiprev/<nama>.png (Chrome, via <img>)"""
import sys, asyncio, os, re
from playwright.async_api import async_playwright
async def main(files):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for fp in files:
            s = open(fp).read(300)
            W = int(re.search(r'width="(\d+)"', s).group(1)); H = float(re.search(r'height="([\d.]+)"', s).group(1))
            sc = float(os.environ.get('SC', '1'))
            pg = await b.new_page(viewport={'width': int(W * sc), 'height': int(H * sc)}, device_scale_factor=1)
            hp = os.path.abspath(fp) + '.html'
            open(hp, 'w').write(f'<html><body style="margin:0"><img src="{os.path.basename(fp)}" style="width:{W*sc}px;display:block"></body></html>')
            await pg.goto('file://' + hp)
            await pg.wait_for_load_state('load'); await pg.wait_for_timeout(2600)
            out = '/home/claude/fiprev/' + os.path.basename(fp).replace('.svg', '.png')
            await pg.screenshot(path=out, timeout=180000); await pg.close(); os.remove(hp); print(out)
        await b.close()
asyncio.run(main(sys.argv[1:]))
