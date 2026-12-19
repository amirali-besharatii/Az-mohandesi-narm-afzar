# تمرین‌های آزمایشگاه مهندسی نرم‌افزار

این مخزن شامل شش تمرین برنامه‌نویسی آزمایشگاه است. مطابق دستور استاد، هر شش برنامه از طریق ترمینال اجرا می‌شوند. زبان استفاده‌شده Python نسخهٔ 3.10 یا جدیدتر است؛ فقط تمرین نمایش بسته‌های شبکه به کتابخانهٔ Scapy نیاز دارد.

## فهرست تمرین‌ها

| شماره | عنوان تمرین | فایل سورس | دستور اجرا | راهنمای تمرین |
|---|---|---|---|---|
| ۱ | پردازش آرایه | [src/array_processing.py](src/array_processing.py) | `python src/array_processing.py` | [راهنما](exercises/exercise-01-array-processing/README.md) |
| ۲ | نمایش بسته‌های شبکه | [src/network_packets.py](src/network_packets.py) | `python src/network_packets.py` | [راهنما](exercises/exercise-02-network-packets/README.md) |
| ۳ | بازی مار در ترمینال | [src/snake.py](src/snake.py) | `python src/snake.py` | [راهنما](exercises/exercise-03-snake-terminal/README.md) |
| ۴ | بررسی و تولید رمز عبور | [src/password_tool.py](src/password_tool.py) | `python src/password_tool.py` | [راهنما](exercises/exercise-04-password-tool/README.md) |
| ۵ | بازی حدس اعداد | [src/number_guessing.py](src/number_guessing.py) | `python src/number_guessing.py` | [راهنما](exercises/exercise-05-number-guessing/README.md) |
| ۶ | محاسبهٔ هزینهٔ پارکینگ | [src/parking.py](src/parking.py) | `python src/parking.py` | [راهنما](exercises/exercise-06-parking/README.md) |

## نصب وابستگی تمرین شبکه

دستور زیر را از مسیر اصلی مخزن اجرا کنید:

```bash
python -m pip install -r src/requirements.txt
```

برای دریافت بسته‌های شبکه ممکن است در ویندوز به Npcap و در لینوکس یا macOS به libpcap و مجوزهای مناسب سیستم‌عامل نیاز داشته باشید. این برنامه را فقط روی سیستم‌ها و شبکه‌هایی اجرا کنید که اجازهٔ بررسی آن‌ها را دارید.

## اجرای تمام تست‌های خودکار

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

در برنامهٔ پارکینگ، هزینهٔ ساعت‌های ناقص در حال حاضر محاسبه نمی‌شود و فقط ساعت‌های کامل در نظر گرفته می‌شوند؛ دستور استاد روش محاسبهٔ ساعت ناقص را مشخص نکرده است. اطلاعات خودروها نیز تا زمان بسته‌شدن برنامه در حافظه نگهداری می‌شوند.
