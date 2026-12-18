# آزمایشگاه مهندسی نرم‌افزار
**Software Engineering Laboratory**

مخزن تمرین‌ها، مستندات و نمونه‌کدهای ۱۰ جلسهٔ آزمایشگاه مهندسی نرم‌افزار.

> **پروژهٔ اصلی مشترک سه درس:** سیستم هوشمند کشف و اطفای حریق (Intelligent Fire Detection and Suppression System).
> - [درس مهندسی نرم‌افزار](https://github.com/amirali-besharatii/mohandesi-narma-afzar)
> - [آزمایشگاه مهندسی نرم‌افزار](https://github.com/amirali-besharatii/Az-mohandesi-narm-afzar)
> - [سیستم‌های نهفته و بیدرنگ](https://github.com/amirali-besharatii/EmbeddedsystemEhteragh)

## بازی مار نوکیا

برای سرگرمی، یک نسخهٔ مرورگری از بازی کلاسیک مار نیز در این مخزن قرار دارد:

- [شروع بازی مار](games/snake/index.html)
- [اجرای آنلاین بازی](https://amirali-besharatii.github.io/Az-mohandesi-narm-afzar/games/snake/)

مار سبز است و غذا به رنگ قرمز نمایش داده می‌شود. بازی با صفحه‌کلید و کنترل لمسی گوشی قابل انجام است. هر غذا ۱۰ امتیاز دارد و بهترین امتیاز در حافظهٔ مرورگر همان دستگاه ذخیره می‌شود؛ این رکورد بین مرورگرها یا بازیکنان مختلف به‌صورت مشترک همگام‌سازی نمی‌شود.

## محدوده و ایمنی
این پروژه آموزشی در سطح تحلیل، طراحی، پیاده‌سازی نرم‌افزار و شبیه‌سازی با داده‌های ساختگی است. نمونه‌کدها فرمانی به پمپ، شیر، آژیر یا هیچ تجهیز واقعی ارسال نمی‌کنند. طراحی، تأیید و بهره‌برداری از سامانهٔ واقعی ایمنی حریق باید به متخصصان و تجهیزات دارای تأییدیه سپرده شود.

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
├── sessions/
├── src/fire_monitor/
├── tests/
└── .github/workflows/
```

## راه‌اندازی نمونه‌کدها
نیازمندی: Python 3.11 یا جدیدتر. نمونه‌ها از کتابخانه‌های استاندارد پایتون استفاده می‌کنند.

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
PYTHONPATH=src python -m fire_monitor.demo
```

## زبان و انطباق با سرفصل
سرفصل استاد برای برخی تمرین‌ها C# و .NET را نام می‌برد. بنا به تصمیم این پروژه، مثال‌های اجرایی با Python نوشته شده‌اند؛ مفاهیم متناظر مانند کلاس، Enum، قراردادهای انتزاعی، معماری لایه‌ای، تست و CI حفظ شده‌اند. این انتخاب به معنی تغییر سرفصل رسمی درس نیست.

## ارتباط با درس
این مخزن مکمل مخزن [مهندسی نرم‌افزار](https://github.com/amirali-besharatii/mohandesi-narma-afzar) است؛ آن مخزن مستندات تحلیلی درس را نگه می‌دارد و این مخزن تمرین‌های عملی آزمایشگاه را.

## شیوهٔ کار پیشنهادی
هر جلسه را در یک یا چند commit مستقل و با پیام روشن ثبت کنید. تاریخچهٔ واقعی Git باید روند انجام کار را نشان دهد؛ از ساخت تاریخچهٔ غیرواقعی یا ثبت commit با تاریخ گذشته خودداری کنید.

---
**دانشجو:** امیرعلی بشارتی  
**موضوع مشترک سه مخزن:** سیستم هوشمند کشف و اطفای حریق
