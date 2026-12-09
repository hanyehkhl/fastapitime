# فصل 3 — مدل‌ها و اعتبارسنجی Pydantic

مدل ورودی محصول و سبد خرید همراه آزمون داده درست و نادرست.

## آماده‌سازی

Python، type hint و محیط مجازی؛ مثال‌ها بر پایه Pydantic v2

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

- [۱. چرا اعتبارسنجی لازم است؟](lessons/01_validation/README.md)
- [۲. BaseModel و تبدیل نوع](lessons/02_basemodel/README.md)
- [۳. Field و Annotated](lessons/03_fields/README.md)
- [۴. Field Validator](lessons/04_field-validator/README.md)
- [۵. Model Validator](lessons/05_model-validator/README.md)
- [۶. Nested Models؛ سبد خرید](lessons/06_nested-models/README.md)
- [۷. Serialization و Settings](lessons/07_serialization-settings/README.md)

[راهنمای سراسری](../README.md)
