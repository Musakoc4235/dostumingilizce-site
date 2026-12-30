# Site oyun sayfalarını üretir (17 Ara 2026).
#   py -X utf8 _arac/oyunlari_uret.py
# Veri: teknik_ingilizce/tool/web_oyun_verisi.dart -> oyunlar/kelimeler.json, r/, s/
# Oyun mantığı: oyunlar/oyun.js, görünüm: oyunlar/oyun.css
import json, os, re, html

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.dostumingilizce.com"
TARIH = "2026-12-17"
PLAY = "https://play.google.com/store/apps/details?id=com.dostum.ingilizce&amp;utm_source=dostumingilizce.com&amp;utm_campaign=oyunlar"
APPLE = "https://apps.apple.com/tr/app/id6828153724"

KELIME_SAYISI = len(json.load(open(os.path.join(KOK, "oyunlar", "kelimeler.json"), encoding="utf-8")))

OYUNLAR = [
    {
        "kod": "gunun", "yol": "gunun-kelimeleri", "simge": "📅",
        "ad": "Günün Kelimeleri",
        "baslik": "Günün İngilizce Kelimeleri: Her Gün 10 Soruluk Meydan Okuma",
        "aciklama": "Her gün yeni 10 İngilizce kelime sorusu. Resme bak, sesi dinle, doğru kelimeyi seç. Ücretsiz, üyelik yok, sonucunu arkadaşlarınla paylaş.",
        "kisa": "Her gün herkese aynı 10 soru. Kaç tane bileceksin?",
        "metin": f"""
<h2>Günün Kelimeleri nasıl oynanır?</h2>
<p>Her gün herkes aynı 10 soruyla karşılaşır. Sorular iki türlüdür: kimi zaman bir resim görür ve İngilizcesini dört şıktan seçersiniz, kimi zaman kelimeyi <strong>sesli dinler</strong> ve doğru resme dokunursunuz. Yanlış cevapta doğru kelime hemen gösterilir ve seslendirilir, yani her soru bir şey öğretir.</p>
<p>Oyunu bitirince sonucunuz <strong>✅❌ dizisi</strong> olarak çıkar. "Sonucu paylaş" düğmesiyle WhatsApp'ta ailenize ya da arkadaşlarınıza gönderip kim daha çok bilecek diye yarışabilirsiniz. Sorular Türkiye saatiyle gece 00:00'da yenilenir.</p>
<h2>Seri tutun, her gün 2 dakika</h2>
<p>Dil öğrenmede en çok işe yarayan şey uzun çalışmak değil, <strong>her gün biraz</strong> tekrar etmektir. Günün Kelimeleri bu yüzden kısa tutuldu: 10 soru, yaklaşık iki dakika. Üst üste oynadığınız her gün serinize eklenir 🔥.</p>
<h2>Hangi kelimeler soruluyor?</h2>
<p>Sorular Dostum İngilizce uygulamasındaki {KELIME_SAYISI} resimli kelimeden seçilir: hayvanlar, meyveler ve sebzeler, günlük eşyalar, meslekler, hava durumu, kıyafetler, ulaşım ve daha fazlası. Her kelime anadili İngilizce telaffuzuna uygun, net bir sesle okunur.</p>
""",
    },
    {
        "kod": "balon", "yol": "balon-patlat", "simge": "🎈",
        "ad": "Balon Patlat",
        "baslik": "Balon Patlat: İngilizce Kelime Oyunu (Ücretsiz, Sesli)",
        "aciklama": "Resmi gör, İngilizcesinin yazdığı balonu yakala ve patlat! Çocuklar ve yeni başlayanlar için ücretsiz, sesli İngilizce kelime oyunu.",
        "kisa": "Resmi gör, doğru İngilizce kelimenin balonunu yakala.",
        "metin": """
<h2>Balon Patlat nasıl oynanır?</h2>
<p>Üstte bir resim ve Türkçe adı görünür. Aşağıdan dört balon yükselir, her birinde bir İngilizce kelime yazar. Resmin İngilizcesini bulun ve o balona dokunun: balon patlar ve kelime sesli okunur. Yanlış balona dokunursanız ceza yok, balon sadece sallanır ve doğruyu aramaya devam edersiniz.</p>
<p>Her oyun 10 kelimedir. Sonunda <strong>ilk denemede</strong> kaç kelimeyi bildiğiniz gösterilir.</p>
<h2>Neden hareketli bir oyun?</h2>
<p>Sabit bir şıkkı seçmekle hareket eden bir hedefi yakalamak farklı şeyler. Çocuk kelimeyi gözüyle <strong>aramak</strong> zorunda kaldığı için okuma hızlanır ve kelime daha uzun süre akılda kalır. Okumaya yeni başlayanlar için de iyi bir alıştırmadır.</p>
<h2>Kolay ve Orta seviye</h2>
<p><strong>Kolay</strong> seviyede ilk kelimeler sorulur: hayvanlar, meyveler, oyuncaklar. <strong>Orta</strong> seviyede ev, okul, şehir ve meslek kelimeleri de eklenir.</p>
""",
    },
    {
        "kod": "eslestir", "yol": "kelime-eslestirme", "simge": "🧩",
        "ad": "Kelime Eşleştirme",
        "baslik": "İngilizce Kelime Eşleştirme Oyunu: Resim ve Kelimeyi Eşleştir",
        "aciklama": "Resimleri İngilizce kelimeleriyle eşleştir, her doğru eşleşmede kelimeyi sesli dinle. Ücretsiz online İngilizce eşleştirme oyunu.",
        "kisa": "Resmi ve İngilizcesini eşleştir. 3 tur, 15 kelime.",
        "metin": """
<h2>Kelime Eşleştirme nasıl oynanır?</h2>
<p>Solda resimler, sağda İngilizce kelimeler karışık sırada durur. Önce bir resme, sonra onun İngilizcesine dokunun (ya da tersi). Doğru eşleşen çift yeşile döner ve kelime sesli okunur. Yanlış eşleşme bir an kırmızı yanar, sonra tekrar deneyebilirsiniz.</p>
<p>Oyun 3 turdan oluşur, her turda 5 çift vardır. Sonunda kaç saniyede bitirdiğiniz ve kaç hata yaptığınız gösterilir. Kendi rekorunuzu kırmayı deneyin!</p>
<h2>İpucu: kelimeye dokununca sesi duyulur</h2>
<p>Bir kelimeyi okuyamıyorsanız ona dokunun: kelime seslendirilir. Böylece okuma bilmeyen küçükler de sesi dinleyip doğru resmi bulabilir.</p>
""",
    },
    {
        "kod": "harf", "yol": "harf-dizme", "simge": "🔤",
        "ad": "Harf Dizme",
        "baslik": "Harf Dizme: İngilizce Kelime Yazma Oyunu",
        "aciklama": "Resmi gör, karışık harfleri sırayla dizip İngilizce kelimeyi yaz. Kelimelerin yazılışını öğreten ücretsiz İngilizce harf oyunu.",
        "kisa": "Karışık harfleri sırayla diz, İngilizce kelimeyi yaz.",
        "metin": """
<h2>Harf Dizme nasıl oynanır?</h2>
<p>Bir resim ve kelimenin Türkçesi görünür, kelime bir kez de sesli okunur. Altta kelimenin harfleri karışık durur. Harflere doğru sırayla dokunarak kelimeyi yazın. Yanlış harf yerine oturmaz, yalnızca sallanır. Üst üste iki yanlıştan sonra sıradaki doğru harf parlar.</p>
<p>Her oyunda 3 ile 7 harf arasında 6 kısa kelime vardır.</p>
<h2>Tanımaktan yazmaya</h2>
<p>Çoğu kelime oyunu tanımayı çalıştırır: doğru resmi ya da şıkkı seçersiniz. Harf Dizme ise <strong>yazmayı</strong> çalıştırır. İngilizcede kelimeler yazıldığı gibi okunmadığı için (<em>knife</em>, <em>lamb</em>) harf sırasını görmek ve dizmek, yazılışın akılda kalmasına çok yardımcı olur.</p>
""",
    },
]

