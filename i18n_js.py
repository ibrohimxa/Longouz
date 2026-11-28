"""v275: JavaScript (va Jinja ichidagi) satr literallarini topish va tarjima qilish.

JS fayllaridagi foydalanuvchiga ko'rinadigan o'zbekcha matnlar ('...', "...", `...`) tanlangan tilga
almashtiriladi. Mantiqda ishlatiladigan satrlar (taqqoslash, selector, kalit) tegilmaydi.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

SKIP_FILES = {"figure-builder.js", "i18n.js", "lz-lang.js", "devtools-guard.js",
              "theme-init.js", "splash.js", "katex.min.js"}


@dataclass
class Lit:
    start: int      # kontent boshi (qo'shtirnoqdan keyin)
    end: int        # kontent oxiri (yopuvchi qo'shtirnoqdan oldin)
    quote: str
    raw: str        # manbadagi ko'rinishi
    text: str       # kalit ko'rinishi (\' \" \` ochilgan)


_REGEX_PREV = set("(,=:[!&|?{};+-*%<>~^")
_REGEX_KW = ("return", "typeof", "case", "in", "of", "delete", "void", "throw", "new", "else", "do")


def _unescape(raw: str, q: str) -> str:
    return raw.replace("\\" + q, q) if q else raw


def literals(src: str) -> list[Lit]:
    out: list[Lit] = []
    i, n = 0, len(src)
    last_sig = ""      # oxirgi muhim belgi (regex aniqlash uchun)
    last_word = ""
    while i < n:
        c = src[i]
        if c == "/" and i + 1 < n and src[i + 1] == "/":
            e = src.find("\n", i)
            i = n if e < 0 else e
            continue
        if c == "/" and i + 1 < n and src[i + 1] == "*":
            e = src.find("*/", i + 2)
            i = n if e < 0 else e + 2
            continue
        if c == "/" and (last_sig == "" or last_sig in _REGEX_PREV or last_word in _REGEX_KW):
            # regex literal
            j = i + 1
            cls = False
            while j < n:
                ch = src[j]
                if ch == "\\":
                    j += 2
                    continue
                if ch == "\n":
                    break
                if cls:
                    if ch == "]":
                        cls = False
                elif ch == "[":
                    cls = True
                elif ch == "/":
                    break
                j += 1
            j += 1
            while j < n and src[j].isalpha():
                j += 1
            i = j
            last_sig, last_word = "a", ""
            continue
        if c in "'\"`":
            j = _scan_string(src, i)
            raw = src[i + 1:j - 1] if j - 1 > i else ""
            out.append(Lit(i + 1, j - 1, c, raw, _unescape(raw, c)))
            if c == "`":
                # ichidagi ${...} ifodalardagi satrlar ham kerak
                for m in _template_exprs(raw):
                    for sub in literals(m[1]):
                        out.append(Lit(i + 1 + m[0] + sub.start, i + 1 + m[0] + sub.end, sub.quote, sub.raw, sub.text))
            i = j
            last_sig, last_word = "a", ""
            continue
        if c.isalnum() or c in "_$":
            j = i
            while j < n and (src[j].isalnum() or src[j] in "_$"):
                j += 1
            last_word = src[i:j]
            last_sig = "a"
            i = j
            continue
        if not c.isspace():
            last_sig = c
            last_word = ""
        i += 1
    return out


def _scan_string(src: str, i: int) -> int:
    q = src[i]
    n = len(src)
    j = i + 1
    while j < n:
        ch = src[j]
        if ch == "\\":
            j += 2
            continue
        if q == "`" and src.startswith("${", j):
            j = _skip_expr(src, j + 2)
            continue
        if ch == q:
            return j + 1
        if ch == "\n" and q != "`":
            return j
        j += 1
    return n


def _skip_expr(src: str, j: int) -> int:
    depth = 1
    n = len(src)
    while j < n and depth:
        ch = src[j]
        if ch in "'\"`":
            j = _scan_string(src, j)
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        j += 1
    return j


def _template_exprs(raw: str):
    res = []
    i = 0
    while True:
        k = raw.find("${", i)
        if k < 0:
            break
        e = _skip_expr(raw, k + 2)
        res.append((k + 2, raw[k + 2:e - 1]))
        i = e
    return res


_CODE_BEFORE = re.compile(
    r"(===?|!==?|\bcase|\.(includes|indexOf|startsWith|endsWith|querySelector(All)?|getElementById|closest|matches|"
    r"getAttribute|setAttribute|removeAttribute|hasAttribute|add|remove|toggle|contains|getItem|setItem|removeItem|"
    r"addEventListener|removeEventListener|dispatchEvent|fetch|open|split|replace|test|match|search|dataset|"
    r"createElement|key|has|get|set|delete)\s*\(?\s*|fetch\(\s*|[\w$\])]\s*\[\s*|\bin\s*)$")


def is_display(src: str, lit: Lit) -> bool:
    before = src[max(0, lit.start - 40):lit.start - 1].rstrip()
    if _CODE_BEFORE.search(before):
        return False
    after = src[lit.end + 1:lit.end + 6].lstrip()
    if after.startswith(":") and re.search(r"[{,]\s*$", before):   # obyekt kaliti
        return False
    if after.startswith(("===", "!==", "==", "!=")):
        return False
    if after.startswith("]") and re.search(r"[\w$\])]\s*\[\s*$", before):
        return False
    return True


def encode(text: str, q: str) -> str:
    """Kalit ko'rinishidagi matnni q qo'shtirnoqli literal ichiga yoziladigan holatga keltiradi."""
    if not q:
        return text
    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "\\" and i + 1 < len(text):
            out.append(text[i:i + 2])
            i += 2
            continue
        if ch == q:
            out.append("\\" + q)
        elif ch == "\n" and q != "`":
            out.append("\\n")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def units(text: str):
    """Literal matnidagi tarjima birliklari: (boshlanish, tugash, kalit). HTML bo'lsa — segmentlarga bo'linadi."""
    import i18n_seg as S
    if "<" not in text and ">" not in text:
        st = len(text) - len(text.lstrip())
        en = len(text.rstrip())
        if en > st:
            return [(st, en, S.norm(text))]
        return []
    a, b = 0, len(text)
    lt = text.find("<")
    gt = text.find(">")
    if gt >= 0 and (lt < 0 or gt < lt):
        a = gt + 1                         # boshidagi '...">' — oldingi tegning qoldig'i
    last_lt = text.rfind("<")
    if last_lt >= a and text.find(">", last_lt) < 0:
        b = last_lt                        # oxiridagi yopilmagan '<a href="...' bo'lagi
    out = []
    for st, en, txt, kind in S.segments(text[a:b], js=True):
        out.append((a + st, a + en, S.norm(txt)))
    return out


def translate_js(src: str, lookup) -> str:
    """lookup(kalit) -> tarjima yoki None. Faqat ko'rinadigan matnli literallar almashtiriladi."""
    lits = [lt for lt in literals(src) if lt.text.strip()]
    reps = []
    for lt in lits:
        if not is_display(src, lt):
            continue
        for st, en, key in units(lt.raw):
            key = re.sub(r"\s+", " ", _unescape(key, lt.quote)).strip()
            t = lookup(key)
            if t is None or t == key:
                continue
            reps.append((lt.start + st, lt.start + en, encode(t, lt.quote)))
    if not reps:
        return src
    reps.sort()
    res, pos = [], 0
    for st, en, txt in reps:
        if st < pos:
            continue          # ustma-ust (ichki literal) — o'tkazamiz
        res.append(src[pos:st])
        res.append(txt)
        pos = en
    res.append(src[pos:])
    return "".join(res)


