"""v275: HTML/Jinja matnini tarjima bo'laklariga (segmentlarga) ajratish.

Bitta algoritm uch joyda ishlatiladi:
  1) shablon manbasidan lug'at kalitlarini yig'ish (tools/i18n_extract.py),
  2) tanlangan til uchun shablon manbasini tarjima qilish (i18n.TranslatingLoader),
  3) tayyor HTML ichidagi dinamik matnni (bazadan kelgan) tarjima qilish (i18n.translate_html).

Segment — blok elementlar orasidagi "qator ichidagi" (inline) bo'lak: matn + <b>, <a>, <span> ... + {{ ifoda }}.
Shunday qilib "Bepul <b>10</b> ta savol" bitta gap sifatida tarjima qilinadi (so'z tartibi tilga moslashadi).
"""
from __future__ import annotations

import re

INLINE_TAGS = {
    "a", "b", "strong", "i", "em", "u", "s", "small", "sup", "sub", "span", "mark", "br",
    "abbr", "time", "del", "ins", "wbr", "q", "cite", "bdi", "code", "kbd",
}
VOID_INLINE = {"br", "wbr"}
RAW_TAGS = {"script", "style", "textarea", "pre", "svg", "math", "noscript", "template"}
# Shu attributlar matni foydalanuvchiga ko'rinadi — tarjima qilinadi
TEXT_ATTRS = {
    "placeholder", "title", "aria-label", "alt", "data-title", "data-text", "data-label", "data-msg",
    "data-confirm", "data-tooltip", "data-tip", "data-placeholder", "data-empty", "data-hint", "data-lz-t",
}
NO_TRANSLATE_CLASS = "notranslate"

_LETTER = re.compile(r"[A-Za-zÀ-ɏЀ-ӿʻʼ‘’]{2,}")
_JINJA = re.compile(r"\{\{.*?\}\}|\{%.*?%\}|\{#.*?#\}", re.S)


def _scan_tag_end(s: str, i: int) -> int:
    """'<' dan boshlangan tegning oxiri ('>' dan keyingi indeks). Qo'shtirnoq va Jinja ichidagi '>' hisobga olinmaydi."""
    n = len(s)
    j = i + 1
    q = None
    while j < n:
        c = s[j]
        if q:
            if c == q:
                q = None
            elif c == "{" and s.startswith("{{", j):
                e = s.find("}}", j + 2)
                j = (e + 2) if e >= 0 else n
                continue
            j += 1
            continue
        if c in "\"'":
            q = c
        elif c == "{" and (s.startswith("{{", j) or s.startswith("{%", j)):
            e = s.find("}}" if s[j + 1] == "{" else "%}", j + 2)
            j = (e + 2) if e >= 0 else n
            continue
        elif c == ">":
            return j + 1
        j += 1
    return n


def _js_expr_end(s: str, i: int) -> int:
    """'${' dan keyin: mos '}' dan keyingi indeks (ichidagi satrlar hisobga olinadi)."""
    depth, n, j = 1, len(s), i
    while j < n and depth:
        c = s[j]
        if c in "'\"`":
            q = c
            j += 1
            while j < n and s[j] != q:
                j += 2 if s[j] == "\\" else 1
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        j += 1
    return j


def tokenize(s: str, js: bool = False):
    """Tokenlar: (tur, matn). Turlar: text, tag, jexpr, jstmt, jcomment, comment, raw.
    js=True — JS shablon satri: ${...} ham ifoda (jexpr) hisoblanadi."""
    out = []
    i, n = 0, len(s)
    buf_start = 0

    def flush(upto):
        if upto > buf_start:
            out.append(("text", s[buf_start:upto]))

    while i < n:
        c = s[i]
        if js and c == "$" and i + 1 < n and s[i + 1] == "{":
            e = _js_expr_end(s, i + 2)
            flush(i)
            out.append(("jexpr", s[i:e]))
            i = buf_start = e
            continue
        if c == "{" and i + 1 < n and s[i + 1] in "{%#":
            close = {"{": "}}", "%": "%}", "#": "#}"}[s[i + 1]]
            e = s.find(close, i + 2)
            if e < 0:
                i += 1
                continue
            flush(i)
            kind = {"{": "jexpr", "%": "jstmt", "#": "jcomment"}[s[i + 1]]
            out.append((kind, s[i:e + 2]))
            i = e + 2
            buf_start = i
            continue
        if c == "<":
            if s.startswith("<!--", i):
                e = s.find("-->", i + 4)
                e = n if e < 0 else e + 3
                flush(i)
                out.append(("comment", s[i:e]))
                i = buf_start = e
                continue
            m = re.match(r"</?([A-Za-z][A-Za-z0-9-]*)", s[i:i + 40])
            if m or s.startswith("<!", i):
                flush(i)
                e = _scan_tag_end(s, i)
                tag = s[i:e]
                out.append(("tag", tag))
                i = buf_start = e
                name = (m.group(1).lower() if m else "")
                if m and not tag.startswith("</") and name in RAW_TAGS and not tag.rstrip().endswith("/>"):
                    # xom element: yopilish tegigacha hammasini bitta token qilamiz
                    endre = re.compile(r"</" + name + r"\s*>", re.I)
                    mm = endre.search(s, i)
                    e2 = mm.start() if mm else n
                    if e2 > i:
                        out.append(("raw", s[i:e2]))
                    i = buf_start = e2
                continue
        i += 1
    flush(n)
    return out


