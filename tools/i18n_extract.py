"""v275: tarjima qilinadigan barcha matnlarni yig'adi -> i18n/keys.json.

Ishlatish:  python tools/i18n_extract.py [baza.db]
Yangi matn qo'shilganda shu skriptni ishga tushirib, i18n/missing_<til>.txt dagi kalitlarni tarjima qiling.
"""
import ast
import glob
import json
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import i18n_seg as S  # noqa: E402
import i18n_js as J  # noqa: E402

UZ_HINT = re.compile(
    r"(o['ʻ‘’`]|g['ʻ‘’`]|sh|ch|\b(va|bilan|uchun|yoki|emas|bor|qiling|kiriting|savol|javob|xato|test|tanlang|bosing|"
    r"mavzu|fan|natija|tarif|kirish|chiqish|saqlash|bekor|yopish|keyingi|oldingi|ha|kuting|iltimos|daqiqa|soniya|soat|kun|"
    r"ta|qayta|yangi|barcha|siz|bu|shu|nima|qanday|tayyor|davom|ovoz|matn|rasm|xabar)\b|lar\b|ning\b|dagi\b|ingiz|imiz|"
    r"dan\b|ni\b|ga\b|da\b|[A-ZЀ-Я])")
CODEY = re.compile(r"^[a-z0-9_\-./#:?=&%+]+$|^https?://|^[.#]?[a-z][\w-]*(\s*[>+~,]\s*[.#]?[\w-]+)+$|[{};]\s*$|^\.[a-z]")
CSSY = re.compile(r"[a-z-]+\s*:\s*[^;]+;|^[@.#][\w-]+\s*\{|\bvar\(--|rgba?\(|px\b.*px\b")


def is_text(s: str) -> bool:
    if not S.has_words(s):
        return False
    t = s.strip()
    if CODEY.search(t) or CSSY.search(t):
        return False
    if re.fullmatch(r"[\w.-]+\.(js|css|png|svg|webp|html|json|pdf|ico|txt|xml)(\?.*)?", t):
        return False
    if re.search(r"<path|<svg|<circle|<rect|viewBox|\bd=\"M|stroke-", t) and not re.search(r"[A-Z][a-z]+ [a-z]", re.sub(r"<[^>]+>", "", t)):
        return False
    if re.fullmatch(r"[a-z][\w-]*", t):
        return False                       # kichik harfli bitta so'z — ko'pincha kod/qiymat (masalan 'boshlangich')
    letters = len(re.findall(r"[^\W\d_]", re.sub(r"<[^>]+>|\{\{.*?\}\}|\$\{.*?\}", "", t)))
    if letters < 2:
        return False
    if re.fullmatch(r"#[0-9A-Fa-f]{3,8}", t) or re.fullmatch(r"[A-Z0-9 _\-]+", t) and len(t) < 12:
        return False
    plain = re.sub(r"<[^>]+>|\{\{.*?\}\}|\$\{.*?\}|\{\d+\}", " ", t)
    if re.search(r"\b(the|you|your|what|would|shall|let's|nice|please|is|are|do|does)\b", plain, re.I) and \
            not re.search(r"o['ʻ‘’]|g['ʻ‘’]|\b(va|bilan|uchun|siz|bu|ham)\b", plain):
        return False                       # inglizcha matn (IELTS rejimi) — tarjima qilinmaydi
    if re.search(r"[А-Яа-яЁё]", plain) and not re.search(r"[A-Za-z]{3,}", plain):
        return False                       # ruscha matn
    return bool(UZ_HINT.search(t))


def tpl_files():
    for f in sorted(glob.glob(os.path.join(ROOT, "templates", "*.html"))):
        b = os.path.basename(f)
        if b.startswith(("admin", "_admin")):
            continue
        yield b, open(f, encoding="utf-8").read()


def js_files():
    for f in sorted(glob.glob(os.path.join(ROOT, "static", "*.js"))):
        b = os.path.basename(f)
        if b.startswith("admin") or b in J.SKIP_FILES:
            continue
        yield b, open(f, encoding="utf-8").read()


