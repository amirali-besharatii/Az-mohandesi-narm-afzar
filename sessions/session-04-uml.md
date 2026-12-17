# جلسه ۴ — مدل‌سازی سناریوها با UML

## هدف
نمایش تعامل بازیگران با سامانه و ترتیب پیام‌های بین اجزا پیش از پیاده‌سازی.

## Use Caseهای اصلی
- مشاهدهٔ وضعیت شبیه‌ساز
- بارگذاری مجموعه‌دادهٔ ساختگی
- بررسی اعتبار پیام
- مشاهدهٔ گزارش رخدادها
- خروجی گرفتن از گزارش

## سناریو: بررسی پیام ساختگی
1. اپراتور مجموعه‌دادهٔ نمونه را انتخاب می‌کند.
2. رابط کاربری درخواست تحلیل را به سرویس می‌فرستد.
3. سرویس اعتبار پیام را بررسی می‌کند.
4. ارزیاب وضعیت نرم‌افزاری را تعیین می‌کند.
5. مخزن گزارش، نتیجه را ذخیره می‌کند.
6. رابط کاربری نتیجه را نمایش می‌دهد.

## Sequence Diagram
```mermaid
sequenceDiagram
    actor Operator
    participant UI as Simulator UI
    participant Service as Analysis Service
    participant Validator
    participant Repository as Event Repository
    Operator->>UI: Select sample dataset
    UI->>Service: analyze(message)
    Service->>Validator: validate(message)
    Validator-->>Service: validation result
    Service->>Repository: save(simulated event)
    Repository-->>Service: saved record id
    Service-->>UI: analysis result
    UI-->>Operator: Display report
```

## Activity Diagram
```mermaid
flowchart TD
    A([شروع]) --> B[دریافت پیام ساختگی]
    B --> C{ساختار معتبر است؟}
    C -- خیر --> D[ثبت پیام نامعتبر]
    C -- بله --> E[تحلیل نرم‌افزاری]
    E --> F[ثبت نتیجه شبیه‌سازی]
    D --> G[نمایش گزارش]
    F --> G
    G --> H([پایان])
```

## تمرین
برای هر Use Case یک سناریوی اصلی و دست‌کم دو حالت جایگزین/خطا بنویسید. نمودار باید با نیازمندی‌های جلسهٔ ۳ سازگار باشد.

## محدودیت
نمودارها گردش داده و گزارش نرم‌افزاری را نشان می‌دهند، نه توالی فرمان‌دهی به سامانهٔ واقعی اطفای حریق.
