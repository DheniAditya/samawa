import re,sys,os,json,html
from mesin import *
from tema import T,URUT,INFO,SRC,LOK
import asal,isi_sekolah as IS,isi_perusahaan as IP
G={'Plus Jakarta Sans':'400;500;600;700;800','Nunito':'400;600;700;800;900','Barlow Condensed':'600;700','Figtree':'400;500;600;700;800','Marcellus':'','Barlow':'400;500;600;700;800;900','Bowlby One':'','Work Sans':'400;500;600;700','Archivo Black':'','Archivo':'400;500;600;700;800;900','Anton':'','Libre Franklin':'400;500;600;700;800','Lilita One':'','Rubik':'400;500;600;700;800','Caveat Brush':'','Quicksand':'500;600;700','Comfortaa':'300;400;500;700','Big Shoulders':'800;900','Dela Gothic One':'','Cinzel':'600;700','Montserrat':'400;500;600;700','Roboto Slab':'600;700;800','Roboto':'300;400;500;700;900','Onest':'400;500;600;700','Playfair Display':'','Bricolage Grotesque':'400;500;600;700;800','Source Serif 4':'600','Outfit':'400;500;600;700;800','Sora':'400;500;600;700','Nunito Sans':'400;600;700;800','Poppins':'400;500;600;700','Bagel Fat One':'','Manrope':'400;500;600;700;800','Londrina Solid':'900','Noto Sans':'300;400;500;600;700','Open Sans':'400;600;700;800','Kaushan Script':''}
def lebih(slug):
    t=SRC.get(slug,''); return re.findall(r'<link href="(https://fonts.googleapis.com/css2[^"]+)"',t)
def font(T_):
    fam=[]
    for f in (T_['df'],T_['b']):
        n=f.split(',')[0].strip("'"); n not in fam and fam.append(n)
    if T_['slug']=='natural-green-and-lime': fam.append('Kaushan Script')
    q='&amp;'.join('family='+n.replace(' ','+')+(f':wght@{G[n]}' if G[n] else '') for n in fam)
    ex=''.join(f'<link href="{u}" rel="stylesheet">' for u in lebih(T_['slug']) if 'ital' in u)
    return f'<link href="https://fonts.googleapis.com/css2?{q}&amp;display=swap" rel="stylesheet">'+ex
