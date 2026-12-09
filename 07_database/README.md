# فصل 7 — دیتابیس و SQLAlchemy

دیتابیس پایدار فروشگاه با CRUD، رابطه سفارش و کاهش موجودی اتمیک.

## آماده‌سازی

معماری لایه‌ای، SQL مقدماتی؛ PostgreSQL محلی برای آزمایش هم‌زمانی

از ریشهٔ همین فصل اجرا کنید.

```powershell
uv sync --locked
uv run --locked python --version
```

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
