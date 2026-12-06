(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* 导航：滚动状态 + 手机菜单 */
  var nav = $("#nav");
  function onNav() {
    if (nav) nav.classList.toggle("is-scrolled", window.pageYOffset > 6);
  }
  var toggle = $("#navToggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("menu-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    $$(".nav__links a").forEach(function (a) {
      a.addEventListener("click", function () {
        document.body.classList.remove("menu-open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  /* 出现 */
  function checkReveal() {
    var vh = window.innerHeight || document.documentElement.clientHeight;
    $$(".rv:not(.is-in), .mask:not(.is-in)").forEach(function (n) {
      var r = n.getBoundingClientRect();
      if (r.width === 0 && r.height === 0) return;
      if (r.top < vh * 0.94) n.classList.add("is-in");
    });
  }

  /* 数字 */
  function prep(el) {
    if (el.dataset.prepared) return;
    el.dataset.prepared = "1";
    var raw = el.getAttribute("data-target") || el.textContent;
    var m = /^([^\d]*?)(\d[\d,]*)([\s\S]*)$/.exec(raw);
    if (!m || /^[\-–—~]\s*\d/.test(m[3])) { el.dataset.skip = "1"; return; }
    var num = parseInt(m[2].replace(/,/g, ""), 10);
    if (!isFinite(num) || num <= 0) { el.dataset.skip = "1"; return; }
    el.dataset.num = String(num);
    el.dataset.pre = m[1];
    el.dataset.suf = m[3];
    el.dataset.group = m[2].indexOf(",") >= 0 ? "1" : "0";
    el.textContent = m[1] + "0" + m[3];
  }
  function fmt(n, g) { var s = String(n); return g ? s.replace(/\B(?=(\d{3})+(?!\d))/g, ",") : s; }
  function run(el) {
    if (el.dataset.done || el.dataset.running) return;
    el.dataset.running = "1";
    var target = parseInt(el.dataset.num, 10), pre = el.dataset.pre || "", suf = el.dataset.suf || "";
    var grouped = el.dataset.group === "1", finalText = (el.getAttribute("data-target") || "").trim();
    function set(v) { el.textContent = pre + fmt(v, grouped) + suf; }
    function finish() { el.textContent = finalText; el.dataset.done = "1"; el.dataset.running = ""; }
    if (reduce) { finish(); return; }
    var t0 = null, dur = 1100;
    function step(ts) {
      if (t0 === null) t0 = ts;
      var p = Math.min(1, (ts - t0) / dur);
      set(Math.round((1 - Math.pow(1 - p, 3)) * target));
      if (p < 1) requestAnimationFrame(step); else finish();
    }
    requestAnimationFrame(step);
    setTimeout(finish, dur + 250);
  }
  function checkNums() {
    var vh = window.innerHeight || document.documentElement.clientHeight;
    $$(".num:not([data-done])").forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (!(r.top < vh * 0.92 && r.bottom > -40)) return;
      if (!el.dataset.prepared) prep(el);
      if (el.dataset.skip) { el.dataset.done = "1"; return; }
      run(el);
    });
  }

  /* 生活页：图没放就显示占位 */
  $$(".life__ph img").forEach(function (img) {
    var box = img.closest(".life__ph");
    if (!box) return;
    var ok = function () { box.classList.remove("is-empty"); };
    var fail = function () { box.classList.add("is-empty"); };
    img.addEventListener("load", function () { if (img.naturalWidth > 0) ok(); else fail(); });
    img.addEventListener("error", fail);
    if (img.complete) { if (img.naturalWidth > 0) ok(); else fail(); }
  });

  var last = 0;
  function onScroll() {
    var now = Date.now();
    if (now - last < 16) return;
    last = now;
    checkReveal();
    checkNums();
    onNav();
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  checkReveal();
  checkNums();
  onNav();
  window.addEventListener("load", function () { checkReveal(); checkNums(); });
  setTimeout(function () { checkReveal(); checkNums(); }, 500);
})();
