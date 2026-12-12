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

  /* ---------- Motif pembatas judul (ikut desain) ---------- */
  var DIV = document.body.getAttribute('data-div') || 'diamond';
  if (DIV !== 'diamond' && DIV !== 'line') $$('.divider i').forEach(function (i) { i.classList.add('motif'); });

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

    /* ---------- Ornamen hidup pada elemen (warna ikut tema) ---------- */
    var SV = function (vb, body, cls) { return '<svg class="' + (cls || '') + '" viewBox="' + vb + '" aria-hidden="true" focusable="false">' + body + '</svg>'; };
    var leaf = function (x, y, r, s) { return '<path class="o-leaf" transform="translate(' + x + ' ' + y + ') rotate(' + r + ') scale(' + (s || 1) + ')" d="M0 0C5-6 13-6 18 0C13 6 5 6 0 0Z"/>'; };
    var petals = function (n, ry) { var o = ''; for (var q = 0; q < n; q++) o += '<ellipse class="o-pet" cx="0" cy="' + (-ry) + '" rx="' + (ry * .55).toFixed(1) + '" ry="' + ry + '" transform="rotate(' + (360 / n * q) + ')"/>'; return o; };
    // ranting kecil: tumbuh dari pojok kiri-bawah ke kanan-atas
    var SPRIG = SV('0 0 64 64',
      '<path class="o-stem" d="M3 61C14 50 24 36 46 14"/>' +
      leaf(10, 52, -100, .8) + leaf(13, 49, 10, .8) + leaf(20, 42, -95) + leaf(24, 37, 5) + leaf(31, 30, -90, .9) + leaf(35, 26, 0, .85) +
      '<g transform="translate(48 12)">' + petals(5, 5.5) + '<circle class="o-mid" r="2.4"/></g>' +
      '<g transform="translate(25 52)">' + petals(5, 3.4) + '<circle class="o-mid" r="1.5"/></g>', 'o-sprig');
    var BLOOM = SV('-13 -13 26 26', petals(6, 6.5) + '<circle class="o-mid" r="2.8"/>', 'o-bloom');
    var HEART = SV('0 0 24 24', '<path class="o-fl" d="M12 21s-7.5-4.6-9.6-9.2C.9 8.5 3 5 6.4 5c2.2 0 3.6 1.3 5.6 3.4C14 6.3 15.4 5 17.6 5 21 5 23.1 8.5 21.6 11.8 19.5 16.4 12 21 12 21z"/>', 'o-heart');
    var LEAF = SV('-2 -8 22 16', leaf(0, 0, 0, 1), 'o-drift');
    var add = function (el, cls, html) { var s = document.createElement('span'); s.className = cls; s.setAttribute('aria-hidden', 'true'); s.innerHTML = html; el.appendChild(s); return s; };

    // 1. pembatas judul: belah ketupat diganti bunga yang mekar lalu berputar pelan
    if (DIV === 'diamond') $$('.divider i').forEach(function (i) { i.outerHTML = BLOOM; });

    // 2. ranting di sudut kartu (bergantian sisi), tumbuh saat kartu muncul lalu bergoyang
    $$('.ayat-card, .event, .place, .gift-card, .moment, #rsvpForm, #wishForm').forEach(function (card, n) {
      add(card, 'sprig sprig-a', SPRIG);
      if (n % 2 === 0 || card.classList.contains('ayat-card')) add(card, 'sprig sprig-b', SPRIG);
    });

    // 3. foto mempelai: bingkai dengan cincin titik berputar + dua ranting memeluk
    $$('.person .photo').forEach(function (ph) {
      var fr = document.createElement('div'); fr.className = 'photo-frame';
      ph.parentNode.insertBefore(fr, ph); fr.appendChild(ph);
      add(fr, 'halo', '');
      add(fr, 'sprig sprig-p1', SPRIG); add(fr, 'sprig sprig-p2', SPRIG);
    });

    // 4. kisah: hati berdenyut di atas tiap momen
    $$('.moment').forEach(function (m) { add(m, 'moment-heart', HEART); });

    // 5. ikon kecil yang hidup: amplop (gift), pin (lokasi), surat (RSVP)
    var ICON = {
      gift: SV('0 0 24 24', '<rect class="o-ic" x="3" y="8" width="18" height="13" rx="2"/><path class="o-ic" d="M3 12h18M12 8v13M12 8C10 4 6 4 6 6.5S10 8 12 8zM12 8c2-4 6-4 6-1.5S14 8 12 8z"/>'),
      pin: SV('0 0 24 24', '<path class="o-ic" d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle class="o-ic" cx="12" cy="10" r="2.6"/>'),
      mail: SV('0 0 24 24', '<rect class="o-ic" x="3" y="5" width="18" height="14" rx="2"/><path class="o-ic" d="M3 7l9 6 9-6"/>')
    };
    $$('.gift-card').forEach(function (g) { g.insertBefore(add(g, 'live-ic ic-wiggle', ICON.gift), g.firstChild); });
    $$('.place .eyebrow').forEach(function (e) { e.parentNode.insertBefore(add(e.parentNode, 'live-ic ic-bounce', ICON.pin), e); });
    $$('#rsvpForm').forEach(function (f) { f.insertBefore(add(f, 'live-ic ic-wiggle', ICON.mail), f.firstChild); });

    // 6. untaian bunga menggantung di section pembuka & penutup
    var hangIn = function (sec) {
      if (!sec) return;
      var g = add(sec, 'garland', '');
      [[8, 34], [16, 58], [24, 26], [76, 30], [84, 62], [92, 38]].forEach(function (p, k) {
        var st = add(g, 'strand' + (k % 3 === 2 ? ' strand-x' : ''), BLOOM);
        st.style.left = p[0] + '%'; st.style.height = p[1] + 'px';
        st.style.animationDuration = (3.6 + (k % 3) * .9) + 's'; st.style.animationDelay = (-k * .7) + 's';
      });
    };
    hangIn($('.sec-ayat') || secs[0]); hangIn($('.sec-terimakasih'));

    // 7. daun/kelopak melayang pelan di tiap section
    secs.forEach(function (sec, n) {
      for (var j = 0; j < 2; j++) {
        var d = add(sec, 'drift', LEAF);
        d.style.left = (j ? 62 + Math.random() * 28 : 4 + Math.random() * 28) + '%';
        d.style.top = (10 + Math.random() * 50) + '%';
        d.style.animationDuration = (13 + Math.random() * 8).toFixed(1) + 's';
        d.style.animationDelay = (-Math.random() * 12).toFixed(1) + 's';
        if ((n + j) % 2) d.classList.add('drift-r');
      }
    });

    // 8. penutup: hati beterbangan + ranting mengapit nama
    var th = $('.thanks');
    if (th) {
      add(th, 'sprig sprig-t1', SPRIG); add(th, 'sprig sprig-t2', SPRIG);
      var fl = add(th, 'hearts-up', '');
      for (var h = 0; h < 7; h++) { var hh = add(fl, 'h-up', HEART); hh.style.left = (8 + h * 13) + '%'; hh.style.animationDelay = (h * 1.1).toFixed(1) + 's'; hh.style.setProperty('--hs', (.55 + (h % 3) * .25).toFixed(2)); }
    }

    // 9. ucapan: tiap kartu ucapan masuk bergantian
    $$('.wish').slice(0, 12).forEach(function (w, k) {
      w.classList.add('reveal'); w.style.transitionDelay = (k * .08) + 's';
      if (io) io.observe(w); else w.classList.add('in');
    });

    // jeda animasi di section yang sedang tidak terlihat (hemat baterai HP)
    if ('IntersectionObserver' in window) {
      var vo = new IntersectionObserver(function (es) { es.forEach(function (e) { e.target.classList.toggle('sec-vis', e.isIntersecting); }); }, { rootMargin: '120px 0px' });
      secs.forEach(function (s) { vo.observe(s); });
    } else secs.forEach(function (s) { s.classList.add('sec-vis'); });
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
