/* Dostum İngilizce site oyunları (17 Ara 2026).
 * Kelimeler, çizimler ve sesler uygulamanın kendi oyun havuzundan
 * (teknik_ingilizce/tool/web_oyun_verisi.dart). Sesler: Derya (ElevenLabs, ticari lisanslı).
 * Sayfa: <div id="oyun" data-oyun="gunun|balon|eslestir|harf"></div>
 */
(function () {
  'use strict';
  var KOK = '/oyunlar/';
  var alan = document.getElementById('oyun');
  if (!alan) return;
  var TUR = alan.getAttribute('data-oyun');
  var ADLAR = {gunun: 'Günün Kelimeleri', balon: 'Balon Patlat', eslestir: 'Kelime Eşleştirme', harf: 'Harf Dizme', hizli: 'Hızlı Tur', dy: 'Doğru mu Yanlış mı?', hafiza: 'Hafıza Eşleştirme', avi: 'Kelime Avı', kulak: 'Kulak Avcısı'};
  var sayac = null; // süreli oyunların zamanlayıcısı
  var PLAY = 'https://play.google.com/store/apps/details?id=com.dostum.ingilizce&utm_source=dostumingilizce.com&utm_campaign=oyun_' + TUR;
  var APPLE = 'https://apps.apple.com/tr/app/id6828153724';
  var HAVUZ = [];
  var seviye = Number(oku('seviye') || 1);

  // ---------- yardımcılar ----------
  function el(etiket, sinif, yazi) {
    var e = document.createElement(etiket);
    if (sinif) e.className = sinif;
    if (yazi != null) e.textContent = yazi;
    return e;
  }
  function oku(k) { try { return localStorage.getItem('dostum_' + k); } catch (e) { return null; } }
  function yaz(k, v) { try { localStorage.setItem('dostum_' + k, v); } catch (e) {} }
  function karistir(a, rnd) {
    rnd = rnd || Math.random;
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function tohumlu(s) { // mulberry32
    return function () {
      s |= 0; s = s + 0x6D2B79F5 | 0;
      var t = Math.imul(s ^ s >>> 15, 1 | s);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  function resim(k) {
    var i = el('img');
    i.src = KOK + 'r/' + k.r; i.alt = k.tr; i.draggable = false; i.loading = 'eager';
    return i;
  }
  var calan = null;
  function seslendir(k) {
    try {
      if (calan) calan.pause();
      calan = new Audio(KOK + 's/' + k.s + '.mp3');
      calan.play().catch(function () {});
    } catch (e) {}
  }
  function trBuyuk(s) { return s.charAt(0).toLocaleUpperCase('tr-TR') + s.slice(1); }
  function say(olay) {
    try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({path: 'oyun-' + TUR + '-' + olay, title: ADLAR[TUR] + ' ' + olay, event: true}); } catch (e) {}
    try { if (window.gtag) window.gtag('event', 'oyun_' + olay, {oyun: TUR}); } catch (e) {}
  }
  function havuz(filtre) {
    var h = HAVUZ.filter(function (k) { return k.v <= Math.max(seviye, 1); });
    if (h.length < 40) h = HAVUZ.slice();
    return filtre ? h.filter(filtre) : h;
  }
  function bildir(yazi) {
    var b = alan.querySelector('.bildirim');
    if (!b) { b = el('div', 'bildirim'); alan.appendChild(b); }
    b.textContent = yazi; b.classList.add('goster');
    setTimeout(function () { b.classList.remove('goster'); }, 1600);
  }
  function konfeti() {
    var k = el('div', 'konfeti');
    var renk = ['#fde68a', '#f472b6', '#34d399', '#60a5fa', '#fb923c', '#fff'];
    for (var i = 0; i < 60; i++) {
      var p = el('i');
      p.style.left = Math.random() * 100 + '%';
      p.style.background = renk[i % renk.length];
      p.style.animationDelay = Math.random() * 0.5 + 's';
      p.style.animationDuration = 1.2 + Math.random() + 's';
      k.appendChild(p);
    }
    alan.appendChild(k);
    setTimeout(function () { k.remove(); }, 3000);
  }
  function ustCubuk(sol, sag, oran) {
    var u = el('div', 'ust-cubuk');
    u.appendChild(el('span', 'hap', sol));
    u.appendChild(el('span', 'hap', sag));
    var c = el('div', 'ilerleme'); var i = el('i'); i.style.width = (oran * 100) + '%'; c.appendChild(i);
    var f = document.createDocumentFragment(); f.appendChild(u); f.appendChild(c);
    return f;
  }
  function temizle() { alan.innerHTML = ''; }

  // ---------- giriş ve sonuç ekranları ----------
  function giris(baslik, aciklama, basla, seviyeli) {
    temizle();
    var p = el('div', 'perde');
    p.appendChild(el('div', 'yildizlar', {gunun: '📅', balon: '🎈', eslestir: '🧩', harf: '🔤', hizli: '⏱️', dy: '✅', hafiza: '🃏', avi: '🔍', kulak: '👂'}[TUR]));
    p.appendChild(el('h2', '', baslik));
    p.appendChild(el('p', '', aciklama));
    if (seviyeli) {
      var s = el('div', 'seviye');
      [[1, 'Kolay'], [2, 'Orta']].forEach(function (x) {
        var b = el('button', seviye === x[0] ? 'secili' : '', x[1]);
        b.type = 'button';
        b.onclick = function () { seviye = x[0]; yaz('seviye', seviye); giris(baslik, aciklama, basla, seviyeli); };
        s.appendChild(b);
      });
      p.appendChild(s);
    }
    var d = el('button', 'buyuk-dugme', 'Oyna ▶'); d.type = 'button';
    d.onclick = function () { say('basla'); basla(); };
    p.appendChild(d);
    alan.appendChild(p);
  }

  function sonuc(o) {
    if (sayac) { clearInterval(sayac); sayac = null; }
    temizle();
    var p = el('div', 'perde');
    p.appendChild(el('h2', '', o.baslik));
    p.appendChild(el('div', 'skor', o.skor));
    if (o.yildiz != null) p.appendChild(el('div', 'yildizlar', '⭐'.repeat(o.yildiz) + '☆'.repeat(3 - o.yildiz)));
    if (o.satir) p.appendChild(el('div', 'sonuc-satir', o.satir));
    if (o.not) p.appendChild(el('p', '', o.not));
    var sira = el('div', 'dugme-sira');
    if (o.tekrar) { var t = el('button', 'buyuk-dugme', 'Tekrar oyna'); t.type = 'button'; t.onclick = o.tekrar; sira.appendChild(t); }
    if (o.paylas) { var pd = el('button', 'ince-dugme', 'Sonucu paylaş 📤'); pd.type = 'button'; pd.onclick = function () { paylas(o.paylas); }; sira.appendChild(pd); }
    var dg = el('a', 'ince-dugme', 'Diğer oyunlar'); dg.href = KOK; sira.appendChild(dg);
    p.appendChild(sira);
    var c = el('div', 'uygulama-cagri');
    c.innerHTML = '<b>Devamı uygulamada!</b> Ders, hikâye, şarkı ve daha fazla oyun Dostum İngilizce uygulamasında.' +
      '<div class="magaza-link"><a href="' + PLAY + '" rel="noopener">Google Play</a><a href="' + APPLE + '" rel="noopener">App Store</a></div>';
    p.appendChild(c);
    p.appendChild(el('div', 'reklam-yeri')); // AdSense onayından sonra yalnız burada reklam
    alan.appendChild(p);
    if (o.konfeti) konfeti();
    say('bitti');
  }

  function paylas(yazi) {
    var url = location.origin + location.pathname;
    if (navigator.share) { navigator.share({text: yazi, url: url}).catch(function () {}); return; }
    var tam = yazi + '\n' + url;
    if (navigator.clipboard) navigator.clipboard.writeText(tam).then(function () { bildir('Sonuç kopyalandı ✔'); }, function () { window.open('https://wa.me/?text=' + encodeURIComponent(tam)); });
    else window.open('https://wa.me/?text=' + encodeURIComponent(tam));
  }
  function yildiz(dogru, toplam) { var o = dogru / toplam; return o >= 0.9 ? 3 : o >= 0.6 ? 2 : o > 0 ? 1 : 0; }

  // ---------- 1. Günün Kelimeleri ----------
  function gununTarihi() {
    var s = new Date().toLocaleDateString('en-CA', {timeZone: 'Europe/Istanbul'}); // YYYY-MM-DD
    return s;
  }
  function gunun() {
    var tarih = gununTarihi();
    var kayit = oku('gunun_' + tarih);
    var gun = new Date(tarih + 'T00:00:00Z');
    var etiket = gun.toLocaleDateString('tr-TR', {day: 'numeric', month: 'long', timeZone: 'UTC'});
    if (kayit) return gununSonuc(JSON.parse(kayit), etiket);
    giris('Günün Kelimeleri · ' + etiket, 'Bugünün 10 sorusu herkes için aynı. Kaçını bileceksin?', function () { gununOyna(tarih, etiket); }, false);
  }
  function gununOyna(tarih, etiket) {
    var tohum = Number(tarih.replace(/-/g, ''));
    var rnd = tohumlu(tohum);
    var h = HAVUZ.filter(function (k) { return k.v <= 2; });
    var secim = karistir(h, rnd).slice(0, 10);
    var i = 0, isaret = [];
    function soru() {
      if (i >= secim.length) {
        var dogru = isaret.filter(function (x) { return x; }).length;
        var r = {d: dogru, s: isaret};
        yaz('gunun_' + tarih, JSON.stringify(r));
        seriGuncelle(tarih);
        return gununSonuc(r, etiket, true);
      }
      var k = secim[i];
      var tur = i % 2; // 0: resim → İngilizce, 1: dinle → resim
      var yanlislar = karistir(h.filter(function (x) { return x !== k; }), rnd).slice(0, 3);
      var siklar = karistir([k].concat(yanlislar), rnd);
      temizle();
      alan.appendChild(ustCubuk('Soru ' + (i + 1) + '/10', '✅ ' + isaret.filter(Boolean).length, i / 10));
      var kart = el('div', 'soru-kart');
      if (tur === 0) {
        kart.appendChild(resim(k));
        kart.appendChild(el('div', 'ipucu', 'Bunun İngilizcesi hangisi?'));
      } else {
        kart.appendChild(el('div', 'tr', '🎧'));
        kart.appendChild(el('div', 'ipucu', 'Dinle ve doğru resmi seç'));
        var d = el('button', 'dinle', '🔊 Tekrar dinle'); d.type = 'button'; d.onclick = function () { seslendir(k); };
        kart.appendChild(d);
        setTimeout(function () { seslendir(k); }, 250);
      }
      alan.appendChild(kart);
      var g = el('div', 'siklar');
      var cevaplandi = false;
      siklar.forEach(function (s) {
        var b = el('button', 'sik'); b.type = 'button';
        if (tur === 0) b.textContent = s.en; else b.appendChild(resim(s));
        b.onclick = function () {
          if (cevaplandi) return; cevaplandi = true;
          var ok = s === k;
          isaret.push(ok);
          b.classList.add(ok ? 'dogru' : 'yanlis');
          if (!ok) g.children[siklar.indexOf(k)].classList.add('dogru');
          Array.prototype.forEach.call(g.children, function (c) { c.disabled = true; });
          seslendir(k);
          if (!ok) bildir(k.en + ' = ' + k.tr);
          setTimeout(function () { i++; soru(); }, ok ? 1100 : 1900);
        };
        g.appendChild(b);
      });
      alan.appendChild(g);
    }
    soru();
  }
  function seriGuncelle(tarih) {
    var son = oku('gunun_son'), seri = Number(oku('gunun_seri') || 0);
    var dun = new Date(new Date(tarih + 'T00:00:00Z').getTime() - 864e5).toISOString().slice(0, 10);
    seri = son === dun ? seri + 1 : son === tarih ? seri : 1;
    yaz('gunun_son', tarih); yaz('gunun_seri', seri);
  }
  function gununSonuc(r, etiket, yeni) {
    var seri = Number(oku('gunun_seri') || 1);
    var satir = r.s.map(function (x) { return x ? '✅' : '❌'; }).join('');
    sonuc({
      baslik: 'Günün Kelimeleri · ' + etiket,
      skor: r.d + '/10',
      yildiz: yildiz(r.d, 10),
      satir: satir,
      not: '🔥 Seri: ' + seri + ' gün · Yeni sorular yarın 00:00\'da',
      paylas: 'Dostum İngilizce · Günün Kelimeleri (' + etiket + '): ' + r.d + '/10\n' + satir + '\nSen kaç yaparsın?',
      konfeti: yeni && r.d >= 8
    });
  }

  // ---------- 2. Balon Patlat ----------
  var RENK = ['#ef4444', '#f59e0b', '#22c55e', '#3b82f6', '#a855f7', '#ec4899'];
  function balon() {
    giris('Balon Patlat', 'Resmi gör, İngilizcesinin yazdığı balonu patlat! 10 kelime.', balonOyna, true);
  }
  function balonOyna() {
    var h = havuz(function (k) { return k.en.length <= 12; });
    var secim = karistir(h).slice(0, 10);
    var i = 0, ilkte = 0, dongu = null;
    function tur() {
      if (dongu) cancelAnimationFrame(dongu);
      if (i >= secim.length) {
        return sonuc({baslik: 'Balon Patlat', skor: ilkte + '/10', yildiz: yildiz(ilkte, 10), not: 'İlk denemede bildiğin kelime sayısı', tekrar: balonOyna, konfeti: ilkte >= 8});
      }
      var k = secim[i], hata = false;
      var siklar = karistir([k].concat(karistir(h.filter(function (x) { return x !== k && x.tr !== k.tr; })).slice(0, 3)));
      temizle();
      alan.appendChild(ustCubuk('Kelime ' + (i + 1) + '/10', '🎈 ' + ilkte, i / 10));
      var kart = el('div', 'soru-kart');
      kart.style.flexDirection = 'row'; kart.style.justifyContent = 'center'; kart.style.gap = '16px'; kart.style.padding = '10px';
      var r = resim(k); r.style.width = r.style.height = '84px'; kart.appendChild(r);
      kart.appendChild(el('div', 'tr', trBuyuk(k.tr)));
      alan.appendChild(kart);
      var gok = el('div', 'gok'); alan.appendChild(gok);
      var balonlar = siklar.map(function (s, sutun) {
        var b = el('button', 'balon'); b.type = 'button';
        var govde = el('span', 'govde', s.en); govde.style.background = RENK[(i + sutun) % RENK.length];
        b.appendChild(govde); b.appendChild(el('span', 'ip'));
        b.style.left = (sutun * 25 + 0.5) + '%';
        var o = {b: b, y: 1 + Math.random() * 0.6, hiz: 0.07 + Math.random() * 0.05, bitti: false};
        b.onclick = function () {
          if (o.bitti) return;
          if (s === k) {
            o.bitti = true; b.classList.add('patla'); seslendir(k);
            if (!hata) ilkte++;
            balonlar.forEach(function (x) { x.bitti = true; });
            setTimeout(function () { i++; tur(); }, 750);
          } else {
            hata = true; b.classList.remove('salla'); void b.offsetWidth; b.classList.add('salla');
          }
        };
        gok.appendChild(b);
        return o;
      });
      var once = null;
      function adim(t) {
        if (once == null) once = t;
        var dt = Math.min((t - once) / 1000, 0.05); once = t;
        var yuk = gok.clientHeight;
        balonlar.forEach(function (o) {
          if (o.b.classList.contains('patla')) return;
          o.y -= o.hiz * dt;
          if (o.y < -0.35) o.y = 1.05;
          o.b.style.top = (o.y * yuk) + 'px';
        });
        dongu = requestAnimationFrame(adim);
      }
      dongu = requestAnimationFrame(adim);
    }
    tur();
  }

  // ---------- 3. Kelime Eşleştirme ----------
  function eslestir() {
    giris('Kelime Eşleştirme', 'Bir resme, sonra onun İngilizcesine dokun. 3 tur, her turda 5 çift.', eslestirOyna, true);
  }
  function eslestirOyna() {
    var h = havuz(function (k) { return k.en.length <= 11; });
    var tumu = karistir(h).slice(0, 15);
    var turNo = 0, hata = 0, bas = Date.now();
    function tur() {
      if (turNo >= 3) {
        var sn = Math.round((Date.now() - bas) / 1000);
        return sonuc({baslik: 'Kelime Eşleştirme', skor: '15/15', yildiz: hata <= 1 ? 3 : hata <= 4 ? 2 : 1, not: sn + ' saniye · ' + hata + ' hata', tekrar: eslestirOyna, konfeti: hata <= 2});
      }
      var ciftler = tumu.slice(turNo * 5, turNo * 5 + 5), kalan = 5, secili = null;
      temizle();
      alan.appendChild(ustCubuk('Tur ' + (turNo + 1) + '/3', '❌ ' + hata, turNo / 3));
      var tahta = el('div', 'eslestir');
      var sol = el('div', 'sutun'), sag = el('div', 'sutun');
      function kutu(k, resimli) {
        var b = el('button', 'kutu'); b.type = 'button';
        if (resimli) b.appendChild(resim(k)); else b.textContent = k.en;
        b._k = k; b._sol = resimli;
        b.onclick = function () {
          if (b.classList.contains('tamam')) return;
          if (!secili || secili._sol === b._sol) {
            if (secili) secili.classList.remove('secili');
            secili = b; b.classList.add('secili');
            if (!resimli) seslendir(k);
            return;
          }
          var a = secili; secili = null; a.classList.remove('secili');
          if (a._k === b._k) {
            a.classList.add('tamam'); b.classList.add('tamam'); seslendir(k); kalan--;
            if (kalan === 0) setTimeout(function () { turNo++; tur(); }, 700);
          } else {
            hata++; a.classList.add('yanlis'); b.classList.add('yanlis');
            alan.querySelector('.ust-cubuk .hap:last-child').textContent = '❌ ' + hata;
            setTimeout(function () { a.classList.remove('yanlis'); b.classList.remove('yanlis'); }, 500);
          }
        };
        return b;
      }
      karistir(ciftler).forEach(function (k) { sol.appendChild(kutu(k, true)); });
      karistir(ciftler).forEach(function (k) { sag.appendChild(kutu(k, false)); });
      tahta.appendChild(sol); tahta.appendChild(sag);
      alan.appendChild(tahta);
    }
    tur();
  }

  // ---------- 4. Harf Dizme ----------
  function harf() {
    giris('Harf Dizme', 'Resmi gör, karışık harfleri sırayla diz ve kelimeyi yaz. 6 kelime.', harfOyna, true);
  }
  function harfOyna() {
    var h = havuz(function (k) { return /^[a-z]{3,7}$/.test(k.en); });
    var secim = karistir(h).slice(0, 6);
    var i = 0, toplamHata = 0;
    function kelime() {
      if (i >= secim.length) {
        return sonuc({baslik: 'Harf Dizme', skor: '6/6', yildiz: toplamHata <= 2 ? 3 : toplamHata <= 6 ? 2 : 1, not: toplamHata + ' yanlış harf', tekrar: harfOyna, konfeti: toplamHata <= 3});
      }
      var k = secim[i], harfler = k.en.split(''), sira = 0, ustuste = 0;
      temizle();
      alan.appendChild(ustCubuk('Kelime ' + (i + 1) + '/6', '❌ ' + toplamHata, i / 6));
      var kart = el('div', 'soru-kart');
      kart.appendChild(resim(k));
      kart.appendChild(el('div', 'tr', trBuyuk(k.tr)));
      var d = el('button', 'dinle', '🔊 Dinle'); d.type = 'button'; d.onclick = function () { seslendir(k); };
      kart.appendChild(d);
      alan.appendChild(kart);
      var yuvalar = el('div', 'yuvalar');
      harfler.forEach(function (_, n) { yuvalar.appendChild(el('div', 'yuva' + (n === 0 ? ' sira' : ''))); });
      alan.appendChild(yuvalar);
      var taslar = el('div', 'taslar');
      var karisik = karistir(harfler.map(function (c, n) { return {c: c, n: n}; }));
      if (karisik.map(function (x) { return x.c; }).join('') === k.en && harfler.length > 2) karisik.push(karisik.shift());
      karisik.forEach(function (x) {
        var t = el('button', 'tas', x.c); t.type = 'button';
        t.onclick = function () {
          if (t.classList.contains('kullanildi')) return;
          if (x.c === harfler[sira]) {
            t.classList.add('kullanildi');
            Array.prototype.forEach.call(taslar.children, function (c) { c.classList.remove('parla'); });
            var y = yuvalar.children[sira]; y.textContent = x.c; y.className = 'yuva dolu';
            sira++; ustuste = 0;
            if (sira < harfler.length) yuvalar.children[sira].classList.add('sira');
            else { seslendir(k); setTimeout(function () { i++; kelime(); }, 1100); }
          } else {
            toplamHata++; ustuste++;
            alan.querySelector('.ust-cubuk .hap:last-child').textContent = '❌ ' + toplamHata;
            t.classList.remove('salla'); void t.offsetWidth; t.classList.add('salla');
            if (ustuste >= 2) {
              var ipucu = Array.prototype.filter.call(taslar.children, function (c) { return !c.classList.contains('kullanildi') && c.textContent === harfler[sira]; })[0];
              if (ipucu) ipucu.classList.add('parla');
            }
          }
        };
        taslar.appendChild(t);
      });
      alan.appendChild(taslar);
      setTimeout(function () { seslendir(k); }, 300);
    }
    kelime();
  }

  // ---------- süreli oyunlar için ortak ----------
  function sureBaslat(sn, kutu, bitince) {
    if (sayac) clearInterval(sayac);
    var kalan = sn;
    kutu.textContent = '⏱️ ' + kalan;
    sayac = setInterval(function () {
      kalan--;
      var k = alan.querySelector('.sure');
      if (k) k.textContent = '⏱️ ' + kalan;
      if (kalan <= 0) { clearInterval(sayac); sayac = null; bitince(); }
    }, 1000);
    return function () { return kalan; };
  }
  function sureliCubuk(sol, oran, sn) {
    var f = ustCubuk(sol, '', oran);
    var sag = f.querySelector('.hap:last-child'); sag.classList.add('sure'); sag.textContent = '⏱️ ' + sn;
    return f;
  }
  function rekor(anahtar, puan) {
    var eski = Number(oku('rekor_' + anahtar) || 0);
    if (puan > eski) { yaz('rekor_' + anahtar, puan); return eski > 0 ? '🏆 Yeni rekor! (eski: ' + eski + ')' : '🏆 İlk rekorun: ' + puan; }
    return '🏆 Rekorun: ' + eski;
  }

  // ---------- 5. Hızlı Tur ----------
  function hizli() {
    giris('Hızlı Tur', '60 saniyede kaç kelime bilirsin? Resmi gör, Türkçesini seç. Yanlışın cezası yok.', hizliOyna, true);
  }
  function hizliOyna() {
    var h = havuz();
    var sira = karistir(h), i = 0, dogru = 0, bitti = false, sure = null;
    function bitir() {
      bitti = true;
      sonuc({baslik: 'Hızlı Tur', skor: String(dogru), not: '60 saniyede bildiğin kelime · ' + rekor('hizli', dogru), tekrar: hizliOyna, konfeti: dogru >= 12,
        paylas: 'Dostum İngilizce Hızlı Tur: 60 saniyede ' + dogru + ' kelime bildim! ⏱️ Sen kaç yaparsın?'});
    }
    function soru() {
      if (bitti) return;
      var k = sira[i % sira.length];
      var yanlislar = karistir(h.filter(function (x) { return x !== k && x.tr !== k.tr; })).slice(0, 3);
      var siklar = karistir([k].concat(yanlislar));
      temizle();
      alan.appendChild(sureliCubuk('✅ ' + dogru, sure ? (60 - sure()) / 60 : 0, sure ? sure() : 60));
      var kart = el('div', 'soru-kart'); kart.appendChild(resim(k));
      kart.appendChild(el('div', 'tr', k.en)); kart.appendChild(el('div', 'ipucu', 'Türkçesi hangisi?'));
      alan.appendChild(kart);
      var g = el('div', 'siklar'), cevap = false;
      siklar.forEach(function (s) {
        var b = el('button', 'sik', s.tr); b.type = 'button'; b.style.fontSize = '18px';
        b.onclick = function () {
          if (cevap || bitti) return; cevap = true;
          var ok = s === k; if (ok) dogru++;
          b.classList.add(ok ? 'dogru' : 'yanlis');
          if (!ok) g.children[siklar.indexOf(k)].classList.add('dogru');
          seslendir(k);
          setTimeout(function () { i++; soru(); }, ok ? 500 : 1100);
        };
        g.appendChild(b);
      });
      alan.appendChild(g);
    }
    soru();
    sure = sureBaslat(60, alan.querySelector('.sure'), bitir);
  }

  // ---------- 6. Doğru mu Yanlış mı? ----------
  function dy() {
    giris('Doğru mu Yanlış mı?', 'Kelime resmi anlatıyor mu? Hızlı karar ver! 60 saniye.', dyOyna, true);
  }
  function dyOyna() {
    var h = havuz(), sira = karistir(h), i = 0, dogru = 0, yanlis = 0, bitti = false, sure = null;
    function bitir() {
      bitti = true;
      sonuc({baslik: 'Doğru mu Yanlış mı?', skor: String(dogru), not: dogru + ' doğru, ' + yanlis + ' yanlış · ' + rekor('dy', dogru), tekrar: dyOyna, konfeti: dogru >= 15,
        paylas: 'Dostum İngilizce Doğru mu Yanlış mı: 60 saniyede ' + dogru + ' doğru! Sen kaç yaparsın?'});
    }
    function soru() {
      if (bitti) return;
      var k = sira[i % sira.length];
      var eslesiyor = Math.random() < 0.5;
      var gosterilen = eslesiyor ? k : karistir(h.filter(function (x) { return x !== k && x.tr !== k.tr; }))[0];
      temizle();
      alan.appendChild(sureliCubuk('✅ ' + dogru, sure ? (60 - sure()) / 60 : 0, sure ? sure() : 60));
      var kart = el('div', 'soru-kart'); kart.appendChild(resim(k));
      var yazi = el('div', 'tr', gosterilen.en); yazi.style.fontSize = '32px'; kart.appendChild(yazi);
      kart.appendChild(el('div', 'ipucu', 'Bu resim "' + gosterilen.en + '" mi?'));
      alan.appendChild(kart);
      seslendir(gosterilen);
      var g = el('div', 'siklar'), cevap = false;
      [[true, '✔ Doğru', '#22c55e'], [false, '✘ Yanlış', '#ef4444']].forEach(function (x) {
        var b = el('button', 'sik', x[1]); b.type = 'button'; b.style.background = x[2]; b.style.color = '#fff'; b.style.minHeight = '84px'; b.style.fontSize = '24px';
        b.onclick = function () {
          if (cevap || bitti) return; cevap = true;
          var ok = x[0] === eslesiyor;
          if (ok) dogru++; else { yanlis++; bildir(k.en + ' = ' + k.tr); }
          b.style.outline = '5px solid ' + (ok ? '#fde68a' : '#1f1633');
          setTimeout(function () { i++; soru(); }, ok ? 350 : 1300);
        };
        g.appendChild(b);
      });
      alan.appendChild(g);
    }
    soru();
    sure = sureBaslat(60, alan.querySelector('.sure'), bitir);
  }

  // ---------- 7. Hafıza Eşleştirme ----------
  function hafiza() {
    giris('Hafıza Eşleştirme', 'Kartlar kapalı! Resmi ve İngilizcesini bul. 6 çift.', hafizaOyna, true);
  }
  function hafizaOyna() {
    var kelimeler = karistir(havuz(function (k) { return k.en.length <= 10; })).slice(0, 6);
    var kartlar = karistir(kelimeler.map(function (k) { return {k: k, resim: true}; }).concat(kelimeler.map(function (k) { return {k: k, resim: false}; })));
    var acik = [], bulunan = 0, hamle = 0, kilit = false, bas = Date.now();
    temizle();
    alan.appendChild(ustCubuk('Çift 0/6', 'Hamle 0', 0));
    var tahta = el('div', 'hafiza-tahta');
    kartlar.forEach(function (c) {
      var b = el('button', 'hkart'); b.type = 'button';
      var on = el('span', 'on'); if (c.resim) on.appendChild(resim(c.k)); else on.textContent = c.k.en;
      b.appendChild(el('span', 'arka', '?')); b.appendChild(on);
      b.onclick = function () {
        if (kilit || b.classList.contains('acik')) return;
        b.classList.add('acik'); if (!c.resim) seslendir(c.k);
        acik.push({b: b, c: c});
        if (acik.length < 2) return;
        hamle++;
        var a = acik[0], d = acik[1]; acik = [];
        if (a.c.k === d.c.k) {
          bulunan++; a.b.classList.add('tamam'); d.b.classList.add('tamam'); seslendir(a.c.k);
          if (bulunan === 6) {
            var sn = Math.round((Date.now() - bas) / 1000);
            setTimeout(function () { sonuc({baslik: 'Hafıza Eşleştirme', skor: hamle + ' hamle', yildiz: hamle <= 9 ? 3 : hamle <= 14 ? 2 : 1, not: sn + ' saniye · En az 6 hamlede biter', tekrar: hafizaOyna, konfeti: hamle <= 10}); }, 800);
          }
        } else {
          kilit = true;
          setTimeout(function () { a.b.classList.remove('acik'); d.b.classList.remove('acik'); kilit = false; }, 900);
        }
        var u = alan.querySelectorAll('.ust-cubuk .hap');
        u[0].textContent = 'Çift ' + bulunan + '/6'; u[1].textContent = 'Hamle ' + hamle;
        alan.querySelector('.ilerleme i').style.width = (bulunan / 6 * 100) + '%';
      };
      tahta.appendChild(b);
    });
    alan.appendChild(tahta);
  }

  // ---------- 8. Kelime Avı ----------
  function avi() {
    giris('Kelime Avı', 'Harf karesinde gizli 5 İngilizce kelimeyi bul. Kelimenin ilk harfine, sonra son harfine dokun.', aviOyna, true);
  }
  function aviOyna() {
    var N = 9, YON = [[0, 1], [1, 0], [1, 1]];
    var aday = karistir(havuz(function (k) { return /^[a-z]{3,8}$/.test(k.en); }));
    var izgara, yerler, secilen;
    for (var deneme = 0; deneme < 50; deneme++) {
      izgara = []; for (var r = 0; r < N; r++) izgara.push(new Array(N).fill(''));
      yerler = []; secilen = [];
      for (var a = 0; a < aday.length && secilen.length < 5; a++) {
        var w = aday[a].en, kondu = false;
        if (secilen.some(function (x) { return x.en === w; })) continue;
        for (var t = 0; t < 60 && !kondu; t++) {
          var y = YON[Math.floor(Math.random() * YON.length)];
          var r0 = Math.floor(Math.random() * (N - y[0] * (w.length - 1)));
          var c0 = Math.floor(Math.random() * (N - y[1] * (w.length - 1)));
          var olur = true;
          for (var n = 0; n < w.length; n++) { var hcr = izgara[r0 + y[0] * n][c0 + y[1] * n]; if (hcr && hcr !== w[n]) { olur = false; break; } }
          if (!olur) continue;
          for (n = 0; n < w.length; n++) izgara[r0 + y[0] * n][c0 + y[1] * n] = w[n];
          yerler.push({k: aday[a], r: r0, c: c0, y: y}); secilen.push(aday[a]); kondu = true;
        }
      }
      if (secilen.length === 5) break;
      aday = karistir(aday);
    }
    var harfler = 'abcdefghijklmnoprstuwy';
    for (r = 0; r < N; r++) for (var c = 0; c < N; c++) if (!izgara[r][c]) izgara[r][c] = harfler[Math.floor(Math.random() * harfler.length)];
    var bulunan = 0, ilk = null, bas = Date.now(), hata = 0;
    temizle();
    var TOPLAM = yerler.length;
    alan.appendChild(ustCubuk('Bulunan 0/' + TOPLAM, '🔍', 0));
    var kare = el('div', 'av-kare'); kare.lang = 'en'; kare.style.gridTemplateColumns = 'repeat(' + N + ',1fr)';
    var hucre = [];
    for (r = 0; r < N; r++) { hucre.push([]); for (c = 0; c < N; c++) {
      var b = el('button', 'av-harf', izgara[r][c]); b.type = 'button';
      (function (r, c, b) { b.onclick = function () { dokun(r, c, b); }; })(r, c, b);
      hucre[r].push(b); kare.appendChild(b);
    } }
    alan.appendChild(kare);
    var liste = el('div', 'av-liste');
    yerler.forEach(function (yr) { var e = el('span', 'av-kelime', trBuyuk(yr.k.tr)); yr.etiket = e; liste.appendChild(e); });
    alan.appendChild(liste);
    function dokun(r, c, b) {
      if (!ilk) { ilk = {r: r, c: c, b: b}; b.classList.add('secili'); return; }
      ilk.b.classList.remove('secili');
      var bas2 = ilk; ilk = null;
      var eslesen = yerler.filter(function (yr) {
        if (yr.bulundu) return false;
        var sr = yr.r + yr.y[0] * (yr.k.en.length - 1), sc = yr.c + yr.y[1] * (yr.k.en.length - 1);
        return (bas2.r === yr.r && bas2.c === yr.c && r === sr && c === sc) || (r === yr.r && c === yr.c && bas2.r === sr && bas2.c === sc);
      })[0];
      if (!eslesen) {
        if (bas2.r === r && bas2.c === c) return;
        hata++;
        b.classList.add('yanlis'); bas2.b.classList.add('yanlis');
        setTimeout(function () { b.classList.remove('yanlis'); bas2.b.classList.remove('yanlis'); }, 450);
        return;
      }
      eslesen.bulundu = true; bulunan++;
      for (var n = 0; n < eslesen.k.en.length; n++) hucre[eslesen.r + eslesen.y[0] * n][eslesen.c + eslesen.y[1] * n].classList.add('bulundu');
      eslesen.etiket.classList.add('bulundu'); eslesen.etiket.textContent = trBuyuk(eslesen.k.tr) + ' = ' + eslesen.k.en;
      seslendir(eslesen.k);
      alan.querySelector('.ust-cubuk .hap').textContent = 'Bulunan ' + bulunan + '/' + TOPLAM;
      alan.querySelector('.ilerleme i').style.width = (bulunan / TOPLAM * 100) + '%';
      if (bulunan === TOPLAM) {
        var sn = Math.round((Date.now() - bas) / 1000);
        setTimeout(function () { sonuc({baslik: 'Kelime Avı', skor: TOPLAM + '/' + TOPLAM, yildiz: sn <= 90 ? 3 : sn <= 180 ? 2 : 1, not: sn + ' saniyede buldun', tekrar: aviOyna, konfeti: true}); }, 900);
      }
    }
  }

  // ---------- 9. Kulak Avcısı ----------
  function kulak() {
    giris('Kulak Avcısı', 'Kelimeyi dinle, doğru resme dokun. Yazı yok, sadece kulağın! 60 saniye.', kulakOyna, true);
  }
  function kulakOyna() {
    var h = havuz(), sira = karistir(h), i = 0, dogru = 0, bitti = false, sure = null;
    function bitir() {
      bitti = true;
      sonuc({baslik: 'Kulak Avcısı', skor: String(dogru), not: '60 saniyede duyup bildiğin kelime · ' + rekor('kulak', dogru), tekrar: kulakOyna, konfeti: dogru >= 10,
        paylas: 'Dostum İngilizce Kulak Avcısı: 60 saniyede ' + dogru + ' kelimeyi duyarak bildim! 👂 Sen kaç yaparsın?'});
    }
    function soru() {
      if (bitti) return;
      var k = sira[i % sira.length], hata = false;
      var siklar = karistir([k].concat(karistir(h.filter(function (x) { return x !== k && x.tr !== k.tr; })).slice(0, 5)));
      temizle();
      alan.appendChild(sureliCubuk('✅ ' + dogru, sure ? (60 - sure()) / 60 : 0, sure ? sure() : 60));
      var kart = el('div', 'soru-kart'); kart.style.padding = '12px';
      var ipucu = el('div', 'ipucu', 'Dinle ve doğru resme dokun');
      var d = el('button', 'dinle', '🔊 Tekrar dinle'); d.type = 'button'; d.onclick = function () { seslendir(k); };
      kart.appendChild(d); kart.appendChild(ipucu);
      alan.appendChild(kart);
      var g = el('div', 'siklar uclu'), cevap = false;
      siklar.forEach(function (s) {
        var b = el('button', 'sik'); b.type = 'button'; b.appendChild(resim(s));
        b.onclick = function () {
          if (cevap || bitti) return;
          if (s === k) {
            cevap = true; if (!hata) dogru++;
            b.classList.add('dogru'); seslendir(k);
            setTimeout(function () { i++; soru(); }, 650);
          } else {
            hata = true; b.classList.add('yanlis'); b.disabled = true;
            ipucu.textContent = 'İpucu: ' + k.en;
          }
        };
        g.appendChild(b);
      });
      alan.appendChild(g);
      setTimeout(function () { if (!bitti) seslendir(k); }, 200);
    }
    soru();
    sure = sureBaslat(60, alan.querySelector('.sure'), bitir);
  }

  // ---------- başlat ----------
  alan.appendChild(el('div', 'perde', 'Yükleniyor…'));
  fetch(KOK + 'kelimeler.json').then(function (r) { return r.json(); }).then(function (v) {
    HAVUZ = v;
    ({gunun: gunun, balon: balon, eslestir: eslestir, harf: harf, hizli: hizli, dy: dy, hafiza: hafiza, avi: avi, kulak: kulak})[TUR]();
  }).catch(function () {
    temizle(); alan.appendChild(el('div', 'perde', 'Oyun yüklenemedi. Sayfayı yenileyin.'));
  });
})();