# Bu 5 oyun uygulamada Premium (games_screen.dart). Satın alanlara haksızlık olmasın diye
# sitede OYNANMAZ; eski linkler "uygulamada" sayfasına düşer (noindex, site haritasında yok).
PREMIUM = [
    {
        "kod": "hizli", "yol": "hizli-tur", "simge": "⏱️",
        "ad": "Hızlı Tur",
        "baslik": "Hızlı Tur: 60 Saniyede Kaç İngilizce Kelime Bilirsin?",
        "aciklama": "60 saniyelik İngilizce kelime yarışı. Resmi ve kelimeyi gör, Türkçesini seç. Rekorunu kır, sonucunu paylaş. Ücretsiz ve sesli.",
        "kisa": "60 saniyede kaç kelime bilirsin? Rekorunu kır.",
        "metin": """
<h2>Hızlı Tur nasıl oynanır?</h2>
<p>Ekrana bir resim ve İngilizce kelimesi gelir, altında dört Türkçe şık vardır. Doğru şıkka dokunun, kelime sesli okunur ve hemen sıradaki gelir. Süre 60 saniye. Amaç, süre bitene kadar olabildiğince çok kelime bilmek.</p>
<p><strong>Yanlışın cezası yok:</strong> süre kesilmez, puan düşmez. Yanlışta doğru cevap gösterilir ve oyun devam eder. En iyi puanınız tarayıcıda saklanır, bir sonraki oyunda rekorunuzu kırmaya çalışırsınız.</p>
<h2>Neden süreli?</h2>
<p>Bir kelimeyi "bilmek" ile onu hemen hatırlamak farklı şeylerdir. Konuşurken düşünmeye vakit yoktur. Hızlı Tur, öğrenilmiş kelimelerin akla hızlı gelmesini çalıştırır.</p>
""",
    },
    {
        "kod": "dy", "yol": "dogru-mu-yanlis-mi", "simge": "✅",
        "ad": "Doğru mu Yanlış mı?",
        "baslik": "Doğru mu Yanlış mı? İngilizce Kelime Oyunu (60 Saniye)",
        "aciklama": "Resim ve İngilizce kelime uyuyor mu? 60 saniyede hızlı karar ver. Kelimeler sesli okunur, okuma bilmeyenler de oynar. Ücretsiz.",
        "kisa": "Kelime resmi anlatıyor mu? Hızlı karar ver.",
        "metin": """
<h2>Doğru mu Yanlış mı nasıl oynanır?</h2>
<p>Bir resim ve bir İngilizce kelime görünür, kelime aynı anda sesli okunur. Kelime resmi anlatıyorsa yeşil <strong>Doğru</strong>, anlatmıyorsa kırmızı <strong>Yanlış</strong> düğmesine basın. 60 saniyede kaç doğru yapabileceğinizi görün.</p>
<h2>Gerçekten bilgiyi ölçer</h2>
<p>Şıklı sorularda bilmeseniz de eleyerek doğruyu bulabilirsiniz. Burada eleyecek bir şey yok: kelimeyi biliyorsanız bir saniyede cevaplarsınız. Bu yüzden hangi kelimeleri gerçekten öğrendiğinizi en iyi gösteren oyun budur. Yanlış cevapta doğru eşleşme ekranda gösterilir.</p>
""",
    },
    {
        "kod": "hafiza", "yol": "hafiza-eslestirme", "simge": "🃏",
        "ad": "Hafıza Eşleştirme",
        "baslik": "İngilizce Hafıza Oyunu: Kartları Aç, Resmi ve Kelimeyi Eşleştir",
        "aciklama": "Kapalı kartları aç, resmi ve İngilizcesini eşleştir. Hem hafızayı hem İngilizce kelimeleri çalıştıran ücretsiz, sesli hafıza oyunu.",
        "kisa": "Kapalı kartlarda resmi ve İngilizcesini bul.",
        "metin": """
<h2>Hafıza Eşleştirme nasıl oynanır?</h2>
<p>12 kapalı kart var: 6 resim ve bu resimlerin İngilizceleri. İki kart açın. Resim ile kelimesi eşleşirse kartlar açık kalır ve kelime sesli okunur. Eşleşmezse kartlar tekrar kapanır, yerlerini aklınızda tutup tekrar deneyin. Bütün çiftleri en az hamlede bulmaya çalışın.</p>
<h2>Hatırlamak kelimeyi kalıcı yapar</h2>
<p>Derste kelime hep gözünüzün önündedir. Bu oyunda ise kartın nerede olduğunu ve üstünde ne yazdığını hatırlamanız gerekir. Kelimeyi zihinde tutmaya çalışmak, onu kalıcı hale getirmenin en etkili yollarından biridir. Aile içinde sırayla oynamak için de çok uygundur.</p>
""",
    },
    {
        "kod": "avi", "yol": "kelime-avi", "simge": "🔍",
        "ad": "Kelime Avı",
        "baslik": "İngilizce Kelime Avı (Bulmaca): Harf Karesinde Gizli Kelimeleri Bul",
        "aciklama": "Harf karesinde gizlenmiş İngilizce kelimeleri bul. Altta Türkçeleri yazıyor, sen İngilizcesini ara. Ücretsiz online İngilizce kelime bulmacası.",
        "kisa": "Harf karesinde gizli İngilizce kelimeleri bul.",
        "metin": """
<h2>Kelime Avı nasıl oynanır?</h2>
<p>9x9 harf karesinde 5 İngilizce kelime gizli. Kelimeler soldan sağa, yukarıdan aşağıya ya da çapraz yerleştirilmiştir. Altta kelimelerin <strong>Türkçesi</strong> yazar, siz İngilizcesini karede ararsınız. Bulduğunuz kelimenin ilk harfine, sonra son harfine dokunun. Kelime yeşile döner ve sesli okunur.</p>
<h2>Süre yok, sakin bir bulmaca</h2>
<p>Kelime Avı bilerek süresiz. Acele etmeden harflere bakmak, İngilizce kelimelerin yazılışını tanımayı çalıştırır. Okumaya başlamış çocuklar ve gençler için idealdir. Her oyunda yeni bir kare ve yeni kelimeler gelir.</p>
""",
    },
    {
        "kod": "kulak", "yol": "kulak-avcisi", "simge": "👂",
        "ad": "Kulak Avcısı",
        "baslik": "Kulak Avcısı: İngilizce Dinleme Oyunu (Duy ve Doğru Resmi Bul)",
        "aciklama": "İngilizce kelimeyi dinle, altı resimden doğrusunu bul. Ekranda yazı yok, sadece kulak çalışır. Ücretsiz İngilizce dinleme ve kelime oyunu.",
        "kisa": "Kelimeyi dinle, doğru resme dokun. Yazı yok.",
        "metin": """
<h2>Kulak Avcısı nasıl oynanır?</h2>
<p>Bir İngilizce kelime sesli okunur, ekranda altı resim vardır. Duyduğunuz kelimenin resmine dokunun. Kelime ekranda <strong>yazmaz</strong>, yalnızca dinleyerek bulursunuz. Tekrar duymak için "Tekrar dinle" düğmesine basın. Süre 60 saniye.</p>
<p>Yanlış resme dokunursanız ceza yok. Kelimenin yazılışı ipucu olarak belirir, doğru resmi bulunca sıradakine geçilir. Puan yalnızca ilk denemede bildiğiniz kelimeler için verilir.</p>
<h2>Dinleme, en çok ihmal edilen beceri</h2>
<p>İngilizce öğrenenlerin çoğu kelimeyi görünce tanır ama duyunca tanıyamaz. Kulak Avcısı tam bunu çalıştırır. Okuma gerektirmediği için okula başlamamış küçükler için de en uygun oyunlardan biridir.</p>
""",
    },
]

