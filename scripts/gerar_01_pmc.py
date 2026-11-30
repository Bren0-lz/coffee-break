#!/usr/bin/env python3
"""Gera 01_PMC_Completo_Coffee_Break_A2.docx e 01_PMC_Completo_Coffee_Break_A2.html."""

from pathlib import Path
from common import (
    OUTPUT_DIR,
    TEAM,
    add_institutional_header,
    add_section_heading,
    add_styled_table,
    create_standard_doc,
)


def generate_pmc_docx(output_dir: Path = OUTPUT_DIR) -> Path:
    doc = create_standard_doc()
    add_institutional_header(
        doc,
        doc_title="PROJECT MODEL CANVAS COMPLETO (A2)",
        doc_code="GP-A2-PMC-01",
        doc_version="1.2",
        doc_date="17/11/2026",
    )

    add_section_heading(doc, "1. Identificação e Síntese Executiva (Pitch)")
    doc.add_paragraph(
        "Proposta de valor: Aplicativo Android voltado a estudantes e profissionais de tecnologia que "
        "necessitam controlar o uso compulsivo do smartphone durante períodos de estudo e trabalho, "
        "combinando bloqueio temporário de aplicativos por categoria, lista de exceções para comunicações "
        "críticas e sistema de progressão visual baseado em uma cafeteria virtual."
    )

    add_section_heading(doc, "2. Detalhamento dos 13 Blocos do Project Model Canvas")
    headers = ["Eixo Metodológico", "Bloco do Canvas", "Especificação Técnica do Projeto"]
    rows = [
        [
            "POR QUÊ?",
            "1. Justificativas (Passado)",
            "• Levantamento empírico conduzido pela equipe (n = 14, nov./2026) aponta que 85,7% dos respondentes utilizam o celular de 2h a mais de 6h diárias e 71,4% desbloqueiam o aparelho entre 11 e mais de 60 vezes ao dia sem motivo específico.\n"
            "• 92,9% verificam o smartphone durante aulas, reuniões ou estudos (notas 3 a 5) e 92,9% relatam impacto negativo na produtividade.\n"
            "• 85,7% necessitam de 1 a mais de 15 minutos para retomar a concentração após cada interrupção (alternância de contexto).\n"
            "• Os principais focos de dispersão são Redes Sociais (78,6%) e Vídeos Curtos (50,0%). Recursos passivos como 'Não Perturbe' (utilizado por 64,3%) mostram-se insuficientes para conter o hábito de desbloqueio automático.",
        ],
        [
            "POR QUÊ?",
            "2. Objetivo SMART",
            "Desenvolver e validar, até 07/12/2026, um protótipo funcional (MVP) para Android do aplicativo Coffee Break, contendo temporizador configurável, bloqueio de aplicativos com lista de exceções (Whitelist), janela de tolerância de 5 segundos contra desbloqueio involuntário, progressão visual de cafeteria e histórico local, com custo financeiro de R$ 0,00.",
        ],
        [
            "POR QUÊ?",
            "3. Benefícios (Futuro)",
            "• Redução das interrupções voluntárias e involuntárias durante blocos de estudo e programação.\n"
            "• Diminuição do tempo perdido em alternância de contexto (5 a 15 minutos por distração evitada).\n"
            "• Preservação de canais de comunicação essenciais (trabalho/suporte e família) por meio da lista de exceções.\n"
            "• Aumento da adesão ao método Pomodoro por meio de feedback visual imediato.",
        ],
        [
            "O QUÊ?",
            "4. Produto",
            "Aplicativo mobile nativo/híbrido para plataforma Android (Coffee Break — versão MVP acadêmico) com persistência local de dados.",
        ],
        [
            "O QUÊ?",
            "5. Requisitos",
            "• RF01: Temporizador de foco e pausa configurável (25/5 min, 45/10 min ou personalizado).\n"
            "• RF02: Bloqueio temporário de aplicativos selecionados com atalhos para as categorias Redes Sociais e Vídeos Curtos.\n"
            "• RF03: Lista de exceções (Whitelist) para aplicativos de trabalho/suporte técnico e contatos familiares.\n"
            "• RF04: Alerta de tolerância de 5 segundos ao detectar abertura de aplicativo restrito, permitindo retorno imediato à sessão sem perda do ciclo.\n"
            "• RF05: Sistema de pontuação (grãos/moedas) vinculado à evolução visual de uma cafeteria virtual.\n"
            "• RF06: Histórico local (SQLite/Room) de tempo focado e interrupções evitadas.\n"
            "• RNF01: Operação 100% offline, baixo consumo de bateria e interface responsiva.",
        ],
        [
            "QUEM?",
            "6. Stakeholders Externos e Fatores Externos",
            "• Usuários finais: Estudantes universitários e desenvolvedores/profissionais em regime de estudo ou suporte.\n"
            "• Patrocinador acadêmico / Avaliador: Professor da disciplina de Gestão de Projetos.\n"
            "• Fator externo técnico: Políticas de permissão do sistema Android (UsageStatsManager e sobreposição de tela).",
        ],
        [
            "QUEM?",
            "7. Equipe",
            f"• {TEAM['diretor']['full']}: Diretor do Projeto e Desenvolvedor Core Android (Arquitetura, serviço de bloqueio, persistência local e integração).\n"
            f"• {TEAM['frontend']['full']}: Desenvolvedor Front-End e Lógica de Gamificação (Telas, temporizador, sistema de moedas e loja).\n"
            f"• {TEAM['uiux']['full']}: Designer de UI/UX e Ilustrador de Assets (Fluxo de telas no Figma, identidade visual e ativos gráficos).\n"
            f"• {TEAM['qa']['full']}: Analista de Qualidade (QA), Pesquisa UX e Documentação (Testes em dispositivos, documentação A2 e métricas).",
        ],
        [
            "COMO?",
            "8. Premissas",
            "• Disponibilidade média de 6 a 8 horas semanais por integrante.\n"
            "• Utilização de ferramentas gratuitas (Android Studio, VS Code, Figma Educacional, Git/GitHub).\n"
            "• Concessão manual pelo usuário das permissões de uso do Android durante o onboarding.",
        ],
        [
            "COMO?",
            "9. Grupo de Entregas",
            "• E1: Iniciação e Pesquisa Empírica (PMC, TAP, Atas e Pesquisa n = 14).\n"
            "• E2: Planejamento e Design (EAP, Cronograma Gantt, Design Thinking e Protótipo Figma).\n"
            "• E3: Desenvolvimento Core Android (Temporizador, Serviço de Bloqueio, Regra de 5s e Banco Local).\n"
            "• E4: Gamificação e Interface (Cafeteria evolutiva, Loja e Modo Pausa).\n"
            "• E5: Testes, Validação e Apresentação Final A2.",
        ],
        [
            "COMO?",
            "10. Restrições",
            "• Prazo fixo e improrrogável: entrega final até 07/12/2026 (8 semanas).\n"
            "• Orçamento: R$ 0,00 (proibição de uso de APIs pagas ou servidores em nuvem pagos).\n"
            "• Escopo restrito exclusivamente à plataforma Android (sem versão iOS ou sincronização em nuvem no MVP).",
        ],
        [
            "QUANDO E QUANTO?",
            "11. Riscos",
            "• R01 (Alto): Restrições do Android encerrarem o serviço de monitoramento em segundo plano (Mitigação: uso de Foreground Service e guia de permissão).\n"
            f"• R02 (Alto): Sobrecarga de atividades de final de semestre (Mitigação: código concentrado em {TEAM['diretor']['short']} e {TEAM['frontend']['short']}, escopo fechado via MoSCoW).\n"
            "• R03 (Médio): Atraso na produção de gráficos da cafeteria (Mitigação: uso de vetores livres sob licença CC0).",
        ],
        [
            "QUANDO E QUANTO?",
            "12. Linha do Tempo (Marcos)",
            "• M1 (26/10/2026): TAP, PMC e Kick-off concluídos.\n"
            "• M2 (06/11/2026): Pesquisa empírica (n = 14), EAP e Wireframes concluídos.\n"
            "• M3 (23/11/2026): Motor de foco, bloqueio e regra de 5s operacionais.\n"
            "• M4 (30/11/2026): Gamificação integrada ao núcleo.\n"
            "• M5 (07/12/2026): Testes finais e entrega A2.",
        ],
        [
            "QUANDO E QUANTO?",
            "13. Custos",
            "• Custo financeiro direto: R$ 0,00 (uso de infraestrutura própria e softwares gratuitos).\n"
            "• Esforço estimado: 160 horas-aula acumuladas (4 integrantes x 5h/semana x 8 semanas).",
        ],
    ]

    add_styled_table(doc, headers, rows, col_widths_cm=[3.2, 4.1, 9.79], bold_first_col=True)

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "01_PMC_Completo_Coffee_Break_A2.docx"
    doc.save(out_path)
    return out_path


