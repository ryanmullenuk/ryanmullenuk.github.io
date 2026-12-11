/* Flowing line-ribbon background, scroll reveals and the top bar edge. */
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
