/* Heardly Use cases: copy buttons on prompts and filters on the hub. */
(function () {
  "use strict";
  var lang = document.documentElement.dataset.lang || "ru";

  /* Copy the prompt in the visible language */
  document.querySelectorAll(".uc-prompt").forEach(function (box) {
    var btn = box.querySelector(".uc-copy");
    if (!btn) return;
    btn.addEventListener("click", function () {
      var pre = box.querySelector('pre[lang="' + lang + '"]') || box.querySelector("pre");
      var done = function () {
        btn.classList.add("ok");
        var keep = btn.innerHTML;
        btn.innerHTML = lang === "ru" ? "Скопировано" : "Copied";
        setTimeout(function () { btn.innerHTML = keep; btn.classList.remove("ok"); }, 1400);
      };
      if (navigator.clipboard) navigator.clipboard.writeText(pre.textContent).then(done, function () {});
    });
  });

  /* Hub filters: one value per row, rows combine with AND */
  var grid = document.querySelector(".uc-hub .uc-grid");
  if (!grid) return;
  var cards = [].slice.call(grid.querySelectorAll(".uc-card"));
  var empty = document.querySelector(".uc-empty");
  var state = { cat: "", tools: "" };
  function apply() {
    var shown = 0;
    cards.forEach(function (c) {
      var ok = (!state.cat || c.dataset.cat === state.cat) &&
               (!state.tools || (" " + c.dataset.tools + " ").indexOf(" " + state.tools + " ") >= 0);
      c.hidden = !ok;
      if (ok) shown++;
    });
    if (empty) empty.hidden = shown > 0;
  }
  document.querySelectorAll(".uc-frow button").forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.dataset.f;
      state[f] = b.dataset.v;
      document.querySelectorAll('.uc-frow button[data-f="' + f + '"]').forEach(function (x) { x.classList.toggle("on", x === b); });
      apply();
    });
  });
})();
