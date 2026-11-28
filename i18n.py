"""v275: LongoUZ til tizimi — O'zbekcha (lotin, asosiy), Ўзбекча (кирилл), Русский, English, Türkçe.

Qanday ishlaydi:
  * Til `lz_ln` cookie'da saqlanadi (yo'q bo'lsa — o'zbekcha). Admin panel hech qachon tarjima qilinmaydi.
  * Shablonlar (templates/*.html) manba darajasida tarjima qilinadi (TranslatingLoader) — sahifa tayyor holda,
    miltillamasdan chiqadi. Lug'atlar: i18n/<til>.json (kalit — o'zbekcha matn).
  * JS fayllardagi matnlar /i18n/<til>/<fayl>.js orqali tarjima qilingan holda beriladi.
  * Bazadan keladigan matnlar (mavzular, savollar, xabarlar): avval lug'at, keyin baza keshi (i18n_cache),
    bo'lmasa — Gemini bilan tarjima qilinib keshga yoziladi. Kirill — qoidaga asoslangan transliteratsiya.
"""
from __future__ import annotations

import asyncio
import contextvars
import hashlib
import json
import logging
import os
import re
import time

import i18n_seg as S

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DICT_DIR = os.path.join(BASE_DIR, "i18n")

LANGS = ("uz", "uzc", "ru", "en", "tr")
DEFAULT = "uz"
COOKIE = "lz_ln"
# (to'liq nom, qisqartma, html lang, AI uchun til nomi)
META = {
    "uz": ("O'zbekcha", "UZ", "uz", "o'zbek tili (lotin yozuvi)"),
    "uzc": ("Ўзбекча", "ЎЗ", "uz-Cyrl", "o'zbek tili, FAQAT kirill yozuvida (Ўзбек тили, кирилл алифбоси)"),
    "ru": ("Русский", "RU", "ru", "rus tili (русский язык)"),
    "en": ("English", "EN", "en", "ingliz tili (English)"),
    "tr": ("Türkçe", "TR", "tr", "turk tili (Türkçe)"),
}
GEMINI_LANG = {"ru": "Russian", "en": "English", "tr": "Turkish"}
# Til fanlari savollari tarjima qilinmaydi — savolning o'zi shu tilni tekshiradi
NO_TRANSLATE_SUBJECTS = {"english", "russian", "native"}

current: contextvars.ContextVar[str] = contextvars.ContextVar("lz_lang", default=DEFAULT)


def norm_lang(v: str | None) -> str:
    v = (v or "").strip().lower()
    return v if v in LANGS else DEFAULT


def lang_from_request(request) -> str:
    try:
        return norm_lang(request.cookies.get(COOKIE))
    except Exception:  # noqa: BLE001
        return DEFAULT


def get() -> str:
    return current.get()


# ---------------------------------------------------------------------------
# Lotin -> Kirill (o'zbek) transliteratsiyasi
# ---------------------------------------------------------------------------
_APOS = "'ʻʼ‘’`"
_KEEP_WORDS = {
    "LongoUZ", "LongoUz", "LongoAI", "Longo", "IELTS", "SAT", "CEFR", "Pro", "Ultra", "Google", "Gemini", "Claude",
    "Telegram", "Gmail", "Email", "email", "E-mail", "PDF", "QR", "AI", "UzCard", "HUMO", "VISA", "Visa", "Mastercard",
    "Click", "Payme", "Chrome", "Edge", "Safari", "Firefox", "Wi-Fi", "iOS", "Android", "HTML", "CSS", "JSON", "Python",
    "JavaScript", "GitHub", "Vercel", "Reading", "Writing", "Speaking", "Listening", "Band", "Part", "Task", "cue", "card",
    "ID", "OK", "IRT", "Rasch", "UZBMB", "UzBMB", "BMBA", "CSV", "PNG", "JPG", "WEBP", "GIF", "SVG", "MB", "KB", "URL",
    "Cloudflare", "Turnstile", "Neon", "Yandex", "Bing", "Microsoft", "Apple", "Windows", "Mac", "Linux", "Mir", "UnionPay",
    "American", "Express", "JCB", "Maestro", "Amex", "Academic", "General", "Training", "LaTeX", "KaTeX", "mock", "Mock",
    "online", "Online", "FAQ", "SEO", "API", "HTTPS", "HTTP", "localhost", "edge-tts", "Flash", "LONGOUZ", "LONGOAI", "UZ",
}
_LAT_CYR = {
    "a": "а", "b": "б", "d": "д", "e": "е", "f": "ф", "g": "г", "h": "ҳ", "i": "и", "j": "ж", "k": "к", "l": "л",
    "m": "м", "n": "н", "o": "о", "p": "п", "q": "қ", "r": "р", "s": "с", "t": "т", "u": "у", "v": "в", "x": "х",
    "y": "й", "z": "з", "c": "с", "w": "в",
}
_VOWELS = set("aeiouAEIOUоаеиуўэОАЕИУЎЭ")
# Himoyalanadigan bo'laklar: teglar, mnemonik, Jinja/JS ifodalari, {0}, URL, email, LaTeX, kod
_PROTECT = re.compile(
    r"<code\b[^>]*>.*?</code>|<kbd\b[^>]*>.*?</kbd>|<[^>]*>|&[a-zA-Z]+;|&#\d+;|\{\{.*?\}\}|\{%.*?%\}|\$\{[^}]*\}|\{\d+\}|https?://\S+|www\.\S+|[\w.+-]+@[\w-]+\.[\w.]+"
    r"|\$\$.*?\$\$|\$[^$\n]+\$|\\\(.*?\\\)|\\\[.*?\\\]|`[^`]*`|/[a-z][\w/#?=&.-]*", re.S)
