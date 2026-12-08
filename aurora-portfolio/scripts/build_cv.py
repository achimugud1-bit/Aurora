"""Generate the single-column PDF CV."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab import __file__ as reportlab_location
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, SimpleDocTemplate

output = Path(__file__).resolve().parents[1] / "public/static/assets/david-achimugu-cv.pdf"
fonts = Path(reportlab_location).parent / "fonts"
pdfmetrics.registerFont(TTFont("CVSans", str(fonts / "Vera.ttf")))
pdfmetrics.registerFont(TTFont("CVSans-Bold", str(fonts / "VeraBd.ttf")))
pdfmetrics.registerFontFamily("CVSans", normal="CVSans", bold="CVSans-Bold")
navy = colors.HexColor("#162337")
body = ParagraphStyle("Body", fontName="CVSans", fontSize=10.5, leading=14,
                      textColor=colors.HexColor("#1f2937"), spaceAfter=6)
name = ParagraphStyle("Name", parent=body, fontName="CVSans-Bold", fontSize=27,
                      leading=33, textColor=navy, spaceAfter=3)
section = ParagraphStyle("Section", parent=body, fontName="CVSans-Bold",
                         fontSize=13, leading=17, textColor=navy,
                         spaceBefore=16, spaceAfter=4, keepWithNext=True)
contact = ParagraphStyle("Contact", parent=body, fontSize=9.5, leading=13)
story = []


def add(text, style=body):
    story.append(Paragraph(text, style))


add("David Achimugu", name)
add("Software Engineer, Abuja, Nigeria")
add('<link href="mailto:achimugud1@gmail.com">achimugud1@gmail.com</link><br/>'
    '<link href="https://github.com/achimugud1-bit">github.com/achimugud1-bit</link><br/>'
    '<link href="https://aurora-delta-two.vercel.app/">aurora-delta-two.vercel.app</link>', contact)
add("Professional experience", section)
add("<b>Software Engineer, Learn2Earn NG</b><br/>February 2026 to present, Abuja, Nigeria")
# Keep this section above projects so confirmed responsibilities can be added here.
add("Selected personal projects", section)
add('<b><link href="https://github.com/achimugud1-bit/abuja_campus_connect">Abuja Campus Connect</link></b><br/>'
    'Flask and SQLite application for campus events, study groups and notes. '
    'The local suite covered account security, ticket reservations and backup restoration.')
add('<b><link href="https://github.com/achimugud1-bit/extract-text">Clearpage</link></b><br/>'
    'Node.js workspace for extracting text from document images. Mocked tests cover provider errors and timeouts.')
add('<b><link href="https://github.com/achimugud1-bit/codeshare">CodeShare</link></b><br/>'
    'Flask and JavaScript snippet editor. Browser testing confirmed that a copied link opens an editable draft.')
add('<b><link href="https://github.com/achimugud1-bit/Aurora">Aurora</link></b><br/>'
    'Flask portfolio with engineering case studies, a downloadable CV and automated link checks.')
add("Technical skills", section)
add("Python, Flask, Node.js, JavaScript, HTML, CSS, SQL, SQLite and Git")
add("Education", section)
add("City Royal Secondary School, Abuja, Nigeria<br/>September 2021 to July 2024")

SimpleDocTemplate(str(output), pagesize=A4, title="David Achimugu CV", author="David Achimugu",
                  leftMargin=52, rightMargin=52, topMargin=43, bottomMargin=44).build(story)
