<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
@include('jasa._kepala', ['judul' => 'Jasa Website Perusahaan Terima Beres', 'deskripsi' => 'Jasa pembuatan website perusahaan mulai '.$jasa['paket']['Bronze']['harga'].'. Pilih desain siap pakai atau pesan Full Custom, sudah termasuk domain .com dan hosting tahun pertama.', 'warna' => '#D6EEFC', 'folder' => 'jasa/perusahaan'])
</head>
<body data-wa="{{ $wa }}" data-pesan="Halo admin Shafwah, saya ingin memesan website perusahaan dengan desain {desain}, paket {paket}." data-custom="Halo admin Shafwah, saya ingin konsultasi website perusahaan Full Custom.">

<a class="lewati" href="#katalog">Langsung ke katalog</a>

<div id="atas" class="hero">
<header class="wadah-atas">
<a class="merek" href="#atas"><img src="{{ asset('img/brand/layanan-website-perusahaan.svg') }}" width="248" height="52" alt="{{ $jasa['nama'] }}"></a>
<nav aria-label="Menu utama">
<a href="#katalog">Katalog</a>
<a href="#cara-pesan">Cara Pesan</a>
<a href="#paket">Paket</a>
<a href="#full-custom">Full Custom</a>
</nav>
</header>
<div class="wadah-atas hero-teks">
<h1>Website perusahaan terima beres</h1>
<p>Pilih desain siap pakai pada katalog atau kreasikan desain perusahaan Anda sendiri. Kami pandu sampai jadi.</p>
</div>
</div>

<main>
<div class="wadah-atas bilah-luar">
<div class="bilah">
<div><span>Harga</span><b>Mulai {{ $jasa['paket']['Bronze']['harga'] }}</b></div>
<div><span>Siap pakai</span><b>{{ count($jasa['desain']) }} desain</b></div>
<div><span>Konsultasi</span><b>Gratis</b></div>
<a class="tombol jingga" href="#katalog">Lihat katalog</a>
</div>
</div>

<section>
<div class="wadah mulai">
<h2>Mau mulai dari mana?</h2>
<div class="tiga">
<a href="#katalog"><img src="{{ asset('jasa/perusahaan/gedung.webp') }}" width="1351" height="892" loading="lazy" alt="Gedung kantor kaca"><b>Desain siap pakai</b><span>Pilih dari katalog, ganti dengan data perusahaan Anda</span></a>
<a href="#full-custom"><img src="{{ asset('jasa/perusahaan/konsultasi.webp') }}" width="1351" height="892" loading="lazy" alt="Konsultasi di meja kerja"><b>Full Custom</b><span>Kreasikan ide Anda, konsultasi hingga jadi</span></a>
<a href="#cara-pesan"><img src="{{ asset('jasa/perusahaan/resepsionis.webp') }}" width="1351" height="892" loading="lazy" alt="Petugas melayani tamu perusahaan"><b>Dibantu admin kami</b><span>Lima langkah dari pesan sampai website tayang</span></a>
</div>
</div>
</section>

<section id="katalog">
<div class="wadah">
<p class="label">Katalog desain</p>
<h2>Pilih desain yang cocok untuk perusahaan Anda</h2>
<p class="ket">Semua desain bisa dipakai untuk bidang usaha apa pun. Nama, warna, dan foto disesuaikan dengan perusahaan Anda.</p>
<label class="cari">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>
<input id="cari" type="search" aria-label="Cari desain" placeholder="Cari warna atau bidang usaha" autocomplete="off"></label>
<div class="kisi">
<a class="kartu-custom" href="#full-custom">
<span class="isi">
<span class="label">Full Custom</span>
<span class="judul">Kreasikan ide perusahaan Anda</span>
<span>Kirim contoh website yang Anda suka lewat chat admin, konsultasi hingga jadi.</span>
<b>Order sekarang →</b>
</span>
<svg viewBox="0 0 560 150" aria-hidden="true"><path d="M30 150V20A12 12 0 0 1 42 8H280v142z" fill="none" stroke="#3F86AD" stroke-width="1.6" stroke-dasharray="6 5"/><path d="M280 8h238a12 12 0 0 1 12 12v130H280z" fill="#FFFFFF"/><path d="M280 8h238a12 12 0 0 1 12 12v12H280z" fill="#0B2E44"/><g fill="none" stroke="#3F86AD" stroke-width="1.6" stroke-dasharray="6 5"><path d="M30 32h250M280 60H90v18h190M280 90H130v10h150M280 114h-70v26h70"/></g><path d="M280 60h190v18H280zM280 90h150v10H280z" fill="#BFE3F8"/><path d="M280 114h70v26h-70z" fill="#F47B20"/><path d="M280 0v150" stroke="#0B2E44" stroke-width="2"/></svg>
</a>
@include('jasa._kartu', ['folder' => 'jasa/perusahaan'])
</div>
<p id="kosong" class="ket" role="status" hidden>Belum ada desain yang cocok. Coba kata lain, atau pesan Full Custom.</p>
</div>
</section>

