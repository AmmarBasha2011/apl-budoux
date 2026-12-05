"""مولّد تلقائياً — مكتبة budoux لـ APL.

مكتبة budoux للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية budoux، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUDOUX_FUNCS = {
    "بوداوكس_بارسير_بارسير": "budoux.parser.Parser",
    "بوداوكس_بارسير_بارسير_بارس": "budoux.parser.Parser.parse",
    "بوداوكس_بارسير_بارسير_بارس_باونداريس": "budoux.parser.Parser.parse_boundaries",
    "بوداوكس_بارسير_بارسير_ترانسلات_هتمل_نص": "budoux.parser.Parser.translate_html_string",
    "بوداوكس_بارسير_حمّل_افتراضي_تراديتيونال_تشينيس_بارسير": "budoux.parser.load_default_traditional_chinese_parser",
    "بوداوكس_بارسير_حمّل_افتراضي_ثي_بارسير": "budoux.parser.load_default_thai_parser",
    "بوداوكس_بارسير_حمّل_افتراضي_جابانيس_بارسير": "budoux.parser.load_default_japanese_parser",
    "بوداوكس_بارسير_حمّل_افتراضي_سيمبليفيد_تشينيس_بارسير": "budoux.parser.load_default_simplified_chinese_parser",
    "بوداوكس_مين_بارس_ارجس": "budoux.main.parse_args",
    "بوداوكس_مين_بوداوكس_هيلب_فورماتير": "budoux.main.BudouxHelpFormatter",
    "بوداوكس_مين_تشيك_لانج": "budoux.main.check_lang",
    "بوداوكس_مين_تشيك_ملف": "budoux.main.check_file",
    "بوداوكس_مين_مين": "budoux.main.main",
    "بوداوكس_هتمل_بروسيسور_باونداري_بارسير": "budoux.html_processor.BoundaryParser",
    "بوداوكس_هتمل_بروسيسور_باونداري_بارسير_بارس_باونداريس": "budoux.html_processor.BoundaryParser.parse_boundaries",
    "بوداوكس_هتمل_بروسيسور_ترانسلات": "budoux.html_processor.translate",
    "بوداوكس_يفالوات_موديل_مين": "budoux.evaluate_model.main",
    "بوداوكس_يفالوات_موديل_يفالوات": "budoux.evaluate_model.evaluate",
    "بوداوكس_يفالوات_موديل_يفالواتيون_ميتريكس": "budoux.evaluate_model.EvaluationMetrics",
}

BUDOUX_CONSTS = {
    "بوداوكس_بارسير_MODEL_DIR": "budoux.parser.MODEL_DIR",
    "بوداوكس_هتمل_بروسيسور_بارينت_CSS_STYLE": "budoux.html_processor.PARENT_CSS_STYLE",
    "بوداوكس_وتيلس_SEP": "budoux.utils.SEP",
}

IMPORT_MODULES = ['budoux', 'budoux.evaluate_model', 'budoux.html_processor', 'budoux.main', 'budoux.parser', 'budoux.utils']
IMPORT_CHECK = r"(?<![\w.])(?:budoux)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUDOUX_HELP = [
    "# budoux - مكتبة budoux للغة APL",
]

_BUDOUX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _budoux_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUDOUX_CONSTS:
        return BUDOUX_CONSTS[word]
    if word in BUDOUX_FUNCS:
        return BUDOUX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUDOUX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUDOUX_TOKEN.sub(_budoux_replace, text)
