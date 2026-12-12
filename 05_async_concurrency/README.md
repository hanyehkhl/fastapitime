# فصل ۵ — Async و هم‌زمانی درخواست‌ها

سطح: **متوسط** | پروژه: **FastShop؛ فروشگاه اینترنتی کتاب و لوازم‌تحریر**

## مسئله و خروجی فصل

دریافت زمان ارسال کتاب نباید پاسخ جست‌وجوی دفتر را متوقف کند.

خروجی مورد انتظار: مقایسهٔ قابل اندازه‌گیری درخواست‌های blocking و non-blocking.

## پیش‌نیاز و معیار عبور

API قابل اجرا از فصل ۴ و توابع پایتون.

پیش از ادامه، خروجی بالا را با یک ورودی معتبر و یک حالت خطا نمایش بده و دلیل انتخاب راهکار را توضیح بده. تکمیل پوشه به معنی تأیید پیشرفت هنرجو نیست.

## سرفصل و مسیر تکمیل محتوا

Sync/Async، Thread/Process، Concurrency/Parallelism، Event Loop، Coroutine، async/await، asyncio، Thread Pool و اجرای sync/async در FastAPI؛ Race Condition با نمونهٔ حافظه‌ای، سپس راهکار دیتابیسی در فصل ۷.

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

- [۱. Blocking و Non-blocking](lessons/01_blocking/README.md)
- [۲. Process و Thread](lessons/02_threads-processes/README.md)
- [۳. Concurrency در مقابل Parallelism](lessons/03_concurrency-parallelism/README.md)
- [۴. Coroutine و Event Loop](lessons/04_coroutines-event-loop/README.md)
- [۵. Async و Await در درخواست HTTP](lessons/05_async-http/README.md)
- [۶. AsyncIO؛ اجرای چند وظیفه](lessons/06_asyncio-gather/README.md)
- [۷. Starlette، ASGI و Uvicorn](lessons/07_asgi-uvicorn/README.md)
- [۸. آزمایش تحت بار](lessons/08_load-comparison/README.md)

قبلی: [طراحی API کاتالوگ فروشگاه](../04_api_catalog/README.md) | بعدی: [رشد تدریجی معماری پروژه](../06_project_architecture/README.md)

[راهنمای دوره](../README.md) · [قواعد پروژه](../course-guide/PROJECT.md)
