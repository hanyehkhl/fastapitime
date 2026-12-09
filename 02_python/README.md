# فصل 2 — مبانی پایتون

ماژول مستقل محاسبه سفارش با تست ساده و ساختار پکیج.

## آماده‌سازی

فصل اول، Python و محیط مجازی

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

- [۱. Type Hint؛ قرارداد ورودی](lessons/01_type-hints/README.md)
- [۲. مدیریت خطا؛ سفارش نامعتبر](lessons/02_errors/README.md)
- [۳. Decorator؛ زمان‌سنجی](lessons/03_decorators/README.md)
- [۴. Generator؛ پردازش داده حجیم](lessons/04_generators/README.md)
- [۵. Context Manager؛ منابع](lessons/05_context-managers/README.md)
- [۶. ساختار پروژه و محیط مجازی](lessons/06_project-layout/README.md)

[راهنمای سراسری](../README.md)
