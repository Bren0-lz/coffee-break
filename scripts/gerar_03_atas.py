#!/usr/bin/env python3
"""Gera 03_Atas_de_Reuniao_Coffee_Break_A2.docx com os nomes oficiais da equipe."""

from pathlib import Path
from common import (
    OUTPUT_DIR,
    TEAM,
    add_institutional_header,
    add_section_heading,
    add_styled_table,
    add_subsection_heading,
    create_standard_doc,
)


def generate_atas_docx(output_dir: Path = OUTPUT_DIR) -> Path:
    doc = create_standard_doc()
    add_institutional_header(
        doc,
        doc_title="REGISTRO DE ATAS DE REUNIÃO DE ACOMPANHAMENTO",
        doc_code="GP-A2-ATA-03",
        doc_version="1.2",
        doc_date="17/11/2026",
    )

    participantes = (
        f"{TEAM['diretor']['short']} (Diretor e Dev Core), "
        f"{TEAM['frontend']['short']} (Dev Front-End), "
        f"{TEAM['uiux']['short']} (UI/UX), "
        f"{TEAM['qa']['short']} (QA/Doc)."
    )

    atas = [
        {
            "titulo": "1. Ata de Reunião nº 01 — Reunião de Partida (Kick-off) e Definição de Papéis",
            "meta": (
                "Data: 19/10/2026 | Horário: 18h30 às 19h30 | Local: Sala de Aula / Ambiente Virtual (Google Meet)\n"
                f"Participantes: {participantes}\n"
                "Pauta: 1. Formalização da escolha do projeto Coffee Break após votação da A1; "
                "2. Definição das funções da equipe; 3. Aprovação inicial do TAP."
            ),
            "deliberacoes": [
                f"O proponente {TEAM['diretor']['short']} assume acumulativamente a função de Diretor do Projeto e Desenvolvedor Core Android, ficando responsável pela arquitetura e pelos serviços de bloqueio.",
                f"Para equilibrar a carga de implementação, foi instituída a função de Desenvolvedor Front-End e Lógica de Gamificação ({TEAM['frontend']['full']}), encarregado das interfaces e regras de pontuação.",
                f"As funções de UI/UX Design ({TEAM['uiux']['full']}) e Qualidade/Documentação ({TEAM['qa']['full']}) foram formalizadas no Termo de Abertura.",
                "Ficou definida a elaboração de um formulário de pesquisa para levantar dados reais sobre hábitos de uso do smartphone junto ao público-alvo.",
            ],
            "acoes": [
                ["Elaborar e publicar versão inicial do TAP e PMC", TEAM["diretor"]["short"], "26/10/2026", "Concluído"],
                [
                    "Estruturar questionário de hábitos de uso do celular no Google Forms",
                    f"{TEAM['qa']['short']} e {TEAM['uiux']['short']}",
                    "02/11/2026",
                    "Concluído",
                ],
                ["Configurar repositório Git e projeto base Android", TEAM["diretor"]["short"], "02/11/2026", "Concluído"],
            ],
        },
        {
            "titulo": "2. Ata de Reunião nº 02 — Planejamento de Escopo (EAP) e Arquitetura Técnica",
            "meta": (
                "Data: 28/10/2026 | Horário: 19h00 às 20h00 | Local: Reunião Remota (Discord / Google Meet)\n"
                f"Participantes: {participantes}\n"
                "Pauta: 1. Decomposição da Estrutura Analítica do Projeto (EAP); "
                "2. Definição do cronograma de 8 semanas; 3. Avaliação técnica das APIs do Android."
            ),
            "deliberacoes": [
                "A EAP foi estruturada em 5 pacotes principais: 1. Iniciação e Concepção; 2. Planejamento e UI/UX; 3. Desenvolvimento Core Android; 4. Gamificação e Front-End; 5. Testes e Encerramento.",
                f"{TEAM['diretor']['short']} apresentou a análise de viabilidade do UsageStatsManager no Android para identificação de aplicativos em primeiro plano sem necessidade de acesso root.",
                "Ficou estabelecido o uso de persistência estritamente local (SQLite/Room) para garantir custo zero e funcionamento offline.",
            ],
            "acoes": [
                [
                    "Finalizar EAP e Cronograma Gantt de 8 semanas",
                    f"{TEAM['diretor']['short']} e {TEAM['qa']['short']}",
                    "04/11/2026",
                    "Concluído",
                ],
                ["Iniciar esboço estrutural das telas principais", TEAM["uiux"]["short"], "06/11/2026", "Concluído"],
                ["Disparar formulário de pesquisa para coleta de respostas", "Todos os integrantes", "03/11/2026", "Concluído"],
            ],
        },
        {
            "titulo": "3. Ata de Reunião nº 03 — Análise dos Dados da Pesquisa (n = 14) e Refinamento de Requisitos",
            "meta": (
                "Data: 06/11/2026 | Horário: 19h00 às 20h00 | Local: Reunião Remota (Google Meet)\n"
                f"Participantes: {participantes}\n"
                "Pauta: 1. Consolidação estatística do arquivo RespostasPesquisa.csv (n = 14); "
                "2. Ajustes de requisitos no PMC e TAP; 3. Estruturação do Design Thinking."
            ),
            "deliberacoes": [
                "A equipe analisou as 14 respostas coletadas entre 03/11 e 06/11/2026: 92,9% olham o celular em aulas/estudos, 71,4% pegam o aparelho de 11 a 60+ vezes ao dia sem motivo específico e 85,7% levam de 1 a 15+ minutos para retomar o foco.",
                f"Com base na liderança de Redes Sociais (78,6%) e Vídeos Curtos (50,0%) como maiores fontes de distração, {TEAM['diretor']['short']} definiu a inclusão de seletores rápidos (Quick Chips) na tela de bloqueio.",
                "Para tratar o comportamento de desbloqueio involuntário apontado por 71,4% da amostra, foi criado o requisito RF04 (janela de tolerância de 5 segundos antes de invalidar o ciclo de foco).",
                "A resposta qualitativa de um participante sobre chamados de suporte técnico chegando sem aviso validou a obrigatoriedade da lista de exceções (Whitelist) para aplicativos de trabalho e família.",
            ],
            "acoes": [
                [
                    "Atualizar PMC, TAP e EAP com os indicadores da pesquisa (n = 14)",
                    f"{TEAM['diretor']['short']} e {TEAM['qa']['short']}",
                    "10/11/2026",
                    "Concluído",
                ],
                [
                    "Consolidar documento de Design Thinking até a etapa de Wireframes",
                    f"{TEAM['diretor']['short']} e {TEAM['uiux']['short']}",
                    "17/11/2026",
                    "Concluído",
                ],
                [
                    "Implementar serviço de bloqueio e janela de tolerância de 5s",
                    TEAM["diretor"]["short"],
                    "23/11/2026",
                    "Em andamento",
                ],
            ],
        },
    ]

    for ata in atas:
        add_section_heading(doc, ata["titulo"])
        doc.add_paragraph(ata["meta"])
        add_subsection_heading(doc, "Deliberações Registradas:")
        for item in ata["deliberacoes"]:
            doc.add_paragraph(item, style="List Bullet")
        add_subsection_heading(doc, "Plano de Ação Decorrente:")
        add_styled_table(
            doc,
            ["Ação / Tarefa", "Responsável", "Prazo", "Status"],
            ata["acoes"],
            col_widths_cm=[7.5, 4.4, 2.6, 2.59],
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "03_Atas_de_Reuniao_Coffee_Break_A2.docx"
    doc.save(out_path)
    return out_path


if __name__ == "__main__":
    p = generate_atas_docx()
    print(f"Gerado: {p.name}")
