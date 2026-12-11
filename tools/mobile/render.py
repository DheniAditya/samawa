import asyncio,sys,os,re
from playwright.async_api import async_playwright
# render.py in.svg out.jpg dpr
async def main(jobs):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for src,out,dpr in jobs:
            s=open(src).read(); m=re.search(r'viewBox="([\d.\s-]+)"',s); w,h=[float(x) for x in m.group(1).split()[2:4]]
            pg=await b.new_page(viewport={'width':int(round(w)),'height':int(round(h))},device_scale_factor=dpr)
            html=f'<html><body style="margin:0"><img src="file://{os.path.abspath(src)}" style="display:block;width:{w}px;height:{h}px"></body></html>'
            open('/tmp/r.html','w').write(html)
            await pg.goto('file:///tmp/r.html'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=out,type='jpeg',quality=84,clip={'x':0,'y':0,'width':w,'height':h})
            await pg.close()
        await b.close()
args=sys.argv[1:]; jobs=[(args[i],args[i+1],float(args[i+2])) for i in range(0,len(args),3)]
asyncio.run(main(jobs))
