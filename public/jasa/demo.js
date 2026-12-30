// Demo desain website: besarkan susunan sesuai lebar layar, menu HP, dan tombol contoh.
(() => {
  const akar = document.documentElement;
  const ukur = () => {
    const l = akar.clientWidth;
    akar.style.setProperty("--skala", innerWidth < 760 ? l / 390 : Math.min(l, 1920) / 1200);
  };
  ukur();
  addEventListener("resize", ukur);

  addEventListener("DOMContentLoaded", () => {
    ukur();
    const menu = document.querySelector("#menu");
    const kabar = document.querySelector("#kabar");

    // Video latar: hanya susunan yang tampil yang dimuat dan diputar
    const jedaVideo = document.querySelector("#jeda");
    const video = [...document.querySelectorAll("video.latar")];
    let putar = !matchMedia("(prefers-reduced-motion: reduce)").matches && !navigator.connection?.saveData;
    const aturVideo = () => {
      video.forEach((v) => (putar && v.getClientRects().length ? v.play().catch(() => {}) : v.pause()));
      if (!jedaVideo) return;
      jedaVideo.textContent = putar ? "\u275A\u275A" : "\u25B6";
      jedaVideo.setAttribute("aria-label", putar ? "Jeda video" : "Putar video");
    };
    aturVideo();
    addEventListener("resize", aturVideo);
    jedaVideo?.addEventListener("click", () => {
      putar = !putar;
      aturVideo();
    });
    let jeda;
    menu.querySelector(".tutup").addEventListener("click", () => menu.close());
    document.querySelector("main").addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b) return;
      if (b.getAttribute("aria-label") === "Buka menu") return menu.showModal();
      if (b.closest("form")) {
        kabar.hidden = false;
        clearTimeout(jeda);
        jeda = setTimeout(() => (kabar.hidden = true), 4000);
      }
    });
    document.querySelector("main").addEventListener("submit", (e) => e.preventDefault());
  });
})();
