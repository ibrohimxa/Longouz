"""LongoUZ — tarif xaridi (v244).

Narxlar (yagona manba — barcha sahifalar shu yerdan oladi):
  Pro   — 25 000 so'm/oy, yillik 2% chegirma
  Ultra — 40 000 so'm/oy, yillik 5% chegirma

Hozircha to'lov provayderi (Click/Payme) ulanmagan: karta kiritilib «sotib olinganda» PUL YECHILMAYDI,
lekin xarid bazaga yoziladi va tanlangan tarif darhol ochiladi.

XAVFSIZLIK: karta to'liq raqami va CVV hech qachon saqlanmaydi (bu qonunan taqiqlangan — PCI DSS).
Bazaga faqat: karta turi (UzCard/HUMO/Visa/Mastercard), niqoblangan raqam (8600 •••• •••• 1234), amal muddati, karta egasi ismi.
"""
from __future__ import annotations

import os
import re
import time
from datetime import date, datetime, timedelta

from sqlalchemy import Date, DateTime, Integer, String, desc, func, select, update
from sqlalchemy.orm import Mapped, mapped_column

import database as db

PRICES = {"pro": 25000, "ultra": 40000}
YEARLY_DISCOUNT = {"pro": 2, "ultra": 5}
PLAN_NAMES = {"free": "Bepul", "pro": "Pro", "ultra": "Ultra"}


def fmt_sum(n: int) -> str:
    return f"{int(n):,}".replace(",", " ")


def yearly_price(plan: str) -> int:
    return int(round(PRICES[plan] * 12 * (100 - YEARLY_DISCOUNT[plan]) / 100))


def price_info() -> dict:
    """Shablonlar uchun: plan_prices.pro.monthly_label va hokazo."""
    out = {}
    for p, m in PRICES.items():
        y = yearly_price(p)
        out[p] = {"monthly": m, "yearly": y, "discount": YEARLY_DISCOUNT[p], "full_year": m * 12,
                  "monthly_label": f"{fmt_sum(m)} so'm/oy", "yearly_label": f"{fmt_sum(y)} so'm/yil",
                  "monthly_num": fmt_sum(m), "yearly_num": fmt_sum(y), "save": fmt_sum(m * 12 - y)}
    out["max_discount"] = max(YEARLY_DISCOUNT.values())
    return out


class PlanPurchase(db.Base):
    __tablename__ = "plan_purchases"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, index=True)
    plan: Mapped[str] = mapped_column(String(10))
    cycle: Mapped[str] = mapped_column(String(10), default="monthly")      # monthly | yearly
    amount: Mapped[int] = mapped_column(Integer, default=0)                # so'm
    card_brand: Mapped[str] = mapped_column(String(20), default="")
    card_mask: Mapped[str] = mapped_column(String(32), default="")         # 8600 •••• •••• 1234
    card_exp: Mapped[str] = mapped_column(String(5), default="")           # MM/YY
    card_holder: Mapped[str] = mapped_column(String(80), default="")
    status: Mapped[str] = mapped_column(String(16), default="demo")        # demo = provayder hali ulanmagan
    valid_until: Mapped[date | None] = mapped_column(Date, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)


_ready = False


async def _ensure() -> None:
    global _ready
    if not _ready:
        async with db.engine.begin() as conn:
            await conn.run_sync(lambda c: db.Base.metadata.create_all(c, tables=[PlanPurchase.__table__]))
        _ready = True


def card_brand(d: str) -> str:
    """Karta turi raqam boshidan (BIN) aniqlanadi. Tartib muhim: 5614 (UzCard) Mastercard'dan oldin, 2200–2204 (Mir) undan oldin."""
    if d.startswith("8600") or d.startswith("5614"):
        return "UzCard"
    if d.startswith("9860"):
        return "HUMO"
    if re.match(r"^220[0-4]", d):
        return "Mir"
    if d.startswith("4"):
        return "Visa"
    if re.match(r"^(5[1-5]|2(2[2-9]|[3-6]\d|7[01]|720))", d):
        return "Mastercard"
    if re.match(r"^3[47]", d):
        return "American Express"
    if re.match(r"^35(2[89]|[3-8]\d)", d):
        return "JCB"
    if d.startswith("62") or d.startswith("81"):
        return "UnionPay"
    if re.match(r"^(50|5[6-9]|6[0-9])", d):
        return "Maestro"
    return "Karta"


def _luhn_ok(d: str) -> bool:
    total, alt = 0, False
    for ch in reversed(d):
        n = int(ch)
        if alt:
            n *= 2
            if n > 9:
                n -= 9
        total += n
        alt = not alt
    return total % 10 == 0


