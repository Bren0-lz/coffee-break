"""Constantes do projeto Coffee Break (A2) e utilitários compartilhados de formatação DOCX."""

from pathlib import Path
import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "docs" / "entregas-a2"
CSV_PATH = DATA_DIR / "RespostasPesquisa.csv"

# Equipe oficial do projeto (Bacharelado em Engenharia de Computação — IFF)
TEAM = {
    "diretor": {
        "short": "Breno Luiz",
        "full": "Breno Luiz Silva do Carmo",
        "role": "Diretor do Projeto e Desenvolvedor Core Android",
        "email": "breno.luiz@gsuite.iff.edu.br",
    },
    "frontend": {
        "short": "Pablo Fernandes",
        "full": "Pablo Fernandes de Oliveira Amorim",
        "role": "Desenvolvedor Front-End e Lógica de Gamificação",
        "email": "pablo.amorim@gsuite.iff.edu.br",
    },
    "uiux": {
        "short": "Bernardo Ferreira",
        "full": "Bernardo Ferreira Laviola Branco",
        "role": "Designer de UI/UX e Ilustrador de Assets",
        "email": "ferreira.bernardo@gsuite.iff.edu.br",
    },
    "qa": {
        "short": "João Victor",
        "full": "João Victor de Azevedo Coqui",
        "role": "Analista de Qualidade (QA), Pesquisa UX e Documentação",
        "email": "azevedo.coqui@gsuite.iff.edu.br",
    },
}

# Paleta institucional padrão dos documentos técnicos (01, 03, 04, 06)
HEX_DARK = "1F2937"
HEX_SUB = "374151"
HEX_LIGHT = "F3F4F6"
HEX_ALT = "F9FAFB"
HEX_WHITE = "FFFFFF"
HEX_BORDER = "D1D5DB"

RGB_DARK = RGBColor(0x1F, 0x29, 0x37)
RGB_SUB = RGBColor(0x37, 0x41, 0x51)
RGB_WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def create_standard_doc() -> docx.Document:
    """Cria um documento Word em retrato (Carta/A4 padrão) com estilo base Arial 10.5pt."""
    doc = docx.Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(2.5)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.0)

    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0x11, 0x18, 0x27)
    return doc


def set_cell_shading(cell, fill_hex: str) -> None:
    """Define a cor de fundo (shading) de uma célula Word."""
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140) -> None:
    """Define espaçamento interno (padding em dxa) de uma célula Word."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color_hex: str = HEX_BORDER, sz: str = "4") -> None:
    """Aplica bordas simples uniformes à tabela."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f"""
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>
            <w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>
            <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>
            <w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>
            <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>
            <w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>
        </w:tblBorders>
        """
    )
    tblPr.append(borders)


def add_institutional_header(
    doc: docx.Document,
    doc_title: str,
    doc_code: str,
    doc_version: str = "1.2",
    doc_date: str = "17/11/2026",
) -> None:
    """Adiciona o cabeçalho institucional de 3 linhas usado nos documentos técnicos da A2."""
    tbl = doc.add_table(rows=3, cols=2)
    tbl.style = "Table Grid"
    set_table_borders(tbl, HEX_DARK, "6")

    # Linha 0
    c00, c01 = tbl.rows[0].cells
    set_cell_shading(c00, HEX_LIGHT)
    set_cell_shading(c01, HEX_LIGHT)
    set_cell_margins(c00, 90, 90, 140, 140)
    set_cell_margins(c01, 90, 90, 140, 140)

    p00 = c00.paragraphs[0]
    r = p00.add_run("BACHARELADO EM ENGENHARIA DE COMPUTAÇÃO\n")
    r.bold = True
    r.font.name = "Arial"
    r.font.size = Pt(9.0)
    r.font.color.rgb = RGB_DARK
    r2 = p00.add_run("Disciplina: Gestão de Projetos (Semestre 2026/2)")
    r2.font.name = "Arial"
    r2.font.size = Pt(9.0)
    r2.font.color.rgb = RGB_SUB

    p01 = c01.paragraphs[0]
    p01.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p01.add_run(f"Código: {doc_code}\n")
    r.bold = True
    r.font.name = "Arial"
    r.font.size = Pt(9.0)
    r.font.color.rgb = RGB_DARK
    r2 = p01.add_run(f"Versão: {doc_version} | Data: {doc_date}")
    r2.font.name = "Arial"
    r2.font.size = Pt(9.0)
    r2.font.color.rgb = RGB_SUB

    # Linha 1 (mesclada)
    c10 = tbl.rows[1].cells[0].merge(tbl.rows[1].cells[1])
    set_cell_shading(c10, HEX_DARK)
    set_cell_margins(c10, 120, 120, 140, 140)
    p10 = c10.paragraphs[0]
    p10.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rt = p10.add_run(f"DOCUMENTO: {doc_title}")
    rt.bold = True
    rt.font.name = "Arial"
    rt.font.size = Pt(11.5)
    rt.font.color.rgb = RGB_WHITE

    # Linha 2
    c20, c21 = tbl.rows[2].cells
    set_cell_shading(c20, HEX_LIGHT)
    set_cell_shading(c21, HEX_LIGHT)
    set_cell_margins(c20, 90, 90, 140, 140)
    set_cell_margins(c21, 90, 90, 140, 140)

    p20 = c20.paragraphs[0]
    r = p20.add_run("Projeto: ")
    r.bold = True
    r.font.name = "Arial"
    r.font.size = Pt(9.5)
    r2 = p20.add_run("Coffee Break (Aplicativo Mobile de Gestão de Tempo)")
    r2.font.name = "Arial"
    r2.font.size = Pt(9.5)

    p21 = c21.paragraphs[0]
    p21.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p21.add_run("Diretor e Dev Core: ")
    r.bold = True
    r.font.name = "Arial"
    r.font.size = Pt(9.5)
    r2 = p21.add_run(TEAM["diretor"]["short"])
    r2.font.name = "Arial"
    r2.font.size = Pt(9.5)


def add_section_heading(doc: docx.Document, text: str) -> None:
    """Adiciona título de seção principal em Arial 12pt negrito."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Arial"
    r.font.size = Pt(12)
    r.font.color.rgb = RGB_DARK


def add_subsection_heading(doc: docx.Document, text: str) -> None:
    """Adiciona subtítulo em Arial 10.5pt negrito."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Arial"
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGB_SUB


def add_styled_table(
    doc: docx.Document,
    headers: list[str],
    rows: list[list[str]],
    col_widths_cm: list[float] | None = None,
    bold_first_col: bool = False,
) -> docx.table.Table:
    """Cria tabela padronizada com cabeçalho escuro (#1F2937) e linhas zebradas (#F9FAFB / #FFFFFF)."""
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.style = "Table Grid"
    set_table_borders(tbl, HEX_BORDER, "4")

    for ci, h_text in enumerate(headers):
        cell = tbl.rows[0].cells[ci]
        set_cell_shading(cell, HEX_DARK)
        set_cell_margins(cell, 100, 100, 120, 120)
        if col_widths_cm:
            cell.width = Cm(col_widths_cm[ci])
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.bold = True
        r.font.name = "Arial"
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGB_WHITE

    for ri, row_data in enumerate(rows):
        bg = HEX_ALT if ri % 2 == 0 else HEX_WHITE
        for ci, val in enumerate(row_data):
            cell = tbl.rows[ri + 1].cells[ci]
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 90, 90, 120, 120)
            if col_widths_cm:
                cell.width = Cm(col_widths_cm[ci])
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Arial"
            r.font.size = Pt(9.5)
            if bold_first_col and ci == 0:
                r.bold = True

    return tbl
