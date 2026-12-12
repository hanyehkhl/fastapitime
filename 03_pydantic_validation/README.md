# فصل ۳ — اعتبارسنجی کتاب و لوازم‌تحریر

سطح: **مقدماتی تا متوسط** | پروژه: **FastShop؛ فروشگاه اینترنتی کتاب و لوازم‌تحریر**

## مسئله و خروجی فصل

کتاب نویسنده و ISBN دارد؛ دفتر تعداد برگ و مداد درجهٔ سختی دارد؛ قیمت و تعداد باید معتبر باشند.

خروجی مورد انتظار: قرارداد ورودی و خروجی محصول و اقلام سبد خرید.

## پیش‌نیاز و معیار عبور

فصل‌های ۱ و ۲.

پیش از ادامه، خروجی بالا را با یک ورودی معتبر و یک حالت خطا نمایش بده و دلیل انتخاب راهکار را توضیح بده. تکمیل پوشه به معنی تأیید پیشرفت هنرجو نیست.

## سرفصل و مسیر تکمیل محتوا

Pydantic v2، BaseModel، Field، Annotated، اعتبارسنجی فیلد و مدل، Nested Models، Model Config، Serialization و Settings؛ تفاوت Schema و مدل دیتابیس. Settings در اینجا آزمایشی است و در فصل ۶ به core منتقل می‌شود.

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

- [1. چرا اعتبارسنجی لازم است؟](lessons/01_validation/README.md)
- [2. BaseModel و تبدیل نوع](lessons/02_basemodel/README.md)
- [3. Field و Annotated](lessons/03_fields/README.md)
- [4. Field Validator](lessons/04_field-validator/README.md)
- [5. Model Validator](lessons/05_model-validator/README.md)
- [6. Nested Models برای سبد خرید](lessons/06_nested-models/README.md)
- [7. Serialization و Settings](lessons/07_serialization-settings/README.md)

قبلی: [پایتون کاربردی برای فروشگاه](../02_python_essentials/README.md) | بعدی: [طراحی API کاتالوگ فروشگاه](../04_api_catalog/README.md)

[راهنمای دوره](../README.md) · [قواعد پروژه](../course-guide/PROJECT.md)