def tag_name(tag: str) -> tuple[str, bool, bool]:
    """(nom, yopuvchimi, o'zi yopiladimi)."""
    m = re.match(r"<(/?)([A-Za-z][A-Za-z0-9-]*)", tag)
    if not m:
        return "", False, False
    return m.group(2).lower(), bool(m.group(1)), tag.rstrip().endswith("/>")


_ATTR_RE = re.compile(r"""([^\s=<>"'/]+)(\s*=\s*)("[^"]*"|'[^']*')""", re.S)


def iter_text_attrs(tag: str):
    """Tegdagi tarjima qilinadigan attributlar: (boshlanish, tugash, qiymat) — qiymat qo'shtirnoqsiz."""
    name, closing, _ = tag_name(tag)
    if closing or not name:
        return
    low = tag.lower()
    for m in _ATTR_RE.finditer(tag):
        an = m.group(1).lower()
        val = m.group(3)
        ok = an in TEXT_ATTRS or bool(re.fullmatch(r"data-[\w-]*-(label|text|title|msg|hint|placeholder)", an))
        if an == "value" and name == "input" and re.search(r"""type\s*=\s*["']?(submit|button|reset)""", low):
            ok = True
        if an == "content" and name == "meta" and re.search(
                r"""(name|property)\s*=\s*["'](description|og:title|og:description|twitter:title|twitter:description)""", low):
            ok = True
        if not ok:
            continue
        inner = val[1:-1]
        if has_words(inner):
            yield m.start(3) + 1, m.end(3) - 1, inner


def has_words(text: str) -> bool:
    t = _JINJA.sub(" ", text)
    t = re.sub(r"&[a-z]+;|&#\d+;", " ", t)
    return bool(_LETTER.search(t))


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def segments(s: str, js: bool = False):
    """Manbadagi tarjima birliklari: (boshlanish, tugash, matn, tur) — tur: 'seg' yoki 'attr'.
    'notranslate' klassli / translate="no" elementlar ichi o'tkazib yuboriladi."""
    toks = tokenize(s, js)
    res = []
    pos = 0
    run: list[tuple[int, int, str, str]] = []   # (start, end, kind, text)
    skip_stack: list[str] = []                   # notranslate element nomlari (ichma-ich)
    skip_depth = 0

    def end_run():
        nonlocal run
        if run:
            _emit_run(s, run, res)
        run = []

    for kind, text in toks:
        start, end = pos, pos + len(text)
        pos = end
        if kind == "tag":
            name, closing, selfclose = tag_name(text)
            if skip_stack:
                if name == skip_stack[-1]:
                    if closing:
                        skip_depth -= 1
                        if skip_depth == 0:
                            skip_stack.pop()
                    elif not selfclose and name not in VOID_INLINE:
                        skip_depth += 1
                continue
            if not closing and name and (re.search(r"""class\s*=\s*["'][^"']*\bnotranslate\b""", text)
                                         or re.search(r"""translate\s*=\s*["']no["']""", text)):
                end_run()
                if not selfclose and name not in ("br", "img", "input", "meta", "link", "hr", "wbr"):
                    skip_stack.append(name)
                    skip_depth = 1
                continue
            for a0, a1, val in iter_text_attrs(text):
                res.append((start + a0, start + a1, val, "attr"))
            if name in INLINE_TAGS:
                run.append((start, end, "tag", text))
            else:
                end_run()
            continue
        if skip_stack:
            continue
        if kind in ("text", "jexpr"):
            run.append((start, end, kind, text))
        else:
            end_run()
    end_run()
    return res


