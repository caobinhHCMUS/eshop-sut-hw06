"""Render the final HW06 Markdown reports to PDF using ReportLab."""

from __future__ import annotations

import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    LongTable,
    PageBreak,
    PageTemplate,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[2]
REPORTS = (
    ROOT / "HW6" / "docs" / "23120216_HW06_Report.md",
    ROOT / "HW6" / "docs" / "AI_Audit_Report.md",
    ROOT / "HW6" / "docs" / "AI_Critique.md",
)
FONT_REGULAR = Path(r"C:\Windows\Fonts\arial.ttf")
FONT_BOLD = Path(r"C:\Windows\Fonts\arialbd.ttf")


def register_fonts() -> None:
    if not FONT_REGULAR.is_file() or not FONT_BOLD.is_file():
        raise FileNotFoundError("Arial Unicode-capable fonts were not found.")
    pdfmetrics.registerFont(TTFont("HWArial", str(FONT_REGULAR)))
    pdfmetrics.registerFont(TTFont("HWArial-Bold", str(FONT_BOLD)))
    pdfmetrics.registerFontFamily(
        "HWArial",
        normal="HWArial",
        bold="HWArial-Bold",
        italic="HWArial",
        boldItalic="HWArial-Bold",
    )


def inline_markup(text: str, source_dir: Path) -> str:
    replacements: dict[str, str] = {}

    def save_markup(markup: str) -> str:
        token = f"HWPLACEHOLDER{len(replacements)}TOKEN"
        replacements[token] = markup
        return token

    def image_replacement(match: re.Match[str]) -> str:
        alt, relative_path = match.groups()
        image_path = (source_dir / relative_path).resolve()
        if not image_path.is_file():
            raise FileNotFoundError(
                f"Broken Markdown image reference: {relative_path} from {source_dir}"
            )
        return save_markup(
            f'<font color="#555555">[Image: {html.escape(alt)}]</font>'
        )

    def link_replacement(match: re.Match[str]) -> str:
        label, url = match.groups()
        return save_markup(
            f'<link href="{html.escape(url, quote=True)}" color="#0563C1">'
            f"{html.escape(label)}</link>"
        )

    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", image_replacement, text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link_replacement, text)

    def code_replacement(match: re.Match[str]) -> str:
        return save_markup(
            f'<font name="HWArial">{html.escape(match.group(1))}</font>'
        )

    text = re.sub(r"`([^`]+)`", code_replacement, text)
    text = re.sub(
        r"\*\*(.+?)\*\*",
        lambda match: save_markup(f"<b>{html.escape(match.group(1))}</b>"),
        text,
    )
    text = re.sub(
        r"(?<!\*)\*([^*]+)\*(?!\*)",
        lambda match: save_markup(f"<i>{html.escape(match.group(1))}</i>"),
        text,
    )
    text = html.escape(text)
    for token, markup in replacements.items():
        text = text.replace(token, markup)
    text = re.sub(r"  \n|<br\s*/?>", "<br/>", text, flags=re.IGNORECASE)
    return text


def is_table_separator(line: str) -> bool:
    cells = line.strip().strip("|").split("|")
    return bool(cells) and all(
        re.fullmatch(r"\s*:?-{3,}:?\s*", cell) for cell in cells
    )


def table_column_widths(rows: list[list[str]], available_width: float) -> list[float]:
    column_count = len(rows[0])
    max_lengths = []
    for column in range(column_count):
        length = max(
            (len(re.sub(r"[`*_]", "", row[column])) for row in rows[:30]),
            default=10,
        )
        max_lengths.append(max(length, 8) ** 0.55)
    weight_total = sum(max_lengths)
    return [available_width * weight / weight_total for weight in max_lengths]


