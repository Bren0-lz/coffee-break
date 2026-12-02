# Briefing de Assets — Personagens (NPCs) e Pavilhão sem Barista Fixo

> **Responsável sugerido:** Bernardo Ferreira Laviola Branco (UI/UX & Ilustrador de Assets)  
> **Branch:** `design/estilo-cozy`  
> **Pasta de destino (substituição *drop-in*, sem precisar alterar código):**  
> - `design/prototype/assets/`  
> - `design/assets/npcs/` e `design/assets/stations/`

---

## 1. Diretrizes Obrigatórias de Estilo (*Cats & Soup* / Livro Infantil)

- **Contorno:** Marrom-café escuro `#4A3528` (espessura consistente com [`npc_staff.png`](assets/npcs/npc_staff.png); nunca usar `#000000` puro).
- **Pintura:** Preenchimento em aquarela/guache suave com leve variação tonal (sem *flat* plástico nem gradiente neon).
- **Fundo:** PNG com **fundo 100% transparente** e recorte justo (sem margem vazia excessiva).
- **Sem sombra no chão:** A sombra elíptica sob os pés já é renderizada dinamicamente pelo protótipo/app.
- **Direção da pose (NPCs):** Corpo inteiro em **3/4 olhando para a direita**, em pose natural de passo/caminhada leve — o motor espelha horizontalmente (`scaleX(-1)`) quando o personagem anda para a esquerda.

---

## 2. Lista dos 5 Arquivos a Substituir

### A. Estação (1 arquivo)

| Arquivo | Dimensão Recomendada | Referência Atual | O que ajustar |
| :--- | :---: | :--- | :--- |
| **`espresso_pavilion.png`** | `591 × 640 px` (ou máx. `640 px`) | [`assets/stations/espresso_pavilion.png`](assets/stations/espresso_pavilion.png) | Remover completamente o barista estático do deck de madeira, reconstruindo o piso de tábuas e a lateral do balcão. Manter toldo, máquina, coador, barril e caixote idênticos. |

### B. Clientes Distintos (3 arquivos prontos no código + 1 opcional)

> **Importante:** Nenhum cliente deve usar **boina** ou **avental** (exclusivos do funcionário [`npc_staff.png`](assets/npcs/npc_staff.png)). Todos devem parecer frequentadores casuais e acolhedores de uma cafeteria.

| Arquivo | Dimensão Recomendada | Perfil Visual Sugerido | Paleta Principal |
| :--- | :---: | :--- | :--- |
| **`npc_customer_1.png`** | `~140 × 260 px` (proporção `1 : 1.9`) | **Mulher jovem:** cabelo chanel castanho-escuro, suéter aconchegante terracota, calça creme/bege, sapatilha marrom. | Terracota `#CF7654` + Creme `#FAF3E8` |
| **`npc_customer_2.png`** | `~140 × 260 px` (proporção `1 : 1.9`) | **Homem jovem com óculos:** cabelo curto ondulado castanho, cardigã verde sálvia sobre camisa clara, calça cinza-quente. | Verde sálvia `#8FB387` + Creme `#FAF3E8` |
| **`npc_customer_3.png`** | `~140 × 260 px` (proporção `1 : 1.9`) | **Mulher com rabo de cavalo:** cabelo preso em rabo de cavalo ou coque, casaco caramelo com cachecol creme, bolsa tiracolo pequena. | Caramelo `#D6A87C` + Creme `#FAF3E8` |
| **`npc_customer_4.png`** *(opcional)* | `~140 × 260 px` (proporção `1 : 1.9`) | **Homem de cabelo cacheado:** suéter azul-jeans pastel suave, mochila ou caderno debaixo do braço. | Azul-lavanda `#8EA0B2` + Marrom `#7C563B` |

---

## 3. Como testar após substituir os PNGs

1. Salve os PNGs com os nomes exatos acima em `design/prototype/assets/`.
2. Abra `design/prototype/index.html` no navegador e clique em **Foco • 25:00 → Iniciar Foco**.
3. Os novos clientes já aparecem caminhando pelos caminhos, sentando nas mesas vazias do Pátio de Leitura, abrindo o cardápio (`📖`), pedindo, recebendo entrega e gerando `+5 ☕` / `+10 XP`.
4. Quando `espresso_pavilion.png` estiver sem o barista estático, basta remover o ocultamento temporário em `IDLE` do funcionário no `ShopSim` (`design/prototype/index.html`) para ele ficar visível no deck o tempo todo.