def jinja_literals(src):
    for kind, t in S.tokenize(src):
        if kind not in ("jexpr", "jstmt"):
            continue
        for lit, before in J.jinja_string_literals(t):
            if J.jinja_literal_is_display(lit, before) and is_text(lit):
                yield lit


PY_FILES = ["main.py", "database.py", "payments.py", "exam_rules.py", "scoring.py", "seo.py", "news.py",
            "features215.py", "exam_db.py", "ielts_topics.py", "auth.py", "oauth_google.py", "turnstile.py", "static_questions.py"]


def py_strings():
    for fn in PY_FILES:
        p = os.path.join(ROOT, fn)
        if not os.path.exists(p):
            continue
        tree = ast.parse(open(p, encoding="utf-8").read())
        skip = set()
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Module)) and node.body \
                    and isinstance(node.body[0], ast.Expr) and isinstance(node.body[0].value, ast.Constant):
                skip.add(id(node.body[0].value))
            if isinstance(node, ast.Call):
                f = node.func
                base = getattr(getattr(f, "value", None), "id", "")
                if base in ("logger", "logging", "_log", "log", "re", "_re", "os") or getattr(f, "id", "") == "print":
                    for a in ast.walk(node):
                        skip.add(id(a))
            if isinstance(node, ast.JoinedStr):
                for a in ast.walk(node):
                    if a is not node:
                        skip.add(id(a))
        for node in ast.walk(tree):
            if id(node) in skip:
                continue
            s = None
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                s = node.value
            elif isinstance(node, ast.JoinedStr):
                parts, k = [], 0
                for v in node.values:
                    if isinstance(v, ast.Constant):
                        parts.append(str(v.value).replace("{", "{{").replace("}", "}}"))
                    else:
                        parts.append("{%d}" % k)
                        k += 1
                s = "".join(parts)
            if not s or len(s) > 600 or not is_text(s):
                continue
            if re.search(r"SELECT |INSERT |UPDATE |DELETE |CREATE |<svg|=>|\bdef |\(\?[:<!=]|\\[dswb]", s):
                continue
            if "/" in s and " " not in s:
                continue
            yield fn, s


def db_strings(dbpath):
    if not dbpath or not os.path.exists(dbpath):
        return
    c = sqlite3.connect(dbpath)
    for (t,) in c.execute("select distinct topic from questions where topic is not null and topic != ''"):
        if is_text(t):
            yield t
    try:
        for (t,) in c.execute("select distinct title from topics"):
            if t and is_text(t):
                yield t
    except Exception:  # noqa: BLE001
        pass


def main():
    dbpath = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "longouz_web.db")
    keys: dict[str, set] = {}

    def add(k, cat):
        k = S.norm(k)
        if k:
            keys.setdefault(k, set()).add(cat)

    for b, src in tpl_files():
        for st, en, txt, kind in S.segments(src):
            add(txt, "tpl")
        for lit in jinja_literals(src):
            add(lit, "jlit")
        for body in J.inline_scripts(src):
            for lit in J.literals(body):
                if J.is_display(body, lit):
                    for st, en, key in J.units(lit.raw):
                        key = J._unescape(key, lit.quote)
                        if is_text(key):
                            add(key, "js")
    for b, src in js_files():
        for lit in J.literals(src):
            if J.is_display(src, lit):
                for st, en, key in J.units(lit.raw):
                    key = J._unescape(key, lit.quote)
                    if is_text(key):
                        add(key, "js")
    for fn, s in py_strings():
        add(s, "py")
    for t in db_strings(dbpath):
        add(t, "db")
    out = {k: sorted(v) for k, v in sorted(keys.items())}
    json.dump(out, open(os.path.join(ROOT, "i18n", "keys.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(len(out), "kalit;", sum(len(k) for k in out), "belgi")
    for lang in ("ru", "en", "tr"):
        p = os.path.join(ROOT, "i18n", f"{lang}.json")
        have = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
        miss = [k for k in out if k not in have]
        with open(os.path.join(ROOT, "i18n", f"missing_{lang}.txt"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(miss))
        print(lang, "yetishmaydi:", len(miss))


if __name__ == "__main__":
    main()
