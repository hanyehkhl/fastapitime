# فصل 10 — تست و بارسنجی

مجموعه تست خودکار فروشگاه و گزارش آزمایش بار قابل تکرار.

## آماده‌سازی

سرویس قیمت، repository، auth و دیتابیس آزمایشی مستقل

از ریشهٔ همین فصل اجرا کنید.

```powershell
uv sync --locked
uv run --locked python --version
```

## جلسه‌ها

- [۱. طراحی سناریوهای تست](lessons/01_test-scenarios/README.md)
- [۲. Pytest و تست تخفیف](lessons/02_pytest-unit/README.md)
- [۳. TestClient و تست Endpoint](lessons/03_testclient/README.md)
- [۴. Mocking سرویس پرداخت](lessons/04_payment-mocks/README.md)
- [۵. Integration Test و دیتابیس](lessons/05_database-integration/README.md)
- [۶. تست امنیت و دسترسی](lessons/06_security-tests/README.md)
- [۷. Load Testing با Locust](lessons/07_locust/README.md)

[راهنمای سراسری](../README.md)
