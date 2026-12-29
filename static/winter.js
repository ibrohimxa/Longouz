/* LongoUZ — qishki bezak: qor yog'ishi, kartalardagi qor qirralari, manzara (v277).
   Matn yo'q — faqat bezak. O'chirish: LZ_WINTER=0 (server) yoki qor tugmasi (faqat yog'ayotgan qor). */
(function () {
  "use strict";
  var d = document, H = d.documentElement, B = d.body;
  if (!B || d.querySelector(".wn-bg")) return;
  var REDUCED = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function mk(cls, tag) { var e = d.createElement(tag || "wn-i"); e.className = cls; e.setAttribute("aria-hidden", "true"); return e; }
  function all(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }

  /* ---- fon ---- */
  var bg = mk("wn-bg", "div"), cb = mk("", "canvas"), cf = mk("wn-front", "canvas");
  bg.appendChild(cb); B.insertBefore(bg, B.firstChild); B.appendChild(cf);

  /* ---- qor qirralari ---- */
  function host(el) { el.classList.add("wn-host"); if (getComputedStyle(el).position === "static") el.style.position = "relative"; }
  function cap(el, cls) {
    if (el.getAttribute("data-wn")) return;
    el.setAttribute("data-wn", "1"); host(el); el.appendChild(mk(cls));
  }
  var FULL = ".hm-live-card";
  var BIG = ".dash-hero,.au-log,.au-card,.wn-banner,.hm-plan,.ft-card,.app-topbar,.app-sidebar,.quiz-question-card,.rp-stage,.dash-panel,.balance-topup-card,.plan-card,.dash-full,.quiz-status-card,.onboarding-card,.nz-card,.lg-card,.sp-hero";
  var SMALL = ".lz-ss-card,.dash-kpi,.dash-card,.hm-step,.hm-feat,.hm-cert,.f215-card,.pf-card,.stat-card,.balance-history-card,.f215-stat,.subject-select-card,.drill-card,.mode-card,.hm-ai-card,.sp-card";
  function decorate(root) {
    all(FULL, root).forEach(function (e) { cap(e, "wn-capf"); });
    all(BIG, root).forEach(function (e) { cap(e, "wn-cap"); });
    all(SMALL, root).forEach(function (e) {
      if (getComputedStyle(e).overflow === "hidden") e.classList.add("wn-ov");
      cap(e, "wn-cap s");
    });
    all(".lz-ss-card", root).forEach(function (e, i) { if (!e.querySelector(".wn-bars")) e.insertBefore(mk("wn-bars " + ["g", "b", "y"][i % 3]), e.firstChild.nextSibling); });
  }
  decorate(d);

  /* ---- manzara ---- */
  var LAMPS = [[57, 192, 1], [32, 243], [24, 275], [57, 290], [22, 319], [10, 387], [84, 409]];
  function scene() {
    var s = mk("wn-scene", "div"), l = mk("l");
    s.appendChild(mk("c")); s.appendChild(mk("m")); s.appendChild(l); s.appendChild(mk("r"));
    LAMPS.forEach(function (p, i) {
      var b = mk("wn-lamp" + (p[2] ? " st" : ""), "b");
      b.style.left = (p[0] / 480 * 100).toFixed(2) + "%"; b.style.top = (p[1] / 622 * 100).toFixed(2) + "%"; b.style.animationDelay = (-i * .47) + "s";
      l.appendChild(b);
    });
    return s;
  }
  function pines() { B.appendChild(mk("wn-pine pl")); B.appendChild(mk("wn-pine pr")); if (getComputedStyle(B).position === "static") B.style.position = "relative"; }
  var hero = d.querySelector(".hm-hero"), au = d.querySelector(".au-main"), content = d.querySelector(".app-content");
  if (hero) {
    hero.insertBefore(scene(), hero.firstChild); pines();
    var fin = d.querySelector(".hm-final"); if (fin) fin.appendChild(scene());
  } else if (au) {
    au.insertBefore(mk("wn-sp snow", "div"), au.firstChild);
    var t = mk("wn-sp tree", "div"); t.appendChild(mk("wn-lamp st", "b")); au.insertBefore(t, au.firstChild);
    au.insertBefore(scene(), au.firstChild); pines();
  } else if (content) {
    all(".app-topbar", content).forEach(function (tb) {
      tb.appendChild(mk("wn-gift"));
      if (tb.children.length <= 3) tb.appendChild(mk("wn-book"));   /* o'ng tomonida tugma bo'lsa — joy bermaymiz */
    });
    if (!B.classList.contains("repetitor-fullpage")) { var f = mk("wn-foot", "div"); f.appendChild(scene()); f.appendChild(mk("wn-sp snow", "div")); content.appendChild(f); }
  } else if (!B.classList.contains("quiz-page")) {
    var m = d.querySelector("main");
    if (m) { m.classList.add("wn-pad"); var ft = d.querySelector(".site-footer"); if (ft) ft.appendChild(scene()); if (d.querySelector(".site-header")) pines(); }
  }
  var sf = d.querySelector(".site-footer"); if (sf) sf.appendChild(mk("wn-strip"));

  /* JS keyinroq chizadigan kartalar (test tanlash, tahlil...) */
  if (window.MutationObserver && content) {
    var tm = null;
    new MutationObserver(function () { clearTimeout(tm); tm = setTimeout(function () { decorate(content); }, 120); }).observe(content, { childList: true, subtree: true });
  }

  /* ---- yog'ayotgan qor ---- */
  var KEY = "longouz_snow", on = true;
  try { on = localStorage.getItem(KEY) !== "0"; } catch (e) {}
  var W = 0, HH = 0, dpr = 1, back = [], front = [], raf = 0, last = 0, wind = 0, sprites = {};
  function light() { return H.getAttribute("data-theme") === "light"; }
  function sprite(kind, size) {
    var k = kind + size + (light() ? "l" : "n"); if (sprites[k]) return sprites[k];
    var c = d.createElement("canvas"), p = Math.ceil(size * dpr) + 6; c.width = c.height = p;
    var x = c.getContext("2d"), r = size * dpr / 2; x.translate(p / 2, p / 2);
    var col = light() ? (kind ? "#5fa3d8" : "#ffffff") : (kind ? "#cfe0ff" : "#f4f8ff");
    if (!kind) {
      var g = x.createRadialGradient(0, 0, 0, 0, 0, r); g.addColorStop(0, col); g.addColorStop(.55, col); g.addColorStop(1, light() ? "rgba(140,185,225,0)" : "rgba(220,232,255,0)");
      x.fillStyle = g; x.beginPath(); x.arc(0, 0, r, 0, 7); x.fill();
      if (light()) { x.strokeStyle = "rgba(95,150,200,.55)"; x.lineWidth = Math.max(.6, dpr * .6); x.beginPath(); x.arc(0, 0, r * .72, 0, 7); x.stroke(); }
    } else {
      x.strokeStyle = col; x.lineCap = "round"; x.lineWidth = Math.max(1, r * .13);
      for (var i = 0; i < 6; i++) {
        x.save(); x.rotate(i * Math.PI / 3); x.beginPath(); x.moveTo(0, 0); x.lineTo(0, -r * .95);
        [.42, .68].forEach(function (q, n) { var s = r * (n ? .2 : .28); x.moveTo(0, -r * q); x.lineTo(-s, -r * q - s); x.moveTo(0, -r * q); x.lineTo(s, -r * q - s); });
        x.stroke(); x.restore();
      }
    }
    return (sprites[k] = c);
  }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function flake(isFront, anywhere) {
    var star = Math.random() < (isFront ? .5 : .16), size = isFront ? Math.round(rnd(star ? 16 : 6, star ? 26 : 10)) : Math.round(star ? rnd(12, 30) : rnd(3, 7));
    return { k: star ? 1 : 0, s: size, x: rnd(-20, W + 20), y: anywhere ? rnd(-20, HH) : rnd(-60, -20), v: isFront ? rnd(38, 70) : rnd(14, 26) + size * .9, a: isFront ? rnd(.22, .42) : rnd(.45, .95), p: rnd(0, 6.28), w: rnd(.35, 1.1), amp: rnd(6, 22), r: rnd(0, 6.28), rv: rnd(-.6, .6) };
  }
  function size() {
    W = window.innerWidth; HH = window.innerHeight; dpr = Math.min(window.devicePixelRatio || 1, W < 700 ? 1.5 : 1.75); sprites = {};
    [cb, cf].forEach(function (c) { c.width = Math.round(W * dpr); c.height = Math.round(HH * dpr); });
    var area = W * HH, nb = Math.max(34, Math.min(130, Math.round(area / 12500))), nf = B.classList.contains("quiz-page") ? 0 : (W < 700 ? 4 : 10);
    if (B.classList.contains("quiz-page")) nb = Math.round(nb * .5);
    while (back.length < nb) back.push(flake(false, true)); back.length = nb;
    while (front.length < nf) front.push(flake(true, true)); front.length = nf;
  }
  function draw(c, arr, dt, isFront) {
    var x = c.getContext("2d"); x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, c.width, c.height);
    for (var i = 0; i < arr.length; i++) {
      var f = arr[i]; f.p += dt * f.w; f.y += f.v * dt; f.x += (Math.sin(f.p) * f.amp + wind * (f.s / 8)) * dt; f.r += f.rv * dt;
      if (f.y > HH + 30 || f.x < -60 || f.x > W + 60) { arr[i] = f = flake(isFront, false); }
      var im = sprite(f.k, f.s); x.globalAlpha = f.a;
      if (f.k) { x.setTransform(Math.cos(f.r), Math.sin(f.r), -Math.sin(f.r), Math.cos(f.r), f.x * dpr, f.y * dpr); x.drawImage(im, -im.width / 2, -im.height / 2); x.setTransform(1, 0, 0, 1, 0, 0); }
      else x.drawImage(im, f.x * dpr - im.width / 2, f.y * dpr - im.height / 2);
    }
  }
  function tick(ts) {
    raf = requestAnimationFrame(tick);
    if (last && ts - last < 24) return;                     /* ~40 kadr: telefon batareyasini tejaydi */
    var dt = Math.min(.06, last ? (ts - last) / 1000 : .016); last = ts; wind = Math.sin(ts / 9000) * 9;
    draw(cb, back, dt, false); if (front.length) draw(cf, front, dt, true);
  }
  function stop() { cancelAnimationFrame(raf); raf = 0; last = 0; }
  function start() {
    H.classList.toggle("wn-off", !on);
    stop();
    if (!on) { [cb, cf].forEach(function (c) { c.getContext("2d").clearRect(0, 0, c.width, c.height); }); return; }
    if (REDUCED) { draw(cb, back, 0, false); return; }
    raf = requestAnimationFrame(tick);
  }
  size(); start();
  var rt = null, lw = W;
  window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () { if (Math.abs(window.innerWidth - lw) > 2 || window.innerHeight > HH) { lw = window.innerWidth; size(); if (REDUCED && on) draw(cb, back, 0, false); } }, 180); });
  d.addEventListener("visibilitychange", function () { if (d.hidden) stop(); else start(); });
  new MutationObserver(function () { sprites = {}; }).observe(H, { attributes: true, attributeFilter: ["data-theme"] });
  all("[data-wn-toggle]").forEach(function (b) {
    b.setAttribute("aria-pressed", String(on));
    b.addEventListener("click", function () { on = !on; try { localStorage.setItem(KEY, on ? "1" : "0"); } catch (e) {} all("[data-wn-toggle]").forEach(function (q) { q.setAttribute("aria-pressed", String(on)); }); start(); });
  });
})();
