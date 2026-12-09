# فصل 1 — وب و اولین API

یک API کوچک که فهرست محصولات نمونه را برمی‌گرداند.

## آماده‌سازی

Python، مرورگر، DevTools و یک فایل main.py؛ مدرس برای دموهای اولیه از قبل API کوچک محلی آماده کند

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

- [۱. سفر یک درخواست از مرورگر تا سرور](lessons/01_http-request/README.md)
- [۲. کالبدشکافی HTTP](lessons/02_http-methods-status/README.md)
- [۳. JSON؛ زبان مشترک سرویس‌ها](lessons/03_json/README.md)
- [۴. REST در برابر GraphQL](lessons/04_rest-graphql/README.md)
- [۵. اولین API با FastAPI](lessons/05_first-fastapi/README.md)

[راهنمای سراسری](../README.md)
