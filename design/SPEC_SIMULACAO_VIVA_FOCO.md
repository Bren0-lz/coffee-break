# Especificação Técnica e de Design — Simulação Viva da Cafeteria no Modo Foco

> **Branch:** `design/estilo-cozy`  
> **Escopo:** Comportamento autônomo da Vila do Café entre os estados **Fechada** (sem foco) e **Aberta em Funcionamento** (durante o Modo Foco `RF01`), servindo tanto para o protótipo interativo (`design/prototype/index.html`) quanto como especificação de referência para a implementação Android (`RF05` / `RNF01`).

---

## 1. Princípio de Design (Psicologia do Foco)

A pesquisa empírica do repositório (`RespostasPesquisa.csv`, `n = 14`) mostrou que **71,4%** pegam o celular por reflexo motor e **64,3%** já usam "Não Perturbe" sem resultado. A simulação viva ataca exatamente esse comportamento:

1. **Sem foco = Cafeteria Fechada (estado passivo):** nenhum cliente andando, nenhum pedido, nenhuma moeda subindo — ambiente silencioso e em repouso.
2. **Com foco = Cafeteria Aberta (estado vivo e autônomo):** a vila "abre as portas", clientes entram pelos caminhos, fazem pedidos, funcionários preparam e entregam, e sobem partículas visuais de **moedinha (`+☕`) e `+XP`** quando cada cliente finaliza e sai.
3. **Zero interação obrigatória (`pointer-events: none`):** o usuário **não precisa tocar em nada** para atender clientes ou coletar moedas. A função da simulação é criar **apego visual positivo** — se o usuário pegar o celular por reflexo e vir a cafeteria funcionando sozinha, não vai querer interromper o ciclo e "fechar a loja".

---

## 2. Máquina de Estados Global da Cafeteria (`ShopState`)

| Estado | Quando ocorre | Comportamento da Vila |
| :--- | :--- | :--- |
| **`CLOSED`** | Estado inicial / fora de foco | Placa discreta `Fechado` próxima ao Pavilhão; zero NPCs clientes; funcionário em repouso; onomatopeias (`FSHHH`/`CRUNCH`) desativadas; loop de spawn parado. |
| **`OPEN_FOCUSING`** | Usuário inicia ciclo (`RF01`) | Placa muda para `Aberto`; onomatopeias e vapor ativam; spawner gera clientes conforme o Estágio (1, 2 ou 3); funcionários atendem e entregam; partículas `+☕` e `+XP` sobem a cada cliente satisfeito. |
| **`PAUSED_BREAK`** | Ciclo concluído → Modo Pausa (`5/10/15 min`) | Novos clientes param de entrar; clientes já presentes concluem a bebida pacificamente e saem; clima de intervalo/descanso. |
| **`INTERRUPTED`** | Ciclo cancelado ou tolerância de 5s (`RF04`) zerada | Placa volta para `Fechado`; clientes presentes exibem reação suave (`...`) e caminham até a saída (sem desaparecer abruptamente); ao esvaziar, volta a `CLOSED`. |

---

## 3. Grafo de Navegação (Waypoints sobre `terrain_base.jpg`)

Para evitar que NPCs atravessem árvores, telhados ou flutuem fora dos caminhos, todo deslocamento ocorre sobre um **grafo fixo de waypoints** no espaço `1000 × 1000` do mapa:

| Nó (ID) | Coordenada `(x, y)` | Papel no Mapa | Estágio Mín. |
| :--- | :--- | :--- | :--- |
| `ENTRANCE` | `(430, 910)` | Entrada/saída pelo caminho de pedras sul | 1 |
| `PATH_SOUTH` | `(425, 760)` | Curva sul das pedras | 1 |
| `PATH_JUNCTION` | `(435, 650)` | Bifurcação central (pedras ↔ tábuas) | 1 |
| `COUNTER_1` | `(485, 550)` | Balcão do Pavilhão (ponto de pedido 1) | 1 |
| `COUNTER_2` | `(440, 585)` | Fila do Pavilhão (ponto de pedido 2) | 1 |
| `PATIO_SEAT_1` | `(325, 700)` | Mesa esquerda do Pátio de Leitura | 2 |
| `PATIO_SEAT_2` | `(375, 735)` | Mesa direita do Pátio de Leitura | 2 |
| `BAKERY_PICKUP` | `(695, 425)` | Balcão da Confeitaria (coleta de doces) | 3 |
| `BARISTA_PREP` | `(520, 495)` | Ponto de preparo no Pavilhão de Espresso | 1 |
| `SERVER_HOME` | `(565, 540)` | Ponto de espera do funcionário atendente | 1 |

