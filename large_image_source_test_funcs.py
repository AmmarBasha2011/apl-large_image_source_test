"""مولّد تلقائياً — مكتبة large_image_source_test لـ APL.

مكتبة large_image_source_test للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية large_image_source_test، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LARGE_IMAGE_SOURCE_TEST_FUNCS = {
    "لارج_يماج_ساورك_تيست_افتح": "large_image_source_test.open",
    "لارج_يماج_ساورك_تيست_تيست_تيل_ساورك": "large_image_source_test.TestTileSource",
    "لارج_يماج_ساورك_تيست_تيست_تيل_ساورك_جلب_LRU_هاش": "large_image_source_test.TestTileSource.getLRUHash",
    "لارج_يماج_ساورك_تيست_تيست_تيل_ساورك_جلب_تيل": "large_image_source_test.TestTileSource.getTile",
    "لارج_يماج_ساورك_تيست_تيست_تيل_ساورك_جلب_حالة": "large_image_source_test.TestTileSource.getState",
    "لارج_يماج_ساورك_تيست_تيست_تيل_ساورك_جلب_ميتاداتا": "large_image_source_test.TestTileSource.getMetadata",
    "لارج_يماج_ساورك_تيست_تيست_تيل_ساورك_جلب_ينتيرنال_ميتاداتا": "large_image_source_test.TestTileSource.getInternalMetadata",
    "لارج_يماج_ساورك_تيست_تيست_تيل_ساورك_فراكتال_تيل": "large_image_source_test.TestTileSource.fractalTile",
    "لارج_يماج_ساورك_تيست_تيست_تيل_ساورك_كان_اقرأ": "large_image_source_test.TestTileSource.canRead",
    "لارج_يماج_ساورك_تيست_كان_اقرأ": "large_image_source_test.canRead",
}

LARGE_IMAGE_SOURCE_TEST_CONSTS = {
    "لارج_يماج_ساورك_تيست_TILE_فورمات_NUMPY": "large_image_source_test.TILE_FORMAT_NUMPY",
    "لارج_يماج_ساورك_تيست_TILE_فورمات_PIL": "large_image_source_test.TILE_FORMAT_PIL",
}

IMPORT_MODULES = ['large_image_source_test']
IMPORT_CHECK = r"(?<![\w.])(?:large_image_source_test)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LARGE_IMAGE_SOURCE_TEST_HELP = [
    "# large_image_source_test - مكتبة large_image_source_test للغة APL",
]

_LARGE_IMAGE_SOURCE_TEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _large_image_source_test_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LARGE_IMAGE_SOURCE_TEST_CONSTS:
        return LARGE_IMAGE_SOURCE_TEST_CONSTS[word]
    if word in LARGE_IMAGE_SOURCE_TEST_FUNCS:
        return LARGE_IMAGE_SOURCE_TEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LARGE_IMAGE_SOURCE_TEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LARGE_IMAGE_SOURCE_TEST_TOKEN.sub(_large_image_source_test_replace, text)