GTAG = """<script>
  /* Çerez izni: Google araçları ziyaretçi "Kabul et" diyene kadar çerez kullanmaz (cerez.js). */
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent', 'default', {ad_storage: 'denied', analytics_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', wait_for_update: 500});
  try { if (localStorage.getItem('dostum_cerez') === 'evet') gtag('consent', 'update', {ad_storage: 'granted', analytics_storage: 'granted', ad_user_data: 'granted'}); } catch (e) {}
</script>
<script src="/cerez.js" defer></script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5319272253292141" crossorigin="anonymous"></script>
<script>(window.adsbygoogle = window.adsbygoogle || []).requestNonPersonalizedAds = 1;</script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-NDPLSR63"></script>
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18588037825"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'AW-18588037825');
  gtag('config', 'G-XYG5LL34WR');
  /* Mağaza düğmesine tıklama = Google Ads dönüşümü (sitede satın alma yok, satın alma uygulamada). */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="play.google.com"],a[href*="apps.apple.com"]');
    if (a) gtag('event', 'conversion', {send_to: 'AW-18588037825/xSZ7CITy7LwdEMHlu59F', transport_type: 'beacon'});
  });
</script>"""

PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#34A853" d="M3.6 1.8 13.4 12l-9.8 10.2c-.4-.2-.6-.7-.6-1.2V3c0-.5.2-.9.6-1.2z"/><path fill="#FBBC04" d="m17 8.4-3.6 3.6L17 15.6l4.1-2.3c1.2-.7 1.2-1.9 0-2.6z"/><path fill="#4285F4" d="M3.6 22.2c.3.2.8.2 1.3-.1L17 15.6 13.4 12z"/><path fill="#EA4335" d="M3.6 1.8 13.4 12 17 8.4 4.9 1.9c-.5-.3-1-.3-1.3-.1z"/></svg>'
APPLE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9 0 0-2.7-1-2.7-4.1zM13.9 4.9c.7-.9 1.2-2 1-3.2-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.1 1.2.1 2.3-.6 3.1-1.5z"/></svg>'


