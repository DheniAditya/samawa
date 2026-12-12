(function () {
  'use strict';
  var C = window.INV || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  function toast(msg) {
    var t = $('#toast'); if (!t) return;
    t.textContent = msg; t.classList.add('show');
    clearTimeout(t._h); t._h = setTimeout(function () { t.classList.remove('show'); }, 2600);
  }

  /* ---------- Musik YouTube ---------- */
  var player = null, ready = false, wantPlay = false, playing = false;
  var btn = $('#musicBtn');
  function setPlaying(on) { playing = on; if (btn) btn.classList.toggle('playing', on); }
  if (C.yt) {
    window.onYouTubeIframeAPIReady = function () {
      player = new YT.Player('ytPlayer', {
        width: '100%', height: '100%', videoId: C.yt,
        playerVars: { autoplay: 0, controls: 1, loop: 1, playlist: C.yt, playsinline: 1, rel: 0, modestbranding: 1 },
        events: {
          onReady: function () { ready = true; if (wantPlay) player.playVideo(); },
          onStateChange: function (e) { setPlaying(e.data === YT.PlayerState.PLAYING); },
          onError: function () { if (btn) btn.hidden = true; }
        }
      });
    };
    var s = document.createElement('script'); s.src = 'https://www.youtube.com/iframe_api'; document.head.appendChild(s);
    if (btn) btn.addEventListener('click', function () {
      if (!ready) { wantPlay = true; return; }
      playing ? player.pauseVideo() : player.playVideo();
    });
  }
  function startMusic() {
    if (!C.yt) return;
    if (btn) btn.hidden = false;
    wantPlay = true;
    if (ready) player.playVideo();
  }

  /* ---------- Hiasan sudut (ornamen dari desain) ---------- */
  var ct = $('#cornerTpl');
  if (ct) $$('.sec:not(.sec-cover)').forEach(function (sec) { sec.insertBefore(ct.content.cloneNode(true), sec.firstChild); });

  /* ---------- Petunjuk scroll ---------- */
  function scrollHint() {
    var h = $('#scrollHint'); if (!h) return;
    setTimeout(function () { h.classList.add('show'); }, 450);
    setTimeout(function () { h.classList.remove('show'); }, 2450);
  }

  /* ---------- Buka undangan ---------- */
  var open = $('#openBtn');
  if (open) open.addEventListener('click', function () {
    document.body.classList.remove('is-locked');
    open.hidden = true;
    startMusic();
    scrollHint();
    var next = $('#cover') && $('#cover').nextElementSibling;
    if (next) next.scrollIntoView({ behavior: 'smooth' });
  });

  /* ---------- Reveal saat scroll ---------- */
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    $$('.reveal').forEach(function (el) { io.observe(el); });
  } else { $$('.reveal').forEach(function (el) { el.classList.add('in'); }); }

  /* ---------- Ornamen hidup di section ---------- */
  if (C.anim) {
    var secs = $$('.sec:not(.sec-cover)');
    if ('IntersectionObserver' in window) {
      var so = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('sec-in'); so.unobserve(e.target); } });
      }, { threshold: 0.12 });
      secs.forEach(function (s) { so.observe(s); });
    } else { secs.forEach(function (s) { s.classList.add('sec-in'); }); }
    // muncul bergantian
    secs.forEach(function (sec) {
      var k = 0;
      $$('.reveal', sec).forEach(function (el) { if (!el.classList.contains('sec-head')) el.style.transitionDelay = Math.min(k++ * 0.12, 0.72) + 's'; });
    });
    // kilau kecil
    secs.forEach(function (sec) {
      for (var j = 0; j < 4; j++) {
        var sp = document.createElement('i');
        sp.className = 'spark'; sp.setAttribute('aria-hidden', 'true');
        sp.style.left = (6 + Math.random() * 88) + '%'; sp.style.top = (6 + Math.random() * 88) + '%';
        sp.style.animationDelay = (Math.random() * 5).toFixed(2) + 's';
        sp.style.setProperty('--s', (0.6 + Math.random() * 0.9).toFixed(2));
        sec.appendChild(sp);
      }
    });
    // parallax hiasan sudut
    var corners = $$('.corner'), rm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches, busy = false;
    var par = function () {
      busy = false; var vh = window.innerHeight;
      corners.forEach(function (c) {
        var r = c.parentNode.getBoundingClientRect();
        if (r.bottom < -200 || r.top > vh + 200) return;
        c.style.setProperty('--py', (((r.top + r.height / 2) - vh / 2) / vh * -30).toFixed(1) + 'px');
      });
    };
    if (corners.length && !rm) { window.addEventListener('scroll', function () { if (!busy) { busy = true; requestAnimationFrame(par); } }, { passive: true }); par(); }
  }

  /* ---------- Hitung mundur ---------- */
  var cd = $('#countdown');
  if (cd && C.eventAt) {
    var target = new Date(C.eventAt).getTime();
    var tick = function () {
      var d = Math.max(0, target - Date.now()), s = Math.floor(d / 1000);
      var v = { d: Math.floor(s / 86400), h: Math.floor(s % 86400 / 3600), m: Math.floor(s % 3600 / 60), s: s % 60 };
      Object.keys(v).forEach(function (k) {
        var el = $('[data-cd="' + k + '"]', cd);
        if (el && el.textContent != v[k]) { el.textContent = v[k]; el.classList.remove('tick'); void el.offsetWidth; el.classList.add('tick'); }
      });
    };
    tick(); setInterval(tick, 1000);
  }

  /* ---------- Salin ---------- */
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var txt = b.getAttribute('data-copy');
      var done = function () { toast('Tersalin: ' + txt); };
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(done, done);
      else { var ta = document.createElement('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select(); document.execCommand('copy'); ta.remove(); done(); }
    });
  });

  /* ---------- Lightbox ---------- */
  var lb = $('#lightbox');
  if (lb) {
    $$('[data-lightbox]').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); $('img', lb).src = a.href; lb.hidden = false; });
    });
    lb.addEventListener('click', function () { lb.hidden = true; });
  }

  /* ---------- Kirim form ---------- */
  function post(url, data) {
    return fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json', 'X-CSRF-TOKEN': C.csrf },
      body: JSON.stringify(data)
    }).then(function (r) { return r.json().then(function (j) { if (!r.ok) throw j; return j; }); });
  }
  function formData(f) { var o = {}; new FormData(f).forEach(function (v, k) { o[k] = v; }); return o; }
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }

  var wf = $('#wishForm');
  if (wf) wf.addEventListener('submit', function (e) {
    e.preventDefault();
    var data = formData(wf);
    if (!C.wishUrl) { toast('Ini contoh desain. Ucapan tersimpan saat undangan sudah tayang.'); return; }
    post(C.wishUrl, data).then(function (j) {
      var li = document.createElement('li'); li.className = 'card wish';
      li.innerHTML = '<b>' + esc(j.name) + '</b><p>' + esc(j.message) + '</p><time>baru saja</time>';
      $('#wishList').prepend(li);
      var c = $('#wishCount'); if (c) c.textContent = (+c.textContent || 0) + 1;
      wf.message.value = ''; toast('Terima kasih atas doa dan ucapannya!');
    }).catch(function () { toast('Gagal mengirim. Coba lagi.'); });
  });

  var rf = $('#rsvpForm');
  if (rf) rf.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = formData(rf);
    if (rf.dataset.mode === 'wa') {
      if (!rf.dataset.wa) { toast('Nomor WhatsApp untuk RSVP belum diisi.'); return; }
      var msg = 'Halo, saya ' + d.name + ' ingin konfirmasi kehadiran di pernikahan ' + rf.dataset.couple + '.\n' +
        'Kehadiran: ' + (d.attendance === 'hadir' ? 'Hadir' : 'Berhalangan hadir') + '\nJumlah tamu: ' + d.guests + ' orang' +
        (d.message ? '\nPesan: ' + d.message : '');
      window.open(rf.dataset.wa + '?text=' + encodeURIComponent(msg), '_blank');
      return;
    }
    if (!C.rsvpUrl) { toast('Ini contoh desain. RSVP tersimpan saat undangan sudah tayang.'); return; }
    post(C.rsvpUrl, d).then(function () {
      rf.innerHTML = '<p style="text-align:center;margin:0">Terima kasih, konfirmasi kehadiran Anda sudah kami terima.</p>';
    }).catch(function () { toast('Gagal mengirim. Coba lagi.'); });
  });

  /* ---------- Kelopak bunga (Platinum ke atas) ---------- */
  var cv = $('#petals');
  if (C.anim && cv && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var ctx = cv.getContext('2d'), W, H, ps = [];
    var resize = function () { W = cv.width = innerWidth; H = cv.height = innerHeight; };
    resize(); addEventListener('resize', resize);
    for (var i = 0; i < (document.body.classList.contains('has-orn') ? 9 : 18); i++) ps.push({ x: Math.random() * W, y: Math.random() * H, r: 4 + Math.random() * 6, s: .4 + Math.random() * .8, a: Math.random() * 6.28, w: .01 + Math.random() * .02 });
    ctx.fillStyle = C.petal;
    (function loop() {
      ctx.clearRect(0, 0, W, H);
      ps.forEach(function (p) {
        p.y += p.s; p.a += p.w; p.x += Math.sin(p.a) * .6;
        if (p.y > H + 10) { p.y = -10; p.x = Math.random() * W; }
        ctx.save(); ctx.globalAlpha = .55; ctx.translate(p.x, p.y); ctx.rotate(p.a);
        ctx.beginPath(); ctx.ellipse(0, 0, p.r, p.r * .55, 0, 0, 6.28); ctx.fill(); ctx.restore();
      });
      requestAnimationFrame(loop);
    })();
  }
})();
