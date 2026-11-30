#!/usr/bin/env python3
"""Gera 05_Apresentacao_A2_Coffee_Break.pptx (5 slides 16:9 widescreen)."""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt
from common import OUTPUT_DIR, TEAM

C_DARK = RGBColor(0x1F, 0x29, 0x37)
C_BLUE = RGBColor(0x1E, 0x40, 0x6E)
C_BG = RGBColor(0xF9, 0xFA, 0xFB)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_BORDER = RGBColor(0xD1, 0xD5, 0xDB)
C_GRAY_LIGHT = RGBColor(0xE5, 0xE7, 0xEB)
C_GRAY_SUB = RGBColor(0xD1, 0xD5, 0xDB)
C_GRAY_MUTED = RGBColor(0x9C, 0xA3, 0xAF)


def _add_rect(slide, x, y, w, h, fill_rgb, border_rgb=None):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
    if border_rgb:
        sh.line.color.rgb = border_rgb
        sh.line.width = Pt(1.0)
    else:
        sh.line.fill.background()
    return sh


def _add_slide_shell(prs, blank_layout, title: str, subtitle: str):
    slide = prs.slides.add_slide(blank_layout)
    _add_rect(slide, 0, 0, 13.333, 7.5, C_BG)
    _add_rect(slide, 0, 0, 13.333, 1.15, C_DARK)

    tb = slide.shapes.add_textbox(Inches(0.60), Inches(0.18), Inches(12.10), Inches(0.85))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.name = "Arial"
    p0.font.size = Pt(22)
    p0.font.bold = True
    p0.font.color.rgb = C_WHITE

    p1 = tf.add_paragraph()
    p1.text = subtitle
    p1.font.name = "Arial"
    p1.font.size = Pt(11.5)
    p1.font.color.rgb = C_GRAY_SUB
    return slide


def _add_card(slide, x, y, w, h, card_title: str, bullets: list[str]):
    _add_rect(slide, x, y, w, h, C_WHITE, border_rgb=C_BORDER)
    tb = slide.shapes.add_textbox(Inches(x + 0.18), Inches(y + 0.14), Inches(w - 0.36), Inches(h - 0.28))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.text = card_title
    p0.font.name = "Arial"
    p0.font.size = Pt(14)
    p0.font.bold = True
    p0.font.color.rgb = C_BLUE
    p0.space_after = Pt(8)

    for b in bullets:
        p = tf.add_paragraph()
        p.text = f"• {b}"
        p.font.name = "Arial"
        p.font.size = Pt(11.5)
        p.font.color.rgb = C_DARK
        p.space_after = Pt(6)


