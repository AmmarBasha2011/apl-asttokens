"""مولّد تلقائياً — مكتبة asttokens لـ APL.

مكتبة asttokens للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asttokens، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASTTOKENS_FUNCS = {
    "استوكينس_استوكينس_AST_توكينس": "asttokens.asttokens.ASTTokens",
    "استوكينس_استوكينس_AST_توكينس_التالي_توكين": "asttokens.asttokens.ASTTokens.next_token",
    "استوكينس_استوكينس_AST_توكينس_بريف_توكين": "asttokens.asttokens.ASTTokens.prev_token",
    "استوكينس_استوكينس_AST_توكينس_توكين_مدى": "asttokens.asttokens.ASTTokens.token_range",
    "استوكينس_استوكينس_AST_توكينس_جد_توكين": "asttokens.asttokens.ASTTokens.find_token",
    "استوكينس_استوكينس_AST_توكينس_جلب_توكين": "asttokens.asttokens.ASTTokens.get_token",
    "استوكينس_استوكينس_AST_توكينس_جلب_توكين_فروم_وتف_8": "asttokens.asttokens.ASTTokens.get_token_from_utf8",
    "استوكينس_استوكينس_AST_توكينس_جلب_توكين_فروم_وفسيت": "asttokens.asttokens.ASTTokens.get_token_from_offset",
    "استوكينس_استوكينس_AST_توكينس_جلب_توكينس": "asttokens.asttokens.ASTTokens.get_tokens",
    "استوكينس_استوكينس_AST_توكينس_جلب_نص_بوسيتيونس": "asttokens.asttokens.ASTTokens.get_text_positions",
    "استوكينس_استوكينس_AST_توكينس_مارك_توكينس": "asttokens.asttokens.ASTTokens.mark_tokens",
    "استوكينس_استوكينس_AST_نص": "asttokens.asttokens.ASTText",
    "استوكينس_استوكينس_AST_نص_أساس": "asttokens.asttokens.ASTTextBase",
    "استوكينس_استوكينس_AST_نص_أساس_جلب_نص": "asttokens.asttokens.ASTTextBase.get_text",
    "استوكينس_استوكينس_AST_نص_أساس_جلب_نص_بوسيتيونس": "asttokens.asttokens.ASTTextBase.get_text_positions",
    "استوكينس_استوكينس_AST_نص_أساس_جلب_نص_مدى": "asttokens.asttokens.ASTTextBase.get_text_range",
    "استوكينس_استوكينس_AST_نص_جلب_نص_بوسيتيونس": "asttokens.asttokens.ASTText.get_text_positions",
    "استوكينس_استوكينس_سوبورتس_توكينليس": "asttokens.asttokens.supports_tokenless",
    "استوكينس_سطر_أرقام_سطر_أرقام": "asttokens.line_numbers.LineNumbers",
    "استوكينس_سطر_أرقام_سطر_أرقام_سطر_إلى_وفسيت": "asttokens.line_numbers.LineNumbers.line_to_offset",
    "استوكينس_سطر_أرقام_سطر_أرقام_فروم_وتف_8_كول": "asttokens.line_numbers.LineNumbers.from_utf8_col",
    "استوكينس_سطر_أرقام_سطر_أرقام_وفسيت_إلى_سطر": "asttokens.line_numbers.LineNumbers.offset_to_line",
    "استوكينس_مارك_توكينس_مارك_توكينس": "asttokens.mark_tokens.MarkTokens",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_اتريبوت": "asttokens.mark_tokens.MarkTokens.visit_attribute",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_استدعاء": "asttokens.mark_tokens.MarkTokens.visit_call",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_اسيجناتر": "asttokens.mark_tokens.MarkTokens.visit_assignattr",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_اسيجنام": "asttokens.mark_tokens.MarkTokens.visit_assignname",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_اسينكفور": "asttokens.mark_tokens.MarkTokens.visit_asyncfor",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_اسينكفونكتيونديف": "asttokens.mark_tokens.MarkTokens.visit_asyncfunctiondef",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_اسينكويث": "asttokens.mark_tokens.MarkTokens.visit_asyncwith",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_افتراضي": "asttokens.mark_tokens.MarkTokens.visit_default",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_بايتات": "asttokens.mark_tokens.MarkTokens.visit_bytes",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_تري": "asttokens.mark_tokens.MarkTokens.visit_tree",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_جوينيدستر": "asttokens.mark_tokens.MarkTokens.visit_joinedstr",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_ديلاتر": "asttokens.mark_tokens.MarkTokens.visit_delattr",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_ستاريد": "asttokens.mark_tokens.MarkTokens.visit_starred",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_سوبسكريبت": "asttokens.mark_tokens.MarkTokens.visit_subscript",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_شريحة": "asttokens.mark_tokens.MarkTokens.visit_slice",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_صف": "asttokens.mark_tokens.MarkTokens.visit_tuple",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_فونكتيونديف": "asttokens.mark_tokens.MarkTokens.visit_functiondef",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_كلاسديف": "asttokens.mark_tokens.MarkTokens.visit_classdef",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_كومبريهينسيون": "asttokens.mark_tokens.MarkTokens.visit_comprehension",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_كونست": "asttokens.mark_tokens.MarkTokens.visit_const",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_كونستانت": "asttokens.mark_tokens.MarkTokens.visit_constant",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_كيورد": "asttokens.mark_tokens.MarkTokens.visit_keyword",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_ماتشكلاس": "asttokens.mark_tokens.MarkTokens.visit_matchclass",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_نص": "asttokens.mark_tokens.MarkTokens.visit_str",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_نوم": "asttokens.mark_tokens.MarkTokens.visit_num",
    "استوكينس_مارك_توكينس_مارك_توكينس_فيسيت_يف": "asttokens.mark_tokens.MarkTokens.visit_if",
    "استوكينس_مارك_توكينس_مارك_توكينس_هاندل_اتر": "asttokens.mark_tokens.MarkTokens.handle_attr",
    "استوكينس_مارك_توكينس_مارك_توكينس_هاندل_اسينك": "asttokens.mark_tokens.MarkTokens.handle_async",
    "استوكينس_مارك_توكينس_مارك_توكينس_هاندل_بار_صف": "asttokens.mark_tokens.MarkTokens.handle_bare_tuple",
    "استوكينس_مارك_توكينس_مارك_توكينس_هاندل_ديف": "asttokens.mark_tokens.MarkTokens.handle_def",
    "استوكينس_مارك_توكينس_مارك_توكينس_هاندل_صف_نونيمبتي": "asttokens.mark_tokens.MarkTokens.handle_tuple_nonempty",
    "استوكينس_مارك_توكينس_مارك_توكينس_هاندل_فولوينج_براكيتس": "asttokens.mark_tokens.MarkTokens.handle_following_brackets",
    "استوكينس_مارك_توكينس_مارك_توكينس_هاندل_كومب": "asttokens.mark_tokens.MarkTokens.handle_comp",
    "استوكينس_مارك_توكينس_مارك_توكينس_هاندل_نص": "asttokens.mark_tokens.MarkTokens.handle_str",
    "استوكينس_مارك_توكينس_مارك_توكينس_هاندل_نوم": "asttokens.mark_tokens.MarkTokens.handle_num",
    "استوكينس_وتيل_آخر_ستمت": "asttokens.util.last_stmt",
    "استوكينس_وتيل_انوتات_فسترينج_نوديس": "asttokens.util.annotate_fstring_nodes",
    "استوكينس_وتيل_باتشيد_جينيرات_توكينس": "asttokens.util.patched_generate_tokens",
    "استوكينس_وتيل_تكرار_تشيلدرين_است": "asttokens.util.iter_children_ast",
    "استوكينس_وتيل_تكرار_تشيلدرين_استرويد": "asttokens.util.iter_children_astroid",
    "استوكينس_وتيل_تكرار_تشيلدرين_فونك": "asttokens.util.iter_children_func",
    "استوكينس_وتيل_توكين": "asttokens.util.Token",
    "استوكينس_وتيل_توكين_ريبر": "asttokens.util.token_repr",
    "استوكينس_وتيل_جينيرات_توكينس": "asttokens.util.generate_tokens",
    "استوكينس_وتيل_ريبلاك": "asttokens.util.replace",
    "استوكينس_وتيل_طابق_توكين": "asttokens.util.match_token",
    "استوكينس_وتيل_فيسيت_تري": "asttokens.util.visit_tree",
    "استوكينس_وتيل_كومبين_توكينس": "asttokens.util.combine_tokens",
    "استوكينس_وتيل_نود_ميثودس": "asttokens.util.NodeMethods",
    "استوكينس_وتيل_نود_ميثودس_جلب": "asttokens.util.NodeMethods.get",
    "استوكينس_وتيل_هل_جوينيد_نص": "asttokens.util.is_joined_str",
    "استوكينس_وتيل_هل_ستاريد": "asttokens.util.is_starred",
    "استوكينس_وتيل_هل_ستمت": "asttokens.util.is_stmt",
    "استوكينس_وتيل_هل_شريحة": "asttokens.util.is_slice",
    "استوكينس_وتيل_هل_كونستانت": "asttokens.util.is_constant",
    "استوكينس_وتيل_هل_مودول": "asttokens.util.is_module",
    "استوكينس_وتيل_هل_نون_كودينج_توكين": "asttokens.util.is_non_coding_token",
    "استوكينس_وتيل_هل_يكسبر": "asttokens.util.is_expr",
    "استوكينس_وتيل_هل_يكسبر_ستمت": "asttokens.util.is_expr_stmt",
    "استوكينس_وتيل_هل_يليبسيس": "asttokens.util.is_ellipsis",
    "استوكينس_وتيل_هل_يمبتي_استرويد_شريحة": "asttokens.util.is_empty_astroid_slice",
    "استوكينس_وتيل_والك": "asttokens.util.walk",
    "استوكينس_وتيل_يكسبيكت_توكين": "asttokens.util.expect_token",
    "استوكينس_وتيل_ينهانسيد_AST": "asttokens.util.EnhancedAST",
}

ASTTOKENS_CONSTS = {
    "استوكينس_مارك_توكينس_TYPE_تشيكينج": "asttokens.mark_tokens.TYPE_CHECKING",
    "استوكينس_وتيل_TYPE_تشيكينج": "asttokens.util.TYPE_CHECKING",
}

IMPORT_MODULES = ['asttokens', 'asttokens.asttokens', 'asttokens.line_numbers', 'asttokens.mark_tokens', 'asttokens.util']
IMPORT_CHECK = r"(?<![\w.])(?:asttokens)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASTTOKENS_HELP = [
    "# asttokens - مكتبة asttokens للغة APL",
]

_ASTTOKENS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asttokens_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASTTOKENS_CONSTS:
        return ASTTOKENS_CONSTS[word]
    if word in ASTTOKENS_FUNCS:
        return ASTTOKENS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASTTOKENS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASTTOKENS_TOKEN.sub(_asttokens_replace, text)
