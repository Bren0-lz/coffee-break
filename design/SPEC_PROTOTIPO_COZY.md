# Especificação Técnica e Visual — Correção do Protótipo Cozy (`Coffee Break`)

> **Branch:** `design/estilo-cozy`  
> **Base de análise:** Repositório `Bren0-lz/coffee-break` (`README.md`, `scripts/gerar_01_pmc.py`, `scripts/gerar_03_atas.py`, `scripts/gerar_04_eap_cronograma.py`, `scripts/gerar_06_design_thinking.py`), captura de tela real do protótipo atual e logs do servidor HTTP.

---

## 1. Diagnóstico Objetivo (O que falhou no protótipo atual)

A análise da captura de tela real e dos logs de requisição (`GET /prototype/` sem nenhuma requisição posterior para `/assets/stations/*.png`) revelou **4 falhas concretas**:

1. **Sprites invisíveis (falha crítica de carregamento):**  
   O uso de `<image href="../assets/stations/*.png">` dentro de `<svg>` inline falhou silenciosamente no ambiente de preview. Resultado: apenas as sombras ovais, caminhos, lotes tracejados e textos (`CRUNCH`, `FSHHH`) apareceram, sem nenhuma construção nem árvore.
2. **Corte de HUD nas bordas direita e inferior:**  
   Os elementos com `position: fixed` (`340`, botões de zoom na direita e rótulos da barra inferior) foram cortados porque o layout não respeitou `100dvw`/`100dvh`, não usou container responsivo com *safe-area* e não isolou a proporção mobile (`9:16`) em telas desktop.
3. **Cenário artificial ("adesivos sobre gradiente chapado"):**  
   Duas elipses verdes chapadas sobre fundo CSS não entregam a atmosfera pintada à mão de *Cats & Soup*. Falta um **terreno ilustrado contínuo em aquarela** (grama texturizada, clareira, borda de floresta e caminhos integrados).
4. **Lacunas em relação aos requisitos do repositório (`coffee-break`):**  
   Comparando o protótipo com `01_PMC_Completo` e `06_Design_Thinking`:
   - Faltou o **Modo Pausa (5 min)** pós-ciclo (`RF01` / Tela 04);
   - Faltou a demonstração dos **3 estágios visuais da cafeteria** (`RF05`);
   - Faltou o 3º indicador do **Histórico Local** (`Tempo preservado`, especificado na Tela 05 de `gerar_06_design_thinking.py`);
   - Dependência de Google Fonts externo conflita com o princípio **100% offline** (`RNF01`).

---

## 2. Alinhamento Obrigatório com o Escopo do Repositório

| Requisito (Repo) | Especificação no Protótipo Corrigido |
| :--- | :--- |
| **`RF01` Temporizador & Pausa** | Seletor `25/5`, `45/10`, `60/15` min; contagem ativa no HUD sem cobrir o mapa; transição automática para **Tela 04 (Resumo + Iniciar Pausa 05:00)** ao concluir o ciclo. |
| **`RF02` Bloqueio + Quick Chips** | Tela 02 com *Quick Chips* táteis (`Redes Sociais` e `Vídeos Curtos`) + lista de apps com switches arredondados. |
| **`RF03` Whitelist** | Bloco destacado em verde sálvia na Tela 02 com apps/grupos liberados (`Trabalho / Suporte` e `Família`). |
| **`RF04` Tolerância de 5s** | Overlay acolhedor (Tela 03) com fundo desfocado, xícara fumegante, contagem regressiva real de `5 → 0`, botão `Voltar ao Foco` (preserva ciclo) e estado de ciclo interrompido caso chegue a `0`. |
| **`RF05` Cafeteria (3 Estágios) + Moedas** | Seletor discreto de visualização de estágio (`Estágio 1`, `2`, `3`) para validar a progressão visual da Vila do Café + saldo de *Coffee Coins* + preview da Loja (melhorias/compras ficam para a etapa seguinte). |
| **`RF06` Histórico Local** | Tela 05 com gráfico de barras semanal (`Seg`–`Dom`) e os **3 indicadores** do Design Thinking: *Horas focadas*, *Interrupções bloqueadas* e *Tempo preservado*. |
| **`RNF01` 100% Offline & Mobile-first** | Zero dependência obrigatória de CDN/fontes externas; todos os assets carregados localmente de forma garantida; layout projetado para Android `9:16` (`390×844`). |

---

## 3. Arquitetura de Renderização do Mapa Vivo

### 3.1. Por que abandonar `<svg><image href="../..."></svg>`
- Caminhos relativos subindo diretório (`../`) dentro de `<svg><image>` quebram facilmente em proxies de preview, `file://` e WebViews.
- **Solução adotada:**
  1. Colocar o mapa em um **palco HTML/CSS + Canvas/Camadas `<img>` nativas** (ou empacotar os assets diretamente dentro da pasta `design/prototype/assets/` com caminho relativo local `./assets/...`, **e** gerar uma versão *bundle* autossuficiente se necessário).
  2. Usar um **terreno ilustrado base (`terrain_base.png` / `.jpg`)** em aquarela (clareira gramada com textura de papel, caminhos de pedra/madeira já harmonizados e luz solar suave), em vez de elipses vetoriais chapadas.
  3. Posicionar cada estação e árvore como **camadas `<img>` com `z-index` ordenado pelo eixo Y** (*isometric depth sorting*), com verificação explícita de `onload`/`onerror` (zero falha silenciosa).

