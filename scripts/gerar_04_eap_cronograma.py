#!/usr/bin/env python3
"""Gera 04_EAP_e_Cronograma_Coffee_Break_A2.docx e 04_Cronograma_Gantt_Coffee_Break_A2.xlsx."""

from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from common import (
    OUTPUT_DIR,
    TEAM,
    add_institutional_header,
    add_section_heading,
    add_styled_table,
    create_standard_doc,
)


def generate_eap_docx(output_dir: Path = OUTPUT_DIR) -> Path:
    doc = create_standard_doc()
    add_institutional_header(
        doc,
        doc_title="ESTRUTURA ANALÍTICA DO PROJETO (EAP / WBS) E CRONOGRAMA",
        doc_code="GP-A2-EAP-04",
        doc_version="1.2",
        doc_date="17/11/2026",
    )

    add_section_heading(doc, "1. Estrutura Analítica do Projeto (Decomposição em 3 Níveis)")
    doc.add_paragraph(
        "A Estrutura Analítica do Projeto (EAP) decompõe o escopo do aplicativo Coffee Break em pacotes "
        "de trabalho verificáveis, atribuídos aos quatro integrantes conforme suas responsabilidades técnicas."
    )

    breno = TEAM["diretor"]["short"]
    pablo = TEAM["frontend"]["short"]
    bernardo = TEAM["uiux"]["short"]
    joao = TEAM["qa"]["short"]

    headers = [
        "Código EAP",
        "Pacote de Trabalho / Entrega",
        "Responsável Principal",
        "Período (Semanas)",
        "Critério de Aceite / Entrega",
    ]
    rows = [
        ["1.0", "INICIAÇÃO E CONCEPÇÃO", breno, "S1 a S3", "Fase 1 concluída"],
        ["1.1", "Elaboração do PMC Parcial/Completo e Pitch", "Todos", "S1", "PMC aprovado"],
        ["1.2", "Termo de Abertura (TAP) e Atas de Reunião", f"{breno} / {joao}", "S1 a S3", "TAP e 3 Atas assinadas"],
        ["1.3", "Pesquisa Empírica de Hábitos (n = 14) e Análise", f"{joao} / Todos", "S3", "Base CSV analisada"],
        ["2.0", "PLANEJAMENTO E DESIGN (UI/UX)", f"{bernardo} / {breno}", "S2 a S4", "Fase 2 concluída"],
        ["2.1", "EAP, Dicionário da EAP e Cronograma Gantt", f"{breno} / {joao}", "S2 a S3", "Planilha e documento EAP"],
        ["2.2", "Design Thinking (Empatia, Definição, Ideação e Wireframes)", f"{breno} / {bernardo}", "S3 a S4", "Documento DT e 5 Wireframes"],
        ["2.3", "Protótipo Visual das 5 Telas no Figma e Assets", bernardo, "S3 a S4", "Telas e componentes visuais"],
        ["3.0", "DESENVOLVIMENTO CORE ANDROID", breno, "S4 a S6", "Núcleo técnico funcional"],
        ["3.1", "Arquitetura do Projeto Android e Banco Local (Room/SQLite)", breno, "S4", "Esquema de dados criado"],
        ["3.2", "Serviço de Monitoramento (UsageStatsManager) e Bloqueio", breno, "S5 a S6", "Bloqueio ativo por pacote"],
        ["3.3", "Janela de Tolerância de 5s e Lista de Exceções (Whitelist)", breno, "S6", "Regra de 5s e Whitelist testadas"],
        ["4.0", "FRONT-END E LÓGICA DE GAMIFICAÇÃO", pablo, "S4 a S7", "Camada de gamificação pronta"],
        ["4.1", "Implementação da Interface de Temporizador e Quick Chips", pablo, "S4 a S5", "Tela inicial e seleção de categorias"],
        ["4.2", "Sistema de Pontuação (Grãos/Moedas) e Evolução da Cafeteria", f"{pablo} / {bernardo}", "S5 a S6", "Progressão de níveis operante"],
        ["4.3", "Modo Pausa Cronometrada e Tela de Histórico Semanal", f"{pablo} / {breno}", "S6 a S7", "Gráfico semanal integrado"],
        ["5.0", "TESTES, VALIDAÇÃO E ENCERRAMENTO (A2)", f"{joao} / {breno}", "S7 a S8", "Entrega Final A2"],
        ["5.1", "Execução do Teste de Conceito e Testes Funcionais em Aparelhos", f"{joao} / Todos", "S7", "Relatório de testes preenchido"],
        ["5.2", "Correção de Bugs e Consolidação da Apresentação Final A2", f"{breno} / Todos", "S8", "Pacote A2 entregue em 07/12/2026"],
    ]

    tbl = add_styled_table(doc, headers, rows, col_widths_cm=[1.9, 6.2, 3.3, 2.2, 3.49])
    # Destaca em negrito as linhas-resumo de nível 1 (.0)
    for ri, row in enumerate(rows):
        if row[0].endswith(".0"):
            for cell in tbl.rows[ri + 1].cells:
                for run in cell.paragraphs[0].runs:
                    run.bold = True

    add_section_heading(doc, "2. Cronograma Físico por Semana (Outubro a Dezembro de 2026)")
    doc.add_paragraph(
        "O calendário do projeto compreende 8 semanas letivas, iniciando em 19/10/2026 (Semana 1) e "
        "encerrando em 07/12/2026 (Semana 8). O detalhamento em formato de gráfico de Gantt encontra-se "
        "na planilha 04_Cronograma_Gantt_Coffee_Break_A2.xlsx."
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "04_EAP_e_Cronograma_Coffee_Break_A2.docx"
    doc.save(out_path)
    return out_path


def generate_gantt_xlsx(output_dir: Path = OUTPUT_DIR) -> Path:
    wb = openpyxl.Workbook()

    breno = TEAM["diretor"]["short"]
    pablo = TEAM["frontend"]["short"]
    bernardo = TEAM["uiux"]["short"]
    joao = TEAM["qa"]["short"]

    fill_title = PatternFill("solid", fgColor="1F2937")
    fill_header = PatternFill("solid", fgColor="374151")
    fill_alt = PatternFill("solid", fgColor="F3F4F6")
    fill_done = PatternFill("solid", fgColor="2E5B88")
    fill_plan = PatternFill("solid", fgColor="6B7280")

    font_title = Font(name="Arial", size=12, bold=True, color="FFFFFF")
    font_header = Font(name="Arial", size=9.5, bold=True, color="FFFFFF")
    font_body = Font(name="Arial", size=9.5, color="111827")
    font_bar = Font(name="Arial", size=9.5, bold=True, color="FFFFFF")

    thin = Side(border_style="thin", color="D1D5DB")
    border_all = Border(left=thin, right=thin, top=thin, bottom=thin)

    # Aba 1: Cronograma e Gantt
    ws1 = wb.active
    ws1.title = "Cronograma e Gantt"
    ws1.merge_cells("A1:N1")
    ws1["A1"] = "PROJETO COFFEE BREAK (A2) — CRONOGRAMA FÍSICO E GRÁFICO DE GANTT (2026/2)"
    ws1["A1"].fill = fill_title
    ws1["A1"].font = font_title
    ws1["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[1].height = 26

    headers_gantt = [
        "Cód. EAP",
        "Atividade / Pacote de Trabalho",
        "Responsável",
        "Início",
        "Término",
        "Status",
        "S1 (19/10)",
        "S2 (26/10)",
        "S3 (02/11)",
        "S4 (09/11)",
        "S5 (16/11)",
        "S6 (23/11)",
        "S7 (30/11)",
        "S8 (07/12)",
    ]
    ws1.row_dimensions[2].height = 22
    for ci, h in enumerate(headers_gantt, start=1):
        cell = ws1.cell(2, ci, h)
        cell.fill = fill_header
        cell.font = font_header
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border_all

    tasks = [
        ("1.1", "Elaboração do PMC e definição inicial do projeto", breno, "19/10", "25/10", "Concluído", [1]),
        ("1.2", "Termo de Abertura (TAP) e Ata de Kick-off (#01)", breno, "19/10", "26/10", "Concluído", [1, 2]),
        ("1.3", "Pesquisa empírica de hábitos (n = 14) e análise estatística", f"{joao} / Todos", "02/11", "06/11", "Concluído", [3]),
        ("2.1", "EAP, Dicionário da EAP e Cronograma Gantt", f"{breno} / {joao}", "26/10", "06/11", "Concluído", [2, 3]),
        ("2.2", "Design Thinking (Empatia, Definição, Ideação e Wireframes)", f"{breno} / {bernardo}", "03/11", "17/11", "Concluído", [3, 4, 5]),
        ("2.3", "Protótipo Visual no Figma e ativos gráficos da cafeteria", bernardo, "09/11", "20/11", "Em andamento", [4, 5]),
        ("3.1", "Configuração do projeto Android e banco SQLite/Room", breno, "09/11", "16/11", "Concluído", [4]),
        ("3.2", "Serviço de monitoramento (UsageStatsManager) e bloqueio", breno, "16/11", "25/11", "Em andamento", [5, 6]),
        ("3.3", "Janela de tolerância de 5s e Lista de Exceções (Whitelist)", breno, "20/11", "27/11", "Planejado", [5, 6]),
        ("4.1", "Interface do Temporizador e seletores rápidos (Quick Chips)", pablo, "09/11", "20/11", "Em andamento", [4, 5]),
        ("4.2", "Lógica de moedas/grãos e evolução visual da cafeteria", pablo, "16/11", "28/11", "Planejado", [5, 6]),
        ("4.3", "Modo Pausa e painel de histórico semanal", f"{pablo} / {breno}", "23/11", "02/12", "Planejado", [6, 7]),
        ("5.1", "Aplicação do Teste de Conceito e testes funcionais (QA)", f"{joao} / Todos", "25/11", "03/12", "Planejado", [6, 7]),
        ("5.2", "Ajustes finais e apresentação da Avaliação A2", "Todos os integrantes", "01/12", "07/12", "Planejado", [7, 8]),
    ]

    for idx, (code, desc, resp, start, end, status, weeks) in enumerate(tasks):
        r = idx + 3
        ws1.row_dimensions[r].height = 20
        is_alt = idx % 2 == 1
        meta = [code, desc, resp, start, end, status]
        for ci, val in enumerate(meta, start=1):
            c = ws1.cell(r, ci, val)
            c.font = font_body
            c.border = border_all
            if is_alt:
                c.fill = fill_alt
            c.alignment = Alignment(
                horizontal="left" if ci in (2, 3) else "center",
                vertical="center",
            )
        for w in range(1, 9):
            ci = 6 + w
            c = ws1.cell(r, ci)
            c.border = border_all
            c.alignment = Alignment(horizontal="center", vertical="center")
            if w in weeks:
                c.value = "X"
                c.font = font_bar
                c.fill = fill_done if status == "Concluído" else fill_plan
            elif is_alt:
                c.fill = fill_alt

    col_widths_1 = {
        "A": 10.0,
        "B": 46.0,
        "C": 26.0,
        "D": 10.0,
        "E": 10.0,
        "F": 14.0,
        "G": 11.0,
        "H": 11.0,
        "I": 11.0,
        "J": 11.0,
        "K": 11.0,
        "L": 11.0,
        "M": 11.0,
        "N": 11.0,
    }
    for col, w in col_widths_1.items():
        ws1.column_dimensions[col].width = w

    # Aba 2: Dados Pesquisa (n=14)
    ws2 = wb.create_sheet("Dados Pesquisa (n=14)")
    ws2.merge_cells("A1:D1")
    ws2["A1"] = "CONSOLIDAÇÃO ESTATÍSTICA DA PESQUISA EMPÍRICA (RespostasPesquisa.csv, n = 14)"
    ws2["A1"].fill = fill_title
    ws2["A1"].font = font_title
    ws2["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[1].height = 25

    headers_s2 = [
        "Variável Pesquisada (03/11 a 06/11/2026)",
        "Distribuição Observada (n = 14)",
        "Percentual Principal",
        "Requisito Técnico Derivado",
    ]
    ws2.row_dimensions[2].height = 22
    for ci, h in enumerate(headers_s2, start=1):
        c = ws2.cell(2, ci, h)
        c.fill = fill_header
        c.font = font_header
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = border_all

    survey_rows = [
        [
            "Tempo médio diário de uso do smartphone",
            "2h a 4h (6); 4h a 6h (4); Mais de 6h (2); Menos de 2h (2)",
            "85,7% usam de 2h a >6h/dia",
            "Justifica necessidade de controle de tempo ativo",
        ],
        [
            "Acionamento do aparelho sem motivo específico",
            "11 a 30x (6); 31 a 60x (3); >60x (1); Até 10x (4)",
            "71,4% pegam de 11 a >60x/dia",
            "RF04: Janela de tolerância de 5s contra reflexo",
        ],
        [
            "Primeira ação ao acordar",
            "Olho o celular (6); Olho e-mail/chamados (1); Levanto da cama (7)",
            "50,0% checam imediatamente",
            "Indicador de dependência de verificação matinal",
        ],
        [
            "Categorias de aplicativos mais distratores",
            "Redes Sociais (11); Vídeos Curtos (7); Mensagens (5); Streaming (3); Jogos (2)",
            "78,6% Redes Sociais / 50% Vídeos",
            "RF02: Atalhos rápidos de bloqueio por categoria",
        ],
        [
            "Frequência de uso em aulas, reuniões ou estudos",
            "Nota 5 (3); Nota 4 (2); Nota 3 (8); Nota 2 (1)",
            "92,9% níveis 3 a 5 (Média 3,50)",
            "Validação do problema no contexto acadêmico",
        ],
        [
            "Tempo necessário para retomar a concentração",
            "1 a 5 min (7); 5 a 15 min (4); >15 min (1); <1 min (2)",
            "85,7% levam de 1 a >15 min",
            "Métrica de tempo cognitivo economizado no histórico",
        ],
        [
            "Percepção de prejuízo na produtividade",
            "Nota 5 (5); Nota 4 (3); Nota 3 (5); Nota 1 (1)",
            "92,9% níveis 3 a 5 (Média 3,79)",
            "Validação do impacto direto no desempenho",
        ],
        [
            "Medidas prévias já tentadas pelos respondentes",
            "Não Perturbe (9); Deixar longe (8); Desativar notif. (7); Trancar na gaveta (1)",
            "64,3% já usam Não Perturbe",
            "RF03 (Whitelist Suporte) e RF05 (Gamificação)",
        ],
    ]

    for idx, rdata in enumerate(survey_rows):
        r = idx + 3
        ws2.row_dimensions[r].height = 22
        is_alt = idx % 2 == 1
        for ci, val in enumerate(rdata, start=1):
            c = ws2.cell(r, ci, val)
            c.font = font_body
            c.border = border_all
            if is_alt:
                c.fill = fill_alt
            c.alignment = Alignment(horizontal="left" if ci != 3 else "center", vertical="center")

    for col, w in {"A": 38.0, "B": 48.0, "C": 26.0, "D": 42.0}.items():
        ws2.column_dimensions[col].width = w

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "04_Cronograma_Gantt_Coffee_Break_A2.xlsx"
    wb.save(out_path)
    return out_path


if __name__ == "__main__":
    p1 = generate_eap_docx()
    p2 = generate_gantt_xlsx()
    print(f"Gerados: {p1.name}, {p2.name}")