# ---------- pola susunan ----------
HS=['O1a F6b N1a G1b J1p','O2b F5a N2a A1b J4d','O3a F3a N3b G2a J2a','O5b F2a A2a N1b J3p','O6a F1b N2a G1b J1d','O4a F3b N4a A3a J2b','O1b F5a A1a N3a J3p','O2a F2b N4a G2b J4d']
PS=['S1a V1b M2a A2a J1p','S2a M5b V3a J4d','S6a V2b M7a J3p','S5b V3a M6a J2b','S4a V5a M1b A1a J1d']
US=['P1a O2b J1p','P3a O5b J4d','P2a A2b J2a','P1b O1a J3p','P2b O6a J1d']
BS=['N2a R1b G2a J2b','N4a R3a G1b J1p','R3a G2b J4d','N2b R1a G1b J3p']
AS_=['A3a B2b J1p','A1a B2b J4d','A2a B1b J3p','A3b B1a J2b']
KS=['K1a X L1b Q1a','X K2a L2b Q2a','K2b X L3a Q1b','K1b X Q2a L1b']
HP_=['O1a F4b L1a W2b J1p','O2a F5b W1a N1b J4d','O3a F3a L2b W3a J2a','O5b F1a W2b L3a J3p','O6a F2b W3a N2b J1d','O4a F6a W1b L1a J2a','O1b F5a W2a N3b J3p']
PP=['O2a V1b P1a J1p','O6a V3a P2b J4d','O1a V5b P3a J2b','O5b V2a P1a J3p']
LP=['F4a L1b Q1a J1p','F1a L3b Q2a J4d','F5a L2b Q1a J2b','F3a L1b Q2a J3p','F6a L2b Q1a J1d']
WP=['W1a A2b J1p','W3a J4d','W2a A1b J3p','W1b A2a J2b']
JDL={'sekolah':{'profil':('Profil sekolah','Kenali cara kami mengajar, siapa yang mengajar, dan apa yang kami jaga setiap hari.'),'guru':('Guru kami','Orang-orang yang menyapa siswa setiap pagi dan mengenal mereka satu per satu.'),'berita':('Berita dan pengumuman','Kabar kelas, jadwal, dan cerita kegiatan terbaru.'),'galeri':('Galeri','Suasana belajar, bermain, dan berkarya di sekolah.'),'kontak':('Kontak dan PSB','Tanyakan apa saja, atau atur waktu untuk melihat sekolah.')},
'perusahaan':{'profil':('Tentang kami',None),'layanan':('Layanan','Pilih yang Anda butuhkan. Jika belum yakin, tanyakan dulu, kami bantu mengarahkan.'),'portofolio':('Portofolio','Beberapa pekerjaan yang pernah kami selesaikan.'),'berita':('Berita','Kabar terbaru dan panduan singkat yang bisa langsung dipakai.'),'kontak':('Kontak','Kirim pertanyaan Anda. Kami membalas pada jam kerja.')}}
NP=IS.L('''doc|Jelas sejak awal|Harga dan waktu tertulis sebelum pekerjaan dimulai.
clock|Tepat waktu|Jika ada perubahan, Anda tahu lebih dulu dari kami.
shield|Bertanggung jawab|Yang kurang kami perbaiki tanpa berdebat.
chat|Mudah dihubungi|Satu nomor, dijawab oleh orang yang paham pekerjaannya.''')
TP=IS.L('''Rahmat Hidayat|Direktur
Nadia Kusuma|Operasional
Bimo Prasetyo|Kepala tim lapangan
Citra Amalia|Layanan pelanggan''')
def data(slug,jenis,i):
    t=T[slug]
    if jenis=='sekolah':
        tp=t['tipe']; n=t.get('nama','Pandai Cendekia'); te=IS.TENT[tp]; kb=IS.KABAR[tp]; r=i%len(kb) if tp=='smp' else i%3
        g=IS.GURU.get({'smp':'umum','alam':'sd'}.get(tp,tp))
        return dict(nama=n,hal=[('beranda','Beranda'),('profil','Profil'),('guru','Guru'),('berita','Berita'),('galeri','Galeri'),('kontak','Kontak')],ajak='Daftar PSB',ringkas={'smp':'Sekolah menengah dengan kelas kecil dan guru yang mengenal siswanya.','sd':'Sekolah dasar yang hangat, aman, dan penuh kegiatan.','smk':'Sekolah kejuruan dengan bengkel yang buka sepanjang hari.','asrama':'Sekolah berasrama yang menyatukan ilmu, hafalan, dan adab.','alam':'Sekolah alam tempat anak belajar dari kebun dan sawah.','seni':'Sekolah dengan studio seni yang buka setiap hari.'}[tp],
            telp='0812-0000-0000',jam='Senin sampai Jumat, 07.00 sampai 15.00',email='info@pandaicendekia.sch.id',alamat='Jalan Pendidikan 10, Kota Anda',jamrinci=['Senin sampai Jumat','07.00 sampai 15.00','Sabtu, dengan janji'],tanyaform='Apa yang ingin Anda tanyakan?',tentang=te[i%len(te)],prog=IS.PROG[tp],kabar=kb[r:]+kb[:r],guru=g,tp=tp)
    c=IP.C[slug]
    return dict(c,nama=t.get('nama','Daya Usaha Berjaya'),hal=[('beranda','Beranda'),('profil','Profil'),('layanan','Layanan'),('portofolio','Portofolio'),('berita','Berita'),('kontak','Kontak')],telp='0812-0000-0000',jam='Senin sampai Sabtu, 08.00 sampai 17.00',email='halo@dayausahaberjaya.com',alamat='Jalan Industri 25, Kota Anda',jamrinci=['Senin sampai Jumat','08.00 sampai 17.00','Sabtu sampai 13.00'],tanyaform='Apa yang Anda butuhkan?')
