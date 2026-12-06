"""مولّد تلقائياً — مكتبة resize_right لـ APL.

مكتبة resize_right للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية resize_right، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RESIZE_RIGHT_FUNCS = {
    "ريسيز_يمين_ريسيز_يمين_ابلي_انتيالياسينج_يف_نيديد": "resize_right.resize_right.apply_antialiasing_if_needed",
    "ريسيز_يمين_ريسيز_يمين_ابلي_كونفس": "resize_right.resize_right.apply_convs",
    "ريسيز_يمين_ريسيز_يمين_ابلي_ويغتس": "resize_right.resize_right.apply_weights",
    "ريسيز_يمين_ريسيز_يمين_جلب_بروجيكتيد_جريد": "resize_right.resize_right.get_projected_grid",
    "ريسيز_يمين_ريسيز_يمين_جلب_فيلد_من_عرض": "resize_right.resize_right.get_field_of_view",
    "ريسيز_يمين_ريسيز_يمين_جلب_ويغتس": "resize_right.resize_right.get_weights",
    "ريسيز_يمين_ريسيز_يمين_ريسيز": "resize_right.resize_right.resize",
    "ريسيز_يمين_ريسيز_يمين_ضبط_سكال_اند_اوت_سز": "resize_right.resize_right.set_scale_and_out_sz",
    "ريسيز_يمين_ريسيز_يمين_فو_ارانج": "resize_right.resize_right.fw_arange",
    "ريسيز_يمين_ريسيز_يمين_فو_حشو": "resize_right.resize_right.fw_pad",
    "ريسيز_يمين_ريسيز_يمين_فو_سواباكسيس": "resize_right.resize_right.fw_swapaxes",
    "ريسيز_يمين_ريسيز_يمين_فو_سيل": "resize_right.resize_right.fw_ceil",
    "ريسيز_يمين_ريسيز_يمين_فو_فلور": "resize_right.resize_right.fw_floor",
    "ريسيز_يمين_ريسيز_يمين_فو_كات": "resize_right.resize_right.fw_cat",
    "ريسيز_يمين_ريسيز_يمين_فو_كونف": "resize_right.resize_right.fw_conv",
    "ريسيز_يمين_ريسيز_يمين_فو_يمبتي": "resize_right.resize_right.fw_empty",
    "ريسيز_يمين_ريسيز_يمين_كالك_حشو_سز": "resize_right.resize_right.calc_pad_sz",
    "ريسيز_يمين_ريسيز_يمين_لاشيء_كلاس": "resize_right.resize_right.NoneClass",
    "ريسيز_يمين_ينتيرب_ميثودس_بوكس": "resize_right.interp_methods.box",
    "ريسيز_يمين_ينتيرب_ميثودس_سوبورت_سز": "resize_right.interp_methods.support_sz",
    "ريسيز_يمين_ينتيرب_ميثودس_ضبط_فراميورك_ديبيندينسيس": "resize_right.interp_methods.set_framework_dependencies",
    "ريسيز_يمين_ينتيرب_ميثودس_كوبيك": "resize_right.interp_methods.cubic",
    "ريسيز_يمين_ينتيرب_ميثودس_لانكزوس_2": "resize_right.interp_methods.lanczos2",
    "ريسيز_يمين_ينتيرب_ميثودس_لانكزوس_3": "resize_right.interp_methods.lanczos3",
    "ريسيز_يمين_ينتيرب_ميثودس_لينير": "resize_right.interp_methods.linear",
}

RESIZE_RIGHT_CONSTS = {
}

IMPORT_MODULES = ['resize_right', 'resize_right.interp_methods', 'resize_right.resize_right']
IMPORT_CHECK = r"(?<![\w.])(?:resize_right)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RESIZE_RIGHT_HELP = [
    "# resize_right - مكتبة resize_right للغة APL",
]

_RESIZE_RIGHT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _resize_right_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RESIZE_RIGHT_CONSTS:
        return RESIZE_RIGHT_CONSTS[word]
    if word in RESIZE_RIGHT_FUNCS:
        return RESIZE_RIGHT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RESIZE_RIGHT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RESIZE_RIGHT_TOKEN.sub(_resize_right_replace, text)
