"""Generate the four PDF deliverables (technical report + recruiter guide,
English and German) from the screenshots in docs/screenshots/.

Run:
    pip install -r requirements-docs.txt
    python scripts/generate_project_documents.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas as pdf_canvas
from reportlab.platypus import (
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
SCREENSHOTS = ROOT / "docs" / "screenshots"
OUTPUT = ROOT / "output" / "pdf"

REPO_URL = "https://github.com/wezdar/wind-farm-analytics_Updated"
REPO_LABEL = "github.com/wezdar/wind-farm-analytics_Updated"

PAGE_W, PAGE_H = A4
NAVY = colors.HexColor("#17324D")
BLUE = colors.HexColor("#2F6FEB")
TEAL = colors.HexColor("#1A8C83")
ORANGE = colors.HexColor("#E05D3F")
INK = colors.HexColor("#243447")
MUTED = colors.HexColor("#607080")
PALE_BLUE = colors.HexColor("#EAF2FF")
PALE_TEAL = colors.HexColor("#EAF8F5")
PALE_ORANGE = colors.HexColor("#FFF1EC")
PAPER = colors.HexColor("#F7F9FC")
LINE = colors.HexColor("#DCE3EC")

COLOR_MAP = {"teal": PALE_TEAL, "orange": PALE_ORANGE, "blue": PALE_BLUE}


# ============================================================
# Styles
# ============================================================
def build_styles():
    base = getSampleStyleSheet()
    return {
        "cover_kicker": ParagraphStyle(
            "cover_kicker", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=10, leading=13, textColor=TEAL, spaceAfter=8, tracking=1.2,
        ),
        "cover_title": ParagraphStyle(
            "cover_title", parent=base["Title"], fontName="Helvetica-Bold",
            fontSize=26, leading=30, textColor=NAVY, alignment=TA_LEFT, spaceAfter=12,
        ),
        "cover_subtitle": ParagraphStyle(
            "cover_subtitle", parent=base["Normal"], fontName="Helvetica",
            fontSize=12.5, leading=18, textColor=INK, spaceAfter=16,
        ),
        "h1": ParagraphStyle(
            "h1", parent=base["Heading1"], fontName="Helvetica-Bold",
            fontSize=19, leading=23, textColor=NAVY, spaceAfter=10,
        ),
        "h2": ParagraphStyle(
            "h2", parent=base["Heading2"], fontName="Helvetica-Bold",
            fontSize=12.5, leading=15, textColor=BLUE, spaceBefore=8, spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "body", parent=base["BodyText"], fontName="Helvetica",
            fontSize=9.3, leading=13, textColor=INK, spaceAfter=6,
        ),
        "body_small": ParagraphStyle(
            "body_small", parent=base["BodyText"], fontName="Helvetica",
            fontSize=8.2, leading=11.2, textColor=INK, spaceAfter=4,
        ),
        "bullet": ParagraphStyle(
            "bullet", parent=base["BodyText"], fontName="Helvetica",
            fontSize=9.1, leading=12.6, textColor=INK, leftIndent=12,
            firstLineIndent=-7, bulletIndent=0, spaceAfter=4,
        ),
        "caption": ParagraphStyle(
            "caption", parent=base["Normal"], fontName="Helvetica-Oblique",
            fontSize=7.5, leading=10, textColor=MUTED, alignment=TA_CENTER,
            spaceBefore=3, spaceAfter=7,
        ),
        "table_head": ParagraphStyle(
            "table_head", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=8.3, leading=10.4, textColor=colors.white,
        ),
        "table_cell": ParagraphStyle(
            "table_cell", parent=base["Normal"], fontName="Helvetica",
            fontSize=8.0, leading=10.6, textColor=INK,
        ),
        "code": ParagraphStyle(
            "code", parent=base["Code"], fontName="Courier", fontSize=8,
            leading=11, textColor=NAVY, leftIndent=8, rightIndent=8,
            spaceBefore=4, spaceAfter=5,
        ),
        "callout": ParagraphStyle(
            "callout", parent=base["BodyText"], fontName="Helvetica-Bold",
            fontSize=9.4, leading=13.3, textColor=NAVY, alignment=TA_LEFT,
        ),
        "quote": ParagraphStyle(
            "quote", parent=base["BodyText"], fontName="Helvetica-Oblique",
            fontSize=11, leading=16, textColor=NAVY, alignment=TA_CENTER,
        ),
    }


STYLES = build_styles()


def p(text: str, style: str = "body") -> Paragraph:
    return Paragraph(text, STYLES[style])


def bullet(text: str) -> Paragraph:
    return Paragraph(f"– {text}", STYLES["bullet"])


def callout(text: str, color_key: str = "teal"):
    background = COLOR_MAP[color_key]
    table = Table([[p(text, "callout")]], colWidths=[174 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), background),
        ("BOX", (0, 0), (-1, -1), 0.7, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return table


def info_table(headers, rows, widths_mm=None):
    widths = [w * mm for w in widths_mm] if widths_mm else None
    data = [[p(item, "table_head") for item in headers]]
    data.extend([[p(item, "table_cell") for item in row] for row in rows])
    table = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PAPER]),
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return table


def kpi_strip(items):
    palette = [PALE_BLUE, PALE_TEAL, PALE_ORANGE, colors.HexColor("#F2ECFF")]
    cells = [[p(value, "callout"), p(label, "body_small")] for label, value in items]
    col_width = 174 * mm / len(cells)
    data = [[Table([[c[0]], [c[1]]], colWidths=[col_width]) for c in cells]]
    table = Table(data, colWidths=[col_width] * len(cells))
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("BOX", (0, 0), (-1, -1), 0.4, LINE), ("INNERGRID", (0, 0), (-1, -1), 0.4, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]
    for index, background in enumerate(palette[: len(cells)]):
        commands.append(("BACKGROUND", (index, 0), (index, 0), background))
    table.setStyle(TableStyle(commands))
    return table


_SIZE_CACHE = {}


def _img_size(filename):
    if filename not in _SIZE_CACHE:
        with PILImage.open(SCREENSHOTS / filename) as im:
            _SIZE_CACHE[filename] = im.size
    return _SIZE_CACHE[filename]


def shot(filename, caption, width_mm=174):
    path = SCREENSHOTS / filename
    if not path.exists():
        raise FileNotFoundError(path)
    iw, ih = _img_size(filename)
    width = width_mm * mm
    height = width * ih / iw
    return KeepTogether([Image(str(path), width=width, height=height), p(caption, "caption")])


def shot_row(pairs, width_mm=85):
    """Two screenshots side by side, each with its own caption."""
    cells = []
    for filename, caption in pairs:
        iw, ih = _img_size(filename)
        width = width_mm * mm
        height = width * ih / iw
        cells.append([Image(str(SCREENSHOTS / filename), width=width, height=height), p(caption, "caption")])
    table = Table([[c[0] for c in cells], [c[1] for c in cells]],
                   colWidths=[width_mm * mm + 2] * len(cells))
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    return KeepTogether([table])


# ============================================================
# Page chrome
# ============================================================
def cover_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(PAPER)
    canvas.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    canvas.setFillColor(NAVY)
    canvas.rect(0, PAGE_H - 54 * mm, PAGE_W, 54 * mm, fill=1, stroke=0)
    canvas.setFillColor(TEAL)
    canvas.rect(0, 0, 12 * mm, PAGE_H, fill=1, stroke=0)
    canvas.setFillColor(BLUE)
    canvas.circle(PAGE_W - 23 * mm, PAGE_H - 28 * mm, 12 * mm, fill=1, stroke=0)
    canvas.setFillColor(ORANGE)
    canvas.circle(PAGE_W - 39 * mm, PAGE_H - 43 * mm, 7 * mm, fill=1, stroke=0)
    canvas.restoreState()


class HeaderFooterCanvas(pdf_canvas.Canvas):
    def __init__(self, *args, document_title: str, footer_label: str, **kwargs):
        super().__init__(*args, **kwargs)
        self.document_title = document_title
        self.footer_label = footer_label
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        for state in self._saved_page_states:
            self.__dict__.update(state)
            if self._pageNumber > 1:
                self._draw_header_footer()
            pdf_canvas.Canvas.showPage(self)
        pdf_canvas.Canvas.save(self)

    def _draw_header_footer(self):
        self.saveState()
        self.setStrokeColor(TEAL)
        self.setLineWidth(1.4)
        self.line(18 * mm, 15 * mm, PAGE_W - 18 * mm, 15 * mm)
        self.setFont("Helvetica", 7.5)
        self.setFillColor(MUTED)
        self.drawString(18 * mm, 9.5 * mm, self.footer_label)
        self.drawRightString(PAGE_W - 18 * mm, 9.5 * mm, f"Page {self._pageNumber}")
        self.restoreState()


def cover_story(kicker, title, subtitle, pitch, kpis, author_line, project_line, version_line):
    return [
        Spacer(1, 36 * mm),
        p(kicker.upper(), "cover_kicker"),
        p(title, "cover_title"),
        p(subtitle, "cover_subtitle"),
        Spacer(1, 6 * mm),
        callout(pitch, "teal"),
        Spacer(1, 9 * mm),
        kpi_strip(kpis),
        Spacer(1, 16 * mm),
        p(author_line, "h2"),
        p(project_line, "body"),
        p(version_line, "body_small"),
        p(f'<link href="{REPO_URL}" color="#2F6FEB">{REPO_LABEL}</link>', "body_small"),
        PageBreak(),
    ]


# ============================================================
# Block renderer — language-agnostic. Content dicts (below) only
# ever contain data, never reportlab objects, so EN/DE stay structurally identical.
# ============================================================
def render(blocks):
    story = []
    for b in blocks:
        kind = b[0]
        if kind == "p":
            story.append(p(b[1], b[2] if len(b) > 2 else "body"))
        elif kind == "h1":
            story.append(p(b[1], "h1"))
        elif kind == "h2":
            story.append(p(b[1], "h2"))
        elif kind == "bullet":
            story.append(bullet(b[1]))
        elif kind == "callout":
            story.append(callout(b[1], b[2] if len(b) > 2 else "teal"))
        elif kind == "table":
            story.append(info_table(b[1], b[2], b[3] if len(b) > 3 else None))
        elif kind == "kpi":
            story.append(kpi_strip(b[1]))
        elif kind == "shot":
            story.append(shot(b[1], b[2], b[3] if len(b) > 3 else 174))
        elif kind == "shot_row":
            story.append(shot_row(b[1], b[2] if len(b) > 2 else 85))
        elif kind == "spacer":
            story.append(Spacer(1, b[1] * mm))
        elif kind == "pagebreak":
            story.append(PageBreak())
        elif kind == "quote":
            story.append(p(b[1], "quote"))
        else:
            raise ValueError(f"unknown block kind: {kind}")
    return story


def build_pdf(path, doc_title, footer_label, cover_kwargs, body_blocks):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(path), pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm,
        topMargin=25 * mm, bottomMargin=20 * mm,
        title=doc_title, author="Ahmed Wezdar",
        subject="Interactive wind analytics application using offline DWD data",
    )
    story = cover_story(**cover_kwargs) + render(body_blocks)
    doc.build(
        story,
        onFirstPage=cover_page,
        onLaterPages=lambda canvas, document: None,
        canvasmaker=lambda *args, **kwargs: HeaderFooterCanvas(
            *args, document_title=doc_title, footer_label=footer_label, **kwargs
        ),
    )
    print(path)


# ============================================================
# CONTENT — imported from the language modules below.
# ============================================================
from report_content_en import REPORT_EN, RECRUITER_EN  # noqa: E402
from report_content_de import REPORT_DE, RECRUITER_DE  # noqa: E402


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)

    build_pdf(
        OUTPUT / "Advanced_Project_Report_EN.pdf",
        "Wind Farm Analytics - Advanced Project Report",
        "Ahmed Wezdar | Wind Farm Analytics",
        REPORT_EN["cover"], REPORT_EN["body"],
    )
    build_pdf(
        OUTPUT / "Advanced_Project_Report_DE.pdf",
        "Wind Farm Analytics - Ausfuehrlicher Projektbericht",
        "Ahmed Wezdar | Wind Farm Analytics",
        REPORT_DE["cover"], REPORT_DE["body"],
    )
    build_pdf(
        OUTPUT / "Recruiter_Guide_EN.pdf",
        "Wind Farm Analytics - Recruiter Guide",
        "Ahmed Wezdar | Wind Farm Analytics",
        RECRUITER_EN["cover"], RECRUITER_EN["body"],
    )
    build_pdf(
        OUTPUT / "Recruiter_Guide_DE.pdf",
        "Wind Farm Analytics - Leitfaden fuer Personaler",
        "Ahmed Wezdar | Wind Farm Analytics",
        RECRUITER_DE["cover"], RECRUITER_DE["body"],
    )


if __name__ == "__main__":
    main()