FK={'smp':'d2c6f0 c0743c 0a0414 8a7808 f86ea2 a0c68a','sd':'59b74c 5ff0b0 557bba 8a5d24 77b38d 16d30b','smk':'kbengkel kcnc kputih cbe349 kjalan f86ea2','asrama':'312b90 kbahasa 87d978 cea0fe ktahfiz 4646d1','alam':'bf4989 a218aa a0c68a f98a96 cdaa94 59b74c','seni':'6c50f3 6b2356 87411f 514471 6b86b7 85504c'}
FP=dict(l.split(':') for l in '''bold-red-and-charcoal:caf725 e01f68 3ffc14 24a3f1 0a0663 0cfb38
clean-blue-and-white:dae627 800e05 592dc4 c5b1c9 e70116 f856ab
elegant-green-and-brass:9c7b46 bc8403 4b8b34 53f38c eba147 b3c555
fresh-leaf-and-lime:bbbce1 3597a7 e07f2e 512373 bbbce1 3597a7
formal-navy-and-silver:3ea9ac 89fd0b e2263e cdcc91 19223a 0cfb38
warm-chili-and-butter:1d0426 943592 ce23c1 2781bc 943592 00238b
modern-violet-and-mint:592dc4 b5e246 7e50f7 401320 3d7021 d489c9
calm-aqua-and-coral:b5e246 2ce144 e8b86a 1fc254 b5e246 f58ba8
industrial-steel-and-yellow:8ff982 592dc4 a59a08 6f7cd0 eae3df 181c01
sunny-sky-and-orange:c30e5f a218aa cdcc91 bc8403 ce3e29 53f38c
vivid-sunset-and-cobalt:c5b1c9 527c91 f856ab e70116 592dc4 800e05
bold-mustard-and-rust:00238b 1698df 89fd0b a1ae68 d94aec bbbce1
deep-blue-and-white:d489c9 b5e246 592dc4 caf725 ce23c1 3d7021
vintage-cream-and-red:113e12 a9522d 0cfb38 041f55 19223a 53f38c
zesty-teal-and-peach:255edd 44158e e1607d 00238b ce23c1 1d0426
lively-indigo-and-lemon:099ce3 958d66 b3c555 b51462 a9522d 791f27
gentle-mint-and-berry:1698df 5ff0b0 cf168a 95138e c0743c 85504c
fresh-ivory-and-sage:2e5a12 ce1ab7 5eb2ad 2e5a12 ce1ab7 5eb2ad
creative-ink-and-scarlet:600eba b3c555 791f27 eba147 53f38c 9c7b46
cheerful-yellow-and-walnut:041f55 59705e 7e50f7 a9522d 113e12 c0743c
precise-white-and-ruby:f58ba8 3083a9 e8b86a 095e29 d2c6f0 3083a9
wholesome-blue-and-wheat:2781bc eddccf dae627 592dc4 800e05 eddccf
solid-onyx-and-crimson:24a3f1 3c66e6 0a0663 caf725 19223a f856ab
bright-cobalt-and-lime:039b15 db55c9 b55673 b3299b 039b15 1c579c
smart-tangerine-and-green:c2363c 3083a9 a59a08 d489c9 8ff982 3083a9
practical-red-and-white:caf725 a1ae68 eae3df e01f68 71c373 3c66e6
swift-azure-and-green:8e04b1 8ff982 a59a08 71c373 592dc4 eae3df
sturdy-yellow-and-ice:82b361 d30b4a 3c66e6 82b361 caf725 d30b4a'''.split('\n'))
def s_kabar(s,D):
    from tema import F
    a=IS.KABAR[D['tp']]; f=F(FK[D['tp']]); return [s_idx(s,f[a.index(x)]) for x in D['kabar']]