_WORD = re.compile(r"[A-Za-z" + _APOS + r"]+(?:-[A-Za-z" + _APOS + r"]+)*")


_EN_WORDS = set("""simple present past perfect future passive voice active modal verbs verb clauses clause conditionals
conditional gerund infinitive phrasal question questions tags reported speech relative articles article comparatives
superlatives wishes only make do too enough so such although despite unless will going to the a an zero indirect causative
have get something done linking words word multiple choice sentence completion true false not given vocabulary academic list
collocations mixed and or of in on at for with by is are was were be been being it this that what which who how if then
countable uncountable quantifiers inversion idioms idiom grammar listening cue card band task part essay opinion
agree disagree advantages disadvantages problem solution discuss both views""".split())


def _cyr_word(w: str) -> str:
    if w in _KEEP_WORDS:
        return w
    lw0 = w.lower()
    if lw0 in _EN_WORDS or re.search(r"c(?!h)|w|th|ph|ck", lw0) and not re.search(r"[" + _APOS + r"]", w):
        return w                                    # inglizcha so'z (Present Simple, Writing) — lotinda qoladi
    # brend + qo'shimcha: LongoUZ'ga, IELTS'ga -> LongoUZ'га
    m = re.match(r"^([A-Za-z]+)([" + _APOS + r"-])(.+)$", w)
    if m and m.group(1) in _KEEP_WORDS:
        return m.group(1) + m.group(2) + _cyr_word(m.group(3))
    if re.fullmatch(r"[A-Z]{2,5}", w):
        return "".join(_LAT_CYR.get(c.lower(), c).upper() for c in w)      # DTM -> ДТМ
    upper_all = w.isupper() and len(w) > 1
    out = []
    i, n = 0, len(w)
    lw = w.lower()
    while i < n:
        c = w[i]
        lc = lw[i]
        cap = c.isupper()
        nxt = lw[i + 1] if i + 1 < n else ""
        prev = lw[i - 1] if i > 0 else ""
        word_start = i == 0 or prev == "-"
        step = 1
        if lc in "og" and nxt and nxt in _APOS:
            t_ = "ў" if lc == "o" else "ғ"
            step = 2
        elif lc == "s" and nxt == "h":
            t_, step = "ш", 2
        elif lc == "c" and nxt == "h":
            t_, step = "ч", 2
        elif lc == "t" and (lw.startswith("tsiya", i) or lw.startswith("tsion", i)):
            t_, step = "ц", 2
        elif lc == "s" and prev == "k" and (lw.startswith("siya", i) or lw.startswith("sion", i)):
            t_ = "ц"                                   # funksiya -> функция, reaksiya -> реакция
        elif lc == "y" and nxt in ("o", "u", "a", "e") and not (nxt == "o" and i + 2 < n and lw[i + 2] in _APOS):
            t_ = {"o": "ё", "u": "ю", "a": "я", "e": "е"}[nxt]
            step = 2
        elif lc == "e" and (word_start or prev in "aeiou"):
            t_ = "э"
        elif lc in _APOS:
            t_ = "ъ" if 0 < i < n - 1 else c          # ma'no -> маъно
        else:
            t_ = _LAT_CYR.get(lc, c)
        if upper_all or cap:
            t_ = t_.upper()
        out.append(t_)
        i += step
    return "".join(out)


def to_cyrillic(text: str) -> str:
    """O'zbek lotin matnini kirillga o'giradi. Teglar, ifodalar, URL, formulalar va brendlar o'zgarmaydi."""
    if not text:
        return text
    res, pos = [], 0
    for m in _PROTECT.finditer(text):
        res.append(_cyr_plain(text[pos:m.start()]))
        res.append(m.group(0))
        pos = m.end()
    res.append(_cyr_plain(text[pos:]))
    return "".join(res)


def _cyr_plain(s: str) -> str:
    if not s or not re.search(r"[A-Za-z]", s):
        return s
    return _WORD.sub(lambda m: _cyr_word(m.group(0)), s)


_CYR_LAT = {v: k for k, v in _LAT_CYR.items() if k not in ("c", "w")}
_CYR_LAT.update({"ш": "sh", "ч": "ch", "ў": "o'", "ғ": "g'", "ё": "yo", "ю": "yu", "я": "ya", "э": "e", "ъ": "'",
                 "ц": "ts", "ь": "", "щ": "sh", "ы": "i", "е": "e", "ҳ": "h", "қ": "q", "й": "y"})


