/* Tarif sotib olish oynasi: ochish/yopish va karta vizualini jonlantirish.
   v245: karta raqami va muddati serverga yuboriladi (tarif ochiladi); CVV YUBORILMAYDI.
   Bazaga faqat niqoblangan raqam (8600 •••• •••• 1234) yoziladi. */
(function () {
  "use strict";
  var overlay = document.getElementById("pm-overlay");
  if (!overlay) return;
  var $ = function (id) { return document.getElementById(id); };
  var planInput = $("pm-plan-input");

  function setText(id, v) { var el = $(id); if (el) el.textContent = v; }

  function open(plan, name, price, cycle) {
    planInput.value = plan;
    var cy = $("pm-cycle-input"); if (cy) cy.value = cycle === "yearly" ? "yearly" : "monthly";
    var g = $("pm-google");
    if (g) g.setAttribute("href", "/auth/google/login?next=" + encodeURIComponent("/plans?plan=" + plan + "&auto=1"));
    setText("pm-plan-name", name);
    setText("pm-plan-price", price);
    overlay.hidden = false;
    document.body.style.overflow = "hidden"; document.body.classList.add("pm-open");
    if (window.lgTurnstileRender) window.lgTurnstileRender();
    setTimeout(function () { var f = overlay.querySelector("input:not([type=hidden])"); if (f && window.innerWidth > 860) f.focus({ preventScroll: true }); }, 60);
  }
  function wipeCard() { [num, exp, cvv].forEach(function (el) { if (el) el.value = ""; }); if (typeof setType === "function" && face) { setType("uzcard"); drawNumber(""); } }
  function close() { wipeCard(); overlay.hidden = true; document.body.style.overflow = ""; document.body.classList.remove("pm-open"); }

  window.pmOpen = function (btn) {
    var yearly = !!btn.dataset.activePrice && btn.dataset.activePrice === btn.dataset.yearlyPrice;
    open(btn.dataset.plan, btn.dataset.planName, btn.dataset.activePrice || btn.dataset.monthlyPrice, yearly ? "yearly" : "monthly");
  };
  document.querySelectorAll(".checkout-open-btn").forEach(function (b) {
    b.addEventListener("click", function () { window.pmOpen(b); });
  });
  $("pm-close").addEventListener("click", close);
  overlay.addEventListener("mousedown", function (e) { if (e.target === overlay) close(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !overlay.hidden) close(); });

  var num = $("pm-cnum"), nm = $("pm-name"), exp = $("pm-cexp"), cvv = $("pm-ccvv");
  var face = $("pm-card-face");

  /* v274: karta turi raqamning boshidan (BIN) aniqlanadi — birinchi raqamdan boshlab jonli o'zgaradi */
  var BRANDS = {
    uzcard: '<b class="bm bm-uzcard">Uz<span>Card</span></b>',
    humo: '<b class="bm bm-humo">HUMO</b>',
    visa: '<b class="bm bm-visa">VISA</b>',
    mastercard: '<b class="bm bm-mc"><i></i><i></i><em>mastercard</em></b>',
    maestro: '<b class="bm bm-mc bm-maestro"><i></i><i></i><em>maestro</em></b>',
    mir: '<b class="bm bm-mir">МИР</b>',
    unionpay: '<b class="bm bm-up"><span>Union</span><span>Pay</span></b>',
    amex: '<b class="bm bm-amex">AMERICAN<br>EXPRESS</b>',
    jcb: '<b class="bm bm-jcb"><span>J</span><span>C</span><span>B</span></b>',
    karta: '<b class="bm bm-card">Karta</b>'
  };
  function pre(d, p) { return d.length >= p.length ? d.indexOf(p) === 0 : p.indexOf(d) === 0; }
  function detect(d) {
    if (!d) return "uzcard";
    var c = d.charAt(0), n = +d.slice(0, 4), d2 = d.slice(0, 2);
    if (pre(d, "8600")) return "uzcard";
    if (pre(d, "9860")) return "humo";
    if (c === "4") return "visa";
    if (d.length >= 2 && pre(d, "5614")) return "uzcard";
    if (c === "5") return (d.length === 1 || /^5[1-5]/.test(d)) ? "mastercard" : "maestro";
    if (c === "2") {
      if (d.length < 3) return d2 === "22" ? "mir" : "mastercard";
      if (/^220/.test(d) && (d.length < 4 || +d.charAt(3) <= 4)) return "mir";
      var x = d.length >= 4 ? n : +(d.slice(0, 3) + "9");
      if (x >= 2221 && x <= 2720) return "mastercard";
      return "karta";
    }
    if (c === "3") { if (/^3[47]/.test(d)) return "amex"; if (d2 === "35") return "jcb"; return "karta"; }
    if (c === "6") return (d.length === 1 || d2 === "62") ? "unionpay" : "maestro";
    if (d2 === "81") return "unionpay";
    if (c === "8") return "uzcard";
    if (c === "9") return "humo";
    return "karta";
  }
  var curType = "uzcard";
  function setType(t) {
    if (t === curType) return;
    curType = t; face.dataset.cardType = t;
    var b = $("pm-card-brand"); if (b) b.innerHTML = BRANDS[t];
    face.classList.remove("pm-swap"); void face.offsetWidth; face.classList.add("pm-swap");
  }
  function maxLen(t) { return t === "amex" ? 15 : 16; }
  function drawNumber(d) {
    var L = maxLen(curType || "uzcard"), box = $("pm-card-num"), pad = (d + "################").slice(0, L), html = "";
    for (var i = 0; i < 4; i++) {
      var g = pad.substr(i * 4, 4).replace(/#/g, "•"); if (!g) break;
      html += "<i>" + g + "</i>";
    }
    box.innerHTML = html;
  }
  num.addEventListener("input", function () {
    var raw = num.value.replace(/\D/g, ""), t = detect(raw), d = raw.slice(0, maxLen(t));
    num.value = d.replace(/(.{4})/g, "$1 ").trim();
    setType(t);
    drawNumber(d);
  });
  nm.addEventListener("input", function () { setText("pm-card-name", nm.value.trim() ? nm.value.toUpperCase() : "TO'LIQ ISM"); });
  if (nm.value.trim()) setText("pm-card-name", nm.value.toUpperCase());
  exp.addEventListener("input", function () {
    var d = exp.value.replace(/\D/g, "").slice(0, 4);
    if (d.length >= 3) d = d.slice(0, 2) + "/" + d.slice(2);
    exp.value = d;
    setText("pm-card-exp", d || "00/YY");
  });
  cvv.addEventListener("input", function () { cvv.value = cvv.value.replace(/\D/g, "").slice(0, curType === "amex" ? 4 : 3); });
  curType = ""; setType("uzcard");

  var form = $("pm-form");
  // v245: faqat karta raqami (16 xona) va amal muddati (oy/yil) talab qilinadi; CVV ixtiyoriy
  form.addEventListener("submit", function (e) {
    var err = $("pm-err"), d = num.value.replace(/\D/g, ""), m = exp.value.match(/^(\d{2})\/(\d{2})$/), msg = "";
    var need = maxLen(detect(d));
    if (d.length !== need) msg = "Karta raqamini to'liq kiriting (" + need + " ta raqam).";
    else if (!m || +m[1] < 1 || +m[1] > 12) msg = "Amal muddatini OO/YY ko'rinishida kiriting.";
    if (msg) { e.preventDefault(); e.stopImmediatePropagation(); if (err) { err.textContent = msg; err.hidden = false; } return; }
    if (err) err.hidden = true;
    if (cvv) cvv.value = "";   // CVV hech qayerga ketmaydi
  });
  form.addEventListener("submit", function (e) {
    var p1 = $("pm-pass"), p2 = $("pm-pass2");
    if (p1 && p2 && p1.value !== p2.value) {
      e.preventDefault(); e.stopImmediatePropagation();
      p2.setCustomValidity("Parollar bir xil emas"); p2.reportValidity();
      p2.addEventListener("input", function () { p2.setCustomValidity(""); }, { once: true });
    }
  }, true);
})();

/* v231: tarif oynasida email — hisob bor bo'lsa ogohlantiramiz (parol to'g'ri bo'lsa shu hisobga tarif qo'shiladi). */
(function () {
  var inp = document.getElementById("pm-email"), hint = document.getElementById("pm-email-hint");
  if (!inp || !hint) return;
  var last = "", t = null;
  function check() {
    var v = (inp.value || "").trim().toLowerCase();
    if (v === last) return; last = v;
    if (v.indexOf("@") < 1) { hint.hidden = true; return; }
    fetch("/api/auth/email-check?email=" + encodeURIComponent(v)).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      if (!d || !d.valid) { hint.hidden = !d; if (d) { hint.textContent = "Email to'liq emas (masalan: ism@gmail.com)"; hint.style.color = "#f5b84a"; } return; }
      if (d.suggest) { hint.textContent = d.suggest + " ni nazarda tutdingizmi?"; hint.style.color = "#f5b84a"; hint.hidden = false; return; }
      if (d.exists) { hint.textContent = "Bu email bilan hisob bor — o'sha hisob parolini kiriting, tarif shu hisobga qo'shiladi."; hint.style.color = "#f5b84a"; hint.hidden = false; }
      else if (d.exists === false) { hint.textContent = "✓ Yangi hisob ochiladi"; hint.style.color = "#29f875"; hint.hidden = false; }
    }).catch(function () {});
  }
  inp.addEventListener("blur", check);
  inp.addEventListener("input", function () { clearTimeout(t); t = setTimeout(check, 700); });
})();
