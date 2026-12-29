Last updated: 2026-12-07

# مكتبة stacklog للغة APL

مكتبة stacklog للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `stacklog`.

## التثبيت

```
عمار مكتبة تحميل stacklog
```

أو من داخل مشروعك:

```apl
استورد stacklog
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `stacklog`، فلازم تكون متسطبة:

```
pip install stacklog
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 17، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستاكلوج_استدعاء_ويث_ارجس` | `stacklog.call_with_args` | دالة |
| `ستاكلوج_بداية` | `stacklog.begin` | دالة |
| `ستاكلوج_جيتنارجس` | `stacklog.getnargs` | دالة |
| `ستاكلوج_ستاكتيم` | `stacklog.stacktime` | دالة |
| `ستاكلوج_ستاكلوج` | `stacklog.stacklog` | دالة |
| `ستاكلوج_ستاكلوج_سجل` | `stacklog.stacklog.log` | دالة |
| `ستاكلوج_ستاكلوج_عند_بداية` | `stacklog.stacklog.on_begin` | دالة |
| `ستاكلوج_ستاكلوج_عند_سوكسيس` | `stacklog.stacklog.on_success` | دالة |
| `ستاكلوج_ستاكلوج_عند_شرط` | `stacklog.stacklog.on_condition` | دالة |
| `ستاكلوج_ستاكلوج_عند_فيلور` | `stacklog.stacklog.on_failure` | دالة |
| `ستاكلوج_ستاكلوج_عند_يكسيت` | `stacklog.stacklog.on_exit` | دالة |
| `ستاكلوج_ستاكلوج_عند_ينتير` | `stacklog.stacklog.on_enter` | دالة |
| `ستاكلوج_سجل_شرط` | `stacklog.log_condition` | دالة |
| `ستاكلوج_سوكسيد` | `stacklog.succeed` | دالة |
| `ستاكلوج_طابق_شرط` | `stacklog.match_condition` | دالة |
| `ستاكلوج_فيل` | `stacklog.fail` | دالة |
| `ستاكلوج_يفينت` | `stacklog.Event` | دالة |
| `ستاكلوج_سوكسيس` | `stacklog.SUCCESS` | ثابت |
| `ستاكلوج_فيلور` | `stacklog.FAILURE` | ثابت |
| `ستاكلوج_يفينت_BEGIN` | `stacklog.Event.BEGIN` | ثابت |
| `ستاكلوج_يفينت_ENTER` | `stacklog.Event.ENTER` | ثابت |
| `ستاكلوج_يفينت_EXIT` | `stacklog.Event.EXIT` | ثابت |
| `ستاكلوج_يفينت_سوكسيس` | `stacklog.Event.SUCCESS` | ثابت |
| `ستاكلوج_يفينت_فيلور` | `stacklog.Event.FAILURE` | ثابت |
