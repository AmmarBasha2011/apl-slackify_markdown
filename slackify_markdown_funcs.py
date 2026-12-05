"""مولّد تلقائياً — مكتبة slackify_markdown لـ APL.

مكتبة slackify_markdown للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية slackify_markdown، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLACKIFY_MARKDOWN_FUNCS = {
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون": "slackify_markdown.slackify.SlackifyMarkdown",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_باراجراف_أغلق": "slackify_markdown.slackify.SlackifyMarkdown.paragraph_close",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_باراجراف_افتح": "slackify_markdown.slackify.SlackifyMarkdown.paragraph_open",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_بلوكوت_أغلق": "slackify_markdown.slackify.SlackifyMarkdown.blockquote_close",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_بلوكوت_افتح": "slackify_markdown.slackify.SlackifyMarkdown.blockquote_open",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_بوليت_قائمة_أغلق": "slackify_markdown.slackify.SlackifyMarkdown.bullet_list_close",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_بوليت_قائمة_افتح": "slackify_markdown.slackify.SlackifyMarkdown.bullet_list_open",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_ريندير": "slackify_markdown.slackify.SlackifyMarkdown.render",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_س_أغلق": "slackify_markdown.slackify.SlackifyMarkdown.s_close",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_س_افتح": "slackify_markdown.slackify.SlackifyMarkdown.s_open",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_سترونج_أغلق": "slackify_markdown.slackify.SlackifyMarkdown.strong_close",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_سترونج_افتح": "slackify_markdown.slackify.SlackifyMarkdown.strong_open",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_سلاكيفي": "slackify_markdown.slackify.SlackifyMarkdown.slackify",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_سوفتبريك": "slackify_markdown.slackify.SlackifyMarkdown.softbreak",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_فينك": "slackify_markdown.slackify.SlackifyMarkdown.fence",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_قائمة_عنصر_أغلق": "slackify_markdown.slackify.SlackifyMarkdown.list_item_close",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_قائمة_عنصر_افتح": "slackify_markdown.slackify.SlackifyMarkdown.list_item_open",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_كود_بلوك": "slackify_markdown.slackify.SlackifyMarkdown.code_block",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_كود_ينلين": "slackify_markdown.slackify.SlackifyMarkdown.code_inline",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_لينك_أغلق": "slackify_markdown.slackify.SlackifyMarkdown.link_close",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_لينك_افتح": "slackify_markdown.slackify.SlackifyMarkdown.link_open",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_نص": "slackify_markdown.slackify.SlackifyMarkdown.text",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_هاردبريك": "slackify_markdown.slackify.SlackifyMarkdown.hardbreak",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_هيدينج_أغلق": "slackify_markdown.slackify.SlackifyMarkdown.heading_close",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_هيدينج_افتح": "slackify_markdown.slackify.SlackifyMarkdown.heading_open",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_ورديريد_قائمة_أغلق": "slackify_markdown.slackify.SlackifyMarkdown.ordered_list_close",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_ورديريد_قائمة_افتح": "slackify_markdown.slackify.SlackifyMarkdown.ordered_list_open",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_يم_أغلق": "slackify_markdown.slackify.SlackifyMarkdown.em_close",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_يم_افتح": "slackify_markdown.slackify.SlackifyMarkdown.em_open",
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_يماج": "slackify_markdown.slackify.SlackifyMarkdown.image",
    "سلاكيفي_ماركدون_سيرفيك_سلاكيفي_ماركدون": "slackify_markdown.service.slackify_markdown",
    "سلاكيفي_ماركدون_وتيلس_يسكاب_سبيسيالس": "slackify_markdown.utils.escape_specials",
}

SLACKIFY_MARKDOWN_CONSTS = {
    "سلاكيفي_ماركدون_سلاكيفي_سلاكيفي_ماركدون_NEW_LINE": "slackify_markdown.slackify.SlackifyMarkdown.NEW_LINE",
}

IMPORT_MODULES = ['slackify_markdown', 'slackify_markdown.service', 'slackify_markdown.slackify', 'slackify_markdown.utils']
IMPORT_CHECK = r"(?<![\w.])(?:slackify_markdown)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLACKIFY_MARKDOWN_HELP = [
    "# slackify_markdown - مكتبة slackify_markdown للغة APL",
]

_SLACKIFY_MARKDOWN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _slackify_markdown_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLACKIFY_MARKDOWN_CONSTS:
        return SLACKIFY_MARKDOWN_CONSTS[word]
    if word in SLACKIFY_MARKDOWN_FUNCS:
        return SLACKIFY_MARKDOWN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLACKIFY_MARKDOWN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLACKIFY_MARKDOWN_TOKEN.sub(_slackify_markdown_replace, text)
