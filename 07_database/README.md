# فصل 7 — دیتابیس و SQLAlchemy

دیتابیس پایدار فروشگاه با CRUD، رابطه سفارش و کاهش موجودی اتمیک.

## آماده‌سازی

معماری لایه‌ای، SQL مقدماتی؛ PostgreSQL محلی برای آزمایش هم‌زمانی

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

- [۱. طراحی دیتابیس فروشگاه](lessons/01_database-design/README.md)
- [۲. SQLAlchemy و ORM](lessons/02_sqlalchemy-orm/README.md)
- [۳. Session و AsyncSession](lessons/03_sessions/README.md)
- [۴. CRUD با Repository](lessons/04_repository-crud/README.md)
- [۵. روابط سفارش و محصولات](lessons/05_relationships/README.md)
- [۶. Transaction، Lock و Rollback](lessons/06_transactions/README.md)
- [۷. Migration با Alembic](lessons/07_migrations/README.md)
- [۸. Index، Pool و N+1](lessons/08_query-performance/README.md)

[راهنمای سراسری](../README.md)
