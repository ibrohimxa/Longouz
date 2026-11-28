"""v275: tarjima manbalaridan i18n/<til>.json lug'atlarini yig'adi va tekshiradi.

Manba: i18n/src/*.tsv — har qatorda: <o'zbekcha kalit>\\t<ru>\\t<en>\\t<tr>  (bo'sh katak — tarjima yo'q)
Kirill (uzc) lug'ati kalitlardan avtomatik transliteratsiya qilinadi (i18n/uzc_fix.tsv — qo'lda tuzatishlar).

Ishlatish:  python tools/i18n_build.py
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import i18n  # noqa: E402
import i18n_seg as S  # noqa: E402

TAG = re.compile(r"<[^>]+>")
JX = re.compile(r"\{\{.*?\}\}|\{%.*?%\}", re.S)
JS = re.compile(r"\$\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}")
PH = re.compile(r"\{\d+\}")


def _strip_lits(x: str) -> str:
    return re.sub(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"", "''", x)


def shape_ok(k: str, v: str) -> str:
    """Bo'sh satr — to'g'ri; aks holda xato sababi."""
    kt = sorted(re.sub(r"\s+", " ", t) for t in TAG.findall(k))
    vt = sorted(re.sub(r"\s+", " ", t) for t in TAG.findall(v))
    if kt != vt:
        return "teglar mos emas"
    if sorted(_strip_lits(x) for x in JX.findall(k)) != sorted(_strip_lits(x) for x in JX.findall(v)):
        return "Jinja ifodalari mos emas"
    if sorted(JS.findall(k)) != sorted(JS.findall(v)):
        return "${} ifodalari mos emas"
    if sorted(PH.findall(k)) != sorted(PH.findall(v)):
        return "{n} o'rinlari mos emas"
    return ""


def main():
    keys = json.load(open(os.path.join(ROOT, "i18n", "keys.json"), encoding="utf-8"))
    out = {"ru": {}, "en": {}, "tr": {}}
    bad = []
    for f in sorted(glob.glob(os.path.join(ROOT, "i18n", "src", "*.tsv"))):
        for ln, line in enumerate(open(f, encoding="utf-8"), 1):
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            cols = line.split("\t")
            k = S.norm(cols[0])
            for lang, v in zip(("ru", "en", "tr"), cols[1:4]):
                v = v.strip()
                if not v or (v == k and "{{" not in k and not re.search(r"\{\d+\}", k)):
                    continue
                err = shape_ok(k, v)
                if err:
                    bad.append(f"{os.path.basename(f)}:{ln} [{lang}] {err}: {k[:70]}")
                    continue
                out[lang][k] = v
    for lang, d in out.items():
        with open(os.path.join(ROOT, "i18n", f"{lang}.json"), "w", encoding="utf-8") as fh:
            json.dump(dict(sorted(d.items())), fh, ensure_ascii=False, indent=0)
        miss = [k for k in keys if k not in d]
        print(f"{lang}: {len(d)} tarjima, {len(miss)} kalit tarjimasiz")
    # kirill
    fixes = {}
    fp = os.path.join(ROOT, "i18n", "uzc_fix.tsv")
    if os.path.exists(fp):
        for line in open(fp, encoding="utf-8"):
            if "\t" in line and not line.startswith("#"):
                a, b = line.rstrip("\n").split("\t", 1)
                fixes[S.norm(a)] = b.strip()
    uzc = {}
    allk = dict(keys)
    for k in out["ru"]:
        allk.setdefault(k, ["src"])
    for k, cats in allk.items():
        if k in fixes:
            uzc[k] = fixes[k]
            continue
        # kirill: shablon matni yoki ruscha tarjimasi bor (ya'ni qo'lda "ko'rinadigan matn" deb tasdiqlangan) kalitlar
        if "tpl" in cats or "jlit" in cats or k in out["ru"]:
            c = i18n.to_cyrillic(k)
            if c != k:
                uzc[k] = c
    with open(os.path.join(ROOT, "i18n", "uzc.json"), "w", encoding="utf-8") as fh:
        json.dump(dict(sorted(uzc.items())), fh, ensure_ascii=False, indent=0)
    print(f"uzc: {len(uzc)} transliteratsiya")
    if bad:
        print(f"\n{len(bad)} ta xato tarjima (o'tkazib yuborildi):")
        for b in bad:
            print("  " + b)


if __name__ == "__main__":
    main()
