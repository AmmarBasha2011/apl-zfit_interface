Last updated: 2026-12-05

# مكتبة zfit_interface للغة APL

مكتبة zfit_interface للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zfit_interface`.

## التثبيت

```
عمار مكتبة تحميل zfit_interface
```

أو من داخل مشروعك:

```apl
استورد zfit_interface
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zfit_interface`، فلازم تكون متسطبة:

```
pip install zfit-interface
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 41، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زفيت_ينتيرفاك_بدف_زفيت_PDF` | `zfit_interface.pdf.ZfitPDF` | دالة |
| `زفيت_ينتيرفاك_بدف_زفيت_PDF_بدف` | `zfit_interface.pdf.ZfitPDF.pdf` | دالة |
| `زفيت_ينتيرفاك_بدف_زفيت_PDF_جلب_يلد` | `zfit_interface.pdf.ZfitPDF.get_yield` | دالة |
| `زفيت_ينتيرفاك_بدف_زفيت_PDF_ريل_كاونتس` | `zfit_interface.pdf.ZfitPDF.rel_counts` | دالة |
| `زفيت_ينتيرفاك_بدف_زفيت_PDF_عينة` | `zfit_interface.pdf.ZfitPDF.sample` | دالة |
| `زفيت_ينتيرفاك_بدف_زفيت_PDF_كاونتس` | `zfit_interface.pdf.ZfitPDF.counts` | دالة |
| `زفيت_ينتيرفاك_بدف_زفيت_PDF_يكست_بدف` | `zfit_interface.pdf.ZfitPDF.ext_pdf` | دالة |
| `زفيت_ينتيرفاك_بدف_زفيت_PDF_يكست_ينتيجرات` | `zfit_interface.pdf.ZfitPDF.ext_integrate` | دالة |
| `زفيت_ينتيرفاك_بدف_زفيت_PDF_ينتيجرات` | `zfit_interface.pdf.ZfitPDF.integrate` | دالة |
| `زفيت_ينتيرفاك_بدف_سامبلينج` | `zfit_interface.pdf.Sampling` | دالة |
| `زفيت_ينتيرفاك_بدف_سامبلينج_ريجيستير_يكدف` | `zfit_interface.pdf.Sampling.register_icdf` | دالة |
| `زفيت_ينتيرفاك_بدف_سامبلينج_ريجيستير_ينفيرس_ينتيجرال` | `zfit_interface.pdf.Sampling.register_inverse_integral` | دالة |
| `زفيت_ينتيرفاك_بدف_ينتيجرال` | `zfit_interface.pdf.Integral` | دالة |
| `زفيت_ينتيرفاك_بدف_ينتيجرال_ريجيستير_كدف` | `zfit_interface.pdf.Integral.register_cdf` | دالة |
| `زفيت_ينتيرفاك_بدف_ينتيجرال_ريجيستير_ينتيجرال` | `zfit_interface.pdf.Integral.register_integral` | دالة |
| `زفيت_ينتيرفاك_بيانات_زفيت_بيانات` | `zfit_interface.data.ZfitData` | دالة |
| `زفيت_ينتيرفاك_بيانات_زفيت_بيانات_قيم` | `zfit_interface.data.ZfitData.values` | دالة |
| `زفيت_ينتيرفاك_بيانات_زفيت_ميكسيد_بيانات` | `zfit_interface.data.ZfitMixedData` | دالة |
| `زفيت_ينتيرفاك_بيانات_زفيت_هيست_بيانات` | `zfit_interface.data.ZfitHistData` | دالة |
| `زفيت_ينتيرفاك_بيانات_زفيت_هيست_بيانات_فاريانسيس` | `zfit_interface.data.ZfitHistData.variances` | دالة |
| `زفيت_ينتيرفاك_بيانات_زفيت_هيست_بيانات_كاونتس` | `zfit_interface.data.ZfitHistData.counts` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_أساس_بينينج` | `zfit_interface.variables.BaseBinning` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_أساس_فار` | `zfit_interface.variables.BaseVar` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_بلوتابل_تريتس` | `zfit_interface.variables.PlottableTraits` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_زفيت_اكسيس` | `zfit_interface.variables.ZfitAxis` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_زفيت_بارام` | `zfit_interface.variables.ZfitParam` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_زفيت_بارام_قيمة` | `zfit_interface.variables.ZfitParam.value` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_زفيت_بارامس` | `zfit_interface.variables.ZfitParams` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_زفيت_بارامس_قيم` | `zfit_interface.variables.ZfitParams.values` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_زفيت_بينينج` | `zfit_interface.variables.ZfitBinning` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_زفيت_سباك` | `zfit_interface.variables.ZfitSpace` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_زفيت_فار` | `zfit_interface.variables.ZfitVar` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_زفيت_فارس` | `zfit_interface.variables.ZfitVars` | دالة |
| `زفيت_ينتيرفاك_فاريابليس_زفيت_كومبوسيد_فاريابل` | `zfit_interface.variables.ZfitComposedVariable` | دالة |
| `زفيت_ينتيرفاك_فونك_زفيت_سكالار_فونك` | `zfit_interface.func.ZfitScalarFunc` | دالة |
| `زفيت_ينتيرفاك_فونك_زفيت_سكالار_فونك_قيم` | `zfit_interface.func.ZfitScalarFunc.values` | دالة |
| `زفيت_ينتيرفاك_فونك_زفيت_فونك` | `zfit_interface.func.ZfitFunc` | دالة |
| `زفيت_ينتيرفاك_ولد_بيانات_زفيت_بيانات` | `zfit_interface.old.data.ZfitData` | دالة |
| `زفيت_ينتيرفاك_ولد_بيانات_زفيت_بيانات_رتّب_حسب_اكسيس` | `zfit_interface.old.data.ZfitData.sort_by_axes` | دالة |
| `زفيت_ينتيرفاك_ولد_بيانات_زفيت_بيانات_رتّب_حسب_وبس` | `zfit_interface.old.data.ZfitData.sort_by_obs` | دالة |
| `زفيت_ينتيرفاك_ولد_بيانات_زفيت_بيانات_قيمة` | `zfit_interface.old.data.ZfitData.value` | دالة |
| `زفيت_ينتيرفاك_تيبينج_TYPE_تشيكينج` | `zfit_interface.typing.TYPE_CHECKING` | ثابت |
