from fpdf import FPDF

def generate_pdf(report, filename="report.pdf"):

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    for line in report.split("\n"):
        pdf.multi_cell(0, 8, line)

    pdf.output(filename)
    return filename
