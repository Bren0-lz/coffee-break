# ☕ Coffee Break — Gestão de Projetos (Avaliação A2)

Repositório oficial de documentação gerencial, pesquisa empírica, concepção (*Design Thinking*) e scripts geradores de artefatos do projeto **Coffee Break**, desenvolvido na disciplina de **Gestão de Projetos (2026/2)** do curso de **Bacharelado em Engenharia de Computação — Instituto Federal Fluminense (IFF), Campus Bom Jesus do Itabapoana**.

> **Proposta de Valor:** Aplicativo mobile Android (100% offline e custo R$ 0,00) de gestão de tempo e foco gamificado para estudantes e profissionais de tecnologia, combinando **bloqueio seletivo de aplicativos distratores**, **lista de exceções (*Whitelist*)**, **barreira anti-reflexo de 5 segundos** e **evolução visual de uma cafeteria virtual**.

---

## Aplicativo Android

A primeira versão jogável está em [mobile/](mobile/). Escolha uma sessão de 15, 25, 50, 90 ou 120 minutos. Cada minuto completo rende 1 XP e 2 Coffee Coins, inclusive quando você encerra a sessão antes do prazo. Ao terminar, você pode iniciar uma pausa de 5 minutos. Na loja, 50 moedas transformam o carrinho em um café de esquina. Outras 150 desbloqueiam a varanda.

O SQLite guarda as sessões e as compras no aparelho. Ao reabrir o app, o temporizador usa o horário final salvo para retomar ou concluir a sessão. O histórico mostra os últimos sete dias. Em uma compilação nativa, é possível silenciar interrupções e fixar a cafeteria durante o foco. **Fechar cafeteria** encerra a sessão e libera essas proteções. [Especificação da proteção de foco](docs/protecao-de-foco.md)

Para desenvolver, use Node.js 22.13+ e um aparelho ou emulador Android com o SDK configurado. Na raiz do repositório, execute:

```bash
cd mobile
npm ci
npm test
npm run android
```

Para testar uma compilação autônoma com o JavaScript e as imagens incluídos no aplicativo, execute `npm run android -- --variant release`.

## 👥 Equipe do Projeto

| Integrante | Papel no Projeto | Responsabilidades Principais | Contato Institucional |
| :--- | :--- | :--- | :--- |
| **Breno Luiz Silva do Carmo** | Diretor do Projeto & Dev Core Android | Direção geral, arquitetura Android, `UsageStatsManager`, `Foreground Service`, regra de 5s, *Whitelist* e banco local (SQLite/Room) | `breno.luiz@gsuite.iff.edu.br` |
| **Pablo Fernandes de Oliveira Amorim** | Dev Front-End & Lógica de Gamificação | Interfaces de temporizador, *Quick Chips*, motor de XP/Coffee Coins, loja de itens, modo pausa e tela de histórico | `pablo.amorim@gsuite.iff.edu.br` |
| **Bernardo Ferreira Laviola Branco** | Designer de UI/UX & Ilustrador de Assets | Fluxo de telas e wireframes, protótipo navegável no Figma, *Design System* e ilustração dos 3 estágios da cafeteria | `ferreira.bernardo@gsuite.iff.edu.br` |
| **João Victor de Azevedo Coqui** | Analista de QA, Pesquisa UX & Documentação | Condução e consolidação da pesquisa empírica (`n = 14`), protocolo de Teste de Conceito, testes em aparelhos Android e Atas | `azevedo.coqui@gsuite.iff.edu.br` |

---

## 📊 Diagnóstico Empírico (`data/RespostasPesquisa.csv`, `n = 14`)

O escopo técnico do MVP foi derivado diretamente do levantamento conduzido pela equipe entre **03/11/2026 e 06/11/2026**:

- **85,7%** utilizam o smartphone de **2h a mais de 6h por dia** (42,9% acima de 4h diárias).
- **71,4%** pegam o celular de **11 a mais de 60 vezes ao dia sem motivo específico** (hábito motor/reflexo).
- **92,9%** verificam o aparelho durante aulas, reuniões ou estudos (média `3,50 / 5,00`) e **92,9%** relatam prejuízo direto na produtividade (média `3,79 / 5,00`).
- **85,7%** levam de **1 a mais de 15 minutos** para retomar a concentração após cada interrupção (*context switching*).
- **Maiores vetores de dispersão:** **Redes Sociais (78,6%)**, **Vídeos Curtos (50,0%)** e **Mensagens (35,7%)**.
- **Limitação de controles passivos:** **64,3%** já utilizam o modo *"Não Perturbe"*, mas o silenciamento passivo não impede a abertura compulsiva de aplicativos nem atende quem precisa manter canais de suporte técnico/emergência liberados.

