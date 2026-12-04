# مكتبة portion للغة APL

مكتبة portion للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `portion`.

## التثبيت

```
عمار مكتبة تحميل portion
```

أو من داخل مشروعك:

```apl
استورد portion
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `portion`، فلازم تكون متسطبة:

```
pip install portion
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 44، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بورتيون_ابي_إنشاء_ابي` | `portion.api.create_api` | دالة |
| `بورتيون_ابي_بارتيال` | `portion.api.partial` | دالة |
| `بورتيون_فونك_افتح` | `portion.func.open` | دالة |
| `بورتيون_فونك_سينجليتون` | `portion.func.singleton` | دالة |
| `بورتيون_فونك_كرر` | `portion.func.iterate` | دالة |
| `بورتيون_فونك_كلوسيد` | `portion.func.closed` | دالة |
| `بورتيون_فونك_كلوسيدوبين` | `portion.func.closedopen` | دالة |
| `بورتيون_فونك_وبينكلوسيد` | `portion.func.openclosed` | دالة |
| `بورتيون_فونك_يمبتي` | `portion.func.empty` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس` | `portion.dict.IntervalDict` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_اس_قاموس` | `portion.dict.IntervalDict.as_dict` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_اسحب` | `portion.dict.IntervalDict.pop` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_اسحب_عنصراً` | `portion.dict.IntervalDict.popitem` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_امسح` | `portion.dict.IntervalDict.clear` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_انسخ` | `portion.dict.IntervalDict.copy` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_جد` | `portion.dict.IntervalDict.find` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_جلب` | `portion.dict.IntervalDict.get` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_حدّث` | `portion.dict.IntervalDict.update` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_دومين` | `portion.dict.IntervalDict.domain` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_ضبط_افتراضي` | `portion.dict.IntervalDict.setdefault` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_عناصر` | `portion.dict.IntervalDict.items` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_قيم` | `portion.dict.IntervalDict.values` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_كومبين` | `portion.dict.IntervalDict.combine` | دالة |
| `بورتيون_قاموس_ينتيرفال_قاموس_مفاتيح` | `portion.dict.IntervalDict.keys` | دالة |
| `بورتيون_كونست_باوند` | `portion.const.Bound` | دالة |
| `بورتيون_ينتيرفال_اتوميك` | `portion.interval.Atomic` | دالة |
| `بورتيون_ينتيرفال_مجرد_ديسكريت_ينتيرفال` | `portion.interval.AbstractDiscreteInterval` | دالة |
| `بورتيون_ينتيرفال_مجرد_ديسكريت_ينتيرفال_فروم_اتوميك` | `portion.interval.AbstractDiscreteInterval.from_atomic` | دالة |
| `بورتيون_ينتيرفال_ميرجيبل` | `portion.interval.mergeable` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال` | `portion.interval.Interval` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال_ابلي` | `portion.interval.Interval.apply` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال_اتحاد` | `portion.interval.Interval.union` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال_ادجاسينت` | `portion.interval.Interval.adjacent` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال_تقاطع` | `portion.interval.Interval.intersection` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال_ريبلاك` | `portion.interval.Interval.replace` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال_فرق` | `portion.interval.Interval.difference` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال_فروم_اتوميك` | `portion.interval.Interval.from_atomic` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال_كومبليمينت` | `portion.interval.Interval.complement` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال_وفيرلابس` | `portion.interval.Interval.overlaps` | دالة |
| `بورتيون_ينتيرفال_ينتيرفال_يحتوي` | `portion.interval.Interval.contains` | دالة |
| `بورتيون_يو_إلى_بيانات` | `portion.io.to_data` | دالة |
| `بورتيون_يو_إلى_نص` | `portion.io.to_string` | دالة |
| `بورتيون_يو_فروم_بيانات` | `portion.io.from_data` | دالة |
| `بورتيون_يو_فروم_نص` | `portion.io.from_string` | دالة |
