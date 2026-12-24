/* Счётчик заходов и экран «Heardly ставится на компьютер» для телефонов.
   Счётчик шлёт только: событие, откуда пришли (метка или сайт-источник), телефон или компьютер, язык.
   Ничего не записывает в браузер и не различает людей, поэтому работает без баннера cookie (см. /cookies/, counter/). */
(function () {
  "use strict";
  var LOCAL = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  if (!LOCAL && location.hostname !== "heardly.pro") return;
  var API = LOCAL ? "http://localhost:8787/hit" : "https://heardly-visits.cafmanar.workers.dev/hit";
  var DMG = 'a[href$="Heardly.dmg"]';
  // iPad представляется компьютером Mac, его выдаёт сенсорный экран.
  var phone = /iPhone|iPod|iPad|Android/i.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
  var lang = document.documentElement.lang === "ru" ? "ru" : "en";

  var HOSTS = [[/(^|\.)(youtube\.com|youtu\.be)$/, "youtube"], [/(^|\.)instagram\.com$/, "instagram"], [/(^|\.)tiktok\.com$/, "tiktok"],
    [/(^|\.)(t\.me|telegram\.org)$/, "telegram"], [/(^|\.)threads\.(net|com)$/, "threads"], [/(^|\.)(x\.com|twitter\.com|t\.co)$/, "x"],
    [/(^|\.)facebook\.com$/, "facebook"], [/(^|\.)vk\.(com|ru)$/, "vk"], [/(^|\.)google\.[a-z.]+$/, "google"], [/(^|\.)(yandex\.[a-z.]+|ya\.ru)$/, "yandex"],
    [/(^|\.)bing\.com$/, "bing"], [/(^|\.)duckduckgo\.com$/, "duckduckgo"], [/(^|\.)(chatgpt\.com|openai\.com)$/, "chatgpt"], [/(^|\.)claude\.ai$/, "claude"],
    [/(^|\.)perplexity\.ai$/, "perplexity"], [/(^|\.)github\.com$/, "github"], [/(^|\.)habr\.com$/, "habr"], [/(^|\.)vc\.ru$/, "vc"], [/(^|\.)dzen\.ru$/, "dzen"],
    [/(^|\.)dev\.to$/, "devto"], [/(^|\.)medium\.com$/, "medium"], [/(^|\.)reddit\.com$/, "reddit"], [/(^|\.)producthunt\.com$/, "producthunt"]];
  function from() {
    var q = new URLSearchParams(location.search), tag = q.get("utm_source");
    if (tag) return { source: tag, medium: q.get("utm_medium") || "", campaign: q.get("utm_campaign") || "" };
    var host = "";
    try { host = document.referrer ? new URL(document.referrer).hostname : ""; } catch (e) {}
    if (!host) return { source: "direct" };
    if (host === location.hostname) return { source: "site" };
    for (var i = 0; i < HOSTS.length; i++) if (HOSTS[i][0].test(host)) return { source: HOSTS[i][1] };
    return { source: "other" };
  }
  var came = from();

  function count(event) {
    if (navigator.webdriver && !LOCAL) return;
    try {
      fetch(API, { method: "POST", keepalive: true, credentials: "omit", referrerPolicy: "no-referrer", headers: { "Content-Type": "text/plain" },
        body: JSON.stringify({ event: event, source: came.source, medium: came.medium, campaign: came.campaign, device: phone ? "phone" : "desktop", lang: lang }) }).catch(function () {});
    } catch (e) {}
  }
  if (came.source !== "site") count("visit");   // переходы внутри сайта заходом не считаем

  // ── телефон ────────────────────────────────────────────────────────────────
  var T = {
    ru: { title: "Heardly ставится на компьютер", text: "Сейчас есть версия для Mac с чипом Apple. Отправьте себе ссылку и откройте её на компьютере.", send: "Отправить ссылку себе",
      copied: "Ссылка скопирована. Вставьте её в заметку или сообщение себе.", manual: "Скопируйте ссылку:", close: "Закрыть", share: "Heardly для компьютера" },
    en: { title: "Heardly runs on your computer", text: "Right now it is available for Macs with an Apple chip. Send yourself the link and open it on your computer.", send: "Send myself the link",
      copied: "Link copied. Paste it into a note or a message to yourself.", manual: "Copy this link:", close: "Close", share: "Heardly for your computer" }
  }[lang];
  // Метка источника едет вместе со ссылкой: скачивание с компьютера засчитается ролику, а не «прямому заходу».
  function link() {
    var source = came.source === "direct" || came.source === "site" || came.source === "other" ? "phone" : came.source;
    return "https://heardly.pro" + (lang === "en" ? "/en/" : "/") + "?utm_source=" + encodeURIComponent(source) + "&utm_medium=send" +
      (came.campaign ? "&utm_campaign=" + encodeURIComponent(came.campaign) : "");
  }
  var CSS = "dialog.phdlg{box-sizing:border-box;width:min(420px,calc(100vw - 32px));border:0;border-radius:22px;padding:28px;background:#FCFBF8;color:#1D1F2A;box-shadow:0 0 0 1px rgba(35,38,51,.09) inset,0 30px 80px -30px rgba(35,38,51,.45);font:400 16px/1.5 Onest,-apple-system,BlinkMacSystemFont,sans-serif}" +
    "dialog.phdlg::backdrop{background:rgba(35,38,51,.28)}.phdlg h3{margin:0 36px 10px 0;font-size:22px;line-height:1.25;font-weight:600}.phdlg p{margin:0 0 18px;color:#4F515C}" +
    ".phdlg .x{position:absolute;top:14px;right:14px;width:44px;height:44px;border:0;border-radius:50%;background:#EFECE5;color:#4F515C;font-size:20px;line-height:1}" +
    ".phdlg .go{display:block;width:100%;height:52px;border:0;border-radius:999px;background:#1D1F2A;color:#FBFAF7;font:500 16px Onest,-apple-system,sans-serif}" +
    ".phdlg .note{margin:14px 0 0;font-size:14px}.phdlg .note:empty{display:none}.phdlg .note a{color:inherit;word-break:break-all;-webkit-user-select:all;user-select:all}" +
    ".phdlg button:focus-visible{outline:2px solid #5E6AD2;outline-offset:2px}";
  var dlg = null;
  function build() {
    var st = document.createElement("style"); st.textContent = CSS; document.head.appendChild(st);
    dlg = document.createElement("dialog");
    dlg.className = "phdlg"; dlg.setAttribute("aria-labelledby", "phTitle");
    dlg.innerHTML = '<button class="x" type="button">×</button><h3 id="phTitle"></h3><p></p><button class="go" type="button"></button><p class="note" role="status"></p>';
    var x = dlg.querySelector(".x"), go = dlg.querySelector(".go"), note = dlg.querySelector(".note");
    x.setAttribute("aria-label", T.close); dlg.querySelector("h3").textContent = T.title; dlg.querySelector("p").textContent = T.text; go.textContent = T.send;
    x.addEventListener("click", function () { dlg.close(); });
    function copy() {
      var url = link();
      function manual() { note.textContent = T.manual + " "; var a = document.createElement("a"); a.href = url; a.textContent = url; note.appendChild(a); }
      if (!navigator.clipboard) return manual();
      navigator.clipboard.writeText(url).then(function () { note.textContent = T.copied; count("send"); }, manual);
    }
    go.addEventListener("click", function () {
      if (!navigator.share) return copy();
      navigator.share({ title: T.share, url: link() }).then(function () { count("send"); }, function (e) { if (!e || e.name !== "AbortError") copy(); });
    });
    document.body.appendChild(dlg);
  }

  // Перехватываем до обработчиков страницы: на телефоне её окно «Скачивание началось» было бы неправдой.
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest(DMG);
    if (!a) return;
    if (!phone) return count("download");
    if (!window.HTMLDialogElement || !HTMLDialogElement.prototype.showModal) return;   // старый браузер: как раньше
    e.preventDefault(); e.stopPropagation();
    if (!dlg) build();
    dlg.querySelector(".note").textContent = "";
    document.querySelectorAll("dialog[open]").forEach(function (d) { d.close(); });
    dlg.showModal(); count("phone");
  }, true);
})();