def _emit_run(s, run, res):
    # chetdagi bo'sh joy va bo'sh teglar segmentga kirmaydi
    def is_blank(t):
        return t[2] == "text" and not t[3].strip()
    while run and is_blank(run[0]):
        run = run[1:]
    while run and is_blank(run[-1]):
        run = run[:-1]
    if not run:
        return
    texts = "".join(t[3] for t in run if t[2] == "text")
    if not has_words(texts):
        return
    # inline teglar muvozanati: boshidagi ochiq/yopiq juftsiz teglarni chiqarib tashlaymiz
    run = _trim_unbalanced(run)
    if not run:
        return
    if not _balanced(run):
        # ichida juftsiz teg — har bir matn bo'lagini alohida segment qilamiz
        cur: list = []
        for t in run + [(0, 0, "tag", "<x>")]:
            if t[2] == "tag":
                if cur:
                    _emit_run(s, cur, res) if _balanced(cur) else None
                cur = []
            else:
                cur.append(t)
        return
    parts = _top_level_parts(run)
    if parts is not None:
        for part in parts:
            _emit_run(s, part, res)
        return
    st, en = run[0][0], run[-1][1]
    raw = s[st:en]
    lead = len(raw) - len(raw.lstrip())
    trail = len(raw) - len(raw.rstrip())
    st += lead
    en -= trail
    if en > st and has_words("".join(t[3] for t in run if t[2] == "text")):
        res.append((st, en, s[st:en], "seg"))


def _balanced(run) -> bool:
    stack = []
    for t in run:
        if t[2] != "tag":
            continue
        name, closing, selfclose = tag_name(t[3])
        if name in VOID_INLINE or selfclose:
            continue
        if closing:
            if not stack or stack[-1] != name:
                return False
            stack.pop()
        else:
            stack.append(name)
    return not stack


def _trim_unbalanced(run):
    changed = True
    while changed and run:
        changed = False
        # boshidagi teg: yopuvchi bo'lsa yoki uning juft yopuvchisi run ichida bo'lmasa — olib tashlanadi
        if run and run[0][2] == "tag":
            name, closing, selfclose = tag_name(run[0][3])
            if closing or name in VOID_INLINE or selfclose or not _has_close(run, 0, name):
                run = run[1:]
                changed = True
                continue
        if run and run[-1][2] == "tag":
            name, closing, selfclose = tag_name(run[-1][3])
            if not closing or not _has_open(run, len(run) - 1, name):
                run = run[:-1]
                changed = True
                continue
        while run and run[0][2] == "text" and not run[0][3].strip():
            run = run[1:]
            changed = True
        while run and run[-1][2] == "text" and not run[-1][3].strip():
            run = run[:-1]
            changed = True
    # butun run bitta teg bilan o'ralgan bo'lsa (<b>Matn</b>) — teglarni tashqarida qoldiramiz
    while len(run) >= 3 and run[0][2] == "tag" and run[-1][2] == "tag":
        n0, c0, _ = tag_name(run[0][3])
        n1, c1, _ = tag_name(run[-1][3])
        if not c0 and c1 and n0 == n1 and _balanced(run[1:-1]) and _wraps_all(run, n0):
            run = run[1:-1]
        else:
            break
    return run


def _wraps_all(run, name) -> bool:
    depth = 0
    for k, t in enumerate(run):
        if t[2] != "tag":
            continue
        n, c, sc = tag_name(t[3])
        if n != name or sc:
            continue
        depth += -1 if c else 1
        if depth == 0 and k != len(run) - 1:
            return False
    return True


def _has_close(run, i, name) -> bool:
    depth = 0
    for t in run[i:]:
        if t[2] != "tag":
            continue
        n, c, sc = tag_name(t[3])
        if n != name or sc:
            continue
        depth += -1 if c else 1
        if depth == 0:
            return True
    return False


def _has_open(run, i, name) -> bool:
    depth = 0
    for t in reversed(run[:i + 1]):
        if t[2] != "tag":
            continue
        n, c, sc = tag_name(t[3])
        if n != name or sc:
            continue
        depth += 1 if c else -1
        if depth == 0:
            return True
    return False


def _top_level_parts(run):
    """Run bir nechta yonma-yon inline elementdan iborat bo'lsa (orasida so'zli matn yo'q) — har birini alohida qaytaradi.
    Masalan: <a>Kirish</a> <a>Ro'yxatdan o'tish</a>  ->  [<a>Kirish</a>], [<a>Ro'yxatdan o'tish</a>]."""
    parts, cur, depth = [], [], 0
    top_text = []
    for t in run:
        if t[2] == "tag":
            name, closing, selfclose = tag_name(t[3])
            if name in VOID_INLINE or selfclose:
                if depth == 0:
                    if cur:
                        parts.append(cur)
                    cur = []
                    continue
                cur.append(t)
                continue
            if not closing:
                if depth == 0 and cur:
                    parts.append(cur)
                    cur = []
                depth += 1
                cur.append(t)
            else:
                depth -= 1
                cur.append(t)
                if depth == 0:
                    parts.append(cur)
                    cur = []
        else:
            if depth == 0:
                if t[2] == "text" and has_words(t[3]):
                    top_text.append(t)
                if cur:
                    parts.append(cur)
                cur = []
            else:
                cur.append(t)
    if cur:
        parts.append(cur)
    elems = [p for p in parts if p and p[0][2] == "tag"]
    if top_text or len(elems) < 2:
        return None
    return elems