def to_latin(text: str) -> str:
    """Kirill -> lotin (o'quvchi ochiq javobni kirillda yozsa, tekshirish uchun)."""
    out = []
    for ch in text or "":
        low = ch.lower()
        if low in _CYR_LAT:
            t = _CYR_LAT[low]
            out.append(t.capitalize() if ch != low and t else t)
        else:
            out.append(ch)
    return "".join(out)


# ---------------------------------------------------------------------------
# O'zbekcha (lotin) matnni aniqlash — tarjima qilinmay qolgan bo'laklarni topish uchun
# ---------------------------------------------------------------------------
_UZ_STOP = set("""va bilan uchun yoki emas bor yo'q bu shu siz sizning  biz  har bir ta qanday nima qayta hozir yangi barcha
hamma kirish chiqish savol savollar javob  testlar  fanlar mavzu mavzular xato to'g'ri noto'g'ri natija natijalar 
daraja tarif kun soat daqiqa soniya keyin oldin hali endi faqat juda ko'p kam qiling bosing tanlang kiriting yozing saqlash
bekor yopish ochish boshlash davom yuklanmoqda kuting iltimos mavjud topilmadi kerak mumkin bo'ladi bo'lsa qo'shildi
o'chirildi tayyor sinf yil asr ona tili tarix matematika fizika kimyo biologiya ingliz rus adabiyot hisob parol ism familiya
bepul oy sana vaqt yana nega qachon qayerda kim qaysi orqali uchun ichida tashqari haqida bosh sahifa reja tahlil yordam
sozlamalar yutuqlar reyting balans kabinet  maqsad mashq mashqlar izoh boshqa ko'rish yuborish tugatish keyingi
oldingi umumiy asosiy maksimal  o'rtacha oson qiyin sertifikat imtihon tayyorgarlik o'quvchi ustoz repetitor bugun
ertaga kecha kishi ni ga da dan ning hisoblang toping aniqlang""".split())
_UZ_SUFFIX_STRONG = re.compile(r"(lar|lari|larni|larga|larda|lardan|larning|dagi|ingiz|imiz|moqda|yapti|ilgan|ilmagan|"
                               r"lashtirish|langan|lanadi|ladi|ishingiz|ingizni)$")
_UZ_SUFFIX = re.compile(r"(ning|ni|ga|ka|qa|da|dan|ishi|gan|lash|lik|chi|siz|mi|chilik|asiz|ish)$")
_UZ_ROOT = re.compile(r"^(mavzu|savol|javob|natija|o'quvchi|sertifikat|imtihon|tarif|daraja|hisob|xabar|matn|ovoz|yordam|"
                      r"kabinet|ustoz|maqsad|yutuq|reyting|tahlil|mashq|izoh|xato|to'g'ri|bilim|dars|fanlar|fanning|fanni)")
_EN_LIKE = re.compile(r"^(popular|regular|similar|particular|solar|dollar|cellular|circular|molecular|modular|singular|"
                      r"maximum|minimum|taxi|text|next|mixed|box|fix|six)$")
_TR_CHARS = re.compile(r"[çşğıİöüÇŞĞÖÜ]")


def looks_uzbek(text: str) -> bool:
    plain = re.sub(r"<[^>]+>|&[a-z]+;|&#\d+;|\{\{.*?\}\}|\$\{[^}]*\}|\{\d+\}|https?://\S+|\$[^$]*\$", " ", text or "")
    words = re.findall(r"[A-Za-z" + _APOS + r"]+", plain)
    words = [w for w in words if len(w) > 1 or w.lower() in ("u", "a")]
    if not words:
        return False
    if _TR_CHARS.search(plain) and not re.search(r"[og][" + _APOS + r"]", plain, re.I):
        return False
    strong = 0
    for w in words:
        lw = w.lower().replace("ʻ", "'").replace("‘", "'").replace("’", "'").replace("`", "'")
        if _EN_LIKE.match(lw):
            continue
        if _UZ_ROOT.match(lw):
            strong += 1
            continue
        if re.search(r"[og]'", lw) or re.search(r"q(?!u)", lw) or lw in _UZ_STOP or re.search(r"x[aeiou]", lw) and not lw.startswith("ex"):
            strong += 1
        elif len(lw) > 4 and _UZ_SUFFIX_STRONG.search(lw):
            strong += 1
        elif len(lw) > 4 and _UZ_SUFFIX.search(lw) and not re.search(r"(tion|ing|ness|ment|ed)$", lw):
            strong += 0.5
    if len(words) <= 2:
        return strong >= 1
    return strong / len(words) >= 0.2


# ---------------------------------------------------------------------------
# Lug'atlar
# ---------------------------------------------------------------------------
_DICTS: dict[str, dict] = {}
_PATTERNS: dict[str, list] = {}
_NUMIDX: dict[str, dict] = {}
_JPATS: dict[str, list] = {}