def indir_kutusu(kaynak, baslik="📲 Bu oyun ve 12 oyun daha Dostum İngilizce uygulamasında"):
    return f"""<section class="indir-kutu">
  <b>{baslik}</b>
  <p>Resimli dersler, telaffuz alıştırması, hikâyeler ve şarkılar. Ücretsiz indir, hemen başla.</p>
  {magaza(kaynak)}
</section>"""


def magaza(kaynak):
    return f"""<div class="dugmeler">
  <a class="magaza android" data-goatcounter-click="play-oyun-{kaynak}" href="{PLAY}_{kaynak}" rel="noopener">{PLAY_SVG}<span><small>Şimdi indirin</small><b>Google Play</b></span></a>
  <a class="magaza ios" data-goatcounter-click="appstore-oyun-{kaynak}" href="{APPLE}" rel="noopener">{APPLE_SVG}<span><small>Şimdi indirin</small><b>App Store</b></span></a>
</div>"""


def sayfa(baslik, aciklama, yol, govde, ldjson, bolum="oyunlar", resim="/img/paylasim.png", ek=""):
    url = f"{SITE}/{bolum}/{yol + '/' if yol else ''}"
    e = html.escape
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ldjson)
    return f"""<!doctype html>
<html lang="tr">
<head>
{GTAG}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)}</title>
<meta name="description" content="{e(aciklama)}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/img/ikon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Dostum İngilizce">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{e(baslik)}">
<meta property="og:description" content="{e(aciklama)}">
<meta property="og:image" content="{SITE}{resim}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#7c3aed">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@500;700;800;900&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/yazilar/stil.css">
<link rel="stylesheet" href="/oyunlar/oyun.css">
{ek}{ld}
</head>
<body class="oyun-sayfa">

<header class="ust">
  <div class="kap">
    <a class="marka" href="/"><img src="/img/ikon.png" alt="" width="36" height="36">Dostum İngilizce</a>
    <nav>
      <a href="/oyunlar/">Oyunlar</a>
      <a href="/kitaplar/">Kitaplar</a>
      <a href="/yazilar/">Yazılar</a>
      <a class="genis" href="/">Uygulama</a>
    </nav>
  </div>
</header>

<main class="kap dar">
{govde}
</main>

<footer>
  <div class="kap">
    <div>© 2026 Dostum İngilizce</div>
    <div class="sosyal">
      <a href="https://www.instagram.com/dostumingilizce/" target="_blank" rel="noopener me" aria-label="Instagram" data-goatcounter-click="sosyal-alt-instagram"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.2" cy="6.8" r="1.3"/></svg></a>
      <a href="https://www.youtube.com/@dostumingilizce" target="_blank" rel="noopener me" aria-label="YouTube" data-goatcounter-click="sosyal-alt-youtube"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M5 4.5h14A4 4 0 0 1 23 8.5v7a4 4 0 0 1-4 4H5a4 4 0 0 1-4-4v-7a4 4 0 0 1 4-4zm4.8 4v7l6-3.5z"/></svg></a>
      <a href="https://www.tiktok.com/@dostumingilizce" target="_blank" rel="noopener me" aria-label="TikTok" data-goatcounter-click="sosyal-alt-tiktok"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg></a>
      <a href="https://www.facebook.com/dostumingilizce" target="_blank" rel="noopener me" aria-label="Facebook" data-goatcounter-click="sosyal-alt-facebook"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.7c0-.9.3-1.6 1.6-1.6h1.7V4.2c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.4H7.4V14h2.7v8z"/></svg></a>
      <a href="https://x.com/dostumingilizce" target="_blank" rel="noopener me" aria-label="X" data-goatcounter-click="sosyal-alt-x"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M18.2 2.3h3.4l-7.4 8.4L23 22.3h-6.8l-5.3-7-6.1 7H1.4l7.9-9L1 2.3h7l4.8 6.4zm-1.2 18h1.9L7.1 4.2h-2z"/></svg></a>
    </div>
    <div class="linkler">
      <a href="/">Ana sayfa</a>
      <a href="/oyunlar/">Oyunlar</a>
      <a href="/kitaplar/">Kitaplar</a>
      <a href="/yazilar/">Yazılar</a>
      <a href="/gizlilik.html">Gizlilik Politikası</a>
      <a href="mailto:dostumingilizce@dostumingilizce.com">dostumingilizce@dostumingilizce.com</a>
    </div>
  </div>
</footer>

<script data-goatcounter="https://dostumingilizce.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
"""


