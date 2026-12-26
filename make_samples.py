from reportlab.pdfgen import canvas

SAMPLES = {
    "ml_fresher": ["Sample Candidate A", "B.Tech Computer Science",
                   "Skills: Python, Pandas, scikit-learn, Machine Learning, SQL",
                   "Project: customer churn prediction"],
    "java_dev": ["Sample Candidate B", "MCA", "2 years of experience as a backend developer",
                 "Skills: Java, Spring, SQL, Git, REST API"],
    "web_fresher": ["Sample Candidate C", "BCA", "Skills: HTML, CSS, JavaScript, React, Git",
                    "Project: responsive college website"],
}
for name, lines in SAMPLES.items():
    c = canvas.Canvas(f"samples/{name}.pdf")
    for i, line in enumerate(lines):
        c.drawString(72, 780 - 20 * i, line)
    c.save()
