"""Kitap sayfalarını üretir: py -X utf8 _arac/kitap/uret.py   (sıra: ciz.py, sesler.py, sesler_tr.py, kapak_pdf.py, uret.py)
Şablon (üst menü, alt bilgi, ölçüm kodu) _arac/oyunlari_uret.py'den gelir."""
import html, json, os, sys
BU = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(os.path.dirname(BU)); sys.path.insert(0, BU)
import kitaplar
O = {"__file__": os.path.join(KOK, "_arac", "oyunlari_uret.py")}
exec(compile(open(O["__file__"], encoding="utf-8").read().split('\nyaz(os.path.join(KOK, "oyunlar"')[0], "oyunlari_uret", "exec"), O)
SITE, TARIH, e = O["SITE"], "2026-12-30", html.escape; KT, SV = kitaplar.KITAPLAR, kitaplar.SEVIYE
EK = '<link rel="stylesheet" href="/kitaplar/kitap.css?v=2">\n'
KUTU = "📲 Sincapla İngilizceye uygulamada devam et"
def kirinti(son=None):
    o = [("Ana sayfa", f"{SITE}/"), ("Kitaplar", f"{SITE}/kitaplar/")] + ([son] if son else [])
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": a, "item": b} for i, (a, b) in enumerate(o)]}
def kitap_ld(k): return {"@context": "https://schema.org", "@type": "Book", "name": k["en"], "alternateName": k["tr"], "description": k["ozet"], "url": f"{SITE}/kitaplar/{k['yol']}/", "image": f"{SITE}/kitaplar/{k['yol']}/kapak.webp",
    "inLanguage": "en", "bookFormat": "https://schema.org/EBook", "numberOfPages": len(k["s"]), "genre": "Çocuk kitabı", "typicalAgeRange": SV[k["seviye"]][1].split()[0], "learningResourceType": "Okuma kitabı", "isAccessibleForFree": True, "datePublished": TARIH,
    "author": {"@type": "Organization", "name": "Dostum İngilizce", "url": f"{SITE}/"}, "publisher": {"@type": "Organization", "name": "Dostum İngilizce", "url": f"{SITE}/"}}
