<div align="center">
  <img src="assets/fastapi-quality.png" alt="FastAPI Quality" width="100%">
</div>

<p align="center"><a href="README.md">English</a> · <a href="https://ardavanshamroshan.github.io/ai-skills/fa/skills/fastapi-quality">نصب و مثال فارسی</a> · <a href="README.md#skills">فهرست مهارت‌ها</a></p>

<h1 dir="rtl" lang="fa">تحلیل و بازآرایی سرویس‌ها با FastAPI Quality</h1>

<p dir="rtl" lang="fa">اگر <bdi dir="ltr">Node.js</bdi> و <bdi dir="ltr">Git</bdi> نصب هستند، دستور زیر را در پوشهٔ پروژه اجرا کنید. برای کرسر، <code dir="ltr">cursor</code> را جایگزین <code dir="ltr">codex</code> کنید.</p>

```sh
npx skills add ardavanshamroshan/fastapi-quality --skill fastapi-quality-review --agent codex
```

<p dir="rtl" lang="fa">در گفت‌وگویی تازه، <code dir="ltr">$fastapi-quality-review</code> را انتخاب کنید و این درخواست را بفرستید.</p>

<blockquote dir="rtl" lang="fa">مسیر یک درخواست را تا تابع کمکی دنبال کن. کدام فراخوانی ممکن است اجرای درخواست دوم را متوقف کند؟ فقط کد را بخوان و گزارش بده.</blockquote>

<p dir="rtl" lang="fa"><a href="examples/concurrency/README.md">مثال عملی</a> · <a href="https://github.com/ardavanshamroshan/fastapi-quality/releases/tag/v1.0.1">دریافت نسخهٔ <bdi dir="ltr">v1.0.1</bdi></a> · <a href="docs/evaluation.md">نتیجهٔ ارزیابی به انگلیسی</a></p>

<p dir="rtl" lang="fa">در این مثال بررسی می‌کنید که هنگام انتظار یک درخواست، درخواست دیگری هم اجرا می‌شود یا نه.</p>

<p dir="rtl" lang="fa">این هشت مهارت را برای پروژه‌های پایتون و FastAPI نوشتم تا مسیر اجرای یک درخواست را از ورود به برنامه تا پایگاه داده بررسی کنم. هر مهارت را می‌توانید جداگانه در کدکس یا کرسر نصب کنید.</p>

<p dir="rtl" lang="fa">برای بازبینی یک تغییر از <code dir="ltr">review</code> و برای بررسی ساختار چند ماژول از <code dir="ltr">audit</code> استفاده کنید. هر دو فقط گزارش می‌دهند. با <code dir="ltr">cleanup</code> کد را ساده کنید و با <code dir="ltr">refactor</code> منطق تکراری را جدا کنید و نحوهٔ اجرای عملیات ورودی و خروجی را بهبود دهید.</p>

<p dir="rtl" lang="fa">برای برنامه‌ریزی انتشار تدریجی API و بازگشت به نسخهٔ قبلی از <code dir="ltr">migrate</code> کمک بگیرید. سه مهارت دیگر برای بررسی سازگاری نسخه‌ها، پیاده‌سازی قواعد دسترسی و یادگیری با مثال هستند.</p>

<h2 dir="rtl" lang="fa">آیا این درخواست بقیه را معطل می‌کند؟</h2>

```python
@router.get("/summary")
async def summary():
    return read_summary()  # direct call to a synchronous database driver
```

<p dir="rtl" lang="fa">از ایجنت بخواهید مسیر <code dir="ltr">GET /summary</code> را تا درایور پایگاه داده دنبال کند و محل هر فراخوانی را نشان بدهد. از روی <code dir="ltr">async def</code> به‌تنهایی نمی‌توان نتیجه گرفت که عملیات داخل تابع ناهمگام است. اگر کد تابع کمکی در دسترس نیست، این محدودیت باید در گزارش مشخص باشد.</p>
