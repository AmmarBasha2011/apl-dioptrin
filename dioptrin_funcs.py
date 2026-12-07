"""مولّد تلقائياً — مكتبة dioptrin لـ APL.

مكتبة dioptrin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dioptrin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIOPTRIN_FUNCS = {
    "ديوبترين_ديوبترين_اوتو_كاليبرات": "dioptrin.dioptrin.auto_calibrate",
    "ديوبترين_ديوبترين_اوتو_كاليبرات_يماج": "dioptrin.dioptrin.auto_calibrate_image",
    "ديوبترين_ديوبترين_جد_بيكس_ماسيف": "dioptrin.dioptrin.find_peaks_massif",
    "ديوبترين_ديوبترين_جد_بيكس_يماج": "dioptrin.dioptrin.find_peaks_image",
    "ديوبترين_ديوبترين_رانساك_يليبسيس": "dioptrin.dioptrin.ransac_ellipses",
    "ديوبترين_ديوبترين_ريفين": "dioptrin.dioptrin.refine",
    "ديوبترين_ديوبترين_ريفين_يماج": "dioptrin.dioptrin.refine_image",
    "ديوبترين_ديوبترين_ريون_نوم_ثريدس": "dioptrin.dioptrin.rayon_num_threads",
    "ديوبترين_ديوبترين_سيمولات_ديفراكتيون": "dioptrin.dioptrin.simulate_diffraction",
    "ديوبترين_ديوبترين_ضبط_ريون_ثريدس": "dioptrin.dioptrin.set_rayon_threads",
    "ديوبترين_ديوبترين_كاليبرات_روت_3_بولاريزاتيون": "dioptrin.dioptrin.calibrate_rot3_polarization",
    "ديوبترين_ديوبترين_كودا_افيلابل": "dioptrin.dioptrin.cuda_available",
    "ديوبترين_ديوبترين_كودا_معلومات": "dioptrin.dioptrin.cuda_info",
    "ديوبترين_ديوبترين_ميتال_افيلابل": "dioptrin.dioptrin.metal_available",
    "ديوبترين_ديوبترين_ميتال_معلومات": "dioptrin.dioptrin.metal_info",
    "ديوبترين_ديوبترين_يدينتيفي_رينجس": "dioptrin.dioptrin.identify_rings",
    "ديوبترين_ديوبترين_يستيمات_ديستورتيون": "dioptrin.dioptrin.estimate_distortion",
    "ديوبترين_ديوبترين_يستيمات_ديستورتيون_مولتي": "dioptrin.dioptrin.estimate_distortion_multi",
    "ديوبترين_ديوبترين_يستيمات_ديستورتيون_يماج": "dioptrin.dioptrin.estimate_distortion_image",
    "ديوبترين_ديوبترين_يستيمات_ديستورتيون_يماج_مولتي": "dioptrin.dioptrin.estimate_distortion_image_multi",
    "ديوبترين_ديوبترين_يستيمات_رينج_سينتير": "dioptrin.dioptrin.estimate_ring_center",
    "ديوبترين_ديوبترين_يكستراكت_رينج_بيكس": "dioptrin.dioptrin.extract_ring_peaks",
    "ديوبترين_كودا_ونافيلابل_خطأ": "dioptrin.CudaUnavailableError",
    "ديوبترين_ميتال_ونافيلابل_خطأ": "dioptrin.MetalUnavailableError",
}

DIOPTRIN_CONSTS = {
}

IMPORT_MODULES = ['dioptrin', 'dioptrin.dioptrin']
IMPORT_CHECK = r"(?<![\w.])(?:dioptrin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIOPTRIN_HELP = [
    "# dioptrin - مكتبة dioptrin للغة APL",
]

_DIOPTRIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dioptrin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIOPTRIN_CONSTS:
        return DIOPTRIN_CONSTS[word]
    if word in DIOPTRIN_FUNCS:
        return DIOPTRIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIOPTRIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIOPTRIN_TOKEN.sub(_dioptrin_replace, text)