def kart(k, h="b"): return f'<a href="/kitaplar/{k["yol"]}/"><img src="/kitaplar/{k["yol"]}/kapak.webp" width="900" height="1200" loading="lazy" alt="{e(k["en"])} ({e(k["tr"])}) kitap kapağı"><b>{e(k["en"])}</b><span>{e(k["tr"])}</span></a>'
def kitap_sayfasi(i, k):
    sv = SV[k["seviye"]]; y = f"/kitaplar/{k['yol']}/"; n = len(k["s"]); sn = KT[(i+1) % len(KT)]
    veri = dict(kod=k["yol"], yol=y, zaman=json.load(open(os.path.join(KOK, "kitaplar", k["yol"], "zaman.json"))), zamanTr=json.load(open(os.path.join(KOK, "kitaplar", k["yol"], "zaman-tr.json"))), soru=k["soru"], sonraki=[f"/kitaplar/{sn['yol']}/", sn["en"]])
    syf = "".join(f'<section class="syf"><img src="{y}{j}.webp" width="1200" height="800" loading="lazy" alt="{e(s["tr"])}"><div class="metin"><p class="en" lang="en">{e(s["en"])}</p><p class="tr">{e(s["tr"])}</p></div></section>\n' for j, s in enumerate(k["s"], 1))
    kel = "".join(f'<li><button type="button" data-ses="{y}k-{j}.mp3"><b lang="en">{e(a)}</b><small>🔊 {e(b)}</small></button></li>' for j, (a, b) in enumerate(k["kel"], 1))
    tam = "".join(f'<p><span lang="en">{e(s["en"])}</span><i>{e(s["tr"])}</i></p>' for s in k["s"])
    dig = "".join(kart(KT[(i+j) % len(KT)]) for j in (1, 2, 3))
    govde = f"""<nav class="iz" aria-label="Neredesiniz"><a href="/">Ana sayfa</a> › <a href="/kitaplar/">Kitaplar</a></nav>
<h1>{e(k["en"])}</h1>
<p class="alt-baslik">{e(k["tr"])} · {sv[0]} ({sv[1]}) · {n} sayfa, sesli ve resimli</p>
<div class="kitap" style="--k1:{k["renk"][0]};--k2:{k["renk"][1]}">
<div class="syflar">
<section class="syf kapak"><img src="{y}kapak.webp" width="900" height="1200" alt="{e(k["en"])} kitap kapağı"><button type="button" class="basla" data-is="basla">▶ Okumaya başla</button></section>
{syf}<section class="syf son"><div class="sorular"><h2>The End!</h2></div></section>
</div>
<div class="kumanda"><button type="button" class="ok" data-is="geri" aria-label="Önceki sayfa">◀</button><div class="orta"><button type="button" data-is="dinle">🔊 Dinle</button><button type="button" data-is="tr" aria-pressed="false">🐿️ Türkçesi</button><button type="button" data-is="oto" aria-pressed="false">Otomatik</button><button type="button" data-is="tam" aria-pressed="false">⛶ Büyüt</button><span class="no"></span></div><button type="button" class="ok" data-is="ileri" aria-label="Sonraki sayfa">▶</button></div>
</div>
<script type="application/json" id="kitap-veri">{json.dumps(veri, ensure_ascii=False).replace("</", "<" + chr(92) + "/")}</script>
<script src="/kitaplar/kitap.js?v=2" defer></script>
<div class="kitap-dugme"><a href="{y}{k["yol"]}.pdf" target="_blank" data-goatcounter-click="kitap-pdf-{k["yol"]}">🖨️ Yazdırılabilir PDF</a><a href="/kitaplar/">📚 Bütün kitaplar</a></div>
<article class="yazi">
<h2>Kitap hakkında</h2>
<p>{e(k["ozet"])}</p>
<p><strong>Bu kitapta çalışılan konu:</strong> {e(k["ogren"])}.</p>
<h2>Kitaptaki kelimeler</h2>
<p>Dinlemek için kelimeye dokunun. Hikâyeden önce bu {len(k["kel"])} kelimeye bakmak okumayı çok kolaylaştırır.</p>
<ul class="kelimeler">{kel}</ul>
<h2>Birlikte okurken</h2>
<p>{e(k["konus"])}</p>
<h2>Hikâyenin tamamı</h2>
<details class="tam-metin"><summary>İngilizce metni ve Türkçesini göster</summary>{tam}</details>
</article>
{O["indir_kutusu"]("kitap_" + k["yol"].replace("-", "_"), KUTU)}
<section class="diger"><h2>Sıradaki kitaplar</h2><div class="raf uc">{dig}</div></section>"""
    bas = f"{k['en']} ({k['tr']}): {sv[0].replace('Okul öncesi', 'Okul Öncesi').replace('sınıf', 'Sınıf')} İngilizce Hikâye"
    ac = f"{k['ozet']} Sesli, resimli, Türkçe çevirili ücretsiz İngilizce hikâye kitabı."
    return O["sayfa"](bas, ac, k["yol"], govde, [kitap_ld(k), kirinti((k["en"], f"{SITE}{y}"))], bolum="kitaplar", resim=f"{y}paylas.jpg", ek=EK)
