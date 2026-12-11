/* Язык сайта.
   Страницы из scripts/build_site.py приходят уже на одном языке: RU по прежнему адресу, EN под /en/.
   У такой страницы в <html> стоит data-fixed-lang, и скрипт язык не меняет. Он только:
     • переводит на другой язык, если посетитель сам его выбрал (?lang=ru|en или кнопка в подсказке);
     • если часовой пояс говорит о другом языке, показывает ненавязчивую подсказку (без автопереадресации:
       поисковые роботы с UTC не должны улетать на другую версию).
   Страницы без data-fixed-lang (activate, admin, gift, invite, 404) работают как раньше:
   российский часовой пояс → русский, остальные → английский, ?lang=ru|en закрепляет выбор.
   Подключается синхронно в <head>, чтобы страница не мигала вторым языком. */
(function () {
  var RU_TZ = /^(Europe\/(Moscow|Kaliningrad|Simferopol|Kirov|Volgograd|Astrakhan|Saratov|Ulyanovsk|Samara)|Asia\/(Yekaterinburg|Omsk|Novosibirsk|Barnaul|Tomsk|Novokuznetsk|Krasnoyarsk|Irkutsk|Chita|Yakutsk|Khandyga|Vladivostok|Ust-Nera|Magadan|Sakhalin|Srednekolymsk|Kamchatka|Anadyr)|W-SU)$/;
  var KEY = "heardly-lang-pin", HINT = "heardly-lang-hint";
  var root = document.documentElement;
  var fixed = root.getAttribute("data-fixed-lang");
  if (fixed !== "ru" && fixed !== "en") fixed = null;
  var q = null, pin = null, tz = "";
  try { q = new URLSearchParams(location.search).get("lang"); } catch (e) {}
  try {
    localStorage.removeItem("heardly-lang"); // выбор старого переключателя больше не действует
    if (q === "ru" || q === "en") localStorage.setItem(KEY, q);
    pin = localStorage.getItem(KEY);
  } catch (e) { pin = q; }
  if (pin !== "ru" && pin !== "en") pin = null;
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
  var detected = pin || (RU_TZ.test(tz) ? "ru" : "en");
  var lang = fixed || detected;
  root.dataset.lang = lang;
  root.lang = lang;
  window.HeardlyLang = { lang: lang, pinned: !!pin, fixed: !!fixed, tz: tz, ruTz: RU_TZ, detected: detected };

  function alternate(l) {
    var a = document.head.querySelector('link[rel="alternate"][hreflang="' + l + '"]');
    return a ? a.getAttribute("href") : null;
  }
  function go(l) {
    var href = alternate(l);
    if (!href) return false;
    var u = new URL(href, location.href), s = new URLSearchParams(location.search);
    s.delete("lang");
    u.search = s.toString() ? "?" + s.toString() : "";
    u.hash = location.hash;
    location.replace(u.toString());
    return true;
  }

  // Заголовок и описание на выбранном языке для страниц без отдельных версий
  // (русский текст в атрибутах, английский — в data-en).
  function localizeHead() {
    if (fixed || lang !== "en") return;
    var nodes = document.head.querySelectorAll("[data-en]");
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i], v = n.getAttribute("data-en");
      if (n.tagName === "TITLE") document.title = v;
      else if (n.tagName === "META") n.setAttribute("content", v);
    }
    var loc = document.head.querySelector('meta[property="og:locale"]');
    if (loc) loc.setAttribute("content", "en_US");
  }

  function hint() {
    var other = lang === "ru" ? "en" : "ru", href = alternate(other), dismissed = false;
    if (!href) return;
    try { dismissed = !!localStorage.getItem(HINT); } catch (e) {}
    if (dismissed) return;
    var T = other === "en" ? { t: "This page is also available in English.", b: "English" } : { t: "Эта страница есть на русском.", b: "Русский" };
    var box = document.createElement("div");
    box.setAttribute("role", "status");
    box.setAttribute("data-nosnippet", "");
    box.style.cssText = "position:fixed;right:16px;bottom:16px;z-index:80;max-width:calc(100vw - 32px);display:flex;align-items:center;gap:12px;" +
      "padding:10px 10px 10px 16px;border-radius:14px;background:#1D1F2A;color:#FBFAF7;font:500 14px/1.4 Onest,-apple-system,BlinkMacSystemFont,sans-serif;" +
      "box-shadow:0 12px 32px -12px rgba(35,38,51,.5);opacity:0;transform:translateY(8px);transition:opacity .4s,transform .4s";
    var s = document.createElement("span"); s.textContent = T.t;
    var b = document.createElement("button"); b.type = "button"; b.textContent = T.b;
    b.style.cssText = "border:0;border-radius:999px;padding:7px 14px;background:#FBFAF7;color:#1D1F2A;font:inherit;cursor:pointer";
    var x = document.createElement("button"); x.type = "button"; x.setAttribute("aria-label", "×"); x.textContent = "×";
    x.style.cssText = "border:0;background:none;color:#FBFAF7;font:inherit;font-size:18px;line-height:1;cursor:pointer;opacity:.7;padding:4px 6px";
    b.onclick = function () { try { localStorage.setItem(KEY, other); } catch (e) {} go(other); };
    x.onclick = function () { try { localStorage.setItem(HINT, "1"); } catch (e) {} box.remove(); };
    box.appendChild(s); box.appendChild(b); box.appendChild(x);
    document.body.appendChild(box);
    requestAnimationFrame(function () { box.style.opacity = "1"; box.style.transform = "none"; });
  }

  function ready() {
    localizeHead();
    if (!fixed) return;
    if (pin && pin !== lang) { if (go(pin)) return; }
    if (!pin && detected !== lang) setTimeout(hint, 1500);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", ready);
  else ready();
})();