def kirinti(son=None):
    ogeler = [("Ana sayfa", f"{SITE}/"), ("Oyunlar", f"{SITE}/oyunlar/")]
    if son:
        ogeler.append(son)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a, "item": u} for i, (a, u) in enumerate(ogeler)]}


def oyun_ld(o):
    return {"@context": "https://schema.org", "@type": "VideoGame",
            "name": o["ad"], "description": o["aciklama"], "inLanguage": "tr",
            "url": f"{SITE}/oyunlar/{o['yol']}/", "image": f"{SITE}/img/paylasim.png",
            "genre": ["Eğitim", "Kelime oyunu"], "gamePlatform": "Web tarayıcı",
            "applicationCategory": "Game", "operatingSystem": "Any",
            "isAccessibleForFree": True, "educationalUse": "İngilizce kelime öğrenme",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "TRY"},
            "publisher": {"@type": "Organization", "name": "Dostum İngilizce", "url": f"{SITE}/"}}


def diger(o):
    kartlar = "".join(
        f'<li><a href="/oyunlar/{x["yol"]}/">{x["simge"]} {html.escape(x["ad"])}</a></li>'
        for x in OYUNLAR if x is not o)
    return f"""<section class="diger">
  <h2>Diğer oyunlar</h2>
  <ul>{kartlar}</ul>
  <p><a class="hepsi" href="/oyunlar/">Bütün oyunlar →</a></p>
</section>"""


