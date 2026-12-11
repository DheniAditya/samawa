import json,os,shutil,re
from PIL import Image,ImageFilter,ImageDraw
M=json.load(open('mids.json'))
NEW=['yellow-riso-flower','yellow-red-crayon','pink-lily','ivory-hibiscus','pink-one-line','terracotta','white-peony','scribble-rose','aisyah-rafi']
REPO='/home/claude/samawa/public/templates'
info={}
def center_color(im):
    w,h=im.size; c=im.crop((int(w*.3),int(h*.4),int(w*.7),int(h*.6))).resize((1,1),Image.LANCZOS).getpixel((0,0))
    return '#%02X%02X%02X'%c[:3]
ONLY=os.environ.get('ONLY','').split()
for s,d in M.items():
    if ONLY and s not in ONLY: continue
    H=d['H']; src=f'final/{s}'; dst=f'{REPO}/{s}'; os.makedirs(dst,exist_ok=True)
    cov=Image.open(f'{src}/cover-m.jpg').convert('RGB')
    # cover-m, bg-m, orn-m
    shutil.copy(f'{src}/cover-m.jpg',f'{dst}/cover-m.jpg')
    has_orn=os.path.exists(f'{src}/orn-m.svg')
    for f in ('bg-m.jpg','orn-m.svg'):
        if os.path.exists(f'{dst}/{f}'): os.remove(f'{dst}/{f}')
    if has_orn:
        shutil.copy(f'{src}/bg-m.jpg',f'{dst}/bg-m.jpg'); shutil.copy(f'{src}/orn-m.svg',f'{dst}/orn-m.svg')
    # thumb 450x800 dari cover-m; teks maks ~70%
    ch=390*16/9; mid=d['mid']; cy=max(0,(H-ch)*0.35)
    if (mid-cy)/ch>0.72: cy=min(H-ch,max(0,mid-0.70*ch))
    k=cov.width/390
    th=cov.crop((0,int(cy*k),cov.width,int((cy+ch)*k))).resize((450,800),Image.LANCZOS); th.save(f'{dst}/thumb.jpg',quality=84)
    ty=round((mid-cy)/ch*100); tpos=round(cy/(H-ch)*100) if H>ch else 50
    info[s]=dict(thumb_text_y=ty,thumb_y=tpos,has_orn=has_orn,center_color_m=center_color(cov))
    if s in NEW:
        # versi laptop: latar blur dari artwork HP + artwork HP utuh di tengah
        W,HH=1440,900
        big=cov.resize((W,int(cov.height*W/cov.width)),Image.LANCZOS)
        top=max(0,int((big.height-HH)*0.4)); back=big.crop((0,top,W,top+HH)).filter(ImageFilter.GaussianBlur(36))
        cc=Image.new('RGB',(W,HH),info[s]['center_color_m']); back=Image.blend(back,cc,0.25)
        aw=round(390*HH/H)
        def comp(art):
            im=back.copy(); a=art.resize((aw,HH),Image.LANCZOS)
            sh=Image.new('L',(W,HH),0); ImageDraw.Draw(sh).rectangle([(W-aw)//2,0,(W+aw)//2,HH],fill=60); sh=sh.filter(ImageFilter.GaussianBlur(24))
            im.paste(Image.new('RGB',(W,HH),(0,0,0)),(0,0),sh)
            im.paste(a,((W-aw)//2,0)); return im
        comp(cov).save(f'{dst}/cover.jpg',quality=84)
        info[s]['desk_center']=center_color(cov)
        if has_orn:
            comp(Image.open(f'{src}/bg-m.jpg').convert('RGB')).save(f'{dst}/bg.jpg',quality=84)
            o=open(f'{src}/orn-m.svg').read()
            # bungkus orn-m ke kanvas 1440x900 di tengah
            import xml.dom.minidom as md
            dd=md.parseString(o.encode()); r=dd.documentElement
            for a in ('width','height','x','y'):
                if r.hasAttribute(a): r.removeAttribute(a)
            r.setAttribute('x',f'{(W-aw)/2:.1f}'); r.setAttribute('y','0'); r.setAttribute('width',str(aw)); r.setAttribute('height',str(HH))
            inner=r.toxml()
            outer=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HH}" viewBox="0 0 {W} {HH}" preserveAspectRatio="xMidYMid slice">{inner}</svg>'
            open(f'{dst}/orn.svg','w').write(outer)
        else:
            for f in ('bg.jpg','orn.svg'):
                if os.path.exists(f'{dst}/{f}'): os.remove(f'{dst}/{f}')
        for side in 'lr':
            c=f'split_out/{s}/corner-{side}.svg'
            if os.path.exists(c): shutil.copy(c,f'{dst}/corner-{side}.svg')
        info[s]['corners']={side:f'templates/{s}/corner-{side}.svg' for side in 'lr' if os.path.exists(f'{dst}/corner-{side}.svg')}
old=json.load(open('info.json')) if os.path.exists('info.json') else {}
old.update(info); json.dump(old,open('info.json','w'),indent=1); print(json.dumps(info))
