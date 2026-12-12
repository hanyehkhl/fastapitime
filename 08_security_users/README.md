# فصل ۸ — کاربران و امنیت فروشگاه

سطح: **متوسط تا پیشرفته** | پروژه: **FastShop؛ فروشگاه اینترنتی کتاب و لوازم‌تحریر**

## مسئله و خروجی فصل

مشتری فقط سفارش خودش را می‌بیند و فقط مدیر قیمت کتاب و موجودی دفتر را تغییر می‌دهد.

خروجی مورد انتظار: ثبت‌نام و ورود؛ جداسازی دسترسی مشتری و مدیر.

## پیش‌نیاز و معیار عبور

فصل‌های ۶ و ۷؛ کاربران و سفارش‌ها در دیتابیس.

پیش از ادامه، خروجی بالا را با یک ورودی معتبر و یک حالت خطا نمایش بده و دلیل انتخاب راهکار را توضیح بده. تکمیل پوشه به معنی تأیید پیشرفت هنرجو نیست.

## سرفصل و مسیر تکمیل محتوا

Authentication/Authorization، Password Hashing، JWT، Access/Refresh Token، OAuth2/OIDC، RBAC، مالکیت منابع، CORS، Rate Limiting، Secrets و آسیب‌پذیری‌های رایج API؛ اعتماد نکردن به قیمت و نقش ارسالی کلاینت.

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

- [1. Authentication و Authorization](lessons/01_auth-authz/README.md)
- [2. Password Hashing](lessons/02_password-hashing/README.md)
- [3. طراحی Login](lessons/03_login/README.md)
- [4. JWT، ساختار و اعتبارسنجی](lessons/04_jwt/README.md)
- [5. Access Token و Refresh Token](lessons/05_refresh-tokens/README.md)
- [6. RBAC و مالکیت منابع](lessons/06_rbac-ownership/README.md)
- [7. OAuth2 و OIDC](lessons/07_oauth2-oidc/README.md)
- [8. CORS، Rate Limit و چک امنیت](lessons/08_cors-rate-limit/README.md)

قبلی: [دیتابیس، موجودی و سفارش](../07_database_orders/README.md) | بعدی: [تست رفتار فروشگاه و کیفیت](../09_testing_quality/README.md)

[راهنمای دوره](../README.md) · [قواعد پروژه](../course-guide/PROJECT.md)