def _strip_jlit(x: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"", "''", x))
_DYN_KEYS: set | None = None
_NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")
_EDGE = re.compile(r"^([\s“”\"«»„(\[—–\-:·•*]*)(.*?)([\s“”\"«»)\]—–\-:·•,*]*)$", re.S)
_EDGE2 = re.compile(r"^([\s“”\"«»„(\[—–\-:·•.!?,*]*)(.*?)([\s“”\"«»)\]—–\-:·•.!?,*]*)$", re.S)


def _load(lang: str) -> dict:
    if lang in _DICTS:
        return _DICTS[lang]
    d = {}
    p = os.path.join(DICT_DIR, f"{lang}.json")
    try:
        with open(p, encoding="utf-8") as fh:
            d = json.load(fh)
    except FileNotFoundError:
        d = {}
    except Exception:  # noqa: BLE001
        logger.exception("Lug'at o'qilmadi: %s", p)
    _DICTS[lang] = d
    pats, numidx = [], {}
    jpats = []
    for k, v in d.items():
        if "{{" in k and "{%" not in k:
            parts = re.split(r"(\{\{.*?\}\})", k)
            literal = "".join(x for x in parts if not x.startswith("{{"))
            if len(re.findall(r"[^\W\d_]", literal)) >= 3:
                exprs, rx = [], ""
                for x in parts:
                    if not x:
                        continue
                    if x.startswith("{{"):
                        rx += "(?P<j%d>.+?)" % len(exprs)
                        exprs.append(_strip_jlit(x))
                    else:
                        rx += re.escape(x)
                try:
                    jpats.append((re.compile("^" + rx + "$", re.S), v, exprs))
                except re.error:
                    pass
            continue
        if re.search(r"\{\d+\}", k):
            parts = re.split(r"(\{\d+\})", k)
            rx = "".join("(?P<g%s>.+?)" % p[1:-1] if re.fullmatch(r"\{\d+\}", p) else re.escape(p) for p in parts if p)
            try:
                pats.append((re.compile("^" + rx + "$", re.S), v))
            except re.error:
                pass
        elif _NUM_RE.search(k):
            nk = _NUM_RE.sub("#", k)
            kn = _NUM_RE.findall(k)
            vn = _NUM_RE.findall(v)
            if kn == vn:
                numidx[nk] = (v, kn)
    _PATTERNS[lang] = pats
    _JPATS[lang] = jpats
    _NUMIDX[lang] = numidx
    return d


def dynamic_keys() -> set:
    """Bazadan/serverdan keladigan (py, db) matnlar — mijoz lug'ati uchun."""
    global _DYN_KEYS
    if _DYN_KEYS is None:
        try:
            with open(os.path.join(DICT_DIR, "keys.json"), encoding="utf-8") as fh:
                ks = json.load(fh)
            _DYN_KEYS = {k for k, cats in ks.items() if set(cats) & {"py", "db"}}
        except Exception:  # noqa: BLE001
            _DYN_KEYS = set()
    return _DYN_KEYS


def lookup(lang: str, text: str, deep: bool = True, fuzzy: bool = True) -> str | None:
    """Lug'atdan tarjima (aniq, {0} andozali yoki raqamlari boshqa). Topilmasa None.
    fuzzy=False — faqat aniq kalit (JS/Jinja manbasi uchun: kod qiymatlari tasodifan tarjima qilinmasin)."""
    if lang == DEFAULT or not text:
        return None
    d = _load(lang)
    k = S.norm(text)
    v = d.get(k)
    if v is not None or not fuzzy:
        return v
    for rx_ in (_EDGE, _EDGE2):
        m0 = rx_.match(k)
        if m0 and m0.group(2) and (m0.group(1) or m0.group(3)):
            core = d.get(m0.group(2))
            if core is not None:
                return m0.group(1) + core + m0.group(3)
    if k[:1].islower() and len(k) > 2:
        up = d.get(k[0].upper() + k[1:])
        if up is not None and up[:1].isupper():
            return up[0].lower() + up[1:]
    if k.isupper() and len(k) > 2:
        low = d.get(k.capitalize()) or d.get(k.lower())
        if low is None and len(k) <= 80:
            for kk, vv in d.items():
                if kk.upper() == k:
                    low = vv
                    break
        if low is not None:
            return low.upper()
    nk = _NUM_RE.sub("#", k)
    if nk != k:
        hit = _NUMIDX[lang].get(nk)
        if hit:
            nums = iter(_NUM_RE.findall(k))
            return _NUM_RE.sub(lambda m: next(nums, m.group(0)), hit[0])
    if deep:
        for rx, tv, exprs in _JPATS[lang]:
            m = rx.match(k)
            if not m:
                continue
            vals = []
            ok = True
            for i in range(len(exprs)):
                val = m.group("j%d" % i)
                tr = lookup(lang, val, deep=False) if looks_uzbek(val) else None
                if tr is None and lang == "uzc" and looks_uzbek(val):
                    tr = to_cyrillic(val)
                if tr is None and looks_uzbek(val):
                    ok = False
                    break
                vals.append(tr or val)
            if not ok:
                continue

            def fill(mm, exprs=exprs, vals=vals):
                key = _strip_jlit(mm.group(0))
                return vals[exprs.index(key)] if key in exprs else mm.group(0)
            return re.sub(r"\{\{.*?\}\}", fill, tv)
        for rx, tv in _PATTERNS[lang]:
            m = rx.match(k)
            if not m:
                continue
            out = tv
            for name, val in m.groupdict().items():
                tr = lookup(lang, val, deep=False) if looks_uzbek(val) else None
                out = out.replace("{%s}" % name[1:], tr or val)
            return out
    return None


