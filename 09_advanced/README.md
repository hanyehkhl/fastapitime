# فصل 9 — قابلیت‌های پیشرفته

سفارش با پاسخ سریع، کار پس‌زمینه قابل پیگیری و امکانات جست‌وجو و اعلان.

## آماده‌سازی

API، دیتابیس، auth؛ Redis و Worker در محیط آزمایشی

از ریشهٔ همین فصل اجرا کنید.

```powershell
uv sync --locked
uv run --locked python --version
```

## نوت‌بوک مثال‌ها

[باز کردن مثال‌های فصل](./examples.ipynb)

از پوشهٔ همین فصل محیط نوت‌بوک را آماده کنید. فایل را در VS Code باز کنید، از Select Kernel پایتون `.venv/Scripts/python.exe` همین فصل را برگزینید و سلول‌ها را به ترتیب اجرا کنید.

```powershell
uv sync --locked --group notebook
```

نام و جای فایل‌های دمو داخل نوت‌بوک آمده است تا بتوانید هنگام ضبط آن‌ها را در پروژه بسازید.

## جلسه‌ها

- [۱. Background Tasks و ایمیل](lessons/01_background-tasks/README.md)
- [۲. Celery و صف وظایف](lessons/02_celery-worker/README.md)
- [۳. Redis و Cache](lessons/03_redis-cache/README.md)
- [۴. Middleware و Request ID](lessons/04_middleware/README.md)
- [۵. Pagination، Sorting و Filtering](lessons/05_pagination/README.md)
- [۶. آپلود و دانلود فایل](lessons/06_uploads-downloads/README.md)
- [۷. WebSocket و وضعیت زنده سفارش](lessons/07_websocket/README.md)
- [۸. Streaming و Server-Sent Events](lessons/08_server-sent-events/README.md)

[راهنمای سراسری](../README.md)
