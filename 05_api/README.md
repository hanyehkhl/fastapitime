# فصل 5 — طراحی API

CRUD آزمایشی محصولات با قرارداد ورودی، خروجی و خطاهای روشن.

## آماده‌سازی

فصل‌های Pydantic و مبانی وب؛ داده آزمایشی در حافظه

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

- [۱. طراحی Endpointهای فروشگاه](lessons/01_endpoint-design/README.md)
- [۲. Path Parameter؛ شناسه محصول](lessons/02_path-parameters/README.md)
- [۳. Query Parameter؛ فیلتر و جست‌وجو](lessons/03_query-parameters/README.md)
- [۴. Request Body؛ ثبت و ویرایش](lessons/04_request-body/README.md)
- [۵. Header و Cookie](lessons/05_headers-cookies/README.md)
- [۶. Response Model و Status Code](lessons/06_response-models/README.md)
- [۷. Swagger، OpenAPI و مدیریت خطا](lessons/07_openapi-errors/README.md)

[راهنمای سراسری](../README.md)
