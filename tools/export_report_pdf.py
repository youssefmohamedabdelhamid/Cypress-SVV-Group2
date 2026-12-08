"""Opens the report in Word, updates the table of contents and fields, saves, and exports the PDF."""
import pathlib
import sys

import win32com.client

docx = pathlib.Path(__file__).resolve().parents[1] / "Deliverables" / "D4_Report" / "Cypress_Group2_Report.docx"
pdf = docx.with_suffix(".pdf")
word = win32com.client.DispatchEx("Word.Application")
word.Visible = False
try:
    d = word.Documents.Open(str(docx))
    for _ in range(2):  # second pass: page numbers after the TOC has its final length
        d.Fields.Update()
        for toc in d.TablesOfContents:
            toc.Update()
    d.Save()
    d.ExportAsFixedFormat(str(pdf), 17)  # wdExportFormatPDF
    pages = d.ComputeStatistics(2)       # wdStatisticPages
    # where does the Quick-Start Guide start?
    rng = d.Content
    f = rng.Find
    start_page = None
    if f.Execute("Quick-Start Guide: Your First Cypress Test"):
        # skip the TOC entry: take the last occurrence
        while True:
            start_page = rng.Information(3)
            rng.Collapse(0)
            if not rng.Find.Execute("Quick-Start Guide: Your First Cypress Test"):
                break
    print("pages:", pages, "quick-start starts on page:", start_page)
    d.Close(False)
finally:
    try:
        word.Quit()
    except AttributeError:
        pass
print("exported", pdf)
