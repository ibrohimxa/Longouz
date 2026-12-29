## v279 — 2026-12-29
- **Yangi yil sovg'asi: Pro 2 oy bepul.** Free hisob kabinetga kirganda (yangi yoki eski, email yoki Google orqali) Pro o'zi ochiladi va ekranda bir marta tabrik oynasi chiqadi. Muddat kirgan kundan 2 oy; tugagach hisob o'zi Free'ga qaytadi. Har hisobga bir marta. Pro/Ultra hisoblarga tegilmaydi.
- Sovg'a 31.01.2027 gacha beriladi. Vercel sozlamalari: `LZ_PROMO=0` — o'chirish, `LZ_PROMO_UNTIL=2027-02-15` — oxirgi kunni o'zgartirish. Berilgan sovg'alar admin paneldagi to'lovlar ro'yxatida "Sovg'a (bepul)" deb ko'rinadi.
- **AI limitlari oshirildi:** Pro 30 dan 60 ga, Ultra 90 dan 180 ga (5 soatda). Free o'zgarmadi.
- Bosh sahifa, ro'yxatdan o'tish, tariflar va Pro oynasida sovg'a haqida yozuv (5 tilda).
- Boyqush logotipiga kichik, qiyshiq yangi yil qalpoqchasi — barcha joyda. Boyqushning o'lchami va joyi o'zgarmadi.

## v278 — 2026-12-29
- Kabinetdagi yon panel yana qotib turadi: sahifa pastga tushirilganda tepaga ko'tarilib ketmaydi (v277 dagi qor qirrasi uni bekor qilib qo'ygan edi).

## v277 — 2026-12-29
- **Qishki / Yangi yil ko'rinishi** butun ommaviy saytda: bosh sahifa, kirish, ro'yxatdan o'tish, kabinet, testlar, AI repetitor, tariflar, profil, yordam va boshqa barcha sahifalar. Admin panel o'zgarmadi.
- Yog'ayotgan qor animatsiyasi (oldingi va orqa qatlam), kartalar ustida qor qirralari, archa chiroqlari, qor odam, sovg'alar, LongoUZ kitobini o'qiyotgan robot, uycha manzarasi, Qorbobo banneri.
- Tungi rejim — oydin kecha, kunduzgi rejim — quyoshli qishki kun (alohida rasmlar).
- Kabinet tepasida va kirish sahifalarida qor tugmasi: yog'ayotgan qorni yoqadi/o'chiradi, tanlov eslab qolinadi. "Harakatni kamaytirish" yoqilgan qurilmada qor qimirlamaydi. Test ishlash sahifasida qor faqat fonda.
- AI chat oynasi tepasidagi yumaloq nur o'rniga avvalgidek boyqush logotipi qaytarildi. Boyqush logotipining o'zi hech qayerda o'zgarmadi.
- Yangi matnlar 5 tilda (i18n/src/winter.tsv).
- Bayramdan keyin o'chirish: Vercel'da `LZ_WINTER=0` muhit sozlamasi — sayt avvalgi ko'rinishiga qaytadi. Fayllar: static/winter.css, static/winter.js, static/winter/*.webp.

## v276 — 2026-11-29
- Bosh sahifada (telefonda) til menyusi ochilganda tillar ko'rinmay qolardi — tuzatildi: UZ tugmasini bosganda 5 til pastga ochiladi va istalganini tanlash mumkin.