def oyun_sayfasi(o):
    govde = f"""<nav class="iz" aria-label="Neredesiniz"><a href="/">Ana sayfa</a> › <a href="/oyunlar/">Oyunlar</a></nav>
<h1>{o["simge"]} {html.escape(o["ad"])}</h1>
<p class="alt-baslik">{html.escape(o["kisa"])} Ücretsiz, üyelik gerekmez, sesli.</p>
<div id="oyun" class="sahne" data-oyun="{o["kod"]}"><noscript><div class="perde">Oyunu oynamak için tarayıcıda JavaScript açık olmalı.</div></noscript></div>
<script src="/oyunlar/oyun.js" defer></script>
{indir_kutusu(o["kod"])}
<article class="yazi">
{o["metin"].strip()}
<h2>Daha fazlası için: Dostum İngilizce uygulaması</h2>
<p>Bu oyun Dostum İngilizce uygulamasının kelimeleri ve sesleriyle hazırlandı. Uygulamada resimli dersler, telaffuz alıştırması, hikâyeler, şarkılar ve 13 oyun var: Hızlı Tur, Kelime Avı, Kulak Avcısı, Hafıza Eşleştirme, Telaffuz Yarışı ve daha fazlası.</p>
{magaza(o["kod"])}
</article>
{diger(o)}
<p class="kaynak">Çizimler: Microsoft Fluent Emoji (MIT) ve Twemoji (CC-BY 4.0).</p>"""
    return sayfa(o["baslik"], o["aciklama"], o["yol"], govde, [oyun_ld(o), kirinti((o["ad"], f"{SITE}/oyunlar/{o['yol']}/"))])


