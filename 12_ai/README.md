# فصل 12 — دستیار هوش مصنوعی فروشگاه

دستیار فروشگاه با پاسخ مبتنی بر داده، جریان تدریجی، حافظه محدود و ابزارهای مجاز.

## آماده‌سازی

FastShop مستقر، auth، streaming، دیتابیس و مدل محلی یا API آزمایشی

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

- [۱. تبدیل مدل به سرویس Inference](lessons/01_inference/README.md)
- [۲. اتصال FastAPI به LLM](lessons/02_llm-provider/README.md)
- [۳. Session و تاریخچه گفتگو](lessons/03_conversation-history/README.md)
- [۴. Streaming پاسخ مدل](lessons/04_model-streaming/README.md)
- [۵. Embedding و RAG محصولات](lessons/05_embeddings-rag/README.md)
- [۶. ابزارهای AI Agent](lessons/06_agent-tools/README.md)
- [۷. معماری و استقرار دستیار](lessons/07_assistant-staging/README.md)

[راهنمای سراسری](../README.md)