<section id="cara-pesan" class="langit">
<div class="wadah">
<p class="label">Cara pesan</p>
<h2>Dari pilih desain sampai website tayang</h2>
<ol class="langkah">
<li><span class="no">1</span><h3>Pilih desain &amp; paket</h3><p>Pilih desain di katalog, lalu tentukan paket dan halaman yang dibutuhkan perusahaan.</p></li>
<li><span class="no">2</span><h3>Order</h3><p>Pesan lewat website atau chat admin. Konsultasi gratis.</p><a class="tombol biru" href="{{ $tautan('Halo admin Shafwah, saya ingin konsultasi website perusahaan.') }}" target="_blank" rel="noopener">Chat Admin</a></li>
<li><span class="no">3</span><h3>Bayar DP minimal {{ config('shafwah.dp_percent') }}%</h3><p>Unggah bukti pembayaran di halaman pesanan atau kirim ke admin.</p></li>
<li><span class="no">4</span><h3>Kirim data lalu review</h3><p>Siapkan logo, profil, foto, dan daftar layanan. Lihat hasilnya, revisi jika perlu.</p></li>
<li><span class="no">5</span><h3>Pelunasan &amp; tayang</h3><p>Setelah lunas, website online dan alamatnya siap dibagikan ke calon klien.</p></li>
</ol>
</div>
</section>

<section id="paket">
<div class="wadah">
<p class="label">Pilihan paket</p>
<h2>Harga jelas, order mudah, terima beres.</h2>
<div class="paket">

<article>
<header><h3>Bronze</h3></header>
<p class="harga">{{ $jasa['paket']['Bronze']['harga'] }}</p>
<p class="tahunan">Mulai tahun kedua {{ $jasa['paket']['Bronze']['tahunan'] }} per tahun</p>
<ul>
<li>Website static, 5 halaman pilihan</li>
<li>Termasuk domain .com dan hosting tahun pertama</li>
<li>Tampil rapi di HP dan laptop</li>
<li>Tombol chat admin</li>
<li>Ubah isi lewat admin kami</li>
<li>3x revisi gratis</li>
</ul>
<a class="tombol muda" href="#katalog" data-paket="Bronze">Pilih desain</a>
</article>

<article class="unggul">
<header><h3>Gold</h3><span class="lencana">Disarankan</span></header>
<p class="harga">{{ $jasa['paket']['Gold']['harga'] }}</p>
<p class="tahunan">Mulai tahun kedua {{ $jasa['paket']['Gold']['tahunan'] }} per tahun</p>
<ul>
<li>Semua fitur Bronze</li>
<li>Satu akun admin untuk perusahaan</li>
<li>Dapat unggah berita, layanan, dan portofolio sendiri</li>
<li>Semua halaman bisa dipilih</li>
<li>6x revisi gratis</li>
</ul>
<a class="tombol jingga" href="#katalog" data-paket="Gold">Pilih desain</a>
</article>

<article>
<header><h3>Platinum</h3></header>
<p class="harga">{{ $jasa['paket']['Platinum']['harga'] }}</p>
<p class="tahunan">Mulai tahun kedua {{ $jasa['paket']['Platinum']['tahunan'] }} per tahun</p>
<ul>
<li>Semua fitur Gold</li>
<li>Halaman rekrutmen</li>
<li>Formulir lamaran kerja online</li>
<li>Rekap pelamar di akun admin</li>
<li>Pengumuman hasil seleksi</li>
<li>10x revisi gratis</li>
</ul>
<a class="tombol muda" href="#katalog" data-paket="Platinum">Pilih desain</a>
</article>

