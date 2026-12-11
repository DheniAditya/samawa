import asyncio,glob,os,json
from playwright.async_api import async_playwright
C=json.load(open('COVER.json'))
JS=r"""(H)=>{const s=document.documentElement;const R=e=>e.getBoundingClientRect();
const t=[...s.querySelectorAll('text')].map(R).filter(b=>b.top>80&&b.bottom<H&&b.width>0);
return [Math.min(...t.map(b=>b.top)),Math.max(...t.map(b=>b.bottom))]}"""
async def main():
    out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':900})
        for s,H in C.items():
            await pg.goto('file://'+os.path.abspath(f'src/{s}.svg')); await pg.wait_for_timeout(250)
            top,bot=await pg.evaluate(JS,H); mid=(top+bot)/2
            out[s]=dict(H=H,top=round(top),bot=round(bot),mid=round(mid))
        await b.close()
    VH=844
    for s,d in out.items():
        H=d['H'];mid=d['mid']
        if H<=VH: pos='top'; y=mid/H*100
        else:
            # pilih posisi supaya blok teks muat
            y_top=mid/VH*100; y_bot=(mid-(H-VH))/VH*100
            pos,y=('top',y_top) if d['bot']<=VH-10 else ('bottom',y_bot)
        ch=round(390*16/9); cy=max(0,(H-ch)*0.35); ty=(mid-cy)/ch*100
        d.update(m_pos=pos,m_text_y=round(y),thumb_text_y=round(ty),text_y=round(mid/H*100))
        print(s,d)
    json.dump(out,open('mids.json','w'),indent=1)
asyncio.run(main())
