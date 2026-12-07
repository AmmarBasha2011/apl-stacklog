"""مولّد تلقائياً — مكتبة stacklog لـ APL.

مكتبة stacklog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stacklog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STACKLOG_FUNCS = {
    "ستاكلوج_استدعاء_ويث_ارجس": "stacklog.call_with_args",
    "ستاكلوج_بداية": "stacklog.begin",
    "ستاكلوج_جيتنارجس": "stacklog.getnargs",
    "ستاكلوج_ستاكتيم": "stacklog.stacktime",
    "ستاكلوج_ستاكلوج": "stacklog.stacklog",
    "ستاكلوج_ستاكلوج_سجل": "stacklog.stacklog.log",
    "ستاكلوج_ستاكلوج_عند_بداية": "stacklog.stacklog.on_begin",
    "ستاكلوج_ستاكلوج_عند_سوكسيس": "stacklog.stacklog.on_success",
    "ستاكلوج_ستاكلوج_عند_شرط": "stacklog.stacklog.on_condition",
    "ستاكلوج_ستاكلوج_عند_فيلور": "stacklog.stacklog.on_failure",
    "ستاكلوج_ستاكلوج_عند_يكسيت": "stacklog.stacklog.on_exit",
    "ستاكلوج_ستاكلوج_عند_ينتير": "stacklog.stacklog.on_enter",
    "ستاكلوج_سجل_شرط": "stacklog.log_condition",
    "ستاكلوج_سوكسيد": "stacklog.succeed",
    "ستاكلوج_طابق_شرط": "stacklog.match_condition",
    "ستاكلوج_فيل": "stacklog.fail",
    "ستاكلوج_يفينت": "stacklog.Event",
}

STACKLOG_CONSTS = {
    "ستاكلوج_سوكسيس": "stacklog.SUCCESS",
    "ستاكلوج_فيلور": "stacklog.FAILURE",
    "ستاكلوج_يفينت_BEGIN": "stacklog.Event.BEGIN",
    "ستاكلوج_يفينت_ENTER": "stacklog.Event.ENTER",
    "ستاكلوج_يفينت_EXIT": "stacklog.Event.EXIT",
    "ستاكلوج_يفينت_سوكسيس": "stacklog.Event.SUCCESS",
    "ستاكلوج_يفينت_فيلور": "stacklog.Event.FAILURE",
}

IMPORT_MODULES = ['stacklog']
IMPORT_CHECK = r"(?<![\w.])(?:stacklog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STACKLOG_HELP = [
    "# stacklog - مكتبة stacklog للغة APL",
]

_STACKLOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stacklog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STACKLOG_CONSTS:
        return STACKLOG_CONSTS[word]
    if word in STACKLOG_FUNCS:
        return STACKLOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STACKLOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STACKLOG_TOKEN.sub(_stacklog_replace, text)
