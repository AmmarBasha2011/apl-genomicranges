"""مولّد تلقائياً — مكتبة genomicranges لـ APL.

مكتبة genomicranges للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية genomicranges، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GENOMICRANGES_FUNCS = {
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات": "genomicranges.sequence_info.SeqInfo",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_انسخ": "genomicranges.sequence_info.SeqInfo.copy",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_جلب_جينوم": "genomicranges.sequence_info.SeqInfo.get_genome",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_جلب_سوبسيت": "genomicranges.sequence_info.SeqInfo.get_subset",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_جلب_سيقلينجثس": "genomicranges.sequence_info.SeqInfo.get_seqlengths",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_جلب_سيقناميس": "genomicranges.sequence_info.SeqInfo.get_seqnames",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_جلب_هل_سيركولار": "genomicranges.sequence_info.SeqInfo.get_is_circular",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_ضبط_جينوم": "genomicranges.sequence_info.SeqInfo.set_genome",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_ضبط_سيقلينجثس": "genomicranges.sequence_info.SeqInfo.set_seqlengths",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_ضبط_سيقناميس": "genomicranges.sequence_info.SeqInfo.set_seqnames",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_ضبط_هل_سيركولار": "genomicranges.sequence_info.SeqInfo.set_is_circular",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_مكرر": "genomicranges.sequence_info.SeqInfoIterator",
    "مكتبة_تسلسل_معلومات_تسلسل_معلومات_يمبتي": "genomicranges.sequence_info.SeqInfo.empty",
    "مكتبة_تسلسل_معلومات_ميرج_تسلسل_معلومات": "genomicranges.sequence_info.merge_SeqInfo",
    "مكتبة_جرانجيسليست_كومبريسيد_G_رانجيس_قائمة": "genomicranges.grangeslist.CompressedGRangesList",
    "مكتبة_جرانجيسليست_كومبريسيد_جينوميك_رانجيس_قائمة": "genomicranges.grangeslist.CompressedGenomicRangesList",
    "مكتبة_جرانجيسليست_كومبريسيد_جينوميك_رانجيس_قائمة_ستاك": "genomicranges.grangeslist.CompressedGenomicRangesList.stack",
    "مكتبة_جرانجيسليست_كومبريسيد_جينوميك_رانجيس_قائمة_فروم_قائمة": "genomicranges.grangeslist.CompressedGenomicRangesList.from_list",
    "مكتبة_جرانجيسليست_كومبريسيد_جينوميك_رانجيس_قائمة_يكستراكت_مدى": "genomicranges.grangeslist.CompressedGenomicRangesList.extract_range",
    "مكتبة_جرانجيسليست_كومبريسيد_جينوميك_رانجيس_قائمة_يمبتي": "genomicranges.grangeslist.CompressedGenomicRangesList.empty",
    "مكتبة_وتيلس_جمّع_حسب_ينديسيس": "genomicranges.utils.group_by_indices",
    "مكتبة_وتيلس_سانيتيز_ستراند_فيكتور": "genomicranges.utils.sanitize_strand_vector",
    "مكتبة_وتيلس_سليد_ينتيرفالس": "genomicranges.utils.slide_intervals",
    "مكتبة_وتيلس_غلاف_فولو_بريسيد": "genomicranges.utils.wrapper_follow_precede",
    "مكتبة_وتيلس_قسّم_ينتيرفالس": "genomicranges.utils.split_intervals",
    "مكتبة_وتيلس_كومبوت_وب_دون": "genomicranges.utils.compute_up_down",
    "مكتبة_وتيلس_يكستراكت_جراوبس_فروم_جرانجيس": "genomicranges.utils.extract_groups_from_granges",
    "مكتبة_يو_جتف_اقرأ_جتف": "genomicranges.io.gtf.read_gtf",
    "مكتبة_يو_جتف_بارس_جتف": "genomicranges.io.gtf.parse_gtf",
    "مكتبة_يو_وكسك_اقرأ_وكسك": "genomicranges.io.ucsc.read_ucsc",
    "مكتبة_يو_وكسك_اكسيس_جتف_وكسك": "genomicranges.io.ucsc.access_gtf_ucsc",
}

GENOMICRANGES_CONSTS = {
    "مكتبة_وتيلس_TYPE_تشيكينج": "genomicranges.utils.TYPE_CHECKING",
    "مكتبة_يو_جتف_TYPE_تشيكينج": "genomicranges.io.gtf.TYPE_CHECKING",
    "مكتبة_يو_وكسك_TYPE_تشيكينج": "genomicranges.io.ucsc.TYPE_CHECKING",
}

IMPORT_MODULES = ['genomicranges', 'genomicranges.GenomicRanges', 'genomicranges.grangeslist', 'genomicranges.io.gtf', 'genomicranges.io.ucsc', 'genomicranges.sequence_info', 'genomicranges.utils']
IMPORT_CHECK = r"(?<![\w.])(?:genomicranges)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GENOMICRANGES_HELP = [
    "# genomicranges - مكتبة genomicranges للغة APL",
]

_GENOMICRANGES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _genomicranges_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GENOMICRANGES_CONSTS:
        return GENOMICRANGES_CONSTS[word]
    if word in GENOMICRANGES_FUNCS:
        return GENOMICRANGES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GENOMICRANGES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GENOMICRANGES_TOKEN.sub(_genomicranges_replace, text)
