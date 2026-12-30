"""Menulis ulang semua halaman demo desain (sekolah dan perusahaan).

Jalankan: python3 tools/jasa/demo.py
Hasil: resources/jasa/demo/{jasa}/{desain}/{halaman}.html dan resources/jasa/demo/info.json
Tiap berkas berisi dua susunan: laptop (lebar 1200) dan HP (lebar 390).
@U@ = alamat demo desain, @F@ = folder foto; keduanya diisi DemoController.
"""
import html,json,os,re,shutil
from tema import DI
from bangun import T,URUT,data,font,halaman,judul
AKAR=os.path.join(DI,'..','..'); KELUAR=os.path.join(AKAR,'resources','jasa','demo'); FOTO=os.path.join(AKAR,'public','jasa','foto')

def rapikan(isi,hp):
    isi=re.sub(r'@@(\w+)@@',r'@F@/\1.webp',isi)
    isi=re.sub(r'href="[a-z-]+?(?:-hp)?-(beranda|profil|guru|berita|galeri|kontak|layanan|portofolio)\.dc\.html"',lambda m:'href="@U@'+('' if m[1]=='beranda' else '/'+m[1])+'"',isi)
    isi=isi.replace('<img ','<img loading="lazy" decoding="async" ')
    if hp:  # kedua susunan ada di satu halaman, jadi id-nya dibedakan
        isi=re.sub(r'( id=| for=)"([^"]+)"',r'\1"hp-\2"',isi)
        isi=re.sub(r'url\(#([\w-]+)\)',r'url(#hp-\1)',isi); isi=re.sub(r'href="#([\w-]+)"',r'href="#hp-\1"',isi)
    return isi

def utama():
    shutil.rmtree(KELUAR,ignore_errors=True); info={}; n=0
    for jasa in URUT:
        info[jasa]={}
        for i,slug in enumerate(URUT[jasa]):
            hal=data(slug,jasa,i)['hal']; os.makedirs(os.path.join(KELUAR,jasa,slug))
            for kode,_ in hal:
                isi=''.join(f'<div class="{k}">{rapikan(halaman(slug,jasa,i,kode,hp)[0],hp)}</div>\n' for k,hp in (('laptop',False),('hp',True)))
                assert '.dc.html' not in isi and '@@' not in isi,(slug,kode)
                for f in set(re.findall(r'@F@/(\w+\.webp)',isi)): assert os.path.exists(os.path.join(FOTO,f)),(slug,f)
                open(os.path.join(KELUAR,jasa,slug,kode+'.html'),'w').write(isi); n+=1
            t=T[slug]
            info[jasa][slug]=dict(nama=judul(slug),halaman=dict(hal),font=[html.unescape(u) for u in re.findall(r'href="([^"]+)"',font(t))],huruf=t['b'],latar=t['bg'],tinta=t['ink'])
    json.dump(info,open(os.path.join(KELUAR,'info.json'),'w'),ensure_ascii=False,indent=1)
    print(n,'halaman')
if __name__=='__main__': utama()
