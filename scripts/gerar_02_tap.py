#!/usr/bin/env python3
"""Gera 02_TAP_Termo_de_Abertura_Coffee_Break_A2.docx com identidade visual café/creme (IFF)."""

from pathlib import Path
import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor
from common import OUTPUT_DIR, TEAM, set_cell_margins, set_cell_shading, set_table_borders

HEX_ESPRESSO = "2A1D17"
HEX_CREAM = "F5EEE3"
HEX_LATTE = "E8DFD5"
HEX_WHITE = "FFFFFF"
HEX_BORDER_COFFEE = "C7B8A8"

RGB_ESPRESSO = RGBColor(0x2A, 0x1D, 0x17)
RGB_CREAM = RGBColor(0xF5, 0xEE, 0xE3)


def _add_labeled_paragraphs(cell, items: list[tuple[str, str]]) -> None:
    """Adiciona parágrafos com rótulo em negrito seguido de texto regular."""
    for idx, (label, body) in enumerate(items):
        p = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
        p.paragraph_format.space_before = Pt(2 if idx > 0 else 0)
        p.paragraph_format.space_after = Pt(3)
        if label:
            rl = p.add_run(label)
            rl.bold = True
            rl.font.name = "Calibri"
            rl.font.size = Pt(10.0)
            rl.font.color.rgb = RGB_ESPRESSO
        rb = p.add_run(body)
        rb.font.name = "Calibri"
        rb.font.size = Pt(9.5)
        rb.font.color.rgb = RGB_ESPRESSO


def _add_box_section(doc: docx.Document, title: str, items: list[tuple[str, str]]) -> None:
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(3)

    tbl = doc.add_table(rows=2, cols=1)
    set_table_borders(tbl, HEX_BORDER_COFFEE, "4")

    c0 = tbl.rows[0].cells[0]
    c0.width = Cm(17.59)
    set_cell_shading(c0, HEX_LATTE)
    set_cell_margins(c0, 80, 80, 120, 120)
    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_after = Pt(0)
    rt = p0.add_run(title)
    rt.bold = True
    rt.font.name = "Calibri"
    rt.font.size = Pt(10.5)
    rt.font.color.rgb = RGB_ESPRESSO

    c1 = tbl.rows[1].cells[0]
    c1.width = Cm(17.59)
    set_cell_shading(c1, HEX_WHITE)
    set_cell_margins(c1, 100, 100, 120, 120)
    _add_labeled_paragraphs(c1, items)


def _add_grid_section(doc: docx.Document, headers: list[str], rows: list[list[str]], widths_cm: list[float]) -> None:
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(3)

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    set_table_borders(tbl, HEX_BORDER_COFFEE, "4")

    for ci, h in enumerate(headers):
        c = tbl.rows[0].cells[ci]
        c.width = Cm(widths_cm[ci])
        set_cell_shading(c, HEX_LATTE)
        set_cell_margins(c, 80, 80, 110, 110)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(10.0)
        r.font.color.rgb = RGB_ESPRESSO

    for ri, row in enumerate(rows):
        bg = HEX_WHITE if ri % 2 == 0 else "FAF7F2"
        for ci, val in enumerate(row):
            c = tbl.rows[ri + 1].cells[ci]
            c.width = Cm(widths_cm[ci])
            set_cell_shading(c, bg)
            set_cell_margins(c, 75, 75, 110, 110)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGB_ESPRESSO
            if ci == 0 and "Equipe" in headers[0]:
                r.bold = True