def generate_pmc_html(output_dir: Path = OUTPUT_DIR) -> Path:
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Project Model Canvas — Coffee Break (Avaliação A2)</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: Arial, Helvetica, sans-serif;
    background: #e5e7eb;
    color: #111827;
    padding: 24px;
    line-height: 1.45;
  }}
  .sheet {{
    max-width: 1380px;
    margin: 0 auto;
    background: #ffffff;
    border: 1px solid #9ca3af;
    padding: 24px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
  }}
  .doc-header {{
    border: 1px solid #1f2937;
    margin-bottom: 18px;
  }}
  .doc-header-top {{
    background: #1f2937;
    color: #ffffff;
    padding: 12px 16px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .doc-header-top h1 {{ font-size: 18px; font-weight: 700; letter-spacing: 0.3px; }}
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

  .canvas-grid {{
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 0;
    border-top: 2px solid #1f2937;
    border-left: 2px solid #1f2937;
    margin-bottom: 24px;
  }}
  .col {{
    display: flex;
    flex-direction: column;
    border-right: 2px solid #1f2937;
  }}
  .col-header {{
    background: #374151;
    color: #ffffff;
    font-size: 12px;
    font-weight: 700;
    text-align: center;
    padding: 6px;
    border-bottom: 1px solid #1f2937;
    text-transform: uppercase;
  }}
  .block {{
    padding: 12px;
    border-bottom: 2px solid #1f2937;
    flex: 1;
    font-size: 12px;
  }}
  .block h3 {{
    font-size: 12.5px;
    font-weight: 700;
    color: #1f2937;
    text-transform: uppercase;
    margin-bottom: 8px;
    padding-bottom: 4px;
    border-bottom: 1px solid #d1d5db;
  }}
  .block ul {{ padding-left: 16px; }}
  .block li {{ margin-bottom: 5px; }}

  .sec-title {{
    font-size: 15px;
    font-weight: 700;
    color: #1f2937;
    margin: 20px 0 10px;
    padding-bottom: 4px;
    border-bottom: 2px solid #1f2937;
    text-transform: uppercase;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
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
  @media (max-width: 1024px) {{
    .canvas-grid, .doc-meta {{ grid-template-columns: 1fr; }}
  }}
</style>
</head>
<body>
<div class="sheet">
  <div class="doc-header">
    <div class="doc-header-top">
      <h1>PROJECT MODEL CANVAS — PROJETO COFFEE BREAK (AVALIAÇÃO A2)</h1>
      <span>Código: GP-A2-PMC-01 | Versão: 1.2 | Data: 17/11/2026</span>
    </div>
    <div class="doc-meta">
      <div><strong>Curso:</strong> Engenharia de Computação (IFF)</div>
      <div><strong>Disciplina:</strong> Gestão de Projetos (2026/2)</div>
      <div><strong>Diretor e Dev Core:</strong> {TEAM['diretor']['short']}</div>
      <div><strong>Pitch Técnico:</strong> App Android de controle de foco com bloqueio seletivo, tolerância de 5s e gamificação em cafeteria virtual.</div>
    </div>
  </div>

  <div class="canvas-grid">
    <!-- Coluna 1: POR QUE -->
    <div class="col">
      <div class="col-header">1. Por Quê?</div>
      <div class="block">
        <h3>Justificativas (Passado)</h3>
        <ul>
          <li>Levantamento empírico (n = 14, nov./2026) indica que <strong>85,7%</strong> usam o smartphone de 2h a &gt;6h/dia e <strong>71,4%</strong> acionam o aparelho de 11 a &gt;60 vezes/dia sem motivo específico.</li>
          <li><strong>92,9%</strong> verificam o celular em aulas, reuniões ou estudos e <strong>92,9%</strong> apontam perda de produtividade.</li>
          <li><strong>85,7%</strong> levam de 1 a &gt;15 min para retomar a concentração após cada interrupção.</li>
          <li>Principais fontes de dispersão: <strong>Redes Sociais (78,6%)</strong> e <strong>Vídeos Curtos (50,0%)</strong>.</li>
          <li>Controles passivos como "Não Perturbe" (já usado por 64,3%) não contêm o desbloqueio por hábito reflexo.</li>
        </ul>
      </div>
      <div class="block">
        <h3>Objetivo SMART</h3>
        <p>Desenvolver e validar, até <strong>07/12/2026</strong>, um protótipo funcional (MVP) para Android do aplicativo Coffee Break, com bloqueio seletivo de aplicativos, lista de exceções, tolerância de 5s contra reflexo, progressão de cafeteria virtual e histórico local, com orçamento de <strong>R$ 0,00</strong>.</p>
      </div>
      <div class="block">
        <h3>Benefícios (Futuro)</h3>
        <ul>
          <li>Redução das interrupções durante blocos de estudo e desenvolvimento.</li>
          <li>Mitigação do tempo perdido em alternância de contexto (5 a 15 min por distração evitada).</li>
          <li>Manutenção segura de canais de trabalho/suporte e contatos de emergência via Whitelist.</li>
        </ul>
      </div>
    </div>

    <!-- Coluna 2: O QUE -->
    <div class="col">
      <div class="col-header">2. O Quê?</div>
      <div class="block" style="flex:0.4;">
        <h3>Produto</h3>
        <p>Aplicativo mobile para plataforma <strong>Android</strong> (Coffee Break — versão MVP acadêmico) com persistência local em banco de dados SQLite/Room.</p>
      </div>
      <div class="block" style="flex:1.6;">
        <h3>Requisitos Técnicos</h3>
        <ul>
          <li><strong>RF01:</strong> Temporizador configurável (25/5 min, 45/10 min ou personalizado).</li>
          <li><strong>RF02:</strong> Bloqueio temporário com atalhos rápidos para Redes Sociais e Vídeos Curtos.</li>
          <li><strong>RF03:</strong> Lista de exceções (Whitelist) para trabalho/suporte técnico e família.</li>
          <li><strong>RF04:</strong> Alerta de tolerância de 5 segundos ao detectar abertura involuntária de app restrito.</li>
          <li><strong>RF05:</strong> Sistema de moedas/grãos e evolução visual da cafeteria virtual.</li>
          <li><strong>RF06:</strong> Histórico local de sessões e interrupções evitadas.</li>
          <li><strong>RNF01:</strong> Operação 100% offline e baixo consumo de recursos.</li>
        </ul>
      </div>
    </div>

    <!-- Coluna 3: QUEM -->
    <div class="col">
      <div class="col-header">3. Quem?</div>
      <div class="block">
        <h3>Stakeholders e Fatores Externos</h3>
        <ul>
          <li><strong>Usuários finais:</strong> Estudantes universitários e profissionais em atividades de foco ou suporte técnico.</li>
          <li><strong>Avaliador / Patrocinador:</strong> Professor da disciplina de Gestão de Projetos.</li>
          <li><strong>Fator externo:</strong> Permissões de sistema do Android (UsageStatsManager e Overlay).</li>
        </ul>
      </div>
      <div class="block">
        <h3>Equipe e Funções</h3>
        <ul>
          <li><strong>{TEAM['diretor']['full']}:</strong> Diretor do Projeto e Desenvolvedor Core Android (Arquitetura, serviço de bloqueio, regra de 5s, Whitelist e banco local).</li>
          <li><strong>{TEAM['frontend']['full']}:</strong> Desenvolvedor Front-End e Lógica de Gamificação (Telas, temporizador, moedas e loja).</li>
          <li><strong>{TEAM['uiux']['full']}:</strong> Designer de UI/UX e Ilustrador de Assets (Wireframes, Figma e ativos visuais).</li>
          <li><strong>{TEAM['qa']['full']}:</strong> Analista de Qualidade (QA), Pesquisa UX e Documentação.</li>
        </ul>
      </div>
    </div>

    <!-- Coluna 4: COMO -->
    <div class="col">
      <div class="col-header">4. Como?</div>
      <div class="block">
        <h3>Premissas</h3>
        <ul>
          <li>Dedicação média de 6 a 8h semanais por integrante.</li>
          <li>Uso exclusivo de ferramentas gratuitas (Android Studio, VS Code, Figma Educacional, Git).</li>
          <li>Concessão manual de permissões de monitoramento pelo usuário no onboarding.</li>
        </ul>
      </div>
      <div class="block">
        <h3>Grupo de Entregas (EAP)</h3>
        <ul>
          <li><strong>1.0:</strong> Iniciação (PMC, TAP, Atas e Pesquisa n = 14).</li>
          <li><strong>2.0:</strong> Planejamento e UI/UX (EAP, Gantt, Design Thinking e Figma).</li>
          <li><strong>3.0:</strong> Núcleo Android (Banco local, Bloqueio, Regra de 5s e Whitelist).</li>
          <li><strong>4.0:</strong> Front-End e Gamificação (Cafeteria, Loja e Histórico).</li>
          <li><strong>5.0:</strong> Testes, Validação de Conceito e Entrega Final A2.</li>
        </ul>
      </div>
      <div class="block">
        <h3>Restrições</h3>
        <ul>
          <li>Prazo limite improrrogável: <strong>07/12/2026</strong>.</li>
          <li>Orçamento: <strong>R$ 0,00</strong>.</li>
          <li>Escopo restrito à plataforma Android, sem servidores externos.</li>
        </ul>
      </div>
    </div>

    <!-- Coluna 5: QUANDO E QUANTO -->
    <div class="col">
      <div class="col-header">5. Quando e Quanto?</div>
      <div class="block">
        <h3>Riscos Identificados</h3>
        <ul>
          <li><strong>R01 (Alto):</strong> Encerramento do serviço em segundo plano pelo Android (Mitigação: uso de Foreground Service).</li>
          <li><strong>R02 (Alto):</strong> Sobrecarga acadêmica no fim do semestre (Mitigação: priorização MoSCoW e divisão entre {TEAM['diretor']['short']} e {TEAM['frontend']['short']}).</li>
          <li><strong>R03 (Médio):</strong> Atraso em ativos gráficos (Mitigação: uso de bibliotecas vetoriais abertas).</li>
        </ul>
      </div>
      <div class="block">
        <h3>Linha do Tempo (8 Semanas)</h3>
        <ul>
          <li><strong>M1 (26/10):</strong> TAP, PMC e Kick-off [Concluído].</li>
          <li><strong>M2 (06/11):</strong> Pesquisa (n = 14) e EAP [Concluído].</li>
          <li><strong>M3 (17/11):</strong> Design Thinking e Wireframes [Concluído].</li>
          <li><strong>M4 (27/11):</strong> Bloqueio Android + Gamificação.</li>
          <li><strong>M5 (07/12):</strong> Testes finais e Entrega A2.</li>
        </ul>
      </div>
      <div class="block">
        <h3>Custos</h3>
        <ul>
          <li><strong>Custo financeiro:</strong> R$ 0,00.</li>
          <li><strong>Esforço técnico:</strong> 160 horas-aula acumuladas pela equipe.</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="sec-title">Anexo Empírico: Consolidação da Pesquisa de Hábitos (RespostasPesquisa.csv, n = 14)</div>
  <table>
    <thead>
      <tr>
        <th>Indicador Levantado (03/11/2026 a 06/11/2026)</th>
        <th>Distribuição na Amostra (n = 14)</th>
        <th>Repercussão no Projeto</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Tempo diário de uso do smartphone</td>
        <td>85,7% (12/14) utilizam entre 2h e mais de 6h/dia (42,9% acima de 4h/dia).</td>
        <td>Fundamenta a relevância do problema no bloco de Justificativas.</td>
      </tr>
      <tr>
        <td>Acionamentos diários sem motivo específico</td>
        <td>71,4% (10/14) pegam o celular de 11 a mais de 60 vezes/dia; 50% ao acordar.</td>
        <td>Origina o requisito RF04 (janela de tolerância de 5s contra reflexo).</td>
      </tr>
      <tr>
        <td>Categorias de aplicativos de maior dispersão</td>
        <td>Redes Sociais (78,6%), Vídeos Curtos (50,0%) e Mensagens (35,7%).</td>
        <td>Origina o requisito RF02 (seletores rápidos por categoria).</td>
      </tr>
      <tr>
        <td>Perda de foco em estudos e tempo de retomada</td>
        <td>92,9% distraem-se em aulas/estudos; 85,7% levam de 1 a &gt;15 min para retomar o foco.</td>
        <td>Fundamenta as métricas do histórico local (RF06).</td>
      </tr>
      <tr>
        <td>Limitação de controles passivos e chamados de trabalho</td>
        <td>64,3% já usam "Não Perturbe"; relato qualitativo aponta interrupções por chamados de suporte.</td>
        <td>Valida o requisito RF03 (Whitelist para canais de trabalho e emergência).</td>
      </tr>
    </tbody>
  </table>
</div>
</body>
</html>
"""
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "01_PMC_Completo_Coffee_Break_A2.html"
    out_path.write_text(html, encoding="utf-8")
    return out_path


if __name__ == "__main__":
    p1 = generate_pmc_docx()
    p2 = generate_pmc_html()
    print(f"Gerados: {p1.name}, {p2.name}")