### 3.2. Estrutura de Camadas do Mundo
| Camada | Conteúdo | Comportamento |
| :--- | :--- | :--- |
| **Layer 0 — Terreno** | Mapa base aquarelado (`1200×1200`) com clareira, grama texturizada, caminhos e iluminação solar | Move e escala junto com a câmera |
| **Layer 1 — Lotes & Sombras** | Sombras suaves de contato + terrenos vazios com plaquinha `+` | Clicáveis para pré-visualização de expansão futura |
| **Layer 2 — Estações & Árvores** | Sprites PNG transparentes (`espresso_pavilion`, `coffee_roastery`, `bakery_stall`, `coffee_garden`, `reading_patio`, `cozy_tree`) ordenados por profundidade Y | Hover/toque com *squash & stretch* suave; visibilidade condicionada ao **Estágio 1 / 2 / 3** |
| **Layer 3 — Vida Diegética** | Partículas leves em CSS/Canvas: vapor subindo, folhas suaves ao vento e onomatopeias (`FSHHH`, `CRUNCH`) posicionadas exatamente sobre a chaminé/máquina de cada sprite | Animação contínua de baixa frequência (calma) |
| **Layer 4 — HUD Flutuante** | Topo (Nível/XP + Moedas), Controles discretos e Base (Dock + Botão `Foco`) | Fixada **dentro do container da viewport**, nunca estourando as bordas |

### 3.3. Câmera (Pan & Zoom estilo *Cats & Soup* / *Clash of Clans*)
- **Estado inicial enquadrado:** A câmera inicia centralizada no **Pavilhão de Espresso** com zoom calculado dinamicamente pelo tamanho da tela (`scale` inicial que preenche a tela sem mostrar borda vazia).
- **Pan (arrastar):** Mouse e toque (`pointer events`) com inércia leve e *clamping* rigoroso para nunca arrastar para fora do mapa.
- **Zoom:** Roda do mouse, gestos de pinça (*pinch-to-zoom* com 2 dedos) e botões discretos `+` / `−` / `⌖` dentro da área segura.

---

## 4. Especificação de Layout Responsivo & Safe Area (Fim dos Cortes)

- **Em telas desktop (`width > 520px`):**  
  Exibir o protótipo dentro de um **viewport mobile centralizado** (`max-width: 430px`, `height: min(860px, calc(100dvh - 24px))`, bordas arredondadas suaves, sobre fundo creme neutro `#EFE6D8`), garantindo que o avaliador veja **exatamente** a proporção Android `9:16` sem nenhum elemento cortado.
  - Opcional: botão discreto no canto externo do desktop para alternar entre **Modo Mobile (9:16)** e **Tela Cheia**.
- **Em telas mobile (`width <= 520px`):**  
  Ocupa `100dvw × 100dvh` com `padding: env(safe-area-inset-*)`, `overflow: hidden` e HUD posicionada via `position: absolute` relativa ao container do app (nunca vazando fora da tela).
- **Hierarquia da HUD:**
  - **Topo:** Esquerda = `Nv. 2 • Vila do Café` + barra XP; Direita = `☕ 340` + botão de som ASMR (`🔇`/`🔊`).
  - **Base:** Dock compacto em largura fluida (`width: calc(100% - 24px)`) com `Construir`, `Bloqueio`, botão central **`Foco • 25:00`**, `Loja` e `Histórico` — todos os rótulos garantidamente visíveis acima da margem inferior (`bottom: 12px`).

---

## 5. Progressão Visual dos 3 Estágios (`RF05`)

Para validar visualmente o requisito de evolução da cafeteria sem implementar ainda a lógica completa de compras/upgrades:
- **Estágio 1 (Cafeteria Inicial):** Pavilhão de Espresso + Horta de Café + 4 terrenos de expansão vazios com plaquinha `+`.
- **Estágio 2 (Cafeteria Artesanal):** + Torrefação + Pátio de Leitura + 2 terrenos de expansão.
- **Estágio 3 (Vila do Café Completa):** + Confeitaria com varal de luzes + todos os caminhos e decoração de jardim ativos.

Um seletor discreto de preview (ex.: dentro do modal `Construir` ou no cabeçalho de teste) permite alternar entre os 3 estágios instantaneamente para inspeção da equipe e para o **Teste de Conceito (Etapa 5)**.

---

## 6. Critérios de Aceite (Checklist de Verificação)

Antes de considerar o protótipo corrigido e pronto para revisão:
1. **Carregamento de Assets:** 100% dos sprites (`espresso_pavilion`, `coffee_roastery`, `bakery_stall`, `coffee_garden`, `reading_patio`, `cozy_tree` + `terrain_base`) carregam com `naturalWidth > 0` tanto via servidor HTTP quanto abrindo o arquivo localmente.
2. **Integridade de Layout (Zero Corte):** Em `390×844` (Android padrão) e `1280×800` (desktop), nenhum botão, texto, contador ou rótulo da HUD é cortado nas 4 bordas.
3. **Qualidade Visual:** O terreno tem acabamento aquarelado contínuo coerente com os sprites e com a referência `02_mapa_vivo_vila_do_cafe.jpg`.
4. **Fluxo das 5 Telas:** É possível navegar pelo mapa, alternar Estágios 1/2/3, configurar Bloqueio/Whitelist, iniciar Foco, testar Alerta de 5s, concluir um ciclo (com opção de testar conclusão rápida no protótipo) → entrar no Modo Pausa 5 min, e ver o Histórico com as 3 métricas.
5. **Offline-first:** Funciona integralmente sem internet (fallback tipográfico arredondado nativo quando offline).