def generate_tap_docx(output_dir: Path = OUTPUT_DIR) -> Path:
    doc = docx.Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(1.8)
    sec.bottom_margin = Cm(1.8)
    sec.left_margin = Cm(2.0)
    sec.right_margin = Cm(2.0)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(9.5)
    normal.font.color.rgb = RGB_ESPRESSO

    # Cabeçalho do Termo de Abertura (4x3)
    hdr = doc.add_table(rows=4, cols=3)
    set_table_borders(hdr, HEX_ESPRESSO, "6")

    top_specs = [
        ("Patrocinador:\n", "Instituto Federal Fluminense: Campus Bom Jesus do Itabapoana"),
        ("Código:\n", "GP 2026/02 — A2-CB"),
        ("Início: OUTUBRO 2026\n", "Término: DEZEMBRO 2026"),
    ]
    for ci, (lbl, val) in enumerate(top_specs):
        c = hdr.rows[0].cells[ci]
        c.width = Cm(5.86)
        set_cell_shading(c, HEX_CREAM)
        set_cell_margins(c, 80, 80, 110, 110)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r1 = p.add_run(lbl)
        r1.bold = True
        r1.font.name = "Calibri"
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = RGB_ESPRESSO
        r2 = p.add_run(val)
        r2.bold = ci == 2
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = RGB_ESPRESSO

    c_banner = hdr.rows[1].cells[0].merge(hdr.rows[1].cells[2])
    set_cell_shading(c_banner, HEX_ESPRESSO)
    set_cell_margins(c_banner, 120, 120, 120, 120)
    pb = c_banner.paragraphs[0]
    pb.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pb.paragraph_format.space_after = Pt(0)
    rb = pb.add_run("TERMO DE ABERTURA DO PROJETO")
    rb.bold = True
    rb.font.name = "Calibri"
    rb.font.size = Pt(14.0)
    rb.font.color.rgb = RGB_CREAM

    c_title = hdr.rows[2].cells[0].merge(hdr.rows[2].cells[2])
    set_cell_shading(c_title, HEX_WHITE)
    set_cell_margins(c_title, 90, 90, 120, 120)
    pt = c_title.paragraphs[0]
    pt.paragraph_format.space_after = Pt(0)
    rt1 = pt.add_run("Título do Projeto:   ")
    rt1.bold = True
    rt1.font.name = "Calibri"
    rt1.font.size = Pt(10.5)
    rt1.font.color.rgb = RGB_ESPRESSO
    rt2 = pt.add_run("Coffee Break — Protótipo de Aplicativo Android de Foco Gamificado para Estudantes")
    rt2.bold = True
    rt2.font.name = "Calibri"
    rt2.font.size = Pt(10.5)
    rt2.font.color.rgb = RGB_ESPRESSO

    meta_specs = [
        ("Diretor / Gerente do Projeto:\n", f"{TEAM['diretor']['short']} (Diretor & Dev Core)"),
        ("Responsável pela Solução:\n", "Equipe Coffee Break (Engenharia de Computação — IFF)"),
        ("Data:\n", "15/11/2026"),
    ]
    for ci, (lbl, val) in enumerate(meta_specs):
        c = hdr.rows[3].cells[ci]
        c.width = Cm(5.86)
        set_cell_shading(c, HEX_WHITE)
        set_cell_margins(c, 80, 80, 110, 110)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r1 = p.add_run(lbl)
        r1.bold = True
        r1.font.name = "Calibri"
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = RGB_ESPRESSO
        r2 = p.add_run(val)
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = RGB_ESPRESSO

    # 1. Justificativa
    _add_box_section(
        doc,
        "1. Justificativa",
        [
            (
                "Situação atual (Dados Nacionais + Pesquisa Própria N=14): ",
                "No cenário nacional, o estudo Consumer Pulse 2025 (Bain & Company) aponta que o brasileiro passa em média 9h13 por dia conectado (3h37 em redes sociais) e 28% desejam reduzir o tempo de tela. Para validar esse problema no contexto local (Etapa de Empatia e Teste de Conceito), a equipe aplicou um questionário próprio (RespostasPesquisa.csv, N=14, nov/2026) e constatou que 85,7% dos participantes utilizam o celular por 2h a mais de 6h diárias, 92,9% olham o aparelho durante aulas, reuniões ou estudos (nível 3 a 5) e 92,9% sentem que o celular prejudica sua produtividade.",
            ),
            (
                "Problema ou necessidade comprovada: ",
                "A pesquisa revelou que a distração não ocorre apenas por notificações externas, mas por reflexo muscular: 71,4% pegam o celular de 11 a mais de 60 vezes por dia SEM motivo específico, e 85,7% levam de 1 a mais de 15 minutos para recuperar a concentração após cada interrupção. Embora 64,3% já utilizem o 'Modo Não Perturbe' e 57,1% tentem 'deixar o celular longe' (havendo inclusive relato de trancar o aparelho na gaveta e esconder a chave), essas medidas falham porque não recompensam o foco nem tratam a checagem automática. Além disso, estudantes que trabalham relataram não poder desligar o aparelho devido a chamados urgentes de suporte/serviço.",
            ),
            (
                "Impacto e Motivação: ",
                "O projeto Coffee Break responde diretamente a essas evidências ao combinar: (1) bloqueio direcionado aos principais vilões apontados na pesquisa (Redes Sociais com 78,6% e Vídeos Curtos com 50,0%), (2) lista de exceções (whitelist) para emergências e demandas críticas de trabalho/família, (3) aviso visual anti-reflexo quando o usuário pega o aparelho sem motivo, e (4) economia reversa de atenção que transforma cada minuto longe do celular em evolução visível de uma cafeteria virtual.",
            ),
        ],
    )

    # 2. Produtos e Serviços
    _add_box_section(
        doc,
        "2. Produtos e Serviços",
        [
            (
                "Objetivo do projeto: ",
                "Desenvolver e validar, até dezembro de 2026 (fim do semestre letivo), um protótipo funcional para Android do aplicativo Coffee Break, realizando um teste piloto com no mínimo 10 estudantes do IFF durante 1 semana com a meta de alcançar 70% das sessões de foco concluídas sem interrupção.",
            ),
            (
                "Produto esperado: ",
                "Aplicativo mobile Android instalável (APK funcional construído em React Native/Expo com módulo nativo em Kotlin) contendo temporizador de foco, bloqueio/silenciamento de aplicativos distratores com lista de contatos liberados, motor de recompensas (Coffee Coins e XP) e cafeteria virtual com 3 estágios visuais de evolução.",
            ),
            (
                "Requisitos iniciais (atualizados com os aprendizados da Pesquisa de Empatia):",
                "\n• Sessões predefinidas de foco de 15 min a 2 h: Café Rápido (15 min / +15 XP), Café (25 min / +25 XP), Espresso (50 min / +50 XP), Café Longo (90 min / +90 XP) e Expediente (2 h / +120 XP);"
                "\n• Bloqueio/silenciamento com perfis rápidos para os maiores vilões da pesquisa: Redes Sociais (78,6%) e Vídeos Curtos (50,0%);"
                "\n• Lista de contatos e canais permitidos (whitelist), garantindo que chamadas de emergência, família e notificações críticas de trabalho/suporte nunca sejam bloqueadas;"
                "\n• Barreira anti-reflexo (tolerância de 5 segundos): exibe alerta gentil ('Sua cafeteria está preparando café!') caso o usuário pegue o celular por hábito inconsciente antes de encerrar a sessão;"
                "\n• Detecção de quebra de foco: caso o usuário ultrapasse o alerta e burle o bloqueio, a sessão é encerrada sem punição destrutiva, concedendo recompensa parcial proporcional ao tempo focado;"
                "\n• Conversão automática do tempo focado em XP (1 min = 1 XP) e Coffee Coins + Loja de itens e 3 estágios visuais da cafeteria;"
                "\n• Armazenamento de dados de uso exclusivamente local no aparelho (privacidade por padrão).",
            ),
            (
                "Fora do escopo (A2): ",
                "Desenvolvimento de versão para iOS (devido à exigência de autorização especial da Apple para a API de Screen Time); servidor backend em nuvem ou rede social integrada; simulação complexa de clientes autônomos e índice de satisfação; eventos sazonais, temas extras e especialização em chá; sistema de ofensivas (streaks) e metas diárias; publicação comercial na Google Play Store.",
            ),
        ],
    )

    # 3. Orçamento Estimado
    _add_box_section(
        doc,
        "3. Orçamento Estimado",
        [
            (
                "Custos conhecidos: ",
                "R$ 0,00 de desembolso financeiro direto. O projeto tem caráter acadêmico e prioriza soluções sem custo de licenciamento ou mensalidade.",
            ),
            (
                "Recursos necessários (sem custo financeiro adicional): ",
                "Computadores pessoais dos 4 integrantes da equipe; aparelhos smartphones Android próprios e dos alunos voluntários do IFF; ambientes gratuitos de desenvolvimento, pesquisa e design (Android Studio, VS Code, React Native/Expo, Figma Educacional, Google Forms, Git/GitHub e Google Workspace).",
            ),
            (
                "Esforço estimado: ",
                "Aproximadamente 160 horas-pessoa distribuídas entre os 4 membros da equipe ao longo de 10 semanas letivas (~4 horas semanais por integrante).",
            ),
        ],
    )

    # 4. Etapas Previstas do Gerenciamento do Projeto
    _add_grid_section(
        doc,
        ["4. Etapas Previstas do Gerenciamento do Projeto", "Início Previsto", "Final Previsto"],
        [
            ["1. Iniciação (Alinhamento da equipe, PMC Completo e TAP)", "06/10/2026", "15/11/2026"],
            ["2. Planejamento (EAP, Cronograma/Gantt, Riscos e Responsabilidades)", "13/10/2026", "15/11/2026"],
            ["3. Execução (Pesquisa Empatia, Design UI/UX, Desenvolvimento e Piloto)", "27/10/2026", "10/12/2026"],
            ["4. Monitoramento e Controle (Atas semanais e controle da linha de base)", "27/10/2026", "10/12/2026"],
            ["5. Encerramento (Análise das métricas SMART, documentação final e lições)", "10/12/2026", "14/12/2026"],
            ["6. Apresentação Final da A2", "14/12/2026", "15/12/2026"],
        ],
        widths_cm=[11.59, 3.0, 3.0],
    )

    # 5. Etapas Previstas do Desenvolvimento da Solução (Design Thinking)
    _add_grid_section(
        doc,
        ["5. Etapas Previstas do Desenvolvimento da Solução (Design Thinking)", "Início Previsto", "Final Previsto"],
        [
            ["1. Empatia (Pesquisa realizada N=14 sobre hábitos e distrações — Concluída)", "06/10/2026", "06/11/2026"],
            ["2. Definição (Refinamento: perfis Redes/Vídeos, Whitelist trabalho e alerta 5s)", "17/10/2026", "06/11/2026"],
            ["3. Ideação (Arquitetura de telas no Figma e design dos 3 estágios da cafeteria)", "28/10/2026", "11/11/2026"],
            ["4. Protótipo (Implementação do Modo Foco Core + Front-End/Gamificação)", "05/11/2026", "04/12/2026"],
            ["5. Teste (Validação piloto por 1 semana com 10+ alunos do IFF e ajustes)", "05/12/2026", "12/12/2026"],
        ],
        widths_cm=[11.59, 3.0, 3.0],
    )

    # 6. Equipe do Projeto
    _add_grid_section(
        doc,
        ["6. Equipe do Projeto — Integrante", "Papel e Responsabilidades no Projeto", "Contato Institucional"],
        [
            [
                TEAM["diretor"]["full"],
                "Diretor do Projeto & Desenvolvedor Core Android (Direção geral, arquitetura React Native/Kotlin, Módulo Modo Foco, bloqueio de apps, timer e banco local)",
                TEAM["diretor"]["email"],
            ],
            [
                TEAM["frontend"]["full"],
                "Desenvolvedor Front-End & Lógica de Gamificação (Implementação das telas, motor de XP/níveis, carteira de Coffee Coins, Loja de Itens e evolução da cafeteria)",
                TEAM["frontend"]["email"],
            ],
            [
                TEAM["uiux"]["full"],
                "Designer UI/UX & Ilustrador de Assets (Wireframes e protótipo navegável no Figma, Design System e ilustração dos 3 estágios visuais da cafeteria)",
                TEAM["uiux"]["email"],
            ],
            [
                TEAM["qa"]["full"],
                "Analista de QA, Pesquisa UX & Documentação (Condução da pesquisa N=14, testes do APK, condução do piloto com 10+ alunos do IFF, métricas SMART e Atas)",
                TEAM["qa"]["email"],
            ],
        ],
        widths_cm=[4.8, 8.29, 4.5],
    )

    # 7. Premissas
    _add_box_section(
        doc,
        "7. Premissas",
        [
            ("", "• Os integrantes da equipe possuem acesso a computadores e smartphones Android compatíveis para desenvolvimento e testes."),
            ("", "• As APIs nativas do sistema Android (UsageStatsManager e controle de Não Perturbe) permitem monitorar a troca de aplicativos e silenciar distrações sem necessidade de acesso root."),
            ("", "• Os 14 participantes da pesquisa inicial de empatia (e colegas da turma do IFF) constituem base engajada suficiente para garantir pelo menos 10 testadores ativos no piloto de 1 semana."),
            ("", "• Os membros da equipe participarão das reuniões semanais de acompanhamento e cumprirão a carga horária prevista no cronograma."),
        ],
    )

    # 8. Restrições
    _add_box_section(
        doc,
        "8. Restrições",
        [
            ("", "• O projeto deverá ser integralmente concluído, testado e documentado até dezembro de 2026 (término do semestre letivo)."),
            ("", "• Orçamento financeiro limitado a R$ 0,00 (proibida a contratação de serviços pagos, APIs comerciais ou servidores pagos)."),
            ("", "• O protótipo funcional da A2 será desenvolvido exclusivamente para a plataforma Android e contemplará 3 estágios visuais da cafeteria."),
            ("", "• Por diretriz de segurança e ética do produto, chamadas de emergência e canais de trabalho/família cadastrados na lista liberada nunca poderão ser bloqueados."),
            ("", "• Por requisito de privacidade, os dados de uso de tela serão armazenados apenas localmente no dispositivo do usuário."),
        ],
    )

    # 9. Riscos Iniciais Identificados
    _add_box_section(
        doc,
        "9. Riscos Iniciais Identificados",
        [
            (
                "• Risco 1 (Técnico — Crítico): ",
                f"Complexidade ou limitação nas permissões do Android para evitar que o usuário burle o bloqueio sem tornar o app invasivo. | Resposta inicial: Priorizar o módulo de Modo Foco (liderado por {TEAM['diretor']['short']}) como o primeiro entregável do cronograma (PoC técnica nas primeiras semanas).",
            ),
            (
                "• Risco 2 (Usabilidade/Adoção — Alto, evidenciado na pesquisa): ",
                "Usuários que trabalham/estagiam abandonarem o Modo Foco por medo de perder chamados urgentes de serviço. | Resposta inicial: Permitir configuração simples de Whitelist para contatos/canais de trabalho e alerta anti-reflexo de 5 segundos.",
            ),
            (
                "• Risco 3 (Técnico — Médio): ",
                "Encerramento automático do temporizador em segundo plano pelo gerenciador de bateria do Android. | Resposta inicial: Utilizar serviço em primeiro plano (Foreground Service) e cálculo baseado em timestamp persistido localmente.",
            ),
            (
                "• Risco 4 (Validação — Médio): ",
                "Desistência de voluntários durante a semana de testes no IFF. | Resposta inicial: Convidar prioritariamente os 14 respondentes da Pesquisa de Empatia + voluntários adicionais da turma.",
            ),
            (
                "• Risco 5 (Prazo/Equipe — Médio): ",
                f"Acúmulo de provas e entregas de outras disciplinas no fim do semestre. | Resposta inicial: Separar claramente o desenvolvimento Core ({TEAM['diretor']['short']}) do Front-End/Gamificação ({TEAM['frontend']['short']}) e acompanhar via Atas.",
            ),
        ],
    )

    # 10. Documentos de Referência
    _add_box_section(
        doc,
        "10. Documentos de Referência",
        [
            ("", "• Base de Dados da Pesquisa de Empatia e Teste de Conceito da Equipe: RespostasPesquisa.csv (14 respondentes, coletada entre 03/11/2026 e 06/11/2026)."),
            ("", "• Project Model Canvas (PMC Parcial da A1 e PMC Completo da A2) do projeto Coffee Break."),
            ("", f"• Apresentação de Pitch da A1 (Coffee Break — Pitch A1, {TEAM['diretor']['short']})."),
            ("", "• Pesquisa Consumer Pulse 2025 — Bain & Company (dados estatísticos sobre tempo conectado e uso de redes sociais no Brasil)."),
            ("", "• Guia PMBOK® (6ª Edição) — Project Management Institute (PMI) e metodologia Project Model Canvas (José Finocchio Júnior)."),
        ],
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "02_TAP_Termo_de_Abertura_Coffee_Break_A2.docx"
    doc.save(out_path)
    return out_path


if __name__ == "__main__":
    p = generate_tap_docx()
    print(f"Gerado: {p.name}")
