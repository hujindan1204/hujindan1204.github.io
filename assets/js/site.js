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

  /* ---------------------------------------------------------------- 灯箱 */
  var lb = null, lbImgs = [], lbIndex = 0;
  function canZoom(img) {
    if (!img || img.closest("a") || img.classList.contains("stk") || img.classList.contains("pcard__chip")) return false;
    if (img.classList.contains("pcard__media-img")) return false;
    var fig = img.closest("figure, .ph, .pcard__media");
    return !!fig;
  }
  function captionOf(img) {
    var fig = img.closest("figure");
    var cap = fig && fig.querySelector("figcaption");
    return cap ? cap.textContent.trim() : (img.getAttribute("alt") || "");
  }
  function buildLightbox() {
    if (lb) return lb;
    lb = document.createElement("div");
    lb.className = "lb";
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.innerHTML = '<button class="lb__close" aria-label="关闭">×</button>' +
                   '<button class="lb__nav lb__nav--prev" aria-label="上一张">‹</button>' +
                   '<figure class="lb__fig"><img alt=""><figcaption></figcaption></figure>' +
                   '<button class="lb__nav lb__nav--next" aria-label="下一张">›</button>';
    document.body.appendChild(lb);
    lb.addEventListener("click", function (e) {
      if (e.target === lb || e.target.classList.contains("lb__close")) closeLightbox();
      else if (e.target.classList.contains("lb__nav--prev")) stepLightbox(-1);
      else if (e.target.classList.contains("lb__nav--next")) stepLightbox(1);
    });
    return lb;
  }
  function openLightbox(img) {
    lbImgs = $$("main img").filter(canZoom);
    lbIndex = lbImgs.indexOf(img);
    if (lbIndex < 0) return;
    buildLightbox();
    renderLightbox();
    lb.classList.add("is-on");
    document.body.classList.add("lb-open");
  }
  function renderLightbox() {
    var img = lbImgs[lbIndex];
    if (!img) return;
    var big = lb.querySelector(".lb__fig img");
    big.src = img.currentSrc || img.src;
    big.alt = img.getAttribute("alt") || "";
    lb.querySelector(".lb__fig figcaption").textContent = captionOf(img);
    lb.querySelector(".lb__nav--prev").style.visibility = lbImgs.length > 1 ? "visible" : "hidden";
    lb.querySelector(".lb__nav--next").style.visibility = lbImgs.length > 1 ? "visible" : "hidden";
  }
  function stepLightbox(d) {
    if (!lbImgs.length) return;
    lbIndex = (lbIndex + d + lbImgs.length) % lbImgs.length;
    renderLightbox();
  }
  function closeLightbox() {
    if (!lb) return;
    lb.classList.remove("is-on");
    document.body.classList.remove("lb-open");
  }
  document.addEventListener("click", function (e) {
    var img = e.target.closest && e.target.closest("main img");
    if (img && canZoom(img)) { e.preventDefault(); openLightbox(img); }
  });
  document.addEventListener("keydown", function (e) {
    if (!lb || !lb.classList.contains("is-on")) return;
    if (e.key === "Escape") closeLightbox();
    else if (e.key === "ArrowLeft") stepLightbox(-1);
    else if (e.key === "ArrowRight") stepLightbox(1);
  });

  /* ------------------------------------------------------------ 卡片微倾斜 */
  if (!reduce && window.matchMedia && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    $$(".pcard").forEach(function (card) {
      card.addEventListener("mousemove", function (e) {
        var r = card.getBoundingClientRect();
        var px = (e.clientX - r.left) / r.width - 0.5;
        var py = (e.clientY - r.top) / r.height - 0.5;
        card.style.transform = "perspective(900px) rotateX(" + (-py * 4).toFixed(2) + "deg) rotateY(" +
          (px * 5).toFixed(2) + "deg) translateY(-4px)";
      });
      card.addEventListener("mouseleave", function () { card.style.transform = ""; });
    });
  }

  /* ------------------------------------------------------- 首屏波点跟随鼠标 */
  var hero = $(".hero");
  if (hero && !reduce) {
    var cv = document.createElement("canvas");
    cv.className = "hero__canvas";
    cv.setAttribute("aria-hidden", "true");
    hero.insertBefore(cv, hero.firstChild);
    var ctx = cv.getContext("2d");
    var W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
    var mx = -9999, my = -9999, dots = [], raf = 0;

    function layout() {
      var r = hero.getBoundingClientRect();
      W = r.width; H = r.height;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      cv.style.width = W + "px"; cv.style.height = H + "px";
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      dots = [];
      /* 自适应点距：控制在 1100 个点左右，低端机也不卡 */
      var gap = Math.max(W < 700 ? 30 : 26, Math.ceil(Math.sqrt((W * H) / 1100)));
      for (var y = gap; y < H; y += gap) {
        for (var x = gap; x < W; x += gap) dots.push({ x: x, y: y, ox: 0, oy: 0 });
      }
    }
    var visible = true;
    function inView() {
      var r = hero.getBoundingClientRect();
      visible = r.bottom > -200 && r.top < window.innerHeight + 200;
    }
    window.addEventListener("scroll", inView, { passive: true });
    function draw() {
      if (!visible || document.hidden) { if (running) raf = requestAnimationFrame(draw); return; }
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < dots.length; i++) {
        var d = dots[i], dx = d.x - mx, dy = d.y - my;
        var dist = Math.sqrt(dx * dx + dy * dy);
        var near = dist < 130 ? (1 - dist / 130) : 0;
        var tx = near ? (dx / (dist || 1)) * near * 9 : 0;
        var ty = near ? (dy / (dist || 1)) * near * 9 : 0;
        d.ox += (tx - d.ox) * 0.16;
        d.oy += (ty - d.oy) * 0.16;
        var rr = 1.5 + near * 1.5;
        ctx.beginPath();
        ctx.arc(d.x + d.ox, d.y + d.oy, rr, 0, Math.PI * 2);
        ctx.fillStyle = near > 0.02
          ? "rgba(201,130,140," + (0.16 + near * 0.55).toFixed(3) + ")"
          : "rgba(62,55,51,0.13)";
        ctx.fill();
      }
      raf = requestAnimationFrame(draw);
    }
    var idleTimer = 0, running = false;
    function start() {
      if (running) return;
      running = true;
      raf = requestAnimationFrame(draw);
    }
    function stop() {
      running = false;
      cancelAnimationFrame(raf);
    }
    hero.addEventListener("mousemove", function (e) {
      var r = hero.getBoundingClientRect();
      mx = e.clientX - r.left; my = e.clientY - r.top;
      start();
      clearTimeout(idleTimer);
      idleTimer = setTimeout(stop, 1200);   /* 鼠标停 1.2 秒就不再重绘 */
    });
    hero.addEventListener("mouseenter", start);
    hero.addEventListener("mouseleave", function () { mx = -9999; my = -9999; });
    layout();
    draw();          /* 先画一帧静态底纹 */
    stop();
    var rt;
    window.addEventListener("resize", function () {
      clearTimeout(rt); rt = setTimeout(layout, 200);
    });
  }


  /* ------------------------------------------------------- 现场返图轮播 */
  var gals = $$("[data-gal]");
  gals.forEach(function (gal) {
    var track = $(".gal__track", gal);
    var prev = $(".gal__btn--prev", gal);
    var next = $(".gal__btn--next", gal);
    if (!track) return;
    function step() {
      var item = track.querySelector(".gal__item");
      return item ? item.getBoundingClientRect().width + 14 : 200;
    }
    function sync() {
      var max = track.scrollWidth - track.clientWidth - 2;
      if (prev) prev.disabled = track.scrollLeft <= 2;
      if (next) next.disabled = track.scrollLeft >= max;
    }
    if (prev) prev.addEventListener("click", function () { track.scrollBy({ left: -step() * 2, behavior: "smooth" }); });
    if (next) next.addEventListener("click", function () { track.scrollBy({ left: step() * 2, behavior: "smooth" }); });
    track.addEventListener("scroll", sync, { passive: true });
    window.addEventListener("resize", sync);

    /* 桌面拖拽 */
    var down = false, startX = 0, startLeft = 0, moved = 0;
    track.addEventListener("mousedown", function (e) {
      down = true; moved = 0;
      startX = e.pageX; startLeft = track.scrollLeft;
      track.classList.add("is-drag");
    });
    window.addEventListener("mouseup", function () { down = false; track.classList.remove("is-drag"); });
    track.addEventListener("mousemove", function (e) {
      if (!down) return;
      e.preventDefault();
      var dx = e.pageX - startX;
      moved = Math.abs(dx);
      track.scrollLeft = startLeft - dx;
    });
    track.addEventListener("click", function (e) {
      if (moved > 6) { e.preventDefault(); e.stopPropagation(); }
    }, true);
    sync();
  });


  /* --------------------------------------------------- 同页锚点跳转 */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href*="#"]');
    if (!a) return;
    var href = a.getAttribute("href") || "";
    if (href.indexOf("#") < 0) return;
    var parts = href.split("#");
    var page = parts[0];
    var id = parts[1];
    if (!id) return;
    var here = location.pathname.split("/").pop() || "index.html";
    var same = !page || page === here || (page === "index.html" && here === "index.html");
    if (!same) return;
    var el = document.getElementById(id);
    if (!el) return;
    e.preventDefault();
    var y = Math.round(el.getBoundingClientRect().top + window.pageYOffset - 82);
    try {
      window.scrollTo({ top: y, behavior: reduce ? "auto" : "smooth" });
    } catch (err) {
      window.scrollTo(0, y);
    }
    /* 兜底：平滑滚动被打断时直接在 600ms 后跳到位 */
    setTimeout(function () {
      if (Math.abs(window.pageYOffset - y) > 60) window.scrollTo(0, y);
    }, 600);
    if (history.replaceState) {
      try { history.replaceState(null, "", "#" + id); } catch (err) {}
    }
  });


  /* ================================================================
     motion v3：首屏入场 / 标题揭示 / 图片视差 / 滚动进度
     全部尊重 prefers-reduced-motion
     ================================================================ */
  document.documentElement.classList.add("js-motion");

  /* 滚动进度条 */
  var prog = document.createElement("div");
  prog.className = "scroll-progress";
  prog.setAttribute("aria-hidden", "true");
  document.body.appendChild(prog);

  function paintProgress() {
    var h = document.documentElement.scrollHeight - window.innerHeight;
    var p = h > 0 ? Math.min(1, Math.max(0, window.pageYOffset / h)) : 0;
    prog.style.transform = "scaleX(" + p.toFixed(4) + ")";
  }

  /* 首屏入场：给 body 加 is-ready，CSS 负责逐行 */
  function ready() {
    requestAnimationFrame(function () {
      document.body.classList.add("is-ready");
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", ready);
  } else {
    ready();
  }

  /* 标题揭示 + 卡片错峰 */
  var revealEls = $$(".sec-head, .page-head, .duo__text, .nums, .foot__end");
  revealEls.forEach(function (el) { el.classList.add("m-reveal"); });

  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add("m-in");
          io.unobserve(e.target);
        }
      });
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("m-in"); });
  }

  /* 卡片进场错峰 */
  $$(".pcards").forEach(function (grid) {
    $$(".pcard", grid).forEach(function (card, i) {
      card.classList.add("m-reveal");
      card.style.transitionDelay = (i * 90) + "ms";
      if ("IntersectionObserver" in window) {
        var o = new IntersectionObserver(function (entries) {
          entries.forEach(function (e) {
            if (e.isIntersecting) { e.target.classList.add("m-in"); o.unobserve(e.target); }
          });
        }, { threshold: 0.08 });
        o.observe(card);
      } else {
        card.classList.add("m-in");
      }
    });
  });

  /* 图片视差 */
  var pImgs = $$(".bleed__img img, .life-item__fig img, .duo__fig .ph img, .ph img, .shot-strip__frame img");
  var ticking = false;

  function parallax() {
    ticking = false;
    var vh = window.innerHeight;
    for (var i = 0; i < pImgs.length; i++) {
      var img = pImgs[i];
      var r = img.getBoundingClientRect();
      if (r.bottom < -120 || r.top > vh + 120) continue;
      var center = r.top + r.height / 2;
      var t = (center - vh / 2) / vh;          /* -1 .. 1 */
      var shift = Math.max(-1, Math.min(1, t)) * -14;   /* 上下 14px */
      img.style.transform = "translate3d(0," + shift.toFixed(2) + "px,0) scale(1.045)";
    }
  }

  /* 兜底：IntersectionObserver 不触发时，用几何判断补上 */
  function revealCheck() {
    var vh = window.innerHeight;
    $$(".m-reveal:not(.m-in)").forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < vh * 0.92 && r.bottom > 0) el.classList.add("m-in");
    });
  }

  function onMotionScroll() {
    paintProgress();
    revealCheck();
    if (!ticking && !reduce) {
      ticking = true;
      requestAnimationFrame(parallax);
    }
  }

  window.addEventListener("scroll", onMotionScroll, { passive: true });
  window.addEventListener("resize", onMotionScroll);
  paintProgress();
  revealCheck();
  if (!reduce) parallax();
  setTimeout(revealCheck, 900);

  /* 图片悬停跟随（桌面） */
  if (!reduce && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    $$(".pcard").forEach(function (card) {
      var media = $(".pcard__media, .pcard__cover", card);
      if (!media) return;
      card.addEventListener("mousemove", function (e) {
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5;
        var y = (e.clientY - r.top) / r.height - 0.5;
        media.style.transform = "translate3d(" + (x * 8).toFixed(2) + "px," + (y * 8).toFixed(2) + "px,0)";
      });
      card.addEventListener("mouseleave", function () {
        media.style.transform = "";
      });
    });
  }


  /* ================================================================
     fx v4：光标聚光 / 磁性按钮 / 点击涟漪
     ================================================================ */
  (function () {
    if (reduce) return;
    var fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

    /* 首屏光标聚光 */
    var hero = $(".hero");
    if (hero && fine) {
      hero.addEventListener("mousemove", function (e) {
        var r = hero.getBoundingClientRect();
        hero.style.setProperty("--fx-mx", ((e.clientX - r.left) / r.width * 100).toFixed(2) + "%");
        hero.style.setProperty("--fx-my", ((e.clientY - r.top) / r.height * 100).toFixed(2) + "%");
      });
    }

    /* 磁性按钮 */
    if (fine) {
      $$(".hero__btn, .hero__link, .mt__btn").forEach(function (btn) {
        btn.addEventListener("mousemove", function (e) {
          var r = btn.getBoundingClientRect();
          var dx = (e.clientX - (r.left + r.width / 2)) / r.width;
          var dy = (e.clientY - (r.top + r.height / 2)) / r.height;
          btn.style.setProperty("--fx-tx", (dx * 9).toFixed(2) + "px");
          btn.style.setProperty("--fx-ty", (dy * 7).toFixed(2) + "px");
        });
        btn.addEventListener("mouseleave", function () {
          btn.style.setProperty("--fx-tx", "0px");
          btn.style.setProperty("--fx-ty", "0px");
        });
      });
    }

    /* 点击涟漪 */
    $$(".hero__btn, .hero__link, .mt__btn, .next-page, .site-entry__btn").forEach(function (el) {
      el.addEventListener("click", function (e) {
        var r = el.getBoundingClientRect();
        var size = Math.max(r.width, r.height);
        var span = document.createElement("span");
        span.className = "fx-ripple";
        span.style.width = span.style.height = size + "px";
        span.style.left = (e.clientX - r.left) + "px";
        span.style.top = (e.clientY - r.top) + "px";
        el.appendChild(span);
        setTimeout(function () { span.remove(); }, 700);
      });
    });
  })();


  /* 照片堆：点击 / 触屏切换展开 */
  $$("[data-stack]").forEach(function (fig) {
    function toggle(e) {
      if (e) e.preventDefault();
      fig.classList.toggle("is-open");
    }
    fig.addEventListener("click", toggle);
    fig.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") toggle(e);
    });
  });




  /* ================================================================
     照片堆 v2：默认叠放 → 悬停扇开 → 指针所在那张翻到最前
     全部用内联样式驱动（含 important），避免层叠打架
     ================================================================ */
  $$("[data-stack]").forEach(function (fig) {
    var front = $(".stack__layer--front", fig);
    var left = $(".stack__layer--l", fig);
    var right = $(".stack__layer--r", fig);
    if (!front || !left || !right) return;
    var layers = [left, right, front];

    var BASE = {
      left:  "translate3d(-6px, 8px, 0) rotate(-3.4deg) scale(0.985)",
      right: "translate3d(6px, 5px, 0) rotate(2.8deg) scale(0.99)",
      front: "translate3d(0, 0, 0) rotate(0deg) scale(1)"
    };
    var FAN = {
      left:  "translate3d(-12%, 5%, 0) rotate(-7deg) scale(1)",
      right: "translate3d(26%, -3%, 0) rotate(8deg) scale(1)",
      front: "translate3d(0, -2%, 0) rotate(0.6deg) scale(1)"
    };
    var BACK = "translate3d(0, 5px, 0) rotate(-1.2deg) scale(0.955)";
    var TOP  = "translate3d(0, -12px, 0) rotate(0deg) scale(1.06)";

    var open = false, active = null;

    function put(layer, transform, z, extra) {
      layer.style.setProperty("transform", transform, "important");
      layer.style.setProperty("z-index", String(z), "important");
      layer.style.opacity = extra === "back" ? "0.9" : "1";
      layer.style.filter = extra === "back" ? "saturate(0.94)" : "none";
    }

    function render() {
      var key = { 0: "left", 1: "right", 2: "front" };
      layers.forEach(function (l, i) {
        var k = key[i];
        if (active === l) {
          put(l, TOP, 12);
        } else if (active) {
          put(l, BACK, i === 2 ? 3 : i + 1, "back");
        } else {
          put(l, open ? FAN[k] : BASE[k], i === 2 ? 3 : i + 1);
        }
      });
    }

    fig.addEventListener("pointerenter", function () { open = true; render(); });
    layers.forEach(function (l) {
      l.addEventListener("pointerenter", function () { active = l; render(); });
    });
    fig.addEventListener("pointerleave", function () {
      open = false; active = null; render();
    });

    /* 触屏：点一下扇开，再点某张翻到最前 */
    fig.addEventListener("click", function (e) {
      if (e.target.closest(".stack__layer")) {
        active = e.target.closest(".stack__layer");
        open = true;
      } else {
        open = !open;
        if (!open) active = null;
      }
      render();
    });
    fig.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        open = !open;
        if (!open) active = null;
        render();
      }
    });

    render();
  });

})();
