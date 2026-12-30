import re,html as H
JARAK="<div style=\"height:48px\"></div>"
# ---------- warna ----------
def rgb(h):
    h=h.lstrip('#'); h=''.join(c*2 for c in h) if len(h)==3 else h
    return [int(h[i:i+2],16) for i in (0,2,4)]
def mix(a,b,t):
    x,y=rgb(a),rgb(b); return '#%02X%02X%02X'%tuple(round(p*(1-t)+q*t) for p,q in zip(x,y))
def lum(h):
    f=lambda c:(c/255/12.92) if c/255<=.03928 else ((c/255+.055)/1.055)**2.4
    r,g,b=map(f,rgb(h)); return .2126*r+.7152*g+.0722*b
def cr(a,b):
    x,y=sorted((lum(a),lum(b)),reverse=True); return (x+.05)/(y+.05)
def redup(f,b,t):
    while t>0:
        c=mix(f,b,t)
        if cr(c,b)>=4.7: return c
        t-=.03
    return f
def on(bg,*c):
    for k in c:
        if cr(bg,k)>=4.6: return k
    return max(list(c)+['#FFFFFF','#121212'],key=lambda k:cr(bg,k))
# ---------- ikon ----------
IK={'book':'M12 6C9 4 6 4 3 5v14c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1zM12 6v14','flask':'M9 3h6M10 3v6l-5 9c-1 2 0 3 2 3h10c2 0 3-1 2-3l-5-9V3M8 15h8','heart':'M12 20S4 15 4 9a4 4 0 0 1 8-1 4 4 0 0 1 8 1c0 6-8 11-8 11z','star':'M12 3l2.700 5.800 6.300.800-4.600 4.300 1.200 6.200L12 17l-5.600 3.100 1.200-6.200L3 9.600l6.300-.800z','doc':'M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6','pin':'M12 21s7-6.500 7-12a7 7 0 0 0-14 0c0 5.500 7 12 7 12zM12 11.500a2.500 2.500 0 1 0 0-5 2.500 2.500 0 0 0 0 5z','cal':'M4 6h16v14H4zM4 10h16M8 3v5M16 3v5','phone':'M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1C11 20 4 13 4 5a1 1 0 0 1 1-1z','mail':'M3 6h18v12H3zM3 7l9 7 9-7','clock':'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3 2','gear':'M12 15.500a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7zM12 2v4M12 18v4M2 12h4M18 12h4M5 5l2.800 2.800M16.200 16.200L19 19M19 5l-2.800 2.800M7.800 16.200L5 19','truck':'M2 6h12v11H2zM14 10h4l4 4v3h-8M6 20a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM17 20a2 2 0 1 0 0-4 2 2 0 0 0 0 4z','shield':'M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6zM9 12l2 2 4-4','leaf':'M5 19C4 10 10 4 20 4c0 10-6 16-15 15zM5 19l8-8','chat':'M4 5h16v11H10l-5 4v-4H4zM8 10h8','bolt':'M13 2L5 14h6l-1 8 8-12h-6z','home':'M3 11l9-8 9 8M5 10v10h14V10M10 20v-6h4v6','users':'M9 11a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7zM2 20c0-4 3-6 7-6s7 2 7 6M16 4a3.500 3.500 0 0 1 0 7M18 14c2.500.500 4 2.500 4 6','art':'M12 3a9 9 0 1 0 0 18c2 0 2-2 1-3s0-3 2-3h3c2 0 3-1 3-3 0-5-4-9-9-9zM7.500 11.500h.01M10 7.500h.01M14.500 7.500h.01M17 11h.01','cup':'M7 4h10v6a5 5 0 0 1-10 0zM7 6H3c0 4 2 5 4 5M17 6h4c0 4-2 5-4 5M12 15v4M8 20h8','box':'M3 7l9-4 9 4v10l-9 4-9-4zM3 7l9 4 9-4M12 11v10','tool':'M14 6a4 4 0 0 1 6-2l-3 3 1 2 3-1a4 4 0 0 1-5 4l-8 9-3-3 9-8a4 4 0 0 1 0-4z','arrow':'M4 12h16M14 6l6 6-6 6','menu':'M3 6h18M3 12h18M3 18h18','search':'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM16 16l5 5'}
IK={k:re.sub(r'(\.\d)00\b',r'\1',v) for k,v in IK.items()}
def ik(n,s=28,c='currentColor',w=1.8):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none"><path d="{IK[n]}"/></svg>'
# ---------- kelas halaman ----------
class Hal:
    def __init__(s,T,D,m,jenis):
        s.T,s.D,s.m,s.jenis=T,D,m,jenis; s.k=0
        s.px=20 if m else 56; s.w=390 if m else 1200
    def u(s,d,m): return m if s.m else d
    def pal(s,t):
        T=s.T
        if t=='a': bg,fg,card=T['bg'],T['ink'],T['card']
        elif t=='b': bg,fg,card=T['soft'],T.get('softink',T['ink']),T.get('card2',T['card'])
        elif t=='p': bg=T['pri']; fg=on(bg,T.get('onpri','#FFFFFF')); card=mix(bg,fg,.1)
        else: bg=T['dark']; fg=on(bg,T.get('ondark','#FFFFFF')); card=mix(bg,fg,.09)
        cf=on(card,fg,T['ink'],'#FFFFFF')
        if t in 'pd':
            bt=next((c for c in (T['acc'],T.get('btn',T['pri']),'#FFFFFF') if cr(c,bg)>=2.2),'#FFFFFF'); hd=fg
        else:
            bt=T.get('btn',T['pri']); hd=T.get('hd',fg); hd=hd if cr(hd,bg)>=4.5 else fg
            if cr(bt,bg)<1.35: bt=T['dark'] if cr(T['dark'],bg)>1.6 else T['acc']
        tx=next((c for c in (T['acc'],T['pri'],hd) if cr(c,bg)>=4.6),fg)   # warna aksen yang terbaca di latar
        tc=next((c for c in (T['acc'],T['pri'],hd) if cr(c,card)>=4.6),cf)
        return dict(bg=bg,fg=fg,mut=redup(fg,bg,.18),card=card,cf=cf,cm=redup(cf,card,.2),line=mix(fg,bg,.8),cl=mix(cf,card,.84),btn=bt,ob=on(bt,T.get('onbtn','#FFFFFF'),T['ink'],T['dark']),hd=hd,tx=tx,tc=tc,t=t)
    # tipografi
    def h(s,lv,t,c,d,m,ex=''):
        T=s.T; z=round(s.u(d,m)*T.get('hs',1)); pj=max(len(w) for w in re.sub('<[^>]+>',' ',t).split() or ['a']); z=min(z,int((s.u(1080,345) if lv==1 or d>40 else 1000)/(pj*T.get('cw',.5 if T.get('hs',1)>1.1 else .63)*(1.12 if T.get('up') else 1)))) ; up='text-transform:uppercase;' if T.get('up') else ''
        return f'<h{lv} style="margin:0;font-family:{T["df"]};font-weight:{T["dw"]};font-size:{z}px;line-height:{T.get("lh",1.12)};letter-spacing:{T.get("ls",-.02)}em;{up}color:{c};text-wrap:balance;{ex}">{t}</h{lv}>'
    def p(s,t,c,d=19,m=17,ex=''): return f'<p style="margin:0;font-size:{s.u(d,m)}px;line-height:1.55;color:{c};text-wrap:pretty;{ex}">{t}</p>'
    def h3(s,t,c,d=24,m=21,ex=''):
        T=s.T
        if T.get('h3d'): return s.h(3,t,c,d*1.08,m*1.08,ex)
        return f'<h3 style="margin:0;font-size:{s.u(d,m)}px;line-height:1.25;font-weight:700;color:{c};{ex}">{t}</h3>'
    def url(s,hal): return s.T['slug']+('-hp' if s.m else '')+'-'+hal+'.dc.html'
    def btn(s,t,P,hal='kontak',alt=False,ex=''):
        T=s.T; r=T['rb']
        if alt: st=f'background:transparent;color:{P["fg"]};border:2px solid {mix(P["fg"],P["bg"],.35)};'
        else: st=f'background:{P["btn"]};color:{P["ob"]};border:2px solid {P["btn"]};'
        return f'<a href="{s.url(hal)}" style="display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:{s.u(56,52)}px;padding:12px {s.u(28,24)}px;border-radius:{r};{st}font-weight:700;font-size:{s.u(19,17)}px;text-decoration:none;text-align:center;{ex}">{t}</a>'
    def link(s,t,P,hal,c=None): return f'<a href="{s.url(hal)}" style="display:inline-flex;align-items:center;gap:8px;min-height:44px;color:{c or P["fg"]};font-weight:700;font-size:{s.u(18,17)}px;text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:2px">{t}</a>'
    def foto(s,i=None,hgt='100%',r=None,ex='',w='100%'):
        F=s.T['foto']
        if i is None:
            if getattr(s,'antre',None): i=s.antre.pop(0)
            else: i=s.k; s.k+=1
        a=F[i%len(F)]; r=s.T['ri'] if r is None else r
        fid,alt,pos=a
        return f'<img src="@@{fid}@@" alt="{alt}" style="display:block;width:{w};height:{hgt if isinstance(hgt,str) else str(hgt)+"px"};object-fit:cover;object-position:{pos};border-radius:{r};{ex}">'
    def sec(s,P,isi,ex='',pad=None):
        a,b=pad or (s.u(96,60),)*2
        return f'<section style="position:relative;box-sizing:border-box;background:{P["bg"]};color:{P["fg"]};padding:{a}px {s.px}px {b}px;overflow:hidden;{ex}">{isi}</section>'
    def grid(s,n,isi,gap=24,mn=1): return f'<div style="display:grid;grid-template-columns:repeat({s.u(n,mn)},minmax(0,1fr));gap:{s.u(gap,min(gap,18))}px">{isi}</div>'
    def kepala(s,P,t,sub='',ln=None):
        T=s.T; g=T.get('kp','kiri'); h2=s.h(2,t,P['hd'],46,33)
        mb=s.u(44,28)
        sb=s.p(sub,P['mut'],20,17) if sub else ''
        lk=s.link(ln[0],P,ln[1]) if ln else ''
        if g=='tengah': return f'<div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:14px;max-width:760px;margin:0 auto {mb}px">{h2}{sb}{lk}</div>'
        if g=='garis': return f'<div style="border-top:{T.get("tg",3)}px solid {P["hd"]};padding-top:22px;display:flex;flex-direction:{s.u("row","column")};justify-content:space-between;align-items:{s.u("baseline","flex-start")};gap:{s.u(40,12)}px;margin-bottom:{mb}px"><div style="max-width:620px">{h2}</div><div style="max-width:400px">{sb or lk}</div></div>'
        if g=='tanda': h2=f'<div style="display:flex;gap:18px;align-items:stretch"><span aria-hidden="true" style="flex:none;width:{s.u(14,10)}px;background:{T["acc"] if cr(T["acc"],P["bg"])>1.3 else P["tx"]}"></span>{h2}</div>'
        return f'<div style="display:flex;flex-direction:{s.u("row","column")};justify-content:space-between;align-items:{s.u("flex-end","flex-start")};gap:{s.u(48,12)}px;margin-bottom:{mb}px"><div style="max-width:720px;display:flex;flex-direction:column;gap:14px">{h2}{sb}</div>{lk}</div>'
    def kartu(s,P,isi,pad=28,ex=''):
        T=s.T; k=T.get('kt','rata')
        b={'rata':'','garis':f'border:{T.get("bw",1.5)}px solid {mix(P["cf"],P["card"],.78)};','angkat':'box-shadow:0 14px 34px rgba(15,25,45,.10);','tebal':f'border:3px solid {P["cf"]};','atas':f'border-top:6px solid {T["acc"]};'}[k]
        if cr(P['card'],P['bg'])<1.04 and k in('rata','atas'): b+=f'outline:1.5px solid {P["line"]};outline-offset:-1.5px;'
        return f'<article style="box-sizing:border-box;background:{P["card"]};color:{P["cf"]};border-radius:{T["r"]};padding:{s.u(pad,min(pad,22))}px;{b}{ex}">{isi}</article>'
    def ikon(s,P,n,i=0):
        T=s.T; tl=T.get('ubin') or [T['pri'],T['acc']]; c=tl[i%len(tl)]
        g=T.get('ib','kotak')
        if g=='polos': return ik(n,s.u(38,34),P['tc'],1.8)
        r={'kotak':'min('+T['r']+',16px)','bulat':'50%'}[g]
        return f'<span style="display:flex;flex:none;width:{s.u(60,54)}px;height:{s.u(60,54)}px;align-items:center;justify-content:center;border-radius:{r};background:{c}">{ik(n,30,on(c,"#FFFFFF",T["ink"],T["dark"]))}</span>'
    # ---------- hiasan ----------
    def hias(s,P,op=.16):
        g=s.T.get('hias','polos'); c=P['fg']; a=s.T['acc']; a=a if cr(a,P['bg'])>1.25 else c; W=s.w; hh=s.u(420,380)
        A=lambda isi,vb,st: f'<svg aria-hidden="true" viewBox="{vb}" style="position:absolute;pointer-events:none;{st}">{isi}</svg>'
        if g=='lingkar': return A(''.join(f'<circle cx="200" cy="200" r="{r}" fill="none" stroke="{c}" stroke-opacity="{op}" stroke-width="26"/>' for r in(60,120,180)),'0 0 400 400',f'width:{s.u(460,280)}px;right:{s.u(-120,-110)}px;top:{s.u(-80,-60)}px')
        if g=='titik': return A(''.join(f'<circle cx="{10+x*24}" cy="{10+y*24}" r="4" fill="{a}"/>' for x in range(8) for y in range(5)),'0 0 190 120',f'width:{s.u(190,120)}px;right:{s.u(56,14)}px;bottom:{s.u(36,14)}px')
        if g=='balok':
            q=s.T.get('ubin'); return A(f'<path d="M0 0h140v140H0z" fill="{q[0]}"/><path d="M140 0h140v70H140z" fill="{q[1]}"/><circle cx="210" cy="140" r="70" fill="{q[2]}"/>','0 0 280 210',f'width:{s.u(300,126)}px;right:0;top:0')
        if g=='bahaya': return f'<div aria-hidden="true" style="position:absolute;left:0;right:0;bottom:0;height:16px;background:repeating-linear-gradient(-45deg,{a} 0 22px,{s.T["dark"]} 22px 44px)"></div>'
        if g=='miring': return A(f'<path d="M120 0H400V400H0z" fill="{a}"/>','0 0 400 400',f'height:100%;width:{s.u(330,90)}px;right:0;top:0;opacity:{s.T.get("hop",.9)}')
        if g=='daun': return A(''.join(f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0C30-40 90-40 130 0 90 40 30 40 0 0z" fill="{k}"/><path d="M0 0h118" stroke="{P["bg"]}" stroke-width="2.5"/></g>' for x,y,r,k in((150,170,-70,a),(150,170,-20,mix(a,c,.35)),(150,170,-120,mix(a,c,.6)))),'0 0 320 200',f'width:{s.u(330,170)}px;right:{s.u(20,-20)}px;bottom:-14px')
        if g=='bintang': return A(''.join(f'<path transform="translate({x} {y}) scale({z})" d="M0-12L3-3 12 0 3 3 0 12-3 3-12 0-3-3z" fill="{a}"/>' for x,y,z in((60,70,2.4),(170,40,1.4),(230,120,3),(120,150,1.2)))+f'<circle cx="300" cy="50" r="34" fill="{a}" fill-opacity=".55"/>','0 0 340 190',f'width:{s.u(380,180)}px;right:{s.u(40,-10)}px;top:{s.u(40,4)}px')
        if g=='roset': return A(''.join(f'<ellipse cx="200" cy="200" rx="52" ry="180" fill="none" stroke="{a}" stroke-opacity=".5" stroke-width="2" transform="rotate({r} 200 200)"/>' for r in range(0,180,30))+f'<circle cx="200" cy="200" r="182" fill="none" stroke="{a}" stroke-opacity=".5" stroke-width="2"/>','0 0 400 400',f'width:{s.u(470,300)}px;right:{s.u(-130,-140)}px;top:{s.u(-70,-60)}px')
        if g=='kisi': return f'<div aria-hidden="true" style="position:absolute;inset:0;opacity:{op};background-image:linear-gradient({c} 1px,transparent 1px),linear-gradient(90deg,{c} 1px,transparent 1px);background-size:60px 60px"></div>'
        if g=='sinar': return A(''.join(f'<path d="M200 200L{x} -80L{x+34} -80z" fill="{a}" fill-opacity=".5" transform="rotate({r} 200 200)"/>' for r in range(0,360,24) for x in(183,)),'0 0 400 400',f'width:{s.u(560,330)}px;right:{s.u(-120,-130)}px;top:{s.u(-60,-60)}px')
        if g=='coret': return A(f'<g fill="none" stroke="{a}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M20 60L60 20M50 74L98 26M88 82L122 48"/><path d="M230 20l13 28 31 4-23 21 6 31-27-15-27 15 6-31-23-21 31-4z"/><path d="M130 180l-8-46 30 20 20-32 18 34 32-18-10 46z"/></g>','0 0 300 200',f'width:{s.u(330,160)}px;right:{s.u(40,4)}px;top:{s.u(50,8)}px')
        if g=='gumpal': return A(f'<path d="M60 40C160-40 330 0 380 110 420 200 340 260 260 250 180 240 170 330 90 300 0 270-30 110 60 40z" fill="{a}" fill-opacity="{s.T.get("hop",.35)}"/>','0 0 400 320',f'width:{s.u(520,300)}px;right:{s.u(-90,-120)}px;top:{s.u(-60,-70)}px')
        if g=='rel': return f'<div aria-hidden="true" style="position:absolute;right:{s.px}px;top:0;bottom:0;width:{s.u(220,60)}px;border-left:1.5px solid {a};border-right:1.5px solid {a};opacity:.6"></div>'
        return ''
    def tepi(s,c):   # tepi bawah kepala halaman
        g=s.T.get('tepi'); W=s.w
        P={'ombak':'M0 60C200 0 400 90 640 50S1040 10 1200 60V91H0z','awan':'M0 91V60a70 60 0 0 1 130-20 90 70 0 0 1 170 6 80 60 0 0 1 150 4 90 74 0 0 1 180-6 80 60 0 0 1 150 2 90 70 0 0 1 170-4 80 60 0 0 1 150 6 60 50 0 0 1 100 20V91z','tetes':'M0 91V20C60 20 60 70 100 70S150 20 220 20 260 60 310 60 370 14 450 14 500 78 560 78 620 24 700 24 760 56 810 56 860 16 940 16 990 70 1040 70 1110 20 1200 20V91z','lengkung':'M0 91V80Q600-60 1200 80V91z','serong':'M0 91V90L1200 0V91z'}.get(g)
        if not P: return ''
        return f'<svg aria-hidden="true" viewBox="0 0 1200 90" preserveAspectRatio="none" style="position:absolute;left:0;bottom:-1px;width:100%;height:{s.u(76,40)}px"><path d="{P}" fill="{c}"/></svg>'
    # ---------- logo, menu, kaki ----------
    def logo(s,fg,c1=None,c2=None,z=None):
        T=s.T; c1=c1 or T['l1']; c2=c2 or T['l2']; z=z or s.u(40,34)
        if s.jenis=='sekolah': g=f'<svg width="{z}" height="{z+2}" viewBox="0 0 42 44" aria-hidden="true" style="flex:none"><path d="M21 2L39 8V22C39 32 31 39 21 42C11 39 3 32 3 22V8Z" fill="{c1}"/><path d="M21 16C17 13 13 13 10 14V28C13 27 17 27 21 30C25 27 29 27 32 28V14C29 13 25 13 21 16ZM21 16V30" fill="none" stroke="{c2}" stroke-width="2.6" stroke-linejoin="round"/></svg>'
        else: g=f'<svg width="{z}" height="{z}" viewBox="0 0 40 40" aria-hidden="true" style="flex:none"><path d="M4 4h14a16 16 0 0 1 0 32H4z" fill="{c1}"/><path d="M12 28V12l12 8z" fill="{c2}"/></svg>'
        return f'<a href="{s.url("beranda")}" style="display:flex;align-items:center;gap:12px;color:{fg};text-decoration:none;font-size:{s.u(23,19)}px;font-weight:700;line-height:1.15;white-space:nowrap">{g}<span>{s.D["nama"]}</span></a>'
    def menu(s,aktif,bg=None,fg=None,lc=None):
        T=s.T; v=T.get('mv','batang'); bg=bg or T.get('hbg',T['bg']); solid=bg!='transparent'; fg=fg or T.get('hfg') or on(bg if solid else T['dark'],T['ink'],'#FFFFFF')
        ref=bg if solid else T.get('dark')
        l1,l2=T['l1'],T['l2']
        if cr(l1,ref)<1.6: l1=T['acc'] if cr(T['acc'],ref)>=1.6 else fg
        if cr(l1,l2)<1.5: l2=on(l1,'#FFFFFF',T['dark'])
        lf=lc or fg
        if lc: l1,l2=T['l1'],T['l2']
        bt=T.get('btn',T['pri']); bt=bt if cr(bt,ref)>=1.5 else (T['acc'] if cr(T['acc'],ref)>=1.5 else fg)
        if s.m:
            r='999px' if T['rb']!='0' else '0'
            return f'<header style="position:relative;z-index:3;display:flex;align-items:center;justify-content:space-between;height:72px;padding:0 20px;background:{bg}">{s.logo(fg,l1,l2)}<button type="button" aria-label="Buka menu" style="display:flex;align-items:center;justify-content:center;width:46px;height:46px;border:0;padding:0;border-radius:{r};background:{bt};color:{on(bt,"#FFFFFF",T["ink"],T["dark"])}">{ik("menu",24,w=2.2)}</button></header>'
        up=T.get('mup'); it=''
        rb=on(T['pri'],'#FFFFFF',T['ink']) if v=='pita' else fg
        for k,n in s.D['hal'][1:]:
            a=k==aktif; it+=f'<a href="{s.url(k)}" {"aria-current=page " if a else ""}style="color:{rb};text-decoration:none;padding:10px 0;border-bottom:3px solid {rb if a else "transparent"}">{n.upper() if up else n}</a>'
        tb=f'<a href="{s.url("kontak")}" style="display:inline-block;padding:15px 26px;border-radius:{T["rb"]};background:{bt};color:{on(bt,"#FFFFFF",T["ink"],T["dark"])};font-weight:700;text-decoration:none;white-space:nowrap">{s.D["ajak"]}</a>'
        fz=17 if up else 19
        nav=f'<nav aria-label="Menu utama" style="display:flex;align-items:center;gap:32px;font-size:{fz}px;font-weight:600">{it}'
        if v=='pita':
            return f'<header style="position:relative;z-index:3"><div style="height:100px;padding:0 56px;display:flex;align-items:center;justify-content:space-between;background:{bg}">{s.logo(fg,l1,l2)}{tb}</div><div style="background:{T["pri"]};padding:0 56px;height:66px;display:flex;align-items:center">{nav}</nav></div></header>'
        if v=='kapsul':
            return f'<header style="position:relative;z-index:3;padding:24px 40px 0;background:{"transparent" if not solid else bg}"><div style="display:flex;align-items:center;justify-content:space-between;padding:12px 14px 12px 28px;border-radius:999px;background:#FFFFFF;box-shadow:0 10px 30px rgba(15,25,45,.12)">{s.logo(T["ink"] if cr(T["ink"],"#FFFFFF")>4.5 else T["dark"],T["l1"] if cr(T["l1"],"#FFFFFF")>1.6 else T["dark"],T["l2"])}{nav.replace(";font-size",";color:#111;font-size")}{tb}</nav></div></header>'.replace(f'color:{rb};text-decoration:none;padding:10px',f'color:{T["ink"] if cr(T["ink"],"#FFFFFF")>4.5 else T["dark"]};text-decoration:none;padding:10px')
        atas=''
        if T.get('atas'):
            q=T['atas']; atas=f'<div style="height:48px;padding:0 56px;display:flex;align-items:center;justify-content:space-between;background:{q};color:{on(q,"#FFFFFF",T["ink"])};font-size:16px;font-weight:500"><span>{s.D["telp"]}</span><span>{s.D["jam"]}</span></div>'
        gr=f'border-bottom:1.5px solid {mix(fg,bg,.82)};' if solid and T.get('mg') else ''
        return f'<header style="position:relative;z-index:3">{atas}<div style="height:104px;box-sizing:border-box;padding:0 56px;display:flex;align-items:center;justify-content:space-between;background:{bg};{gr}">{s.logo(lf,l1,l2)}{nav}{tb}</nav></div></header>'
    def kaki(s):
        T=s.T; v=T.get('kaki','gelap'); D=s.D
        P=s.pal({'gelap':'d','warna':'p','terang':'b'}[v]); f=P['fg']; mu=P['mut']
        l1=T['l1'] if cr(T['l1'],P['bg'])>=1.7 else (T['acc'] if cr(T['acc'],P['bg'])>=1.7 else f); l2=T['l2'] if cr(l1,T['l2'])>1.6 else P['bg']
        col=lambda t,L: f'<div style="display:flex;flex-direction:column;gap:6px"><p style="margin:0 0 6px;font-weight:700;font-size:18px;color:{f}">{t}</p>{"".join(L)}</div>'
        a=lambda t,k: f'<a href="{s.url(k)}" style="color:{mu};text-decoration:none;font-size:17px;line-height:{s.u(32,44)}px">{t}</a>'
        x=lambda t: f'<span style="color:{mu};font-size:17px;line-height:1.6">{t}</span>'
        besar=''
        if T.get('kakib'): besar=f'<div aria-hidden="true" style="margin-top:{s.u(40,28)}px;font-family:{T["df"]};font-weight:{T["dw"]};font-size:{round(s.u(118,42)*T.get("kakiz",1))}px;line-height:1;letter-spacing:-.03em;white-space:nowrap;color:{mix(f,P["bg"],.78)}">{D["nama"]}</div>'
        return f'<footer style="position:relative;box-sizing:border-box;background:{P["bg"]};color:{f};padding:{s.u(72,48)}px {s.px}px {s.u(32,28)}px;{"border-top:1.5px solid "+P["line"]+";" if v=="terang" else ""}overflow:hidden"><div style="display:grid;grid-template-columns:{s.u("1.5fr .8fr 1.2fr 1fr","minmax(0,1fr)")};gap:{s.u(40,30)}px"><div style="display:flex;flex-direction:column;gap:16px;align-items:flex-start">{s.logo(f,l1,l2)}<p style="margin:0;max-width:300px;font-size:17px;line-height:1.55;color:{mu}">{D["ringkas"]}</p></div>{col("Halaman",[a(n,k) for k,n in D["hal"][1:]])}{col("Alamat",[x(D["alamat"]),x(D["telp"]),x(D["email"])])}{col("Jam buka",[x(j) for j in D["jamrinci"]])}</div>{besar}<div style="margin-top:{s.u(44,30)}px;padding-top:20px;border-top:1.5px solid {P["line"]};display:flex;flex-direction:{s.u("row","column")};gap:8px;justify-content:space-between;font-size:16px;color:{mu}"><span>© {D["nama"]}</span><span>Foto: Pexels</span></div></footer>'
    # ---------- kepala halaman dalam ----------
    def kh(s,k,t,sub,fo):
        T=s.T; v=T.get('kh','pita'); jd=lambda c,d=72,m=42:s.h(1,t,c,d,m); nx=T['bg']
        rem=lambda c:f'<p style="margin:0;font-size:17px;font-weight:600;color:{c}"><a href="{s.url("beranda")}" style="color:{c}">Beranda</a> / {dict(s.D["hal"])[k]}</p>'
        tp=76 if T.get('tepi') and not s.m else (40 if T.get('tepi') else 0)
        blok=lambda P,mx=720:f'<div style="position:relative;display:flex;flex-direction:column;gap:{s.u(18,14)}px;max-width:{mx}px">{rem(P["mut"])}{jd(P["hd"])}{s.p(sub,P["mut"],21,18)}</div>'
        if v=='pita':
            P=s.pal(T.get('kt_','p')); return s.menu(k)+s.sec(P,s.hias(P)+blok(P)+s.tepi(nx),pad=(s.u(84,52),s.u(84,52)+tp))
        if v=='foto':
            P=s.pal('d'); d=T.get('tutup',T['dark']); c=rgb(d); m0=s.menu(k,'transparent',on(d,'#FFFFFF'))
            g=f'linear-gradient(180deg,rgba({c[0]},{c[1]},{c[2]},.86),rgba({c[0]},{c[1]},{c[2]},.62))'
            P=dict(P,hd='#FFFFFF',mut='#FFFFFF',fg='#FFFFFF') if lum(d)<.3 else dict(P,hd=T['ink'],mut=T['ink'])
            tg=T.get('khr')=='tengah'
            return f'<div style="position:relative;background:{d};overflow:hidden">{s.foto(fo,"100%","0","position:absolute;inset:0;")}<div aria-hidden="true" style="position:absolute;inset:0;background:{g}"></div>{m0}<div style="position:relative;padding:{s.u(110,64)}px {s.px}px {s.u(100,56)+tp}px;{"text-align:center;display:flex;justify-content:center" if tg else ""}">{blok(P,820)}</div>{s.tepi(nx)}</div>'
        if v=='belah':
            P=s.pal(T.get('kt_','b')); f=s.foto(fo,s.u(400,260))
            return s.menu(k)+s.sec(P,f'<div style="position:relative;display:grid;grid-template-columns:{s.u("1fr 1fr","minmax(0,1fr)")};gap:{s.u(64,30)}px;align-items:center">{blok(P)}{f}</div>',pad=(s.u(64,40),s.u(72,48)))
        if v=='besar':
            P=s.pal(T.get('kt_','a')); return s.menu(k)+s.sec(P,s.hias(P)+f'<div style="position:relative;display:flex;flex-direction:column;gap:{s.u(26,16)}px">{rem(P["mut"])}{jd(P["hd"],118,58)}<div style="display:flex;justify-content:{s.u("flex-end","flex-start")}"><div style="max-width:560px">{s.p(sub,P["mut"],22,18)}</div></div></div>'+s.tepi(nx),pad=(s.u(64,40),s.u(64,40)+tp))
        if v=='kotak':
            P=s.pal(T.get('kt_','p')); return s.menu(k)+f'<div style="background:{T["bg"]};padding:{s.u(20,8)}px {s.u(40,12)}px 0"><section style="position:relative;overflow:hidden;border-radius:{T.get("rk","36px")};background:{P["bg"]};padding:{s.u(72,44)}px {s.u(60,24)}px;display:flex;justify-content:center;text-align:center">{s.hias(P)}{blok(P,800)}</section></div>'
        if v=='tumpang':
            P=s.pal('a'); return s.menu(k)+f'<div style="position:relative;background:{T["bg"]}">{s.foto(fo,s.u(430,260),"0")}<div style="position:relative;margin:{s.u(-150,-56)}px {s.u(56,16)}px 0;max-width:{s.u(760,400)}px;box-sizing:border-box;background:{T["pri"]};padding:{s.u(44,26)}px {s.u(48,24)}px;border-radius:{T["r"]}">{blok(s.pal("p"))}</div></div>'
    # ---------- seksi ----------
    def pembuka(s,v,P,d,fo=None):
        t,x,b=d['judul'],d['isi'],d.get('tombol')
        xs=''.join(s.p(q,P['mut'],20,17) for q in x)
        bt=f'<div>{s.btn(b[0],P,b[1])}</div>' if b else ''
        tk=f'<div style="display:flex;flex-direction:column;gap:{s.u(20,16)}px;align-items:flex-start">{s.h(2,t,P["hd"],46,33)}{xs}{bt}</div>'
        G=s.u('1fr 1fr','minmax(0,1fr)')
        if v==1: a,b_=tk,s.foto(None,s.u(480,300)); return s.sec(P,f'<div style="display:grid;grid-template-columns:{G};gap:{s.u(72,32)}px;align-items:center">{a}{b_}</div>')
        if v==2:
            f=f'<div style="position:relative;height:{s.u(500,330)}px"><div style="position:absolute;left:0;top:0;width:70%;height:74%">{s.foto()}</div><div style="position:absolute;right:0;bottom:0;width:54%;height:52%;border:{s.u(10,7)}px solid {P["bg"]};border-radius:{s.T["ri"]};box-sizing:border-box;background:{P["bg"]}">{s.foto()}</div></div>'
            return s.sec(P,f'<div style="display:grid;grid-template-columns:{G};gap:{s.u(72,32)}px;align-items:center">{f}{tk}</div>')
        if v==3: return s.sec(P,f'<div style="max-width:920px;margin:0 auto;text-align:center;display:flex;flex-direction:column;gap:20px;align-items:center">{s.h(2,t,P["hd"],54,35)}<div style="max-width:720px;display:flex;flex-direction:column;gap:14px">{xs}</div>{bt}</div><div style="margin-top:{s.u(56,34)}px">{s.foto(None,s.u(460,240))}</div>')
        if v==4:
            Q=s.pal('a' if P['t']!='a' else 'b')
            return f'<section style="position:relative;background:{P["bg"]}">{s.foto(None,s.u(620,280),"0")}<div style="position:{s.u("absolute","relative")};{s.u("right:56px;top:50%;transform:translateY(-50%);width:500px","margin:-40px 16px 0")};box-sizing:border-box;padding:{s.u(44,24)}px;background:{Q["bg"]};border-radius:{s.T["r"]};display:flex;flex-direction:column;gap:18px;align-items:flex-start">{s.h(2,t,Q["hd"],40,30)}{"".join(s.p(q,Q["mut"],19,17) for q in x)}{s.btn(b[0],Q,b[1]) if b else ""}</div>{s.u("",JARAK)}</section>'
        if v==5: return f'<section style="display:grid;grid-template-columns:{G};background:{P["bg"]}"><div style="padding:{s.u(96,52)}px {s.px}px;display:flex;align-items:center">{tk}</div>{s.foto(None,s.u("100%",300),"0",s.u("min-height:520px;",""))}</section>'
        if v==6: # tajuk kiri, isi dua kolom
            return s.sec(P,f'<div style="display:grid;grid-template-columns:{s.u("5fr 7fr","minmax(0,1fr)")};gap:{s.u(64,22)}px">{s.h(2,t,P["hd"],52,35)}<div style="display:flex;flex-direction:column;gap:20px">{xs}{bt}</div></div><div style="margin-top:{s.u(52,30)}px;display:grid;grid-template-columns:{s.u("7fr 5fr","1fr 1fr")};gap:{s.u(24,12)}px">{s.foto(None,s.u(400,190))}{s.foto(None,s.u(400,190))}</div>')
    def petak(s,v,P,t,sub,L,ln=None,n=3):
        hd=s.kepala(P,t,sub,ln); T=s.T
        if v==1: return s.sec(P,hd+s.grid(n,''.join(s.kartu(P,f'<div style="display:flex;flex-direction:column;gap:14px">{s.ikon(P,i,j)}{s.h3(a,P["cf"])}{s.p(b,P["cm"],18,17)}</div>') for j,(i,a,b) in enumerate(L))))
        if v==2: return s.sec(P,hd+s.grid(2,''.join(f'<div style="border-top:2px solid {P["fg"]};padding:20px 0 14px;display:grid;grid-template-columns:{s.u("minmax(0,1fr) minmax(0,1.2fr)","minmax(0,1fr)")};gap:{s.u(20,8)}px">{s.h3(a,P["hd"])}{s.p(b,P["mut"],18,17)}</div>' for i,a,b in L),40))
        if v==3:
            ub=T.get('ubin') or [T['pri'],T['acc'],T['dark']]; o=''
            for j,(i,a,b) in enumerate(L):
                c=ub[j%len(ub)]; f=on(c,'#FFFFFF',T['ink'],T['dark'])
                o+=f'<article style="box-sizing:border-box;background:{c};color:{f};border-radius:{T["r"]};padding:{s.u(30,22)}px;min-height:{s.u(260,0)}px;display:flex;flex-direction:column;justify-content:space-between;gap:26px">{ik(i,s.u(42,36),f)}<div style="display:flex;flex-direction:column;gap:8px">{s.h3(a,f)}{s.p(b,f,18,17)}</div></article>'
            return s.sec(P,hd+s.grid(n,o,20))
        if v==4:
            o=''.join(f'<article style="box-sizing:border-box;background:{P["card"]};border-radius:{T["r"]};overflow:hidden;{"box-shadow:0 14px 34px rgba(15,25,45,.10);" if T.get("kt")=="angkat" else ""}">{s.foto(None,s.u(230,210),"0")}<div style="padding:{s.u("22px 24px 28px","18px 20px 24px")};display:flex;flex-direction:column;gap:8px">{s.h3(a,P["cf"])}{s.p(b,P["cm"],18,17)}</div></article>' for i,a,b in L)
            return s.sec(P,hd+s.grid(n,o))
        if v==5:
            o=''.join(f'<div style="border-top:1.5px solid {P["line"]};padding:{s.u(24,18)}px 0;display:grid;grid-template-columns:{s.u("56px minmax(0,4fr) minmax(0,6fr)","44px minmax(0,1fr)")};gap:{s.u(24,6)}px {s.u(24,14)}px;align-items:{s.u("center","start")}">{ik(i,s.u(36,32),P["tx"])}{s.h3(a,P["hd"],27,22)}<div style="{s.u("","grid-column:2")}">{s.p(b,P["mut"],19,17)}</div></div>' for i,a,b in L)
            return s.sec(P,hd+f'<div style="border-bottom:1.5px solid {P["line"]}">{o}</div>')
        if v==6:
            o=''.join(f'<div style="display:flex;gap:18px;padding:{s.u(18,14)}px 0">{s.ikon(P,i,j)}<div style="display:flex;flex-direction:column;gap:5px">{s.h3(a,P["hd"],23,20)}{s.p(b,P["mut"],18,17)}</div></div>' for j,(i,a,b) in enumerate(L))
            kiri=f'<div style="display:flex;flex-direction:column;gap:18px;align-items:flex-start">{s.h(2,t,P["hd"],46,33)}{s.p(sub,P["mut"],20,17) if sub else ""}<div style="width:100%;margin-top:14px">{s.foto(None,s.u(330,230))}</div></div>'
            return s.sec(P,f'<div style="display:grid;grid-template-columns:{s.u("5fr 6fr","minmax(0,1fr)")};gap:{s.u(72,22)}px">{kiri}<div>{o}</div></div>')
        if v==7: # daftar ringkas dalam panel
            Q=s.pal('p' if P['t']!='p' else 'd')
            o=''.join(f'<div style="padding:{s.u(26,20)}px 0;border-bottom:1.5px solid {Q["line"]};display:flex;flex-direction:column;gap:6px">{s.h3(a,Q["fg"])}{s.p(b,Q["mut"],18,17)}</div>' for i,a,b in L)
            return s.sec(P,f'<div style="border-radius:{T.get("rk",T["r"])};overflow:hidden;display:grid;grid-template-columns:{s.u("1fr 1fr","minmax(0,1fr)")};background:{Q["bg"]}">{s.foto(None,s.u("100%",240),"0")}<div style="padding:{s.u(52,24)}px"><div style="padding-bottom:10px">{s.h(2,t,Q["fg"],42,31)}</div>{o}</div></div>')
    def kabar(s,v,P,t,L,ln=None,sub=''):
        T=s.T; hd=s.kepala(P,t,sub,ln); tg=lambda x,c:f'<p style="margin:0;font-size:16px;font-weight:600;color:{c}">{x}</p>'
        A=lambda isi,ex='':f'<a href="{s.url("berita")}" style="color:inherit;text-decoration:none;{ex}">{isi}</a>'
        if v==1: return s.sec(P,hd+s.grid(3,''.join(A(f'<article style="height:100%;background:{P["card"]};border-radius:{T["r"]};overflow:hidden;{"box-shadow:0 14px 34px rgba(15,25,45,.10);" if T.get("kt")=="angkat" else ""}{"border:1.5px solid "+P["cl"]+";box-sizing:border-box;" if T.get("kt") in("garis","tebal") or cr(P["card"],P["bg"])<1.04 else ""}">{s.foto(None,s.u(220,200),"0")}<div style="padding:20px 24px 26px;display:flex;flex-direction:column;gap:8px">{tg(d,P["cm"])}{s.h3(j,P["cf"],23,20)}</div></article>') for d,j,x in L)))
        if v==2:
            d,j,x=L[0]; a=A(f'<article style="display:flex;flex-direction:column;gap:14px">{s.foto(None,s.u(360,230))}{tg(d,P["mut"])}{s.h3(j,P["hd"],32,25)}{s.p(x,P["mut"],19,17)}</article>')
            b=''.join(A(f'<article style="display:grid;grid-template-columns:{s.u("170px","110px")} minmax(0,1fr);gap:{s.u(22,16)}px;align-items:center;padding:{s.u(16,14)}px 0;border-top:1.5px solid {P["line"]}">{s.foto(None,s.u(118,88))}<div style="display:flex;flex-direction:column;gap:6px">{tg(d,P["mut"])}{s.h3(j,P["hd"],21,18)}</div></article>') for d,j,x in L[1:4])
            return s.sec(P,hd+f'<div style="display:grid;grid-template-columns:{s.u("6fr 5fr","minmax(0,1fr)")};gap:{s.u(56,26)}px"><div>{a}</div><div>{b}</div></div>')
        if v==3: return s.sec(P,hd+f'<div style="border-bottom:1.5px solid {P["line"]}">'+''.join(A(f'<article style="border-top:1.5px solid {P["line"]};padding:{s.u(22,16)}px 0;display:grid;grid-template-columns:{s.u("180px minmax(0,1fr) 210px","minmax(0,1fr) 104px")};gap:{s.u(32,16)}px;align-items:center">{s.u(tg(d,P["mut"]),"")}<div style="display:flex;flex-direction:column;gap:6px">{s.u("",tg(d,P["mut"]))}{s.h3(j,P["hd"],27,19)}{s.u(s.p(x,P["mut"],18),"")}</div>{s.foto(None,s.u(130,84))}</article>') for d,j,x in L)+'</div>')
        if v==4:
            k=rgb(T['dark']) if lum(T['dark'])<.12 else (18,20,26)
            return s.sec(P,hd+s.grid(3,''.join(A(f'<article style="position:relative;height:{s.u(400,270)}px;border-radius:{T["r"]};overflow:hidden">{s.foto(None,"100%","0")}<div style="position:absolute;left:0;right:0;bottom:0;padding:110px 24px 24px;display:flex;flex-direction:column;gap:6px;background:linear-gradient(180deg,rgba({k[0]},{k[1]},{k[2]},0),rgba({k[0]},{k[1]},{k[2]},.94) 58%)">{tg(d,"#FFFFFF")}{s.h3(j,"#FFFFFF",24,21)}</div></article>') for d,j,x in L[:3])))
    def album(s,v,P,t,sub='',n=6,ln=None,ket=None):
        hd=s.kepala(P,t,sub,ln) if t else ''
        if v==1 and not s.m:
            pola=['span 2/span 2','span 1/span 1','span 1/span 1','span 1/span 1','span 1/span 1','span 2/span 1','span 1/span 1','span 1/span 1']
            o=''.join(f'<div style="grid-column:{a.split("/")[0]};grid-row:{a.split("/")[1]}">{s.foto()}</div>' for a in pola[:n]); return s.sec(P,hd+f'<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:220px;gap:18px">{o}</div>')
        if v==2 and not s.m: return s.sec(P,hd+s.grid(3,''.join(s.foto(None,270) for _ in range(n)),18))
        if v==3 and not s.m:
            hh=[380,260,320,300,400,260,340,300,280]; K=['','','']
            for i in range(n): K[i%3]+=s.foto(None,hh[i%9])
            return s.sec(P,hd+f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px">{"".join(f"<div style={chr(34)}display:flex;flex-direction:column;gap:18px{chr(34)}>{k}</div>" for k in K)}</div>')
        o=''.join(f'<div style="grid-column:span {2 if i%3==0 else 1}">{s.foto(None,210 if i%3==0 else 150)}</div>' for i in range(n)); return s.sec(P,hd+f'<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">{o}</div>')
    def karya(s,v,P,L,t='',sub=''):
        T=s.T; hd=s.kepala(P,t,sub) if t else ''
        ket=lambda j,x,f=None,m=None:f'<div style="display:flex;flex-direction:column;gap:5px;padding-top:14px">{s.h3(j,f or P["hd"],25,21)}{s.p(x,m or P["mut"],18,17)}</div>'
        if v==1: return s.sec(P,hd+s.grid(2,''.join(f'<article>{s.foto(None,s.u(340,230))}{ket(a,b)}</article>' for a,b in L),36))
        if v==2: return s.sec(P,hd+s.grid(3,''.join(f'<article style="background:{P["card"]};border-radius:{T["r"]};overflow:hidden">{s.foto(None,s.u(240,210),"0")}<div style="padding:4px 22px 24px">{ket(a,b,P["cf"],P["cm"])}</div></article>' for a,b in L)))
        return s.sec(P,hd+f'<div style="display:flex;flex-direction:column;gap:{s.u(64,40)}px">'+''.join(f'<article style="display:grid;grid-template-columns:{s.u("7fr 5fr" if i%2==0 else "5fr 7fr","minmax(0,1fr)")};gap:{s.u(48,6)}px;align-items:center"><div style="order:{s.u(i%2,0)}">{s.foto(None,s.u(340,230))}</div>{ket(a,b)}</article>' for i,(a,b) in enumerate(L[:4]))+'</div>')
    def langkah(s,v,P,t,L,sub=''):
        T=s.T; hd=s.kepala(P,t,sub); n=len(L)
        no=lambda i:f'<span style="display:flex;width:52px;height:52px;flex:none;align-items:center;justify-content:center;border-radius:{"50%" if T["r"]!="0" else "0"};background:{P["btn"]};color:{P["ob"]};font-weight:800;font-size:22px">{i}</span>'
        if v==1: return s.sec(P,hd+s.grid(n,''.join(f'<div style="display:flex;flex-direction:{s.u("column","row")};gap:{s.u(18,16)}px">{no(i+1)}<div style="display:flex;flex-direction:column;gap:6px">{s.h3(a,P["hd"],23,20)}{s.p(b,P["mut"],18,17)}</div></div>' for i,(a,b) in enumerate(L)),28))
        if v==2: return s.sec(P,hd+s.grid(n,''.join(f'<div style="border-top:2px solid {P["fg"]};padding-top:16px;display:flex;flex-direction:column;gap:8px"><span style="font-family:{T["df"]};font-weight:{T["dw"]};font-size:{s.u(64,48)}px;line-height:1;color:{P["tx"]}">{i+1}</span>{s.h3(a,P["hd"],23,20)}{s.p(b,P["mut"],18,17)}</div>' for i,(a,b) in enumerate(L)),28))
        o=''.join(f'<div style="display:flex;gap:22px"><div style="display:flex;flex-direction:column;align-items:center">{no(i+1)}<span aria-hidden="true" style="flex:1;width:3px;background:{P["line"] if i<n-1 else "transparent"}"></span></div><div style="padding:8px 0 {s.u(34,26)}px;display:flex;flex-direction:column;gap:6px">{s.h3(a,P["hd"],24,20)}{s.p(b,P["mut"],18,17)}</div></div>' for i,(a,b) in enumerate(L))
        return s.sec(P,f'<div style="display:grid;grid-template-columns:{s.u("5fr 6fr","minmax(0,1fr)")};gap:{s.u(72,28)}px"><div style="display:flex;flex-direction:column;gap:18px">{s.h(2,t,P["hd"],46,33)}{s.p(sub,P["mut"],20,17) if sub else ""}</div><div>{o}</div></div>')
    def agenda(s,v,P,t,L):
        T=s.T; c=T['pri'] if cr(T['pri'],P['card'])>1.3 else T['acc']; f=on(c,'#FFFFFF',T['ink'],T['dark'])
        tgl=lambda d:f'<span style="flex:none;width:{s.u(84,72)}px;height:{s.u(84,72)}px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:{c};color:{f};border-radius:min({T["r"]},18px);font-weight:700;line-height:1.1"><span style="font-size:{s.u(30,26)}px">{d.split()[0]}</span><span style="font-size:16px">{d.split()[1]}</span></span>'
        if v==1: return s.sec(P,s.kepala(P,t)+s.grid(2,''.join(s.kartu(P,f'<div style="display:flex;gap:20px;align-items:center">{tgl(d)}<div style="display:flex;flex-direction:column;gap:4px">{s.h3(a,P["cf"],22,19)}{s.p(b,P["cm"],17,16)}</div></div>',18) for d,a,b in L)))
        return s.sec(P,f'<div style="display:grid;grid-template-columns:{s.u("4fr 7fr","minmax(0,1fr)")};gap:{s.u(64,24)}px"><div>{s.h(2,t,P["hd"],46,33)}</div><div style="border-bottom:1.5px solid {P["line"]}">'+''.join(f'<div style="border-top:1.5px solid {P["line"]};padding:18px 0;display:grid;grid-template-columns:{s.u("140px","96px")} minmax(0,1fr);gap:18px;align-items:baseline"><span style="font-weight:700;font-size:{s.u(20,18)}px;color:{P["tx"]}">{d}</span><div style="display:flex;flex-direction:column;gap:4px">{s.h3(a,P["hd"],23,20)}{s.p(b,P["mut"],18,16)}</div></div>' for d,a,b in L)+'</div></div>')
    def orang(s,v,P,t,L,sub=''):
        T=s.T; hd=s.kepala(P,t,sub) if t else ''; ub=T.get('ubin') or [T['pri'],T['acc'],T['dark']]
        def av(n,i,z,r):
            c=ub[i%len(ub)]; q=[w for w in re.sub(r'\b(Bu|Pak|Ustaz|Ustazah)\b','',n).split() if w]; ini=(q[0][0]+(q[1][0] if len(q)>1 else ''))
            return f'<span aria-hidden="true" style="display:flex;align-items:center;justify-content:center;width:{z};aspect-ratio:1/{r[1]};border-radius:{r[0]};background:{c};color:{on(c,"#FFFFFF",T["ink"],T["dark"])};font-family:{T["df"]};font-weight:{T["dw"]};font-size:{s.u(54,38)}px;letter-spacing:0">{ini}</span>'
        if v==1: return s.sec(P,hd+s.grid(4,''.join(f'<article style="display:flex;flex-direction:column;gap:14px">{av(n,i,"100%",(T["r"],1.08))}<div style="display:flex;flex-direction:column;gap:3px">{s.h3(n,P["hd"],21,18)}{s.p(j,P["mut"],17,16)}</div></article>' for i,(n,j) in enumerate(L)),24,2))
        if v==2: return s.sec(P,hd+s.grid(2,''.join(f'<article style="border-top:1.5px solid {P["line"]};padding:18px 0;display:grid;grid-template-columns:{s.u(88,72)}px minmax(0,1fr);gap:20px;align-items:center">{av(n,i,"100%",("min("+T["r"]+",18px)",1)).replace("font-size:54px","font-size:32px").replace("font-size:38px","font-size:27px")}<div style="display:flex;flex-direction:column;gap:3px">{s.h3(n,P["hd"],23,20)}{s.p(j,P["mut"],18,17)}</div></article>' for i,(n,j) in enumerate(L)),40))
        return s.sec(P,hd+s.grid(4,''.join(f'<article style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:14px">{av(n,i,s.u("170px","118px"),("50%",1))}<div style="display:flex;flex-direction:column;gap:3px">{s.h3(n,P["hd"],21,18)}{s.p(j,P["mut"],17,16)}</div></article>' for i,(n,j) in enumerate(L)),32,2))
    def tanya(s,v,P,t,L):
        T=s.T
        if v==1:
            o=''.join(f'<details {"open " if i==0 else ""}style="border-top:1.5px solid {P["line"]};padding:{s.u(20,16)}px 0"><summary style="cursor:pointer;font-weight:700;font-size:{s.u(22,19)}px;line-height:1.35;color:{P["hd"]}">{a}</summary><div style="padding-top:12px">{s.p(b,P["mut"],18,17)}</div></details>' for i,(a,b) in enumerate(L))
            return s.sec(P,f'<div style="display:grid;grid-template-columns:{s.u("4fr 7fr","minmax(0,1fr)")};gap:{s.u(64,24)}px">{s.h(2,t,P["hd"],46,33)}<div style="border-bottom:1.5px solid {P["line"]}">{o}</div></div>')
        return s.sec(P,s.kepala(P,t)+s.grid(2,''.join(s.kartu(P,f'<div style="display:flex;flex-direction:column;gap:8px">{s.h3(a,P["cf"],22,19)}{s.p(b,P["cm"],18,17)}</div>') for a,b in L)))
    def ajakan(s,v,P,t,x,b):
        T=s.T; z=lambda c:s.h(2,t,c,50,34); HI='' if T.get('hias') in('miring','balok','bintang','coret') or (v==3 and T.get('hias') in('daun','sinar')) else s.hias(P)
        if v==1: return s.sec(P,HI+f'<div style="position:relative;display:flex;flex-direction:{s.u("row","column")};justify-content:space-between;align-items:{s.u("center","flex-start")};gap:{s.u(48,22)}px"><div style="max-width:700px;display:flex;flex-direction:column;gap:14px">{z(P["hd"])}{s.p(x,P["mut"],20,17)}</div><div style="flex:none">{s.btn(b,P)}</div></div>',pad=(s.u(80,52),)*2)
        Q=s.pal('p' if P['t']!='p' else 'd')
        if v==2: return s.sec(P,f'<div style="border-radius:{T.get("rk",T["r"])};overflow:hidden;background:{Q["bg"]};display:grid;grid-template-columns:{s.u("6fr 5fr","minmax(0,1fr)")}"><div style="padding:{s.u(64,28)}px {s.u(56,24)}px;display:flex;flex-direction:column;gap:18px;align-items:flex-start;justify-content:center">{z(Q["hd"])}{s.p(x,Q["mut"],20,17)}{s.btn(b,Q)}</div>{s.foto(None,s.u("100%",220),"0")}</div>')
        if v==3: return s.sec(P,HI+f'<div style="position:relative;text-align:center;max-width:820px;margin:0 auto;display:flex;flex-direction:column;gap:20px;align-items:center">{s.h(2,t,P["hd"],62,38)}{s.p(x,P["mut"],21,18)}{s.btn(b,P)}</div>',pad=(s.u(110,64),)*2)
        k=rgb(T['dark']) if lum(T['dark'])<.12 else (18,20,26)
        W=dict(s.pal('d'),hd='#FFFFFF',mut='#FFFFFF')
        if cr(W['btn'],'#%02X%02X%02X'%tuple(k))<2.5: W.update(btn='#FFFFFF',ob='#121212')
        return f'<section style="position:relative;overflow:hidden;background:{T["dark"]}">{s.foto(None,"100%","0","position:absolute;inset:0;")}<div aria-hidden="true" style="position:absolute;inset:0;background:rgba({k[0]},{k[1]},{k[2]},.74)"></div><div style="position:relative;padding:{s.u(120,68)}px {s.px}px;display:flex;flex-direction:column;gap:20px;align-items:flex-start"><div style="max-width:760px;display:flex;flex-direction:column;gap:14px">{s.h(2,t,"#FFFFFF",56,36)}{s.p(x,"#FFFFFF",21,18)}</div>{s.btn(b,W)}</div></section>'
    def kontak(s,v,P):
        T=s.T; D=s.D
        info=''.join(f'<div style="display:flex;gap:16px;align-items:flex-start">{ik(i,30,P["tx"])}<div style="display:flex;flex-direction:column;gap:3px">{s.h3(a,P["hd"],20,19)}{s.p(b,P["mut"],18,17)}</div></div>' for i,a,b in(('pin','Alamat',D['alamat']),('phone','Telepon dan WhatsApp',D['telp']),('mail','Email',D['email']),('clock','Jam buka','<br>'.join(D['jamrinci']))))
        K=P['card'] if cr(P['card'],P['bg'])>1.03 else P['bg']; r='min('+T['r']+',14px)'
        inp=lambda i,l,ty='text':f'<div style="display:flex;flex-direction:column;gap:7px"><label for="{i}" style="font-weight:600;font-size:17px;color:{P["cf"]}">{l}</label>'+(f'<textarea id="{i}" rows="4" style="box-sizing:border-box;width:100%;padding:14px;border:1.5px solid {mix(P["cf"],K,.45)};border-radius:{r};background:{mix(K,"#FFFFFF",.7) if lum(K)>.3 else mix(K,"#FFFFFF",.06)};color:{P["cf"]};font:inherit;font-size:17px;resize:vertical"></textarea>' if ty=='a' else f'<input id="{i}" type="{ty}" style="box-sizing:border-box;width:100%;height:52px;padding:0 14px;border:1.5px solid {mix(P["cf"],K,.45)};border-radius:{r};background:{mix(K,"#FFFFFF",.7) if lum(K)>.3 else mix(K,"#FFFFFF",.06)};color:{P["cf"]};font:inherit;font-size:17px">')+'</div>'
        fm=f'<form style="box-sizing:border-box;background:{K};color:{P["cf"]};border-radius:{T["r"]};padding:{s.u(40,22)}px;display:flex;flex-direction:column;gap:18px;border:1.5px solid {P["cl"]}">{s.h3("Tulis pesan",P["cf"],28,24)}{inp("nama","Nama Anda")}{inp("wa","Nomor WhatsApp","tel")}{inp("pesan",D["tanyaform"],"a")}<button type="button" style="min-height:56px;border:0;border-radius:{T["rb"]};background:{P["btn"]};color:{P["ob"]};font:inherit;font-weight:700;font-size:19px">Kirim pesan</button></form>'
        kiri=f'<div style="display:flex;flex-direction:column;gap:{s.u(28,22)}px">{s.h(2,"Hubungi kami",P["hd"],44,32)}{info}</div>'
        ur=(kiri,fm) if v==1 or s.m else (fm,kiri)
        return s.sec(P,f'<div style="display:grid;grid-template-columns:{s.u("5fr 6fr" if v==1 else "6fr 5fr","minmax(0,1fr)")};gap:{s.u(72,36)}px;align-items:start">{ur[0]}{ur[1]}</div>')
    def peta(s):
        T=s.T; b=mix(T['pri'],'#FFFFFF',.86); j='#FFFFFF'; g=mix(T['pri'],'#FFFFFF',.7); h=s.u(420,300)
        o=''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{q}" fill="{g}" rx="6"/>' for x,y,w,q in((40,40,200,120),(290,30,150,170),(500,50,260,110),(830,40,140,150),(1010,30,170,110),(60,230,150,150),(520,240,190,140),(780,260,230,120),(1050,220,120,160),(290,270,170,110)))
        pin=T['acc'] if cr(T['acc'],b)>2 else T['pri']
        return f'<section aria-label="Peta lokasi" style="position:relative;height:{h}px;background:{b};overflow:hidden"><svg role="img" aria-label="Contoh peta menuju {s.D["nama"]}" viewBox="0 0 1200 420" preserveAspectRatio="xMidYMid slice" style="position:absolute;inset:0;width:100%;height:100%">{o}<path d="M0 205H1200M265 0V420M475 0V420M800 0V205M990 0V420M740 205V420" stroke="{j}" stroke-width="26" fill="none"/><path d="M0 390L1200 180" stroke="{j}" stroke-width="16" fill="none"/><path d="M600 210c-34-44-50-66-50-92a50 50 0 0 1 100 0c0 26-16 48-50 92z" fill="{pin}"/><circle cx="600" cy="118" r="19" fill="#FFFFFF"/></svg></section>'
