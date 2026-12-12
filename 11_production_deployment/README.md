# فصل ۱۱ — استقرار، پایش و مقیاس‌پذیری

سطح: **پیشرفته** | پروژه: **FastShop؛ فروشگاه اینترنتی کتاب و لوازم‌تحریر**

## مسئله و خروجی فصل

در فصل بازگشایی مدارس ترافیک دفتر و کتاب زیاد می‌شود؛ خطا و زمان پاسخ را اندازه می‌گیریم.

خروجی مورد انتظار: طرح استقرار staging با تست، تنظیمات و پایش مشخص.

## پیش‌نیاز و معیار عبور

فصل‌های ۷ تا ۱۰؛ Docker و Linux مقدماتی.

پیش از ادامه، خروجی بالا را با یک ورودی معتبر و یک حالت خطا نمایش بده و دلیل انتخاب راهکار را توضیح بده. تکمیل پوشه به معنی تأیید پیشرفت هنرجو نیست.

## سرفصل و مسیر تکمیل محتوا

Docker/Compose، Linux، Nginx، Reverse Proxy/HTTPS، Uvicorn Workers، CI/CD، Health Check، Structured Logging، Metrics، Monitoring، Distributed Tracing، Observability و Performance؛ مقایسهٔ Monolith/Microservices براساس نیاز اندازه‌گیری‌شده.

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

- [۱. Development در برابر Production](lessons/01_health-settings/README.md)
- [۲. Dockerfile](lessons/02_dockerfile/README.md)
- [۳. Docker Compose و سرویس‌ها](lessons/03_compose/README.md)
- [۴. Uvicorn Workers و منابع](lessons/04_workers/README.md)
- [۵. Nginx، Reverse Proxy و HTTPS](lessons/05_nginx-https/README.md)
- [۶. CI/CD و انتشار](lessons/06_ci-cd/README.md)
- [۷. Logging و Monitoring](lessons/07_logging-monitoring/README.md)
- [۸. Prometheus، Grafana و تحلیل عملکرد](lessons/08_prometheus-grafana/README.md)

قبلی: [امکانات پیشرفته و پایداری خرید](../10_advanced_features/README.md) | بعدی: [دستیار هوشمند کتاب و لوازم‌تحریر](../12_ai_assistant/README.md)

[راهنمای دوره](../README.md) · [قواعد پروژه](../course-guide/PROJECT.md)
