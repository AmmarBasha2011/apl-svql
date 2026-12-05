"""مولّد تلقائياً — مكتبة svql لـ APL.

مكتبة svql للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية svql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SVQL_FUNCS = {
    "سفقل_است_فيسيتورس_بارام_فيسيتور_بارام_فيسيتور": "svql.ast_visitors.param_visitor.ParamVisitor",
    "سفقل_است_فيسيتورس_بارام_فيسيتور_بارام_فيسيتور_فيسيت": "svql.ast_visitors.param_visitor.ParamVisitor.visit",
    "سفقل_است_فيسيتورس_بورت_فيسيتور_بورت_فيسيتور": "svql.ast_visitors.port_visitor.PortVisitor",
    "سفقل_است_فيسيتورس_بورت_فيسيتور_بورت_فيسيتور_فيسيت": "svql.ast_visitors.port_visitor.PortVisitor.visit",
    "سفقل_تابليس_بارام_بارام_رو": "svql.tables.param.ParamRow",
    "سفقل_تابليس_بارام_بارام_رو_سيريس": "svql.tables.param.ParamRow.series",
    "سفقل_تابليس_بورت_بورت_رو": "svql.tables.port.PortRow",
    "سفقل_تابليس_بورت_بورت_رو_سيريس": "svql.tables.port.PortRow.series",
    "سفقل_تابليس_بورت_بورت_رو_كونيكت": "svql.tables.port.PortRow.connect",
    "سفقل_كور_مودول_مودول": "svql.core.module.Module",
    "سفقل_كور_مودول_مودول_برينت": "svql.core.module.Module.print",
    "سفقل_كور_مودول_مودول_بويلد": "svql.core.module.Module.build",
    "سفقل_كور_مودول_مودول_ضبط_توب_مودول": "svql.core.module.Module.set_top_module",
    "سفقل_كور_مودول_مودول_كويري": "svql.core.module.Module.query",
    "سفقل_وتيلس_اتر_وتيلس_برينت_اترس": "svql.utils.attr_utils.print_attrs",
    "سفقل_وتيلس_كلين_بورت_نص": "svql.utils.clean_port_string",
}

SVQL_CONSTS = {
}

IMPORT_MODULES = ['svql', 'svql.ast_visitors.param_visitor', 'svql.ast_visitors.port_visitor', 'svql.core.module', 'svql.tables.param', 'svql.tables.port', 'svql.utils', 'svql.utils.attr_utils']
IMPORT_CHECK = r"(?<![\w.])(?:svql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SVQL_HELP = [
    "# svql - مكتبة svql للغة APL",
]

_SVQL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _svql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SVQL_CONSTS:
        return SVQL_CONSTS[word]
    if word in SVQL_FUNCS:
        return SVQL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SVQL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SVQL_TOKEN.sub(_svql_replace, text)
