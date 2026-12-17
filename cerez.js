/* Çerez izni (17 Ara 2026, KVKK çerez rehberi).
 * Varsayılan: reklam ve ölçüm çerezleri KAPALI (Google consent mode, her sayfanın <head>'inde
 * en başta "default denied"). Ziyaretçi "Kabul et" derse açılır. Reklam kişiselleştirme
 * (ad_personalization) çocuk kitlesi yüzünden HİÇ açılmaz.
 * Seçim localStorage 'dostum_cerez' = 'evet' | 'hayir'. Gizlilik sayfasındaki düğme
 * window.cerezTercihi() ile pencereyi yeniden açar.
 * GoatCounter çerezsiz olduğu için izinden bağımsız çalışır.
 */
(function () {
  'use strict';
  var ANAHTAR = 'dostum_cerez';
  function oku() { try { return localStorage.getItem(ANAHTAR); } catch (e) { return null; } }
  function yaz(v) { try { localStorage.setItem(ANAHTAR, v); } catch (e) {} }
  function gtagSafe() {
    window.dataLayer = window.dataLayer || [];
    if (typeof window.gtag !== 'function') window.gtag = function () { window.dataLayer.push(arguments); };
    return window.gtag;
  }
  function uygula(evet) {
    gtagSafe()('consent', 'update', {
      ad_storage: evet ? 'granted' : 'denied',
      analytics_storage: evet ? 'granted' : 'denied',
      ad_user_data: evet ? 'granted' : 'denied',
      ad_personalization: 'denied'
    });
  }

  var stil = '#cerez-bar{position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;max-width:620px;margin:0 auto;' +
    'background:#1f1633;color:#fff;border-radius:18px;padding:16px 18px;box-shadow:0 12px 32px rgba(0,0,0,.35);' +
    'font:15px/1.5 Nunito,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}' +
    '#cerez-bar p{margin:0 0 12px}#cerez-bar a{color:#fde68a}' +
    '#cerez-bar .cd{display:flex;gap:10px;flex-wrap:wrap}' +
    '#cerez-bar button{flex:1 1 140px;border:0;border-radius:999px;padding:11px 16px;font:inherit;font-weight:800;cursor:pointer}' +
    '#cerez-bar .kabul{background:#fde68a;color:#5b21b6}#cerez-bar .red{background:#fff;color:#1f1633}';

  function goster() {
    if (document.getElementById('cerez-bar')) return;
    if (!document.getElementById('cerez-stil')) {
      var s = document.createElement('style'); s.id = 'cerez-stil'; s.textContent = stil; document.head.appendChild(s);
    }
    var bar = document.createElement('div');
    bar.id = 'cerez-bar'; bar.setAttribute('role', 'dialog'); bar.setAttribute('aria-label', 'Çerez tercihi');
    bar.innerHTML = '<p>🍪 Sitede reklam göstermek ve ziyaretleri ölçmek için Google çerezleri kullanılır. ' +
      'İzin vermezseniz bu çerezler kullanılmaz; site ve oyunlar yine çalışır. ' +
      '<a href="/gizlilik.html#cerezler">Ayrıntılar</a></p>' +
      '<div class="cd"><button type="button" class="red">Reddet</button><button type="button" class="kabul">Kabul et</button></div>';
    bar.querySelector('.kabul').onclick = function () { yaz('evet'); uygula(true); bar.remove(); };
    bar.querySelector('.red').onclick = function () { yaz('hayir'); uygula(false); bar.remove(); };
    document.body.appendChild(bar);
  }

  window.cerezTercihi = goster;
  var secim = oku();
  if (secim === 'evet') uygula(true);
  else if (secim !== 'hayir') {
    if (document.body) goster(); else document.addEventListener('DOMContentLoaded', goster);
  }
})();
