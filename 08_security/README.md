# فصل 8 — احراز هویت و مجوز دسترسی

ثبت‌نام و ورود، endpoint محافظت‌شده و تست عدم دسترسی به سفارش دیگران.

## آماده‌سازی

API و دیتابیس کاربران؛ HTTPS برای محیط واقعی؛ هیچ secret واقعی در فیلم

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

- [۱. Authentication و Authorization](lessons/01_auth-authz/README.md)
- [۲. Password Hashing](lessons/02_password-hashing/README.md)
- [۳. طراحی Login](lessons/03_login/README.md)
- [۴. JWT؛ ساختار و اعتبارسنجی](lessons/04_jwt/README.md)
- [۵. Access Token و Refresh Token](lessons/05_refresh-tokens/README.md)
- [۶. RBAC و مالکیت منابع](lessons/06_rbac-ownership/README.md)
- [۷. OAuth2 و OIDC](lessons/07_oauth2-oidc/README.md)
- [۸. CORS، Rate Limit و چک امنیت](lessons/08_cors-rate-limit/README.md)

[راهنمای سراسری](../README.md)
