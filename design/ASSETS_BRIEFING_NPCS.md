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

## 2. Pavilhão e Pátio de Leitura

O [sprite do Pavilhão](assets/stations/espresso_pavilion.png) tem `591 × 640 px` e deixa o deck livre para o funcionário animado.

O [Pátio](assets/stations/reading_patio.png) tem mesas e iluminação. Os móveis são sprites separados do cenário e podem ter um ou dois lugares. Cada lugar define o encaixe e a direção da pose de sentar. Os lugares de atendimento também têm pontos para o barista e para o pedido servido.

---

## 3. Como testar

1. Abra `design/prototype/index.html` e escolha **Foco → Iniciar Foco**.
2. Toque no guarda-sol para ver a lotação do Pátio ou em um móvel para inspecionar a ocupação e a atividade em cada lugar.
3. Acompanhe o funcionário na Horta, na Torrefação, no Pavilhão e na Confeitaria conforme o pedido e o estágio.

## 4. Clientes com Animação

- [Cliente 4](prototype/assets/npc_customer_4_sheet.png) usa suéter azul, cabelo cacheado e bolsa tiracolo.
- [Cliente 5](prototype/assets/npc_customer_5_sheet.png) usa cardigã malva, óculos redondos e trança.

Boina e avental identificam o funcionário.

Cada folha PNG transparente tem `912 × 256 px` e contém seis quadros de `152 × 256 px`. Da esquerda para a direita, os quatro primeiros formam a caminhada, o quinto mostra o início do movimento de sentar e o sexto mantém o cliente sentado. O quinto quadro também é usado quando o cliente se levanta. Cada quadro usa a base dos pés como referência, perto do ponto `(76, 246)`. A arte é voltada para a direita e o protótipo a espelha conforme o trajeto ou a posição do assento.

## 5. Funcionário com Animação

A [folha do funcionário](prototype/assets/npc_staff_sheet.png) é um PNG transparente de `1520 × 256 px` com dez quadros de `152 × 256 px`. Da esquerda para a direita, são quatro passos livres, a pose de anotar, a pose de servir café, dois passos com bandeja, a pose de colher frutos e a de torrar grãos. O funcionário usa o bloco de pedidos enquanto aguarda no Pavilhão. Na Confeitaria, usa a pose de bandeja enquanto separa o croissant. O protótipo espelha a posição do item na bandeja junto com o personagem.