def generate_pptx(output_dir: Path = OUTPUT_DIR) -> Path:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    breno = TEAM["diretor"]
    pablo = TEAM["frontend"]
    bernardo = TEAM["uiux"]
    joao = TEAM["qa"]

    # Slide 1: Capa
    s1 = prs.slides.add_slide(blank)
    _add_rect(s1, 0, 0, 13.333, 7.5, C_DARK)
    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.3), Inches(4.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "BACHARELADO EM ENGENHARIA DE COMPUTAÇÃO — GESTÃO DE PROJETOS (A2)"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_GRAY_MUTED
    p.space_after = Pt(12)

    p = tf1.add_paragraph()
    p.text = "PROJETO COFFEE BREAK"
    p.font.name = "Arial"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = C_WHITE
    p.space_after = Pt(10)

    p = tf1.add_paragraph()
    p.text = "Planejamento, Concepção e Especificação Técnica de Aplicativo Android para Gestão de Foco"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.color.rgb = C_GRAY_LIGHT
    p.space_after = Pt(28)

    p = tf1.add_paragraph()
    p.text = (
        f"Diretor do Projeto e Desenvolvedor Core: {breno['short']}\n"
        f"Equipe: {pablo['short']} (Front-End/Gamificação) | {bernardo['short']} (UI/UX) | {joao['short']} (QA/Documentação)"
    )
    p.font.name = "Arial"
    p.font.size = Pt(12.5)
    p.font.color.rgb = C_GRAY_SUB

    # Slide 2: Diagnóstico
    s2 = _add_slide_shell(
        prs,
        blank,
        "1. Diagnóstico do Problema (Pesquisa Empírica, n = 14)",
        "Levantamento realizado entre 03/11/2026 e 06/11/2026 junto ao público-alvo",
    )
    _add_card(
        s2,
        0.60,
        1.45,
        5.90,
        2.60,
        "Exposição e Acionamento Inconsciente",
        [
            "85,7% utilizam o smartphone de 2h a mais de 6h por dia (42,9% acima de 4h).",
            "71,4% pegam o aparelho de 11 a mais de 60 vezes ao dia sem motivo específico.",
            "50,0% verificam o celular ou e-mails de trabalho imediatamente ao acordar.",
        ],
    )
    _add_card(
        s2,
        6.80,
        1.45,
        5.90,
        2.60,
        "Impacto Acadêmico e Alternância de Contexto",
        [
            "92,9% verificam o celular durante aulas, reuniões ou estudos (notas 3 a 5).",
            "92,9% relatam prejuízo direto na produtividade pessoal.",
            "85,7% levam de 1 a mais de 15 minutos para retomar o foco após cada interrupção.",
        ],
    )
    _add_card(
        s2,
        0.60,
        4.30,
        12.10,
        2.60,
        "Limitação dos Métodos Atuais e Necessidades Específicas Identificadas",
        [
            "Principais vetores de distração: Redes Sociais (78,6%), Vídeos Curtos (50,0%) e Mensagens (35,7%).",
            "Insuficiência de controles passivos: 64,3% já utilizam o modo 'Não Perturbe' e 57,1% deixam o aparelho longe, mas continuam perdendo o foco pelo hábito reflexo de desbloqueio.",
            "Demanda por exceções seletivas: profissionais e estudantes que atuam com suporte técnico relatam não poder desligar totalmente o aparelho devido a chamados urgentes.",
        ],
    )

    # Slide 3: Escopo e Requisitos
    s3 = _add_slide_shell(
        prs,
        blank,
        "2. Escopo do Produto e Requisitos do MVP",
        "Decisões de engenharia derivadas diretamente da pesquisa empírica",
    )
    _add_card(
        s3,
        0.60,
        1.45,
        5.90,
        5.40,
        f"Núcleo Técnico Android (Resp.: {breno['short']})",
        [
            "RF01 — Temporizador configurável (Pomodoro 25/5 min, 45/10 min ou personalizado).",
            "RF02 — Bloqueio de aplicativos via UsageStatsManager com seletores rápidos para Redes Sociais (78,6%) e Vídeos Curtos (50,0%).",
            "RF03 — Lista de Exceções (Whitelist) para aplicativos de trabalho/suporte e contatos familiares.",
            "RF04 — Janela de tolerância de 5 segundos contra abertura involuntária por reflexo muscular.",
            "RF06 — Persistência local em SQLite/Room (zero custo de servidor e operação offline).",
        ],
    )
    _add_card(
        s3,
        6.80,
        1.45,
        5.90,
        5.40,
        "Front-End, Gamificação, UI/UX e QA",
        [
            f"RF05 — Sistema de recompensa: minutos focados geram grãos/moedas para evolução da cafeteria virtual ({pablo['short']}).",
            f"Modo Pausa estruturada ao término do ciclo para descanso sem perda de controle do tempo ({pablo['short']}).",
            f"Prototipação das 5 telas principais no Figma e ativos gráficos ({bernardo['short']}).",
            f"Protocolo de Teste de Conceito (Aula 6) e validação funcional em dispositivos Android ({joao['short']}).",
        ],
    )

    # Slide 4: EAP e Equipe
    s4 = _add_slide_shell(
        prs,
        blank,
        "3. Estrutura Analítica do Projeto (EAP) e Equipe",
        "Organização em 5 pacotes de trabalho e distribuição de responsabilidades",
    )
    _add_card(
        s4,
        0.60,
        1.45,
        5.90,
        5.40,
        "Pacotes de Trabalho (WBS)",
        [
            "1.0 Iniciação e Concepção: PMC, TAP, Atas e Pesquisa Empírica (n = 14).",
            "2.0 Planejamento e UI/UX: EAP, Cronograma Gantt, Design Thinking e Figma.",
            "3.0 Desenvolvimento Core Android: Banco local, Serviço de Bloqueio, Regra de 5s e Whitelist.",
            "4.0 Front-End e Gamificação: Temporizador, Quick Chips, Cafeteria Virtual e Histórico.",
            "5.0 Testes e Encerramento: Teste de Conceito, QA em aparelhos e entrega A2.",
        ],
    )
    _add_card(
        s4,
        6.80,
        1.45,
        5.90,
        5.40,
        "Quadro de Funções da Equipe",
        [
            f"{breno['full']} — {breno['role']}.",
            f"{pablo['full']} — {pablo['role']}.",
            f"{bernardo['full']} — {bernardo['role']}.",
            f"{joao['full']} — {joao['role']}.",
        ],
    )

    # Slide 5: Cronograma e Riscos
    s5 = _add_slide_shell(
        prs,
        blank,
        "4. Cronograma de Marcos, Restrições e Riscos",
        "Ciclo de 8 semanas (19/10/2026 a 07/12/2026) com orçamento zero",
    )
    _add_card(
        s5,
        0.60,
        1.45,
        5.90,
        5.40,
        "Linha do Tempo e Marcos (Milestones)",
        [
            "M1 (26/10/2026): TAP, PMC e Kick-off aprovados [Concluído].",
            "M2 (06/11/2026): Pesquisa (n = 14) e EAP concluídas [Concluído].",
            "M3 (17/11/2026): Design Thinking e Wireframes estruturais [Concluído].",
            "M4 (27/11/2026): Núcleo de bloqueio Android, regra de 5s e gamificação integrados.",
            "M5 (07/12/2026): Testes finais e apresentação da Avaliação A2.",
        ],
    )
    _add_card(
        s5,
        6.80,
        1.45,
        5.90,
        5.40,
        "Gestão de Riscos e Restrições",
        [
            "Restrição de Prazo: Entrega final fixa em 07/12/2026.",
            "Restrição de Custo: Orçamento de R$ 0,00 (infraestrutura 100% gratuita e local).",
            "Risco Técnico 1: Gerenciamento de energia do Android encerrar o bloqueio -> Mitigação via Foreground Service.",
            "Risco Gerencial 2: Acúmulo de provas no fim do semestre -> Mitigação via priorização MoSCoW do escopo.",
        ],
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "05_Apresentacao_A2_Coffee_Break.pptx"
    prs.save(out_path)
    return out_path


if __name__ == "__main__":
    p = generate_pptx()
    print(f"Gerado: {p.name}")
