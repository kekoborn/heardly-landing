/* Язык сайта. Переключателя нет: язык идёт за регионом, как и цена.
   Российский часовой пояс → русский, остальные → английский (воркер /pricing
   ещё уточняет регион по IP — лендинг досылает это сам).
   Ссылка с ?lang=ru|en закрепляет язык в этом браузере, пока не придёт другая.
   Подключается синхронно в <head>, чтобы страница не мигала вторым языком. */
(function () {
  var RU_TZ = /^(Europe\/(Moscow|Kaliningrad|Simferopol|Kirov|Volgograd|Astrakhan|Saratov|Ulyanovsk|Samara)|Asia\/(Yekaterinburg|Omsk|Novosibirsk|Barnaul|Tomsk|Novokuznetsk|Krasnoyarsk|Irkutsk|Chita|Yakutsk|Khandyga|Vladivostok|Ust-Nera|Magadan|Sakhalin|Srednekolymsk|Kamchatka|Anadyr)|W-SU)$/;
  var KEY = "heardly-lang-pin";
  var q = null, pin = null, tz = "";
  try { q = new URLSearchParams(location.search).get("lang"); } catch (e) {}
  try {
    localStorage.removeItem("heardly-lang"); // выбор старого переключателя больше не действует
    if (q === "ru" || q === "en") localStorage.setItem(KEY, q);
    pin = localStorage.getItem(KEY);
  } catch (e) { pin = q; }
  if (pin !== "ru" && pin !== "en") pin = null;
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
  var lang = pin || (RU_TZ.test(tz) ? "ru" : "en");
  document.documentElement.dataset.lang = lang;
  document.documentElement.lang = lang;
  window.HeardlyLang = { lang: lang, pinned: !!pin, tz: tz, ruTz: RU_TZ };

  // Заголовок и описание на выбранном языке. Русский текст лежит в атрибутах как есть,
  // английский — в data-en (title, description, og:title, og:description).
  function localizeHead() {
    if (window.HeardlyLang.lang !== "en") return;
    var nodes = document.head.querySelectorAll("[data-en]");
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i], v = n.getAttribute("data-en");
      if (n.tagName === "TITLE") document.title = v;
      else if (n.tagName === "META") n.setAttribute("content", v);
    }
    var loc = document.head.querySelector('meta[property="og:locale"]');
    if (loc) loc.setAttribute("content", "en_US");
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", localizeHead);
  else localizeHead();
})();
