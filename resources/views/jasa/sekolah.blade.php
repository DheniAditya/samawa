<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
@include('jasa._kepala', ['judul' => 'Jasa Website Sekolah Terima Beres', 'deskripsi' => 'Jasa pembuatan website sekolah mulai '.$jasa['paket']['Bronze']['harga'].'. Pilih desain siap pakai atau pesan Full Custom, lengkap dengan domain .sch.id dan PSB online.', 'warna' => '#0B2B2E', 'folder' => 'jasa/sekolah'])
</head>
<body data-wa="{{ $wa }}" data-pesan="Halo admin Shafwah, saya ingin memesan website sekolah dengan desain {desain}, paket {paket}." data-custom="Halo admin Shafwah, saya ingin konsultasi website sekolah Full Custom.">

<!-- Ikon yang dipakai berulang -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="panah" viewBox="0 0 24 24"><path d="M4 12h16M14 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="centang" viewBox="0 0 24 24"><path d="M4 12.5l5.2 5.2L20 7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="kelopak" viewBox="-260 -260 520 520" overflow="visible"><g fill="none" stroke="currentColor" stroke-width="3"><path d="M0-40Q40-120 0-200Q-40-120 0-40zM0-200l26 50M0-200l-26 50"/><circle cy="-226" r="12"/></g></symbol>
</svg>

<a class="lewati" href="#katalog">Langsung ke katalog</a>

<header class="atas-situs">
<div class="wadah">
<a class="merek" href="#atas"><img src="{{ asset('img/brand/layanan-website-sekolah-dark.svg') }}" width="248" height="52" alt="{{ $jasa['nama'] }}"></a>
<nav aria-label="Menu utama">
<a href="#katalog">Katalog</a>
<a href="#cara-pesan">Cara Pesan</a>
<a href="#paket">Paket</a>
<a href="#full-custom">Full Custom</a>
</nav>
</div>
</header>

<main>
<section id="atas" class="hero">
<div class="wadah">
<div>
<h1>Website Sekolah Terima Beres</h1>
<p class="pembuka">Pilih desain siap pakai di bawah ini atau kreasikan desain sekolah Anda sendiri. Kami pandu sampai jadi.</p>
<div class="dua-jalur">
<a class="jalur" href="#katalog">
<span class="kecil">Pilih desain siap pakai</span>
<span class="besar">Mulai dari {{ $jasa['paket']['Bronze']['harga'] }}</span>
<span>{{ count($jasa['desain']) }} desain siap pakai</span>
<span class="ajakan">Lihat katalog <svg width="18" height="18" aria-hidden="true"><use href="#panah"/></svg></span></a>
<a class="jalur emas" href="#full-custom">
<span class="kecil">Full Custom</span>
<span class="besar">Kreasikan ide Anda</span>
<span>Chat admin, konsultasi hingga jadi</span>
<span class="ajakan">Order sekarang <svg width="18" height="18" aria-hidden="true"><use href="#panah"/></svg></span></a>
</div>
</div>
<div class="peraga">
<div class="laptop">
<div class="layar"><img src="{{ asset('jasa/sekolah/desain/casual-gold-and-teal.webp') }}" width="1200" height="1500" alt="Contoh website sekolah desain Casual Gold and Teal di layar laptop" fetchpriority="high"></div>
<div class="alas"></div>
</div>
<div class="hp"><img src="{{ asset('jasa/sekolah/psb-hp.webp') }}" width="416" height="900" alt="Contoh halaman penerimaan siswa baru di layar HP"></div>
</div>
</div>
</section>

<section id="katalog" class="katalog">
<svg class="ornamen" viewBox="-260 -260 520 520" aria-hidden="true"><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(0)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(30)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(60)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(90)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(120)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(150)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(180)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(210)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(240)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(270)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(300)"/><use href="#kelopak" x="-260" y="-260" width="520" height="520" transform="rotate(330)"/><g fill="none" stroke="currentColor" stroke-width="3"><circle r="246"/><circle r="36"/></g></svg>
<div class="wadah">
<p class="label">Katalog desain</p>
<h2>Pilih desain yang cocok untuk sekolah Anda</h2>
<p class="ket">Semua desain bisa dipakai untuk jenjang apa pun. Nama, warna, dan foto disesuaikan dengan sekolah Anda.</p>
<label class="cari">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>
<input id="cari" type="search" aria-label="Cari desain" placeholder="Cari gaya atau warna" autocomplete="off"></label>