def t(text: str, lang: str | None = None) -> str:
    """Python kodidagi matn uchun: lug'atda bo'lsa tarjima, bo'lmasa (kirillda — transliteratsiya) aslicha."""
    lang = lang or current.get()
    if lang == DEFAULT or not text:
        return text
    v = lookup(lang, text)
    if v is not None:
        return v
    if lang == "uzc":
        return to_cyrillic(text)
    return text


# ---------------------------------------------------------------------------
# Shablonlarni manba darajasida tarjima qilish
# ---------------------------------------------------------------------------
def _src_lookup(lang, translit: bool = True):
    """Manba tarjimasi: faqat lug'atdagi aniq kalit. translit=True — shablondagi oddiy matn (kirillga o'giriladi);
    JS va Jinja satrlarida translit=False (kod qiymatlari o'zgarmasin)."""
    def f(key):
        v = lookup(lang, key, deep=False, fuzzy=False)
        if v is None and translit and lang == "uzc" and looks_uzbek(key):
            v = to_cyrillic(key)
        return v
    return f


def lz_filter(v):
    """Jinja filtri: matn joyidagi {{ ifoda }} qiymati o'zbekcha bo'lsa — lug'atdan tarjima (kirillda — transliteratsiya)."""
    lang = current.get()
    if lang == DEFAULT:
        return v
    try:
        from markupsafe import Markup
    except Exception:  # noqa: BLE001
        Markup = None  # type: ignore
    if Markup is not None and isinstance(v, Markup):
        s_, mk = str(v), True
    elif isinstance(v, str):
        s_, mk = v, False
    else:
        return v
    if not s_ or len(s_) > 4000:
        return v
    tr = _load(lang).get(S.norm(s_))
    if tr is None:
        if not looks_uzbek(s_):
            return v
        tr = lookup(lang, s_)
    if tr is None and lang == "uzc" and len(s_) < 1500 and "{" not in s_ and not s_.lstrip().startswith("<script"):
        tr = to_cyrillic(s_)
    if tr is None:
        return v
    return Markup(tr) if mk and Markup is not None else tr


def _wrap_text_exprs(src: str) -> str:
    """Matn joyidagi (teg va <script> ichida emas) {{ ifoda }} larni {{ (ifoda)|lz_tr }} ga o'raydi."""
    out = []
    for kind, tok in S.tokenize(src):
        if kind == "jexpr" and "lz_tr" not in tok and "lz_raw" not in tok:
            inner = tok[2:-2].strip()
            if inner.startswith("-") or inner.endswith("-"):
                out.append(tok)
                continue
            out.append("{{ (" + inner + ")|lz_tr }}")
        else:
            out.append(tok)
    return "".join(out)


def translate_template_source(src: str, lang: str) -> str:
    import i18n_js as J
    if lang == DEFAULT:
        return src
    look = _src_lookup(lang)
    look_code = _src_lookup(lang, translit=False)
    reps = []
    for st, en, txt, kind in S.segments(src):
        v = look(S.norm(txt))
        if v is not None and v != txt:
            if kind == "attr":
                v = v.replace('"', "&quot;") if src[st - 1:st] == '"' else v.replace("'", "&#39;")
            reps.append((st, en, v))
    out = _apply(src, reps)
    # Jinja ichidagi ko'rinadigan satrlar ('Bosh sahifa' va h.k.) va ichki <script> matnlari
    toks = S.tokenize(out)
    buf = []
    for kind, tok in toks:
        if kind in ("jexpr", "jstmt"):
            buf.append(J.translate_jinja_token(tok, look_code))
        else:
            buf.append(tok)
    out = "".join(buf)
    out = J.translate_inline_scripts(out, look_code)
    out = re.sub(r'(<html\b[^>]*\blang=")uz(")', lambda m: m.group(1) + META[lang][2] + m.group(2), out, count=1)
    out = _wrap_text_exprs(out)
    return out


def _apply(src: str, reps):
    if not reps:
        return src
    reps.sort()
    res, pos = [], 0
    for st, en, v in reps:
        if st < pos:
            continue
        res.append(src[pos:st])
        res.append(v)
        pos = en
    res.append(src[pos:])
    return "".join(res)


try:
    from jinja2 import BaseLoader

    class TranslatingLoader(BaseLoader):
        def __init__(self, base, lang):
            self.base = base
            self.lang = lang

        def get_source(self, environment, template):
            src, filename, uptodate = self.base.get_source(environment, template)
            if template.startswith(("admin", "_admin")):
                return src, filename, uptodate
            try:
                return translate_template_source(src, self.lang), filename, uptodate
            except Exception:  # noqa: BLE001
                logger.exception("Shablon tarjimasi xato: %s (%s)", template, self.lang)
                return src, filename, uptodate