_SCRIPT_RE = re.compile(r"(<script\b[^>]*>)(.*?)(</script>)", re.S | re.I)


def inline_scripts(html: str):
    for m in _SCRIPT_RE.finditer(html):
        if re.search(r"\bsrc\s*=", m.group(1)) or re.search(r"type\s*=\s*[\"']application/(ld\+)?json", m.group(1)):
            continue
        yield m.group(2)


def translate_inline_scripts(html: str, lookup) -> str:
    def rep(m):
        if re.search(r"\bsrc\s*=", m.group(1)) or re.search(r"type\s*=\s*[\"']application/(ld\+)?json", m.group(1)):
            return m.group(0)
        return m.group(1) + translate_js(m.group(2), lookup) + m.group(3)
    return _SCRIPT_RE.sub(rep, html)


# --- Jinja ifodalari ichidagi satrlar ('Bosh sahifa' kabi menyu nomlari) ---
_JSTR = re.compile(r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"")


def jinja_string_literals(tok: str):
    for m in _JSTR.finditer(tok):
        s = m.group(1) if m.group(1) is not None else m.group(2)
        yield s, tok[:m.start()]


def jinja_literal_is_display(lit: str, before: str) -> bool:
    b = before.rstrip()
    if re.search(r"(==|!=|\bin|\bis|\[|\.get\(|\(|include|extends|import|from)\s*$", b):
        # .get( va ( — kalit/argument; lekin "x or 'Matn'" — ko'rinadigan
        if not re.search(r"\bor\s*$|else\s*$|\bif\b.*\belse\s*$", b):
            return False
    if re.fullmatch(r"[a-z0-9_\-/.#]+", lit):
        return False
    if lit.startswith(("/", "#", "http")):
        return False
    return True


def translate_jinja_token(tok: str, lookup) -> str:
    def rep(m):
        s = m.group(1) if m.group(1) is not None else m.group(2)
        q = "'" if m.group(1) is not None else '"'
        if not jinja_literal_is_display(s, tok[:m.start()]):
            return m.group(0)
        t = lookup(re.sub(r"\s+", " ", s).strip())
        if not t or t == s:
            return m.group(0)
        return q + t.replace("\\", "\\\\").replace(q, "\\" + q) + q
    return _JSTR.sub(rep, tok)