<div class="kisi">
<a class="kartu-custom" href="#full-custom">
<span class="isi">
<span class="label">Full Custom</span>
<span class="judul">Kreasikan ide sekolah Anda</span>
<span class="teks">Kirim contoh website yang Anda suka lewat chat admin, konsultasi hingga jadi.</span>
<span class="ajakan">Order sekarang <svg width="18" height="18" aria-hidden="true"><use href="#panah"/></svg></span>
</span>
<svg viewBox="0 0 560 136" aria-hidden="true"><defs><clipPath id="fc-kiri"><rect x="0" y="0" width="280" height="158"></rect></clipPath><clipPath id="fc-kanan"><rect x="280" y="0" width="280" height="158"></rect></clipPath><clipPath id="fc-jendela"><path d="M34 158V20a12 12 0 0 1 12-12h468a12 12 0 0 1 12 12v138z"></path></clipPath></defs>
<g clip-path="url(#fc-kiri)"><path d="M34 170V20a12 12 0 0 1 12-12h468a12 12 0 0 1 12 12v150M34 32h492" fill="none" stroke="#CDB476" stroke-width="1.600" stroke-dasharray="6 5"></path><g fill="none" stroke="#CDB476" stroke-width="1.600"><circle cx="50" cy="20" r="3.500"></circle><circle cx="62" cy="20" r="3.500"></circle><circle cx="74" cy="20" r="3.500"></circle></g><rect x="52" y="42" width="20" height="14" rx="4" fill="none" stroke="#CDB476" stroke-width="1.600" stroke-dasharray="6 5"></rect><rect x="356" y="45" width="34" height="8" rx="4" fill="none" stroke="#CDB476" stroke-width="1.600" stroke-dasharray="6 5"></rect><rect x="404" y="45" width="34" height="8" rx="4" fill="none" stroke="#CDB476" stroke-width="1.600" stroke-dasharray="6 5"></rect><rect x="452" y="45" width="34" height="8" rx="4" fill="none" stroke="#CDB476" stroke-width="1.600" stroke-dasharray="6 5"></rect><rect x="130" y="62" width="300" height="17" rx="6" fill="none" stroke="#CDB476" stroke-width="1.600" stroke-dasharray="6 5"></rect><rect x="180" y="86" width="200" height="9" rx="5" fill="none" stroke="#CDB476" stroke-width="1.600" stroke-dasharray="6 5"></rect><rect x="222" y="104" width="116" height="25" rx="12.500" fill="none" stroke="#CDB476" stroke-width="1.600" stroke-dasharray="6 5"></rect></g>
<g clip-path="url(#fc-kanan)"><rect x="52" y="42" width="20" height="14" rx="4" fill="#EBCB74"></rect><rect x="356" y="45" width="34" height="8" rx="4" fill="#FFFFFF"></rect><rect x="404" y="45" width="34" height="8" rx="4" fill="#FFFFFF"></rect><rect x="452" y="45" width="34" height="8" rx="4" fill="#FFFFFF"></rect><rect x="130" y="62" width="300" height="17" rx="6" fill="#FFFFFF"></rect><rect x="180" y="86" width="200" height="9" rx="5" fill="#CFE0DE"></rect><rect x="222" y="104" width="116" height="25" rx="12.500" fill="#EBCB74"></rect></g>
<path d="M280 0v158" stroke="#FFFFFF" stroke-width="2"></path><path d="M277 15.500l-4.500 4.500 4.500 4.500M283 15.500l4.500 4.500-4.500 4.500" fill="none" stroke="#071D1F" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg>
</a>
@include('jasa._kartu', ['folder' => 'jasa/sekolah'])
</div>
<p id="kosong" class="kosong" role="status" hidden>Belum ada desain yang cocok. Coba kata lain, atau pesan Full Custom.</p>
</div>
</section>