except Exception:  # noqa: BLE001  (jinja2 yo'q bo'lsa — faqat yordamchi funksiyalar)
    TranslatingLoader = None  # type: ignore

_ENVS: dict = {}


def env_for(base_env, lang: str):
    key = (id(base_env), lang)
    e = _ENVS.get(key)
    if e is None:
        e = base_env.overlay(loader=TranslatingLoader(base_env.loader, lang))
        _ENVS[key] = e
    return e


def install(templates) -> None:
    """Starlette Jinja2Templates: shablon tanlangan til bo'yicha olinadi (admin — doim o'zbekcha)."""
    base = templates.env
    base.globals["lz_lang"] = get
    base.globals["lz_langs"] = [(c, META[c][0], META[c][1]) for c in LANGS]
    base.globals["lz_t"] = t
    base.filters["lz_tr"] = lz_filter
    base.filters["lz_raw"] = lambda v: v      # tarjima qilinmasin (til nomlari)

    def get_template(name):
        lang = current.get()
        if lang == DEFAULT or name.startswith(("admin", "_admin")):
            return base.get_template(name)
        return env_for(base, lang).get_template(name)

    templates.get_template = get_template


# ---------------------------------------------------------------------------
# JS fayllar
# ---------------------------------------------------------------------------
_JS_CACHE: dict = {}
JS_NAME = re.compile(r"[A-Za-z0-9_.-]{1,60}\.js")


def js_translatable(name: str) -> bool:
    import i18n_js as J
    return bool(JS_NAME.fullmatch(name)) and not name.startswith("admin") and name not in J.SKIP_FILES \
        and os.path.isfile(os.path.join(BASE_DIR, "static", name))


def translated_js(name: str, lang: str) -> str | None:
    import i18n_js as J
    if lang not in LANGS or lang == DEFAULT or not js_translatable(name):
        return None
    p = os.path.join(BASE_DIR, "static", name)
    mt = os.path.getmtime(p)
    key = (lang, name)
    hit = _JS_CACHE.get(key)
    if hit and hit[0] == mt:
        return hit[1]
    with open(p, encoding="utf-8") as fh:
        src = fh.read()
    try:
        out = J.translate_js(src, _src_lookup(lang, translit=False))
    except Exception:  # noqa: BLE001
        logger.exception("JS tarjimasi xato: %s", name)
        out = src
    _JS_CACHE[key] = (mt, out)
    return out


def client_dict(lang: str) -> dict:
    if lang == DEFAULT or lang == "uzc":
        return {}
    d = _load(lang)
    keys = dynamic_keys()
    return {k: v for k, v in d.items() if k in keys}


# ---------------------------------------------------------------------------
# Baza keshi + Gemini (dinamik matnlar uchun)
# ---------------------------------------------------------------------------
_MEM: dict = {}          # (lang, hash) -> tarjima (instans xotirasi)
_MEM_MAX = 20000


