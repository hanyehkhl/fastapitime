# فصل ۱۰ — امکانات پیشرفته و پایداری خرید

سطح: **پیشرفته** | پروژه: **FastShop؛ فروشگاه اینترنتی کتاب و لوازم‌تحریر**

## مسئله و خروجی فصل

کاتالوگ کتاب پرترافیک شده و اعلان آماده‌سازی سفارش باید پس‌زمینه اجرا شود.

خروجی مورد انتظار: کش کاتالوگ، صف اعلان، تصویر کالا و پیگیری سفارش.

## پیش‌نیاز و معیار عبور

فصل‌های ۵ تا ۹؛ تست‌های پایهٔ سفارش برقرار باشند.

پیش از ادامه، خروجی بالا را با یک ورودی معتبر و یک حالت خطا نمایش بده و دلیل انتخاب راهکار را توضیح بده. تکمیل پوشه به معنی تأیید پیشرفت هنرجو نیست.

## سرفصل و مسیر تکمیل محتوا

Background Tasks، Celery/Task Queue، Redis/Cache Invalidation، Middleware/Request ID، Pagination/Sorting/Filtering پیشرفته، Upload، WebSocket/SSE؛ Idempotency برای ثبت سفارش و callback پرداخت آزمایشی، Retry محدود، Timeout و Circuit Breaker؛ اجرای چندبارهٔ کار نباید موجودی را دوبار کم کند.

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

- [1. Background Tasks و ایمیل](lessons/01_background-tasks/README.md)
- [2. Celery و صف وظایف](lessons/02_celery-worker/README.md)
- [3. Redis و Cache](lessons/03_redis-cache/README.md)
- [4. Middleware و Request ID](lessons/04_middleware/README.md)
- [5. Pagination، Sorting و Filtering](lessons/05_pagination/README.md)
- [6. آپلود و دانلود فایل](lessons/06_uploads-downloads/README.md)
- [7. WebSocket و وضعیت زندهٔ سفارش](lessons/07_websocket/README.md)
- [8. Streaming و Server-Sent Events](lessons/08_server-sent-events/README.md)

قبلی: [تست رفتار فروشگاه و کیفیت](../09_testing_quality/README.md) | بعدی: [استقرار، پایش و مقیاس‌پذیری](../11_production_deployment/README.md)

[راهنمای دوره](../README.md) · [قواعد پروژه](../course-guide/PROJECT.md)