<section id="cara-pesan">
<div class="wadah">
<p class="label">Cara pesan</p>
<h2>Dari pilih desain sampai website tayang</h2>
<ol class="langkah">
<li><span class="no">1</span><h3>Pilih desain &amp; paket</h3><p>Pilih desain di katalog, lalu tentukan paket dan halaman yang dibutuhkan sekolah.</p></li>
<li class="hijau"><span class="no">2</span><h3>Order</h3><p>Pesan lewat website atau chat admin. Konsultasi gratis.</p><a class="tombol wa" href="{{ $tautan('Halo admin Shafwah, saya ingin konsultasi website sekolah.') }}" target="_blank" rel="noopener">Chat Admin</a></li>
<li><span class="no">3</span><h3>Bayar DP minimal {{ config('shafwah.dp_percent') }}%</h3><p>Unggah bukti pembayaran di halaman pesanan atau kirim ke admin.</p></li>
<li><span class="no">4</span><h3>Kirim data lalu review</h3><p>Siapkan logo, profil, foto, dan daftar guru. Lihat hasilnya, revisi jika perlu.</p></li>
<li><span class="no">5</span><h3>Pelunasan &amp; tayang</h3><p>Setelah lunas, website online dan alamatnya siap dibagikan ke wali murid.</p></li>
</ol>
</div>
</section>

<section id="paket" class="krem">
<div class="wadah">
<p class="label">Pilihan paket</p>
<h2>Harga jelas, order mudah, terima beres.</h2>
<div class="paket">

<article>
<header><h3>Bronze</h3></header>
<p class="harga">{{ $jasa['paket']['Bronze']['harga'] }}</p>
<p class="tahunan">{{ $jasa['paket']['Bronze']['tahunan'] }} per tahun berikutnya</p>
<ul>
<li>Website static, 5 halaman pilihan</li>
<li>Gratis domain .sch.id tahun pertama</li>
<li>Tampil rapi di HP dan laptop</li>
<li>Tombol chat admin</li>
<li>Ubah isi lewat admin kami</li>
<li>3x revisi gratis</li>
</ul>
<a class="tombol" href="#katalog" data-paket="Bronze">Pilih desain</a>
</article>

<article class="unggul">
<header><h3>Gold</h3><span class="lencana">Disarankan</span></header>
<p class="harga">{{ $jasa['paket']['Gold']['harga'] }}</p>
<p class="tahunan">{{ $jasa['paket']['Gold']['tahunan'] }} per tahun berikutnya</p>
<ul>
<li>Semua fitur Bronze</li>
<li>Satu akun admin untuk sekolah</li>
<li>Dapat unggah artikel, agenda, dan galeri sendiri</li>
<li>Semua halaman bisa dipilih</li>
<li>6x revisi gratis</li>
</ul>
<a class="tombol" href="#katalog" data-paket="Gold">Pilih desain</a>
</article>

<article>
<header><h3>Platinum</h3></header>
<p class="harga">{{ $jasa['paket']['Platinum']['harga'] }}</p>
<p class="tahunan">{{ $jasa['paket']['Platinum']['tahunan'] }} per tahun berikutnya</p>
<ul>
<li>Semua fitur Gold</li>
<li>Fitur PSB online</li>
<li>Formulir pendaftaran siswa</li>
<li>Rekap pendaftar di akun admin</li>
<li>Pengumuman hasil seleksi</li>
<li>10x revisi gratis</li>
</ul>
<a class="tombol" href="#katalog" data-paket="Platinum">Pilih desain</a>
</article>

<article class="gelap">
<header><h3>Full Custom</h3></header>
<p class="harga">Mulai {{ $jasa['custom'] }}</p>
<p class="tahunan">Dihitung per halaman dan fitur</p>
<ul>
<li>Desain dibuat khusus dari contoh Anda</li>
<li>Semua halaman dan fitur bisa dipilih</li>
<li>Warna dan logo mengikuti sekolah</li>
<li>Pendampingan domain .sch.id</li>
</ul>
<a class="tombol" href="#full-custom">Gratis konsultasi</a>
</article>