def nfoto(s,v,n):
    k=len(T[s.T['slug']]['foto']); n=min(n,k); return n if v==1 else max(3,n//3*3)
def rakit(s,hal,pola):
    D=s.D; o=''; sk=s.jenis=='sekolah'; bk=0
    from tema import F
    q=lambda st:[s_idx(s,x) for x in F(st)]
    for tk in pola.split():
        s.antre=[]
        k=tk[0]; v=int(tk[1]) if len(tk)>1 else 0; P=s.pal(tk[2]) if len(tk)>2 else None
        if k=='O':
            if sk:
                j,x=D['tentang'] if hal=='beranda' else ('Guru juga terus belajar',['Setiap Rabu sore para guru saling mengunjungi kelas dan membahas cara mengajar yang berhasil.','Anda dapat membuat janji dengan wali kelas kapan saja lewat WhatsApp sekolah.'])
                o+=s.pembuka(v,P,dict(judul=j,isi=x,tombol=('Kenali sekolah kami','profil') if hal=='beranda' else ('Buat janji','kontak')))
            else:
                j,x=D['tentang']
                if hal=='profil': j,x='Cara kami bekerja',[x[-1],'Sebelum memulai, kami memastikan Anda paham apa yang akan dikerjakan, berapa biayanya, dan kapan selesai.']
                o+=s.pembuka(v,P,dict(judul=j,isi=x,tombol=('Tentang kami','profil') if hal=='beranda' else ('Hubungi kami','kontak')))
        elif k=='S': o+=s.pembuka(v,P,dict(judul=IS.SAMBUT[0],isi=IS.SAMBUT[1]+[f'<strong>{D["guru"][0][0]}</strong><br>{D["guru"][0][1]}']))
        elif k=='F':
            if v==4 and not sk:
                if s.T.get('fl'): s.antre=q(s.T['fl'])
                else: v=1
            if sk: o+=s.petak(v,P,D['prog'][0],'',D['prog'][1],('Tanya program','kontak'))
            else: o+=s.petak(v,P,D['layj'] if hal=='beranda' else 'Yang bisa kami bantu','',D['lay'],('Semua layanan','layanan') if hal=='beranda' else None)
        elif k=='V': o+=s.petak(v,P,'Yang kami jaga setiap hari' if sk else 'Pegangan kami dalam bekerja','',IS.NILAI if sk else NP,None,4 if v in(1,3) else 2)
        elif k=='M': o+=s.petak(v,P,'Misi kami','Tumbuhnya siswa yang berilmu, berakhlak, dan siap menghadapi zamannya.',[(q,a,b) for q,(a,b) in zip(('book','users','heart','chat'),IS.MISI)],None,4 if v==1 else 2)
        elif k=='N':
            if sk: s.antre=s_kabar(s,D)[:4 if v==2 else 3]
            o+=s.kabar(v,P,'Kabar terbaru' if hal=='beranda' else 'Terbaru',D['kabar'][:4 if v==2 else 3],('Semua berita','berita') if hal=='beranda' else None)
        elif k=='R':
            if sk: s.antre=s_kabar(s,D)[3 if v==1 else 2 if pola.split()[0][0]=='N' else 0:]
            o+=s.kabar(v,P,'Berita lainnya' if pola.split()[0][0]=='N' else 'Semua berita',D['kabar'][3:] if v==1 else D['kabar'][2:] if pola.split()[0][0]=='N' else D['kabar'])
        elif k=='A': o+=s.album(v,P,'' if hal=='galeri' else ('Suasana sekolah' if sk else 'Di balik pekerjaan kami'),'',nfoto(s,v,(9 if v!=1 else 8) if hal=='galeri' else (6 if v!=1 else 5)),('Buka galeri','galeri') if sk and hal!='galeri' else None)
        elif k=='B': o+=s.karya(v,P,[('Kegiatan kelas','Belajar, bertanya, dan mencoba bersama'),('Klub sore','Dipilih sendiri oleh siswa setiap semester'),('Hari istimewa','Pentas, pameran, dan perayaan sekolah')][:3 if v==2 else 2],'Album kegiatan')
        elif k=='W':
            s.antre=q(FP[s.T['slug']])
            o+=s.karya(v,P,D['por'][:({1:4,2:3,3:3}[v]) if hal=='beranda' else (4 if v==3 else 6)],D['porj'] if hal=='beranda' else '')
        elif k=='G':
            if sk: o+=s.agenda(v,P,'Agenda terdekat',IS.AGENDA)
        elif k=='P': o+=s.orang(v,P,'' if hal=='guru' else 'Tim yang akan Anda temui',D['guru'] if sk else TP)
        elif k=='L': o+=s.langkah(v,P,'Cara mendaftar' if sk else 'Alur kerja',IS.PSB if sk else D['langkah'],'')
        elif k=='Q': o+=s.tanya(v,P,'Yang sering ditanyakan',IS.FAQ if sk else D['faq'])
        elif k=='K': o+=s.kontak(v,P)
        elif k=='X': o+=s.peta()
        elif k=='J':
            a=('Lihat sekolah lebih dekat','Pilih hari kunjungan, lalu guru kami akan menemani Anda berkeliling.','Atur kunjungan') if sk else D['aj']
            o+=s.ajakan(v,P,*a)
    return o
# ---------- bagian atas beranda dari desain lama ----------
def ganti_menu(s,t):
    H=s.D['hal'][1:]; slug=s.T['slug']
    kecil=slug in('organic-cream-and-olive','fresh-ivory-and-sage')
    def isi(tmpl,akhir):
        L=H[:-1] if slug in('sunny-yellow-and-black','bold-mustard-and-rust') else H
        o=''
        for k,n in L: o+=f'<a href="{s.url(k)}" style="{tmpl.replace("color: inherit","color:#3A0E14") if slug=="warm-ochre-and-maroon" and k in("profil","guru","berita") else tmpl}">{n.lower() if kecil else n}</a>'
        return o+akhir
    m=re.search(r'(<nav[^>]*>)(.*?)</nav>',t,re.S)
    if m:
        an=re.findall(r'<a [^>]*style="([^"]*)"[^>]*>(.*?)</a>',m[2],re.S); full=re.findall(r'<a .*?</a>',m[2],re.S)
        tb=[f for f in full if re.search(r'padding: ?1\dpx 2',f)]; bi=[a for a,f in zip(an,full) if f not in tb]
        up=bi[0][1].isupper(); st=bi[-1][0]; ber=''
        if slug=='solid-onyx-and-crimson': st=bi[1][0]; tb=[re.sub(r'style="','style="white-space:nowrap;',full[-1])]; st=st.replace('0 24px','0 17px')
        if re.search('beranda',bi[0][1],re.I): ber=f'<a href="{s.url("beranda")}" style="{bi[0][0]}">{bi[0][1]}</a>'
        if slug=='trusted-blue-and-ochre': st='margin-left:36px;color:#FFFFFF;text-decoration:none'
        x=ber+isi(st,''.join(tb)); 
        if up: x=re.sub(r'>([^<]+)<',lambda q:'>'+q[1].upper()+'<',x)
        nv=m[1]
        if len(tb): nv=re.sub(r'gap: ?\d+px','gap: 28px',nv)
        return t[:m.start()]+nv+x+'</nav>'+t[m.end():]
    m=re.search(r'(<div style="display:flex;align-items:center;gap:)34px(">)((?:<span[^>]*>[^<]*</span>)+)(</div>)',t)
    sp=re.findall(r'<span([^>]*)>([^<]*)</span>',m[3]); tb=''.join(f'<a href="{s.url("kontak")}"{a.replace("display:inline-block","text-decoration:none;display:inline-block")}>{b}</a>' for a,b in sp if a)
    return t[:m.start()]+m[1]+'28px'+m[2]+isi('color:inherit;text-decoration:none',tb)+m[4]+t[m.end():]
def lama(s):
    slug=s.T['slug']
    if slug in asal.A:
        t=asal.A[slug]
        def mn(m):
            top,bg,fg=m[1].split('|')[0],m[1].split('|')[0],m[1].split('|')[1]; lc=(m[1].split('|')+[''])[2]
            return s.menu('beranda',bg,fg,lc or None)
        t=re.sub(r'@@MENU\|([^@]*)@@',mn,t)
    else:
        t=SRC[slug]; t=t[t.find('</helmet>')+9:t.find('</x-dc>')].strip(); t=ganti_menu(s,t)
        t=re.sub(r'/_blob/(\w{6})\w+',r'@@\1@@',t)
    def ke(m):
        a=m[1].lower()
        for k,h in (('kabar|berita|artikel','berita'),('karya|hasil|portofolio|album','galeri' if s.jenis=='sekolah' else 'portofolio'),('guru|pengajar','guru' if s.jenis=='sekolah' else 'profil'),('profil|tentang','profil'),('layanan|produk|menu|semua|buku|kursi|bisnis','profil' if s.jenis=='sekolah' else 'layanan')):
            if re.search(k,a): return f'href="{s.url(h)}"'
        return f'href="{s.url("kontak")}"'
    return re.sub(r'href="#([\w-]*)"',ke,t)
def rapi(m):
    return '<span style="'+';'.join(p for p in m[1].split(';') if re.match(r'\s*(color|font-style|font-family|background|padding|border-radius)\s*:',p))+'">'
bersih=lambda x:re.sub(r'\s+',' ',re.sub(r'<(?!br|/?em|/?span)[^>]+>','',re.sub(r'<svg.*?</svg>','',x,flags=re.S))).strip()
def hero_hp(s,t):
    T_=s.T; h=re.search(r'<h1[^>]*>(.*?)</h1>',t,re.S) or re.search('()',t); j=re.sub(r'<span style="([^"]*)">',rapi,bersih(h[1]) if h[1] else '') or 'Belajar kerja sejak di sekolah'; j=re.sub(r'<br ?/?>',' ',j).replace('</span><span','</span> <span'); j=re.sub(r'white-space: ?nowrap;?|display: ?block;?|font-size: ?\d+px;?|position: ?\w+;?|left: ?[-\d]+px;?|top: ?[-\d]+px;?','',j)
    ps=[bersih(x) for x in re.findall(r'<p(?:\s[^>]*)?>(.*?)</p>',t[h.end():],re.S)]; sub=next((x for x in ps if len(x)>28),s.D['ringkas']); sub=T_.get('hsub',sub)
    bt=next((bersih(x) for x in re.findall(r'<a[^>]*style="[^"]*(?:background|border:)[^"]*"[^>]*>(.*?)</a>',t[h.end():],re.S) if 3<len(bersih(x))<30),s.D['ajak'])
    bt=T_.get('hb',bt)
    from tema import F
    fo=F(T_['hf'])[0]; hal='kontak'
    if T_['mhero']=='foto':
        d=T_.get('tutup',T_['dark']); d=d if lum(d)<.12 else (T_['dark'] if lum(T_['dark'])<.12 else '#101418')
        c=rgb(d); P=dict(s.pal('d'),fg='#FFFFFF',mut='#FFFFFF',bg=d); a=next((x for x in (T_.get('btn',T_['pri']),T_['acc'],'#FFFFFF') if cr(x,d)>2.6),'#FFFFFF'); P.update(btn=a,ob=on(a,T_.get('onbtn','#FFFFFF'),T_['ink'],T_['dark']))
        jj=re.sub(r'color: ?(#\w+)',lambda m:'color:'+(m[1] if cr(m[1],d)>3.5 else a),j)
        return f'<div style="position:relative;min-height:640px;display:flex;flex-direction:column;background:{d};overflow:hidden">'+s.foto([fo] and s_idx(s,fo),'100%','0','position:absolute;inset:0;')+f'<div aria-hidden="true" style="position:absolute;inset:0;background:linear-gradient(180deg,rgba({c[0]},{c[1]},{c[2]},.55) 0,rgba({c[0]},{c[1]},{c[2]},.12) 28%,rgba({c[0]},{c[1]},{c[2]},.86) 66%,rgba({c[0]},{c[1]},{c[2]},.96))"></div>{s.menu("beranda","transparent","#FFFFFF") if cr("#FFFFFF",d)>4 else ""}<div style="position:relative;margin-top:auto;padding:210px 20px 40px;display:flex;flex-direction:column;gap:16px;align-items:flex-start">{s.h(1,jj,"#FFFFFF",0,48)}{s.p(sub,"#FFFFFF",0,18)}{s.btn(bt,P)}</div></div>'
    hb=T_.get('hbg',T_['soft'] if T_['kh']=='belah' else T_['bg']); 
    P=s.pal('a'); f=T_.get('hfg') or on(hb,T_['ink'],'#FFFFFF'); a=next((x for x in (T_.get('btn',T_['pri']),T_['acc'],T_['pri'],f) if cr(x,hb)>2.2),f); P.update(bg=hb,fg=f,mut=f,btn=a,ob=on(a,'#FFFFFF',T_['ink'],T_['dark']))
    hdc=T_.get('hd',f); hdc=hdc if cr(hdc,hb)>4.5 else f
    jj=re.sub(r'color: ?(#\w+)',lambda m:'color:'+(m[1] if cr(m[1],hb)>3.2 else 'inherit'),j)
    r=T_['ri']; r='28px' if '200px' in r or '125px' in r or '160px' in r or '140px' in r else r
    if T_['ri'].startswith('200px'): r='180px 180px 28px 28px'
    return s.menu('beranda',hb,f)+f'<div style="position:relative;background:{hb};color:{f};padding:26px 20px 0;overflow:hidden"><div style="position:relative;display:flex;flex-direction:column;gap:16px;align-items:flex-start">{s.h(1,jj,hdc,0,50)}{s.p(sub,f,0,18)}{s.btn(bt,P)}</div><div style="position:relative;margin-top:30px;background:{T_.get("hfb","transparent")};border-radius:{r};overflow:hidden">{s.foto(s_idx(s,fo),330,r)}</div><div style="height:36px"></div></div>'
def s_idx(s,fo):
    s.T['foto']=s.T['foto']+([fo] if fo not in s.T['foto'] else []); return s.T['foto'].index(fo)
def isi_lama_hp(s,t):   # ambil kartu dari bagian bawah desain lama
    h=re.search(r'</h1>',t) or re.search('',t); u=t[h.end():]; h2=re.search(r'<h2[^>]*>(.*?)</h2>',u,re.S)
    kartu=[]; pos=0
    for m in re.finditer(r'<h3[^>]*>(.*?)</h3>',u,re.S):
        sb=u[pos:m.start()]; im=re.findall(r'<img src="@@(\w+)@@"',sb); nx=u[m.end():]; e=re.search(r'<h3|</article>',nx); d=re.search(r'<p(?:\s[^>]*)?>(.*?)</p>',nx[:e.start()] if e else nx[:400],re.S)
        kartu.append((im[-1] if im else None,bersih(m[1]),bersih(d[1]) if d else '')); pos=m.end()
    if not kartu: return ''
    P=s.pal('b'); T_=s.T; o=''; from tema import F
    alat=T_['slug']=='practical-red-and-white'
    for k,(im,a,b) in enumerate(kartu[:6]):
        pakai=im and all(c[0] for c in kartu[:6]) and im not in('9823da','897853','1aa9b8')
        f=(s.foto(s_idx(s,F(im)[0]),150 if alat else 200,'0','object-fit:contain;padding:14px;box-sizing:border-box;' if alat else '')) if pakai else ''
        o+=f'<article style="background:{P["card"]};border-radius:{T_["r"]};overflow:hidden;{"" if cr(P["card"],P["bg"])>1.04 else "border:1.5px solid "+P["line"]}">{f}<div style="padding:18px 20px 22px;display:flex;flex-direction:column;gap:6px">{s.h3(a,P["cf"],22,21)}{s.p(b,P["cm"],17,17) if b else ""}</div></article>'
    jd=bersih(h2[1]) if h2 else ('Layanan kami' if s.jenis!='sekolah' else 'Di sekolah kami')
    if alat: jd='Alat pilihan'
    return s.sec(P,s.kepala(P,jd)+s.grid(1,o,24,2 if alat else 1))
# judul yang diganti Deni di kanvas desain
GANTI={'fresh-teal-and-yellow':[('Sains dan akhlak tumbuh bersama','Sains dan akhlak adalah kami')],'bold-red-and-charcoal':[('Dibangun kuat,<br>selesai tepat waktu','Dibangun kuat,<br>tempo pengerjaan tepat.'),('Dibangun kuat, selesai tepat waktu','Dibangun kuat, tempo pengerjaan tepat.')]}
def halaman(slug,jenis,i,hal,m):
    t=dict(T[slug]); D=data(slug,jenis,i); s=Hal(t,D,m,jenis); H=[h for h,_ in D['hal']]; hi=H.index(hal); s.k=hi*2+(1 if hal!='beranda' else 0)
    pk=lambda L,x:L[(i*x+hi)%len(L)]
    if hal=='beranda':
        pola=pk(HS if jenis=='sekolah' else HP_,1); at=lama(s)
        o=(hero_hp(s,at)+isi_lama_hp(s,at)) if m else at
        s.k=3; o+=rakit(s,hal,pola)
    else:
        L={'profil':PS if jenis=='sekolah' else PP,'guru':US,'galeri':AS_,'layanan':LP,'portofolio':WP,'berita':BS,'kontak':KS}[hal]
        j,x=JDL[jenis][hal]; x=x or D['ringkas']
        o=s.kh(hal,j,x,hi)+rakit(s,hal,L[(i*(2 if len(L)%2 else 1)+hi)%len(L)])
    for a,b in GANTI.get(slug,[]): o=o.replace(a,b)
    o+=s.kaki()
    if t.get('kecil'): o=re.sub(r'>([^<]+)<',lambda q:'>'+q[1].lower()+'<',o)
    w=390 if m else 1200
    root=f'<div style="position:relative;width:{w}px;overflow:hidden;background:{t["bg"]};color:{t["ink"]};font-family:{t["b"]}">{o}</div>'
    return root,dict(D['hal'])[hal]
def judul(slug): return ' '.join(w if w=='and' else w.capitalize() for w in slug.split('-'))
def semua(jenis):
    for i,slug in enumerate(URUT[jenis]):
        for m in (False,True):
            for h,_ in data(slug,jenis,i)['hal']: yield i,slug,h,m