def validate_card(number: str, exp: str) -> tuple[str, str, str]:
    """(raqam, OO/YY, xato). v245: faqat karta raqami (16 xona) va amal muddati (oy/yil) talab qilinadi; CVV ixtiyoriy."""
    d = re.sub(r"\D", "", number or "")
    need = 15 if card_brand(d) == "American Express" else 16
    if len(d) != need:
        return d, "", f"Karta raqamini to'liq kiriting ({need} ta raqam)."
    m = re.match(r"^\s*(\d{1,2})\s*/\s*(\d{2})\s*$", exp or "")
    if not m or not 1 <= int(m.group(1)) <= 12:
        return d, "", "Amal muddatini OO/YY ko'rinishida kiriting (masalan 08/28)."
    return d, f"{int(m.group(1)):02d}/{m.group(2)}", ""


def mask(d: str) -> str:
    return f"{d[:4]} •••• •••• {d[-4:]}"


async def record_purchase(user_id: int, plan: str, cycle: str, card_number: str, card_exp: str, holder: str) -> PlanPurchase:
    """Xaridni yozadi va tarifni ochadi (to'lov provayderi hali ulanmagan)."""
    await _ensure()
    cycle = "yearly" if cycle == "yearly" else "monthly"
    amount = yearly_price(plan) if cycle == "yearly" else PRICES[plan]
    until = date.today() + timedelta(days=365 if cycle == "yearly" else 30)
    p = PlanPurchase(user_id=user_id, plan=plan, cycle=cycle, amount=amount, card_brand=card_brand(card_number),
                     card_mask=mask(card_number), card_exp=card_exp, card_holder=(holder or "").strip()[:80],
                     status="demo", valid_until=until)
    async with db.async_session() as s:
        s.add(p)
        await s.commit()
        await s.refresh(p)
    await db.admin_set_user_plan(user_id, plan)
    try:
        await db.create_notification(user_id, "plan", title=f"{PLAN_NAMES[plan]} tarifi ochildi",
                                     body=f"{PLAN_NAMES[plan]} ({'yillik' if cycle == 'yearly' else 'oylik'}) tarifingiz faollashdi. "
                                          f"Karta: {p.card_mask}. Omadli o'qishlar!")
    except Exception:  # noqa: BLE001
        pass
    return p


# ---------------------------------------------------------------------------
# v279: YANGI YIL SOVG'ASI — Pro 2 oy bepul (karta kerak emas, har hisobga bir marta).
# Olish muddati PROMO_LAST_DAY gacha; muddati tugagach hisob o'zi Free'ga qaytadi.
# Muhit sozlamasi: LZ_PROMO=0 — o'chiradi; LZ_PROMO_UNTIL=2027-02-15 — oxirgi kunni o'zgartiradi.
# ---------------------------------------------------------------------------
PROMO_PLAN = "pro"
PROMO_MONTHS = 2
PROMO_LAST_DAY = date(2027, 1, 31)
_promo_cache: dict[int, tuple[float, date | None]] = {}


def _today() -> date:
    return (datetime.utcnow() + timedelta(hours=5)).date()   # Toshkent vaqti


def _promo_last_day() -> date:
    try:
        return date.fromisoformat((os.getenv("LZ_PROMO_UNTIL") or "").strip())
    except ValueError:
        return PROMO_LAST_DAY


def _add_months(d: date, n: int) -> date:
    y, m = divmod(d.month - 1 + n, 12)
    y, m = d.year + y, m + 1
    last = (date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)).day
    return date(y, m, min(d.day, last))


def promo_info() -> dict | None:
    """Shablonlar uchun: taklif ochiq bo'lsa {'until': '31.01.2027', 'months': 2}, aks holda None."""
    if os.getenv("LZ_PROMO", "1").strip().lower() in ("0", "off", "false", "no") or _today() > _promo_last_day():
        return None
    return {"until": _promo_last_day().strftime("%d.%m.%Y"), "months": PROMO_MONTHS}


async def _promo_row(s, user_id: int):
    return (await s.execute(select(PlanPurchase).where(PlanPurchase.user_id == user_id, PlanPurchase.status.in_(("promo", "promo_end")))
                            .order_by(desc(PlanPurchase.id)).limit(1))).scalar_one_or_none()


async def promo_state(user) -> dict:
    """{'can_claim': bool, 'active_until': '..' yoki ''} — tariflar sahifasi uchun."""
    await _ensure()
    async with db.async_session() as s:
        row = await _promo_row(s, user.id)
    live = bool(row and row.status == "promo" and row.valid_until and row.valid_until >= _today())
    return {"can_claim": user.plan == "free" and (live or (row is None and promo_info() is not None)),
            "active_until": row.valid_until.strftime("%d.%m.%Y") if live and user.plan == PROMO_PLAN else ""}


