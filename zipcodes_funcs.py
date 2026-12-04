"""مولّد تلقائياً — مكتبة zipcodes لـ APL.

مكتبة zipcodes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zipcodes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZIPCODES_FUNCS = {
    "زيبكوديس_سيميلار_إلى": "zipcodes.similar_to",
    "زيبكوديس_صفّي_حسب_اضمم_كود_نوع": "zipcodes.filter_by_zip_code_type",
    "زيبكوديس_صفّي_حسب_تيميزون": "zipcodes.filter_by_timezone",
    "زيبكوديس_صفّي_حسب_حالة": "zipcodes.filter_by_state",
    "زيبكوديس_صفّي_حسب_سيتي": "zipcodes.filter_by_city",
    "زيبكوديس_صفّي_حسب_كاونتي": "zipcodes.filter_by_county",
    "زيبكوديس_صفّي_حسب_كورديناتيس": "zipcodes.filter_by_coordinates",
    "زيبكوديس_قائمة_كل": "zipcodes.list_all",
    "زيبكوديس_ماتشينج": "zipcodes.matching",
    "زيبكوديس_هل_ريل": "zipcodes.is_real",
    "زيبكوديس_هل_فاليد": "zipcodes.is_valid",
    "زيبكوديس_يحتوي": "zipcodes.contains",
}

ZIPCODES_CONSTS = {
}

IMPORT_MODULES = ['zipcodes']
IMPORT_CHECK = r"(?<![\w.])(?:zipcodes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZIPCODES_HELP = [
    "# zipcodes - مكتبة zipcodes للغة APL",
]

_ZIPCODES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zipcodes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZIPCODES_CONSTS:
        return ZIPCODES_CONSTS[word]
    if word in ZIPCODES_FUNCS:
        return ZIPCODES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZIPCODES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZIPCODES_TOKEN.sub(_zipcodes_replace, text)
