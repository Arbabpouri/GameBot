🌐 [English](README.md) · **فارسی**

# GameBot (ربات بازی تلگرام)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telethon-1.36.0-26A5E4?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.34-D71F00?logo=sqlalchemy&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-2.9.0-E92063?logo=pydantic&logoColor=white)

یک ربات تلگرام فارسی‌زبان برای بازی آنلاین تاس، سیستم زیرمجموعه‌گیری، افزایش موجودی با ترون و درخواست برداشت، مجهز به پایگاه داده SQLite و پنل مدیریت شیشه‌ای.

## امکانات

- **بازی تاس (`🎲|بازی تاس|🎲`)**: بازی با تاس انیمیشنی تلگرام (`InputMediaDice`) و پلن‌های شرط‌بندی قابل تنظیم:
  - حدس دقیق عدد (`۱` تا `۶`) با ضریب **۶**
  - حدس زوج یا فرد با ضریب **۲**
- **حساب کاربری و کیف پول (`🔐| حساب من |🔐`)**: ثبت‌نام خودکار با هدیه ورود قابل تنظیم (`DEFULT_ENTRY_PRIZE`)، نمایش موجودی و آمار زیرمجموعه‌ها.
- **افزایش موجودی با ترون (`💳|افزایش موجودی|💳`)**: ارسال مبلغ و رسید واریز به آدرس کیف پول ترون (`WALLET`) همراه با تایید یا رد توسط ادمین و ثبت در کانال `PAYMNET_CHANNEL`.
- **برداشت وجه (`💸| برداشت |💸`)**: ثبت درخواست برداشت با کد پیگیری یکتا (`withdraw_code`) و آدرس کیف پول؛ بررسی توسط ادمین و ثبت کد تراکنش (TXID) در `WITHDRAW_CHANNEL` و `WITHDRAW_CHANNEL_LOG`.
- **زیرمجموعه‌گیری (`👥|زیر مجموعه گیری|👥`)**: دعوت کاربران با لینک اختصاصی (`/start <user_id>`) همراه با بنر (`bot/images/referral.png`) و واریز خودکار پاداش پس از تایید عضویت اجباری در کانال‌ها.
- **عضویت اجباری در کانال‌ها**: بررسی عضویت کاربر در تمام کانال‌های ثبت‌شده در جدول `channels` پیش از استفاده از ربات یا فعال‌سازی زیرمجموعه.
- **قوانین، اعتماد و پشتیبانی**: بخش‌های اختصاصی برای قوانین (`⚖️|قوانین|⚖️`)، راهنمای اعتماد (`🕵️‍♂️|چطور اعتماد کنم؟|🕵️‍♂️`) و ارتباط با پشتیبانی (`☎️|ارتباط با پشتیبانی|☎️`).
- **پنل مدیریت شیشه‌ای (`/admin` یا `/panel`)**:
  - مشاهده آمار ربات
  - افزودن، حذف و مشاهده لیست ادمین‌ها
  - بن، آنبن و مشاهده مشخصات کاربران
  - افزودن و حذف کانال‌های عضویت اجباری
  - ارسال پیام تکی به کاربر یا ارسال همگانی به تمام کاربران
  - ویرایش زنده متن قوانین، متن راهنما، هدیه استارت، کانال اعتماد و پاداش زیرمجموعه‌گیری در دیتابیس

## تکنولوژی‌های استفاده‌شده

