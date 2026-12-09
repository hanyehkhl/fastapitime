# محیط ضبط دورهٔ FastShop

پوشه‌های فصل‌ها بر اساس نام سندهای Word دوره نام‌گذاری شده‌اند. شمارهٔ پوشه‌های داخل `lessons` با شمارهٔ ویدیوهای هر فصل مطابقت دارد. فایل Markdown هر جلسه مراحل دمو و معیار قبولی تمرین را دارد. کد هر دمو را در پوشهٔ جلسه یا در ریشهٔ فصل قرار دهید، بسته به اینکه دمو مستقل است یا بخشی از پروژهٔ همان فصل.

| پوشه | فصل | تعداد جلسه | مثال‌ها |
| --- | --- | --- | --- |
| [`01_web`](01_web/README.md) | وب و اولین API | ۵ | [نوت‌بوک](01_web/examples.ipynb) |
| [`02_python`](02_python/README.md) | مبانی پایتون | ۶ | [نوت‌بوک](02_python/examples.ipynb) |
| [`03_pydantic`](03_pydantic/README.md) | مدل‌ها و اعتبارسنجی Pydantic | ۷ | [نوت‌بوک](03_pydantic/examples.ipynb) |
| [`04_async`](04_async/README.md) | Async و هم‌زمانی | ۸ | [نوت‌بوک](04_async/examples.ipynb) |
| [`05_api`](05_api/README.md) | طراحی API | ۷ | [نوت‌بوک](05_api/examples.ipynb) |
| [`06_architecture`](06_architecture/README.md) | معماری لایه‌ای | ۷ | [نوت‌بوک](06_architecture/examples.ipynb) |
| [`07_database`](07_database/README.md) | دیتابیس و SQLAlchemy | ۸ | [نوت‌بوک](07_database/examples.ipynb) |
| [`08_security`](08_security/README.md) | احراز هویت و مجوز دسترسی | ۸ | [نوت‌بوک](08_security/examples.ipynb) |
| [`09_advanced`](09_advanced/README.md) | قابلیت‌های پیشرفته | ۸ | [نوت‌بوک](09_advanced/examples.ipynb) |
| [`10_testing`](10_testing/README.md) | تست و بارسنجی | ۷ | [نوت‌بوک](10_testing/examples.ipynb) |
| [`11_production`](11_production/README.md) | استقرار و پایش | ۸ | [نوت‌بوک](11_production/examples.ipynb) |
| [`12_ai`](12_ai/README.md) | دستیار هوش مصنوعی فروشگاه | ۷ | [نوت‌بوک](12_ai/examples.ipynb) |


## اجرای نوت‌بوک‌ها

برای هر فصل یک `examples.ipynb` شامل مثال‌های جلسه‌ها وجود دارد. از ریشهٔ مخزن وارد فصل موردنظر شوید. سپس فایل را در VS Code باز کنید، در Select Kernel مفسر `.venv/Scripts/python.exe` همان فصل را برگزینید و Run All را بزنید.

```powershell
Set-Location .\01_web
uv sync --locked --group notebook
```

برای اجرای نمونهٔ همین فصل در JupyterLab نیز می‌توانید کرنل را یک‌بار ثبت کنید و هنگام باز کردن فایل، نام همان کرنل را انتخاب کنید. برای هر فصل نام متفاوتی به `--name` بدهید.

```powershell
uv run --locked --group notebook python -m ipykernel install --user --name fastshop-01 --display-name "FastShop 01"
uvx --from jupyterlab jupyter lab examples.ipynb
```

کدهای قابل‌انتقال و نام فایل‌های پیشنهادی در نوت‌بوک‌ها آمده‌اند. فرمان‌های اختیاری سرویس‌هایی که جداگانه راه‌اندازی می‌شوند در توضیح همان درس قرار دارند.

## اجرا در PowerShell

پس از دریافت مخزن، از ریشهٔ آن این فرمان‌ها را اجرا کنید. `uv sync --locked` محیط محلی `.venv` را از روی `uv.lock` می‌سازد. برای فصل‌های دیگر، مسیر را عوض کنید.

```powershell
Set-Location .\01_web
uv sync --locked
uv run --locked python --version
```
برای شروع، در پوشهٔ فصل `uv sync --locked --group notebook` را اجرا کن.
را بزن و در VS Code کرنل .venv/Scripts/python.exe همان فصل را انتخاب کن.
cd 01_web
uv sync --locked --group notebook
پس از ساخت `main.py` برای جلسهٔ اولین API با FastAPI، از همان پوشهٔ فصل سرور را اجرا کنید و `http://127.0.0.1:8000/docs` را در مرورگر باز کنید.

```powershell
uv run --locked uvicorn main:app --reload
```

برای دموهای دیتابیس، صف، استقرار و مدل بیرونی، سرویس و تنظیمات همان جلسه را جداگانه آماده کنید. محیط‌های پایتون شامل کتابخانه‌های لازم برای اتصال به PostgreSQL، Redis و API مدل هستند. در فصل ۱۲، SDK اوپن‌ای‌آی برای نمونهٔ اتصال به سرویس بیرونی نصب شده است.
