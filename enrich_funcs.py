"""مولّد تلقائياً — مكتبة enrich لـ APL.

مكتبة enrich للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية enrich، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENRICH_FUNCS = {
    "ينريتش_تسجيل_ريتش_هاندلير": "enrich.logging.RichHandler",
    "ينريتش_تسجيل_فلويد_سجل_ريندير": "enrich.logging.FluidLogRender",
    "ينريتش_كونسول_إلى_منطقي": "enrich.console.to_bool",
    "ينريتش_كونسول_شاولد_دو_ماركوب": "enrich.console.should_do_markup",
    "ينريتش_كونسول_كونسول": "enrich.console.Console",
    "ينريتش_كونسول_كونسول_برينت": "enrich.console.Console.print",
}

ENRICH_CONSTS = {
    "ينريتش_تسجيل_TYPE_تشيكينج": "enrich.logging.TYPE_CHECKING",
}

IMPORT_MODULES = ['enrich', 'enrich.console', 'enrich.logging']
IMPORT_CHECK = r"(?<![\w.])(?:enrich)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENRICH_HELP = [
    "# enrich - مكتبة enrich للغة APL",
]

_ENRICH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _enrich_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENRICH_CONSTS:
        return ENRICH_CONSTS[word]
    if word in ENRICH_FUNCS:
        return ENRICH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENRICH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENRICH_TOKEN.sub(_enrich_replace, text)