---

## 📱 Escopo do Produto e Requisitos (MoSCoW)

| Código | Requisito | Prioridade | Origem Empírica |
| :--- | :--- | :--- | :--- |
| `RF01` | Temporizador de foco e pausa configurável (15 min a 2h / Pomodoro) | *Must Have* | Estruturação de ciclos fechados de estudo e desenvolvimento |
| `RF02` | Bloqueio temporário com *Quick Chips* (Redes Sociais e Vídeos Curtos) | *Must Have* | Categorias líderes de dispersão: 78,6% e 50,0% |
| `RF03` | Lista de exceções (*Whitelist*) para trabalho/suporte e família | *Must Have* | Demanda de plantão/suporte técnico registrada na amostra |
| `RF04` | Barreira anti-reflexo (janela de tolerância de 5 segundos) | *Must Have* | Mitigação dos 71,4% de desbloqueios involuntários |
| `RF05` | Sistema de XP/Coffee Coins, loja e 3 estágios visuais da cafeteria | *Must Have* | Substituição de restrição passiva por reforço positivo |
| `RF06` | Histórico semanal local em SQLite/Room | *Should Have* | Acompanhamento de horas focadas e interrupções evitadas |
| `RNF01` | Operação 100% offline, dados restritos ao dispositivo e custo zero | *Must Have* | Restrição acadêmica de orçamento R$ 0,00 e privacidade |

---

## 📂 Estrutura do Repositório

```text
coffee-break/
├── data/
│   └── RespostasPesquisa.csv                              # Base empírica coletada pela equipe (n = 14)
├── docs/
│   └── entregas-a2/                                       # Os 9 documentos finais da Avaliação A2
│       ├── 01_PMC_Completo_Coffee_Break_A2.docx           # Project Model Canvas Completo (Word)
│       ├── 01_PMC_Completo_Coffee_Break_A2.html           # Project Model Canvas Visual em 5 colunas (HTML)
│       ├── 02_TAP_Termo_de_Abertura_Coffee_Break_A2.docx  # Termo de Abertura do Projeto — TAP (Word)
│       ├── 03_Atas_de_Reuniao_Coffee_Break_A2.docx        # Registro de 3 Atas de Reunião e Planos de Ação (Word)
│       ├── 04_Cronograma_Gantt_Coffee_Break_A2.xlsx       # Cronograma de 8 semanas + Aba estatística (Excel)
│       ├── 04_EAP_e_Cronograma_Coffee_Break_A2.docx       # Estrutura Analítica do Projeto em 3 níveis (Word)
│       ├── 05_Apresentacao_A2_Coffee_Break.pptx           # Apresentação Executiva A2 em 5 slides 16:9 (PowerPoint)
│       ├── 06_Design_Thinking_Coffee_Break_A2.docx        # Relatório de Design Thinking e Protocolo de Teste (Word)
│       └── 06_Design_Thinking_Coffee_Break_A2.html        # Relatório DT com Wireframes das 5 telas (HTML)
├── scripts/
│   ├── common.py                                          # Metadados da equipe e utilitários de formatação DOCX
│   ├── analisar_pesquisa.py                               # Processamento estatístico de RespostasPesquisa.csv
│   ├── gerar_01_pmc.py                                    # Gerador do PMC Completo (.docx e .html)
│   ├── gerar_02_tap.py                                    # Gerador do Termo de Abertura (.docx)
│   ├── gerar_03_atas.py                                   # Gerador das Atas de Reunião (.docx)
│   ├── gerar_04_eap_cronograma.py                         # Gerador da EAP (.docx) e Cronograma Gantt (.xlsx)
│   ├── gerar_05_apresentacao.py                           # Gerador da Apresentação A2 (.pptx)
│   ├── gerar_06_design_thinking.py                        # Gerador do Relatório de Design Thinking (.docx e .html)
│   └── gerar_todos.py                                     # Orquestrador que valida os dados e gera os 9 documentos
└── requirements.txt                                       # Dependências Python para geração dos documentos
```

---

## ⚙️ Como Executar os Scripts Geradores

1. Instale as dependências em um ambiente Python 3.10+:

```bash
pip install -r requirements.txt
```

2. Para consultar apenas o relatório estatístico da pesquisa empírica (`n = 14`):

```bash
python3 scripts/analisar_pesquisa.py
```

3. Para regerar automaticamente todos os **9 entregáveis da Avaliação A2** em `docs/entregas-a2/`:

```bash
python3 scripts/gerar_todos.py
```
