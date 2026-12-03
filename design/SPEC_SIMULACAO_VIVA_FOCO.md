# Especificação Técnica e de Design — Simulação Viva da Cafeteria no Modo Foco

> **Branch:** `design/estilo-cozy`  
> **Escopo:** Comportamento autônomo da Vila do Café entre os estados **Fechada** (sem foco) e **Aberta em Funcionamento** (durante o Modo Foco `RF01`), servindo tanto para o protótipo interativo (`design/prototype/index.html`) quanto como especificação de referência para a implementação Android (`RF05` / `RNF01`).

---

## 1. Princípio de Design (Psicologia do Foco)

A pesquisa empírica do repositório (`RespostasPesquisa.csv`, `n = 14`) mostrou que **71,4%** pegam o celular por reflexo motor e **64,3%** já usam "Não Perturbe" sem resultado. A simulação viva ataca exatamente esse comportamento:

1. **Sem foco = Cafeteria Fechada:** os visitantes passeiam pela Vila, escolhem livros na estante e leem à sombra. O atendimento e as recompensas aparecem durante o foco.
2. **Com foco = Cafeteria Aberta (estado vivo e autônomo):** a vila "abre as portas", clientes entram pelos caminhos, fazem pedidos, funcionários preparam e entregam, e sobem partículas visuais de **moedinha (`+☕`) e `+XP`** quando cada cliente finaliza e sai.
3. **Zero interação obrigatória (`pointer-events: none`):** o usuário **não precisa tocar em nada** para atender clientes ou coletar moedas. A função da simulação é criar **apego visual positivo** — se o usuário pegar o celular por reflexo e vir a cafeteria funcionando sozinha, não vai querer interromper o ciclo e "fechar a loja".

---

## 2. Máquina de Estados Global da Cafeteria (`ShopState`)

| Estado | Quando ocorre | Comportamento da Vila |
| :--- | :--- | :--- |
| **`CLOSED`** | Estado inicial / fora de foco | Placa `Fechado` próxima ao Pavilhão. Um visitante por vez passeia entre a estante, o banco e a saída. |
| **`OPEN_FOCUSING`** | Usuário inicia ciclo (`RF01`) | Placa muda para `Aberto`; onomatopeias e vapor ativam; spawner gera clientes conforme o Estágio (1, 2 ou 3); funcionários atendem e entregam; partículas `+☕` e `+XP` sobem a cada cliente satisfeito. |
| **`PAUSED_BREAK`** | Ciclo concluído → Modo Pausa (`5/10/15 min`) | O atendimento conclui os pedidos em andamento. A estante e o banco continuam recebendo visitantes. |
| **`INTERRUPTED`** | Ciclo cancelado ou tolerância de 5s (`RF04`) zerada | A placa volta para `Fechado`. Os clientes do atendimento se levantam e caminham até a saída, e os visitantes em passeio seguem sua rotina. |

---

## 3. Caminhos e lugares

O mapa tem `1000 × 1000` unidades. O desenho de cada corredor segue a mesma malha utilizada pelos personagens. O barista usa pontos de atendimento junto às mesas e pontos de trabalho em cada estação.

Cada lugar tem um ponto de assento, uma direção e uma reserva exclusiva. Os lugares com atendimento também especificam onde o barista para e onde o pedido aparece. Os dois lugares do sofá e os dois do banco à sombra são reservados separadamente. Ao tocar no móvel, o usuário pode consultar sua ocupação e a atividade dos clientes.

## 4. Atendimento e passeios

1. O cliente reserva um lugar, senta, lê o cardápio e faz o pedido.
2. O barista anota o pedido e consulta o estoque. Para repor o café, colhe grãos na Horta e, a partir do Estágio 2, torra um lote na Torrefação. No Estágio 1, prepara o espresso diretamente com a porção da Horta.
3. O barista prepara o café no Pavilhão ou recolhe um croissant na Confeitaria. Ele transporta o pedido na bandeja e o serve à mesa.
4. O cliente termina o pedido e, havendo lugar à sombra, pode descansar ou escolher um livro na estante antes de sentar de novo. As partículas de moeda e XP são feedback visual. As Coffee Coins do ciclo são creditadas ao concluir o foco.

## 5. Estágios e Encerramento

| Estágio | Lugares de atendimento | Cardápio | Espaços disponíveis |
| :--- | :---: | :--- | :--- |
| 1 | 2 | Espresso | Pavilhão, Horta, Pátio, Estante de Trocas e Árvore de Descanso |
| 2 | 3 | Espresso, coado | Torrefação e banqueta da praça |
| 3 | 5 | Espresso, coado, croissant | Confeitaria e sofá de dois lugares |

O Mirante do Bosque e a Mesa do Jardim acrescentam um lugar de atendimento cada. Ao reduzir o estágio, os móveis indisponíveis deixam de aceitar reservas. Quem está consumindo pode terminar o pedido. Os demais liberam o lugar ou mudam o pedido conforme o cardápio disponível.

A animação pausa quando a página fica oculta e retoma com um intervalo de atualização limitado. Durante a pausa, o barista termina os pedidos em andamento. Ao interromper ou fechar a cafeteria, os clientes do atendimento liberam seus lugares e vão para a saída.

## 6. Sprites

Os [sprites dos clientes, do funcionário e dos móveis](ASSETS_BRIEFING_NPCS.md) usam contornos marrom-café, pintura em aquarela e quadros voltados para a direita. O protótipo espelha os quadros conforme a direção de deslocamento, o assento ou a estação de trabalho.

---

## 7. Critérios de Aceite

1. **Estado Fechado (`CLOSED`):** ao abrir o protótipo, a placa mostra `Fechado`. Um visitante consulta a estante e lê à sombra sem fazer pedido.
2. **Abertura Automática (`OPEN_FOCUSING`):** ao clicar em `Iniciar Foco`, o indicador muda para `Aberto`, o funcionário entra em ação e o primeiro cliente surge em até `1,5s` (para feedback visual imediato), caminhando pelos caminhos sem atravessar árvores.
3. **Ciclo completo do cliente:** cliente entra → faz pedido (balão visível) → funcionário prepara e leva o pedido → cliente consome → sobem `+5 ☕` e `+10 XP` → cliente sai pela entrada e é removido do DOM.
4. **Encerramento limpo:** ao interromper o foco (ou estourar o alerta de 5s), a entrada de clientes do atendimento é encerrada, os lugares são liberados e os clientes voltam pela entrada.
5. **Estabilidade em todos os estágios:** alternar entre `Est. 1`, `Est. 2` e `Est. 3` com o foco ligado nunca gera erro no console nem NPC preso.