def liste():
    bol = "".join(f'<h2 class="sev">{a} <small>{b}</small></h2><p class="sev-not">{c}</p><div class="raf">' + "".join(kart(k).replace("</span></a>", f'</span><span>{e(k["ozet"])}</span></a>') for k in KT if k["seviye"] == i) + "</div>" for i, (a, b, c) in enumerate(SV))
    bas = "İngilizce Hikâye Kitapları: Sesli, Resimli ve Ücretsiz"
    ac = "Okul öncesi, 2-4. sınıf ve 5-6. sınıf için ücretsiz İngilizce hikâye kitapları. Sayfayı çevir, sesli dinle, Türkçesine bak, istersen PDF olarak yazdır."
    govde = f"""<nav class="iz" aria-label="Neredesiniz"><a href="/">Ana sayfa</a> › Kitaplar</nav>
<h1>İngilizce Hikâye Kitapları</h1>
<p class="alt-baslik">Aç, dinle, birlikte oku. Hepsi ücretsiz, üyelik yok.</p>
{bol}
<article class="yazi">
<h2>Kitaplar nasıl okunur?</h2>
<p>Kapağa dokununca kitap açılır ve ilk sayfa sesli okunur. Okunan kelime sarı renkle işaretlenir, böylece çocuk sesi ve yazıyı aynı anda takip eder. Anlamadığınız cümleye dokunursanız yalnızca o cümle tekrar okunur. "Türkçesi" düğmesine basınca çeviri açılır ve sincap cümleyi Türkçe okur. Açık kaldığı sürece her sayfa önce İngilizce, sonra Türkçe okunur. "Otomatik" düğmesi sayfaları kendisi çevirir.</p>
<p>Her kitabın sonunda dört kısa soru var. Ekransız okumak isterseniz kitap sayfasındaki "Yazdırılabilir PDF" düğmesiyle kitabın çıktısını alabilirsiniz. PDF'in son sayfasında kelime listesi ve sorular da bulunur.</p>
<h2>Hangi kitaptan başlamalı?</h2>
<ul>
<li><strong>Okuma bilmiyorsa:</strong> <a href="/kitaplar/palamudum-nerede/">Where Is My Acorn?</a> Aynı soru her sayfada tekrar eder, ikinci okumada çocuk da söylemeye başlar.</li>
<li><strong>2, 3 veya 4. sınıftaysa:</strong> <a href="/kitaplar/nuttynin-kar-gunu/">Nutty's Snow Day</a> Kısa cümleler, bildik kelimeler ve sürprizli bir son.</li>
<li><strong>5 veya 6. sınıftaysa:</strong> <a href="/kitaplar/gece-yarisi-hirsizi/">The Midnight Thief</a> Geçmiş zamanla yazılmış küçük bir dedektif hikâyesi.</li>
</ul>
<h2>Aynı kitabı tekrar okuyun</h2>
<p>Çocuklar sevdikleri kitabı defalarca dinlemek ister ve bu dil öğrenmek için çok iyidir. İlk okumada resimlerden konuyu anlar, ikincisinde kelimeleri tanır, üçüncüsünde cümleyi sizinle birlikte söyler. Her gün yeni bir kitap yerine aynı kitabı üç akşam okumayı deneyin.</p>
<h2>Kitaplar kime ait?</h2>
<p>Hikâyeler ve çizimler Dostum İngilizce için hazırlandı. Kahramanımız Nutty, uygulamadaki sincabın ta kendisi. Kitapları evde ve sınıfta ücretsiz okuyabilir, çıktısını alıp kullanabilirsiniz.</p>
</article>
{O["indir_kutusu"]("kitap_liste", KUTU)}"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": bas, "itemListElement": [{"@type": "ListItem", "position": i+1, "url": f"{SITE}/kitaplar/{k['yol']}/", "name": k["en"]} for i, k in enumerate(KT)]}
    return O["sayfa"](bas, ac, "", govde, [ld, kirinti()], bolum="kitaplar", resim="/kitaplar/marti-simidimi-caldi/paylas.jpg", ek=EK)
O["yaz"](os.path.join(KOK, "kitaplar", "index.html"), liste())
for i, k in enumerate(KT): O["yaz"](os.path.join(KOK, "kitaplar", k["yol"], "index.html"), kitap_sayfasi(i, k))
h = os.path.join(KOK, "sitemap.xml"); s = open(h, encoding="utf-8").read()
for y in [""] + [k["yol"] + "/" for k in KT]:
    if f"<loc>{SITE}/kitaplar/{y}</loc>" not in s: s = s.replace("</urlset>", f"  <url><loc>{SITE}/kitaplar/{y}</loc><lastmod>{TARIH}</lastmod></url>\n</urlset>")
O["yaz"](h, s); print("tamam", len(KT), "kitap")
