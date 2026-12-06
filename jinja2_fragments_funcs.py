"""مولّد تلقائياً — مكتبة jinja2_fragments لـ APL.

مكتبة jinja2_fragments للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jinja2_fragments، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JINJA2_FRAGMENTS_FUNCS = {
    "جينجا_2_فراجمينتس_بلوك_نوت_فاوند_خطأ": "jinja2_fragments.BlockNotFoundError",
    "جينجا_2_فراجمينتس_ريندير_بلوك": "jinja2_fragments.render_block",
    "جينجا_2_فراجمينتس_ريندير_بلوك_اسينك": "jinja2_fragments.render_block_async",
    "جينجا_2_فراجمينتس_ريندير_بلوكس": "jinja2_fragments.render_blocks",
    "جينجا_2_فراجمينتس_ريندير_بلوكس_اسينك": "jinja2_fragments.render_blocks_async",
    "جينجا_2_فراجمينتس_ستارليت_جينجا_2_بلوكس": "jinja2_fragments.starlette.Jinja2Blocks",
    "جينجا_2_فراجمينتس_ستارليت_جينجا_2_بلوكس_تيمبلات_ريسبونس": "jinja2_fragments.starlette.Jinja2Blocks.TemplateResponse",
    "جينجا_2_فراجمينتس_ستارليت_ينفاليد_كونتيكست_خطأ": "jinja2_fragments.starlette.InvalidContextError",
    "جينجا_2_فراجمينتس_سيتوب_جلوبالس": "jinja2_fragments.setup_globals",
    "جينجا_2_فراجمينتس_فلاسك_ريندير_بلوك": "jinja2_fragments.flask.render_block",
    "جينجا_2_فراجمينتس_فلاسك_ريندير_بلوكس": "jinja2_fragments.flask.render_blocks",
    "جينجا_2_فراجمينتس_كوارت_ريندير_بلوك": "jinja2_fragments.quart.render_block",
    "جينجا_2_فراجمينتس_كوارت_ريندير_بلوكس": "jinja2_fragments.quart.render_blocks",
}

JINJA2_FRAGMENTS_CONSTS = {
    "جينجا_2_فراجمينتس_كوارت_كوستوم_سيجنال": "jinja2_fragments.quart.CUSTOM_SIGNAL",
}

IMPORT_MODULES = ['jinja2_fragments', 'jinja2_fragments.flask', 'jinja2_fragments.quart', 'jinja2_fragments.starlette']
IMPORT_CHECK = r"(?<![\w.])(?:jinja2_fragments)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JINJA2_FRAGMENTS_HELP = [
    "# jinja2_fragments - مكتبة jinja2_fragments للغة APL",
]

_JINJA2_FRAGMENTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jinja2_fragments_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JINJA2_FRAGMENTS_CONSTS:
        return JINJA2_FRAGMENTS_CONSTS[word]
    if word in JINJA2_FRAGMENTS_FUNCS:
        return JINJA2_FRAGMENTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JINJA2_FRAGMENTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JINJA2_FRAGMENTS_TOKEN.sub(_jinja2_fragments_replace, text)
