# فصل 6 — معماری لایه‌ای

ساختار ماژولار routers، schemas، services، repositories و tests.

## آماده‌سازی

API محصولات و مدل‌های Pydantic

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

- [۱. چرا معماری اهمیت دارد؟](lessons/01_before-refactor/README.md)
- [۲. APIRouter؛ جداسازی مسیرها](lessons/02_routers/README.md)
- [۳. Service Layer؛ قوانین تخفیف](lessons/03_services/README.md)
- [۴. Repository Pattern](lessons/04_repositories/README.md)
- [۵. Dependency Injection از صفر](lessons/05_dependency-injection/README.md)
- [۶. Depends و چرخه عمر](lessons/06_depends-lifecycle/README.md)
- [۷. بازطراحی پروژه فروشگاه](lessons/07_refactor/README.md)

[راهنمای سراسری](../README.md)
