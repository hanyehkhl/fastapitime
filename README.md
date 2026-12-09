# محیط ضبط دورهٔ FastShop

پوشه‌های فصل‌ها بر اساس نام سندهای Word دوره نام‌گذاری شده‌اند. شمارهٔ پوشه‌های داخل `lessons` با شمارهٔ ویدیوهای هر فصل مطابقت دارد. فایل Markdown هر جلسه مراحل دمو و معیار قبولی تمرین را دارد. کد هر دمو را در پوشهٔ جلسه یا در ریشهٔ فصل قرار دهید، بسته به اینکه دمو مستقل است یا بخشی از پروژهٔ همان فصل.

| پوشه | فصل | تعداد جلسه |
| --- | --- | --- |
| [`01_web`](01_web/README.md) | وب و اولین API | ۵ |
| [`02_python`](02_python/README.md) | مبانی پایتون | ۶ |
| [`03_pydantic`](03_pydantic/README.md) | مدل‌ها و اعتبارسنجی Pydantic | ۷ |
| [`04_async`](04_async/README.md) | Async و هم‌زمانی | ۸ |
| [`05_api`](05_api/README.md) | طراحی API | ۷ |
| [`06_architecture`](06_architecture/README.md) | معماری لایه‌ای | ۷ |
| [`07_database`](07_database/README.md) | دیتابیس و SQLAlchemy | ۸ |
| [`08_security`](08_security/README.md) | احراز هویت و مجوز دسترسی | ۸ |
| [`09_advanced`](09_advanced/README.md) | قابلیت‌های پیشرفته | ۸ |
| [`10_testing`](10_testing/README.md) | تست و بارسنجی | ۷ |
| [`11_production`](11_production/README.md) | استقرار و پایش | ۸ |
| [`12_ai`](12_ai/README.md) | دستیار هوش مصنوعی فروشگاه | ۷ |

## اجرا در PowerShell

پس از دریافت مخزن، از ریشهٔ آن این فرمان‌ها را اجرا کنید. `uv sync --locked` محیط محلی `.venv` را از روی `uv.lock` می‌سازد. برای فصل‌های دیگر، مسیر را عوض کنید.

```powershell
Set-Location .\01_web
uv sync --locked
uv run --locked python --version
```

پس از ساخت `main.py` برای جلسهٔ اول FastAPI، از همان پوشهٔ فصل سرور را اجرا کنید و `http://127.0.0.1:8000/docs` را در مرورگر باز کنید.

```powershell
uv run --locked uvicorn main:app --reload
```

برای دموهای دیتابیس، صف، استقرار و مدل بیرونی، سرویس و تنظیمات همان جلسه را جداگانه آماده کنید. محیط‌های پایتون شامل کتابخانه‌های لازم برای اتصال به PostgreSQL، Redis و API مدل هستند. در فصل ۱۲، SDK اوپن‌ای‌آی برای نمونهٔ اتصال به سرویس بیرونی نصب شده است.
