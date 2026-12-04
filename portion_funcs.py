"""مولّد تلقائياً — مكتبة portion لـ APL.

مكتبة portion للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية portion، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PORTION_FUNCS = {
    "بورتيون_ابي_إنشاء_ابي": "portion.api.create_api",
    "بورتيون_ابي_بارتيال": "portion.api.partial",
    "بورتيون_فونك_افتح": "portion.func.open",
    "بورتيون_فونك_سينجليتون": "portion.func.singleton",
    "بورتيون_فونك_كرر": "portion.func.iterate",
    "بورتيون_فونك_كلوسيد": "portion.func.closed",
    "بورتيون_فونك_كلوسيدوبين": "portion.func.closedopen",
    "بورتيون_فونك_وبينكلوسيد": "portion.func.openclosed",
    "بورتيون_فونك_يمبتي": "portion.func.empty",
    "بورتيون_قاموس_ينتيرفال_قاموس": "portion.dict.IntervalDict",
    "بورتيون_قاموس_ينتيرفال_قاموس_اس_قاموس": "portion.dict.IntervalDict.as_dict",
    "بورتيون_قاموس_ينتيرفال_قاموس_اسحب": "portion.dict.IntervalDict.pop",
    "بورتيون_قاموس_ينتيرفال_قاموس_اسحب_عنصراً": "portion.dict.IntervalDict.popitem",
    "بورتيون_قاموس_ينتيرفال_قاموس_امسح": "portion.dict.IntervalDict.clear",
    "بورتيون_قاموس_ينتيرفال_قاموس_انسخ": "portion.dict.IntervalDict.copy",
    "بورتيون_قاموس_ينتيرفال_قاموس_جد": "portion.dict.IntervalDict.find",
    "بورتيون_قاموس_ينتيرفال_قاموس_جلب": "portion.dict.IntervalDict.get",
    "بورتيون_قاموس_ينتيرفال_قاموس_حدّث": "portion.dict.IntervalDict.update",
    "بورتيون_قاموس_ينتيرفال_قاموس_دومين": "portion.dict.IntervalDict.domain",
    "بورتيون_قاموس_ينتيرفال_قاموس_ضبط_افتراضي": "portion.dict.IntervalDict.setdefault",
    "بورتيون_قاموس_ينتيرفال_قاموس_عناصر": "portion.dict.IntervalDict.items",
    "بورتيون_قاموس_ينتيرفال_قاموس_قيم": "portion.dict.IntervalDict.values",
    "بورتيون_قاموس_ينتيرفال_قاموس_كومبين": "portion.dict.IntervalDict.combine",
    "بورتيون_قاموس_ينتيرفال_قاموس_مفاتيح": "portion.dict.IntervalDict.keys",
    "بورتيون_كونست_باوند": "portion.const.Bound",
    "بورتيون_ينتيرفال_اتوميك": "portion.interval.Atomic",
    "بورتيون_ينتيرفال_مجرد_ديسكريت_ينتيرفال": "portion.interval.AbstractDiscreteInterval",
    "بورتيون_ينتيرفال_مجرد_ديسكريت_ينتيرفال_فروم_اتوميك": "portion.interval.AbstractDiscreteInterval.from_atomic",
    "بورتيون_ينتيرفال_ميرجيبل": "portion.interval.mergeable",
    "بورتيون_ينتيرفال_ينتيرفال": "portion.interval.Interval",
    "بورتيون_ينتيرفال_ينتيرفال_ابلي": "portion.interval.Interval.apply",
    "بورتيون_ينتيرفال_ينتيرفال_اتحاد": "portion.interval.Interval.union",
    "بورتيون_ينتيرفال_ينتيرفال_ادجاسينت": "portion.interval.Interval.adjacent",
    "بورتيون_ينتيرفال_ينتيرفال_تقاطع": "portion.interval.Interval.intersection",
    "بورتيون_ينتيرفال_ينتيرفال_ريبلاك": "portion.interval.Interval.replace",
    "بورتيون_ينتيرفال_ينتيرفال_فرق": "portion.interval.Interval.difference",
    "بورتيون_ينتيرفال_ينتيرفال_فروم_اتوميك": "portion.interval.Interval.from_atomic",
    "بورتيون_ينتيرفال_ينتيرفال_كومبليمينت": "portion.interval.Interval.complement",
    "بورتيون_ينتيرفال_ينتيرفال_وفيرلابس": "portion.interval.Interval.overlaps",
    "بورتيون_ينتيرفال_ينتيرفال_يحتوي": "portion.interval.Interval.contains",
    "بورتيون_يو_إلى_بيانات": "portion.io.to_data",
    "بورتيون_يو_إلى_نص": "portion.io.to_string",
    "بورتيون_يو_فروم_بيانات": "portion.io.from_data",
    "بورتيون_يو_فروم_نص": "portion.io.from_string",
}

PORTION_CONSTS = {
}

IMPORT_MODULES = ['portion', 'portion.api', 'portion.const', 'portion.dict', 'portion.func', 'portion.interval', 'portion.io']
IMPORT_CHECK = r"(?<![\w.])(?:portion)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PORTION_HELP = [
    "# portion - مكتبة portion للغة APL",
]

_PORTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _portion_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PORTION_CONSTS:
        return PORTION_CONSTS[word]
    if word in PORTION_FUNCS:
        return PORTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PORTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PORTION_TOKEN.sub(_portion_replace, text)
