"""مولّد تلقائياً — مكتبة prefix_safe_json_langchain لـ APL.

مكتبة psj_langchain للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية psj_langchain، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREFIX_SAFE_JSON_LANGCHAIN_FUNCS = {
    "بسج_لانجتشين_جوارد_جوارد_كوت_وف_تول_كالس": "psj_langchain.guard.guard_cut_off_tool_calls",
    "بسج_لانجتشين_جوارد_ماك_بوست_موديل_هوك": "psj_langchain.guard.make_post_model_hook",
    "بسج_لانجتشين_جوارد_ينسبيكت_كومبليتيون": "psj_langchain.guard.inspect_completion",
    "بسج_لانجتشين_ميدليوار_كوتوف_جوارد_ميدليوار": "psj_langchain.middleware.CutoffGuardMiddleware",
    "بسج_لانجتشين_ميدليوار_كوتوف_جوارد_ميدليوار_افتير_موديل": "psj_langchain.middleware.CutoffGuardMiddleware.aafter_model",
    "بسج_لانجتشين_ميدليوار_كوتوف_جوارد_ميدليوار_بعد_موديل": "psj_langchain.middleware.CutoffGuardMiddleware.after_model",
}

PREFIX_SAFE_JSON_LANGCHAIN_CONSTS = {
}

IMPORT_MODULES = ['psj_langchain', 'psj_langchain.guard', 'psj_langchain.middleware']
IMPORT_CHECK = r"(?<![\w.])(?:psj_langchain)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREFIX_SAFE_JSON_LANGCHAIN_HELP = [
    "# prefix_safe_json_langchain - مكتبة psj_langchain للغة APL",
]

_PREFIX_SAFE_JSON_LANGCHAIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prefix_safe_json_langchain_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREFIX_SAFE_JSON_LANGCHAIN_CONSTS:
        return PREFIX_SAFE_JSON_LANGCHAIN_CONSTS[word]
    if word in PREFIX_SAFE_JSON_LANGCHAIN_FUNCS:
        return PREFIX_SAFE_JSON_LANGCHAIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREFIX_SAFE_JSON_LANGCHAIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREFIX_SAFE_JSON_LANGCHAIN_TOKEN.sub(_prefix_safe_json_langchain_replace, text)