def liste_sayfasi():
    kartlar = "\n".join(
        f'<a class="oyun-karti" href="/oyunlar/{o["yol"]}/"><span class="simge">{o["simge"]}</span><b>{html.escape(o["ad"])}</b><span>{html.escape(o["kisa"])}</span><em>Oyna →</em></a>'
        for o in OYUNLAR)
    baslik = "Ücretsiz İngilizce Kelime Oyunları (Online, Sesli)"
    aciklama = f"Tarayıcıda hemen oynanan ücretsiz İngilizce oyunları: Günün Kelimeleri, Balon Patlat, Kelime Eşleştirme, Harf Dizme. {KELIME_SAYISI} resimli ve sesli kelime, üyelik yok."
    govde = f"""<nav class="iz" aria-label="Neredesiniz"><a href="/">Ana sayfa</a> › Oyunlar</nav>
<h1>Ücretsiz İngilizce Oyunları</h1>
<p class="alt-baslik">Tarayıcıda hemen oyna, üyelik yok. Her kelime resimli ve sesli.</p>
{indir_kutusu("liste_ust", "📲 13 oyunun hepsi Dostum İngilizce uygulamasında")}
<div class="oyun-kartlari">
{kartlar}
</div>
<article class="yazi">
<h2>Oyunla İngilizce kelime öğrenmek</h2>
<p>Bu sayfadaki oyunlar Dostum İngilizce uygulamasının kelimeleri ve sesleriyle hazırlandı. Hepsi aynı {KELIME_SAYISI} kelimelik havuzdan beslenir: hayvanlar, meyveler ve sebzeler, eşyalar, meslekler, hava durumu, kıyafetler, ulaşım ve daha fazlası. Her kelimenin bir resmi ve net bir İngilizce seslendirmesi var. Böylece okumayı yeni öğrenenler de oynayabilir.</p>
<h2>Hangi oyun kime uygun?</h2>
<ul>
<li><strong>Günün Kelimeleri:</strong> Her gün 2 dakikalık tekrar isteyen herkes için. Sonucu paylaşıp aileyle yarışın.</li>
<li><strong>Balon Patlat:</strong> Hareketli ve eğlenceli. Kelimeyi okuyup bulmayı çalıştırır.</li>
<li><strong>Kelime Eşleştirme:</strong> En kolayı. Kelimeye dokununca sesi duyulduğu için okuma bilmeyenler de oynar.</li>
<li><strong>Harf Dizme:</strong> Kelimelerin yazılışını öğretir. İlkokul ve üstü için.</li>
</ul>
<h2>Evde ekransız oyun da isterseniz</h2>
<p>Malzemesiz oynanabilecek İngilizce oyunları için <a href="/yazilar/evde-oynanan-ingilizce-oyunlari/">Evde Oynanabilecek 8 İngilizce Oyunu</a> yazımıza bakın.</p>
<h2>Daha fazla oyun: Dostum İngilizce uygulaması</h2>
<p>Uygulamada bu oyunlara ek olarak Hızlı Tur, Doğru mu Yanlış mı, Hafıza Eşleştirme, Kelime Avı, Kulak Avcısı, mikrofona söyleyerek oynanan Telaffuz Yarışı, Sincap Diyor ki ve Sincabın Marketi var; ayrıca resimli dersler, hikâyeler, şarkılar ve boyama.</p>
{magaza("liste")}
</article>
<p class="kaynak">Çizimler: Microsoft Fluent Emoji (MIT) ve Twemoji (CC-BY 4.0).</p>"""
    liste_ld = {"@context": "https://schema.org", "@type": "ItemList", "name": baslik,
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/oyunlar/{o['yol']}/", "name": o["ad"]} for i, o in enumerate(OYUNLAR)]}
    return sayfa(baslik, aciklama, "", govde, [liste_ld, kirinti()])


def premium_sayfasi(o):
    ucretsiz = "".join(f'<li><a href="/oyunlar/{x["yol"]}/">{x["simge"]} {html.escape(x["ad"])}</a></li>' for x in OYUNLAR)
    govde = f"""<nav class="iz" aria-label="Neredesiniz"><a href="/">Ana sayfa</a> › <a href="/oyunlar/">Oyunlar</a></nav>
<h1>{o["simge"]} {html.escape(o["ad"])}</h1>
<p class="alt-baslik">{html.escape(o["kisa"])}</p>
{indir_kutusu("premium_" + o["kod"])}
<section class="diger">
  <h2>Şimdi tarayıcıda ücretsiz oyna</h2>
  <ul>{ucretsiz}</ul>
</section>"""
    return sayfa(o["ad"] + " | Dostum İngilizce uygulamasında", o["aciklama"], o["yol"], govde, [kirinti((o["ad"], f"{SITE}/oyunlar/{o['yol']}/"))]).replace(
        '<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1)


def yaz(yol, icerik):
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    open(yol, "w", encoding="utf-8", newline="\n").write(icerik)


yaz(os.path.join(KOK, "oyunlar", "index.html"), liste_sayfasi())
for o in OYUNLAR:
    yaz(os.path.join(KOK, "oyunlar", o["yol"], "index.html"), oyun_sayfasi(o))
for o in PREMIUM:
    yaz(os.path.join(KOK, "oyunlar", o["yol"], "index.html"), premium_sayfasi(o))

# Site haritası
harita_yolu = os.path.join(KOK, "sitemap.xml")
harita = open(harita_yolu, encoding="utf-8").read()
for yol in [""] + [o["yol"] + "/" for o in OYUNLAR]:
    loc = f"{SITE}/oyunlar/{yol}"
    if f"<loc>{loc}</loc>" not in harita:
        harita = harita.replace("</urlset>", f"  <url><loc>{loc}</loc><lastmod>{TARIH}</lastmod></url>\n</urlset>")
for o in PREMIUM:
    harita = re.sub(r"  <url><loc>" + re.escape(f"{SITE}/oyunlar/{o['yol']}/") + r"</loc>.*?</url>\n", "", harita)
open(harita_yolu, "w", encoding="utf-8", newline="\n").write(harita)
print("tamam:", KELIME_SAYISI, "kelime,", len(OYUNLAR), "ucretsiz oyun,", len(PREMIUM), "uygulamada sayfasi")