<article class="biru">
<header><h3>Full Custom</h3></header>
<p class="harga"><small>Mulai</small> {{ $jasa['custom'] }}</p>
<p class="tahunan">Dihitung per halaman dan fitur</p>
<ul>
<li>Desain dibuat khusus dari contoh Anda</li>
<li>Semua halaman dan fitur bisa dipilih</li>
<li>Warna dan logo mengikuti perusahaan</li>
<li>Domain .com dan hosting tahun pertama</li>
</ul>
<a class="tombol putih" href="#full-custom">Gratis konsultasi</a>
</article>

</div>
<div class="tanya">
<div><h3>Berapa biaya tahun berikutnya?</h3><p>Cukup biaya perpanjangan sesuai paket, mulai {{ $jasa['paket']['Bronze']['tahunan'] }} per tahun untuk domain dan hosting. Jika harga domain berubah, kami kabari sebelum jatuh tempo.</p></div>
<div><h3>Perusahaan kami belum punya domain. Bisa dibantu?</h3><p>Bisa. Domain .com harga normal kami daftarkan untuk Anda, sudah termasuk harga paket. Selama menunggu, website sudah bisa tayang di alamat sementara.</p></div>
<div><h3>Kami sudah punya domain sendiri. Bisa dipakai?</h3><p>Bisa. Website baru kami sambungkan ke domain yang sudah Anda miliki.</p></div>
</div>
</div>
</section>

<section id="full-custom" class="langit">
<div class="wadah dua-kolom">
<div>
<p class="label">Full Custom</p>
<h2>Punya contoh desain yang Anda suka?</h2>
<p class="ket">Kirim referensinya, kami wujudkan menjadi website perusahaan Anda sendiri. Konsultasi gratis, mulai {{ $jasa['custom'] }}, dihitung per halaman dan fitur.</p>
<ol class="tahap">
<li><span class="no">1</span><div><h3>Kirim referensi</h3><p>Contoh website, warna, logo, atau company profile.</p></div></li>
<li><span class="no">2</span><div><h3>Konsultasi</h3><p>Bahas kebutuhan perusahaan bersama admin.</p></div></li>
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
<a id="susun-web" class="tombol jingga" href="{{ route('web.custom', 'perusahaan') }}">Pesan via website</a>
<a id="kirim-susun" class="tombol wa" href="{{ $tautan('Halo admin Shafwah, saya ingin konsultasi website perusahaan Full Custom.') }}" target="_blank" rel="noopener">Konsultasi via WhatsApp</a>
</form>
</div>
</section>

<section class="ajakan">
<div class="wadah"><span>Konsultasi gratis, kami pandu sampai jadi</span><a href="{{ $tautan('Halo admin Shafwah, saya ingin konsultasi website perusahaan.') }}" target="_blank" rel="noopener">Chat Admin</a></div>
</section>
</main>

<footer class="kaki">
<div class="wadah">
<a class="merek" href="#atas"><img src="{{ asset('img/brand/layanan-website-perusahaan-dark.svg') }}" width="219" height="46" alt="{{ $jasa['nama'] }}"></a>
<p>© {{ date('Y') }} {{ $jasa['nama'] }} · bagian dari <a href="{{ route('home') }}">shafwah.id</a> · Foto: Pexels
@if($jasa['instagram'])
<br>Instagram: <a href="https://www.instagram.com/{{ $jasa['instagram'] }}/" target="_blank" rel="noopener">&#64;{{ $jasa['instagram'] }}</a>
@endif
</p>
</div>
</footer>

<!-- Pratinjau desain, terbuka saat kartu katalog diklik -->
<dialog id="pratinjau" aria-labelledby="pratinjau-judul">
<div class="gambar" tabindex="0" aria-label="Gambar desain"><img id="pratinjau-gambar" width="1200" height="1500" alt=""><a id="demo" href="#" target="_blank">Lihat demo lengkap</a></div>
<div class="panel">
<h2 id="pratinjau-judul"></h2>
<p>Nama, warna, logo, dan foto diganti dengan milik perusahaan Anda.</p>
<fieldset>
<legend>Pilih paket</legend>
@include('jasa._paket')
</fieldset>
<p>Sudah termasuk domain .com dan hosting tahun pertama.</p>
<a id="pesan-web" class="tombol jingga" href="{{ route('web.order', 'perusahaan') }}">Pesan via website</a>
<a id="pesan" class="tombol wa" href="#" target="_blank" rel="noopener">Pesan via WhatsApp</a>
<button id="tutup" class="tombol muda" type="button">Kembali ke katalog</button>
</div>
</dialog>

<script src="{{ asset('jasa/app.js') }}?v=3"></script>
</body>
</html>