def parse_markdown(path: Path, styles: dict[str, ParagraphStyle], page_width: float):
    lines = path.read_text(encoding="utf-8").splitlines()
    story = []
    index = 0
    source_dir = path.parent
    table_style = TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "HWArial-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 6.5),
            ("LEADING", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#B7C9D6")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F3F6F8")]),
        ]
    )

    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if not stripped:
            index += 1
            continue

        if stripped.startswith("```"):
            index += 1
            code_lines = []
            while index < len(lines) and not lines[index].strip().startswith("```"):
                code_lines.append(html.escape(lines[index]))
                index += 1
            story.append(
                Paragraph(
                    "<br/>".join(code_lines),
                    styles["Code"],
                )
            )
            story.append(Spacer(1, 6))
            index += 1
            continue

        if stripped.startswith("|"):
            raw_rows = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                row_line = lines[index].strip()
                if not is_table_separator(row_line):
                    raw_rows.append(
                        [cell.strip() for cell in row_line.strip("|").split("|")]
                    )
                index += 1
            if raw_rows:
                column_count = len(raw_rows[0])
                if any(len(row) != column_count for row in raw_rows):
                    raise ValueError(f"Inconsistent Markdown table in {path}")
                data = [
                    [
                        Paragraph(inline_markup(cell, source_dir), styles["TableCell"])
                        for cell in row
                    ]
                    for row in raw_rows
                ]
                table = LongTable(
                    data,
                    colWidths=table_column_widths(raw_rows, page_width),
                    repeatRows=1,
                    hAlign="LEFT",
                )
                table.setStyle(table_style)
                story.extend([table, Spacer(1, 8)])
            continue

        heading = re.match(r"^(#{1,6})\s+(.+)$", stripped)
        if heading:
            level = len(heading.group(1))
            style = styles[f"Heading{min(level, 3)}"]
            story.append(Paragraph(inline_markup(heading.group(2), source_dir), style))
            index += 1
            continue

        if re.fullmatch(r"[-*_]{3,}", stripped):
            story.append(Spacer(1, 6))
            index += 1
            continue

        bullet = re.match(r"^[-*+]\s+(.+)$", stripped)
        numbered = re.match(r"^\d+[.)]\s+(.+)$", stripped)
        if bullet or numbered:
            content = (bullet or numbered).group(1)
            story.append(
                Paragraph(
                    f"&bull;&nbsp;&nbsp;{inline_markup(content, source_dir)}",
                    styles["List"],
                )
            )
            index += 1
            continue

        if stripped.startswith(">"):
            content = stripped.lstrip("> ").strip()
            story.append(
                Paragraph(inline_markup(content, source_dir), styles["Quote"])
            )
            index += 1
            continue

        paragraph_lines = [stripped]
        index += 1
        while index < len(lines):
            next_line = lines[index].strip()
            if (
                not next_line
                or next_line.startswith("#")
                or next_line.startswith("|")
                or next_line.startswith("```")
                or re.match(r"^[-*+]\s+", next_line)
                or re.match(r"^\d+[.)]\s+", next_line)
                or next_line.startswith(">")
            ):
                break
            paragraph_lines.append(next_line)
            index += 1
        content = " ".join(paragraph_lines)
        story.append(Paragraph(inline_markup(content, source_dir), styles["Body"]))
        story.append(Spacer(1, 5))

    return story


def build_pdf(source: Path) -> Path:
    output = source.with_suffix(".pdf")
    page_size = landscape(A3)
    document = SimpleDocTemplate(
        str(output),
        pagesize=page_size,
        rightMargin=34,
        leftMargin=34,
        topMargin=36,
        bottomMargin=34,
        title=source.stem,
        author="HW06 API Testing",
    )
    available_width = page_size[0] - document.leftMargin - document.rightMargin
    defaults = getSampleStyleSheet()
    styles = {
        "Body": ParagraphStyle(
            "HWBody",
            parent=defaults["BodyText"],
            fontName="HWArial",
            fontSize=9,
            leading=12,
            spaceAfter=2,
            alignment=TA_LEFT,
            wordWrap="CJK",
        ),
        "List": ParagraphStyle(
            "HWList",
            parent=defaults["BodyText"],
            fontName="HWArial",
            fontSize=8.5,
            leading=11,
            leftIndent=12,
            firstLineIndent=-8,
            spaceAfter=2,
            wordWrap="CJK",
        ),
        "Quote": ParagraphStyle(
            "HWQuote",
            parent=defaults["BodyText"],
            fontName="HWArial",
            fontSize=8,
            leading=10,
            leftIndent=14,
            textColor=colors.HexColor("#444444"),
            backColor=colors.HexColor("#F3F6F8"),
            borderPadding=5,
            wordWrap="CJK",
        ),
        "Code": ParagraphStyle(
            "HWCode",
            parent=defaults["Code"],
            fontName="HWArial",
            fontSize=7,
            leading=9,
            backColor=colors.HexColor("#F1F1F1"),
            borderPadding=5,
            wordWrap="CJK",
        ),
        "TableCell": ParagraphStyle(
            "HWTableCell",
            fontName="HWArial",
            fontSize=6.5,
            leading=8,
            wordWrap="CJK",
        ),
        "Heading1": ParagraphStyle(
            "HWHeading1",
            fontName="HWArial-Bold",
            fontSize=19,
            leading=23,
            textColor=colors.HexColor("#17365D"),
            spaceBefore=8,
            spaceAfter=8,
        ),
        "Heading2": ParagraphStyle(
            "HWHeading2",
            fontName="HWArial-Bold",
            fontSize=14,
            leading=18,
            textColor=colors.HexColor("#1F4E78"),
            spaceBefore=7,
            spaceAfter=6,
        ),
        "Heading3": ParagraphStyle(
            "HWHeading3",
            fontName="HWArial-Bold",
            fontSize=11,
            leading=14,
            spaceBefore=6,
            spaceAfter=4,
        ),
    }

    def footer(canvas, _document):
        canvas.saveState()
        canvas.setFont("HWArial", 7)
        canvas.setFillColor(colors.HexColor("#666666"))
        canvas.drawString(34, 18, source.name)
        canvas.drawRightString(page_size[0] - 34, 18, f"Page {document.page}")
        canvas.restoreState()

    story = parse_markdown(source, styles, available_width)
    document.build(story, onFirstPage=footer, onLaterPages=footer)
    return output


def main() -> None:
    register_fonts()
    for source in REPORTS:
        if not source.is_file():
            raise FileNotFoundError(source)
        output = build_pdf(source)
        print(f"Created {output} ({output.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