* **Movimento determinístico:** cada transição de destino usa uma rota explícita de waypoints (BFS curto sobre o grafo de 10 nós), garantindo velocidade constante (`px/s`) e flip horizontal (`scaleX(-1)`) coerente com a direção do movimento.
* **Profundidade isométrica (`z-index`):** atualizado continuamente pela coordenada `y` do NPC (`zIndex = Math.round(y / 25)`), calibrado com os `z-index` das estações para o NPC passar corretamente na frente ou atrás das construções.

---

## 4. Máquinas de Estado dos NPCs

### 4.1. NPC Cliente (`CustomerAgent`)
1. **`SPAWNING`**: Surge em `ENTRANCE` com fade-in (`300ms`).
2. **`WALKING_TO_COUNTER`**: Segue rota até slot livre (`COUNTER_1` ou `COUNTER_2`).
3. **`ORDERING`**: Exibe balãozinho arredondado com o pedido sorteado conforme o estágio (`☕` Espresso no Est. 1+; `🫘` Coado no Est. 2+; `🥐` Croissant no Est. 3) e registra o pedido na `orderQueue`.
4. **`GOING_TO_CONSUME`**:
   - **No Estágio 1** (sem Pátio de Leitura): permanece no balcão (`COUNTER_1/2`) aguardando entrega.
   - **No Estágio 2+**: se houver assento livre no Pátio (`PATIO_SEAT_1/2`), caminha até lá e aguarda a entrega na mesa; se estiverem ocupados, aguarda e consome no balcão.
5. **`WAITING_DELIVERY`**: Aguarda o funcionário trazer o item (com animação leve de espera).
6. **`CONSUMING`**: Recebe o item, balão troca para `☕✨` / consumo tranquilo por `4,5s` a `6,5s`.
7. **`PAYING`**: Dispara **pop-up visual flutuante** subindo sobre o cliente:
   - `+5 ☕` (moeda dourada) e `+10 XP` (verde sálvia), com fade-up suave (`1,4s`).
8. **`LEAVING`**: Libera o slot/assento imediatamente, caminha até `ENTRANCE`, faz fade-out e é removido do DOM e do array de entidades (**zero memory leak**).

### 4.2. NPC Funcionário (`StaffAgent`)
* **1 Atendente/Garçom ativo** quando `ShopState === OPEN_FOCUSING`:
  1. **`IDLE`**: Aguarda em `SERVER_HOME` com respiração suave. Observa `orderQueue`.
  2. **`FETCHING`**: Pega o próximo pedido da fila → caminha até `BARISTA_PREP` (se bebida) ou `BAKERY_PICKUP` (se `🥐` no Estágio 3).
  3. **`PREPARING`**: Prepara o pedido por `1,8s` (pequeno indicador de preparo/vapor).
  4. **`DELIVERING`**: Carrega mini ícone do pedido (`☕`/`🥐`) e caminha até a posição atual do cliente solicitante.
  5. **`SERVING`**: Entrega o pedido (muda o cliente para `CONSUMING`) e retorna para `SERVER_HOME` (ou já pega o próximo pedido da fila).

---

## 5. Integração com os 3 Estágios (`RF05`) e Prevenção de Bugs

