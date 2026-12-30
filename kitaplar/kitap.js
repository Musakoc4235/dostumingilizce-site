/* Hikâye kitabı okuyucusu (30 Ara 2026). Metin HTML'de durur; burası sayfa çevirme, seslendirme, soru. */
(function () {
  var K = document.querySelector('.kitap');
  var ses = new Audio(), kelimeSesi = new Audio(), an = 0, saat = 0, dur = 0, otomatik = false, bekle = 0;
  function olay(ad) { try { window.goatcounter && goatcounter.count({path: ad, title: ad, event: true}); } catch (e) {} }
  document.querySelectorAll('.kelimeler button').forEach(function (b) {
    b.onclick = function () {
      sus(); document.querySelectorAll('.kelimeler .caliyor').forEach(function (x) { x.classList.remove('caliyor'); });
      b.classList.add('caliyor'); kelimeSesi.src = b.dataset.ses; kelimeSesi.onended = function () { b.classList.remove('caliyor'); };
      kelimeSesi.play().catch(function () {});
    };
  });
  if (!K) return;
  var V = JSON.parse(document.getElementById('kitap-veri').textContent);
  var S = [].slice.call(K.querySelectorAll('.syf')), N = S.length, q = function (s) { return K.querySelector(s); };
  // Kelimeleri tek tek işaretle
  S.forEach(function (s) { ['en', 'tr'].forEach(function (dil) {
    var p = s.querySelector('.' + dil); if (!p) return;
    var cumle = 0, w = p.textContent.trim().split(/\s+/); p.textContent = '';
    w.forEach(function (k, j) {
      var x = document.createElement('span'); x.textContent = k; x.dataset.c = cumle;
      p.appendChild(x); p.appendChild(document.createTextNode(' '));
      if (/[.!?]["”]?$/.test(k) && !/^[a-zçğıöşü]/.test(w[j + 1] || '')) { if (!/["”]$/.test(k) || !/^(Nutty|Cat|Mouse) (said|says)/.test(w.slice(j + 1, j + 3).join(' '))) cumle++; }
    });
    p.title = 'Dinlemek için cümleye dokun';
    p.onclick = function (e) {
      var x = e.target.closest('span'); if (!x) return oku(null, null, dil);
      var ayni = [].filter.call(p.children, function (y) { return y.dataset.c === x.dataset.c; }), h = [].slice.call(p.children);
      oku(h.indexOf(ayni[0]), h.indexOf(ayni[ayni.length - 1]), dil);
    };
  }); });
  function sus() { clearTimeout(bekle); cancelAnimationFrame(saat); ses.pause(); ses.onended = null; ses.onloadedmetadata = null; if (an) S[an].querySelectorAll('.oku').forEach(function (x) { x.classList.remove('oku'); }); dugme(false); }
  function dugme(c) { q('[data-is=dinle]').textContent = c ? '⏸ Durdur' : '🔊 Dinle'; }
  /* dil 'tr' ise Türkçe çeviriyi okur. Türkçesi açıkken sayfa önce İngilizce, sonra Türkçe okunur. */
  function oku(a, b, dil) {
    dil = dil || 'en'; sus(); kelimeSesi.pause();
    var z = (dil === 'tr' ? V.zamanTr : V.zaman)[an - 1]; if (!z) return;
    var h = S[an].querySelectorAll('.' + dil + ' span'), bas = a ? z[a][0] : 0, son = b != null && b < z.length - 1 ? z[b][1] + .06 : 0, sayfa = an;
    ses.src = V.yol + (dil === 'tr' ? 'tr-' : '') + an + '.mp3'; dugme(true);
    function bitti() {
      sus(); if (a != null) return;
      if (dil === 'en' && K.classList.contains('trli')) { bekle = setTimeout(function () { if (an === sayfa) oku(null, null, 'tr'); }, 350); return; }
      if (otomatik) bekle = setTimeout(function () { if (an === sayfa) git(an + 1); }, 900); }
    ses.onended = bitti;
    function tik() {
      var t = ses.currentTime + .04;
      if (son && t >= son + .04) return bitti();
      for (var i = 0; i < h.length; i++) h[i].classList.toggle('oku', t >= z[i][0] && t < (i + 1 < z.length ? Math.min(z[i + 1][0], z[i][1] + .25) : z[i][1] + .1));
      saat = requestAnimationFrame(tik);
    }
    function cal() { if (bas) ses.currentTime = bas; ses.play().then(tik).catch(function () { dugme(false); }); }
    if (bas) ses.onloadedmetadata = cal; else cal();
  }
  function onden(i) { var g = S[i] && S[i].querySelector('img'); if (g) { g.loading = 'eager'; } if (V.zaman[i - 1]) { var l = new Audio(); l.preload = 'auto'; l.src = V.yol + i + '.mp3'; } }
  function git(i, sessiz) {
    if (i < 0 || i >= N || i === an) return;
    sus(); K.querySelectorAll('.oku').forEach(function (x) { x.classList.remove('oku'); }); var eski = S[an], yeni = S[i], ileri = i > an;
    S.forEach(function (s) { s.classList.remove('acik', 'kalkan', 'ileri', 'geri'); });
    if (ileri && !(eski.classList.contains('kapak'))) { eski.classList.add('kalkan', 'ileri'); setTimeout(function () { eski.classList.remove('kalkan', 'ileri'); }, 560); }
    yeni.classList.add('acik'); if (!ileri) yeni.classList.add('geri');
    an = i; cubuk();
    if (i === N - 1) sorular(); else if (!sessiz && i) oku();
    onden(i + 1);
  }
  function cubuk() {
    K.classList.toggle('kapakta', an === 0); K.classList.toggle('sonda', an === N - 1);
    q('[data-is=geri]').disabled = an === 0; q('[data-is=ileri]').disabled = an === N - 1;
    q('.no').textContent = an && an < N - 1 ? an + ' / ' + (N - 2) : '';
  }
  var isler = {
    basla: function () { if (!K.classList.contains('tam')) isler.tam(q('[data-is=tam]')); git(1); olay('kitap-basladi-' + V.kod); },
    geri: function () { git(an - 1); }, ileri: function () { git(an + 1); },
    dinle: function () { ses.paused ? oku() : sus(); },
    tr: function (b) { var t = K.classList.toggle('trli'); b.setAttribute('aria-pressed', t); if (t) oku(null, null, 'tr'); else sus(); },
    oto: function (b) { otomatik = !otomatik; b.setAttribute('aria-pressed', otomatik); if (otomatik) oku(); else clearTimeout(bekle); },
    tam: function (b) { var t = K.classList.toggle('tam'); b.setAttribute('aria-pressed', t); b.textContent = t ? '✕ Kapat' : '⛶ Büyüt'; document.documentElement.style.overflow = t ? 'hidden' : ''; }
  };
  K.addEventListener('click', function (e) { var b = e.target.closest('[data-is]'); if (b) isler[b.dataset.is](b); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') isler.ileri(); else if (e.key === 'ArrowLeft') isler.geri(); else if (e.key === 'Escape' && K.classList.contains('tam')) isler.tam(q('[data-is=tam]'));
  });
  var x0 = null, y0 = 0, SY = q('.syflar');
  SY.addEventListener('touchstart', function (e) { x0 = e.touches.length === 1 ? e.touches[0].clientX : null; y0 = e.touches[0].clientY; }, {passive: true});
  SY.addEventListener('touchend', function (e) {
    if (x0 === null) return; var d = e.changedTouches[0].clientX - x0, y = e.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(d) > 45 && Math.abs(d) > Math.abs(y) * 1.5) { if (d > 0) git(an - 1); else if (an) git(an + 1); else isler.basla(); }
  }, {passive: true});
  function kar(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function el(t, c, y) { var e = document.createElement(t); if (c) e.className = c; if (y) e.textContent = y; return e; }
  function sorular() {
    var D = S[N - 1].querySelector('.sorular'), no = 0, puan = 0; olay('kitap-bitti-' + V.kod);
    function sor() {
      D.textContent = '';
      if (no >= V.soru.length) return sonuc();
      var s = V.soru[no], ilk = true, sec = el('div', 'sec');
      D.append(el('h2', '', '🎉 The End! Hikâyeyi anladın mı?'), el('div', 'kac', 'Soru ' + (no + 1) + ' / ' + V.soru.length), el('p', 'soru', s.s), sec);
      kar([s.d].concat(s.y)).forEach(function (m) {
        var b = el('button', '', m); b.type = 'button';
        b.onclick = function () {
          if (m === s.d) { if (ilk) puan++; b.className = 'dogru'; sec.querySelectorAll('button').forEach(function (z) { z.disabled = true; }); setTimeout(function () { no++; sor(); }, 900); }
          else { ilk = false; b.className = 'yanlis'; b.disabled = true; }
        };
        sec.appendChild(b);
      });
    }
    function sonuc() {
      var bas = el('button', 'yine acik-renk', '↺ Baştan oku'), yeni = el('a', 'yine', V.sonraki[1] + ' →'); bas.onclick = function () { git(0); }; yeni.href = V.sonraki[0];
      D.append(el('h2', '', puan === V.soru.length ? 'Great job! Hepsi doğru!' : 'Well done!'), el('div', 'yildiz', '⭐'.repeat(Math.max(1, puan))), el('p', 'kac', V.soru.length + ' sorudan ' + puan + ' tanesini ilk denemede bildin.'), el('p', 'soru', 'Sıradaki kitap:'), yeni, bas);
    }
    sor();
  }
  K.classList.add('canli', 'kapakta'); S[0].classList.add('acik'); q('.kapak img').dataset.is = 'basla'; cubuk(); onden(1);
})();
