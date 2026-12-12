# فصل ۶ — رشد تدریجی معماری پروژه

سطح: **متوسط** | پروژه: **FastShop؛ فروشگاه اینترنتی کتاب و لوازم‌تحریر**

## مسئله و خروجی فصل

مسیرهای کتاب، لوازم‌تحریر و سفارش زیاد شده‌اند؛ محاسبهٔ تخفیف در چند endpoint تکرار می‌شود.

خروجی مورد انتظار: جداسازی مسئولیت‌ها فقط پس از مشاهدهٔ تکرار و پیچیدگی.

## پیش‌نیاز و معیار عبور

فصل‌های ۱ تا ۵؛ CRUD حافظه‌ای فصل ۴.

پیش از ادامه، خروجی بالا را با یک ورودی معتبر و یک حالت خطا نمایش بده و دلیل انتخاب راهکار را توضیح بده. تکمیل پوشه به معنی تأیید پیشرفت هنرجو نیست.

## سرفصل و مسیر تکمیل محتوا

APIRouter و /api/v1، Separation of Concerns، SOLID با مثال، core و Configuration، Environment Variables، DI و Depends، Service و Repository حافظه‌ای، Domain Model، Exception Handler، Lifespan، Logging، Middleware مقدماتی، Application Factory و Circular Import؛ مقایسهٔ Layered و Clean Architecture بدون تحمیل ساختار کامل.

فایل‌های جلسه‌ها و نوت‌بوک، محتوای موجود دوره‌اند. این سرفصل برنامهٔ تکمیل آن‌هاست؛ وجود یک موضوع در این فهرست به معنی وجود پیاده‌سازی کامل آن در نوت‌بوک نیست. برای تدوین هر جلسه از [قالب درس](../course-guide/LESSON_TEMPLATE.md) استفاده کن و هر بار فقط یک درس را ارائه بده.

## آماده‌سازی

از پوشهٔ همین فصل اجرا کن؛ نام پروژه در pyproject.toml شناسهٔ قبلی محیط است و مستقل از شمارهٔ جدید فصل باقی مانده تا uv.lock تغییر نکند.

```powershell
uv sync --locked
uv run --locked python --version
uv sync --locked --group notebook
```

[نوت‌بوک مثال‌ها](examples.ipynb) را در VS Code باز کن و کرنل `.venv/Scripts/python.exe` همین فصل را انتخاب کن. نام و جای فایل‌های دمو در نوت‌بوک آمده است. مثال‌های فصل‌ها مستقل‌اند؛ انتقال تغییرات به پروژهٔ پیوسته باید آگاهانه و با بررسی رفتار قبلی انجام شود. برای سرویس‌های بیرونی تنظیمات همان جلسه لازم است.

## جلسه‌ها؛ به ترتیب اجرا کن

- [۱. چرا معماری اهمیت دارد؟](lessons/01_before-refactor/README.md)
- [۲. APIRouter؛ جداسازی مسیرها](lessons/02_routers/README.md)
- [۳. Service Layer؛ قوانین تخفیف](lessons/03_services/README.md)
- [۴. Repository Pattern](lessons/04_repositories/README.md)
- [۵. Dependency Injection از صفر](lessons/05_dependency-injection/README.md)
- [۶. Depends و چرخه عمر](lessons/06_depends-lifecycle/README.md)
- [۷. بازطراحی پروژه فروشگاه](lessons/07_refactor/README.md)

قبلی: [Async و هم‌زمانی درخواست‌ها](../05_async_concurrency/README.md) | بعدی: [دیتابیس، موجودی و سفارش](../07_database_orders/README.md)

[راهنمای دوره](../README.md) · [قواعد پروژه](../course-guide/PROJECT.md)
