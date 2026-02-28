from fpdf import FPDF

def generate_pdf(score, career, courses):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(0, 10, "PathFinder AI - Career Report", ln=True)
    pdf.cell(0, 10, f"Aptitude Score: {score}", ln=True)
    pdf.cell(0, 10, f"Recommended Field: {career}", ln=True)
    pdf.cell(0, 10, "Suggested Courses:", ln=True)

    for c in courses:
        pdf.cell(0, 10, f"- {c}", ln=True)

    file_name = "career_report.pdf"
    pdf.output(file_name)
    return file_name