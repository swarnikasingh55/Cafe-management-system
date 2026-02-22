from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

def generate_bill(item, quantity, total):
    filename = "bill.pdf"
    doc = SimpleDocTemplate(filename, pagesize=A4)
    elements = []

    styles = getSampleStyleSheet()

    elements.append(Paragraph("<b>Cafe Management System</b>", styles["Title"]))
    elements.append(Spacer(1, 20))
    elements.append(Paragraph(f"Item: {item}", styles["Normal"]))
    elements.append(Paragraph(f"Quantity: {quantity}", styles["Normal"]))
    elements.append(Paragraph(f"Total Amount: ₹{total}", styles["Normal"]))

    doc.build(elements)