## v275 — 2026-11-28
- **Til tanlash**: saytda 5 til — O'zbekcha (asosiy), Ўзбекча (kirill), Русский, English, Türkçe. Tepadagi menyuda bayroq rangli UZ · ЎЗ · RU · EN · TR tugmasi; tanlov eslab qolinadi. Admin panel o'zgarmaydi (doim o'zbekcha).
- Saytdagi barcha matnlar tanlangan tilga o'giriladi: sahifalar, menyular, tugmalar, xabarlar, mavzu nomlari, formulalar varag'i, davriy jadval, brauzer oynalari.
- **Savollar** ham tanlangan tilda (matematika, fizika, kimyo, biologiya, tarix). Ingliz, rus va ona tili savollari o'girilmaydi — ular shu tilning o'zini tekshiradi. Bazadagi yangi matnlar Gemini orqali bir marta tarjima qilinib, bazada saqlanadi (i18n_cache).
- **AI ustoz** va IELTS baholashlari tanlangan tilda javob beradi; ovoz ham shu tilda.
- **Telefonlar** (J1 mini 320px dan Redmi Note 8 393px gacha): sarlavha tugmalari sig'adi, hech narsa ekrandan chiqmaydi; pastki menyuda nomlar "..." bilan kesilmaydi, ikki qatorga o'raladi.
- **Logotip**: boyqush va "LongoUZ" yozuvi yaqinlashtirildi, yozuv biroz kichikroq.
- Lug'atlar: i18n/*.json; yangi matn qo'shilsa — `python tools/i18n_extract.py`, tarjimani i18n/src/*.tsv ga yozib `python tools/i18n_build.py`.

## v274 — 2026-11-28
- Tarif oynasidagi karta: turi raqam boshidan jonli aniqlanadi va karta rangi/belgisi o'zgaradi. Boshida UzCard; 8600/5614 UzCard, 9860 HUMO, 4 Visa, 51–55 va 2221–2720 Mastercard, 2200–2204 Mir, 62 UnionPay, 34/37 American Express (15 xona), 35 JCB, 50/56–69 Maestro, boshqasi — "Karta".
- Server ham shu turlarni taniydi (xarid yozuvida to'g'ri tur saqlanadi).

## v273 — 2026-11-28
- Telefonda ruscha/aralash matn qolib ketishi tuzatildi: eski til cookie'si (lz_lang) va keshdagi lug'atlar avtomatik tozalanadi, eski keshlangan sahifa o'zini yangilaydi.
- HTML sahifalar endi keshlanmaydi (Cache-Control: no-cache) — yangilanishlar telefonda darhol ko'rinadi.
- Moslashuvchanlik: 360px telefonda ham "LongoUZ" yozuvi ko'rinadi; 860–1180px da menyu logotip ustiga chiqmaydi.

## v272 — 2026-11-28
- Qaytarilgan uchta narsa qayta qo'yildi:
  - Google orqali kirgandan keyin parol qayta so'ralmaydi (lz_just_in belgisi).
  - Aniq baholash: IRT uslubidagi taxminiy ball, 15 tadan kam savolda daraja berilmaydi, qattiqroq IELTS/CEFR jadvallari.
  - Ro'yxatdan o'tish sahifasi: boyqush atrofidagi keskin och yashil chegara o'rniga yumshoq nur.

## v271 — 2026-11-28
- Egasining so'rovi bilan sayt v266 holatiga to'liq qaytarildi: v267–v270 (tillar, profil rasmi/ko'rinish, to'lqinlar, neon ranglar, yangi baholash, yangi savollar kodi, ochilish ekrani o'zgarishlari) bekor qilindi.

## v256 — hamkorlar qatori "Qanday ishlaydi" ustiga ko'chirildi; telefon/planshet/kompyuter uchun moslashtirildi

## v255
- Bosh sahifa: «Bizning hamkorlarimiz» sekin aylanuvchi qator (LongoUz, SAT by Usmon, Saidxonov Academy, GitHub, Vercel). Sichqoncha ustiga kelsa to'xtaydi va kartochka oqdan yashilga o'tadi.

## v254
- Bosh sahifa: «9 000+ savol» tepasidagi odam rasmlari olib tashlandi.

## v252
- robots.txt: bosh sahifa yuklaydigan ochiq /api manzillari (yangiliklar, statistika) Googlebot uchun ochildi.
- Sayt nomi qidiruvda «LongoUz» ko'rinishida (WebSite, og:site_name).

## v251
- Qidiruvdagi sarlavhalar qisqartirildi: bosh sahifa «LongoUz», boshqalari «Fanlar | LongoUz» ko'rinishida.

## v250
- **Manzillar inglizchaga**: /dashboard, /tests, /tutor, /profile, /plans, /billing, /support, /subjects, /about, /register, /login va h.k. Eski o'zbekcha manzillar avtomatik (301) yangisiga yo'naltiriladi; fan sahifalari /subjects/mathematics, /subjects/uzbek-language …
- **Admin manzili yashirildi**: yo'l kodda yozilmagan (muhit o'zgaruvchisi), ommaviy HTML/JS da izi yo'q, admin fayllari kirmagan odamga 404.
- **Doim kirish so'raladi**: sessiya brauzer yopilganda tugaydi; manzil qo'lda yozilsa yoki xatcho'pdan ochilsa avtomatik kirib ketmaydi.
- **LongoAI**: istalgan mavzuda chuqur o'ylab javob beradi (yuqori fikrlash darajasi), matn o'qish tezligida chiqadi.

## v249 — admin panel kichik telefonlarga to'liq moslashtirildi
- Admin paneldagi barcha jadvallar (foydalanuvchilar, xabarlar, to'lovlar, savollar banki, tekshiruv, jurnal, sertifikatlar va boshqalar) telefonda kartochkaga aylanadi: har bir qiymat oldida ustun nomi yoziladi, hech bir ustun ekrandan chiqib yashirinmaydi.
- Yorliqlar qatori, Moklar fanlari va mavzu qo'shish yorliqlari endi yon tomonga aylanmaydi — qatorga o'raladi.
- Pastki menyuda telefon uchun qisqa nomlar (Bosh, Tahlil, Odamlar …), «Yana» menyusida uzun nomlar ikki qatorga o'raladi.
- Formalar, tanlov maydonlari va tugmalar 320 px ekranga sig'adi (Kalitlar sahifasidagi tanlov ham).
- 26 ta admin sahifasi 320 va 360 px kenglikda avtomatik tekshirildi: ekrandan chiqib ketgan element qolmadi.

## v248 — Google va sun'iy intellektlar saytni topadigan qilindi
- /robots.txt: Google, Bing, Yandex hamda AI botlari (GPTBot, Google-Extended, ClaudeBot, PerplexityBot va boshqalar) ochiq sahifalarni o'qiy oladi; shaxsiy sahifalar yopiq.
- /sitemap.xml, /llms.txt va /llms-full.txt (AI uchun sayt, fanlar va mavzular haqida aniq ma'lumot).
- Yangi ochiq sahifalar: /fanlar, /fanlar/<fan> (8 ta fan, sinflar bo'yicha mavzular ro'yxati), /haqida (savol-javob bilan).
- Bosh sahifa va yangi sahifalarga title, description, canonical, Open Graph va JSON-LD (EducationalOrganization, WebSite, FAQPage, Course, BreadcrumbList).
- IndexNow: har yangi versiyada Bing, Yandex va boshqa qidiruv tizimlariga sahifalar avtomatik yuboriladi; admin paneldan qo'lda ham yuborish mumkin.
- Admin → Sozlamalar → «Qidiruv tizimlari»: Google Search Console, Bing va Yandex tasdiqlash kodini kiritish (domen sotib olish shart emas).

## v247 — barcha fanlarga yangi savollar va xato savollar tuzatildi
- 8 ta fanning 10 tadan kam savolli barcha mavzulariga (240 dan ortiq mavzu) DTM 2026 / milliy sertifikat uslubida 600 ga yaqin yangi savol qo'shildi: tarix, biologiya, kimyo, fizika, matematika, ona tili va adabiyot, rus tili, ingliz tili. Bazada jami ~9 000 savol.
- Matematika, fizika va kimyo savollari hisob-kitob bilan tekshirildi.
- Xato yoki chala savollar tuzatildi: oldingi savolga bog'liq kontekstsiz savollar to'liq shartli qilindi; ona tili va adabiyotda noto'g'ri javoblar («Kitobxon» o'zagi, «Shahar tinch uxladi» — metonimiya, Go'ro'g'li turkumi, «Kecha va kunduz», Said Ahmadning «Qirq besh kun» kitobi) va tarixdagi shubhali sanalar aniq faktlarga almashtirildi; imlo xatolari tuzatildi.
- Admin yoki LongoAI tahrirlagan savollar endi baza yangilanganda qaytarib yozilmaydi va nofaol bo'lib qolmaydi.

## v246 — Moklar bo'limi, test ko'rinishida tahrirlash, admin moslashuvi
- Admin → «Moklar»: fan → mavzu ro'yxati (tartib/nom/ko'p/kam/yangi bo'yicha saralash, qidiruv). Mavzu bosilsa savollari pastga ochiladi; «Ko'rish» va «Tahrirlash» tugmalari.
- Tahrirlash test yechish ko'rinishida ochiladi: savollar ketma-ket, tahrirlash rejimi yoqilgan holda qoladi, saqlash hisoblagichi 1, 2, 3… o'sadi. «Chop etish» → Moklarga shu mavzu ochiq holda qaytadi, pastki o'ngda neon yashil «O'zgarishlar saqlandi» xabari.
- Muharrirda chizmani sichqoncha/barmoq bilan surish va burchagidan kattalashtirish, joylashuv (chap/markaz/o'ng), variant matni o'lchami va balandligi — saytda ham shunday ko'rinadi.
- Admin panel telefon uchun to'liq moslashtirildi, tungi/kunduzgi rejim tugmasi mobil menyuda ham bor. LongoAI sarlavhasi mobilda tuzatildi. «AI holati» bloki olib tashlandi.
- Statistika grafigi: har bir ko'rsatkich alohida rangda (yashil, ko'k, sariq, binafsha, qizil, moviy), legendada davr jami, nol qiymatlar xira, kun ustiga borganda hamma ko'rsatkich chiqadi.
- LongoAI yordamchi: javob jonli oqimda (qaysi amalni bajarayotgani, ishlash vaqti), matn asta-sekin yoziladi; yozilayotganda yuqoriga erkin aylantirish mumkin, «pastga» tugmasi bor.
- Kabinet chatida: «Ishlamoqda · X s» jonli soat va javob oxirida «O'yladi X s · jami Y s».
- AI tekshiruv: xato/to'liq bo'lmagan savolni ma'nosini aniqlab o'zi tuzatadi (sozlamada o'chirish mumkin).
- Ingliz tili: +256 savol, 8 ta yangi mavzu (used to, too/enough, causative, indirect questions, make/do, ish/iqtisod va tabiat lug'ati, although/despite/unless).
- Bosh sahifa: jonli statistika kartalari, so'nggi natijalar lentasi, Ultra yillik chegirma banneri, yangi hover effektlar.

## v245 — soddaroq karta oynasi, admin paroli
- Tarif oynasida faqat karta raqami (16 xona) va amal muddati (oy/yil) talab qilinadi; CVV ixtiyoriy va serverga yuborilmaydi. Karta kiritilgach tanlangan tarif darhol ochiladi.
- «Pul yechilmaydi» degan yozuvlar olib tashlandi (oyna, bildirishnoma, LongoAI javoblari, admin «To'lovlar»).
- Admin paroli egasining tanlovi bo'yicha qabul qilinadi (oshkor/qisqa parol cheklovi olib tashlandi); terib topishga qarshi himoya (5 xato → 30 daqiqa blok) saqlanadi.

## v244 — ranglar neon yashilga qaytdi, karta bilan tarif ochiladi, yangi narxlar
- v243 da qo'shilgan ko'k/sariq urg'ular (o'ylash animatsiyasi, formulalar, grafiklar, LongoAI sahifasi, statistika kartalari, admin grafigi, belgilar paneli) yana neon yashil.
- Tarif xaridi: karta (UzCard/HUMO/Visa/Mastercard) kiritilsa tanlangan tarif DARHOL ochiladi; hozircha pul yechilmaydi. Xarid bazaga yoziladi: tarif, oylik/yillik, summa, karta turi, niqoblangan raqam (8600 •••• •••• 1234), muddat, karta egasi. Karta to'liq raqami va CVV saqlanmaydi. Noto'g'ri yoki muddati o'tgan karta qabul qilinmaydi.
- Yangi narxlar: Pro 25 000 so'm/oy (yillik −2% = 294 000 so'm), Ultra 40 000 so'm/oy (yillik −5% = 456 000 so'm). Barcha sahifalar narxni bitta joydan (payments.py) oladi.
- Admin panelda «To'lovlar» bo'limi: barcha xaridlar ro'yxati.

## v243 — xavfsizlik, haqiqiy statistika, LongoAI (o'zi tekshiradi va javob beradi), formulalar va chizmalar
- **Xavfsizlik**:
  - To'lov teshigi yopildi: ilgari /tariflar va /checkout/register so'rovi bilan istalgan odam Pro/Ultra'ni TEKIN olardi, /api/balance/topup esa balansni bepul to'ldirardi. Endi to'lov tizimi ulanmaguncha (PAYMENTS_LIVE=true) pullik tarif faqat admin tomonidan yoqiladi; tanlangan tarif «so'rov» sifatida adminga (Xabarlar) tushadi. Karta maydonlari hech qayerga yuborilmaydi va oyna yopilganda tozalanadi.
  - Admin panel: GitHub tarixida ochiq qolgan eski parollar (va 10 belgidan qisqa parol) endi ISHLAMAYDI; parol o'zgarsa eski admin sessiyalari avtomatik bekor bo'ladi; noto'g'ri urinishlar bazada sanaladi (bir IP'dan 5 ta xato → 30 daqiqa blok); admin cookie faqat HTTPS va SameSite=Strict.
  - Boshqa saytdan yuborilgan yozish so'rovlari (CSRF) rad etiladi; /api/health endi foydalanuvchilar soni va xato matnini oshkor qilmaydi; admin va API javoblari keshlanmaydi, admin sahifalari qidiruv tizimidan yashirin; CSP kuchaytirildi.
- **Statistika**: sahifani yangilash (F5) endi raqamlarni oshirmaydi. «Tashrif» — 30 daqiqalik sessiya, «kishi» — kuniga bir marta sanaladigan noyob brauzer (barcha serverlar uchun bitta bazada). Yangi: hozir saytda (onlayn), test boshlandi / test tugadi (natija chiqdi), bugungi natija, yangi o'quvchilar. Admin panelda «Tashriflar va testlar» grafigi (7/14/30 kun), voronka, qurilmalar va qaytib kelganlar ulushi.
- **LongoAI (Gemini)**:
  - Shikoyat kelsa LongoAI savolni o'zi yechadi, kerak bo'lsa Google'da tekshiradi; xato aniq bo'lsa O'ZI tuzatadi (natijalar qayta hisoblanadi) va o'quvchiga tushuntirib yozadi; savol to'g'ri bo'lsa — nega to'g'ri ekanini aytadi.
  - «Yordam» xabarlariga odamdek javob beradi (hisobini, testlarini, bazani ko'rib); admin qarori kerak bo'lsa xabarni adminga ham belgilaydi.
  - Admin panelda yangi «LongoAI yordamchi» sahifasi: butun savollar bazasi, shikoyatlar, xabarlar, statistika, internet qidiruv va xotira vositalari; takliflar chiroyli kartalarda («Qo'llash» / «Hammasini qo'llash»); avtomatik ish sozlamalari va ishlar jurnali.
- **Chat**: javob bo'laklab (stream) keladi — birinchi so'zlar ~1 soniyada; formulalar chiroyli (KaTeX), funksiya grafiklari va geometrik shakllar chiziladi; ildiz, daraja, kasr, π, ≤ kabi belgilar paneli; yangi «o'ylamoqda» animatsiyasi (3 ko'k nuqta → aylana → boyqush logotipi 360° → yana nuqtalar).
- **Kalkulyator**: «Grafik» bo'limi (bir nechta funksiya, nollar, Oy bilan kesishish, yaqinlashtirish), natija oddiy kasr va ildiz ko'rinishida ham (0,75 = 3/4; 3,464 = 2√3), yangi tugmalar (∛, |x|, Cₙᵏ, 1/x), tg/ctg/arctg.
- **Admin panel**: yon menyu bo'limlarga ajratildi (Asosiy, LongoAI, Kontent, Aloqa, Tizim).

## v242 — ekranga moslik, yangi manzillar, tabiiy AI repetitor, AI tekshiruv, yangi savollar
- **Katta va o'rta ekranlar**: kabinet va yuqori panel noutbuklarda (1280–1680 px) juda yirik, QHD monitorlarda esa ikki marta kattalashgan edi (shrift + masshtab ustma-ust). Endi kabinet sahifalari ekran kengligi va balandligiga qarab bir tekis masshtablanadi; yon paneldagi «Chiqish» katta ekranda ham ko'rinadi. Admin panel o'zgarmagan.
- **Bosh sahifa**: saytga qayta kirganda doim bosh sahifa ochiladi (kirgan o'quvchi uchun tepada «Kabinet» tugmasi). Chiqishdan keyin ham bosh sahifa.
- **Sahifa manzillari yangilandi**: /kabinet, /testlar, /ustoz, /profil, /tariflar, /hisob, /yordam, /boshlash, /blok-test, /tahlil, /qollanma, /kirish, /royxat, /chiqish. Eski manzillar (/dashboard, /quiz, /login ...) yangisiga yo'naltiriladi. Kirmagan odam yopiq sahifani ochsa — ro'yxatdan o'tish sahifasiga yuboriladi (avval kirgan brauzer — kirish sahifasiga) va kirgach aynan o'sha sahifaga qaytadi. Admin panel manzili, /api va sertifikat havolalari o'zgarmagan.
- **Kirish / ro'yxatdan o'tish**: boyqush rasmlari foni ko'k-qoradan saytning asosiy to'q yashiliga o'tkazildi, atrofidagi kuchli neon o'rniga yumshoq yashil yog'du; kirish sahifasidagi rasm paneli va sarlavha foni ham yashil.
- **AI repetitor**: odamdek, do'stona suhbat — salomga salom, ortiqcha gapsiz darhol javob; «men o'zbek tilida gapiraman», «men sun'iy intellektman» kabi gaplar aytilmaydi (ko'rsatma + qo'shimcha filtr); o'quvchining uslubi va kayfiyatiga moslashadi, cho'zilib ketsa do'stona jamlaydi, o'ylanib qolsa shoshirmaydi. IELTS examiner rejimi tabiiyroq. Salomlashuv har safar boshqacha va kun vaqtiga mos.
- **Admin: «AI tekshiruv»** (yangi bo'lim): Gemini bazadagi barcha savollarni bo'laklab o'zi yechib ko'radi va aniq xatolarni ko'rsatadi (kalit xato, bir nechta to'g'ri javob, tushunarsiz savol va h.k.). Har topilmada: AI javobini qo'llash, tahrirlash, yashirish yoki «to'g'ri ekan». Fanlar bo'yicha savol, mavzu va mock soni ham shu yerda.
- **Yangi savollar (293 ta)**: rus tili — 202 ta (har mavzuga +6, 4 ta yangi mavzu: so'z tarkibi, urg'u, tire, XIX asr adabiyoti); matematika — 40 ta (eng kam savolli 10 mavzu); ona tili — 20 ta; IELTS — 31 ta (3 ta yangi Reading matni, lug'at, kollokatsiyalar).

## v241
- Ochilish ekrani: logotip, aylanuvchi chiziq, 0-100% ko'rsatkich, 3 soniya, yashil to'lish.
- Tugmalar atrofida suvdek aylanuvchi chegara (admin panelda yo'q).
- Tarif oynasi: karta bo'limi qoramtil yashil, to'lqinli fon. "Hozircha bepul/to'lov talab qilinmaydi" yozuvlari olib tashlandi.

## v240
- Tarif oynasi: tabiiy neon yashil (qoramtil emas), tun va kun uyg'un; barglar va tugma yashil.

## v239
- Neon yashil v235 darajasiga qaytarildi.

## v238
- Neon o'rtacha darajaga qaytarildi: yorqin yashil, lekin qamashtirmaydi.

## v237
- Neon darajasi pasaytirildi (ayniqsa kunduzgi rejim), to'lov tugmasi yumshoq yashil.

## v236
- "Pul yechilmaydi" ogohlantirishlari (balans, tarif, tarif oynasi) olib tashlandi.
- Tarif sotib olish oynasi ko'kdan tiniq yashilga o'tkazildi, ayrim detallar salgina ko'k.

# LongoUZ — versiyalar tarixi

Har yuborilgan zip: `longouz_v<N>.zip`, versiya raqami `VERSION` faylida.

## v235 — tezroq AI, tabiiy ovoz, kichik ekranlar, jonli ko'rsatkichlar, neon dizayn
- **AI repetitor «kalit sozlanmagan / javob bermadi»**: admin panelda saqlangan ESKI Gemini kaliti yangisini bosib turardi — tozalandi, endi Vercel'dagi yangi kalit ishlaydi.
- **Gemini tezligi**: o'lchov — gemini-3.8-flash 20 s+ (band), gemini-3.6-flash ~1,3 s, 3.5-flash-lite ~0,5 s. Asosiy model 3.6-flash; oddiy savolga deyarli o'ylamasdan (minimal), hisob-kitobga qisqa o'ylab javob; har model uchun 12 s chegara, keyin keyingisiga o'tadi; eskirgan gemini-2.5-flash olib tashlandi. Repetitor javobi 25 s o'rniga bir necha soniyada.
- **Admin AI (Studio, yordamchi, shikoyat tahlili)**: Gemini JSON rejimi va yetarli token — «javob bera olmadi» xatosi tuzatildi.
- **Repetitor ovozi**: robot ovoz o'rniga Gemini'ning jonli inson ovozi — erkak «Charon» (chuqur, xotirjam), ayol «Sulafat» (iliq, tabiiy). Gemini ishlamasa Microsoft neyron ovozi zaxira.
- **Kabinet va admin**: 5 ta jonli karta — necha marta ko'rilgan (bugun ham), necha kishi kirgan, o'quvchilar, yechilgan testlar, o'rtacha to'g'ri javob %; raqamlar sanab chiqadi, har 30 soniyada yangilanadi; neon ramka, sichqoncha bilan 3D egilish, kattalashish va yashil/ko'k yog'du.
- **Admin «AI holati» bloki**: bir bosishda har bir Gemini modeli tezligi, repetitor javobi va ovozni tekshirish.
- **Kichik telefonlar (320–360 px: Galaxy J1 mini, J2)**: sarlavha, tugmalar, pastki menyu, test variantlari, boyqush tugmasi, kabinet kartalari ixchamlashdi; kiritish maydonlarida ekran kattalashib ketmaydi.
- **Neon dizayn**: yashillar yanada to'yingan neon-tabiiy (tunda #1DEF6A, kunduzi #08D052); asosiy tugmalar va kartalar atrofida yashil yog'du; ma'lumot elementlarida neon ko'k.
- Kabinetda fan tanlanmagan bo'lsa «NONE» o'rniga «Fan».

## v234 — tiniq tabiiy yashil rang
- Saytdagi barcha yashil ranglar (450 ga yaqin joy: tugmalar, urg'ular, belgilar, chiziqlar, soyalar) moviy-yashildan tiniq, yorqin tabiiy yashilga (#22CC60 atrofida) o'tkazildi.
- Tungi fon qoramtir to'q yashil (#050F09), kartalar va chiziqlar ham yashil tusda; kirish/ro'yxatdan o'tish sahifalari foni moviy-qoradan qora-yashilga o'zgardi.
- Kunduzgi rejimda ham urg'u rangi ko'k emas, yashil; logotipdagi «UZ» hamma sahifada yashil.
- Barcha CSS/JS fayllar yangi versiya belgisi bilan — brauzer eski ranglarni keshdan ko'rsatmaydi.

## v233 — barcha AI Gemini'da, eng yangi model
- Barcha AI (repetitor, suzuvchi chat, ochiq javob tekshiruvi, Speaking/Writing baholash, admin Studio, AI yordamchi, shikoyat tahlili, PDF/rasm importi) endi faqat Gemini orqali ishlaydi — Claude kreditsiz bo'lgani uchun o'chirildi (kalit saqlanadi; qaytarish: `AI_PROVIDER=claude`).
- Asosiy model: `gemini-3.8-flash` (2026-yil sentabr, bepul tarifdagi eng yangi). Band bo'lsa navbat bilan: gemini-3.6-flash → gemini-flash-latest → gemini-3.5-flash-lite → gemini-2.5-flash.
- PDF va rasmdan savol import qilish endi Gemini bilan ham ishlaydi (avval faqat Claude bilan).
- Yangi kalitlar o'rnatildi: Gemini, Google kirish (Client ID/Secret), Anthropic.

## v232 — Cloudflare Turnstile olib tashlandi
- Kirish, ro'yxatdan o'tish va tarif oynasidan Cloudflare vidjeti, «Cloudflare Turnstile bilan himoyalangan» yozuvi va skripti butunlay olib tashlandi; server tekshiruvi ham o'chirildi. Botlardan himoya sifatida bir IP'dan daqiqasiga 10 ta urinish cheklovi qoladi. Kalitlar o'chirilmadi — kerak bo'lsa Vercel'da `TURNSTILE_ENABLE=true` bilan qaytariladi.

## v231 — kirish, ro'yxatdan o'tish va tarif sotib olish oqimi
- **Tarif sotib olgandan keyin qayta ro'yxatdan o'tish so'ralardi** — sababi: Cloudflare tekshiruvi (domen Cloudflare'da ruxsat etilmagan / vidjet yuklanmagan / forma qayta yuborilgan) o'tmasa, tarif oynasidagi forma ro'yxatdan o'tish sahifasiga «Bot ekanligingiz aniqlandi» xatosi bilan qaytarardi. Endi tekshiruv o'tmasa ham haqiqiy o'quvchi bloklanmaydi (IP bo'yicha cheklov qoladi) — hisob ochiladi, tarif faollashadi, fan tanlanadi va kabinetga o'tadi.
- **Email tekshiruvi**: email yozilganda darhol tekshiriladi — xato yozilgan domen («gmial.com» → «gmail.com ni nazarda tutdingizmi?» tugmasi bilan), bunday hisob bor-yo'qligi (ro'yxatdan o'tishda: «hisob allaqachon bor — Kirish», kirishda: «hisob topilmadi — Ro'yxatdan o'tish»). Tarif oynasida ham.
- **Kirish xatolari aniq**: «hisob topilmadi» va «parol noto'g'ri» alohida; xatodan keyin yozilgan ism/email o'chib ketmaydi; email katta-kichik harf farqi hisobga olinmaydi.
- **Yangi o'quvchi** (Google yoki email orqali) tarif tugmasidan kelgan bo'lsa: kirish → fan tanlash → tarif oynasi avtomatik ochiladi (avval fan tanlangach tarif unutilib qolardi).
- Shikoyat #3 (ona tili, «Monosemantik (bir ma'noli)») — v230 dagi tuzatish bilan yopildi.

## v230 — skrinshotlardagi xatolar, savollar sifati, qiyin blok mock
- **Test yakunlash**: «Testni yakunlash» endi bir marta bosilganda yakunlanadi (ikki marta bosish olib tashlandi); javobsiz savollar soni yuklanish ekranida ko'rsatiladi.
- **DTM blok mock (90 savol)**: har fandan eng qiyin savollar (qiyinlik 3, hisob-kitobli/ko'p bosqichli masalalar birinchi), mavzular bo'yicha teng taqsimlanadi, oldingi mocklarda tushgan savollar oxiriga suriladi, faqat DTM'dagi kabi yopiq (4 variantli) savollar.
- **Savollar sifati** (shikoyat #3 va «savollar yaxshi emas» xabari bo'yicha): faqat to'g'ri variantda qavs ichidagi izoh bo'lib, javobni oshkor qilgan 240+ savol tozalandi (masalan «Monosemantik (bir ma'noli)» → «Monosemantik», izoh yechimga ko'chirildi); ochiq savollardagi «(Q...)» kabi bosh harf ishoralari olib tashlandi; oldingi savolga bog'liq «Shu jism…» kabi 35 ta savolga shart qo'shildi.
- **Telefon sarlavhasi**: kun/tun tugmasining dumaloq surilgichi kesilib qolardi — tuzatildi; «LongoUZ» yozuvi telefonda ham ko'rinadi; bosh sahifa sarlavhasi shaffof emas (matn ostidan ko'rinmaydi); kirish sahifasida tugmalar tartibi bosh sahifadagidek.
- **Kabinet (telefon)**: tepadagi faqat boyqush turgan bo'sh panelga profil, rejim tugmasi va qo'ng'iroq joylashdi; profilda «None · daraja» o'rniga to'g'ri yozuv; yozish paytida boyqush tugmasi maydonni to'smaydi.
- **Mendeleyev jadvali**: 57–71 belgisi tufayli paydo bo'lgan bo'sh qator olib tashlandi; telefonda element raqami belgining ustiga chiqmaydi.
- **Ochiq savol**: ishora va namuna har fanga mos (ona tili savolida «Amir Temur» namunasi chiqmaydi).
- **Admin**: Shikoyatlar va Savol banki sahifalaridagi oq ramkalar sayt uslubiga keltirildi; bu sahifalarda pastki panel boshqalardek («Yana» bilan); pastki paneldagi «+4» belgisi yozuv ustiga chiqmaydi; Savol bankida bir savol ikki rejimda ikki marta sanalmaydi; shikoyat turlari o'zbekcha; yangi shikoyat bo'lmasa tahlil tugmasi o'chadi; Claude krediti tugaganda tahlil kutib qolmaydi — 15 daqiqa davomida to'g'ridan-to'g'ri Gemini ishlatiladi; foydalanuvchilar jadvali telefonda ixcham.

## v229.1 — server jurnalidagi xatolar tuzatildi
- Admin: foydalanuvchini o'chirish 500 xato berardi (bildirishnomalar va boshqa bog'liq yozuvlar o'chirilmagan) — endi barcha bog'liq yozuvlar avtomatik o'chiriladi.
- Admin: savolni tahrirlash sahifasi 500 xato berardi (funksiya yo'q edi) — tuzatildi; takror savol xatosi ham endi to'g'ri xabar beradi.
- Ro'yxatdan o'tish / kirish: Cloudflare vidjeti ishlamaganda zaxira yo'l 10 daqiqada atigi 4 urinishga ruxsat berardi — haqiqiy foydalanuvchilar bloklanib qolardi; endi 30 ta.
- AI: Gemini modeli band bo'lsa (503 "high demand") boshqa Gemini modeliga avtomatik o'tadi; ochiq javoblarni AI tekshiruvi tezlashdi (kreditsiz Claude chaqirilmaydi, sonli javoblar AI'siz hal qilinadi) — natija tezroq chiqadi.
- Baza ulanishi bir lahza uzilsa, foydalanuvchini aniqlash bir marta qayta uriniladi (500 xato o'rniga).
- Admin shikoyat tahlili AI javob bermasa sahifa buzilmaydi — tushunarli xabar chiqadi.

## v229 — telefonda test oynasi, panellar, yuklanish ekrani, yangiliklar, yangi savollar
- **Test sahifasi (telefon)**: sarlavha bitta qatorda (360 px ham sig'adi), savol kartasi ekranni to'liq egallaydi (avval 0,75 marta kichraytirilgan edi); savol raqamlari qatori olib tashlandi — pastdagi «1 / 30 ▴» tugmasi bosilganda savollar ro'yxati ochiladi (javob berilgan/javobsiz ko'rinadi); «Oldingi / Keyingi» tugmalari pastda doim ko'rinadi; savol tepasidagi bo'sh katakcha olib tashlandi.
- **Yagona panel tizimi**: formulalar, kalkulyator, shikoyat va savollar ro'yxati — telefonda sarlavha ostidan to'liq ekran ochiladi, tutqichni pastga sursangiz yarim ekranga kichrayadi, yana sursangiz yopiladi; bittasi ochilsa, boshqasi o'zi yopiladi; orqadagi sahifa o'zgarmaydi. Kompyuterda o'ng tomondagi panel savolni yopmaydi.
- **Kalkulyator**: tablar endi kesilmaydi; «+ doimiy» ro'yxati o'rniga doimiylar chiplari; formula tanlash — qidiruvli ro'yxat va «nimani topamiz?» tugmalari; telefonda klaviatura o'zi chiqmaydi.
- **Mendeleyev jadvali**: elementni bosib «＋ Qo'shish» — formula yig'iladi va molyar massa darhol hisoblanadi (masalan H₂SO₄ = 98 g/mol).
- **Yuklanish ekrani**: test tayyorlanayotganda va topshirilganda LongoUZ boyqushi atrofida yashil halqa aylanadi; natija tayyor bo'lganda ✓ belgisi.
- **Natija oynasi**: katta ball, to'g'ri / xato / javobsiz soni rangli nuqtalar bilan; internet uzilsa javoblar yo'qolmaydi — «Qayta yuborish» tugmasi.
- **Sertifikat (PDF)**: savollarning yarmidan kamiga javob berilsa yoki test juda tez yakunlansa berilmaydi (sabab ko'rsatiladi).
- **Qayta baholash**: savol tuzatilganda ball yozuvi ("62,3 / 93 ball" kabi) va sertifikat ham yangilanadi; reyting avtomatik yangilanadi; o'quvchiga yangi natija bilan xabar boradi. AI yordamchi tuzatgan savollarda ham qayta baholash ishlaydi.
- **Yangiliklar va reklama (admin)**: rasmli yangilik/e'lon/aksiya/reklama qo'shish (rasm brauzerda siqiladi), mahkamlash, yashirish; bosh sahifa, kabinet va /news sahifasida ko'rinadi; ko'rishlar va bosishlar sanaladi.
- **Admin bildirishnomalari**: «Xotira» bo'limida AI yordamchining yangi o'zgarishlari soni, «Foydalanuvchilar» yonida bugungi yangi ro'yxatdan o'tganlar; AI o'zgarishlari Xotira jurnaliga yoziladi.
- **Savollar bazasi**: biologiya va kimyo sertifikat rejimi haqiqiy 2025/26 formatida (40 ta test: 32 yopiq + 3 moslashtirish + 5 ochiq; A+…C darajalar); biologiya sertifikat rejimi avval umuman ishlamas edi. Kimyoga +355, biologiyaga +195 ta hisoblab tekshirilgan yangi savol (molyar massa, eritmalar, reaksiya bo'yicha hisob, termokimyo, pH, oksidlanish darajasi, DNK, genetika, Xardi–Vaynberg, ozuqa zanjiri, chizmalar bilan). IELTS rejimi uchun original Reading matnlari (TRUE/FALSE/NOT GIVEN, multiple choice, sentence completion) va akademik lug'at; CEFR rejimi endi bazadan ishlaydi (avval «savollar topilmadi» chiqardi).
- **Ochiq javob tekshiruvi**: butun sonli javoblar (masalan nukleotidlar soni) endi faqat aniq teng bo'lsa qabul qilinadi.
- **Bosh sahifa / kirish**: telefonda logotip yozuvi tugmalarga tegmaydi; kirish sahifalarida sarlavha shaffof emas; Cloudflare tekshiruvi ishlamasa foydalanuvchiga xato oynasi ko'rsatilmaydi; «15 000+ savol» o'rniga bazadagi haqiqiy son.

## v222 — xavfsizlik: koddagi admin paroli olib tashlandi
- `admin_auth.py`: ADMIN_PASSWORD berilmasa endi admin panel yopiq (avval ochiq GitHub reposida ko'rinadigan standart parol ishlardi).
- Vercel Environment Variables'ga kalitlar qo'shildi (WEB_SECRET_KEY, Google, Turnstile, WEB_COOKIE_SECURE, yangi ADMIN_PASSWORD).
- Oxirgi Vercel xatosi ("functions va builds birga ishlatib bo'lmaydi") v221 dagi `vercel.json` bilan tuzatiladi.

## v221 — Vercel konfiguratsiyasi va kalitlar ajratildi
- `vercel.json`: `builds` (`main.py` + `@vercel/python`) va `routes` (`/(.*)` → `main.py`) ko'rinishiga o'tkazildi; statik fayllarni ham FastAPI beradi (kesh sarlavhalari bilan).
- `.vercelignore` qo'shildi: `.env`, `.web_secret_key.local`, `*.db`, sertifikatlar va .bat fayllar Vercel'ga yuklanmaydi.
- `vercel_env_namuna.txt`: Vercel Environment Variables uchun kerakli nomlar (qiymatsiz).
- Baza manzili `DATABASE_URL`, `POSTGRES_URL` yoki `NEON_DATABASE_URL` dan olinadi.

## v220 — kabinetdagi tog'cha qaytarildi va yaxshilandi
- Kabinet (dashboard) yuqori kartasidagi kichik tog' rasmi joyiga qaytdi; kun/tun rejimi almashganda quyosh va oy almashadi.
- Kunduzgi rejim endi har doim yorug' kun: moviy osmon, quyosh (o'rni soatga qarab biroz siljiydi), oy va yulduzlar yo'q; kartaning chap qismi ham moviy (oldin to'q ko'k qolardi).
- Tunda shahar chiroqlari yonadi, kunduzi o'chadi; binolar, daraxtlar va "LONGO" yozuvi ikkala rejimda ham ko'rinadi.
- Planshetda oy sarlavha ustiga tushmaydi.
- Tema almashish animatsiyasi 2.3 s → 1.3 s (sahifa qotmasligi uchun).
- Bosh sahifa v219 dagidek fonsiz qoldi.

## v219 — oddiy fon, tezroq sayt
- **Bosh sahifa**: tog' manzarasi, quyosh va oy (tushib-chiqish animatsiyasi) butunlay olib tashlandi. Tungi rejim — to'q yashil-qora, kunduzgi — oq; tema almashganda faqat ranglar 0.35 soniyada yumshoq o'zgaradi. Barcha elementlar joyida qoldi.
- **Kabinet (dashboard)**: hero'dagi tog'/quyosh/oy va har soniyada qayta chiziladigan skript olib tashlandi — oddiy yashil karta.
- **Tezlik**: 3 soniyalik kirish (intro) ekrani olib tashlandi (bosh sahifa, kirish, ro'yxatdan o'tish darhol ochiladi); sahifalar gzip bilan siqiladi (bosh sahifa ~50 KB → ~11 KB); statik fayllar keshlanadi; og'ir blur (backdrop-filter) va telefonda doimiy animatsiyalar o'chirildi; Vercel'da fon yuklash bir instansni 12 soniyadan ortiq band qilmaydi.

## v228 — tiniqlik, kalkulyator, AI yordamchi, qayta baholash, Xotira
- Matnlar tiniqroq: kontrast oshirildi (tun va kun), shrift silliqlash, sarlavha shrifti zaxirasi — Times New Roman; sarlavha paneli balandroq; boyqush (AI chat) tugmasi doim to'liq ko'rinadi.
- Kalkulyator: telefonda qurilma klaviaturasi chiqmaydi (o'z tugmalari bor; kerak bo'lsa ⌨ bilan yoqiladi), son maydonlarida faqat raqam klaviaturasi.
- AI: Gemini standart modeli "gemini-flash-latest", ishlagan model eslab qolinadi (tezroq). Admin Studio yordamchisi Claude kreditsiz bo'lsa bepul Gemini bilan ishlaydi (baza, sayt statistikasi va Xotira kontekst sifatida beriladi).
- Shikoyat bo'yicha savol tuzatilganda shu savolni yechgan barcha natijalar qayta tekshiriladi: yangi to'g'ri javobga mos javob bergan o'quvchining bali oshadi va xabar boradi.
- Ochiq javob: √8 = 2√2, sqrt(16) = 4, 1 1/2 = 3/2, π/2, 3^2, "x = 3" ham to'g'ri qabul qilinadi.
- Admin: yangi "Xotira" bo'limi (eslatmalar, rejalar, o'zgarishlar tarixi), "Sayt tahlili"da eng faol o'quvchilar va AI holati.

## v227 — AI kalitlari: Gemini bepul asosiy, Claude ixtiyoriy
- Gemini kaliti yangi formatda ('AQ.…') ham qabul qilinadi (eski 'AIza…' ham).
- Claude API pullik: kredit bo'lmasa kalit saqlanadi, aniq izoh chiqadi, AI repetitor avtomatik bepul Gemini'ga o'tadi; kredit/kalit xatosidan keyin Claude 30 daqiqa o'tkazib yuboriladi (sayt kutib qolmaydi).
- Kalitlar sahifasida qaysi kalit bepul/pullik ekani va qayerdan olinishi yozilgan.

## v226 — qayta ishga tushirish va tekshiruv
- Tashriflar statistikasi Vercel'da ham saqlanadi (so'rov ichida darhol yoziladi).
- Cloudflare Turnstile hostname (longouz.vercel.app) qo'shildi — tekshiruv ishlaydi.

## v225 — Imkoniyatlar, Savol-javob, to'liq footer, huquqiy sahifalar
- Bosh sahifa: "Imkoniyatlar" bo'limi (adaptiv testlar, DTM haqiqiy formati 90 savol ×1,1/×3,1/×2,1, tahlil va ball prognozi), "Savol-javob" (7 ta savol), menyuga "Imkoniyatlar" va "Savol-javob".
- To'liq footer: Platforma / Imtihonlar / Yordam / Huquqiy ustunlari, "Barcha huquqlar himoyalangan".
- Yangi sahifalar: `/terms` (Foydalanish shartlari), `/privacy` (Maxfiylik siyosati), `/verify` (sertifikat raqami bo'yicha tekshirish).
- Google kirish: xato xabari ikki marta chiqmaydi; akkaunt bo'lsa — kiradi, bo'lmasa — yangisi ochiladi.

## v224 — doimiy baza, admin, Pro qulfi, sayt tahlili, chizmali savollar
- **Login qayta so'ralishi tuzatildi**: foydalanuvchilar endi doimiy Postgres bazada (Supabase, Frankfurt) saqlanadi; Vercel serveri ham Frankfurt'ga (fra1) ko'chirildi. Yaroqsiz sessiya cookie'si avtomatik tozalanadi.
- **Header**: kichik "Kirish" / "Ro'yxatdan o'tish"; kirgan foydalanuvchiga faqat "Kabinet"; sarlavha foni to'liq yopiq.
- **Profil**: yuqoridagi avatar va ism bosilsa — Profil va sozlamalar.
- **AI repetitor**: bepul foydalanuvchi bossa sahifadan chiqmasdan Pro/Ultra tanlash oynasi (Bekor qilish / Sotib olish).
- **Yordam**: xabar turi (Savol / Shikoyat / Texnik xato / To'lov / Taklif) — admin "Xabarlar" bo'limiga boradi.
- **Admin**: login `neo` (katta-kichik harf farqsiz), parol faqat Vercel env'da; koddagi eski parol satrlari olib tashlandi. Yangi **Sayt tahlili** (`/neo/insights`): kunlik tashrifchilar, eng ko'p ochilgan sahifalar, ro'yxatdan o'tish/testlar, ochiq shikoyatlar va "Claude bilan tahlil qilish". Studio: avval mavzu nomi, keyin fayl yashigi.
- **Savollar**: 150+ yangi chizmali savol (richag, gidravlik press, qiya tekislik, elektr zanjirlari, v–t grafigi, Pifagor, yuzalar, parabola/to'g'ri chiziq grafiklari, diagrammalar, koordinatalar, aylana burchaklari, atom tuzilishi, Pennet katagi) — javoblar kod bilan hisoblangan. `CONTENT_VERSION=v224q`.
- `/api/health` — baza holatini tekshirish.

## v218 — katta ekranlar, mobil tuzatishlar, Turnstile zaxirasi, kalitlar sahifasi
- **Moslashuvchanlik**: 2K/4K/5K ekranlarda sayt zoom orqali butun ekranni to'ldiradi (max-width cheklovlari olib tashlandi); suzuvchi boyqush tugmasi telefonda skroll paytida yashirinadi va pastki kontentni yopmaydi; bosh sahifadagi osmon/oy telefonda sakramaydi (manzil satri o'zgarishi e'tiborga olinmaydi), hero matni planshetda markazlandi.
- **Fan nomi**: "Ona tili va adabiyot" hamma joyda bir xil.
- **Cloudflare Turnstile**: 9 soniyada yuklanmasa avtomatik zaxira rejimi (IP bo'yicha cheklov bilan), xato kodlari aniq; admin panelda `TURNSTILE_MODE` (o'chirish) va zaxira sozlamasi.
- **Ro'yxatdan o'tish → Pro**: mavjud email + to'g'ri parol bilan sotib olishda tarif yangilanadi va akkauntga kiriladi; sotib olish oynasida "Google bilan davom etish".
- **Admin → Kalitlar** (`/neo/keys`): Claude, Gemini, Turnstile, Google kalitlari saqlashdan oldin format va jonli tekshiriladi, bazada shifrlanadi (Fernet), maskalangan ko'rsatiladi.
- **GitHub/Vercel xavfsizligi**: `deploy_longouz.bat` `.env` ni indeksdan chiqaradi va kalit qoldig'i topilsa yuborishni to'xtatadi; `.gitignore` kengaytirildi.
- **Savollar**: tarix (sanalar, voqealar), ingliz tili (noto'g'ri fe'llar, lug'at, sinonim/antonim, sifat darajalari, predloglar), rus tili (urg'usiz unlilar, ъ/ь, tuslanish), ona tili (imlo, sinonim/antonim) bo'yicha jadvaldan tuzilgan yangi savollar; `CONTENT_VERSION=v217q`.

## v215 — ro'yxatdan o'tish oqimi, shikoyatlar, kalkulyator, Vercel mustahkamlandi
- **Ro'yxatdan o'tish/kirish**: bosh sahifada fan tanlansa (`?subject=` + `lz_subject` cookie) ro'yxatdan o'tgach fan va daraja QAYTA so'ralmaydi — to'g'ri panelga o'tadi. "Bepul/Boshlash" fansiz bosilsa — faqat fan so'raladi (daraja olib tashlandi). Pro/Ultra sotib olgach test boshlashda akkaunt qayta so'ralmaydi (redirect sarlavhasi xatosi tuzatildi, Vercel'da foydalanuvchi keshi o'chirildi).
- **Google**: "Google bilan davom etish" — akkaunt bor bo'lsa kiradi, yo'q bo'lsa ro'yxatdan o'tkazadi (login va register bir xil). Oddiy ro'yxatdan o'tishda email mavjud va parol to'g'ri bo'lsa ham kiradi.
- **Cloudflare Turnstile**: skript qayta-qayta yuklanadi, render qayta uriniladi, xato kodlari (110200 = domen ruxsat etilmagan) aniq ko'rsatiladi, CSP `child-src`/`worker-src` qo'shildi, token bo'lmasa yuborish bloklanadi.
- **Mavzular chiqmasligi (Vercel)**: bank bo'laklab, davom ettiriladigan tarzda yuklanadi (`/api/seed-step`, fon vazifa, sahifalardan ping, build paytida `cloud_setup.py`); mavzu ro'yxati bo'sh bo'lsa "tayyorlanmoqda" xabari va avtomatik qayta urinish.
- **Vercel**: `requirements.txt` ga `aiosqlite`, `vercel.json` build bosqichi mustahkamlandi.
- **AI kalitlari**: `ai_key_defaults.py` (qiymatlar qo'sh tirnoqda), tartib: env/.env → admin panel → `ai_key_defaults.py`; tirnoq, BOM va "KEY=" qo'shimchasi avtomatik tozalanadi.
- **Shikoyat**: test paytida tepada "Shikoyat" tugmasi → o'ng yon panel (10 ta sabab + izoh). Admin panelda yangi bo'lim `/neo/reports`: statistika, filtrlar, Claude tahlili (hukm, ishonch, tuzatish taklifi), tuzatishni tasdiqlash, rad etish, savolni yashirish, avtomatik rejim (ishonch ≥ chegara bo'lsa o'zi tuzatadi), shikoyat qilgan foydalanuvchiga xabar.
- **Kalkulyator** (matematika, fizika, kimyo, biologiya; tarix va tillarda yo'q): xavfsiz ifoda yechuvchi (`eval`siz), DEG/RAD, o'zgaruvchilar, tenglama yechish; matematika — formulalar yechuvchi, kvadrat tenglama va tizim, kombinatorika, foiz; fizika — formulalar, doimiylar, birlik o'zgartirgich; kimyo — molyar massa (maktab/aniq massalar), tenglashtirgich, mol hisobi; biologiya — DNK→iRNK→oqsil, Chargaff, Xardi–Vaynberg, Mendel.
- **Ochiq javob uchun belgilar klaviaturasi** (tarix, ona tili, ingliz, rus tillarida chiqmaydi): matematika (², √, π, ±, ≤…), fizika (10ⁿ, birliklar, yunon harflari), kimyo (indekslar, zaryadlar, →, ⇌), biologiya (genotip belgilari). Javob tekshiruvi `^`, `sqrt`, `->` yozuvlarini ham tushunadi.
- **Bank**: matematika, fizika, kimyo, biologiya va ingliz tili uchun kod orqali HISOBLANADIGAN ~1 100 ta yangi savol (`content/gen_v215.py`; to'g'ri javob xato bo'lishi mumkin emas), mavjud mavzularga qo'shildi. Jami ≈ 5 700 savol.
- **Telefon moslashuvi**: test oynasida savollar paneli gorizontal siljiydi, boyqush tugmasi kalkulyator ochilganda yashiriladi, kalkulyator/belgilar klaviaturasi kichik ekranga moslandi, ochiq javob maslahati fanga mos; admin pastki paneli gorizontal siljiydi va yorliqlar sig'adi; shikoyatlar sahifasi filtrlari tuzatildi.
- `CONTENT_VERSION = v215`: yangi savollar avtomatik yuklanadi.
- **DTM blok mock** (`/dtm-blok`, Pro/Ultra): haqiqiy DTM tuzilmasi — 90 savol / 180 daqiqa: majburiy 3 fan (ona tili, matematika, tarix; 30 savol, ×1,1), 1-ixtisoslik (30 savol, ×3,1), 2-ixtisoslik (30 savol, ×2,1); maksimum 189 ball, natija bloklar bo'yicha.
- **AI adaptiv test**: savol qiyinligi foydalanuvchi javobiga qarab o'zgaradi (to'g'ri → qiyinroq, xato → osonroq); mavzu sahifasida "AI adaptiv test" tugmasi.
- **Chuqur tahlil va prognoz** (`/analytics`): fan va mavzu statistikasi, kuchsiz/kuchli mavzular, haftalik progress, oxirgi natijalarga ko'ra DTM ball prognozi (189 dan).
- **Imtihon yo'riqnomasi** (`/guide`): DTM va Milliy sertifikat tuzilmasi, vaqt, ball, sinflar bo'yicha o'rganiladigan mavzular.
- **Mavzu kvotasi**: har mavzuda Bepul 25, Pro ~60 (2,4×), Ultra ~125 (5×) savol; urinishdagi savollar soni shunga mos (25/60/125). Savol kam mavzularda ulush bo'yicha taqsimlanadi (45%/75%/100%), shunda pullik tariflarda ham qo'shimcha savol qoladi.
- **Admin → Savol banki** (`/neo/bank`): har mavzu uchun Bepul/Pro/Ultra savollar soni va 125 gacha kamchilik.
- `CONTENT_VERSION = v215q`.

## v206 — Vercel + GitHub, Studio, kengaytirilgan bank
- **Vercel**: `api/index.py`, `vercel.json`, Neon/Postgres (NullPool), seans va avtosaqlash bazada, chizmalar bazada (`qfigures`), lazy init. Domen sotib olmasdan `*.vercel.app` da ishlaydi. `cloud_setup.py` — bazani bir marta tayyorlaydi. Joylash: `deploy_longouz.bat` (zipni ustiga tashlash → GitHub → Vercel avtomatik).
- **Google kirish** tuzatildi (sayt manzili avtomatik aniqlanadi), **Cloudflare Turnstile** kirish/ro'yxatdan o'tish/parol tiklashda ishlaydi; kalitlar admin panelda saqlanadi.
- **AI repetitor**: Claude birinchi, fan bo'yicha uslub va imtihon formatlari (`SUBJECT_GUIDE`), vaqt chegarasi va zaxira.
- **Ochiq javob tekshiruvi** (`answer_check.py`): "2 nC" / "2" / "2·10⁻⁹ C", o'nli/kasr, birlik va ortiqcha so'zlar; qoida yetmasa Claude hakam sifatida (faqat mazmunan to'g'ri bo'lsa qabul qiladi).
- **Admin Studio** (`/neo/studio`): hujjat → savollar (PDF/Word/Excel/JSON/CSV/rasm/ZIP; chizmalar saqlanadi, kenglik sozlanadi; AI bilan aniqlashtirish va skaner uchun AI ko'rish), mock yaratish (1–3 variant, o'zaro takrorlanmaydi; foydalanuvchida "Mock testlar" bo'limi), baza holati (fan/mavzu/tarif/tur/chizma kesimi, kam savolli mavzular), mavzuga AI savol yaratish, Claude yordamchi (bazani o'qiydi, tuzatish/o'chirish/qo'shishni TAKLIF qiladi, admin tasdiqlaydi), o'zgarishlar tarixi.
- **Bank**: biologiya 64 mavzu (590 savol), matematika 54 (404 + 75 chizmali), kimyo 63 (632), ona tili 60 (543), ingliz tili 40 (244; DTM), rus tili 30 (180; DTM va sertifikat). Pro jami ≥ 50 mavzu (biologiya, kimyo, matematika, ona tili, fizika), tarix 45/85/150.
- **Bazani yangilash**: versiya o'zgarganda tayyor bankdagi mavjud savollarning mavzusi/tarifi/javobi/chizmasi yangilanadi, paketdan chiqarilganlari nofaol bo'ladi (tarixdagi noto'g'ri biriktirilgan mavzular shu bilan tuzaladi).

## v204 — fizika, ona tili va adabiyot, chizmali savollar
- Fizika (sertifikat va DTM): 73 mavzu (mexanika, termodinamika, elektr-magnetizm, tebranish-to'lqin, optika, kvant va yadro), 677 tayyor savol (yopiq, ochiq hisoblash, moslashtirish). Sertifikat: 45 savol (№1–32 yopiq +1, №33–35 moslashtirish +2, №36–45 ochiq +3; xom ball 68 → 100), 150 daqiqa. DTM: 30 savol / 60 daqiqa.
- Ona tili va adabiyot (sertifikat va DTM): 55 mavzu (5–11-sinf: til bo'limlari, imlo, uslubiyat, adabiyot tarixi, asarlar tahlili), 508 savol. Sertifikat 45 savol / 90 daqiqa.
- Darajalar: A+ 86–100, A 76–85.9, B 66–75.9, C 56–65.9, D 46–55.9; imtiyozlar natija sahifasida.
- Ochiq javoblar raqamli tekshiriladi (vergul/nuqta, 10ⁿ).
- Chizmalar: fizika (grafiklar, sxemalar, qiya tekislik, linza, elektr zanjiri...), matematika (geometriya, grafiklar, diagramma, Venn; 9 mavzu / 75 savol), biologiya (hujayra, DNK, yurak, neyron, Pennet, mitoz), kimyo (atom modeli, spirt).
- Mavzu bo'yicha tariflar: Free / Pro / Ultra; Free mavzularda ham ochiq va moslashtirish savollari bor.

## v203 — kimyo (DTM va sertifikat)
- Kimyo: 8–11-sinf bo'yicha 47 mavzu va 517 tayyor savol (mol va stexiometriya, eritmalar, elektrolitlar va gidroliz, nometallar, metallar, organik kimya: alkanlardan aminokislota va polimerlargacha, reaksiya tezligi, elektroliz, hisoblash masalalari). Har mavzuda 11 savol: 3 oson, 5 o'rta (1 moslashtirish), 3 qiyin (1 ochiq hisoblash javobi).
- DTM (kimyo): 30 savol / 60 daqiqa, 1-fan 3.1 ball (93), 2-fan 2.1 ball (63); 9 oson / 15 o'rta / 6 qiyin; 24 yopiq + 3 moslashtirish + 3 ochiq. Quiz sahifasida 1-/2-fan tanlovi kimyo uchun ham ko'rinadi.
- Sertifikat rejimi: kimyo savollari umumiy sertifikat rejimida ham mavjud.
- Mavjud bazalarda yangi savollar avtomatik qo'shiladi (eskilari o'chmaydi).

## v202 — milliy sertifikat uslubidagi tarix va biologiya (DTM)
- Tarix: 6–11-sinf bo'yicha 150 mavzu va 1224 ta tayyor savol (yopiq, ochiq, moslashtirish, Amir Temur jang tartiblari kabi chizmali savollar). Sinf tablari, Bepul 45 / Pro 85 / Ultra 150 mavzu, qulf va tarifga o'tish oynasi, har 10 mavzudan keyin xatolar ustida ochiq "nazorat" testi.
- Milliy sertifikat: 45 savol / 90 daqiqa / 100 ball (siyosiy 29, ijtimoiy 7, moslashtirish 3, madaniyat 6; savol bali 1.3 / 2.2 / 3.2); daraja A+ ≥70, A 65, B+ 60, B 55, C+ 50, C 46; sertifikat egasiga majburiy blok uchun 11 ball.
- DTM tarix: majburiy 10 × 1.1 = 11 (15 daq) + mutaxassislik 30 × 3.1 = 93 (45 daq).
- Biologiya (DTM): 6–11-sinf bo'yicha 31 mavzu va 339 savol (botanika, zoologiya, odam, sitologiya, genetika, geoxronologiya, formulali masalalar); 1-fan 30 × 3.1 = 93, 2-fan 30 × 2.1 = 63; 9 oson / 15 o'rta / 6 qiyin, 24 yopiq + 3 moslashtirish + 3 ochiq.
- Ochiq (yozma) javoblar serverda tekshiriladi; natija sahifasida blok/qiyinlik bo'yicha tahlil, savollar paneli, ko'rib chiqishda ochiq javoblar.
- Kunduzgi rejimda bosh sahifa footeri ko'rinmay qolgan xato tuzatildi.

## v201 — savollar banki to'liq tozalandi
- Barcha tayyor savollar, mavzular, hisoblanadigan generatorlar ("Mashq: ...") va audit tuzatishlari olib tashlandi. Baza bo'sh boshlanadi.
- Mavjud bazalarda ham bir martalik avtomatik tozalash (savollar, mavzular, xatolar ro'yxati, mavzu progressi); foydalanuvchilar, tarif va sozlamalar saqlanadi.
- Savollar endi FAQAT admin paneldan: "Import (PDF / fayl)" yoki "Yangi savol".

## v200 — baholash, Google, admin, generatorlar (qo'shimcha)
- Baholash: DTM — asosiy fan 30 savol × 3.1 = maks. 93 ball; sertifikat — 100 ballik shkala va milliy daraja (A+ ≥70, A 65, B+ 60, B 55, C+ 50, C 46; 46 dan past — daraja yo'q).
- Reyting: foydalanuvchining jami to'g'ri javoblari yig'indisi bo'yicha.
- Dashboard: tong/kech quyosh ufqda yorug'lik va nurlar bilan, quyosh/oy yumshoq animatsiya.
- Google kirish: aniq xato xabarlari (/login, /register), redirect URI so'rov manzilidan olinadi, state imzolangan. Admin: "Tizim holati"da Google va Cloudflare Turnstile'ni haqiqiy tekshirish tugmasi.
- Admin savollar: to'g'ri javobni bitta bosish bilan belgilash, savollarni boshqa fan/mavzuga ko'chirish, "Tekshiruv" sahifasi.
- Hisoblanadigan savollar generatori (matematika, fizika, kimyo, ingliz tili — ~140 ta generator): javob formula bilan hisoblanadi; mavzularga "Mashq: ..." mavzulari qo'shildi.
- Tarif bo'yicha savollar soni: Bepul 20 / Pro 35 / Ultra 105 — mavzudagi tayyor savollar yetmasa generator va yaqin mavzulardan to'ldiriladi.
- Katta monitorlar (2K/4K) uchun shrift masshtabi; sertifikat rejimi tavsifi yangilandi.

## v200 — savollar bazasi auditi
- Barcha fanlar (biologiya, matematika, fizika, tarix, kimyo, ingliz, rus, ona tili) bo'yicha 318 ta savol tuzatildi: noto'g'ri javob kalitlari, bir nechta to'g'ri variantli savollar, bema'ni variantlar (masalan, "milodiy 22-asr"), 100% dan oshgan massa ulushlari, noto'g'ri fizik qiymatlar.
- 39 ta noaniq yoki tekshirib bo'lmaydigan savol olib tashlandi.
- Lotin/kirill harflari aralashgan so'zlar, "#", "e+14" kabi belgilar tozalandi.
- Test natijasi: yechilgan / xato / qoldirilgan savollar soni aniq ko'rsatiladi.
- Tuzatishlar mavjud bazaga ham bir martalik avtomatik qo'llanadi (`bank_audit_v200_r1`).

## v137
- Sertifikat kartalarida siz yuborgan qiz va yigit fotosi o'zgartirishsiz joylandi (faqat ikkiga ajratildi).

## v136
- Sertifikat kartalaridagi odam rasmlari tiniqlashtirildi (yigit rasmi yuz tiklash modeli bilan qayta ishlandi, qiz rasmi kattalashtirilib o'tkirlashtirildi).

## v135
- Sertifikat bo'limi: chizma juftlik olib tashlandi; ikki karta qaytarildi, ularda sizning maketingizdagi haqiqiy odam fotolari (qiz va yigit) turadi.
- Telefonda bosh sahifa sarlavhasi sig'dirildi (320–390 px).

## v134
- Sertifikat bo'limi: yigit va qiz bitta rasmda (kulib turgan, o'zbekcha doppi bilan, sertifikat ushlab), alohida portretlar olib tashlandi.
- Dashboardda rejim tugmasi: quyosh/oy almashuvi bilan birga butun ekran (fon, tog', kartalar) ~1 s ichida asta qorong'ilashadi yoki yorishadi; boshqa sahifalarda ham silliq o'tish.
- Telefonda bo'limlar pastki panelga (4 ta asosiy + "Yana" tugmasi, ochilganda yuqoriga chiqadigan darcha) ko'chdi; planshet/noutbukda yuqori panel + "3 chiziq" saqlandi.

## v133
- Tarif sotib olish oynasi referens rasm bo'yicha qayta qurildi (chap premium panel, o'ng "To'lov ma'lumotlari", UzCard kartasi, ko'k tugma). Bosh sahifa (mehmon) va /upgrade (a'zo) uchun bitta umumiy komponent; tugma "Tarifni tasdiqlash" — ro'yxatdan o'tish emas.
- Kirish va ro'yxatdan o'tish sahifalari referens rasmlar bo'yicha qayta qurildi (3 ustunli ro'yxat sahifasi, ikki bo'lakli kirish kartasi, yashil mavzu, kunduzgi rejim, 320–1920 px).
- Cloudflare Turnstile: kirish, ro'yxat, tarif oynasi va /upgrade da; serverda tekshiruv ham /upgrade ga qo'shildi; sahifada "Cloudflare Turnstile bilan himoyalangan" yozuvi.
- Yagona LongoUZ belgisi (3D boyqush + "Longo"+"UZ") barcha sahifalar, yon panel, admin, footer, favicon, chat tugmasida.

## v132
- Kunduzgi rejimda yon paneldagi "Pro'ga o'ting" kartasi o'qiladigan qilindi.

## v131
- Kontrast tuzatildi (kunduz va tun): xira yashil/to'q sariq/ko'k matnlar to'qroq qilindi, tugmalardagi matn rangi aniq ko'rinadi, bildirishnoma va "o'chirish" tugmalari, faol yorliqlar, tarif va balans tugmalari. Kunduzgi rejimda asosiy va ikkinchi darajali matn ranglari to'qlashtirildi.

## v130
(Eslatma: loyiha 2 oydan beri, jami 130 martaga yaqin tahrirlangan — versiya raqami 130.)
- Bosh sahifa: laptop burilgan holatda, atrofida 4 ta kichik so'z (tepa, pastki, chap, o'ng) sekin qimirlab qaytadi; kartalar ekranni yopmaydi.
- Bosh sahifa orqa foni — qadalgan (scroll qilganda joyida turadigan) real tog' manzarasi (qatlamli tizma, qor, nur sochuvchi yo'l, bayroq). Tema almashganda oy tog' ortiga tushadi, quyosh tong rangi bilan chiqadi va sayt ranglari kunduz/tunga o'tadi. Pastdagi tog' olib tashlandi.
- Haqiqiy odam rasmlari (`static/people/`, MUI docs, MIT) — hero va sertifikat kartalarida.
- Quyosh/oy surilma tugmasi (dumaloq surgich) — sayt headeri va dashboard tepasida.
- Dashboard: tog' rasmi asl holida; tema almashganda osmon, quyosh va oy ~1 soniyada almashadi.
- Telefon/planshet: yon panel yuqori panelga aylandi, sig'magan bo'limlar "3 chiziq" ortidagi darchaga yig'iladi; KPI, banner va tugmalar kichraytirildi.
- Reklama: haqiqiy ekranlar (dashboard, test, AI repetitor, kimyo, fizika), sichqoncha va ovoz to'lqini.

## v102
- Reklama (laptop ichida) endi haqiqiy ilova ekranlari: asosiy dashboard, test yechish, AI repetitor, kimyo va fizika. Sichqoncha AI repetitorga boradi, bosadi, ichiga kiradi; yozmasdan gaplashadi — ovoz to'lqinlari gapirganda ko'tarilib-pasayadi.
- Kartalar laptop ekranini yopmaydi; fan kartalaridagi pastki yozuvlar olib tashlandi; sertifikat bo'limidagi kartalar matn bilan to'qnashmaydi.
- Tog' bloki ochiq, osmonli fon bo'ldi. Tema almashganda oy tog' ortiga tushadi, quyosh asta chiqadi (tong rangi bilan) va teskarisi; dashboard'da ham xuddi shunday.
- Odam rasmlari uchun `static/people/` papkasi (rasm bo'lmasa, chizilgan portretlar ko'rinadi).
- `.env` zip ichiga qo'shildi (ADMIN_PASSWORD bo'sh).

## v101
(Eslatma: loyiha ~2 oydan beri ishlab chiqilgan, jami 100+ marta yangilangan — shu sababli raqam 101.)
- Bosh sahifa to'liq qayta qurildi (kunduz va tun rejimi): hero'da laptop ichida 4 ta aylanuvchi jonli reklama — test yechish, AI bilan IELTS suhbat, kimyo (formula + Mendeleyev jadvali, savol chapga siljib almashadi), fizika formulalari. "Qisqacha ko'ring" katta demo oynasini ochadi.
- Yangi bo'limlar: 3 qadam, AI yordamchisi, fanlar (rangli ikonkalar), sertifikat namunalari, tariflar, tog'li yakuniy blok (ortiqcha "Bepul boshlash" tugmasi olib tashlandi).
- Dashboard (kunduzgi rejim): quyosh tog' orqasidan asta chiqadi; osmon rangi va quyosh o'rni mahalliy soatga qarab o'zgaradi (sinash: ?hour=13.5).
- Admin import: bir nechta fayl, ZIP, PDF, Word (.docx), Excel (.xlsx), JSON/CSV/TXT/HTML; takrorlar bazadagi va fayllar orasidagilar bilan solishtiriladi (bittasi olinadi), hisobotda fayl nomi, sana va savol raqami; filtr, qidiruv, CSV hisobot.
- Savollar: Nashr / Private (qoralama) holati, ommaviy amallar (nashr, private, o'chirish), manba fayl bo'yicha filtr va fayl bo'yicha ommaviy boshqaruv.
- CSV/Excel importdagi kichik harfli A/B/C/D ustunlari xatosi tuzatildi.
- .env.example qo'shildi (bo'sh qiymatlar bilan).

## v71
- Admin: foydalanuvchilar sahifasi — tarif filtri, testlar soni va o'rtacha natija, CSV eksport (formula-injection himoyali), foydalanuvchi batafsil kartochkasi (oxirgi 30 test, tarif o'zgartirish).
- Admin dashboard: zaif mavzular rang darajalari to'g'rilandi; admin-dash.css qo'shimchalari.
- Xavfsizlik: /docs va /openapi.json sukut bo'yicha o'chirildi (EXPOSE_API_DOCS=true bilan yoqiladi); sarlavhalar, cookie bayroqlari, rate-limit va admin endpointlar jonli tekshirildi.

## v70
- O'rnatish skripti (`ornatish_va_ishga_tushir.bat`), `greenlet` tuzatildi.
- Google bilan kirish va Cloudflare Turnstile (kirish + ro'yxatdan o'tish) ulandi.
- Portlar: HTTP 6060, HTTPS 6600 (Chrome 6666 ni bloklaydi).
- Gemini asosiy AI repetitor, Claude zaxira; IELTS examiner uslubida qisqa gapirish.
- Dashboard rasmdagidek qayta yozildi.

## v1–v69
- Oldingi yuborilgan versiyalar (admin, savollar bazasi, formulalar paneli va h.k.).

## v200 (avval v138) — eski savollar banki qayta tiklandi (bir martalik)
- Savollar banki butunlay tozalandi; static_questions bilan avtomatik sinxronlash o'chirildi — savollar faqat admin orqali.
- Admin: yangi mavzu yaratish, "Test qo'shish" (bittalab / chizmali / JSON / fayl), savollar ro'yxati (o'chirish, tahrirlash, nashr/yopiq), mavzular sahifasi paginatsiyasi.
- Chizmalar: Dekart koordinatalari, funksiya grafiklari, geometrik shakllar, rasm, SVG — testda, natijada va tahrirlagichda.
- PDF/Word/ZIP importida chizmalar savol bilan birga olinadi (PyMuPDF).
- Test ko'rinishida tahrirlash: matn joyida, chizma paneli, o'zgargan savollar raqamlari, "Saved ✓" xabari.

## v205 — 2026-10-19

### Yangi
- **Matematika** to'liq qo'shildi: 8-9-10-11-sinf, 27 nazariy mavzu + 9 chizmali mavzu = 36 mavzu, 301 ta savol
  - `content/math_a.py` — 8-sinf (M8.1–M8.8) va 9-sinf (M9.1–M9.6)
  - `content/math_b.py` — 10-sinf (M10.1–M10.6) va 11-sinf (M11.1–M11.7)
  - `content/mathematics.py` — bosh modul, `pack()` qaytaradi
  - `exam_rules.py` — MATH_DTM (30q·3.1=93 ball) va MATH_CERT (raw68/100 ball) qo'shildi

### Tuzatildi
- **Katta ekran (1280px+)**: `app-content` da `max-width: 1200px`, `app-shell` da `max-width: 1440px; margin: auto` — keng monitorda kengayib ketmaydi
- **Test resume**: test jarayonida saytdan chiqib qayta kirganda dashboard da "Davom ettirish" banneri chiqadi (localStorage `lz_active_attempt`)
- **Google OAuth**: `next=` parametri saqlanadi — protected URL ga kirmoqchi bo'lib login sahifasiga tushgan foydalanuvchi, kirgandan keyin aynan o'sha sahifaga qaytadi
- **URL routing**: barcha 19 ta protected route redirect endi `?next=<url>` bilan — to'g'ridan URL yozib kirganda ham ishlaydi
