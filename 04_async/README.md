# فصل 4 — Async و هم‌زمانی

آزمایش مقایسه endpointهای blocking و non-blocking با چند درخواست هم‌زمان.

## آماده‌سازی

Python، توابع، FastAPI ساده و امکان اجرای محلی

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

- [۱. Blocking و Non-blocking](lessons/01_blocking/README.md)
- [۲. Process و Thread](lessons/02_threads-processes/README.md)
- [۳. Concurrency در مقابل Parallelism](lessons/03_concurrency-parallelism/README.md)
- [۴. Coroutine و Event Loop](lessons/04_coroutines-event-loop/README.md)
- [۵. Async و Await در درخواست HTTP](lessons/05_async-http/README.md)
- [۶. AsyncIO؛ اجرای چند وظیفه](lessons/06_asyncio-gather/README.md)
- [۷. Starlette، ASGI و Uvicorn](lessons/07_asgi-uvicorn/README.md)
- [۸. آزمایش تحت بار](lessons/08_load-comparison/README.md)

[راهنمای سراسری](../README.md)
