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
                         spaceBefore=12, spaceAfter=4, keepWithNext=True)
contact = ParagraphStyle("Contact", parent=body, fontSize=9.5, leading=13)
story = []


def add(text, style=body):
    story.append(Paragraph(text, style))


add("David Achimugu", name)
add("Software Engineer, Abuja, Nigeria")
add('<link href="mailto:achimugud1@gmail.com">achimugud1@gmail.com</link><br/>'
    '<link href="https://github.com/achimugud1-bit">github.com/achimugud1-bit</link><br/>'
    '<link href="https://aurora-tan-three.vercel.app/">aurora-tan-three.vercel.app</link>', contact)
add("Professional experience", section)
add("<b>Software Engineer, Learn2Earn NG</b><br/>February 2026 to present")
add('Selected projects I worked on during my time at Learn2Earn NG:')
add('• <b><link href="https://github.com/achimugud1-bit/abuja_campus_connect">Abuja Campus Connect</link></b>. Worked on student accounts and event ticket reservations using Flask and SQLite. The pytest suite checks what happens when two people try to reserve the last seat.')
add('• <b><link href="https://github.com/achimugud1-bit/extract-text">Clearpage</link></b>. Worked on a Node.js tool that uses the Groq OCR API to extract text from images. Users can edit the transcript and download it as a text file.')
add('• <b><link href="https://github.com/achimugud1-bit/codeshare">CodeShare</link></b> (<link href="https://codeshare-five-beta.vercel.app/">Live demo</link>). Fixed a bug where the editor sometimes labelled JavaScript as Python. Tested that a shared link opens a snippet as an editable draft.')
add('Additional project', section)
add('<b>The Dusk Table</b> · <link href="https://thedusktable.vercel.app/">Live demo</link><br/>'
    'HTML, CSS, JavaScript, Node.js. Built a static site for a fictional restaurant with a browser-only reservation demo. '
    'Unit tests cover availability rules, and Chromium checked all nine pages across six viewport widths.')
add("Technical skills", section)
add("<b>Languages and web:</b> Python, JavaScript, HTML, CSS, SQL<br/>"
    "<b>Backend and data:</b> Flask, Node.js, JSON APIs, SQLite, localStorage<br/>"
    "<b>Testing and workflow:</b> pytest, unittest, Node.js test runner, Chromium, Git, GitHub, Vercel")
add("Education", section)
add("Secondary education, Nigeria<br/>September 2021 to July 2024")

SimpleDocTemplate(str(output), pagesize=A4, title="David Achimugu CV", author="David Achimugu",
                  leftMargin=52, rightMargin=52, topMargin=43, bottomMargin=44).build(story)
