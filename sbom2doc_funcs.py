"""مولّد تلقائياً — مكتبة sbom2doc لـ APL.

مكتبة sbom2doc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sbom2doc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SBOM2DOC_FUNCS = {
    "سبوم_2_دوك_جينيراتور_جينيرات_دوكومينت": "sbom2doc.generator.generate_document",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير": "sbom2doc.docbuilder.pdfbuilder.PDFBuilder",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_ادرو": "sbom2doc.docbuilder.pdfbuilder.PDFBuilder.addrow",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_باجيبريك": "sbom2doc.docbuilder.pdfbuilder.PDFBuilder.pagebreak",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_باراجراف": "sbom2doc.docbuilder.pdfbuilder.PDFBuilder.paragraph",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_بوبليش": "sbom2doc.docbuilder.pdfbuilder.PDFBuilder.publish",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_شوتابل": "sbom2doc.docbuilder.pdfbuilder.PDFBuilder.showtable",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_كريتيتابل": "sbom2doc.docbuilder.pdfbuilder.PDFBuilder.createtable",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_بويلدير_هيدينج": "sbom2doc.docbuilder.pdfbuilder.PDFBuilder.heading",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_PDF_دوك_تيمبلات": "sbom2doc.docbuilder.pdfbuilder.PDFDocTemplate",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_كونديتيونال_سباسير": "sbom2doc.docbuilder.pdfbuilder.ConditionalSpacer",
    "سبوم_2_دوك_دوكبويلدير_بدفبويلدير_كونديتيونال_سباسير_وراب": "sbom2doc.docbuilder.pdfbuilder.ConditionalSpacer.wrap",
    "سبوم_2_دوك_دوكبويلدير_جسونبويلدير_JSON_بويلدير": "sbom2doc.docbuilder.jsonbuilder.JSONBuilder",
    "سبوم_2_دوك_دوكبويلدير_جسونبويلدير_JSON_بويلدير_ادرو": "sbom2doc.docbuilder.jsonbuilder.JSONBuilder.addrow",
    "سبوم_2_دوك_دوكبويلدير_جسونبويلدير_JSON_بويلدير_بوبليش": "sbom2doc.docbuilder.jsonbuilder.JSONBuilder.publish",
    "سبوم_2_دوك_دوكبويلدير_جسونبويلدير_JSON_بويلدير_كريتيتابل": "sbom2doc.docbuilder.jsonbuilder.JSONBuilder.createtable",
    "سبوم_2_دوك_دوكبويلدير_جسونبويلدير_JSON_بويلدير_هيدينج": "sbom2doc.docbuilder.jsonbuilder.JSONBuilder.heading",
    "سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير": "sbom2doc.docbuilder.docbuilder.DocBuilder",
    "سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_ادرو": "sbom2doc.docbuilder.docbuilder.DocBuilder.addrow",
    "سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_باجيبريك": "sbom2doc.docbuilder.docbuilder.DocBuilder.pagebreak",
    "سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_باراجراف": "sbom2doc.docbuilder.docbuilder.DocBuilder.paragraph",
    "سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_بوبليش": "sbom2doc.docbuilder.docbuilder.DocBuilder.publish",
    "سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_شوتابل": "sbom2doc.docbuilder.docbuilder.DocBuilder.showtable",
    "سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_كريتيتابل": "sbom2doc.docbuilder.docbuilder.DocBuilder.createtable",
    "سبوم_2_دوك_دوكبويلدير_دوكبويلدير_دوك_بويلدير_هيدينج": "sbom2doc.docbuilder.docbuilder.DocBuilder.heading",
    "سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير": "sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder",
    "سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_ادرو": "sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.addrow",
    "سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_باراجراف": "sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.paragraph",
    "سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_بوبليش": "sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.publish",
    "سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_شوتابل": "sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.showtable",
    "سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_كريتيتابل": "sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.createtable",
    "سبوم_2_دوك_دوكبويلدير_سبريدشيتبويلدير_سبريدشيت_بويلدير_هيدينج": "sbom2doc.docbuilder.spreadsheetbuilder.SpreadsheetBuilder.heading",
    "سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير": "sbom2doc.docbuilder.consolebuilder.ConsoleBuilder",
    "سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير_ادرو": "sbom2doc.docbuilder.consolebuilder.ConsoleBuilder.addrow",
    "سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير_باراجراف": "sbom2doc.docbuilder.consolebuilder.ConsoleBuilder.paragraph",
    "سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير_شوتابل": "sbom2doc.docbuilder.consolebuilder.ConsoleBuilder.showtable",
    "سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير_كريتيتابل": "sbom2doc.docbuilder.consolebuilder.ConsoleBuilder.createtable",
    "سبوم_2_دوك_دوكبويلدير_كونسوليبويلدير_كونسول_بويلدير_هيدينج": "sbom2doc.docbuilder.consolebuilder.ConsoleBuilder.heading",
    "سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير": "sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder",
    "سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير_ادرو": "sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder.addrow",
    "سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير_باراجراف": "sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder.paragraph",
    "سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير_بوبليش": "sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder.publish",
    "سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير_كريتيتابل": "sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder.createtable",
    "سبوم_2_دوك_دوكبويلدير_ماركدونبويلدير_ماركدون_بويلدير_هيدينج": "sbom2doc.docbuilder.markdownbuilder.MarkdownBuilder.heading",
    "سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير": "sbom2doc.docbuilder.htmlbuilder.HTMLBuilder",
    "سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_ادرو": "sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.addrow",
    "سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_باراجراف": "sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.paragraph",
    "سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_بوبليش": "sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.publish",
    "سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_شوتابل": "sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.showtable",
    "سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_كريتيتابل": "sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.createtable",
    "سبوم_2_دوك_دوكبويلدير_هتملبويلدير_HTML_بويلدير_هيدينج": "sbom2doc.docbuilder.htmlbuilder.HTMLBuilder.heading",
    "سبوم_2_دوك_كلي_مين": "sbom2doc.cli.main",
}

SBOM2DOC_CONSTS = {
    "سبوم_2_دوك_فيرسيون_فيرسيون": "sbom2doc.version.VERSION",
    "سبوم_2_دوك_كلي_فيرسيون": "sbom2doc.cli.VERSION",
}

IMPORT_MODULES = ['sbom2doc', 'sbom2doc.cli', 'sbom2doc.docbuilder.consolebuilder', 'sbom2doc.docbuilder.docbuilder', 'sbom2doc.docbuilder.htmlbuilder', 'sbom2doc.docbuilder.jsonbuilder', 'sbom2doc.docbuilder.markdownbuilder', 'sbom2doc.docbuilder.pdfbuilder', 'sbom2doc.docbuilder.spreadsheetbuilder', 'sbom2doc.generator', 'sbom2doc.version']
IMPORT_CHECK = r"(?<![\w.])(?:sbom2doc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SBOM2DOC_HELP = [
    "# sbom2doc - مكتبة sbom2doc للغة APL",
]

_SBOM2DOC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sbom2doc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SBOM2DOC_CONSTS:
        return SBOM2DOC_CONSTS[word]
    if word in SBOM2DOC_FUNCS:
        return SBOM2DOC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SBOM2DOC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SBOM2DOC_TOKEN.sub(_sbom2doc_replace, text)
