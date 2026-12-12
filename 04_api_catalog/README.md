# فصل ۴ — طراحی API کاتالوگ فروشگاه

سطح: **متوسط** | پروژه: **FastShop؛ فروشگاه اینترنتی کتاب و لوازم‌تحریر**

## مسئله و خروجی فصل

مشتری کتاب را با نام نویسنده و لوازم‌تحریر را با دسته و برند جست‌وجو می‌کند.

خروجی مورد انتظار: CRUD حافظه‌ای محصولات با فیلتر و پاسخ خطای مشخص.

## پیش‌نیاز و معیار عبور

فصل‌های ۱ تا ۳؛ Async هنوز لازم نیست.

پیش از ادامه، خروجی بالا را با یک ورودی معتبر و یک حالت خطا نمایش بده و دلیل انتخاب راهکار را توضیح بده. تکمیل پوشه به معنی تأیید پیشرفت هنرجو نیست.

## سرفصل و مسیر تکمیل محتوا

Path Operation، Path/Query Parameter، Body، Header/Cookie، Response Model، Status Code، REST و OpenAPI؛ صفحه‌بندی اولیه با limit/offset. APIRouter و نسخه‌بندی ساختاری در فصل ۶ معرفی می‌شوند.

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

- [۱. طراحی Endpointهای فروشگاه](lessons/01_endpoint-design/README.md)
- [۲. Path Parameter؛ شناسه محصول](lessons/02_path-parameters/README.md)
- [۳. Query Parameter؛ فیلتر و جست‌وجو](lessons/03_query-parameters/README.md)
- [۴. Request Body؛ ثبت و ویرایش](lessons/04_request-body/README.md)
- [۵. Header و Cookie](lessons/05_headers-cookies/README.md)
- [۶. Response Model و Status Code](lessons/06_response-models/README.md)
- [۷. Swagger، OpenAPI و مدیریت خطا](lessons/07_openapi-errors/README.md)

قبلی: [اعتبارسنجی کتاب و لوازم‌تحریر](../03_pydantic_validation/README.md) | بعدی: [Async و هم‌زمانی درخواست‌ها](../05_async_concurrency/README.md)

[راهنمای دوره](../README.md) · [قواعد پروژه](../course-guide/PROJECT.md)
