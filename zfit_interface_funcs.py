"""مولّد تلقائياً — مكتبة zfit_interface لـ APL.

مكتبة zfit_interface للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zfit_interface، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZFIT_INTERFACE_FUNCS = {
    "زفيت_ينتيرفاك_بدف_زفيت_PDF": "zfit_interface.pdf.ZfitPDF",
    "زفيت_ينتيرفاك_بدف_زفيت_PDF_بدف": "zfit_interface.pdf.ZfitPDF.pdf",
    "زفيت_ينتيرفاك_بدف_زفيت_PDF_جلب_يلد": "zfit_interface.pdf.ZfitPDF.get_yield",
    "زفيت_ينتيرفاك_بدف_زفيت_PDF_ريل_كاونتس": "zfit_interface.pdf.ZfitPDF.rel_counts",
    "زفيت_ينتيرفاك_بدف_زفيت_PDF_عينة": "zfit_interface.pdf.ZfitPDF.sample",
    "زفيت_ينتيرفاك_بدف_زفيت_PDF_كاونتس": "zfit_interface.pdf.ZfitPDF.counts",
    "زفيت_ينتيرفاك_بدف_زفيت_PDF_يكست_بدف": "zfit_interface.pdf.ZfitPDF.ext_pdf",
    "زفيت_ينتيرفاك_بدف_زفيت_PDF_يكست_ينتيجرات": "zfit_interface.pdf.ZfitPDF.ext_integrate",
    "زفيت_ينتيرفاك_بدف_زفيت_PDF_ينتيجرات": "zfit_interface.pdf.ZfitPDF.integrate",
    "زفيت_ينتيرفاك_بدف_سامبلينج": "zfit_interface.pdf.Sampling",
    "زفيت_ينتيرفاك_بدف_سامبلينج_ريجيستير_يكدف": "zfit_interface.pdf.Sampling.register_icdf",
    "زفيت_ينتيرفاك_بدف_سامبلينج_ريجيستير_ينفيرس_ينتيجرال": "zfit_interface.pdf.Sampling.register_inverse_integral",
    "زفيت_ينتيرفاك_بدف_ينتيجرال": "zfit_interface.pdf.Integral",
    "زفيت_ينتيرفاك_بدف_ينتيجرال_ريجيستير_كدف": "zfit_interface.pdf.Integral.register_cdf",
    "زفيت_ينتيرفاك_بدف_ينتيجرال_ريجيستير_ينتيجرال": "zfit_interface.pdf.Integral.register_integral",
    "زفيت_ينتيرفاك_بيانات_زفيت_بيانات": "zfit_interface.data.ZfitData",
    "زفيت_ينتيرفاك_بيانات_زفيت_بيانات_قيم": "zfit_interface.data.ZfitData.values",
    "زفيت_ينتيرفاك_بيانات_زفيت_ميكسيد_بيانات": "zfit_interface.data.ZfitMixedData",
    "زفيت_ينتيرفاك_بيانات_زفيت_هيست_بيانات": "zfit_interface.data.ZfitHistData",
    "زفيت_ينتيرفاك_بيانات_زفيت_هيست_بيانات_فاريانسيس": "zfit_interface.data.ZfitHistData.variances",
    "زفيت_ينتيرفاك_بيانات_زفيت_هيست_بيانات_كاونتس": "zfit_interface.data.ZfitHistData.counts",
    "زفيت_ينتيرفاك_فاريابليس_أساس_بينينج": "zfit_interface.variables.BaseBinning",
    "زفيت_ينتيرفاك_فاريابليس_أساس_فار": "zfit_interface.variables.BaseVar",
    "زفيت_ينتيرفاك_فاريابليس_بلوتابل_تريتس": "zfit_interface.variables.PlottableTraits",
    "زفيت_ينتيرفاك_فاريابليس_زفيت_اكسيس": "zfit_interface.variables.ZfitAxis",
    "زفيت_ينتيرفاك_فاريابليس_زفيت_بارام": "zfit_interface.variables.ZfitParam",
    "زفيت_ينتيرفاك_فاريابليس_زفيت_بارام_قيمة": "zfit_interface.variables.ZfitParam.value",
    "زفيت_ينتيرفاك_فاريابليس_زفيت_بارامس": "zfit_interface.variables.ZfitParams",
    "زفيت_ينتيرفاك_فاريابليس_زفيت_بارامس_قيم": "zfit_interface.variables.ZfitParams.values",
    "زفيت_ينتيرفاك_فاريابليس_زفيت_بينينج": "zfit_interface.variables.ZfitBinning",
    "زفيت_ينتيرفاك_فاريابليس_زفيت_سباك": "zfit_interface.variables.ZfitSpace",
    "زفيت_ينتيرفاك_فاريابليس_زفيت_فار": "zfit_interface.variables.ZfitVar",
    "زفيت_ينتيرفاك_فاريابليس_زفيت_فارس": "zfit_interface.variables.ZfitVars",
    "زفيت_ينتيرفاك_فاريابليس_زفيت_كومبوسيد_فاريابل": "zfit_interface.variables.ZfitComposedVariable",
    "زفيت_ينتيرفاك_فونك_زفيت_سكالار_فونك": "zfit_interface.func.ZfitScalarFunc",
    "زفيت_ينتيرفاك_فونك_زفيت_سكالار_فونك_قيم": "zfit_interface.func.ZfitScalarFunc.values",
    "زفيت_ينتيرفاك_فونك_زفيت_فونك": "zfit_interface.func.ZfitFunc",
    "زفيت_ينتيرفاك_ولد_بيانات_زفيت_بيانات": "zfit_interface.old.data.ZfitData",
    "زفيت_ينتيرفاك_ولد_بيانات_زفيت_بيانات_رتّب_حسب_اكسيس": "zfit_interface.old.data.ZfitData.sort_by_axes",
    "زفيت_ينتيرفاك_ولد_بيانات_زفيت_بيانات_رتّب_حسب_وبس": "zfit_interface.old.data.ZfitData.sort_by_obs",
    "زفيت_ينتيرفاك_ولد_بيانات_زفيت_بيانات_قيمة": "zfit_interface.old.data.ZfitData.value",
}

ZFIT_INTERFACE_CONSTS = {
    "زفيت_ينتيرفاك_تيبينج_TYPE_تشيكينج": "zfit_interface.typing.TYPE_CHECKING",
}

IMPORT_MODULES = ['zfit_interface', 'zfit_interface.data', 'zfit_interface.func', 'zfit_interface.old.data', 'zfit_interface.pdf', 'zfit_interface.typing', 'zfit_interface.variables']
IMPORT_CHECK = r"(?<![\w.])(?:zfit_interface)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZFIT_INTERFACE_HELP = [
    "# zfit_interface - مكتبة zfit_interface للغة APL",
]

_ZFIT_INTERFACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zfit_interface_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZFIT_INTERFACE_CONSTS:
        return ZFIT_INTERFACE_CONSTS[word]
    if word in ZFIT_INTERFACE_FUNCS:
        return ZFIT_INTERFACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZFIT_INTERFACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZFIT_INTERFACE_TOKEN.sub(_zfit_interface_replace, text)