def _h(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


async def cache_get(lang: str, texts: list[str]) -> dict[str, str]:
    out, need = {}, []
    for tx in texts:
        v = _MEM.get((lang, _h(tx)))
        if v is not None:
            out[tx] = v
        else:
            need.append(tx)
    if need:
        try:
            import database as db
            rows = await db.i18n_cache_get(lang, [_h(x) for x in need])
            for tx in need:
                v = rows.get(_h(tx))
                if v is not None:
                    out[tx] = v
                    _mem_put(lang, tx, v)
        except Exception:  # noqa: BLE001
            logger.debug("i18n kesh o'qilmadi", exc_info=True)
    return out


def _mem_put(lang, src, dst):
    if len(_MEM) > _MEM_MAX:
        _MEM.clear()
    _MEM[(lang, _h(src))] = dst


async def cache_put(lang: str, pairs: dict[str, str]) -> None:
    if not pairs:
        return
    for s_, d_ in pairs.items():
        _mem_put(lang, s_, d_)
    try:
        import database as db
        await db.i18n_cache_put(lang, {_h(s_): (s_, d_) for s_, d_ in pairs.items()})
    except Exception:  # noqa: BLE001
        logger.debug("i18n kesh yozilmadi", exc_info=True)


_TAGS = re.compile(r"<[^>]+>")
_PH = re.compile(r"\{\{.*?\}\}|\$\{[^}]*\}|\{\d+\}|\$[^$]+\$|\\\(.*?\\\)")


def _same_shape(src: str, dst: str) -> bool:
    if not isinstance(dst, str) or not dst.strip():
        return False
    st = [re.sub(r"\s+", " ", x) for x in _TAGS.findall(src)]
    dt = [re.sub(r"\s+", " ", x) for x in _TAGS.findall(dst)]
    if sorted(st) != sorted(dt):
        return False
    if sorted(_PH.findall(src)) != sorted(_PH.findall(dst)):
        return False
    return len(dst) < len(src) * 4 + 40


_GEM_BUSY_UNTIL = [0.0]


async def gemini_translate(texts: list[str], lang: str, kind: str = "ui", timeout: float = 12.0) -> dict[str, str]:
    """Matnlarni Gemini bilan tarjima qiladi. Qaytaradi: {asl: tarjima} (faqat to'g'ri chiqqanlari)."""
    if lang not in GEMINI_LANG or not texts or time.time() < _GEM_BUSY_UNTIL[0]:
        return {}
    try:
        import ai_gemini
        if not ai_gemini.is_gemini_configured():
            return {}
    except Exception:  # noqa: BLE001
        return {}
    target = GEMINI_LANG[lang]
    if kind == "question":
        rules = ("These are exam questions, answer options and explanations from an Uzbek school/university entrance exam "
                 "preparation site. Translate them accurately with correct subject terminology used in "
                 f"{target}-language schools. ")
    else:
        rules = "These are interface texts and topic titles of LongoUZ, an Uzbek exam-preparation website. "
    sysmsg = (
        f"You are a professional translator from Uzbek (Latin script) to {target}. {rules}"
        "Rules: keep every HTML tag, attribute, entity (&nbsp; &larr;), placeholder ({0}, {{ x }}, ${x}), LaTeX ($...$, \\(...\\)), "
        "chemical formulas, numbers, units, letters of answer options (A, B, C, D), emojis and URLs exactly unchanged. "
        "Brand names LongoUZ, LongoAI, IELTS, SAT, CEFR, Pro, Ultra stay as they are. DTM is the Uzbek State Testing Centre "
        f"exam ({'ДТМ' if lang == 'ru' else 'DTM'}). Do not add explanations. "
        "Input is a JSON array of strings; output ONLY a JSON array of the same length with the translations in the same order."
    )
    out: dict[str, str] = {}
    chunks, cur, size = [], [], 0
    for tx in texts:
        if cur and (len(cur) >= 40 or size + len(tx) > 6000):
            chunks.append(cur)
            cur, size = [], 0
        cur.append(tx)
        size += len(tx)
    if cur:
        chunks.append(cur)

    async def one(chunk):
        try:
            resp = await asyncio.wait_for(ai_gemini._call_gemini_with_retry(
                model="gemini-3.5-flash-lite",
                contents=json.dumps(chunk, ensure_ascii=False),
                config={"system_instruction": sysmsg, "response_mime_type": "application/json",
                        "max_output_tokens": min(8000, 400 + sum(len(x) for x in chunk) * 2),
                        "temperature": 0.2, "automatic_function_calling": {"disable": True}},
            ), timeout)
            raw = (resp.text or "").strip()
            raw = re.sub(r"^```(?:json)?|```$", "", raw).strip()
            arr = json.loads(raw)
            if isinstance(arr, list) and len(arr) == len(chunk):
                for s_, d_ in zip(chunk, arr):
                    if _same_shape(s_, d_):
                        out[s_] = d_.strip() if s_ == s_.strip() else d_
        except asyncio.TimeoutError:
            logger.info("Gemini tarjima vaqti tugadi (%s ta)", len(chunk))
        except Exception as e:  # noqa: BLE001
            msg = str(e).lower()
            if "429" in msg or "quota" in msg or "resource_exhausted" in msg:
                _GEM_BUSY_UNTIL[0] = time.time() + 60
            logger.info("Gemini tarjima xatosi: %s", str(e)[:200])

    await asyncio.gather(*(one(c) for c in chunks[:8]))
    return out


_REV: dict = {}


def _rev(lang: str) -> set:
    """Lug'atdagi tarjimalar to'plami — matn allaqachon tanlangan tilda bo'lsa, qayta tarjima qilinmaydi."""
    r = _REV.get(lang)
    if r is None:
        r = {S.norm(v) for v in _load(lang).values()}
        _REV[lang] = r
    return r


def _already_target(tx: str, lang: str, rev: set) -> bool:
    k = S.norm(tx)
    if k in rev:
        return True
    plain = re.sub(r"<[^>]+>|\{\{.*?\}\}|\$\{[^}]*\}", " ", k)
    latin = re.findall(r"[A-Za-z]{3,}", plain)
    if lang in ("ru", "uzc") and re.search(r"[А-Яа-яЁёЎўҚқҒғҲҳ]", plain) and len(latin) <= 1:
        return True
    if lang == "tr" and _TR_CHARS.search(plain) and not re.search(r"[og][" + _APOS + r"]", plain, re.I):
        return True
    return False


async def translate_texts(texts: list[str], lang: str, kind: str = "ui", budget: float = 8.0,
                          use_ai: bool = True) -> dict[str, str]:
    """Ko'p matnni tarjima qiladi: lug'at -> kesh -> (kirill: transliteratsiya | Gemini). {asl: tarjima}."""
    if lang == DEFAULT:
        return {}
    res: dict[str, str] = {}
    need = []
    rev = _rev(lang)
    for tx in dict.fromkeys(texts):
        if not tx or not tx.strip():
            continue
        if kind == "ui" and _already_target(tx, lang, rev):
            continue
        v = lookup(lang, tx) if kind == "ui" else None
        if v is not None:
            res[tx] = v
        elif lang == "uzc":
            res[tx] = to_cyrillic(tx)
        else:
            need.append(tx)
    if not need:
        return res
    hit = await cache_get(lang, need)
    res.update(hit)
    need = [x for x in need if x not in hit]
    if need and use_ai:
        got = await gemini_translate(need, lang, kind, timeout=budget)
        if got:
            res.update(got)
            await cache_put(lang, got)
    return res


# ---------------------------------------------------------------------------
# Tayyor HTML: dinamik (bazadan kelgan) o'zbekcha matnlarni tarjima qilish
# ---------------------------------------------------------------------------
async def translate_html(html: str, lang: str, budget: float = 4.0) -> str:
    if lang == DEFAULT:
        return html
    found = []
    d = _load(lang)
    for st, en, txt, kind in S.segments(html):
        if looks_uzbek(txt) or S.norm(txt) in d:
            found.append((st, en, txt, kind))
    if not found:
        return html
    tr = await translate_texts([S.norm(f[2]) for f in found], lang, "ui", budget=budget)
    reps = []
    for st, en, txt, kind in found:
        v = tr.get(S.norm(txt))
        if v and v != txt:
            if kind == "attr":
                v = v.replace('"', "&quot;")
            reps.append((st, en, v))
    return _apply(html, reps)


_STATIC_JS = re.compile(r'(<script\b[^>]*\bsrc=")/static/([A-Za-z0-9_.-]+\.js)((?:\?[^"]*)?")')


def rewrite_scripts(html: str, lang: str) -> str:
    if lang == DEFAULT:
        return html

    def rep(m):
        if js_translatable(m.group(2)):
            return f"{m.group(1)}/i18n/{lang}/{m.group(2)}{m.group(3)}"
        return m.group(0)
    return _STATIC_JS.sub(rep, html)


# ---------------------------------------------------------------------------
# Savollar (test) tarjimasi
# ---------------------------------------------------------------------------
_Q_FIELDS = ("question", "explanation", "passage", "hint", "prompt", "instruction", "title")


async def translate_questions(questions: list[dict], subject: str | None, lang: str | None = None,
                              budget: float = 20.0) -> list[dict]:
    """Savol, variantlar va izohlarni tanlangan tilga o'giradi (asl ro'yxat o'zgartirilmaydi, nusxa qaytadi)."""
    lang = lang or current.get()
    if lang == DEFAULT or not questions:
        return questions

    def skip(q):
        return (q.get("_s") or q.get("subject") or subject or "") in NO_TRANSLATE_SUBJECTS

    texts = []
    for q in questions:
        if not isinstance(q, dict) or skip(q):
            continue
        # fan til fani emas — harfli har qanday matn o'zbekcha deb olinadi (qisqa "√625 ni hisoblang." ham)
        for f in _Q_FIELDS:
            v = q.get(f)
            if isinstance(v, str) and S.has_words(v):
                texts.append(v)
        for o in q.get("options") or []:
            if isinstance(o, str) and S.has_words(o):
                texts.append(o)
        for sub in ("left", "right", "items", "pairs"):
            arr = q.get(sub)
            if isinstance(arr, list):
                for o in arr:
                    if isinstance(o, str) and S.has_words(o):
                        texts.append(o)
    if not texts:
        return questions
    tr = await translate_texts(texts, lang, "question", budget=budget)
    if not tr:
        return questions
    out = []
    for q in questions:
        if not isinstance(q, dict) or skip(q):
            out.append(q)
            continue
        q2 = dict(q)
        for f in _Q_FIELDS:
            v = q.get(f)
            if isinstance(v, str) and v in tr:
                q2[f] = tr[v]
        if isinstance(q.get("options"), list):
            q2["options"] = [tr.get(o, o) if isinstance(o, str) else o for o in q["options"]]
        for sub in ("left", "right", "items", "pairs"):
            if isinstance(q.get(sub), list):
                q2[sub] = [tr.get(o, o) if isinstance(o, str) else o for o in q[sub]]
        out.append(q2)
    return out


def ai_rule(lang: str | None = None) -> str:
    """AI ustoz uchun: javob tili. O'zbekcha (lotin) — bo'sh (asl ko'rsatmalar o'zi o'zbekcha)."""
    lang = lang or current.get()
    if lang == DEFAULT:
        return ""
    name = META[lang][3]
    rule = (f"JAVOB TILI (eng muhim): o'quvchi saytni {name}da ishlatyapti. Barcha javob va tushuntirishlarni FAQAT shu tilda yozing"
            " (chet tili darsida misollar o'sha tilda bo'lishi mumkin). Bu haqda e'lon qilmang, shunchaki shu tilda gapiring.")
    if lang == "uzc":
        rule += " Lotin harflarini ishlatmang — o'zbekcha so'zlarni kirill alifbosida yozing (masalan: 'Салом! Бугун нимани ўрганамиз?')."
    return rule
