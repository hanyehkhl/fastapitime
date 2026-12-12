# فصل ۷ — دیتابیس، موجودی و سفارش

سطح: **متوسط تا پیشرفته** | پروژه: **FastShop؛ فروشگاه اینترنتی کتاب و لوازم‌تحریر**

## مسئله و خروجی فصل

دو مشتری آخرین جلد یک کتاب را هم‌زمان می‌خرند؛ سفارش نباید موجودی را منفی کند.

خروجی مورد انتظار: ذخیرهٔ پایدار کالا، سبد و سفارش با تراکنش موجودی.

## پیش‌نیاز و معیار عبور

فصل‌های ۵ و ۶؛ مقدمات SQL در جلسهٔ طراحی دیتابیس.

پیش از ادامه، خروجی بالا را با یک ورودی معتبر و یک حالت خطا نمایش بده و دلیل انتخاب راهکار را توضیح بده. تکمیل پوشه به معنی تأیید پیشرفت هنرجو نیست.

## سرفصل و مسیر تکمیل محتوا

SQL/PostgreSQL، SQLAlchemy 2، Engine، Session/AsyncSession، Connection Pool، Relationship، Transaction، Lock/Rollback، Alembic، Migration، N+1، Index و Unit of Work؛ مبلغ و نام محصول در OrderItem هنگام سفارش snapshot می‌شوند.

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

- [1. طراحی دیتابیس فروشگاه](lessons/01_database-design/README.md)
- [2. SQLAlchemy و ORM](lessons/02_sqlalchemy-orm/README.md)
- [3. Session و AsyncSession](lessons/03_sessions/README.md)
- [4. CRUD با Repository](lessons/04_repository-crud/README.md)
- [5. روابط سفارش و محصولات](lessons/05_relationships/README.md)
- [6. Transaction، Lock و Rollback](lessons/06_transactions/README.md)
- [7. Migration با Alembic](lessons/07_migrations/README.md)
- [8. Index، Pool و N+1](lessons/08_query-performance/README.md)

قبلی: [رشد تدریجی معماری پروژه](../06_project_architecture/README.md) | بعدی: [کاربران و امنیت فروشگاه](../08_security_users/README.md)

[راهنمای دوره](../README.md) · [قواعد پروژه](../course-guide/PROJECT.md)
