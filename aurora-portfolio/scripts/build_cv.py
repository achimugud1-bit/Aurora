"""Generate the portfolio CV using ReportLab."""
from pathlib import Path
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

output = Path(__file__).resolve().parents[1] / "public/static/assets/david-achimugu-cv.pdf"
styles = getSampleStyleSheet()
styles["Title"].alignment = TA_LEFT
story = []


def add(text, style="BodyText"):
    story.append(Paragraph(text, styles[style]))


add("David Achimugu", "Title")
add("Software Engineer, Abuja, Nigeria", "Heading2")
add('<link href="mailto:achimugud1@gmail.com">achimugud1@gmail.com</link> · '
    '<link href="https://github.com/achimugud1-bit">GitHub</link> · '
    '<link href="https://www.linkedin.com/in/david-achimugu-1a82283b1">LinkedIn</link> · '
    '<link href="https://aurora-delta-two.vercel.app/">Portfolio</link>')
add("Experience", "Heading1")
add("<b>Software Engineer, Learn2Earn NG</b><br/>February 2026 to present, Abuja, Nigeria")
add("Selected project", "Heading1")
add('<b><link href="https://github.com/achimugud1-bit/Aurora">Aurora</link></b><br/>'
    'Flask portfolio with project case studies, a downloadable CV and automated checks for routes, local links and PDF delivery.')
add("Technical skills", "Heading1")
add("Python, Flask, HTML, CSS, JavaScript, SQL, SQLite and Git")
story.append(Spacer(1, 12))
add("Education", "Heading1")
add("City Royal Secondary School, Abuja, Nigeria<br/>September 2021 to July 2024")
SimpleDocTemplate(str(output), title="David Achimugu CV", author="David Achimugu").build(story)
