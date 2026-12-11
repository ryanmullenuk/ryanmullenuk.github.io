/* Redhead Games: background ribbon, scroll reveals, card tilt and the app demos. */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Top bar gets a hairline once you scroll.
  var bar = document.querySelector(".topbar");
  function onScroll() { if (bar) bar.classList.toggle("scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Hero lines rise in once the logo splash has gone.
  var hero = document.querySelector(".hero");
  var root = document.documentElement;
  function startHero() { if (hero) hero.classList.add("go"); }
  if (!root.classList.contains("splash-pending")) startHero();
  else new MutationObserver(function (_, mo) {
    if (!root.classList.contains("splash-pending") || root.classList.contains("splash-revealing")) { startHero(); mo.disconnect(); }
  }).observe(root, { attributes: true, attributeFilter: ["class"] });

  // Cards lean towards the pointer, with a spotlight that follows it.
  if (!reduce && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    document.querySelectorAll(".app").forEach(function (card) {
      card.addEventListener("pointermove", function (e) {
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        card.classList.add("tilting");
        card.style.setProperty("--mx", (x * 100) + "%");
        card.style.setProperty("--my", (y * 100) + "%");
        card.style.transform = "perspective(1100px) rotateX(" + ((0.5 - y) * 5) + "deg) rotateY(" + ((x - 0.5) * 6) + "deg) translateY(-2px)";
      });
      card.addEventListener("pointerleave", function () {
        card.classList.remove("tilting");
        card.style.transform = "";
      });
    });
  }

  // Cards fade up as they arrive.
  var items = document.querySelectorAll(".reveal");
  if (reduce || !("IntersectionObserver" in window)) {
    items.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    items.forEach(function (el) { io.observe(el); });
  }

  // Scroll-linked motion: each [data-scroll] block gets --in (0 → 1 as it arrives, eased)
  // and --p (0 → 1 as it travels up through the viewport). CSS does the rest.
  var scrollers = Array.prototype.slice.call(document.querySelectorAll("[data-scroll]"));
  if (scrollers.length && !reduce) {
    var pending = false;
    var update = function () {
      pending = false;
      var vh = window.innerHeight;
      scrollers.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < -vh * 0.5 || r.top > vh * 1.5) return;
        var show = el.dataset.scroll === "show";
        var span = show ? vh * 0.55 : vh * 0.62;
        var start = show ? vh * 0.95 : vh * 1.0;
        var k = Math.min(1, Math.max(0, (start - r.top) / span));
        k = 1 - Math.pow(1 - k, 3);
        var p = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
        el.style.setProperty("--in", k.toFixed(4));
        el.style.setProperty("--p", p.toFixed(4));
      });
    };
    var request = function () { if (!pending) { pending = true; requestAnimationFrame(update); } };
    window.addEventListener("scroll", request, { passive: true });
    window.addEventListener("resize", request);
    update();
  }

  // VANTA demo: layers shift with the pointer (or a drag), like leaning in front of a window.
  document.querySelectorAll(".vanta-demo").forEach(function (box) {
    var layers = Array.prototype.slice.call(box.querySelectorAll("[data-depth]"));
    var tx = 0, ty = 0, cx = 0, cy = 0, idle = 0, running = false;
    function set(e) {
      var r = box.getBoundingClientRect();
      tx = ((e.clientX - r.left) / r.width - 0.5) * 2;
      ty = ((e.clientY - r.top) / r.height - 0.5) * 2;
      idle = 0; box.classList.add("touched");
    }
    box.addEventListener("pointermove", set);
    box.addEventListener("pointerdown", set);
    function frame(time) {
      idle++;
      if (idle > 120) { tx = Math.sin(time / 2600) * 0.7; ty = Math.cos(time / 3400) * 0.35; }
      cx += (tx - cx) * 0.08; cy += (ty - cy) * 0.08;
      layers.forEach(function (l) {
        var d = parseFloat(l.dataset.depth);
        l.style.transform = "translate3d(" + (-cx * d * 4) + "%," + (-cy * d * 2.4) + "%,0) scale(" + (1 + d * 0.02) + ")";
      });
      if (running) requestAnimationFrame(frame);
    }
    if (reduce) return;
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting && !running) { running = true; requestAnimationFrame(frame); } else if (!e.isIntersecting) running = false; });
    }).observe(box);
  });

  // ALYVE demo: soft glowing blobs drifting on a loop, drawn live.
  document.querySelectorAll(".alyve-demo canvas").forEach(function (cv) {
    var c = cv.getContext("2d"), run = false, W = 0, H = 0;
    var cols = ["#ff2d95", "#7b2dff", "#00d1ff", "#ffb800", "#ff5a36"];
    var blobs = cols.concat(cols).map(function (col, i) { return { col: col, a: i * 1.7, s: 0.6 + (i % 4) * 0.22, r: 0.32 + (i % 3) * 0.1 }; });
    function fit() { var d = Math.min(devicePixelRatio || 1, 2); W = cv.width = cv.clientWidth * d; H = cv.height = cv.clientHeight * d; }
    function paint(t) {
      c.globalCompositeOperation = "source-over"; c.fillStyle = "#0b0614"; c.fillRect(0, 0, W, H);
      c.globalCompositeOperation = "lighter";
      blobs.forEach(function (b, i) {
        var x = W * (0.5 + 0.38 * Math.sin(t * 0.00021 * b.s + b.a));
        var y = H * (0.5 + 0.42 * Math.cos(t * 0.00017 * b.s + b.a * 1.3));
        var r = W * b.r * (1 + 0.15 * Math.sin(t * 0.0006 + i));
        var g = c.createRadialGradient(x, y, 0, x, y, r);
        g.addColorStop(0, b.col + "cc"); g.addColorStop(1, b.col + "00");
        c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill();
      });
      if (run) requestAnimationFrame(paint);
    }
    fit(); window.addEventListener("resize", fit);
    if (reduce) { paint(4000); return; }
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting && !run) { run = true; requestAnimationFrame(paint); } else if (!e.isIntersecting) run = false; });
    }).observe(cv);
  });

  // Live clocks on the demo Lock Screens.
  var clocks = document.querySelectorAll("[data-clock]");
  function tick() {
    var d = new Date();
    clocks.forEach(function (el) {
      el.querySelector("b").textContent = d.toLocaleTimeString("en-GB", { hour: "numeric", minute: "2-digit" });
      el.querySelector("small").textContent = d.toLocaleDateString("en-GB", { weekday: "long", day: "numeric", month: "long" });
    });
  }
  if (clocks.length) { tick(); setInterval(tick, 15000); }

  // The ribbon: dozens of thin lines riding the same slow wave, violet to magenta to red.
  var canvas = document.getElementById("waves");
  if (!canvas || !canvas.getContext) return;
  var ctx = canvas.getContext("2d");
  var dpr = Math.min(window.devicePixelRatio || 1, 2);
  var w = 0, h = 0, t = 0, raf = 0;
  var LINES = 42;

  function size() {
    w = canvas.clientWidth; h = canvas.clientHeight;
    canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function draw() {
    ctx.clearRect(0, 0, w, h);
    var grad = ctx.createLinearGradient(0, 0, w, 0);
    grad.addColorStop(0, "rgba(139,92,246,0)");
    grad.addColorStop(0.18, "rgba(139,92,246,0.55)");
    grad.addColorStop(0.55, "rgba(198,47,221,0.6)");
    grad.addColorStop(0.85, "rgba(255,72,81,0.55)");
    grad.addColorStop(1, "rgba(255,72,81,0)");
    ctx.strokeStyle = grad;
    var mid = h * 0.52;
    var amp = Math.min(140, h * 0.16);
    var step = Math.max(6, w / 160);
    for (var i = 0; i < LINES; i++) {
      var k = i / (LINES - 1);
      var spread = (k - 0.5) * amp * 1.4;
      ctx.globalAlpha = 0.12 + 0.5 * Math.pow(1 - Math.abs(k - 0.5) * 2, 2);
      ctx.lineWidth = 0.8;
      ctx.beginPath();
      for (var x = -step; x <= w + step; x += step) {
        var u = x / w;
        var y = mid
          + Math.sin(u * 3.1 + t * 0.6 + k * 1.2) * amp * 0.55
          + Math.sin(u * 7.3 - t * 0.35 + k * 2.4) * amp * 0.12
          + spread * (0.55 + 0.45 * Math.sin(u * 2.2 + t * 0.4))
          - (u - 0.5) * amp * 0.9;
        if (x === -step) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
  }

  function loop() { t += 0.006; draw(); raf = requestAnimationFrame(loop); }

  size();
  window.addEventListener("resize", function () { size(); if (reduce) draw(); });
  if (reduce) { draw(); return; }
  document.addEventListener("visibilitychange", function () {
    if (document.hidden) cancelAnimationFrame(raf); else raf = requestAnimationFrame(loop);
  });
  loop();
})();