</div>
<div class="tanya">
<p>Sekolah kami belum punya domain .sch.id. Bisa dibantu?</p>
<p>Bisa. Kami dampingi pendaftarannya. Selama menunggu, website sudah bisa tayang di alamat sementara.</p>
<p>Kalau ingin memakai .com atau&nbsp;.id?</p>
<p>Bisa juga, dengan tambahan biaya sesuai harga domainnya.</p>
</div>
</div>
</section>

<section id="full-custom">
<div class="wadah dua-kolom">
<div>
<p class="label">Full Custom</p>
<h2>Punya contoh desain yang Anda suka?</h2>
<p class="ket">Kirim referensinya, kami wujudkan menjadi website sekolah Anda sendiri. Konsultasi gratis, mulai {{ $jasa['custom'] }}, dihitung per halaman dan fitur.</p>
<ol class="tahap">
<li><span class="no">1</span><div><h3>Kirim referensi</h3><p>Contoh website, warna, logo, atau brosur sekolah.</p></div></li>
<li><span class="no">2</span><div><h3>Konsultasi</h3><p>Bahas kebutuhan sekolah bersama admin.</p></div></li>
<li><span class="no">3</span><div><h3>Desain &amp; revisi</h3><p>Lihat hasilnya, revisi sampai pas, lalu tayang.</p></div></li>
</ol>
</div>
<form id="susun" class="susun">
<h3>Susun halaman website Anda</h3>
<p>Centang yang dibutuhkan, lalu pesan via website atau WhatsApp.</p>
<div class="pilihan">
@include('jasa._halaman')
</div>
<p class="jumlah"><span>Halaman terpilih</span><output id="jumlah">{{ $jasa['tercentang'] }}</output></p>
<a id="susun-web" class="tombol penuh" href="{{ route('web.custom', 'sekolah') }}">Pesan via website</a>
<a id="kirim-susun" class="tombol wa penuh" href="{{ $tautan('Halo admin Shafwah, saya ingin konsultasi website sekolah Full Custom.') }}" target="_blank" rel="noopener">Konsultasi via WhatsApp</a>
</form>
</div>
</section>
</main>

<footer>
<div class="wadah">
<div>
<a class="merek" href="#atas"><img src="{{ asset('img/brand/layanan-website-sekolah.svg') }}" width="219" height="46" alt="{{ $jasa['nama'] }}"></a>
<p>© {{ date('Y') }} {{ $jasa['nama'] }} · bagian dari <a href="{{ route('home') }}">shafwah.id</a> · All photos by Pexels</p>
</div>
@if($jasa['instagram'])
<p>Instagram: <a href="https://www.instagram.com/{{ $jasa['instagram'] }}/" target="_blank" rel="noopener">&#64;{{ $jasa['instagram'] }}</a></p>
@endif
</div>
</footer>

<a class="chat" href="{{ $tautan('Halo admin Shafwah, saya ingin konsultasi website sekolah.') }}" target="_blank" rel="noopener"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1.4-4.2A8.5 8.5 0 1 1 8.6 19z"/><path d="M8.5 11h7M8.5 14h4.5"/></svg>Chat Admin</a>

<!-- Pratinjau desain, terbuka saat kartu katalog diklik -->
<dialog id="pratinjau" aria-labelledby="pratinjau-judul">
<div class="gambar" tabindex="0" aria-label="Gambar desain"><img id="pratinjau-gambar" width="1200" height="1500" alt=""><a id="demo" href="#" target="_blank">Lihat demo lengkap</a></div>
<div class="panel">
<h2 id="pratinjau-judul"></h2>
<p>Nama, warna, logo, dan foto diganti dengan milik sekolah Anda.</p>
<fieldset>
<legend>Pilih paket</legend>
@include('jasa._paket')
</fieldset>
<a id="pesan-web" class="tombol penuh utama" href="{{ route('web.order', 'sekolah') }}">Pesan via website</a>
<a id="pesan" class="tombol wa penuh" href="#" target="_blank" rel="noopener">Pesan via WhatsApp</a>
<button id="tutup" class="tombol penuh" type="button">Kembali ke katalog</button>
</div>
</dialog>

<script src="{{ asset('jasa/app.js') }}?v=3"></script>
</body>
</html>
