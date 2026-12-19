# آزمایشگاه مهندسی نرم‌افزار
**Software Engineering Laboratory**

مخزن تمرین‌ها، مستندات و نمونه‌کدهای ۱۰ جلسهٔ آزمایشگاه مهندسی نرم‌افزار.

این مخزن شامل تمرین‌های عملی برنامه‌نویسی، نمونه‌کدها و مستندات درس آزمایشگاه مهندسی نرم‌افزار است.

## تمرین‌های عملی

### تمرین ۳: بازی مار (Snake)
نسخهٔ تحویلی تمرین، بازی مار در محیط ترمینال با کنترل صفحه‌کلید، امتیاز و افزایش سرعت است.

- [صفحهٔ تمرین مار در ترمینال](exercises/exercise-03-snake-terminal/)
- [سورس کد پایتون](exercises/exercise-03-snake-terminal/main.py)
- اجرای بازی: `python exercises/exercise-03-snake-terminal/main.py`

### تمرین ۶: سامانه مدیریت پارکینگ
برنامهٔ آموزشی ثبت ورود و خروج با شماره پلاک و تاریخ/ساعت کامل، نمایش خودروهای حاضر و محاسبهٔ هزینه طبق تعرفهٔ تمرین.

- [اجرای نسخهٔ مرورگری پارکینگ](https://amirali-besharatii.github.io/Az-mohandesi-narm-afzar/projects/parking/)
- [مشاهدهٔ مستندات پروژه](docs/parking-project.md)
- اجرای نسخهٔ خط فرمان: `python src/parking.py`

تعرفهٔ تمرین ۶ شامل ۲۰٬۰۰۰ تومان ورودی، ۱۰٬۰۰۰ تومان برای هر ساعت کامل و ۲۰٪ تخفیف فقط برای توقف بیشتر از ۸ ساعت است. ورود و خروج با تاریخ و ساعت کامل ثبت می‌شوند. اطلاعات نسخه‌های فعلی فقط در حافظه نگهداری می‌شوند.

### تمرین ۱: پردازش آرایه
تولید ۱۰۰ عدد صحیح تصادفی و محاسبهٔ میانگین پنجره‌های سه‌تایی متوالی و هم‌پوشان.

- [صفحهٔ تمرین ۱](exercises/exercise-01-array-processing/)
- [سورس کد پایتون](exercises/exercise-01-array-processing/main.py)
- [راهنمای اجرا و توضیحات](exercises/exercise-01-array-processing/README.md)

اجرای تمرین از ریشهٔ مخزن:

```bash
python exercises/exercise-01-array-processing/main.py
```

### تمرین ۲: نمایش بسته‌های شبکه

فهرست رابط‌های شبکه، انتخاب رابط و نمایش فرادادهٔ ۱۰۰ بسته با Python و Scapy.

- [صفحهٔ تمرین ۲](exercises/exercise-02-network-packets/)
- [سورس کد پایتون](exercises/exercise-02-network-packets/main.py)
- [راهنمای نصب و اجرا](exercises/exercise-02-network-packets/README.md)

نصب و اجرا از ریشهٔ مخزن:

```bash
python -m pip install -r exercises/exercise-02-network-packets/requirements.txt
python exercises/exercise-02-network-packets/main.py
```

برای دریافت بسته‌ها ممکن است دسترسی مناسب سیستم‌عامل و نصب Npcap (در Windows) یا libpcap (در Linux/macOS) لازم باشد. برنامه فقط فراداده را نمایش می‌دهد و محتوای بسته‌ها را چاپ یا ذخیره نمی‌کند. فقط در شبکه‌هایی اجرا شود که مجوز بررسی آن‌ها وجود دارد.

### تمرین ۳: بازی مار در ترمینال

بازی تعاملی ترمینالی با حرکت مار، خوردن غذا، افزایش طول و امتیاز، تشخیص برخورد و شروع مجدد.

- [صفحهٔ تمرین ۳](exercises/exercise-03-snake-terminal/)
- [سورس کد پایتون](exercises/exercise-03-snake-terminal/main.py)
- [راهنمای اجرا](exercises/exercise-03-snake-terminal/README.md)

اجرا از ریشهٔ مخزن:

```bash
python exercises/exercise-03-snake-terminal/main.py
```

### تمرین ۴: بررسی و تولید رمز عبور

بررسی قدرت رمز با معیارهای طول و تنوع نویسه‌ها، و تولید رمز تصادفی با ماژول امن `secrets`.

- [صفحهٔ تمرین ۴](exercises/exercise-04-password-tool/)
- [سورس کد پایتون](exercises/exercise-04-password-tool/main.py)
- [راهنمای اجرا](exercises/exercise-04-password-tool/README.md)

اجرا از ریشهٔ مخزن:

```bash
python exercises/exercise-04-password-tool/main.py
```

### تمرین ۵: بازی حدس عدد

بازی ترمینالی با سه سطح دشواری، تعداد فرصت محدود، راهنمایی بیشتر/کمتر و امکان شروع دوباره.

- [صفحهٔ تمرین ۵](exercises/exercise-05-number-guessing/)
- [سورس کد پایتون](exercises/exercise-05-number-guessing/main.py)
- [راهنمای اجرا](exercises/exercise-05-number-guessing/README.md)

اجرا از ریشهٔ مخزن:

```bash
python exercises/exercise-05-number-guessing/main.py
```

### تمرین ۶: سامانهٔ مدیریت پارکینگ

ثبت ورود و خروج با شماره پلاک و تاریخ/ساعت کامل، محاسبهٔ مدت توقف و اعمال تعرفهٔ ورودی، هزینهٔ ساعت کامل و تخفیف.

- [نسخهٔ مرورگری](projects/parking/)
- [کد پایتون](src/parking.py)
- [مستندات و نمونهٔ محاسبه](docs/parking-project.md)
- [تست‌ها](tests/test_parking.py)

اجرا از ریشهٔ مخزن:

```bash
python src/parking.py
```

## محدوده و ایمنی
پروژه‌های این مخزن آموزشی هستند. نمونه‌کدهای سامانهٔ حریق در سطح تحلیل، طراحی و شبیه‌سازی با داده‌های ساختگی باقی می‌مانند و فرمانی به تجهیزات واقعی ارسال نمی‌کنند.

## راهنمای جلسات
| جلسه | سرفصل | خروجی |
|---|---|---|
| ۱ | مبانی برنامه‌نویسی و Git | [مستند جلسه ۱](sessions/session-01-foundations-git.md) |
| ۲ | شی‌گرایی، Enum و Interface | [مستند جلسه ۲](sessions/session-02-oop.md) |
| ۳ | نیازمندی‌ها، User Story و Backlog | [مستند جلسه ۳](sessions/session-03-requirements-backlog.md) |
| ۴ | Use Case و Sequence Diagram | [مستند جلسه ۴](sessions/session-04-uml.md) |
| ۵ | معماری نرم‌افزار و تفکیک لایه‌ها | [مستند جلسه ۵](sessions/session-05-architecture.md) |
| ۶ | Clean Code، SOLID و Design Patterns | [مستند جلسه ۶](sessions/session-06-clean-code-solid.md) |
| ۷ | Static Analysis و Code Review | [مستند جلسه ۷](sessions/session-07-static-analysis-review.md) |
| ۸ | Unit Testing و TDD | [مستند جلسه ۸](sessions/session-08-testing-tdd.md) |
| ۹ | ذخیره‌سازی، Logging و CI/CD | [مستند جلسه ۹](sessions/session-09-persistence-logging-cicd.md) |
| ۱۰ | مستندسازی و دفاع پروژه | [مستند جلسه ۱۰](sessions/session-10-final-delivery.md) |

## ساختار مخزن
```text
.
├── README.md
├── docs/
├── exercises/\n│   ├── exercise-01-array-processing/\n│   ├── exercise-02-network-packets/\n│   ├── exercise-03-snake-terminal/\n│   ├── exercise-04-password-tool/\n│   └── exercise-05-number-guessing/\n├── games/snake/
├── projects/parking/
├── sessions/
├── src/
│   ├── fire_monitor/
│   └── parking.py
└── tests/
```

## راه‌اندازی نمونه‌کدها
نیازمندی: Python 3.11 یا جدیدتر.

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
python src/parking.py
```

## زبان و انطباق با سرفصل
سرفصل استاد برای برخی تمرین‌ها C# و .NET را نام می‌برد. بنا به تصمیم این پروژه، مثال‌های اجرایی با Python نوشته شده‌اند؛ مفاهیم متناظر مانند کلاس، Enum، قراردادهای انتزاعی، معماری لایه‌ای، تست و CI حفظ شده‌اند. این انتخاب به معنی تغییر سرفصل رسمی درس نیست.

## ارتباط با درس
این مخزن مکمل مخزن [مهندسی نرم‌افزار](https://github.com/amirali-besharatii/mohandesi-narma-afzar) است؛ آن مخزن مستندات تحلیلی درس را نگه می‌دارد و این مخزن تمرین‌های عملی آزمایشگاه را.

---
**دانشجو:** امیرعلی بشارتی
