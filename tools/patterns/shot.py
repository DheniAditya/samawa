import asyncio,sys,os,glob
from playwright.async_api import async_playwright
async def main(files,dpr,out_ext):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for src,out in files:
            import re
            s=open(src).read(1000); w,h=[float(x) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',s).groups()]
            pg=await b.new_page(viewport={'width':int(w),'height':int(h)},device_scale_factor=dpr)
            open('/tmp/r2.html','w').write(f'<html><body style="margin:0"><img src="file://{os.path.abspath(src)}" style="display:block;width:{w}px;height:{h}px"></body></html>')
            await pg.goto('file:///tmp/r2.html'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=out,type='jpeg',quality=84); await pg.close()
        await b.close()
a=sys.argv[1:]; dpr=float(a[0]); files=[(a[i],a[i+1]) for i in range(1,len(a),2)]
asyncio.run(main(files,dpr,'jpg'))
