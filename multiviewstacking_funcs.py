"""مولّد تلقائياً — مكتبة multiviewstacking لـ APL.

مكتبة multiviewstacking للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multiviewstacking، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTIVIEWSTACKING_FUNCS = {
    "مولتيفيوستاكينج_بيانات_وتيلس_حمّل_يكسامبل_بيانات": "multiviewstacking.data_utils.load_example_data",
    "مولتيفيوستاكينج_مولتي_عرض_ستاكينج_مولتي_عرض_ستاكينج": "multiviewstacking.multi_view_stacking.MultiViewStacking",
    "مولتيفيوستاكينج_مولتي_عرض_ستاكينج_مولتي_عرض_ستاكينج_بريديكت": "multiviewstacking.multi_view_stacking.MultiViewStacking.predict",
    "مولتيفيوستاكينج_مولتي_عرض_ستاكينج_مولتي_عرض_ستاكينج_بريديكت_بروبا": "multiviewstacking.multi_view_stacking.MultiViewStacking.predict_proba",
    "مولتيفيوستاكينج_مولتي_عرض_ستاكينج_مولتي_عرض_ستاكينج_ضبط_سكور_ريكويست": "multiviewstacking.multi_view_stacking.MultiViewStacking.set_score_request",
    "مولتيفيوستاكينج_مولتي_عرض_ستاكينج_مولتي_عرض_ستاكينج_فيت": "multiviewstacking.multi_view_stacking.MultiViewStacking.fit",
}

MULTIVIEWSTACKING_CONSTS = {
}

IMPORT_MODULES = ['multiviewstacking', 'multiviewstacking.data_utils', 'multiviewstacking.multi_view_stacking']
IMPORT_CHECK = r"(?<![\w.])(?:multiviewstacking)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTIVIEWSTACKING_HELP = [
    "# multiviewstacking - مكتبة multiviewstacking للغة APL",
]

_MULTIVIEWSTACKING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multiviewstacking_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTIVIEWSTACKING_CONSTS:
        return MULTIVIEWSTACKING_CONSTS[word]
    if word in MULTIVIEWSTACKING_FUNCS:
        return MULTIVIEWSTACKING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTIVIEWSTACKING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTIVIEWSTACKING_TOKEN.sub(_multiviewstacking_replace, text)