async def _grant(user_id: int) -> date | None:
    """Sovg'ani BIR MARTA beradi. Tarif va xarid yozuvi bitta tranzaksiyada: faqat Free hisobni Pro qilgan so'rov yozuv qo'shadi,
    shu sababli bir vaqtda kelgan ikki so'rov sovg'ani ikki marta bermaydi."""
    until = _add_months(_today(), PROMO_MONTHS)
    async with db.async_session() as s:
        res = await s.execute(update(db.WebUser).where(db.WebUser.id == user_id, db.WebUser.plan == "free").values(plan=PROMO_PLAN))
        if res.rowcount != 1:
            await s.rollback()
            return None
        s.add(PlanPurchase(user_id=user_id, plan=PROMO_PLAN, cycle="monthly", amount=0, card_holder="Yangi yil sovg'asi",
                           status="promo", valid_until=until))
        await s.commit()
    db._cache_invalidate(user_id)
    _promo_cache.pop(user_id, None)
    try:
        await db.create_notification(user_id, "plan", title="Yangi yil sovg'asi: Pro ochildi",
                                     body=f"Pro tarifi sizga {until.strftime('%d.%m.%Y')} gacha bepul. Muddat tugagach hisobingiz "
                                          "o'zi Free tarifga qaytadi, hech qanday pul yechilmaydi. Yangi yil muborak!")
    except Exception:  # noqa: BLE001
        pass
    return until


_no_gift: dict[int, float] = {}   # sovg'asini avval olgan Free hisoblar (har sahifada bazaga bormaslik uchun)


async def auto_gift(user) -> str:
    """Kabinetga kirgan Free hisobga sovg'ani o'zi beradi. Berilsa — tugash sanasi ('28.02.2027'), aks holda ''."""
    if user.plan != "free" or not user.onboarding_done or promo_info() is None:
        return ""
    now = time.monotonic()
    if now - _no_gift.get(user.id, -1e9) < 600:
        return ""
    await _ensure()
    async with db.async_session() as s:
        row = await _promo_row(s, user.id)
    if row is not None:                      # sovg'a har hisobga bir marta
        if len(_no_gift) > 5000:
            _no_gift.clear()
        _no_gift[user.id] = now
        return ""
    until = await _grant(user.id)
    return until.strftime("%d.%m.%Y") if until else ""


async def claim_promo(user) -> bool:
    """Tariflar sahifasidagi tugma: hali olinmagan bo'lsa beradi, muddati tugamagan bo'lsa qayta yoqadi (muddat uzaymaydi)."""
    if not (await promo_state(user))["can_claim"]:
        return False
    async with db.async_session() as s:
        row = await _promo_row(s, user.id)
    if row is None:
        return await _grant(user.id) is not None
    await db.admin_set_user_plan(user.id, PROMO_PLAN)
    _promo_cache.pop(user.id, None)
    return True


async def expire_promo(user) -> bool:
    """Sovg'a muddati tugagan bo'lsa hisobni Free'ga qaytaradi (True). Karta bilan olingan yoki admin bergan tarifga tegmaydi."""
    if user.plan != PROMO_PLAN:
        return False
    now = time.monotonic()
    hit = _promo_cache.get(user.id)
    if hit is None or now - hit[0] > 600:
        await _ensure()
        async with db.async_session() as s:
            row = (await s.execute(select(PlanPurchase).where(PlanPurchase.user_id == user.id)
                                   .order_by(desc(PlanPurchase.id)).limit(1))).scalar_one_or_none()
        if len(_promo_cache) > 5000:
            _promo_cache.clear()
        hit = (now, row.valid_until if row is not None and row.status == "promo" else None)
        _promo_cache[user.id] = hit
    if hit[1] is None or hit[1] >= _today():
        return False
    async with db.async_session() as s:
        row = await _promo_row(s, user.id)
        if row is not None and row.status == "promo":
            row.status = "promo_end"
            await s.commit()
    _promo_cache.pop(user.id, None)
    await db.admin_set_user_plan(user.id, "free")
    try:
        await db.create_notification(user.id, "plan", title="Bepul Pro muddati tugadi",
                                     body="Yangi yil sovg'asi muddati tugadi va hisobingiz Free tarifga qaytdi. Natijalaringiz saqlanib qoldi.")
    except Exception:  # noqa: BLE001
        pass
    return True


async def list_purchases(limit: int = 200) -> dict:
    await _ensure()
    async with db.async_session() as s:
        rows = (await s.execute(select(PlanPurchase, db.WebUser.first_name, db.WebUser.email)
                                .join(db.WebUser, db.WebUser.id == PlanPurchase.user_id, isouter=True)
                                .order_by(desc(PlanPurchase.id)).limit(limit))).all()
        totals = dict((await s.execute(select(PlanPurchase.plan, func.count()).group_by(PlanPurchase.plan))).all())
        summ = int((await s.execute(select(func.coalesce(func.sum(PlanPurchase.amount), 0)))).scalar() or 0)
    return {"items": [{"p": p, "name": n or "", "email": e or ""} for p, n, e in rows], "totals": totals, "sum": summ}
