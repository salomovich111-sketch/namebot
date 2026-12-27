STARGIFT — GITHUB UCHUN FAYLLAR
================================

GITHUB'GA YUKLANADIGAN FAYLLAR
-----------------------------
stargift_bot.py             Telegram do'kon bot kodi
requirements.txt            Python kutubxonalari
render.yaml                 Render Background Worker sozlamasi
make_telethon_session.py    Gift yuboruvchi akkaunt uchun TG_SESSION yaratish
.env.example                Environment sozlamalari namunasi
.gitignore                  Maxfiy fayllarni GitHub'dan himoya qiladi
README_UZ.txt               Ushbu yo'riqnoma

ADMIN
-----
Telegram ID: 9275277619
Username: @salomovz
Admin panel: /admin
Bot ichidagi admin bilan bog'lanish tugmasi @salomovz manziliga olib boradi.

GITHUB'GA JOYLASH
-----------------
1. ZIP'ni oching.
2. ICHIDAGI fayllarning barchasini (papkaning o'zini emas) yangi repository'ning
   asosiy/root qismiga yuklang.
3. .gitignore fayli ham yuklanganini tekshiring.
4. Hech qachon .env, *.session, TG_SESSION, BOT_TOKEN yoki TG_API_HASH qiymatlarini
   GitHub'ga joylamang.

RENDER SOZLAMASI
----------------
Blueprint orqali render.yaml ni o'qiting yoki Render'da Background Worker yarating.
Build Command:
  pip install -r requirements.txt
Start Command:
  python -u stargift_bot.py
Branch odatda main bo'ladi (repository'dagi asosiy branch nomini tekshiring).

RENDER ENVIRONMENT VARIABLES
----------------------------
BOT_TOKEN       = BotFather'dan olingan yangi bot token
ADMIN_ID        = 9275277619
ADMIN_USERNAME  = salomovz
TG_API_ID       = Telegram API ID
TG_API_HASH     = maxfiy Telegram API HASH
TG_SESSION      = make_telethon_session.py yaratgan StringSession
DATA_DIR        = /var/data
PAYMENT_DETAILS = ixtiyoriy; bo'sh qoldirilsa /admin -> To'lov ma'lumotlari orqali kiriting

GIFT AKKAUNTI SESSION YARATISH
------------------------------
Akkaunt egasi o'z kompyuterida:
  python -m pip install -r requirements.txt
  set "TG_API_ID=API_ID"
  set "TG_API_HASH=API_HASH"
  python make_telethon_session.py

Skript telefon raqami, Telegram tasdiqlash kodi va (yoqilgan bo'lsa) 2FA parolini
so'raydi. Bular faqat akkaunt egasining o'z kompyuteriga kiritiladi. Skript chiqargan
TG_SESSION qiymatini akkaunt egasi to'g'ridan-to'g'ri Render Environment'ga qo'yadi.
Ushbu qiymatni do'stga, chatga yoki GitHub'ga yubormang.

BOT FUNKSIYALARI
----------------
- Stars, Premium va Gifts kataloglari
- Buyurtma yaratish va username kiritish
- «O'zimga» tugmasi; username yo'q bo'lsa bot eslatadi
- Gift uchun ixtiyoriy xabar
- Karta ma'lumotlarini alohida tugma bosilgandan keyin ko'rsatish
- Chekni rasm yoki PDF ko'rinishida yuborish
- Admin tasdiqlashi, narxlar va to'lov ma'lumotlarini boshqarish
- Gifts avtomatik yuborish (faqat TG_SESSION ulangan va Telegram tomonidan
  qabul qilingan holatda); Stars/Premium hozir qo'lda bajariladi

ESLATMA
-------
Karta rekvizitlarini bot ishga tushgach /admin -> TO'LOV MA'LUMOTLARI orqali kiriting.
To'lovni tasdiqlashdan oldin bank hisobiga pul haqiqatan tushganini tekshiring.
Render Background Worker va persistent disk pullik bo'lishi mumkin.

Oldin chatda oshkor bo'lgan BOT_TOKEN va TG_API_HASH qiymatlarini qayta ishlatmang.
Yangi maxfiy qiymatlarni oling va faqat Render Environment'ga kiriting.
