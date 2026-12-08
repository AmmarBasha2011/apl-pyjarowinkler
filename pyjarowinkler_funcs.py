"""مولّد تلقائياً — مكتبة pyjarowinkler لـ APL.

مكتبة pyjarowinkler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyjarowinkler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYJAROWINKLER_FUNCS = {
    "بيجاروينكلير_جارو_ديستانك_خطأ": "pyjarowinkler.JaroDistanceError",
    "بيجاروينكلير_ديستانك_جلب_جارو_ديستانك": "pyjarowinkler.distance.get_jaro_distance",
    "بيجاروينكلير_ديستانك_جلب_جارو_سيميلاريتي": "pyjarowinkler.distance.get_jaro_similarity",
    "بيجاروينكلير_ديستانك_جلب_جارو_وينكلير_ديستانك": "pyjarowinkler.distance.get_jaro_winkler_distance",
    "بيجاروينكلير_ديستانك_جلب_جارو_وينكلير_سيميلاريتي": "pyjarowinkler.distance.get_jaro_winkler_similarity",
    "بيجاروينكلير_كومباراتيف_كومباراتيف": "pyjarowinkler.comparative.Comparative",
}

PYJAROWINKLER_CONSTS = {
}

IMPORT_MODULES = ['pyjarowinkler', 'pyjarowinkler.comparative', 'pyjarowinkler.distance']
IMPORT_CHECK = r"(?<![\w.])(?:pyjarowinkler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYJAROWINKLER_HELP = [
    "# pyjarowinkler - مكتبة pyjarowinkler للغة APL",
]

_PYJAROWINKLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyjarowinkler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYJAROWINKLER_CONSTS:
        return PYJAROWINKLER_CONSTS[word]
    if word in PYJAROWINKLER_FUNCS:
        return PYJAROWINKLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYJAROWINKLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYJAROWINKLER_TOKEN.sub(_pyjarowinkler_replace, text)