| Estágio | Máx. Clientes Simultâneos | Intervalo de Spawn | Cardápio | Estações Usadas |
| :--- | :---: | :---: | :--- | :--- |
| **Estágio 1** | 2 | `6s – 9s` | `☕` Espresso | Pavilhão (balcão) |
| **Estágio 2** | 3 | `4,5s – 7s` | `☕`, `🫘` Coado | Pavilhão + Pátio de Leitura |
| **Estágio 3** | 4 | `3,5s – 6s` | `☕`, `🫘`, `🥐` | Pavilhão + Pátio + Confeitaria |

### Regras Anti-Bug Obrigatórias
1. **`deltaTime` limitado (`Math.min(dt, 0.1)`):** impede que NPCs "teletransportem" ou que dezenas de clientes nasçam de uma vez quando o usuário troca de aba ou desbloqueia o celular.
2. **Economia de bateria (`visibilitychange` — `RNF01`):** quando `document.hidden === true`, o `requestAnimationFrame` pausa automaticamente a simulação visual (enquanto o relógio real do foco continua contando via `Date.now()`).
3. **Troca segura de estágio durante o foco:** se o usuário reduzir do Estágio 3 → 1 com clientes no Pátio ou funcionário na Confeitaria, os alvos inválidos são reencaminhados com segurança (`LEAVING` para o cliente; `SERVER_HOME` para o funcionário), sem exceções nem NPCs travados.
4. **Integridade da economia (`RF05`):** as moedinhas e XP que sobem quando os clientes saem são **puramente visuais** (feedback de recompensa imediata); o saldo real de *Coffee Coins* e a barra de XP continuam sendo creditados apenas ao concluir o ciclo de foco, evitando *exploit* de abrir/fechar foco repetidamente.
5. **Limpeza determinística de recursos:** todo NPC removido libera seus slots (`occupiedSlots`) e remove seu nó DOM imediatamente; ao encerrar ou resetar, nenhum timer órfão (`setTimeout`/`setInterval`) fica pendurado porque toda a lógica temporal roda no **único loop de `dt`** da simulação.

---

## 6. Estética dos NPCs (Coerência *Cats & Soup*, sem gatos)

* **Estilo visual:** mini personagens ilustrados em SVG/estilo livro infantil com **contorno marrom-café `#4A3528` (`2px`)**, proporções fofas (*chibi* suave compatível com o barista do `espresso_pavilion.png`), bochechas rosadas sutis e paleta pastel terrosa:
  * **Funcionário:** camisa creme `#FAF3E8`, avental marrom-café `#8B5E3C` e boina.
  * **Clientes (4 variações):** casacos em verde sálvia `#8FB387`, terracota `#CF7654`, caramelo `#D6A87C` e lavanda-acinzentado suave `#9BA5B4`.
* **Animação de caminhada:** balanço vertical saltitante (*waddle* de `2px`–`3px` sincronizado com o movimento) + sombra elíptica fixa no pé.
* **Partículas de pagamento:** texto arredondado (`+5 ☕` e `+10 XP`) subindo suavemente por `1,4s` com contorno suave para leitura fácil sobre a grama.

---

## 7. Critérios de Aceite

1. **Estado Fechado (`CLOSED`):** ao abrir o protótipo (antes de iniciar o foco), **zero** clientes aparecem, o indicador mostra `Fechado` e a vila fica calma.
2. **Abertura Automática (`OPEN_FOCUSING`):** ao clicar em `Iniciar Foco`, o indicador muda para `Aberto`, o funcionário entra em ação e o primeiro cliente surge em até `1,5s` (para feedback visual imediato), caminhando pelos caminhos sem atravessar árvores.
3. **Ciclo completo do cliente:** cliente entra → faz pedido (balão visível) → funcionário prepara e leva o pedido → cliente consome → sobem `+5 ☕` e `+10 XP` → cliente sai pela entrada e é removido do DOM.
4. **Encerramento limpo:** ao interromper o foco (ou estourar o alerta de 5s), novos clientes param de nascer e os atuais saem suavemente até a vila ficar vazia (`CLOSED`).
5. **Estabilidade em todos os estágios:** alternar entre `Est. 1`, `Est. 2` e `Est. 3` com o foco ligado nunca gera erro no console nem NPC preso.
