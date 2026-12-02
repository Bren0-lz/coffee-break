# Guia de Estilo Visual — Coffee Break (*Cozy Storybook Village*)

> **Branch:** `design/estilo-cozy`  
> **Direção artística:** Ilustração 2D/2.5D de livro infantil em aquarela e guache com **mapa vivo navegável** (referência de estilo e atmosfera: *Cats & Soup*; navegação espacial por estações: *Cats & Soup* + *Clash of Clans*), **100% na temática de cafeteria artesanal e foco** (sem gatos).

---

## 1. Referências Visuais e Assets Gerados

### Referências de Telas
- **Tela 01 — Mapa Vivo Navegável (Vila do Café):** [`references/02_mapa_vivo_vila_do_cafe.jpg`](references/02_mapa_vivo_vila_do_cafe.jpg)
- **Estudo Complementar (Interior da Cafeteria):** [`references/01_tela_interna_cafeteria.jpg`](references/01_tela_interna_cafeteria.jpg)
- **Telas 02 e 03 — Bloqueio/Whitelist e Barreira de 5s:** [`references/03_ui_bloqueio_e_alerta_5s.jpg`](references/03_ui_bloqueio_e_alerta_5s.jpg)
- **Telas 04 e 05 — Loja da Vila e Histórico Local:** [`references/04_ui_loja_e_historico.jpg`](references/04_ui_loja_e_historico.jpg)

### Sprites Isolados em PNG Transparente (`design/assets/stations/`)
- `espresso_pavilion.png` — Pavilhão de Espresso com deck para o barista animado
- `coffee_roastery.png` — Torrefação Artesanal com sacos de grãos
- `bakery_stall.png` — Confeitaria com croissants, bolo e varal de luzes
- `coffee_garden.png` — Horta de Café com arbustos e cerejas de café
- `reading_patio.png` — Pátio de Leitura com mesas e lampiões
- `reading_bench.png` — Banco independente com orientação e ocupação
- `cozy_tree.png` — Árvore de Descanso onde os clientes fazem uma pausa após o pedido

---

## 2. Pilares de Direção de Arte

1. **Contorno orgânico quente (nunca preto puro):**  
   Todas as linhas de desenho, bordas de cards e ícones usam marrom-café escuro (`#4A3528`), com espessura entre `1.5px` (detalhes internos) e `2.5px` (silhuetas principais e botões).
2. **Textura suave de papel e aquarela:**  
   Preenchimentos com leves gradientes orgânicos, grão sutil de papel e sombras quentes translúcidas — evitando aspecto plástico, neon ou *flat design* frio.
3. **Paleta pastel terrosa (baixo cansaço visual):**  
   Verdes sálvia (`#C5D89D`, `#A8C482`), creme de leite (`#FAF3E8`), madeira/caramelo (`#D6A87C`, `#C88A4B`) e terracota suave (`#CF7654`).
4. **Iluminação Dia & Noite:**  
   - **Dia:** luz solar dourada difusa vinda do topo-direito (`#FFF4C7`).  
   - **Noite:** véu lilás-escuro suave sobre o terreno com **lampiões e varais de luzes** brilhando em âmbar quente (`#FFD573`), criando pontos focais acolhedores.
5. **Vida diegética ("Juice" silencioso):**  
   Vapor contínuo subindo das máquinas/xícaras, folhas balançando lentamente, onomatopeias desenhadas flutuando no cenário (`FSHHH`, `CRUNCH`, `PING`) e pequenos baristas/clientes lendo e tomando café.

---

## 3. Paleta de Cores (Resumo)

| Token | Hex | Uso Principal |
| :--- | :--- | :--- |
| `--ink-outline` | `#4A3528` | Contornos ilustrados, títulos, texto principal |
| `--ink-secondary` | `#7C5E4A` | Subtítulos, rótulos secundários |
| `--surface-cream` | `#FAF3E8` | Cards, badges de HUD, modal/folhas inferiores |
| `--surface-wood-light` | `#D6A87C` | Balcões, decks de madeira, telhados |
| `--accent-caramel` | `#C88A4B` | Botão principal (`Foco • 25:00`), ações primárias |
| `--accent-terracotta` | `#CF7654` | Chips ativos, toldos listrados, aviso acolhedor de 5s |
| `--semantic-xp` | `#7FB069` | Barra de XP da Vila do Café e Whitelist segura |
| `--semantic-coin` | `#F2C14E` | *Coffee Coins* (ícone de moeda com grão de café) |
| `--world-grass-light` | `#C5D89D` | Clareira iluminada da Vila do Café |

Arquivo completo de tokens pronto para Android/Figma/Web: [`tokens.json`](tokens.json) e [`tokens.css`](tokens.css).

---

## 4. Arquitetura da Tela Inicial (Mapa Vivo)

- **~85% da viewport dedicada ao cenário vivo:** o usuário pode **arrastar (pan)** e **aproximar/afastar (zoom)** livremente pela Vila do Café.
- **HUD flutuante mínimo:**
  - **Topo esquerdo:** Badge arredondado `Nv. 2 • Vila do Café` + barra de XP.
  - **Topo direito:** Saldo de *Coffee Coins* + alternador rápido Dia/Noite e Som ambiente.
  - **Base flutuante:** Botão central tátil `Foco • 25:00` cercado pelos 4 atalhos circulares ilustrados (`Construir`, `Bloqueio`, `Loja`, `Histórico`).
- **Estações da Vila do Café (toque para inspecionar; melhorias entram em etapa posterior):**
  1. **Pavilhão de Espresso** (estação central — vapor + `FSHHH` + barista).
  2. **Torrefação** (grãos torrando + `CRUNCH`).
  3. **Confeitaria** (vitrine de croissants e bolos sob varal de luzes).
  4. **Horta de Café** (arbustos de café com frutos).
  5. **Pátios de Leitura** (mesas de madeira com guarda-sol, lampiões e clientes lendo).
  6. **Lotes de Expansão** (terrenos gramados com plaquinha de madeira, sinalizando espaço futuro para novas construções).
- **Nomes sob demanda:** No app, os rótulos das estações não poluem o mapa — aparecem com animação suave quando o usuário toca em uma estação.

---

## 5. UX das Demais Telas no Mesmo Estilo

- **Overlay de 5 Segundos (`RF04`):** Em vez de um bloqueio vermelho agressivo, usa fundo creme translúcido, xícara quente animada, contagem regressiva suave (`5s`) e mensagem calma (*"Seu café ainda está passando... voltar ao foco?"*).
- **Bloqueio & Whitelist (`RF02`/`RF03`):** *Quick Chips* em formato pílula com borda marrom suave (`Redes Sociais`, `Vídeos Curtos`) e seção destacada em verde sálvia para a *Whitelist*.
- **Tipografia:** `Fredoka` para números do timer, títulos, badges e onomatopeias; `Nunito` para textos de leitura e listas.

---

## 6. Protótipo Interativo

Abra [`prototype/index.html`](prototype/index.html) em qualquer navegador (desktop ou celular) para testar:
- Pan (arrastar) e Zoom no mapa vivo da Vila do Café;
- Alternância **Dia / Noite** com acendimento dos lampiões;
- Toque em cada estação (incluindo controle individual de som ambiente, inspirado no *Cats & Soup*);
- Temporizador de foco funcional (`25 / 45 / 60 min`) e simulação do **Alerta de 5 Segundos**.
