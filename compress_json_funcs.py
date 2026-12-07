"""مولّد تلقائياً — مكتبة compress_json لـ APL.

مكتبة compress_json للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية compress_json، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMPRESS_JSON_FUNCS = {
    "كومبريس_جسون_كومبريس_جسون_جلب_سوبورتيد_يكستينسيونس": "compress_json.compress_json.get_supported_extensions",
    "كومبريس_جسون_كومبريس_جسون_جلب_كومبريسيون_اقرأ_نمط": "compress_json.compress_json.get_compression_read_mode",
    "كومبريس_جسون_كومبريس_جسون_جلب_كومبريسيون_اكتب_نمط": "compress_json.compress_json.get_compression_write_mode",
    "كومبريس_جسون_كومبريس_جسون_حمّل": "compress_json.compress_json.load",
    "كومبريس_جسون_كومبريس_جسون_فرّغ": "compress_json.compress_json.dump",
    "كومبريس_جسون_كومبريس_جسون_لوكال_حمّل": "compress_json.compress_json.local_load",
    "كومبريس_جسون_كومبريس_جسون_لوكال_فرّغ": "compress_json.compress_json.local_dump",
    "كومبريس_جسون_كومبريس_جسون_لوكال_مسار": "compress_json.compress_json.local_path",
    "كومبريس_جسون_كومبريس_جسون_ينفير_كومبريسيون_فروم_فيلينام": "compress_json.compress_json.infer_compression_from_filename",
}

COMPRESS_JSON_CONSTS = {
}

IMPORT_MODULES = ['compress_json', 'compress_json.compress_json']
IMPORT_CHECK = r"(?<![\w.])(?:compress_json)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMPRESS_JSON_HELP = [
    "# compress_json - مكتبة compress_json للغة APL",
]

_COMPRESS_JSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _compress_json_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMPRESS_JSON_CONSTS:
        return COMPRESS_JSON_CONSTS[word]
    if word in COMPRESS_JSON_FUNCS:
        return COMPRESS_JSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMPRESS_JSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMPRESS_JSON_TOKEN.sub(_compress_json_replace, text)
