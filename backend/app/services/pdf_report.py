from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Table, TableStyle

VIOLET = colors.HexColor("#5b3fd9")


def _styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("t", parent=base["Title"], textColor=VIOLET),
        "h2": ParagraphStyle("h2", parent=base["Heading2"], textColor=VIOLET,
                             spaceBefore=16, spaceAfter=6),
        "body": ParagraphStyle("body", parent=base["BodyText"], leading=16),
        "cell": ParagraphStyle("cell", parent=base["BodyText"], fontSize=10,
                               leading=13),
        "head": ParagraphStyle("head", parent=base["BodyText"], fontSize=10,
                               fontName="Helvetica-Bold", textColor=colors.white),
    }


def _p(text, style):
    """Paragraphe sûr : échappe les caractères spéciaux (&, <, >)."""
    return Paragraph(escape(str(text)).replace("\n", "<br/>"), style)


def build_pdf(meeting):
    """Construit le compte rendu en PDF et renvoie son contenu (bytes)."""
    st = _styles()
    story = [
        _p(f"Compte rendu : {meeting['title']}", st["title"]),
        _p(f"Date : {meeting['date']} | Langue : {meeting['language']}",
           st["body"]),
        _p("Résumé", st["h2"]),
        _p(meeting["summary"] or "Non disponible", st["body"]),
        _p("Participants", st["h2"]),
        _p(", ".join(meeting["participants"]) or "Non précisé", st["body"]),
        _p("Décisions", st["h2"]),
    ]

    if meeting["decisions"]:
        story += [_p(f"• {d}", st["body"]) for d in meeting["decisions"]]
    else:
        story.append(_p("Aucune décision détectée.", st["body"]))

    story.append(_p("Tâches", st["h2"]))
    if meeting["tasks"]:
        rows = [[_p("Tâche", st["head"]), _p("Responsable", st["head"]),
                 _p("Échéance", st["head"])]]
        for t in meeting["tasks"]:
            rows.append([_p(t["task"], st["cell"]),
                         _p(t["responsible"], st["cell"]),
                         _p(t["deadline"], st["cell"])])
        table = Table(rows, colWidths=[8.5 * cm, 4.5 * cm, 4 * cm], repeatRows=1)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), VIOLET),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d9d6f5")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]))
        story.append(table)
    else:
        story.append(_p("Aucune tâche détectée.", st["body"]))

    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=A4,
        leftMargin=2 * cm, rightMargin=2 * cm,
        topMargin=2 * cm, bottomMargin=2 * cm,
        title=f"Compte rendu - {meeting['title']}",
    )
    doc.build(story)
    return buffer.getvalue()