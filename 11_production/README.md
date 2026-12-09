# فصل 11 — استقرار و پایش

استقرار آزمایشی FastShop با کانتینر، HTTPS، health check و داشبورد عملیاتی.

## آماده‌سازی

Docker، Linux مقدماتی، تست‌های پروژه و محیط staging

از ریشهٔ همین فصل اجرا کنید.

```powershell
uv sync --locked
uv run --locked python --version
```

## جلسه‌ها

- [۱. Development در برابر Production](lessons/01_health-settings/README.md)
- [۲. Dockerfile](lessons/02_dockerfile/README.md)
- [۳. Docker Compose و سرویس‌ها](lessons/03_compose/README.md)
- [۴. Uvicorn Workers و منابع](lessons/04_workers/README.md)
- [۵. Nginx، Reverse Proxy و HTTPS](lessons/05_nginx-https/README.md)
- [۶. CI/CD و انتشار](lessons/06_ci-cd/README.md)
- [۷. Logging و Monitoring](lessons/07_logging-monitoring/README.md)
- [۸. Prometheus، Grafana و تحلیل عملکرد](lessons/08_prometheus-grafana/README.md)

[راهنمای سراسری](../README.md)
