Last updated: 2026-12-08

# مكتبة sbom2doc للغة APL

مكتبة sbom2doc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sbom2doc`.

## التثبيت

```
عمار مكتبة تحميل sbom2doc
```

أو من داخل مشروعك:

```apl
استورد sbom2doc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sbom2doc`، فلازم تكون متسطبة:

```
pip install sbom2doc
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 52، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبوم_2_دوك_جينيراتور_جينيرات_دوكومينت` | `sbom2doc.generator.generate_document` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير` | `sbom2doc.docbuilder.pdfbuilder.PDFBuilder` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_ادرو` | `sbom2doc.docbuilder.pdfbuilder.PDFBuilder.addrow` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_باجيبريك` | `sbom2doc.docbuilder.pdfbuilder.PDFBuilder.pagebreak` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_باراجراف` | `sbom2doc.docbuilder.pdfbuilder.PDFBuilder.paragraph` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_بوبليش` | `sbom2doc.docbuilder.pdfbuilder.PDFBuilder.publish` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_شوتابل` | `sbom2doc.docbuilder.pdfbuilder.PDFBuilder.showtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_كريتيتابل` | `sbom2doc.docbuilder.pdfbuilder.PDFBuilder.createtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_هيدينج` | `sbom2doc.docbuilder.pdfbuilder.PDFBuilder.heading` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_دوك_تيمبلات` | `sbom2doc.docbuilder.pdfbuilder.PDFDocTemplate` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_كونديتيونال_سباسير` | `sbom2doc.docbuilder.pdfbuilder.ConditionalSpacer` | دالة |
| `سبوم_2_دوك_دوكبويلدير_بدفبويلدير_كونديتيونال_سباسير_وراب` | `sbom2doc.docbuilder.pdfbuilder.ConditionalSpacer.wrap` | دالة |
| `سبوم_2_دوك_دوكبويلدير_جسونبويلدير_JSON_بويلدير` | `sbom2doc.docbuilder.jsonbuilder.JSONBuilder` | دالة |
| `سبوم_2_دوك_دوكبويلدير_جسونبويلدير_JSON_بويلدير_ادرو` | `sbom2doc.docbuilder.jsonbuilder.JSONBuilder.addrow` | دالة |
| `سبوم_2_دوك_دوكبويلدير_جسونبويلدير_JSON_بويلدير_بوبليش` | `sbom2doc.docbuilder.jsonbuilder.JSONBuilder.publish` | دالة |
| `سبوم_2_دوك_دوكبويلدير_جسونبويلدير_JSON_بويلدير_كريتيتابل` | `sbom2doc.docbuilder.jsonbuilder.JSONBuilder.createtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_جسونبويلدير_JSON_بويلدير_هيدينج` | `sbom2doc.docbuilder.jsonbuilder.JSONBuilder.heading` | دالة |
| `سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير` | `sbom2doc.docbuilder.docbuilder.DocBuilder` | دالة |
| `سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_ادرو` | `sbom2doc.docbuilder.docbuilder.DocBuilder.addrow` | دالة |
| `سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_باجيبريك` | `sbom2doc.docbuilder.docbuilder.DocBuilder.pagebreak` | دالة |
| `سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_باراجراف` | `sbom2doc.docbuilder.docbuilder.DocBuilder.paragraph` | دالة |
| `سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_بوبليش` | `sbom2doc.docbuilder.docbuilder.DocBuilder.publish` | دالة |
| `سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_شوتابل` | `sbom2doc.docbuilder.docbuilder.DocBuilder.showtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_كريتيتابل` | `sbom2doc.docbuilder.docbuilder.DocBuilder.createtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_هيدينج` | `sbom2doc.docbuilder.docbuilder.DocBuilder.heading` | دالة |
| `سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير` | `sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder` | دالة |
| `سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_ادرو` | `sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.addrow` | دالة |
| `سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_باراجراف` | `sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.paragraph` | دالة |
| `سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_بوبليش` | `sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.publish` | دالة |
| `سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_شوتابل` | `sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.showtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_كريتيتابل` | `sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.createtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_هيدينج` | `sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.heading` | دالة |
| `سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير` | `sbom2doc.docbuilder.consolebuilder.ConsoleBuilder` | دالة |
| `سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير_ادرو` | `sbom2doc.docbuilder.consolebuilder.ConsoleBuilder.addrow` | دالة |
| `سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير_باراجراف` | `sbom2doc.docbuilder.consolebuilder.ConsoleBuilder.paragraph` | دالة |
| `سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير_شوتابل` | `sbom2doc.docbuilder.consolebuilder.ConsoleBuilder.showtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير_كريتيتابل` | `sbom2doc.docbuilder.consolebuilder.ConsoleBuilder.createtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير_هيدينج` | `sbom2doc.docbuilder.consolebuilder.ConsoleBuilder.heading` | دالة |
| `سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير` | `sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder` | دالة |
| `سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير_ادرو` | `sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder.addrow` | دالة |
| `سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير_باراجراف` | `sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder.paragraph` | دالة |
| `سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير_بوبليش` | `sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder.publish` | دالة |
| `سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير_كريتيتابل` | `sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder.createtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير_هيدينج` | `sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder.heading` | دالة |
| `سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير` | `sbom2doc.docbuilder.htmlbuilder.HTMLBuilder` | دالة |
| `سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_ادرو` | `sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.addrow` | دالة |
| `سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_باراجراف` | `sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.paragraph` | دالة |
| `سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_بوبليش` | `sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.publish` | دالة |
| `سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_شوتابل` | `sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.showtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_كريتيتابل` | `sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.createtable` | دالة |
| `سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_هيدينج` | `sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.heading` | دالة |
| `سبوم_2_دوك_كلي_مين` | `sbom2doc.cli.main` | دالة |
| `سبوم_2_دوك_فيرسيون_فيرسيون` | `sbom2doc.version.VERSION` | ثابت |
| `سبوم_2_دوك_كلي_فيرسيون` | `sbom2doc.cli.VERSION` | ثابت |
