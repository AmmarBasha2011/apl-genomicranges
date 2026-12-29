Last updated: 2026-12-23

# مكتبة genomicranges للغة APL

مكتبة genomicranges للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `genomicranges`.

## التثبيت

```
عمار مكتبة تحميل genomicranges
```

أو من داخل مشروعك:

```apl
استورد genomicranges
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `genomicranges`، فلازم تكون متسطبة:

```
pip install genomicranges
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 31، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات` | `genomicranges.sequence_info.SeqInfo` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_انسخ` | `genomicranges.sequence_info.SeqInfo.copy` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_جلب_جينوم` | `genomicranges.sequence_info.SeqInfo.get_genome` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_جلب_سوبسيت` | `genomicranges.sequence_info.SeqInfo.get_subset` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_جلب_سيقلينجثس` | `genomicranges.sequence_info.SeqInfo.get_seqlengths` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_جلب_سيقناميس` | `genomicranges.sequence_info.SeqInfo.get_seqnames` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_جلب_هل_سيركولار` | `genomicranges.sequence_info.SeqInfo.get_is_circular` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_ضبط_جينوم` | `genomicranges.sequence_info.SeqInfo.set_genome` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_ضبط_سيقلينجثس` | `genomicranges.sequence_info.SeqInfo.set_seqlengths` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_ضبط_سيقناميس` | `genomicranges.sequence_info.SeqInfo.set_seqnames` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_ضبط_هل_سيركولار` | `genomicranges.sequence_info.SeqInfo.set_is_circular` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_مكرر` | `genomicranges.sequence_info.SeqInfoIterator` | دالة |
| `مكتبة_تسلسل_معلومات_تسلسل_معلومات_يمبتي` | `genomicranges.sequence_info.SeqInfo.empty` | دالة |
| `مكتبة_تسلسل_معلومات_ميرج_تسلسل_معلومات` | `genomicranges.sequence_info.merge_SeqInfo` | دالة |
| `مكتبة_جرانجيسليست_كومبريسيد_G_رانجيس_قائمة` | `genomicranges.grangeslist.CompressedGRangesList` | دالة |
| `مكتبة_جرانجيسليست_كومبريسيد_جينوميك_رانجيس_قائمة` | `genomicranges.grangeslist.CompressedGenomicRangesList` | دالة |
| `مكتبة_جرانجيسليست_كومبريسيد_جينوميك_رانجيس_قائمة_ستاك` | `genomicranges.grangeslist.CompressedGenomicRangesList.stack` | دالة |
| `مكتبة_جرانجيسليست_كومبريسيد_جينوميك_رانجيس_قائمة_فروم_قائمة` | `genomicranges.grangeslist.CompressedGenomicRangesList.from_list` | دالة |
| `مكتبة_جرانجيسليست_كومبريسيد_جينوميك_رانجيس_قائمة_يكستراكت_مدى` | `genomicranges.grangeslist.CompressedGenomicRangesList.extract_range` | دالة |
| `مكتبة_جرانجيسليست_كومبريسيد_جينوميك_رانجيس_قائمة_يمبتي` | `genomicranges.grangeslist.CompressedGenomicRangesList.empty` | دالة |
| `مكتبة_وتيلس_جمّع_حسب_ينديسيس` | `genomicranges.utils.group_by_indices` | دالة |
| `مكتبة_وتيلس_سانيتيز_ستراند_فيكتور` | `genomicranges.utils.sanitize_strand_vector` | دالة |
| `مكتبة_وتيلس_سليد_ينتيرفالس` | `genomicranges.utils.slide_intervals` | دالة |
| `مكتبة_وتيلس_غلاف_فولو_بريسيد` | `genomicranges.utils.wrapper_follow_precede` | دالة |
| `مكتبة_وتيلس_قسّم_ينتيرفالس` | `genomicranges.utils.split_intervals` | دالة |
| `مكتبة_وتيلس_كومبوت_وب_دون` | `genomicranges.utils.compute_up_down` | دالة |
| `مكتبة_وتيلس_يكستراكت_جراوبس_فروم_جرانجيس` | `genomicranges.utils.extract_groups_from_granges` | دالة |
| `مكتبة_يو_جتف_اقرأ_جتف` | `genomicranges.io.gtf.read_gtf` | دالة |
| `مكتبة_يو_جتف_بارس_جتف` | `genomicranges.io.gtf.parse_gtf` | دالة |
| `مكتبة_يو_وكسك_اقرأ_وكسك` | `genomicranges.io.ucsc.read_ucsc` | دالة |
| `مكتبة_يو_وكسك_اكسيس_جتف_وكسك` | `genomicranges.io.ucsc.access_gtf_ucsc` | دالة |
| `مكتبة_وتيلس_TYPE_تشيكينج` | `genomicranges.utils.TYPE_CHECKING` | ثابت |
| `مكتبة_يو_جتف_TYPE_تشيكينج` | `genomicranges.io.gtf.TYPE_CHECKING` | ثابت |
| `مكتبة_يو_وكسك_TYPE_تشيكينج` | `genomicranges.io.ucsc.TYPE_CHECKING` | ثابت |
