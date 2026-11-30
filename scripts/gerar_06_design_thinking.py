#!/usr/bin/env python3
"""Gera 06_Design_Thinking_Coffee_Break_A2.docx e 06_Design_Thinking_Coffee_Break_A2.html."""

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


def generate_dt_docx(output_dir: Path = OUTPUT_DIR) -> Path:
    doc = create_standard_doc()
    add_institutional_header(
        doc,
        doc_title="RELATÓRIO DE DESIGN THINKING E TESTE DE CONCEITO",
        doc_code="GP-A2-DT-06",
        doc_version="1.2",
        doc_date="17/11/2026",
    )

    breno = TEAM["diretor"]["short"]
    pablo = TEAM["frontend"]["short"]
    bernardo = TEAM["uiux"]["short"]
    joao = TEAM["qa"]["short"]

    # Seção 1
    add_section_heading(doc, "1. Escopo Metodológico e Situação Atual das Etapas")
    doc.add_paragraph(
        "Este documento aplica a metodologia de Design Thinking articulada aos conceitos da Aula 6 "
        "(Concepção de Projetos e Teste de Conceito). Em conformidade com o rigor acadêmico, todas as "
        "análises das Etapas 1, 2 e 3 fundamentam-se exclusivamente nos dados empíricos obtidos no "
        "levantamento realizado entre 03/11/2026 e 06/11/2026 (RespostasPesquisa.csv, n = 14). A Etapa 4 "
        "apresenta a especificação estrutural das interfaces (wireframes de baixa/média fidelidade) e a "
        "Etapa 5 estabelece o protocolo formal para coleta do Teste de Conceito, sem inserção de "
        "resultados hipotéticos ou não verificados."
    )

    add_styled_table(
        doc,
        ["Etapa", "Situação Atual", "Base Empírica / Artefatos Concluídos", "Pendências sob Responsabilidade da Equipe"],
        [
            [
                "1. Empatia",
                "Concluída (100%)",
                "Questionário aplicado (n = 14), análise quantitativa/qualitativa, Mapa de Empatia e 2 Perfis de Usuário.",
                "Nenhuma pendência obrigatória.",
            ],
            [
                "2. Definição",
                "Concluída (100%)",
                "Delimitação Problema vs. Solução, Declaração de Conceito (Aula 6), questões HMW e Matriz de Hipóteses.",
                "Revisão colegiada da declaração final.",
            ],
            [
                "3. Ideação",
                "Concluída (100%)",
                "Derivação de requisitos a partir das evidências empíricas e priorização MoSCoW do MVP.",
                "Validação de capacidade de implementação na Sprint.",
            ],
            [
                "4. Prototipação",
                "Parcial (75%)",
                "Fluxo de navegação e especificação estrutural das 5 telas principais do aplicativo.",
                f"Refinamento visual no Figma ({bernardo}) e compilação Android ({breno}).",
            ],
            [
                "5. Teste de Conceito",
                "Protocolo Pronto (0% executado)",
                "Roteiro de perguntas não indutivas (Aula 6) e matriz de registro em branco.",
                f"Aplicar o roteiro com 3 a 5 usuários reais e registrar evidências ({joao} / Equipe).",
            ],
        ],
        col_widths_cm=[3.0, 3.1, 5.8, 5.19],
        bold_first_col=True,
    )

    # Seção 2
    add_section_heading(doc, "2. Etapa 1: Empatia (Levantamento Empírico, n = 14)")
    doc.add_paragraph(
        "A etapa de imersão teve por finalidade mensurar a frequência de interrupções causadas pelo "
        "smartphone e avaliar a eficácia dos mecanismos de controle já adotados pelos estudantes e "
        "profissionais pesquisados."
    )

    add_subsection_heading(doc, "2.1. Quadro Consolidado do Levantamento (RespostasPesquisa.csv)")
    add_styled_table(
        doc,
        ["Variável Investigada", "Resultado Quantitativo (n = 14)", "Interpretação Técnica"],
        [
            [
                "Tempo de uso diário",
                "85,7% (12/14) utilizam entre 2h e mais de 6h/dia; 42,9% (6/14) utilizam acima de 4h/dia.",
                "Elevada exposição diária a telas no grupo pesquisado.",
            ],
            [
                "Acionamento sem motivo específico",
                "71,4% (10/14) pegam o celular de 11 a mais de 60 vezes/dia sem razão consciente; 50,0% checam ao acordar.",
                "Demonstra que o desbloqueio ocorre por hábito motor (reflexo), independentemente de notificações externas.",
            ],
            [
                "Uso durante aulas, reuniões ou estudos",
                "92,9% (13/14) situam-se nos níveis 3 a 5 de frequência (média de 3,50 em 5,00).",
                "Confirma a ocorrência sistemática de interrupções durante atividades intelectuais.",
            ],
            [
                "Tempo para retomar a concentração",
                "85,7% (12/14) demandam de 1 a mais de 15 minutos para recuperar o foco; 35,7% levam de 5 a mais de 15 minutos.",
                "Evidencia o custo cognitivo da alternância de contexto (context switching).",
            ],
            [
                "Aplicativos de maior dispersão",
                "Redes Sociais (78,6%), Vídeos Curtos (50,0%), Mensagens (35,7%), Streaming (21,4%) e Jogos (14,3%).",
                "Aponta a necessidade de bloqueio direcionado prioritariamente a plataformas de feed contínuo.",
            ],
            [
                "Métodos já utilizados pelos usuários",
                "Não Perturbe (64,3%), manter o aparelho longe (57,1%), desativar notificações (50,0%), limite de tempo (21,4%).",
                "Comprova que o silenciamento passivo de notificações não impede o usuário de abrir os aplicativos por iniciativa própria.",
            ],
        ],
        col_widths_cm=[4.2, 6.6, 6.29],
        bold_first_col=True,
    )

    add_subsection_heading(doc, "2.2. Mapa de Empatia Síntese")
    add_styled_table(
        doc,
        ["Dimensão do Mapa", "Síntese Baseada nas Respostas Coletadas"],
        [
            [
                "O que pensa e sente",
                "Reconhece que o uso do aparelho reduz sua produtividade (92,9%); sente frustração por recorrer ao modo 'Não Perturbe' (64,3%) sem obter redução efetiva das checagens compulsivas.",
            ],
            [
                "O que vê",
                "Estímulos frequentes de notificações (50% atribuem notas 4 e 5 à perda de foco por alertas) e uso generalizado do aparelho inclusive em refeições e interações presenciais (64,3%).",
            ],
            [
                "O que fala e faz",
                "Desbloqueia o celular repetidamente sem motivo específico (71,4%); em situações críticas de estudo, recorre a barreiras físicas extremas, como guardar o aparelho trancado em uma gaveta (registro da linha 10 do CSV).",
            ],
            [
                "O que ouve",
                "Demandas contínuas de mensagens e chamados de trabalho/suporte sem aviso prévio, somadas às exigências de entregas acadêmicas.",
            ],
            [
                "Dores (Problemas)",
                "Fragmentação do raciocínio em tarefas complexas; perda de 5 a 15 minutos para retomar o foco; impossibilidade de desligar o aparelho quando há plantão de suporte ou demandas familiares.",
            ],
            [
                "Ganhos (Necessidades)",
                "Mecanismo de bloqueio rápido para Redes Sociais e Vídeos Curtos que preserve canais de trabalho urgentes e ofereça feedback visual de progresso.",
            ],
        ],
        col_widths_cm=[4.2, 12.89],
        bold_first_col=True,
    )

    add_subsection_heading(doc, "2.3. Perfis de Usuário (Proto-Personas Baseadas nos Registros Reais)")
    add_styled_table(
        doc,
        [
            "Critério",
            "Perfil A: Estudante com Checagem por Reflexo (Linhas 2, 7, 14 e 15)",
            "Perfil B: Estudante/Desenvolvedor em Suporte Técnico (Linha 10)",
        ],
        [
            [
                "Padrão de uso",
                "4h a mais de 6h diárias; verifica o aparelho imediatamente ao acordar.",
                "4h a 6h diárias; verifica e-mails e chamados de serviço logo ao acordar.",
            ],
            [
                "Frequência de checagem",
                "31 a 60 vezes por dia sem motivo específico.",
                "Mais de 60 vezes por dia em função de demandas externas e hábito.",
            ],
            [
                "Fator crítico de distração",
                "Redes Sociais e Vídeos Curtos; leva de 5 a mais de 15 minutos para retomar o foco.",
                "Aplicativos de mensagens devido a chamados de suporte que interrompem tarefas de desenvolvimento.",
            ],
            [
                "Estratégia prévia adotada",
                "Modo Não Perturbe, desativar notificações e afastar o aparelho.",
                "Trancar o smartphone dentro da gaveta da mesa de estudos e esconder a chave.",
            ],
            [
                "Requisito exigido no sistema",
                "Atalho de bloqueio rápido, tolerância de 5s contra reflexo e recompensa visual.",
                "Lista de exceções (Whitelist) para liberar apenas o canal de trabalho durante o bloco de foco.",
            ],
        ],
        col_widths_cm=[3.5, 6.8, 6.79],
        bold_first_col=True,
    )

    # Seção 3
    add_section_heading(doc, "3. Etapa 2: Definição do Problema, Conceito e Hipóteses")
    doc.add_paragraph(
        "• Formulação do Problema (Distinção Problema vs. Solução — Aula 6): Estudantes universitários e "
        "jovens profissionais de tecnologia apresentam perda de produtividade (92,9%) decorrente do "
        "acionamento repetitivo e não intencional do smartphone (71,4% entre 11 e >60 vezes/dia), sendo "
        "retidos por Redes Sociais (78,6%) e Vídeos Curtos (50,0%) e perdendo de 1 a mais de 15 minutos "
        "para recuperar a concentração (85,7%), visto que controles passivos de notificação (64,3%) não "
        "atuam sobre o hábito motor de desbloqueio.\n\n"
        "• Declaração de Conceito do Projeto (Modelo Aula 6): \"Para estudantes e profissionais de "
        "tecnologia que enfrentam perda de concentração por checagens recorrentes ao smartphone durante "
        "estudos e desenvolvimento, propomos o aplicativo Android Coffee Break, que integra bloqueio "
        "seletivo de aplicativos distratores, lista de exceções e evolução de uma cafeteria virtual, "
        "visando reduzir interrupções e estruturar pausas regulares dentro do prazo acadêmico de 8 "
        "semanas e com custo zero.\""
    )

    add_subsection_heading(doc, "3.1. Questões Direcionadoras (How Might We — HMW) e Hipóteses")
    add_styled_table(
        doc,
        ["Cód.", "Questão Direcionadora (HMW)", "Hipótese Associada", "Situação da Validação"],
        [
            [
                "H1",
                "Como conter o desbloqueio por reflexo (71,4%) sem penalizar toques acidentais?",
                "Uma janela de aviso de 5 segundos permite que o usuário retorne ao foco antes da perda do ciclo.",
                "Requisito especificado (validação de interface na Etapa 5).",
            ],
            [
                "H2",
                "Como reduzir o tempo de configuração antes do estudo?",
                "Atalhos pré-configurados para Redes Sociais (78,6%) e Vídeos Curtos (50,0%) agilizam o início da sessão.",
                "Problema validado na pesquisa (n = 14); interface na Etapa 5.",
            ],
            [
                "H3",
                "Como viabilizar o uso por quem atende suporte ou emergências?",
                "Uma lista de exceções (Whitelist) reduz o receio de isolamento durante blocos longos de foco.",
                "Necessidade comprovada na linha 10 do CSV; teste na Etapa 5.",
            ],
            [
                "H4",
                "Como sustentar o interesse do usuário em comparação ao 'Não Perturbe'?",
                "A progressão visual de uma cafeteria virtual aumenta a taxa de conclusão dos ciclos Pomodoro.",
                "Aguardando Teste de Conceito (Etapa 5).",
            ],
        ],
        col_widths_cm=[1.4, 5.2, 5.6, 4.89],
        bold_first_col=True,
    )

    # Seção 4
    add_section_heading(doc, "4. Etapa 3: Ideação e Matriz de Priorização MoSCoW")
    add_styled_table(
        doc,
        ["Requisito / Funcionalidade", "Justificativa Empírica", "Prioridade MoSCoW", "Responsável"],
        [
            ["RF01: Temporizador de Foco e Pausa", "Estruturação de blocos de concentração.", "Must Have (Obrigatório)", f"{breno} / {pablo}"],
            ["RF02: Bloqueio com Quick Chips (Redes Sociais e Vídeos)", "Atende às duas categorias mais citadas (78,6% e 50,0%).", "Must Have (Obrigatório)", f"{breno} / {pablo}"],
            ["RF03: Lista de Exceções (Whitelist)", "Atende demandas de suporte técnico (linha 10) e emergências.", "Must Have (Obrigatório)", breno],
            ["RF04: Janela de Tolerância de 5 Segundos", "Mitiga os 71,4% de acionamentos sem motivo específico.", "Must Have (Obrigatório)", breno],
            ["RF05: Evolução Visual da Cafeteria e Moedas", "Substitui o bloqueio puramente restritivo por reforço positivo.", "Must Have (Obrigatório)", f"{pablo} / {bernardo}"],
            ["RF06: Histórico Local e Modo Pausa", "Contabiliza horas focadas e interrupções evitadas em SQLite.", "Should Have (Importante)", f"{breno} / {joao}"],
            ["Sincronização em Nuvem, Login Social e Versão iOS", "Eleva complexidade e custo além do limite do semestre.", "Won't Have (Excluído)", "Fora do escopo"],
        ],
        col_widths_cm=[5.2, 5.2, 3.3, 3.39],
        bold_first_col=True,
    )

    # Seção 5
    add_section_heading(doc, "5. Etapa 4: Prototipação Estrutural (Especificação das 5 Telas do MVP)")
    doc.add_paragraph(
        "A prototipação encontra-se na fase de arquitetura de informação e wireframes estruturais "
        "(75% concluída), definindo os componentes das cinco telas que compõem o fluxo principal do usuário:"
    )
    add_styled_table(
        doc,
        ["Identificação da Tela", "Componentes Estruturais da Interface", "Requisitos Atendidos"],
        [
            [
                "Tela 01: Painel Principal (Cafeteria e Temporizador)",
                "Cabeçalho com nível da cafeteria e saldo de moedas; área central com representação gráfica do ambiente e seletor de tempo (25, 45 ou 60 min); botão de início de sessão e barra de navegação inferior.",
                "RF01, RF05",
            ],
            [
                "Tela 02: Configuração de Restrições e Whitelist",
                "Botões de seleção rápida para Redes Sociais e Vídeos Curtos; listagem de pacotes instalados no Android; seção separada para inclusão de aplicativos na lista de exceções (Whitelist).",
                "RF02, RF03",
            ],
            [
                "Tela 03: Sessão em Andamento e Alerta de 5 Segundos",
                "Contagem regressiva ativa; sobreposição de tela (overlay) acionada quando um aplicativo restrito é aberto, exibindo temporizador regressivo de 5 segundos para retorno sem penalidade.",
                "RF01, RF04",
            ],
            [
                "Tela 04: Encerramento de Ciclo, Pausa e Loja",
                "Resumo do ciclo concluído com quantidade de moedas creditadas e número de interrupções evitadas; acionamento do temporizador de pausa (5 min) e catálogo de itens da cafeteria.",
                "RF01, RF05",
            ],
            [
                "Tela 05: Relatório e Histórico Local",
                "Gráfico de barras com horas focadas por dia da semana; totalizador de tentativas de abertura bloqueadas e estimativa de tempo preservado.",
                "RF06",
            ],
        ],
        col_widths_cm=[4.6, 9.7, 2.79],
        bold_first_col=True,
    )

    # Seção 6
    add_section_heading(doc, "6. Etapa 5: Protocolo de Teste de Conceito (Em Branco para Coleta Real)")
    doc.add_paragraph(
        "Observação Metodológica: Esta seção disponibiliza o instrumento de avaliação de conceito "
        "(Aula 6, slides 7 a 13) para aplicação junto a 3 a 5 usuários potenciais mediante apresentação "
        "dos wireframes da Etapa 4. Os campos de resultados permanecem em branco até a realização das "
        "entrevistas pela equipe."
    )
    add_styled_table(
        doc,
        [
            "Identificação do Avaliador",
            "P1 (Clareza): O que compreendeu sobre o funcionamento do sistema?",
            "P2 (Valor): Qual funcionalidade considerou mais útil e por quê?",
            "P3 (Barreiras): O que dificultaria ou impediria sua adoção?",
            "P4 (Melhoria): Que alteração priorizaria nas telas apresentadas?",
        ],
        [
            [f"Participante 0{i}\n[A preencher]", "[Registro pendente de coleta real]", "[Registro pendente de coleta real]", "[Registro pendente de coleta real]", "[Registro pendente de coleta real]"]
            for i in range(1, 6)
        ],
        col_widths_cm=[3.0, 3.5, 3.5, 3.5, 3.59],
        bold_first_col=True,
    )

    doc.add_paragraph(
        "\nDeliberação pós-teste (Aula 6, slide 13): ( ) Avançar sem alterações  |  ( ) Ajustar requisitos/interface  |  ( ) Pausar/Descartar"
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "06_Design_Thinking_Coffee_Break_A2.docx"
    doc.save(out_path)
    return out_path


def generate_dt_html(output_dir: Path = OUTPUT_DIR) -> Path:
    breno = TEAM["diretor"]["short"]
    pablo = TEAM["frontend"]["short"]
    bernardo = TEAM["uiux"]["short"]
    joao = TEAM["qa"]["short"]

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Relatório de Design Thinking e Teste de Conceito — Coffee Break (A2)</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: Arial, Helvetica, sans-serif;
    background: #e5e7eb;
    color: #111827;
    padding: 24px;
    line-height: 1.5;
  }}
  .sheet {{
    max-width: 1280px;
    margin: 0 auto;
    background: #ffffff;
    border: 1px solid #9ca3af;
    padding: 28px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
  }}
  .doc-header {{
    border: 1px solid #1f2937;
    margin-bottom: 22px;
  }}
  .doc-header-top {{
    background: #1f2937;
    color: #ffffff;
    padding: 12px 16px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .doc-header-top h1 {{ font-size: 17px; font-weight: 700; }}
  .doc-header-top span {{ font-size: 12px; color: #d1d5db; }}
  .doc-meta {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    background: #f9fafb;
    border-top: 1px solid #1f2937;
    font-size: 12px;
  }}
  .doc-meta div {{
    padding: 8px 12px;
    border-right: 1px solid #d1d5db;
  }}
  .doc-meta div:last-child {{ border-right: none; }}

  h2 {{
    font-size: 14.5px;
    font-weight: 700;
    color: #1f2937;
    text-transform: uppercase;
    margin: 22px 0 10px;
    padding-bottom: 4px;
    border-bottom: 2px solid #1f2937;
  }}
  h3 {{
    font-size: 13px;
    font-weight: 700;
    color: #374151;
    margin: 14px 0 8px;
  }}
  p {{ font-size: 12.5px; margin-bottom: 10px; }}

  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
    margin-bottom: 14px;
  }}
  th {{
    background: #1f2937;
    color: #ffffff;
    text-align: left;
    padding: 8px 10px;
    border: 1px solid #1f2937;
  }}
  td {{
    padding: 7px 10px;
    border: 1px solid #d1d5db;
    vertical-align: top;
  }}
  tr:nth-child(even) td {{ background: #f9fafb; }}

  .concept-box {{
    background: #f9fafb;
    border: 1px solid #9ca3af;
    border-left: 4px solid #1f2937;
    padding: 12px 16px;
    font-size: 12.5px;
    margin: 10px 0 14px;
  }}

  .wf-grid {{
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 12px;
    margin-top: 12px;
  }}
  .wf-frame {{
    border: 1px solid #374151;
    background: #ffffff;
    padding: 10px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 290px;
    font-size: 11.5px;
  }}
  .wf-bar {{
    background: #f3f4f6;
    border: 1px solid #d1d5db;
    padding: 4px 6px;
    font-weight: 700;
    font-size: 10.5px;
    display: flex;
    justify-content: space-between;
    margin-bottom: 8px;
  }}
  .wf-placeholder {{
    border: 1px dashed #6b7280;
    background: #f9fafb;
    padding: 10px 6px;
    text-align: center;
    margin: 6px 0;
    font-size: 11px;
  }}
  .wf-btn {{
    background: #1f2937;
    color: #ffffff;
    text-align: center;
    padding: 6px;
    font-size: 10.5px;
    font-weight: 700;
    margin-top: 8px;
  }}
  .wf-caption {{
    text-align: center;
    font-size: 10.5px;
    font-weight: 700;
    color: #374151;
    margin-top: 6px;
    padding-top: 4px;
    border-top: 1px solid #e5e7eb;
  }}
  @media (max-width: 980px) {{
    .wf-grid, .doc-meta {{ grid-template-columns: 1fr; }}
  }}
</style>
</head>
<body>
<div class="sheet">
  <div class="doc-header">
    <div class="doc-header-top">
      <h1>RELATÓRIO DE DESIGN THINKING E TESTE DE CONCEITO — PROJETO COFFEE BREAK</h1>
      <span>Código: GP-A2-DT-06 | Versão: 1.2 | Data: 17/11/2026</span>
    </div>
    <div class="doc-meta">
      <div><strong>Curso:</strong> Engenharia de Computação (IFF)</div>
      <div><strong>Disciplina:</strong> Gestão de Projetos (A2)</div>
      <div><strong>Diretor e Dev Core:</strong> {breno}</div>
      <div><strong>Base Empírica:</strong> Questionário real (n = 14, nov./2026)</div>
    </div>
  </div>

  <h2>1. Quadro de Situação Metodológica</h2>
  <p>Este documento apresenta a aplicação das etapas de Design Thinking e Teste de Conceito (Aula 6) ao projeto Coffee Break. As Etapas 1, 2 e 3 encontram-se concluídas com base nos dados coletados em <code>RespostasPesquisa.csv</code> (n = 14). A Etapa 4 apresenta os diagramas estruturais de baixa fidelidade das 5 telas principais e a Etapa 5 disponibiliza o protocolo de avaliação de conceito em branco, sem preenchimento fictício.</p>
  <table>
    <thead>
      <tr>
        <th>Etapa</th>
        <th>Progresso</th>
        <th>Evidências e Entregas Concluídas</th>
        <th>Ação Necessária da Equipe</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1. Empatia</strong></td>
        <td>100% Concluída</td>
        <td>Análise estatística e qualitativa da amostra (n = 14), Mapa de Empatia e 2 Perfis de Usuário.</td>
        <td>Nenhuma pendência obrigatória.</td>
      </tr>
      <tr>
        <td><strong>2. Definição</strong></td>
        <td>100% Concluída</td>
        <td>Delimitação Problema vs. Solução, Declaração de Conceito (Aula 6), questões HMW e Hipóteses.</td>
        <td>Aprovação final da redação pela equipe.</td>
      </tr>
      <tr>
        <td><strong>3. Ideação</strong></td>
        <td>100% Concluída</td>
        <td>Derivação dos requisitos RF01 a RF06 e priorização MoSCoW para o MVP.</td>
        <td>Alinhamento técnico para a Sprint de codificação.</td>
      </tr>
      <tr>
        <td><strong>4. Prototipação</strong></td>
        <td>75% Concluída</td>
        <td>Arquitetura de navegação e wireframes estruturais das 5 telas do MVP.</td>
        <td>Detalhamento visual no Figma ({bernardo}) e build Android ({breno}).</td>
      </tr>
      <tr>
        <td><strong>5. Teste de Conceito</strong></td>
        <td>Protocolo Pronto (0% executado)</td>
        <td>Questionário aberto não indutivo (Aula 6) e matriz de registro estruturada.</td>
        <td>Apresentar os wireframes a 3–5 usuários e registrar as respostas reais ({joao} / Equipe).</td>
      </tr>
    </tbody>
  </table>

  <h2>2. Etapa 1 — Empatia (Síntese da Pesquisa Empírica, n = 14)</h2>
  <table>
    <thead>
      <tr>
        <th>Dimensão do Mapa de Empatia</th>
        <th>Registros Extraídos da Amostra (03/11/2026 a 06/11/2026)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>O que pensa e sente</strong></td>
        <td>92,9% avaliam que o smartphone prejudica sua produtividade (notas 3 a 5); frustração recorrente pelo fato de o modo "Não Perturbe" (utilizado por 64,3%) não impedir o hábito de desbloqueio.</td>
      </tr>
      <tr>
        <td><strong>O que vê e ouve</strong></td>
        <td>Notificações frequentes (50% atribuem notas 4 e 5 à perda de foco por alertas); uso do aparelho em aulas/estudos (92,9%) e refeições/conversas (64,3%); recebimento de chamados de suporte sem aviso prévio.</td>
      </tr>
      <tr>
        <td><strong>O que fala e faz</strong></td>
        <td>71,4% acionam o celular de 11 a mais de 60 vezes ao dia sem motivo específico; 85,7% levam de 1 a mais de 15 minutos para retomar o foco; em casos extremos, trancam o aparelho na gaveta e escondem a chave (linha 10 do CSV).</td>
      </tr>
      <tr>
        <td><strong>Perfis Identificados</strong></td>
        <td><strong>Perfil A (Estudante com Checagem por Reflexo — linhas 2, 7, 14, 15):</strong> 4h a &gt;6h de tela/dia, 31 a 60 checagens sem motivo, retido por Redes Sociais (78,6%) e Vídeos Curtos (50,0%).<br><strong>Perfil B (Estudante/Dev em Plantão de Suporte — linha 10):</strong> 4h a 6h/dia, &gt;60 checagens diárias motivadas por chamados de suporte técnico que interrompem tarefas complexas de programação.</td>
      </tr>
    </tbody>
  </table>

  <h2>3. Etapa 2 — Definição (Problema, Conceito e Hipóteses — Aula 6)</h2>
  <p><strong>Delimitação do Problema (Sem menção à solução):</strong> Estudantes universitários e jovens desenvolvedores sofrem interrupções contínuas durante atividades de alta carga cognitiva porque acionam o smartphone de 11 a mais de 60 vezes ao dia por reflexo motor (71,4%), sendo retidos por Redes Sociais (78,6%) e Vídeos Curtos (50,0%) e necessitando de 1 a mais de 15 minutos para restabelecer o foco (85,7%), sem que o silenciamento passivo de notificações (64,3%) solucione o problema.</p>
  <div class="concept-box">
    <strong>Declaração Formal de Conceito (Modelo Aula 6, Slide 6):</strong><br>
    "Para estudantes e profissionais de tecnologia que enfrentam perda de produtividade (92,9%) por checagens recorrentes ao smartphone durante os estudos (92,9%), propomos o aplicativo Android Coffee Break, que integra bloqueio seletivo por categoria, lista de exceções e evolução de uma cafeteria virtual, para estruturar blocos de concentração sustentada e pausas controladas, respeitando o prazo acadêmico de 8 semanas e orçamento zero."
  </div>

  <h2>4. Etapa 3 — Ideação e Matriz MoSCoW</h2>
  <table>
    <thead>
      <tr>
        <th>Código e Requisito</th>
        <th>Evidência Empírica Associada</th>
        <th>Prioridade MoSCoW</th>
        <th>Responsável Técnico</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>RF01:</strong> Temporizador de Foco e Pausa</td>
        <td>Necessidade de delimitar períodos fechados de concentração.</td>
        <td>Must Have (Obrigatório)</td>
        <td>{breno} / {pablo}</td>
      </tr>
      <tr>
        <td><strong>RF02:</strong> Bloqueio com Seletores Rápidos (Quick Chips)</td>
        <td>Redes Sociais (78,6%) e Vídeos Curtos (50,0%) lideram as distrações.</td>
        <td>Must Have (Obrigatório)</td>
        <td>{breno} / {pablo}</td>
      </tr>
      <tr>
        <td><strong>RF03:</strong> Lista de Exceções (Whitelist)</td>
        <td>Demanda real de atendimento a chamados de suporte (linha 10) e família.</td>
        <td>Must Have (Obrigatório)</td>
        <td>{breno}</td>
      </tr>
      <tr>
        <td><strong>RF04:</strong> Janela de Tolerância de 5 Segundos</td>
        <td>71,4% pegam o aparelho de 11 a &gt;60 vezes ao dia sem motivo específico.</td>
        <td>Must Have (Obrigatório)</td>
        <td>{breno}</td>
      </tr>
      <tr>
        <td><strong>RF05:</strong> Progressão Visual da Cafeteria e Moedas</td>
        <td>Baixa adesão ao modo "Não Perturbe" passivo (64,3%).</td>
        <td>Must Have (Obrigatório)</td>
        <td>{pablo} / {bernardo}</td>
      </tr>
      <tr>
        <td><strong>RF06:</strong> Histórico Semanal em SQLite/Room</td>
        <td>85,7% perdem de 1 a &gt;15 min por interrupção e precisam acompanhar sua evolução.</td>
        <td>Should Have (Importante)</td>
        <td>{breno} / {joao}</td>
      </tr>
    </tbody>
  </table>

  <h2>5. Etapa 4 — Prototipação Estrutural (Diagramas de Baixa Fidelidade das 5 Telas)</h2>
  <div class="wf-grid">
    <div class="wf-frame">
      <div>
        <div class="wf-bar"><span>Nível 02</span><span>Saldo: 340</span></div>
        <div class="wf-placeholder">[Área Gráfica: Cafeteria Virtual]</div>
        <div class="wf-placeholder" style="font-weight:700;font-size:15px;">25:00</div>
        <p style="font-size:10.5px;text-align:center;">Ciclo: Pomodoro Padrão</p>
      </div>
      <div>
        <div class="wf-btn">INICIAR SESSÃO DE FOCO</div>
        <div class="wf-caption">Tela 01: Painel e Temporizador</div>
      </div>
    </div>

    <div class="wf-frame">
      <div>
        <div class="wf-bar"><span>Restrições</span><span>Configurar</span></div>
        <p style="font-size:10.5px;font-weight:700;">Atalhos de Categoria:</p>
        <div class="wf-placeholder" style="text-align:left;">[x] Redes Sociais (78,6%)<br>[x] Vídeos Curtos (50,0%)</div>
        <p style="font-size:10.5px;font-weight:700;">Lista de Exceções (Whitelist):</p>
        <div class="wf-placeholder" style="text-align:left;">[+] App Suporte / Trabalho<br>[+] Contatos de Emergência</div>
      </div>
      <div>
        <div class="wf-btn">SALVAR REGRAS</div>
        <div class="wf-caption">Tela 02: Bloqueio e Whitelist</div>
      </div>
    </div>

    <div class="wf-frame">
      <div>
        <div class="wf-bar"><span>Sessão Ativa</span><span>18:42 rest.</span></div>
        <div class="wf-placeholder" style="border-color:#991b1b;background:#fef2f2;text-align:left;">
          <strong>ALERTA DE TOLERÂNCIA (04s)</strong><br>
          Aplicativo restrito detectado. Retorne à sessão em até 5s para evitar o cancelamento do ciclo.
        </div>
      </div>
      <div>
        <div class="wf-btn">RETORNAR AO FOCO</div>
        <div class="wf-caption">Tela 03: Alerta de Tolerância 5s</div>
      </div>
    </div>

    <div class="wf-frame">
      <div>
        <div class="wf-bar"><span>Ciclo Finalizado</span><span>+50 moedas</span></div>
        <div class="wf-placeholder">
          <strong>Resumo da Sessão:</strong><br>
          25 min concluídos<br>
          3 aberturas por reflexo evitadas
        </div>
        <div class="wf-placeholder">[Catálogo de Melhorias da Cafeteria]</div>
      </div>
      <div>
        <div class="wf-btn">INICIAR PAUSA (05:00)</div>
        <div class="wf-caption">Tela 04: Recompensa e Pausa</div>
      </div>
    </div>

    <div class="wf-frame">
      <div>
        <div class="wf-bar"><span>Relatório Local</span><span>Semanal</span></div>
        <div class="wf-placeholder" style="text-align:left;">
          Horas focadas: 11h 20m<br>
          Interrupções bloqueadas: 27<br>
          Tempo preservado: ~2h 15m
        </div>
        <div class="wf-placeholder" style="font-family:monospace;text-align:left;">
          Seg [||||] Ter [|||||]<br>Qua [||| ] Qui [||||||]
        </div>
      </div>
      <div>
        <div class="wf-btn">FECHAR RELATÓRIO</div>
        <div class="wf-caption">Tela 05: Histórico SQLite</div>
      </div>
    </div>
  </div>

  <h2>6. Etapa 5 — Protocolo de Teste de Conceito (Em Branco para Preenchimento Real)</h2>
  <p>Conforme diretriz da Aula 6 (slides 10 e 11), apresente os diagramas da Etapa 4 a 3–5 usuários potenciais e registre literalmente as respostas obtidas nas colunas abaixo:</p>
  <table>
    <thead>
      <tr>
        <th>Participante</th>
        <th>1. Clareza: O que você compreendeu sobre o funcionamento do aplicativo?</th>
        <th>2. Valor: Qual funcionalidade parece mais útil para sua rotina? Por quê?</th>
        <th>3. Obstáculos: O que impediria você de utilizar o aplicativo regularmente?</th>
        <th>4. Ajustes: Que modificação priorizaria nas telas apresentadas?</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Avaliador 01</strong></td>
        <td>[Pendente de coleta empírica]</td>
        <td>[Pendente de coleta empírica]</td>
        <td>[Pendente de coleta empírica]</td>
        <td>[Pendente de coleta empírica]</td>
      </tr>
      <tr>
        <td><strong>Avaliador 02</strong></td>
        <td>[Pendente de coleta empírica]</td>
        <td>[Pendente de coleta empírica]</td>
        <td>[Pendente de coleta empírica]</td>
        <td>[Pendente de coleta empírica]</td>
      </tr>
      <tr>
        <td><strong>Avaliador 03</strong></td>
        <td>[Pendente de coleta empírica]</td>
        <td>[Pendente de coleta empírica]</td>
        <td>[Pendente de coleta empírica]</td>
        <td>[Pendente de coleta empírica]</td>
      </tr>
    </tbody>
  </table>
</div>
</body>
</html>
"""
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "06_Design_Thinking_Coffee_Break_A2.html"
    out_path.write_text(html, encoding="utf-8")
    return out_path


if __name__ == "__main__":
    p1 = generate_dt_docx()
    p2 = generate_dt_html()
    print(f"Gerados: {p1.name}, {p2.name}")
