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

## 3. Navegação e Bancos

O mapa usa coordenadas de jogo de `1000 × 1000`. Os clientes percorrem caminhos entre a entrada, os Bancos e a saída. O funcionário usa esses caminhos para chegar ao ponto de atendimento de cada Banco e aos pontos de trabalho das estações. A profundidade no desenho acompanha a coordenada vertical de cada personagem.

Cada entidade `Banco` tem um sprite, um ponto de assento, um ponto de atendimento e uma direção. A reserva é exclusiva e começa assim que o cliente entra. O cliente assume a pose de sentar após chegar ao Banco reservado e olha na direção definida pelo assento. O Banco volta a ficar livre quando o cliente termina de se levantar ou quando cancela a reserva antes de chegar.

## 4. Fluxo de Atendimento

1. O cliente reserva um Banco, senta, lê o cardápio e faz o pedido.
2. O funcionário anota o pedido e consulta o estoque. Para repor o café, colhe grãos na Horta e, a partir do Estágio 2, processa um lote na Torrefação. No Estágio 1, o Pavilhão prepara o espresso diretamente com a porção da Horta.
3. O funcionário prepara o café no Pavilhão ou recolhe um croissant na Confeitaria e leva o pedido na bandeja até o lado de atendimento do Banco.
4. O cliente consome o pedido, libera o Banco, para em pé à sombra da árvore e sai. As partículas de moeda e XP são feedback visual. As Coffee Coins do ciclo são creditadas ao concluir o foco.

## 5. Estágios e Encerramento

| Estágio | Bancos no Pátio | Cardápio | Estação Desbloqueada |
| :--- | :---: | :--- | :--- |
| 1 | 2 | Espresso | Pavilhão, Horta, Pátio e Árvore de Descanso |
| 2 | 3 | Espresso, coado | Torrefação |
| 3 | 4 | Espresso, coado, croissant | Confeitaria |

Cada lote Norte ou Sul que receber um Banco aumenta a lotação em um lugar. Ao reduzir o estágio, os Bancos indisponíveis deixam de aceitar reservas. Os clientes que já receberam o pedido podem terminar, e os demais liberam o Banco. Pedidos pendentes são adaptados ao cardápio disponível.

A animação pausa quando a página fica oculta e retoma com um intervalo de atualização limitado. Durante a pausa de foco, a Vila fecha a entrada e deixa o atendimento em andamento terminar. Ao interromper ou fechar, os clientes se levantam, liberam os Bancos e vão para a saída.

## 6. Sprites

Os [sprites dos clientes, do funcionário e dos Bancos](ASSETS_BRIEFING_NPCS.md) usam contornos marrom-café, pintura em aquarela e quadros voltados para a direita. O protótipo espelha os quadros conforme a direção de deslocamento, o Banco ou a estação de trabalho.

---

## 7. Critérios de Aceite

1. **Estado Fechado (`CLOSED`):** ao abrir o protótipo (antes de iniciar o foco), **zero** clientes aparecem, o indicador mostra `Fechado` e a vila fica calma.
2. **Abertura Automática (`OPEN_FOCUSING`):** ao clicar em `Iniciar Foco`, o indicador muda para `Aberto`, o funcionário entra em ação e o primeiro cliente surge em até `1,5s` (para feedback visual imediato), caminhando pelos caminhos sem atravessar árvores.
3. **Ciclo completo do cliente:** cliente entra → faz pedido (balão visível) → funcionário prepara e leva o pedido → cliente consome → sobem `+5 ☕` e `+10 XP` → cliente sai pela entrada e é removido do DOM.
4. **Encerramento limpo:** ao interromper o foco (ou estourar o alerta de 5s), novos clientes param de nascer e os atuais saem suavemente até a vila ficar vazia (`CLOSED`).
5. **Estabilidade em todos os estágios:** alternar entre `Est. 1`, `Est. 2` e `Est. 3` com o foco ligado nunca gera erro no console nem NPC preso.
