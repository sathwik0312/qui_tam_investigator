from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, txt="Medical Invoice #12345", ln=1, align='C')
pdf.cell(200, 10, txt="Patient: John Doe", ln=1, align='L')
pdf.cell(200, 10, txt="Date: 2026-04-24", ln=1, align='L')
pdf.cell(200, 10, txt="Description: Blood Test (Code 1001) - $150", ln=1, align='L')
pdf.cell(200, 10, txt="Description: Blood Test (Code 1001) - $150", ln=1, align='L')
pdf.cell(200, 10, txt="Description: Consultation - $100", ln=1, align='L')
pdf.cell(200, 10, txt="Total: $400", ln=1, align='L')

pdf.output("test_invoice.pdf")
print("test_invoice.pdf generated successfully.")
