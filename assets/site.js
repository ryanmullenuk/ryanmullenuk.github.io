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
    grad.addColorStop(0, "rgba(168,6,15,0)");
    grad.addColorStop(0.18, "rgba(168,6,15,0.6)");
    grad.addColorStop(0.55, "rgba(232,20,28,0.6)");
    grad.addColorStop(0.85, "rgba(255,43,43,0.55)");
    grad.addColorStop(1, "rgba(255,43,43,0)");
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

/* Live screens: Noir Market's title (falling powder, flickering neon), Aztlan Isle's title
   (drifting pollen), MeetCost's running timer and ALYVE WALL's Aurora wallpaper on the Mac.
   Each one only animates while it is on screen. */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var TAU = Math.PI * 2;
  function rand(a, b) { return a + Math.random() * (b - a); }

  // Runs fn(dt, t) every frame while el is visible.
  function whileVisible(el, fn, setup) {
    var raf = 0, last = 0, on = false;
    function frame(now) {
      var dt = Math.min(0.05, last ? (now - last) / 1000 : 0.016);
      last = now;
      fn(dt, now / 1000);
      raf = requestAnimationFrame(frame);
    }
    if (setup) setup();
    if (reduce) { fn(0, 0); return; }
    new IntersectionObserver(function (es) {
      var vis = es[0].isIntersecting;
      if (vis && !on) { on = true; last = 0; raf = requestAnimationFrame(frame); }
      else if (!vis && on) { on = false; cancelAnimationFrame(raf); }
    }, { rootMargin: "100px" }).observe(el);
  }

  function fit(cv) {
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var w = cv.clientWidth, h = cv.clientHeight;
    if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) {
      cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
    }
    return { w: w, h: h, dpr: dpr };
  }

  function sprite(stops) {
    var c = document.createElement("canvas"); c.width = c.height = 32;
    var x = c.getContext("2d"), g = x.createRadialGradient(16, 16, 0, 16, 16, 16);
    stops.forEach(function (s) { g.addColorStop(s[0], s[1]); });
    x.fillStyle = g; x.fillRect(0, 0, 32, 32);
    return c;
  }

  // ---- Noir Market: powder falling, and the neon signs flickering the way they do in the game.
  var flake = sprite([[0, "rgba(255,255,255,1)"], [0.35, "rgba(255,255,255,.7)"], [1, "rgba(255,255,255,0)"]]);
  document.querySelectorAll(".noir-live").forEach(function (screen) {
    var cv = screen.querySelector("canvas"), ctx = cv.getContext("2d"), flakes = [], box;
    function spawn(top) {
      var near = Math.random();
      return { x: Math.random(), y: top ? -0.02 : Math.random(), r: 0.4 + near * 1.6, v: 0.012 + near * 0.03,
               sway: rand(0.3, 1.2), ph: rand(0, TAU), a: 0.25 + near * 0.6, soft: Math.random() < 0.18 };
    }
    for (var i = 0; i < 90; i++) flakes.push(spawn(false));
    whileVisible(screen, function (dt, t) {
      box = fit(cv);
      var k = box.w / 300;
      ctx.setTransform(box.dpr, 0, 0, box.dpr, 0, 0);
      ctx.clearRect(0, 0, box.w, box.h);
      flakes.forEach(function (f, i) {
        f.y += f.v * dt * 0.6;
        f.x += Math.sin(t * f.sway + f.ph) * 0.004 * dt;
        if (f.y > 1.02) flakes[i] = f = spawn(true);
        var s = (f.soft ? f.r * 3.5 : f.r * 1.6) * k;
        ctx.globalAlpha = f.soft ? f.a * 0.25 : f.a;
        ctx.drawImage(flake, f.x * box.w - s, f.y * box.h - s, s * 2, s * 2);
      });
      ctx.globalAlpha = 1;
    });
    if (reduce) return;

    // A sign "off" is a veil over it; a flicker is a quick stutter of veils.
    function stutter(el, steps, done) {
      var i = 0;
      (function next() {
        if (i >= steps.length) { if (done) done(); return; }
        el.style.opacity = steps[i][0];
        setTimeout(next, steps[i++][1]);
      })();
    }
    var noir = screen.querySelector(".nl-noir"), market = screen.querySelector(".nl-market"), e = screen.querySelector(".nl-e");
    function flick() { return [[0.85, rand(40, 80)], [0.1, rand(50, 110)], [0.8, rand(40, 70)], [0, rand(60, 120)], [0.55, rand(30, 60)], [0, 0]]; }
    function loop(el, min, max) { setTimeout(function () { stutter(el, flick(), function () { loop(el, min, max); }); }, rand(min, max) * 1000); }
    // The signs hang dark for a beat, NOIR strikes on, then MARKET below it.
    noir.style.opacity = market.style.opacity = 0.9;
    var lit = false;
    new IntersectionObserver(function (es, ob) {
      if (!es[0].isIntersecting || lit) return;
      lit = true; ob.disconnect();
      setTimeout(function () { stutter(noir, [[0.3, 70], [0.9, 90], [0.15, 60], [0.8, 120], [0, 0]], function () { loop(noir, 9, 18); }); }, 700);
      setTimeout(function () { stutter(market, [[0.4, 60], [0.9, 110], [0.2, 70], [0.85, 90], [0, 0]], function () { loop(market, 3, 8); }); }, 2000);
      // One tired letter misbehaves on its own.
      (function tired() {
        setTimeout(function () {
          stutter(e, [[0.8, rand(60, 120)], [0.2, rand(40, 90)], [0.85, rand(200, 1100)], [0, 0]], tired);
        }, rand(2, 6) * 1000);
      })();
    }).observe(screen);
  });

  // ---- Aztlan Isle: golden pollen drifting on a breeze, mostly around the islanders and leaves.
  var soft = sprite([[0, "rgba(255,240,170,1)"], [0.3, "rgba(252,218,120,.6)"], [1, "rgba(240,200,90,0)"]]);
  var crisp = sprite([[0, "rgba(255,252,225,1)"], [0.25, "rgba(255,228,140,.95)"], [0.55, "rgba(240,196,80,.3)"], [1, "rgba(240,196,80,0)"]]);
  document.querySelectorAll(".aztlan-live").forEach(function (screen) {
    var cv = screen.querySelector("canvas"), ctx = cv.getContext("2d"), motes = [];
    function spawn(age) {
      var roll = Math.random(), x, y;
      if (roll < 0.3) { x = rand(0.18, 0.8); y = rand(0.5, 0.8); }
      else if (roll < 0.65) { x = Math.random(); y = rand(0.7, 1); }
      else if (roll < 0.88) { x = Math.random() < 0.5 ? rand(0, 0.16) : rand(0.84, 1); y = rand(0.05, 0.9); }
      else { x = Math.random(); y = rand(0.35, 0.9); }
      var isSoft = Math.random() < 0.45, near = isSoft ? 1 : rand(0.55, 1);
      return { x: x, y: y, vx: rand(6, 16) * near, vy: rand(-7, -2) * near, ph: rand(0, TAU), sway: rand(0.4, 1.1),
               size: isSoft ? rand(6, 12) : rand(2.6, 5), soft: isSoft, age: age * 8, life: rand(6, 11), glint: 0 };
    }
    for (var i = 0; i < 40; i++) motes.push(spawn(Math.random()));
    whileVisible(screen, function (dt, t) {
      var box = fit(cv), k = box.w / 400;
      ctx.setTransform(box.dpr, 0, 0, box.dpr, 0, 0);
      ctx.clearRect(0, 0, box.w, box.h);
      var gust = 1 + 0.6 * Math.sin(t * 0.35) * Math.sin(t * 0.13 + 1);
      motes.forEach(function (m, i) {
        m.age += dt;
        if (m.age > m.life || m.x > 1.05 || m.y < -0.05) motes[i] = m = spawn(0);
        m.x += (m.vx * gust + Math.sin(t * m.sway + m.ph) * 6) * dt / 400;
        m.y += (m.vy + Math.cos(t * m.sway * 1.3 + m.ph) * 4) * dt / 870;
        if (m.glint <= 0 && Math.random() < dt * 0.05) m.glint = 1;
        m.glint = Math.max(0, m.glint - dt * 1.6);
        var life = m.age / m.life, fade = Math.min(1, 1.6 * Math.sin(Math.PI * Math.min(1, Math.max(0, life))));
        var a = fade * (m.soft ? 0.55 : 0.95) * (1 + m.glint * 0.8);
        if (a <= 0.01) return;
        var s = m.size * (1 + m.glint * 0.5) * k;
        ctx.globalAlpha = Math.min(1, a);
        ctx.drawImage(m.soft ? soft : crisp, m.x * box.w - s, m.y * box.h - s, s * 2, s * 2);
      });
      ctx.globalAlpha = 1;
    });
  });

  // ---- MeetCost: a quarterly planning meeting, face to face, at £27.26 a minute.
  document.querySelectorAll(".meetcost-live").forEach(function (screen) {
    var el = screen.querySelector("[data-mc=el]"), cost = screen.querySelector("[data-mc=cost]");
    var start = 31 * 60 + 17, perSec = 27.26 / 60, base = 853.01, t0 = performance.now();
    function pad(n) { return (n < 10 ? "0" : "") + n; }
    function paint() {
      var s = ((performance.now() - t0) / 1000) % 150; // loops well before the £1,000 milestone
      var secs = Math.floor(start + s);
      el.textContent = pad(Math.floor(secs / 3600)) + ":" + pad(Math.floor(secs / 60) % 60) + ":" + pad(secs % 60);
      cost.textContent = "£" + (base + s * perSec).toLocaleString("en-GB", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }
    paint();
    if (reduce) return;
    var timer = 0;
    new IntersectionObserver(function (es) {
      clearInterval(timer);
      if (es[0].isIntersecting) timer = setInterval(paint, 90);
    }).observe(screen);
  });

  // ---- ALYVE WALL: the Aurora style, ported from the app's renderer. Curtains of light are
  // drawn small and scaled up (naturally soft), with crisp twinkling stars over the top.
  function mulberry(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function rgba(c, a) { return "rgba(" + c[0] + "," + c[1] + "," + c[2] + "," + Math.max(0, Math.min(1, a)).toFixed(3) + ")"; }
  function lighter(c, f) { return c.map(function (v) { return Math.round(v + (255 - v) * f); }); }
  var BASE = [5, 10, 31], RIBBONS = [[29, 233, 182], [124, 77, 255], [0, 176, 255]], I = 0.85, LOOP = 26;
  document.querySelectorAll(".alyve-mac").forEach(function (screen) {
    var cv = screen.querySelector("canvas"), ctx = cv.getContext("2d");
    var soft = document.createElement("canvas"), lw = 256, lh = 160;
    soft.width = lw; soft.height = lh;
    var sx = soft.getContext("2d");
    var r = mulberry(0xA0A0), ribbons = RIBBONS.map(function (col, i) {
      return { col: col, hi: lighter(col, 0.2), baseY: lh * (0.28 + 0.13 * i + (r() * 0.08 - 0.04)), amp: lh * (0.035 + r() * 0.035),
               k1: 1 + Math.floor(r() * 2), k2: 1 + Math.floor(r() * 2), f1: 0.8 + r() * 0.8, f2: 2 + r() * 1.5,
               p1: r() * TAU, p2: r() * TAU, p3: r() * TAU, p4: r() * TAU };
    });
    var r2 = mulberry(0x7111), stars = [];
    for (var i = 0; i < 100; i++) stars.push({ x: r2(), y: r2() * 0.6, k: 1 + Math.floor(r2() * 3), ph: r2() * TAU, a: 0.3 + r2() * 0.6, s: 0.8 + r2() * 1.4 });
    var bg = sx.createLinearGradient(0, 0, 0, lh);
    bg.addColorStop(0, rgba(BASE.map(function (v) { return Math.round(v * 0.12); }), 1));
    bg.addColorStop(1, rgba([Math.round(BASE[0] * 0.35 * 0.92 + 0 * 0.08), Math.round(BASE[1] * 0.35 * 0.92 + 176 * 0.08), Math.round(BASE[2] * 0.35 * 0.92 + 255 * 0.08)], 1));
    var steps = 110, dx = lw / steps;
    whileVisible(screen, function (dt, t) {
      var p = (t % LOOP) / LOOP;
      sx.globalCompositeOperation = "source-over";
      sx.fillStyle = bg; sx.fillRect(0, 0, lw, lh);
      sx.globalCompositeOperation = "lighter";
      ribbons.forEach(function (rb) {
        for (var s = 0; s <= steps; s++) {
          var x = s * dx, xn = x / lw;
          var y = rb.baseY + rb.amp * Math.sin(TAU * (xn * rb.f1 + rb.k1 * p) + rb.p1) + rb.amp * 0.5 * Math.sin(TAU * (xn * rb.f2 - rb.k2 * p) + rb.p2);
          var height = lh * (0.16 + 0.14 * (0.5 + 0.5 * Math.sin(TAU * (xn * 2.5 + rb.k1 * p) + rb.p3)));
          var bright = (0.35 + 0.65 * (0.5 + 0.5 * Math.sin(TAU * (xn * 3.7 - rb.k2 * p) + rb.p4))) * I * 0.75;
          var below = lh * 0.07, top = y - height;
          var g = sx.createLinearGradient(0, top, 0, y + below);
          g.addColorStop(0, rgba(rb.col, 0)); g.addColorStop(0.55, rgba(rb.col, bright * 0.45));
          g.addColorStop(0.8, rgba(rb.hi, bright)); g.addColorStop(0.9, rgba(rb.col, bright * 0.25)); g.addColorStop(1, rgba(rb.col, 0));
          sx.fillStyle = g;
          sx.fillRect(x, top, dx * 1.8, height + below);
        }
      });
      var box = fit(cv);
      ctx.setTransform(box.dpr, 0, 0, box.dpr, 0, 0);
      ctx.imageSmoothingQuality = "high";
      ctx.drawImage(soft, 0, 0, box.w, box.h);
      var u = Math.min(box.w, box.h) / 1000;
      ctx.fillStyle = "#fff";
      stars.forEach(function (st) {
        ctx.globalAlpha = (0.3 + 0.7 * (0.5 + 0.5 * Math.sin(TAU * st.k * p + st.ph))) * st.a * I;
        ctx.beginPath(); ctx.arc(st.x * box.w, st.y * box.h, Math.max(0.5, u * st.s), 0, TAU); ctx.fill();
      });
      ctx.globalAlpha = 1;
    });
  });

  // The Mac menu-bar clock.
  var short = document.querySelectorAll("[data-clock-short]");
  function tick() {
    var d = new Date();
    short.forEach(function (el) { el.textContent = d.toLocaleDateString("en-GB", { weekday: "short" }) + " " + d.toLocaleTimeString("en-GB", { hour: "numeric", minute: "2-digit" }); });
  }
  if (short.length) { tick(); setInterval(tick, 15000); }
})();

/* ThinkSync: replay the opening over the week screen every ten seconds while it's on screen. */
(function () {
  "use strict";
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  document.querySelectorAll(".thinksync-live").forEach(function (el) {
    var timer = 0;
    var sp = el.querySelector(".ts-splash"), dot = el.querySelector(".ts-word b");
    function play() {
      el.classList.remove("ts-on"); void el.offsetWidth;
      // Where today's card should land: the full stop after "thinksync".
      if (sp && dot) {
        var a = sp.getBoundingClientRect(), d = dot.getBoundingClientRect(), k = sp.offsetWidth / (a.width || 1);
        sp.style.setProperty("--dx", (d.left + d.width / 2 - a.left - a.width / 2) * k + "px");
        sp.style.setProperty("--dy", (d.top + d.height / 2 - a.top - a.height / 2) * k + "px");
      }
      el.classList.add("ts-on");
    }
    new IntersectionObserver(function (es) {
      clearInterval(timer);
      if (es[0].isIntersecting) { play(); timer = setInterval(play, 10500); }
    }, { threshold: 0.3 }).observe(el);
  });
})();
