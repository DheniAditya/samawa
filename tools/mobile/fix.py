import asyncio,sys,json,os
from playwright.async_api import async_playwright
# fix.py file.svg '[[x1,y1,x2,y2],...]'  -> hapus elemen yang kotaknya sepenuhnya di dalam salah satu area
JS=r"""(zones)=>{const s=document.documentElement;const R=e=>e.getBoundingClientRect();let n=0;
const all=[...s.querySelectorAll('*')].filter(e=>!e.closest('defs,clipPath,mask,pattern,symbol,style')&&!['svg','defs','style','stop'].includes(e.tagName));
for(const e of all){ if(!e.isConnected) continue; const b=R(e); if(b.width==0&&b.height==0) continue;
 if(zones.some(z=>b.left>=z[0]&&b.top>=z[1]&&b.right<=z[2]&&b.bottom<=z[3])){e.remove();n++;}}
return [n,new XMLSerializer().serializeToString(s)];}"""
async def main(f,z):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':900})
        await pg.goto('file://'+os.path.abspath(f)); await pg.wait_for_timeout(300)
        n,s=await pg.evaluate(JS,z); open(f,'w').write(s); print(f,'removed',n)
        await b.close()
asyncio.run(main(sys.argv[1],json.loads(sys.argv[2])))
