"""مولّد تلقائياً — مكتبة openwakeword لـ APL.

مكتبة openwakeword للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openwakeword، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENWAKEWORD_FUNCS = {
    "وبينواكيورد_جلب_بريترينيد_موديل_باثس": "openwakeword.get_pretrained_model_paths",
    "وبينواكيورد_فاد_VAD": "openwakeword.vad.VAD",
    "وبينواكيورد_فاد_VAD_بريديكت": "openwakeword.vad.VAD.predict",
    "وبينواكيورد_فاد_VAD_ريسيت_ستاتيس": "openwakeword.vad.VAD.reset_states",
    "وبينواكيورد_كوستوم_فيريفير_موديل_ترين_فيريفير_موديل": "openwakeword.custom_verifier_model.train_verifier_model",
    "وبينواكيورد_كوستوم_فيريفير_موديل_ترين_كوستوم_فيريفير": "openwakeword.custom_verifier_model.train_custom_verifier",
    "وبينواكيورد_كوستوم_فيريفير_موديل_جلب_ريفيرينك_كليب_فيتوريس": "openwakeword.custom_verifier_model.get_reference_clip_features",
    "وبينواكيورد_كوستوم_فيريفير_موديل_سطّح_فيتوريس": "openwakeword.custom_verifier_model.flatten_features",
    "وبينواكيورد_موديل_موديل": "openwakeword.model.Model",
    "وبينواكيورد_موديل_موديل_بريديكت": "openwakeword.model.Model.predict",
    "وبينواكيورد_موديل_موديل_بريديكت_كليب": "openwakeword.model.Model.predict_clip",
    "وبينواكيورد_موديل_موديل_جلب_بارينت_موديل_فروم_لابيل": "openwakeword.model.Model.get_parent_model_from_label",
    "وبينواكيورد_موديل_موديل_ريسيت": "openwakeword.model.Model.reset",
    "وبينواكيورد_ميتريكس_جلب_خطأ_بوسيتيفيس": "openwakeword.metrics.get_false_positives",
    "وبينواكيورد_ميتريكس_جينيرات_روك_كورف_تبرس": "openwakeword.metrics.generate_roc_curve_tprs",
    "وبينواكيورد_ميتريكس_جينيرات_روك_كورف_فبرس": "openwakeword.metrics.generate_roc_curve_fprs",
    "وبينواكيورد_وتيلس_اوديو_فيتوريس": "openwakeword.utils.AudioFeatures",
    "وبينواكيورد_وتيلس_اوديو_فيتوريس_جلب_فيتوريس": "openwakeword.utils.AudioFeatures.get_features",
    "وبينواكيورد_وتيلس_اوديو_فيتوريس_جلب_يمبيدينج_شاب": "openwakeword.utils.AudioFeatures.get_embedding_shape",
    "وبينواكيورد_وتيلس_اوديو_فيتوريس_ريسيت": "openwakeword.utils.AudioFeatures.reset",
    "وبينواكيورد_وتيلس_اوديو_فيتوريس_يمبيد_كليبس": "openwakeword.utils.AudioFeatures.embed_clips",
    "وبينواكيورد_وتيلس_بولك_بريديكت": "openwakeword.utils.bulk_predict",
    "وبينواكيورد_وتيلس_دونلود_ملف": "openwakeword.utils.download_file",
    "وبينواكيورد_وتيلس_دونلود_موديلس": "openwakeword.utils.download_models",
    "وبينواكيورد_وتيلس_ري_ارج": "openwakeword.utils.re_arg",
    "وبينواكيورد_وتيلس_كومبوت_فيتوريس_فروم_جينيراتور": "openwakeword.utils.compute_features_from_generator",
}

OPENWAKEWORD_CONSTS = {
}

IMPORT_MODULES = ['openwakeword', 'openwakeword.custom_verifier_model', 'openwakeword.metrics', 'openwakeword.model', 'openwakeword.utils', 'openwakeword.vad']
IMPORT_CHECK = r"(?<![\w.])(?:openwakeword)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENWAKEWORD_HELP = [
    "# openwakeword - مكتبة openwakeword للغة APL",
]

_OPENWAKEWORD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openwakeword_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENWAKEWORD_CONSTS:
        return OPENWAKEWORD_CONSTS[word]
    if word in OPENWAKEWORD_FUNCS:
        return OPENWAKEWORD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENWAKEWORD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENWAKEWORD_TOKEN.sub(_openwakeword_replace, text)
