// Dipakai bersama oleh /website-sekolah dan /website-perusahaan.
// Nomor WhatsApp dan kalimat pesan dibaca dari atribut data-* di <body>.
(() => {
  const $ = (s) => document.querySelector(s);
  const semua = (s) => [...document.querySelectorAll(s)];
  const { wa, pesan, custom } = document.body.dataset;
  const tautan = (isi) => wa + "?text=" + encodeURIComponent(isi);

  // Pencarian katalog: semua kata yang diketik harus cocok
  const kartu = semua(".kartu");
  const saring = () => {
    const kata = $("#cari").value.toLowerCase().split(/\s+/).filter(Boolean);
    let ada = 0;
    kartu.forEach((k) => {
      const cocok = kata.every((w) => k.dataset.kata.includes(w));
      k.hidden = !cocok;
      if (cocok) ada++;
    });
    $("#kosong").hidden = ada > 0;
  };
  $("#cari").addEventListener("input", saring);
  saring();

  // Pratinjau desain dan pilihan paket
  const dialog = $("#pratinjau");
  let desain = "";
  const webPesan = $("#pesan-web").href;
  const perbaruiPesan = () => {
    const paket = $("input[name=paket]:checked").value;
    $("#pesan-web").href = webPesan + "?" + new URLSearchParams({ desain, paket });
    $("#pesan").href = tautan(pesan.replace("{desain}", desain).replace("{paket}", paket));
  };
  kartu.forEach((k) =>
    k.addEventListener("click", () => {
      desain = k.dataset.nama;
      $("#pratinjau-judul").textContent = desain;
      const g = $("#pratinjau-gambar");
      g.src = k.dataset.gambar;
      g.alt = "Contoh website desain " + desain;
      $("#demo").href = k.dataset.demo;
      perbaruiPesan();
      dialog.showModal();
      dialog.querySelector(".gambar").scrollTop = 0;
    })
  );
  semua("input[name=paket]").forEach((r) => r.addEventListener("change", perbaruiPesan));
  $("#tutup").addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (e) => e.target === dialog && dialog.close());

  // Tombol "Pilih desain" di kartu paket ikut menandai paketnya
  semua("[data-paket]").forEach((b) =>
    b.addEventListener("click", () => {
      $(`input[name=paket][value="${b.dataset.paket}"]`).checked = true;
    })
  );

  // Full Custom: daftar halaman yang dicentang
  const susun = $("#susun");
  const webCustom = $("#susun-web").href;
  const hitung = () => {
    const pilih = [...susun.querySelectorAll("input:checked")].map((i) => i.value);
    $("#jumlah").value = pilih.length;
    $("#susun-web").href = webCustom + "?" + new URLSearchParams(pilih.map((h) => ["halaman[]", h]));
    $("#kirim-susun").href = tautan(custom + (pilih.length ? ` Halaman yang dibutuhkan: ${pilih.join(", ")}.` : ""));
  };
  susun.addEventListener("change", hitung);
  susun.addEventListener("submit", (e) => e.preventDefault());
  hitung();
})();
