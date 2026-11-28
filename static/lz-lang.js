/* v275: LongoUZ til tizimi (brauzer qismi).
   1) Til tanlagich (UZ · ЎЗ · RU · EN · TR) — /lang/<til> orqali cookie o'rnatiladi.
   2) Sahifada JS orqali keyin paydo bo'ladigan o'zbekcha matnlarni (bazadan kelgan mavzu nomlari, xabarlar)
      tanlangan tilga o'giradi: avval lug'at, keyin server (/api/i18n/fill). Kirill — joyida transliteratsiya. */
(function () {
  "use strict";
  var LANGS = ["uz", "uzc", "ru", "en", "tr"];
  var m = document.cookie.match(/(?:^|;\s*)lz_ln=([a-z]+)/);
  var lang = m && LANGS.indexOf(m[1]) >= 0 ? m[1] : "uz";
  var V = (document.currentScript && (document.currentScript.src.split("v=")[1] || "")) || "1";
  document.documentElement.setAttribute("data-lz-lang", lang);

  /* ---------------- til tanlagich ---------------- */
  var NAMES = { uz: ["O'zbekcha", "UZ"], uzc: ["Ўзбекча", "ЎЗ"], ru: ["Русский", "RU"], en: ["English", "EN"], tr: ["Türkçe", "TR"] };

  function switcherHTML() {
    var cur = NAMES[lang];
    var h = '<button type="button" class="lzl-btn" aria-haspopup="true" aria-expanded="false" aria-label="Til · Тил · Язык · Language · Dil">' +
      '<span class="lzl-flag lzl-f-' + lang + '">' + cur[1] + '</span><span class="lzl-name">' + cur[0] + '</span>' +
      '<svg class="lzl-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>' +
      '<div class="lzl-menu" role="menu" hidden>';
    LANGS.forEach(function (c) {
      h += '<a role="menuitemradio" aria-checked="' + (c === lang) + '" href="/lang/' + c + '" data-lang="' + c + '" class="lzl-item' + (c === lang ? " is-on" : "") + '">' +
        '<span class="lzl-flag lzl-f-' + c + '">' + NAMES[c][1] + '</span><span class="lzl-item-name">' + NAMES[c][0] + '</span>' +
        '<svg class="lzl-check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5L20 7"/></svg></a>';
    });
    return h + "</div>";
  }

  function ensureSwitcher() {
    if (document.querySelector("[data-lzl]")) return;
    if (/^\/(lang|i18n)\//.test(location.pathname)) return;
    var box = document.createElement("div");
    box.className = "lzl";
    box.setAttribute("data-lzl", "");
    box.setAttribute("translate", "no");
    box.innerHTML = switcherHTML();
    var slot = document.querySelector(".app-header-actions") || document.querySelector(".quiz-topbar-actions") ||
      document.querySelector(".site-header .site-nav") || document.querySelector(".site-header");
    if (slot) {
      var tt = slot.querySelector(".theme-toggle");
      if (tt && tt.parentNode === slot) slot.insertBefore(box, tt); else slot.appendChild(box);
    } else {
      box.classList.add("lzl-floating");
      document.body.appendChild(box);
    }
  }

  function bindSwitchers() {
    document.querySelectorAll("[data-lzl]").forEach(function (w) {
      if (w.__lzl) return;
      w.__lzl = 1;
      var btn = w.querySelector(".lzl-btn"), menu = w.querySelector(".lzl-menu");
      if (!btn || !menu) return;
      function close() { menu.hidden = true; w.classList.remove("is-open"); btn.setAttribute("aria-expanded", "false"); }
      btn.addEventListener("click", function (e) {
        e.preventDefault(); e.stopPropagation();
        var open = menu.hidden;
        document.querySelectorAll("[data-lzl] .lzl-menu").forEach(function (x) { x.hidden = true; });
        document.querySelectorAll("[data-lzl]").forEach(function (x) { x.classList.remove("is-open"); });
        if (open) {
          menu.hidden = false; w.classList.add("is-open"); btn.setAttribute("aria-expanded", "true");
          // ekrandan chiqmasin
          var r = menu.getBoundingClientRect();
          menu.style.right = ""; menu.style.left = "";
          if (r.left < 6) { menu.style.right = "auto"; menu.style.left = "0"; }
        }
      });
      document.addEventListener("click", function (e) { if (!w.contains(e.target)) close(); });
      document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
      menu.addEventListener("click", function (e) {
        var a = e.target.closest("a[data-lang]");
        if (!a) return;
        e.preventDefault();
        var c = a.getAttribute("data-lang");
        try { sessionStorage.removeItem("lzt_" + c); } catch (_) {}
        location.href = "/lang/" + c + "?next=" + encodeURIComponent(location.pathname + location.search + location.hash);
      });
    });
  }

  function onReady(fn) { if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fn); else fn(); }
  onReady(function () { ensureSwitcher(); bindSwitchers(); });

  if (lang === "uz") return;

  /* ---------------- o'zbekcha matnni aniqlash ---------------- */
  var AP = "'ʻʼ‘’`";
  var STOP = ("va bilan uchun yoki emas bor yo'q bu shu siz sizning  biz  har bir ta qanday nima qayta hozir yangi barcha " +
    "hamma kirish chiqish savol savollar javob  testlar  fanlar mavzu mavzular xato to'g'ri noto'g'ri natija natijalar  " +
    "daraja tarif kun soat daqiqa soniya keyin oldin hali endi faqat juda ko'p kam qiling bosing tanlang kiriting yozing saqlash " +
    "bekor yopish ochish boshlash davom yuklanmoqda kuting iltimos mavjud topilmadi kerak mumkin bo'ladi bo'lsa qo'shildi " +
    "o'chirildi tayyor sinf yil asr ona tili tarix matematika fizika kimyo biologiya ingliz rus adabiyot hisob parol ism familiya " +
    "bepul oy sana vaqt yana nega qachon qayerda kim qaysi orqali ichida tashqari haqida bosh sahifa reja tahlil yordam " +
    "sozlamalar yutuqlar reyting balans kabinet  maqsad mashq mashqlar izoh boshqa ko'rish yuborish tugatish keyingi " +
    "oldingi umumiy asosiy maksimal  o'rtacha oson qiyin sertifikat imtihon tayyorgarlik o'quvchi ustoz repetitor bugun ertaga kecha kishi ni ga da dan ning hisoblang toping aniqlang").split(" ");
  var STOPSET = {};
  STOP.forEach(function (w) { STOPSET[w] = 1; });
  var SUF_S = /(lar|lari|larni|larga|larda|lardan|larning|dagi|ingiz|imiz|moqda|yapti|ilgan|ilmagan|lashtirish|langan|lanadi|ladi|ishingiz|ingizni)$/;
  var SUF = /(ning|ni|ga|ka|qa|da|dan|ishi|gan|lash|lik|chi|siz|mi|chilik|asiz|ish)$/;
  var UZ_ROOT = /^(mavzu|savol|javob|natija|o'quvchi|sertifikat|imtihon|tarif|daraja|hisob|xabar|matn|ovoz|yordam|kabinet|ustoz|maqsad|yutuq|reyting|tahlil|mashq|izoh|xato|to'g'ri|bilim|dars|fanlar|fanning|fanni)/;
  var EN_LIKE = /^(popular|regular|similar|particular|solar|dollar|cellular|circular|molecular|modular|singular|maximum|minimum|taxi|text|next|mixed|box|fix|six)$/;

  function looksUzbek(text) {
    var plain = String(text || "").replace(/<[^>]+>|&[a-z]+;|&#\d+;|\$\{[^}]*\}|\{\d+\}|https?:\/\/\S+|\$[^$]*\$/g, " ");
    var words = plain.match(/[A-Za-z'ʻʼ‘’`]+/g) || [];
    words = words.filter(function (w) { return w.length > 1; });
    if (!words.length) return false;
    if (/[çşğıİöüÇŞĞÖÜ]/.test(plain) && !/[og]['ʻʼ‘’`]/i.test(plain)) return false;
    var strong = 0;
    words.forEach(function (w) {
      var lw = w.toLowerCase().replace(/[ʻʼ‘’`]/g, "'");
      if (EN_LIKE.test(lw)) return;
      if (UZ_ROOT.test(lw)) { strong += 1; return; }
      if (/[og]'/.test(lw) || /q(?!u)/.test(lw) || STOPSET[lw] || (/x[aeiou]/.test(lw) && lw.indexOf("ex") !== 0)) strong += 1;
      else if (lw.length > 4 && SUF_S.test(lw)) strong += 1;
      else if (lw.length > 4 && SUF.test(lw) && !/(tion|ing|ness|ment|ed)$/.test(lw)) strong += 0.5;
    });
    if (words.length <= 2) return strong >= 1;
    return strong / words.length >= 0.2;
  }

  /* ---------------- lotin -> kirill ---------------- */
  var L2C = { a: "а", b: "б", d: "д", e: "е", f: "ф", g: "г", h: "ҳ", i: "и", j: "ж", k: "к", l: "л", m: "м", n: "н", o: "о", p: "п",
    q: "қ", r: "р", s: "с", t: "т", u: "у", v: "в", x: "х", y: "й", z: "з", c: "с", w: "в" };
  var KEEP = {};
  ("LongoUZ LongoUz LongoAI Longo IELTS SAT CEFR Pro Ultra Google Gemini Claude Telegram Gmail Email email PDF QR AI UzCard HUMO VISA " +
   "Visa Mastercard Click Payme Chrome Edge Safari Firefox Wi-Fi iOS Android HTML CSS JSON Python JavaScript GitHub Vercel Reading Writing " +
   "Speaking Listening Band Part Task cue card ID OK IRT UZBMB UzBMB CSV PNG JPG MB KB URL mock Mock online Online LONGOUZ LONGOAI UZ").split(" ").forEach(function (w) { KEEP[w] = 1; });
  var EN = {};
  ("simple present past perfect future passive voice active modal verbs verb clauses clause conditionals conditional gerund " +
   "infinitive phrasal question questions tags reported speech relative articles article comparatives superlatives wishes only " +
   "make do too enough so such although despite unless will going to the a an zero indirect causative have get something done " +
   "linking words word multiple choice sentence completion true false not given vocabulary academic list collocations mixed and " +
   "or of in on at for with by is are was were be been being it this that what which who how if then countable uncountable " +
   "quantifiers inversion idioms idiom grammar listening cue card band task part essay opinion agree disagree advantages " +
   "disadvantages problem solution discuss both views").split(" ").forEach(function (w) { EN[w] = 1; });
  function cyrWord(w) {
    if (KEEP[w]) return w;
    var lw0 = w.toLowerCase();
    if (EN[lw0] || (/c(?!h)|w|th|ph|ck/.test(lw0) && !/['ʻʼ‘’`]/.test(w))) return w;
    var mm = w.match(/^([A-Za-z]+)(['ʻʼ‘’`-])(.+)$/);
    if (mm && KEEP[mm[1]]) return mm[1] + mm[2] + cyrWord(mm[3]);
    if (/^[A-Z]{2,5}$/.test(w)) return w.split("").map(function (c) { return (L2C[c.toLowerCase()] || c).toUpperCase(); }).join("");
    var upAll = w.length > 1 && w === w.toUpperCase();
    var lw = w.toLowerCase(), out = "", i = 0, n = w.length;
    while (i < n) {
      var c = w.charAt(i), lc = lw.charAt(i), nx = lw.charAt(i + 1), pv = i > 0 ? lw.charAt(i - 1) : "";
      var start = i === 0 || pv === "-", t = null, step = 1;
      if ((lc === "o" || lc === "g") && nx && AP.indexOf(nx) >= 0) { t = lc === "o" ? "ў" : "ғ"; step = 2; }
      else if (lc === "s" && nx === "h") { t = "ш"; step = 2; }
      else if (lc === "c" && nx === "h") { t = "ч"; step = 2; }
      else if (lc === "t" && (lw.substr(i, 5) === "tsiya" || lw.substr(i, 5) === "tsion")) { t = "ц"; step = 2; }
      else if (lc === "s" && pv === "k" && (lw.substr(i, 4) === "siya" || lw.substr(i, 4) === "sion")) { t = "ц"; }
      else if (lc === "y" && "ouae".indexOf(nx) >= 0 && nx && !(nx === "o" && AP.indexOf(lw.charAt(i + 2)) >= 0 && lw.charAt(i + 2))) {
        t = { o: "ё", u: "ю", a: "я", e: "е" }[nx]; step = 2;
      }
      else if (lc === "e" && (start || "aeiou".indexOf(pv) >= 0 && pv)) t = "э";
      else if (AP.indexOf(lc) >= 0) t = (i > 0 && i < n - 1) ? "ъ" : c;
      else t = L2C[lc] || c;
      if (upAll || c !== lc) t = t.toUpperCase();
      out += t; i += step;
    }
    return out;
  }
  var PROT = /<code\b[^>]*>[\s\S]*?<\/code>|<[^>]*>|&[a-zA-Z]+;|&#\d+;|\$\{[^}]*\}|\{\d+\}|https?:\/\/\S+|www\.\S+|[\w.+-]+@[\w-]+\.[\w.]+|\$\$[\s\S]*?\$\$|\$[^$\n]+\$|\\\([\s\S]*?\\\)|`[^`]*`/g;
  function toCyr(s) {
    var res = "", pos = 0, mt;
    PROT.lastIndex = 0;
    while ((mt = PROT.exec(s))) {
      res += plainCyr(s.slice(pos, mt.index)) + mt[0];
      pos = mt.index + mt[0].length;
    }
    return res + plainCyr(s.slice(pos));
  }
  function plainCyr(s) { return s.replace(/[A-Za-z'ʻʼ‘’`]+(?:-[A-Za-z'ʻʼ‘’`]+)*/g, cyrWord); }

  /* ---------------- tarjima ---------------- */
  var dict = {}, cache = {};
  try { cache = JSON.parse(sessionStorage.getItem("lzt_" + lang) || "{}") || {}; } catch (_) { cache = {}; }
  function saveCache() { try { sessionStorage.setItem("lzt_" + lang, JSON.stringify(cache)); } catch (_) {} }
  function norm(s) { return String(s).replace(/\s+/g, " ").trim(); }

  function tr(k) {
    if (dict[k] != null) return dict[k];
    if (cache[k] != null) return cache[k];
    if (lang === "uzc") return toCyr(k);
    var nk = k.replace(/\d+(?:[.,]\d+)*/g, "#");
    if (nk !== k && numIdx[nk]) {
      var nums = k.match(/\d+(?:[.,]\d+)*/g) || [], j = 0;
      return numIdx[nk].replace(/\d+(?:[.,]\d+)*/g, function (x) { return nums[j++] || x; });
    }
    return null;
  }
  var numIdx = {};
  function buildNumIdx() {
    Object.keys(dict).forEach(function (k) {
      if (!/\d/.test(k)) return;
      var a = (k.match(/\d+(?:[.,]\d+)*/g) || []).join("|"), b = (dict[k].match(/\d+(?:[.,]\d+)*/g) || []).join("|");
      if (a === b) numIdx[k.replace(/\d+(?:[.,]\d+)*/g, "#")] = dict[k];
    });
  }

  var SKIP_TAGS = { SCRIPT: 1, STYLE: 1, TEXTAREA: 1, CODE: 1, PRE: 1, SVG: 1, MATH: 1, NOSCRIPT: 1, INPUT: 1, SELECT: 0, TEMPLATE: 1 };
  var SKIP_SEL = '[translate="no"],.notranslate,.katex,.MathJax,.chat-msg-user,.chat-msg-ai,.rp-line,[contenteditable="true"],[data-lzl]';
  function skipped(el) {
    for (var e = el; e && e.nodeType === 1; e = e.parentNode) {
      if (SKIP_TAGS[e.tagName]) return true;
      if (e.matches && e.matches(SKIP_SEL)) return true;
      if (e === document.body) break;
    }
    return false;
  }

  var mine = new WeakMap();           // tugun -> biz qo'ygan qiymat (o'z o'zgarishimizni qayta ishlamaslik uchun)
  var waiting = {};                   // kalit -> [ {node, attr} ]
  var queue = [], qTimer = null;

  function setText(node, attr, value) {
    if (attr) { node.setAttribute(attr, value); mine.set(node, (mine.get(node) || "") + "|" + attr + "=" + value); }
    else { node.nodeValue = value; mine.set(node, value); }
  }

  function handle(node, attr) {
    var raw = attr ? node.getAttribute(attr) : node.nodeValue;
    if (!raw || raw.length > 3000) return;
    if (!attr && mine.get(node) === raw) return;
    var k = norm(raw);
    if (!k) return;
    var t = dict[k] != null ? dict[k] : null;
    if (t == null) {
      if (!looksUzbek(k)) return;
      t = tr(k);
    }
    if (t != null) {
      if (t !== k) {
        var lead = attr ? "" : raw.match(/^\s*/)[0], trail = attr ? "" : raw.match(/\s*$/)[0];
        setText(node, attr, lead + t + trail);
      }
      return;
    }
    (waiting[k] = waiting[k] || []).push({ node: node, attr: attr, raw: raw });
    if (queue.indexOf(k) < 0) queue.push(k);
    if (!qTimer) qTimer = setTimeout(flush, 250);
  }

  function flush() {
    qTimer = null;
    var items = queue.splice(0, 50);
    if (!items.length) return;
    fetch("/api/i18n/fill", {
      method: "POST", credentials: "same-origin",
      headers: { "Content-Type": "application/json", "X-Requested-With": "fetch" },
      body: JSON.stringify({ items: items })
    }).then(function (r) { return r.ok ? r.json() : { t: {} }; }).then(function (j) {
      var got = (j && j.t) || {};
      items.forEach(function (k) {
        var t = got[k];
        var list = waiting[k] || [];
        delete waiting[k];
        if (t == null) { cache[k] = k; return; }      // tarjima yo'q — qayta so'ramaymiz
        cache[k] = t;
        list.forEach(function (w) {
          var cur = w.attr ? w.node.getAttribute(w.attr) : w.node.nodeValue;
          if (cur !== w.raw) return;
          var lead = w.attr ? "" : w.raw.match(/^\s*/)[0], trail = w.attr ? "" : w.raw.match(/\s*$/)[0];
          setText(w.node, w.attr, lead + t + trail);
        });
      });
      saveCache();
      if (queue.length) qTimer = setTimeout(flush, 100);
    }).catch(function () {});
  }

  var ATTRS = ["placeholder", "title", "aria-label", "alt"];
  function walk(root) {
    if (!root) return;
    if (root.nodeType === 3) { if (root.parentNode && !skipped(root.parentNode)) handle(root, null); return; }
    if (root.nodeType !== 1 || skipped(root)) return;
    var tw = document.createTreeWalker(root, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        if (n.nodeType === 1) return (SKIP_TAGS[n.tagName] || (n.matches && n.matches(SKIP_SEL))) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_SKIP;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    var n;
    var texts = [];
    while ((n = tw.nextNode())) texts.push(n);
    texts.forEach(function (t) { handle(t, null); });
    var els = [root].concat(Array.prototype.slice.call(root.querySelectorAll("[placeholder],[title],[aria-label],[alt],input[type=submit],input[type=button]")));
    els.forEach(function (el) {
      if (skipped(el)) return;
      ATTRS.forEach(function (a) { if (el.hasAttribute(a)) handle(el, a); });
      if (el.tagName === "INPUT" && /^(submit|button)$/i.test(el.type)) handle(el, "value");
    });
  }

  function start() {
    walk(document.body);
    var mo = new MutationObserver(function (muts) {
      muts.forEach(function (mu) {
        if (mu.type === "childList") mu.addedNodes.forEach(function (n) { walk(n); });
        else if (mu.type === "characterData") { if (mu.target.parentNode && !skipped(mu.target.parentNode)) handle(mu.target, null); }
        else if (mu.type === "attributes" && !skipped(mu.target)) handle(mu.target, mu.attributeName);
      });
    });
    mo.observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTRS.concat(["value"]) });
  }

  // brauzerning alert/confirm/prompt oynalari ham tarjima qilinsin
  ["alert", "confirm", "prompt"].forEach(function (fn) {
    var orig = window[fn];
    if (typeof orig !== "function") return;
    window[fn] = function (msg) {
      var a = Array.prototype.slice.call(arguments);
      if (typeof msg === "string" && looksUzbek(msg)) { var t = tr(norm(msg)); if (t != null) a[0] = t; }
      return orig.apply(window, a);
    };
  });

  window.LZLang = { lang: lang, t: function (s) { var k = norm(s); return (looksUzbek(k) && tr(k)) || s; }, toCyr: toCyr, looksUzbek: looksUzbek };

  if (lang === "uzc") { onReady(start); return; }
  var ready = fetch("/i18n/" + lang + "/dict.json?v=" + V, { credentials: "same-origin" })
    .then(function (r) { return r.ok ? r.json() : {}; }).then(function (d) { dict = d || {}; buildNumIdx(); })
    .catch(function () {});
  onReady(function () { ready.then(start, start); });
})();