- **زبان برنامه‌نویسی**: Python 3
- **کتابخانه تلگرام**: [Telethon](https://github.com/LonamiWebs/Telethon) (`1.36.0`)
- **دیتابیس و ORM**: SQLite + [SQLAlchemy](https://www.sqlalchemy.org/) (`2.0.34`)
- **مدیریت وضعیت و اعتبارسنجی**: [Pydantic](https://docs.pydantic.dev/) (`2.9.0`)

## ساختار پروژه

```text
GameBot/
├── requirements.txt
├── README.md
├── README.fa.md
└── bot/
    ├── main.py                  # نقطه شروع و دستورات CLI (create-table, defult-data, run)
    ├── config/
    │   ├── config.py            # کلاس BotConfig (اطلاعات API، کانال‌ها، کیف پول و مقادیر پیش‌فرض)
    │   └── strings.py           # قالب پیام‌ها و متون رابط کاربری فارسی
    ├── images/
    │   └── referral.png         # تصویر بنر زیرمجموعه‌گیری
    └── modules/
        ├── enums.py
        ├── database/
        │   └── database.py      # مدل‌های SQLAlchemy (User, Withdraw, Channel, DicePlan, Configs)
        └── handlers/
            ├── app.py           # راه‌اندازی کلاینت Telethon
            ├── buttons.py       # دکمه‌های متنی و شیشه‌ای
            ├── handlers.py      # هندلرهای پیام، کالبک، بازی، واریز، برداشت و پنل ادمین
            ├── rules.py         # فیلترهای رویدادها
            └── step.py          # مدیریت مراحل گفتگو (Step, Permission)
```

## راه‌اندازی و نصب

### پیش‌نیازها

- پایتون نسخه `3.10` یا بالاتر
- توکن ربات از [@BotFather](https://t.me/BotFather) و اطلاعات API تلگرام (`API_ID` و `API_HASH`) از [my.telegram.org](https://my.telegram.org)

### مراحل نصب

۱. **کلون کردن مخزن**

   ```bash
   git clone https://github.com/Arbabpouri/GameBot.git
   cd GameBot
   ```

۲. **ساخت محیط مجازی و نصب وابستگی‌ها**

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

۳. **تنظیم مقادیر ربات**

   فایل `bot/config/config.py` را باز کرده و مقادیر کلاس `BotConfig` شامل توکن ربات، اطلاعات API، آیدی ادمین‌ها، آیدی کانال‌ها و آدرس کیف پول را تنظیم کنید.

۴. **ساخت و مقداردهی اولیه دیتابیس**

   دستورات زیر را از داخل پوشه `bot/` اجرا کنید:

   ```bash
   cd bot
   python main.py create-table
   python main.py defult-data
   ```

## پیکربندی

تمام تنظیمات در کلاس `BotConfig` در فایل [`bot/config/config.py`](bot/config/config.py) قرار دارند:

| کلید | توضیحات |
| :--- | :--- |
| `SESSION_NAME` | نام فایل سشن Telethon (پیش‌فرض: `"bot"`) |
| `API_ID` | شناسه API تلگرام |
| `API_HASH` | هش API تلگرام |
| `BOT_TOKEN` | توکن ربات تلگرام |
| `BOT_USERNAME` | نام کاربری ربات بدون `@` |
| `DEFULT_ADMINS_USER_ID` | مجموعه آیدی عددی ادمین‌های پیش‌فرض |
| `CREATOR_USER_ID` | آیدی عددی سازنده ربات برای دریافت اعلان‌های سیستمی |
| `SUPPORT_USERNAME` | نام کاربری پشتیبانی بدون `@` |
| `REFERRAL_IMAGE_ADDRESS` | مسیر تصویر بنر زیرمجموعه‌گیری (`./images/referral.png`) |
| `DEFULT_TRUST_CHANNEL_URL` | لینک پیش‌فرض کانال اعتماد (`t.me/...`) |
| `PAYMNET_CHANNEL` | آیدی عددی کانال ثبت درخواست‌های واریز |
| `WITHDRAW_CHANNEL` | آیدی عددی کانال درخواست‌های برداشت |
| `WITHDRAW_CHANNEL_LOG` | آیدی عددی کانال گزارش برداشت‌های تاییدشده |
| `WALLET` | آدرس کیف پول ترون برای واریز |
| `DEFULT_ENTRY_PRIZE` | هدیه ورود پیش‌فرض برای کاربران جدید |
| `DEFULT_REFERRAL_BONUS` | پاداش پیش‌فرض برای هر زیرمجموعه تاییدشده |
| `TEXT_LONG` | حداکثر طول مجاز متون قابل تنظیم |
| `DEFULT_RULES_TEXT` | متن پیش‌فرض قوانین ربات |
| `DEFULT_TRUST_TEXT` | متن پیش‌فرض راهنمای اعتماد |

## نحوه استفاده

برای اجرای ربات، از داخل پوشه `bot/` دستور زیر را اجرا کنید:

```bash
cd bot
python main.py
```

### آرگومان‌های خط فرمان (`bot/main.py`)

| دستور | عملکرد |
| :--- | :--- |
| `python main.py create-table` | ایجاد جداول دیتابیس SQLite در فایل `database.db` |
| `python main.py defult-data` | افزودن ادمین‌های پیش‌فرض، `Configs` و پلن‌های بازی تاس (`DicePlan`) |
| `python main.py` | اجرای ربات تلگرام |

### دستورات ربات

- `/start` — شروع کار با ربات (از `/start <user_id>` برای لینک دعوت پشتیبانی می‌کند)
- `/admin` یا `/panel` — باز کردن پنل مدیریت شیشه‌ای (ویژه ادمین‌ها)
- `/cancel` — لغو مرحله فعلی دریافت اطلاعات
