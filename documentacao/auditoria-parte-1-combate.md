# ATHLAS: auditoria, parte 1 de 4: personagem, combate, maestria, armaduras e Essências

- **Versão auditada:** a que está no ar em 25/12/2026 (`index.html` de 2.685.213 bytes, sha256 `0f6a5b8abcc2…`).
- **Código do jogo:** nenhuma linha foi alterada. Nenhum save seu foi lido nem escrito.
- **Onde foi testado:** cópia isolada, em navegador automatizado (Chromium, sem placa de vídeo), com save próprio e descartável.
- **O que não foi testado:** nenhum aparelho físico. Xiaomi Pad 7, celular e PC reais ficam como ❓ onde isso importa.

## Como ler

| Marca | Significado |
|---|---|
| ✅ | Implementado e funcional |
| 🟡 | Parcialmente implementado |
| 🔴 | Não implementado |
| 🧪 | Apenas para testes |
| ⚠️ | Implementado com problemas |
| 🔗 | Implementado, mas sem integração completa |
| ❓ | Não foi possível verificar |

A coluna **Prova** diz como cada item foi confirmado:

- **G** = testado em gameplay, com o jogo rodando na cópia isolada.
- **C** = confirmado só por leitura do código.
- **G+C** = as duas coisas.

## Principais achados

| # | Estado | Achado | Prova |
|---|---|---|---|
| 1 | ⚠️ | **Vanguarda do Cristal do Vazio não tem como ser obtida numa aventura nova.** O texto do jogo diz "começo da aventura", mas a aventura nova começa sem armadura e nenhuma loja, receita ou prêmio a entrega. Só existe em saves antigos e no Laboratório. A auditoria interna de itens não acusa isso, porque a conta como "história" | G+C |
| 2 | 🧪 | **Katana e Foice de Combate não têm obtenção na Aventura.** Combate, saque, maestria e visual estão prontos | G+C |
| 3 | 🟡 | **O Tier não dá poder.** `poder` vale 1 em todos os Tiers. As armas de Tier 1 no LV 30 perdem para as de Tier 2 no LV 1 em Espadas, Adagas e Manoplas, e a meta era o contrário | G+C |
| 4 | 🟡 | **As armas de criatura têm os números da arma comum.** Manoplas de Basalto (T3, épicas) e de Slime (T2) batem igual à Manopla com Espinhos da loja; Adagas Lupinas batem igual às Duas Adagas. Só muda a passiva. O Arco Silvestre é a exceção: tem números próprios | G+C |
| 5 | 🟡 | **Do LV 15 em diante, variantes da mesma categoria usam a mesma geometria**, só com cores diferentes: Lupinas = Duas Adagas; Basalto = Espinhos = Madeira; Silvestre = Arco de Madeira. Slime e Presas mantêm forma própria | G |
| 6 | ⚠️ | **Avanço com Corte (Espada de Madeira, LV 10) não acerta quem está perto.** De 1 a 2,3 m o dano é zero: o herói atravessa o alvo e corta à frente | G |
| 7 | ⚠️ | **Alt+1 a Alt+7 não funciona sem Essência**, ou seja, durante todo o começo do jogo. E só alcança 7 das 17 armas | G+C |
| 8 | 🔴 | **Rosto, cabelo, gênero e acessórios não são customizáveis.** Os campos existem no save, mas nada os lê e não há controle na tela | G+C |
| 9 | 🔴 | **Passiva exclusiva do LV 20 e técnica do LV 30 das armas não existem.** O lugar está pronto, a lista está vazia | C |
| 10 | 🔗 | **Saves antigos fogem da regra da Suprema.** Quem já tinha Essências usa a Suprema sem pacto e abaixo do LV 20. Em aventura nova a regra vale | G+C |
| 11 | ⚠️ | **Armadura de Ferro (T1, 580 AC, 40%) protege mais que quase todas as de criatura.** Só a do Besouro (45%) passa dela | G+C |
| 12 | 🔴 | **Não há acessórios** (anéis, amuletos). As únicas peças extras são as 6 runas | C |
| 13 | ⚠️ | **Toque mais curto que um quadro no botão de ataque se perde.** Raro a 60 FPS, mais provável se o jogo cair para 20 ou 30 | G |
| 14 | ⚠️ | **Textos desatualizados:** seis armas de loja, a Katana e a Foice dizem "Equipamento inicial"; a Armadura de Ferro diz "Armadura inicial" | C |

---

# 1. Personagem e movimentação

## 1.1 Valores reais de velocidade

| Situação | Velocidade medida | Regra | Prova |
|---|---|---|---|
| Caminhada (manche até 35%) | 2,11 m/s | proporcional ao manche; o passo muda para "caminhando" abaixo de 35% | G+C |
| Corrida a 70% do manche | 4,34 m/s | proporcional ao manche | G |
| Corrida plena | 6,2 m/s | base 6,2 m/s | G+C |
| Sprint | 8,68 m/s | +40%; chega ao máximo em 0,35 s e solta em 0,22 s | G+C |
| Andando enquanto ataca | 50% da velocidade | pistola 92%, Presas 80%, arcos 60%, besta 35% | C |
| Com a corda do arco puxada | 58% | Arco Silvestre perde só metade disso (79%) | C |
| Zéfiro, depois de acertar uma habilidade | +10% por 3 s |  | G+C |
| Bônus da Voltriz | +15% permanente | também +20% de dano | G+C |

**Com cada arma** (corrida e sprint em linha reta, sem Essência):

| Arma | Multiplicador | Corrida medida | Sprint medido |
|---|---|---|---|
| Manopla com Espinhos | ×1 | 6,2 m/s | 8,68 m/s |
| Espada com Lâmina Larga | ×0,94 | 5,83 m/s | 8,16 m/s |
| Pistola | ×1,05 | 6,51 m/s | 9,11 m/s |
| Besta | ×0,92 | 5,7 m/s | 7,99 m/s |
| Lança | ×0,98 | 6,08 m/s | 8,51 m/s |
| Duas Adagas | ×1,08 | 6,7 m/s | 9,37 m/s |
| Presas da Tempestade | ×1,1 | 7,84 m/s | 10,98 m/s |
| Espada de Madeira | ×0,98 | 6,08 m/s | 8,51 m/s |
| Adagas de Madeira | ×1,1 | 6,82 m/s | 9,55 m/s |
| Arco de Madeira | ×1 | 6,2 m/s | 8,68 m/s |
| Manoplas de Madeira | ×1 | 6,2 m/s | 8,68 m/s |
| Katana | ×1 | 6,2 m/s | 8,68 m/s |
| Foice de Combate | ×0,96 | 5,95 m/s | 8,33 m/s |
| Manoplas de Slime | ×1 | 6,2 m/s | 8,68 m/s |
| Adagas Lupinas | ×1,08 | 6,7 m/s | 9,37 m/s |
| Manoplas de Basalto | ×0,97 | 6,01 m/s | 8,42 m/s |
| Arco Silvestre | ×1 | 6,2 m/s | 8,68 m/s |

As Presas foram medidas com o bônus da Voltriz (+15%), porque só existem com ele.

## 1.2 Estamina, sprint e fadiga

| Item | Valor | Estado | Prova |
|---|---|---|---|
| Estamina máxima | 100 | ✅ | G+C |
| Gasto do sprint | 8 por segundo; de cheia a vazia em 12,5 s | ✅ | G |
| Recuperação parado | 18 por segundo | ✅ | G |
| Recuperação andando | 12 por segundo | ✅ | G |
| Recuperação correndo | 8 por segundo | ✅ | G |
| Espera antes de recuperar | 1,5 s | ✅ | G |
| Exaustão | ao chegar a 0; corta o sprint e só libera com 30 de estamina (3,17 s parado) | ✅ | G |
| Custo da esquiva e da 2ª habilidade | 15 cada uso; sem estamina, não sai | ✅ | G |
| Custo de ataque básico, 1ª habilidade, elemental, Suprema e coleta | 0. Os campos existem e podem ser ajustados por arma | ✅ (custo zero de propósito) | C |
| Estados de fadiga | normal; ofegante até 50%; cansado até 25%; exausto em 0 | ✅ | G |
| Efeito da fadiga | muda pose e respiração; só a exaustão bloqueia o sprint | ✅ | G+C |
| Correr contra a parede | não gasta estamina | ✅ | G |
| Golpe, atordoamento ou queda | interrompem o sprint | ✅ | G |
| Mesmo resultado de 20 a 144 quadros por segundo | mesma corrida: de 11,57 a 11,76 m | ✅ | G |
| Estamina da montaria | valores cadastrados, com `ativa: false` | 🔴 | C |

## 1.3 Atributos do personagem

| Atributo | Por ponto | Máximo de pontos | Teto | Estado | Prova |
|---|---|---|---|---|---|
| Ataque Físico | +8% de dano das armas | 60 | sem teto próprio (×5,8 com tudo) | ✅ | G+C |
| Vida | +40 | 60 | 500 de base; 2.900 com tudo | ✅ | G+C |
| Velocidade de Ataque | +5% | 12 | +60%, somando runa, comida, maestria e passivas | ✅ | G+C |
| Velocidade de Movimento | +4% | 15 | +60%, somando runa, comida e passivas | ✅ | G+C |
| Elementaria | +10% de dano elemental e +2% de Crítico Elemental | 60 | crítico para em 100% | ✅ | G+C |

- **Nível do personagem:** o LV 1 pede 100 de XP e cada nível pede 50 a mais. Cada nível dá 1 ponto. O máximo é 99 (C).
- **Vida:** depois de 4 s sem levar dano, recupera 8% do máximo por segundo. Medido: de 100 para 172 no tempo previsto (G).
- **Elixir:** +30% de dano elemental por 20 s (G+C).

## 1.4 Situação de cada sistema

| Sistema | Estado | O que existe de verdade | Prova |
|---|---|---|---|
| Movimentação em 8 direções e analógica | ✅ | teclado, manche flutuante e deslize nas paredes | G |
| Caminhada | ✅ | 2,11 m/s com o manche a 34%. No PC não há tecla para caminhar: WASD sempre corre | G+C |
| Corrida | ✅ | ver 1.1 | G |
| Sprint | ✅ | Shift (segurar ou alternar, tecla trocável), botão na tela e automático com o manche a 85% | G+C |
| Estamina e fadiga | ✅ | ver 1.2 | G |
| Esquiva Básica | ✅ | 2,8 m em 0,2 s, recarga de 5 s, 15 de estamina, cerca de 0,3 s sem levar dano. Parado, recua | G |
| Troca da esquiva pela 2ª habilidade | ✅ | no LV 10 da arma, nas 17 armas | G |
| Combate e esquiva sem arma | 🔴 | desarmado não há soco nem esquiva; antes da primeira arma, o jogo avisa "Escolha sua primeira arma." | G |
| Animações | ✅ | parado, andar, correr, sprint, fôlego, combo, habilidades, saque, guarda, coleta, pesca e queda. Poses trocam a 12 quadros por segundo; a física é lisa | G+C |
| Rig procedural | ✅ | é o corpo usado sem armadura e com as armaduras 1, 4, 5, 6 e 7 | G+C |
| Rig em .glb | ✅ | usado pelas armaduras Cristal do Vazio e Slime | G+C |
| Expressões do herói | ✅ | parado, correndo, esforço, grito, expiração, dor e feliz, com piscar automático | G |
| Estilos de olhos e sobrancelhas | 🔴 | 3 estilos de cada desenhados no código; nenhuma tela os usa | C |
| Customização: pele, altura, peso | ✅ | 8 tons e cor livre; altura 0,85 a 1,15; porte 0,8 a 1,35; aleatório; salva | G+C |
| Customização: gênero, olhos, nariz, boca, cabelo, acessório | 🔴 | oito campos no save que nenhum trecho do jogo lê. O herói é careca | G+C |
| Morte | ✅ | 2 s no chão | G |
| Renascimento | ✅ | volta com vida e estamina cheias, 1 s de proteção, na entrada da região onde caiu. Na Mata, no ponto conhecido mais próximo | G+C |
| Penalidade por morrer | 🔴 | nenhuma: itens, XP e Athlas Coins ficam iguais | G |
| Checkpoint | ✅ | só o da Torre, depois que Sir Towerfield vira aliado. Testado: caiu no Pântano, voltou na Torre. Arena e Vila de Amora ignoram o checkpoint | G+C |
| Interações | ✅ | um botão contextual (F no PC) para coletar, falar, abrir, entrar e descansar | C |
| Controles no PC | ✅ | WASD ou setas, mouse para mirar, esquerdo ataca, direito usa a 1ª habilidade, Espaço, E, R, I, H, F, M, Shift, 1 a 4 | G+C |
| Atalhos Alt+1 a Alt+7 | ⚠️ | ver achado 7 | G+C |
| Atalhos Z, X, C, V | ✅ | trocam Essência no Laboratório e em saves antigos; com pacto, ficam travados | G |
| Slots rápidos 1 a 4 | ✅ | começam vazios: o jogador precisa colocar a poção | G+C |
| Controles de toque | ✅ | manche, 5 botões, arrastar para mirar com prévia, voltar ao centro cancela, fila de 0,25 s | G+C |
| Toque muito curto no ataque | ⚠️ | ver achado 13 | G |
| Tela de tablet (1138 × 711) | ✅ | todos os botões dentro da tela, manche e mira funcionando, em emulação de toque | G |
| Celular em pé e deitado (393 × 852 e 852 × 393) | ✅ | mesmos testes | G |
| Desempenho e toque no Xiaomi Pad 7 real | ❓ | precisa ser medido no aparelho | não verificado |

---

# 2. Armas e combate

São **17 armas**. A tabela pedida tem 20 colunas; para caber na tela, foi dividida em quatro, sempre na mesma ordem.

## 2.1 Identidade e obtenção

| Nome | ID | Categoria | Tier | Material | Raridade | Obtenção | Nível |
|---|---|---|---|---|---|---|---|
| Manopla com Espinhos | `manopla` | Manoplas | T2 | Metal | incomum | Loja: Bram, 450 AC, depois de reconstruir a oficina e com afinidade 20 | começa no LV 1, máximo 30 |
| Espada com Lâmina Larga | `espada` | Espadas | T2 | Metal | comum | Loja: Bram, 420 AC, depois de reconstruir a oficina | começa no LV 1, máximo 30 |
| Pistola | `pistola` | Pistolas | T1 | Metal na ficha; madeira no modelo do LV 1 | incomum | Loja: Bram, 620 AC, depois de reconstruir a oficina e com afinidade 60 | começa no LV 1, máximo 30 |
| Besta | `besta` | Bestas | T1 | Metal na ficha; madeira no modelo do LV 1 | incomum | Loja: Tobias, 620 AC, depois de reconstruir o celeiro e com afinidade 40 | começa no LV 1, máximo 30 |
| Lança | `lanca` | Lanças | T1 | Metal na ficha; madeira no modelo do LV 1 | incomum | Loja: Bram, 480 AC, depois de reconstruir a oficina e com afinidade 20 | começa no LV 1, máximo 30 |
| Duas Adagas | `adagas` | Adagas Duplas | T2 | Metal | incomum | Loja: Bram, 450 AC, depois de reconstruir a oficina | começa no LV 1, máximo 30 |
| Presas da Tempestade | `presas` | Adagas Duplas | T3 | Presa elétrica | lendário | Prêmio da 1ª vitória contra a Voltriz | começa no LV 1, máximo 30 |
| Espada de Madeira | `espada_madeira` | Espadas | T1 | Madeira | comum | Escolha da primeira arma; Receita: 3× Madeira, 1× Corda (Bancada); Loja: Otto, 60 AC, depois de reconstruir o celeiro | começa no LV 1, máximo 30 |
| Adagas de Madeira | `adagas_madeira` | Adagas Duplas | T1 | Madeira | comum | Escolha da primeira arma; Receita: 2× Madeira, 1× Corda (Bancada); Loja: Tobias, 50 AC, depois de reconstruir o celeiro | começa no LV 1, máximo 30 |
| Arco de Madeira | `arco_madeira` | Arcos | T1 | Madeira | comum | Escolha da primeira arma; Receita: 2× Madeira, 2× Corda (Bancada); Loja: Tobias, 65 AC, depois de reconstruir o celeiro | começa no LV 1, máximo 30 |
| Manoplas de Madeira | `manopla_madeira` | Manoplas | T1 | Madeira | comum | Escolha da primeira arma; Receita: 3× Madeira, 2× Corda (Bancada); Loja: Otto, 60 AC, depois de reconstruir o celeiro | começa no LV 1, máximo 30 |
| Katana | `katana` | Katanas | T1 | Metal na ficha; madeira no modelo do LV 1 | incomum | **Nenhuma na Aventura.** Só Laboratório (Central) ou save antigo com arsenal completo | começa no LV 1, máximo 30 |
| Foice de Combate | `foice_combate` | Foices | T1 | Metal na ficha; madeira no modelo do LV 1 | incomum | **Nenhuma na Aventura.** Só Laboratório (Central) ou save antigo com arsenal completo | começa no LV 1, máximo 30 |
| Manoplas de Slime | `manopla_slime` | Manoplas | T2 | Gelatina densa | raro | Receita: 12× Gelatina de Slime, 1× Núcleo de Slime, 2× Couro (Bancada); ou serviço do Bram (−25% de material) | começa no LV 1, máximo 30 |
| Adagas Lupinas | `adagas_lupinas` | Adagas Duplas | T2 | Presa de lobo | raro | Receita: 6× Presa, 3× Lingote de Ferro, 2× Couro (Bigorna); ou serviço do Bram (−25% de material) | começa no LV 1, máximo 30 |
| Manoplas de Basalto | `manopla_basalto` | Manoplas | T3 | Basalto | épico | Receita: 8× Carapaça de Basalto, 2× Chifre Resistente, 4× Lingote de Ferro (Bigorna); ou serviço do Bram (−25% de material) | começa no LV 1, máximo 30 |
| Arco Silvestre | `arco_silvestre` | Arcos | T2 | Madeira viva | raro | Receita: 5× Madeira Tratada, 6× Fibra Resistente, 2× Tendão (Bancada); ou serviço do Bram (−25% de material) | começa no LV 1, máximo 30 |

- **Tier e raridade não andam juntos:** a Espada com Lâmina Larga é T2 e de raridade comum, igual à de madeira.
- **Material divergente:** Lança, Besta, Pistola, Katana e Foice são "metal" na ficha (e no custo do ferreiro), mas aparecem de madeira no LV 1.

## 2.2 Números do ataque básico no LV 1

Dano medido em gameplay contra boneco neutro, sem atributos nem runas. O alcance real soma o corpo do alvo (0,55 m) e o passo à frente do golpe, por isso passa um pouco do nominal.

| Arma | Golpes no combo | Dano por golpe | Velocidade (ciclo) | DPS | Postura/s | Alcance do 1º golpe | Alcance medido |
|---|---|---|---|---|---|---|---|
| Manopla | 4 | 20 + 32 + 34 + 48 | 1,87 s | 73,6 | 35,2 | cone 2,2 m, 68° | 2,9 m |
| Espada Larga | 1 | 48 | 0,9 s | 53,3 | 17,8 | cone 3,1 m, 136° | 3,6 m |
| Pistola | 1 | 18 | 0,27 s | 69,2 | 15,4 | projétil 9 m, 26 m/s | 9,9 m |
| Besta | 1 | 64 | 1,05 s | 61 | 15,2 | projétil 14 m, 32 m/s | 14,5 m |
| Lança | 1 | 34 | 0,55 s | 63 | 16,7 | linha 4,4 × 0,95 m | 4,9 m |
| 2 Adagas | 1 | 17 | 0,27 s | 68 | 16 | cone 2 m, 92° | 2,5 m |
| Presas | 2 | 26 + 38 (22 + 32 na ficha, ×1,2 da Voltriz) | 0,73 s | 76,1 | 22,5 | cone 2,3 m, 100° | 2,8 m |
| Espada de Madeira | 3 | 18 + 18 + 30 | 1,9 s | 35,5 | 19,9 | cone 2,8 m, 116° | 3,3 m |
| Adagas de Madeira | 5 | 10 + 10 + 10 + 10 + 24 | 1,6 s | 41 | 14,7 | cone 1,9 m, 92° | 2,4 m |
| Arco de Madeira | 1 | 14 sem puxar a 55 com a corda cheia | 0,43 s + 1,2 s para puxar tudo | 38,7 | 14,8 | projétil de 6,5 a 15 m | 15,4 m com a corda cheia; cerca de 7 m sem puxar |
| Manoplas de Madeira | 4 | 12 + 19 + 20 + 29 | 1,87 s | 44 | 40,7 | cone 2,2 m, 68° | 2,9 m |
| Katana | 4 | 25 + 25 + 30 + 44 | 2,25 s | 67,5 | 21,4 | cone 2,9 m, 100° | 3,9 m |
| Foice | 4 | 34 + 32 + 40 + 56 | 3,07 s | 53,3 | 23,7 | cone 3,7 m, 156° | 4,6 m |
| Manoplas Slime | 4 | 20 + 32 + 34 + 48 | 1,87 s | 73,6 | 35,2 | cone 2,2 m, 68° | 2,9 m |
| Lupinas | 1 | 17 | 0,27 s | 68 | 16 | cone 2 m, 92° | 2,5 m |
| Manoplas Basalto | 4 | 20 + 32 + 34 + 48 | 1,87 s | 73,6 | 35,2 | cone 2,2 m, 68° | 2,9 m |
| Arco Silvestre | 1 | 24 sem puxar a 92 com a corda cheia | 0,43 s + 1,2 s para puxar tudo | 64,8 | 18,3 | projétil de 6,5 a 15 m | 15,4 m com a corda cheia; cerca de 7 m sem puxar |

## 2.3 Habilidades e recargas

A 1ª habilidade abre no LV 1 da arma e a 2ª no LV 10.

| Arma | 1ª habilidade | Recarga | 2ª habilidade (movimento) | Recarga | Estado (G) |
|---|---|---|---|---|---|
| Manopla | **Quebra-Crânio**: dano 70; cone 2,9 m, 64°; atordoa 0,9 s, empurra 9 | 6 s | **Avanço Brutal**: 4,8 m; dano 38 no caminho (empurra 5) | 5 s | ✅ |
| Espada Larga | **Giro Cortante**: dano 75; círculo 3,5 m | 6 s | **Salto Esmagador**: 4,4 m; dano 58 na queda (lentidão 1 s) | 7 s | ✅ |
| Pistola | **Rajada**: dano 30 ×3; projétil 8,5 m, 24 m/s, ×3 em leque | 5 s | **Rolamento Tático**: 4,4 m | 4 s | ✅ |
| Besta | **Virote Perfurante**: dano 95; projétil 16 m, 42 m/s, atravessa | 7 s | **Recuo com Gancho**: 5 m; dano 25 na saída (lentidão 2,5 s) | 6 s | ✅ |
| Lança | **Varredura**: dano 46; cone 4 m, 152°; empurra 11 | 6 s | **Investida da Lança**: 6,8 m; dano 52 no caminho | 6 s | ✅ |
| 2 Adagas | **Corte Cruzado**: dano 58; cone 2,5 m, 110°; ×2 em alvo abaixo de 40% da vida | 5 s | **Passo Sombrio**: 3,4 m; 0,35 s sem levar dano | 3,2 s | ✅ |
| Presas | **Mordida Cruzada**: dano 68; cone 2,7 m, 110°; ×1,8 em alvo abaixo de 40% da vida | 5 s | **Dash Duplo**: 4,4 m; 2 cargas; dano 28 no caminho (choque 3 s); 0,32 s sem levar dano | 3,4 s | ✅ |
| Espada de Madeira | **Corte Circular**: dano 40; círculo 3 m | 6 s | **Avanço com Corte**: 3,2 m; dano 28 no fim | 5 s | ⚠️ 2ª erra de perto |
| Adagas de Madeira | **Corte em X**: dano 35; cone 2,5 m, 110° | 5 s | **Esquiva Ligeira**: 3,2 m; 0,3 s sem levar dano | 2,8 s | ✅ |
| Arco de Madeira | **Leque de Flechas**: dano 20 ×3; projétil 9,5 m, 25 m/s, ×3 em leque | 5,5 s | **Salto Evasivo**: 4,6 m | 4,5 s | ✅ |
| Manoplas de Madeira | **Soco Pesado**: dano 40; cone 2,4 m, 68°; empurra 7 | 5 s | **Ombrada**: 4 m; dano 22 no caminho (empurra 6) | 5 s | ✅ |
| Katana | **Saque Relâmpago**: dano 62; cone 5 m, 80°; 50% de crítico ×1,8 | 6 s | **Passo da Névoa**: 4,8 m; dano 40 no corte; 0,42 s sem levar dano | 5 s | ✅ |
| Foice | **Lâmina Crescente**: dano 66; projétil 12,5 m, 21 m/s, atravessa | 6,5 s | **Gancho da Ceifa**: puxa o alvo a até 7,5 m, dano 30, atordoa 0,55 s; sem alvo, desloca 3,4 m; 0,42 s sem levar dano | 6 s | ✅ |
| Manoplas Slime | **Quebra-Crânio**: dano 70; cone 2,9 m, 64°; atordoa 0,9 s, empurra 9 | 6 s | **Avanço Brutal**: 4,8 m; dano 38 no caminho (empurra 5) | 5 s | ✅ |
| Lupinas | **Corte Cruzado**: dano 58; cone 2,5 m, 110°; ×2 em alvo abaixo de 40% da vida | 5 s | **Passo Sombrio**: 3,4 m; 0,35 s sem levar dano | 3,2 s | ✅ |
| Manoplas Basalto | **Quebra-Crânio**: dano 70; cone 2,9 m, 64°; atordoa 0,9 s, empurra 9 | 6 s | **Avanço Brutal**: 4,8 m; dano 38 no caminho (empurra 5) | 5 s | ✅ |
| Arco Silvestre | **Leque de Flechas**: dano 34 ×3; projétil 9,5 m, 25 m/s, ×3 em leque | 5,5 s | **Salto Evasivo**: 4,6 m | 4,5 s | ✅ |

## 2.4 Passivas, especialidades, modelo, animação, efeitos, saque e posição

| Arma | Passiva | Especialidades (principal e secundária) | Modelo | Animações | Efeitos visuais | Sistema de saque | Posição guardada | Estado |
|---|---|---|---|---|---|---|---|---|
| Manopla | nenhuma | Quebra de postura e Dano de combos consecutivos | procedural próprio | boxe, 4 golpes | rastro e impacto da Essência; brilho da maestria | fixas nas mãos, sem saque | mãos | ✅ |
| Espada Larga | nenhuma | Dano físico e Quebra de postura | procedural próprio | corte de 2 mãos | rastro e impacto da Essência; brilho da maestria | saca em 0,35 s, guarda em 0,65 s | costas, centro | ✅ |
| Pistola | nenhuma | Cadência e Mobilidade durante ataques | procedural próprio | 1 mão | rastro e impacto da Essência; brilho da maestria | saca em 0,18 s, guarda em 0,4 s | coldre na cintura direita | ✅ |
| Besta | nenhuma | Dano de projéteis e Dano perfurante | procedural próprio | 2 mãos | rastro e impacto da Essência; brilho da maestria | saca em 0,35 s, guarda em 0,65 s | costas, alto | ✅ |
| Lança | nenhuma | Dano de estocadas e Penetração de defesa | procedural próprio | estocada | rastro e impacto da Essência; brilho da maestria | saca em 0,4 s, guarda em 0,75 s | costas, centro | ✅ |
| 2 Adagas | Sem passiva; cada golpe sangra 3 s | Velocidade de ataque e Dano de execução | procedural próprio | dupla, alternada | rastro e impacto da Essência; brilho da maestria | saca em 0,25 s, guarda em 0,5 s | lombar direita e lombar esquerda | ✅ |
| Presas | Sem passiva própria. O giro racha a armadura (4 s) e dá choque (3 s) | Dano de execução e Mobilidade | procedural próprio | predador, corte e giro | raios próprios | saca em 0,25 s, guarda em 0,5 s | lombar direita e lombar esquerda | ✅ |
| Espada de Madeira | nenhuma | Dano físico e Quebra de postura | procedural próprio | 3 cortes | rastro e impacto da Essência; brilho da maestria | saca em 0,35 s, guarda em 0,65 s | costas, centro | ⚠️ funciona; a 2ª habilidade erra alvos colados |
| Adagas de Madeira | nenhuma | Velocidade de ataque e Dano de execução | procedural próprio | 5 cortes | rastro e impacto da Essência; brilho da maestria | saca em 0,25 s, guarda em 0,5 s | lombar direita e lombar esquerda | ✅ |
| Arco de Madeira | nenhuma | Dano carregado e Velocidade de carregamento | procedural próprio | puxada da corda | rastro e impacto da Essência; brilho da maestria | saca em 0,35 s, guarda em 0,6 s | costas, centro | ✅ |
| Manoplas de Madeira | nenhuma | Quebra de postura e Dano de combos consecutivos | procedural próprio | boxe, 4 golpes | rastro e impacto da Essência; brilho da maestria | fixas nas mãos, sem saque | mãos | ✅ |
| Katana | nenhuma | Dano crítico físico e Velocidade de saque | procedural próprio | guarda Chudan, 4 golpes | corte de luz próprio (iai e névoa) | saca em 0,25 s, guarda em 0,85 s | bainha na cintura esquerda | 🧪 combate completo, sem obtenção na Aventura |
| Foice | nenhuma | Dano de combos consecutivos e Quebra de postura | procedural próprio | 4 golpes com giro | lâmina crescente e gancho próprios | saca em 0,4 s, guarda em 0,75 s | costas, centro | 🧪 combate completo, sem obtenção na Aventura |
| Manoplas Slime | **Impacto Elástico**: O último soco do combo solta uma onda de gelatina que deixa os inimigos 40% mais lentos por 2,5 s. | Quebra de postura e Dano de combos consecutivos | procedural, provisório | boxe, 4 golpes | identidade Slime, onda de gelatina | fixas nas mãos, sem saque | mãos | 🟡 completa; modelo provisório |
| Lupinas | **Caçador**: +10% de dano contra inimigos com menos de 30% da vida. Cada golpe sangra 3 s | Velocidade de ataque e Dano de execução | procedural, provisório | dupla, alternada | rastro e impacto da Essência; brilho da maestria | saca em 0,25 s, guarda em 0,5 s | lombar direita e lombar esquerda | 🟡 completa; modelo provisório e perde a forma própria no LV 15 |
| Manoplas Basalto | **Impacto Sísmico**: O último soco do combo treme o chão e quebra mais a postura de quem está em volta. Não dá dano a mais. | Quebra de postura e Dano de combos consecutivos | procedural, provisório | boxe, 4 golpes | rastro e impacto da Essência; brilho da maestria | fixas nas mãos, sem saque | mãos | 🟡 completa; modelo provisório e perde a forma própria no LV 15 |
| Arco Silvestre | **Caçador Silvestre**: Com a corda puxada, você perde só metade da velocidade que perderia. | Dano carregado e Velocidade de carregamento | procedural, provisório | puxada da corda | rastro e impacto da Essência; brilho da maestria | saca em 0,35 s, guarda em 0,6 s | costas, centro | 🟡 completa; modelo provisório e perde a forma própria no LV 15 |

## 2.5 Mecânicas de combate

| Mecânica | Estado | Valor ou comportamento real | Prova |
|---|---|---|---|
| Combos | ✅ | Manoplas 4 golpes, Espada de Madeira 3, Adagas de Madeira 5, Presas 2, Katana 4, Foice 4. As demais repetem um golpe. O combo zera entre 0,9 e 1,3 s parado | G+C |
| Áreas de acerto | ✅ | cone, círculo, linha e projétil. A área desenhada é a mesma usada no acerto | G+C |
| Postura | ✅ | boneco com 100. Quebrada: +30% de dano por 2,6 s | G+C |
| Tempo para quebrar 100 de postura | ✅ | Arco Silvestre 1,4 s e Arco de Madeira 1,8 s (tiros já carregados), Basalto 2,0, Manopla de Madeira 2,3, Espinhos e Slime 2,8, Foice 4,0, Presas 4,5, Katana 4,7, Espada de Madeira 5,2, Espada 5,7, Lança 6,2, Pistola 6,4, Besta e Adagas 6,5, Adagas de Madeira 7,0 | G |
| Crítico físico | 🟡 | só a Katana tem sorteio (10% ×1,6 no básico, 50% ×1,8 no Saque, 25% ×1,6 no Passo). Adagas e Presas têm golpe de execução. As outras armas não têm crítico físico e não há atributo para isso | G+C |
| Crítico Elemental | ✅ | ×1,75; chance vem de Elementaria (+2% por ponto) e da runa Olho da Tempestade (+10%). Medido com 100% de chance | G+C |
| Queimadura | ✅ | 9 por segundo (27 em 3 s) | G |
| Sangramento | ✅ | 5 por segundo por pilha, até 5 pilhas (75 em 3 s no máximo) | G |
| Choque | ✅ | 16 por segundo, em pulsos de meio segundo | G |
| Defesa reduzida e Armadura rachada | ✅ | alvo recebe +25%. As duas juntas não somam | G+C |
| Atordoamento, lentidão, empurrão | ✅ | aplicados e com fim no tempo certo; pesados e chefes não são empurrados. O Gancho da Foice puxa inimigo comum e, contra um pesado, leva o herói até ele | G+C |
| Veneno no herói | ✅ | vem das criaturas; será detalhado na etapa das criaturas | C |
| Vantagem elemental | ✅ | Pira vence Zéfiro, que vence Basalto, que vence Maré, que vence Pira. +25% de dano e +50% de postura com vantagem; −20% de dano em desvantagem. Espada medida: 60 com vantagem, 48 neutro, 38 em desvantagem | G |
| Vantagem nos golpes de arma | ✅ | vale também para o dano físico: conta a Essência equipada | G+C |
| Invulnerabilidade | ✅ | durante a esquiva e em saltos acima de 1 m. O golpe evitado mostra "Esquivou" | G |
| Mira automática | ✅ | alvo mais próximo até 3 m além do alcance; animais pacíficos ficam por último; sem alvo, vai para onde o herói olha | G+C |
| Mira manual | ✅ | mouse no PC; arrastar o botão no toque. Tem prioridade sobre a automática | G |
| Indicador de alcance | ✅ | prévia no chão ao arrastar e área durante o golpe, com progresso | G |
| Sincronia entre animação e dano | ✅ | dano no quadro do golpe, com diferença de até 0,03 s em todos os combos e 1ªs habilidades das 17 armas | G |
| Interromper golpe com a esquiva | ✅ | o golpe não sai e não causa dano | G |
| Atacar com a arma guardada | ✅ | o golpe espera o saque terminar | G+C |
| Variantes da mesma categoria compartilham o armazenamento? | ✅ sim | pontos e tempos vêm da categoria; toda variante herda | G+C |
| Presas da Tempestade são adagas duplas? | ✅ sim | guardadas em `adagas_duplas` (lombar, cruzadas, 0,25 e 0,5 s). Os golpes e as especialidades são próprios | G+C |
| Avanço com Corte da Espada de Madeira | ⚠️ | sem dano de 1 a 2,3 m; acerta de 2,6 a 6 m | G |

---

# 3. Maestria e evolução visual

## 3.1 Regras

| Item | Estado | Comportamento real | Prova |
|---|---|---|---|
| XP individual por arma | ✅ | cada arma tem nível e XP próprios; vender não apaga | G+C |
| Evolução por combate | ✅ | o XP do inimigo é repartido pelo dano que cada arma causou. Teste: 60% e 40% de dano deram 18 e 12 de 30 XP | G |
| Evolução no ferreiro | ✅ | o Bram vende XP com moedas e materiais, com pagamento parcial | G+C |
| Evolução híbrida | ✅ | 30 de combate + 25 do ferreiro subiram ao LV 2 com 5 de sobra | G |
| Excedente | ✅ | 200 de XP levaram do LV 1 ao LV 3; o que passa do LV 30 é descartado | G |
| Nível máximo | ✅ | 30 para todas as armas | G |
| Curva de XP | ✅ | 50 + 40 × (nível − 1); 17.690 no total até o LV 30 | G+C |
| Especialidades | ✅ | principal +1% por nível e secundária +0,5%, com escala de 0,5 a 1 conforme o atributo | G+C |
| 1ª habilidade | ✅ | LV 1 | G |
| LV 5: básico aprimorado | ✅ | +8% de dano | G+C |
| LV 10: 2ª habilidade | ✅ | nas 17 armas; no LV 9 ainda é a Esquiva Básica | G |
| LV 15: 1ª habilidade aprimorada | ✅ | +12% de dano | G+C |
| LV 20: passiva exclusiva | 🔴 | `EXTRAS_MAESTRIA` está vazio | C |
| LV 25: 2ª habilidade aprimorada | ✅ | −12% de recarga | G+C |
| LV 30: técnica alternativa | 🔴 | `EXTRAS_MAESTRIA` está vazio | C |
| Esquiva universal | ✅ | substitui a 2ª habilidade até o LV 9, em qualquer arma | G |
| Saves antigos | ✅ | as armas que o jogador já tinha mantêm a 2ª habilidade mesmo abaixo do LV 10 | C |
| Tier permanente | 🟡 | cada arma tem Tier fixo (T1 a T3 em uso), mas ele não muda número nenhum. T4 a T7 têm só o nome | G+C |

## 3.2 Curva de XP completa

| Nível | XP para o próximo | XP acumulado | Nível | XP para o próximo | XP acumulado |
|---|---|---|---|---|---|
| 1 | 50 | 0 | 16 | 650 | 4950 |
| 2 | 90 | 50 | 17 | 690 | 5600 |
| 3 | 130 | 140 | 18 | 730 | 6290 |
| 4 | 170 | 270 | 19 | 770 | 7020 |
| 5 | 210 | 440 | 20 | 810 | 7790 |
| 6 | 250 | 650 | 21 | 850 | 8600 |
| 7 | 290 | 900 | 22 | 890 | 9450 |
| 8 | 330 | 1190 | 23 | 930 | 10340 |
| 9 | 370 | 1520 | 24 | 970 | 11270 |
| 10 | 410 | 1890 | 25 | 1010 | 12240 |
| 11 | 450 | 2300 | 26 | 1050 | 13250 |
| 12 | 490 | 2750 | 27 | 1090 | 14300 |
| 13 | 530 | 3240 | 28 | 1130 | 15390 |
| 14 | 570 | 3770 | 29 | 1170 | 16520 |
| 15 | 610 | 4340 | 30 | máximo | 17690 |

## 3.3 Atributos nos níveis 1, 10, 20 e 30

Dano medido em gameplay; DPS e postura calculados pelo próprio jogo. Na 1ª habilidade com três projéteis, o valor é com os três acertando. "Recarga" é a da 2ª habilidade, que só existe a partir do LV 10; no LV 1 vale a Esquiva Básica, de 5 s.

| Arma | LV | Básico (combo) | DPS | Postura/s | 1ª habilidade | Recarga |
|---|---|---|---|---|---|---|
| Manopla | 1 | 20 + 32 + 34 + 48 | 73,6 | 35,2 | 70 | 5 s (esquiva) |
| Manopla | 10 | 22 + 36 + 38 + 54 | 82,6 | 38,3 | 70 | 5 s |
| Manopla | 20 | 22 + 38 + 40 + 57 | 85,9 | 41,8 | 78 | 5 s |
| Manopla | 30 | 22 + 40 + 42 + 59 | 89,3 | 45,4 | 78 | 4,4 s |
| Espada Larga | 1 | 48 | 53,3 | 17,8 | 75 | 5 s (esquiva) |
| Espada Larga | 10 | 57 | 62,8 | 18,6 | 82 | 7 s |
| Espada Larga | 20 | 62 | 68,5 | 19,5 | 100 | 7 s |
| Espada Larga | 30 | 67 | 74,3 | 20,4 | 108 | 6,16 s |
| Pistola | 1 | 18 | 69,2 | 15,4 | 90 | 5 s (esquiva) |
| Pistola | 10 | 19 | 78,8 | 16,2 | 90 | 4 s |
| Pistola | 20 | 19 | 83,3 | 17,1 | 102 | 4 s |
| Pistola | 30 | 19 | 87,8 | 18,1 | 102 | 3,52 s |
| Besta | 1 | 64 | 61 | 15,2 | 95 | 5 s (esquiva) |
| Besta | 10 | 75 | 71,8 | 15,2 | 108 | 6 s |
| Besta | 20 | 82 | 78,3 | 15,2 | 137 | 6 s |
| Besta | 30 | 89 | 84,9 | 15,2 | 153 | 5,28 s |
| Lança | 1 | 34 | 63 | 16,7 | 46 | 5 s (esquiva) |
| Lança | 10 | 40 | 74,1 | 16,7 | 46 | 6 s |
| Lança | 20 | 44 | 80,9 | 16,7 | 52 | 6 s |
| Lança | 30 | 47 | 87,7 | 16,7 | 52 | 5,28 s |
| 2 Adagas | 1 | 17 | 68 | 16 | 58 | 5 s (esquiva) |
| 2 Adagas | 10 | 18 | 77,4 | 16,9 | 58 | 3,2 s |
| 2 Adagas | 20 | 18 | 81,8 | 17,8 | 65 | 3,2 s |
| 2 Adagas | 30 | 18 | 86,2 | 18,8 | 65 | 2,82 s |
| Presas | 1 | 26 + 38 | 76,1 | 22,5 | 82 | 5 s (esquiva) |
| Presas | 10 | 29 + 41 | 82,1 | 22,5 | 82 | 3,4 s |
| Presas | 20 | 29 + 41 | 82,1 | 22,5 | 91 | 3,4 s |
| Presas | 30 | 29 + 41 | 82,1 | 22,5 | 91 | 2,99 s |
| Espada de Madeira | 1 | 18 + 18 + 30 | 35,5 | 19,9 | 40 | 5 s (esquiva) |
| Espada de Madeira | 10 | 21 + 21 + 35 | 41,8 | 20,8 | 44 | 5 s |
| Espada de Madeira | 20 | 23 + 23 + 39 | 45,6 | 21,8 | 53 | 5 s |
| Espada de Madeira | 30 | 25 + 25 + 42 | 49,4 | 22,8 | 58 | 4,4 s |
| Adagas de Madeira | 1 | 10 + 10 + 10 + 10 + 24 | 41 | 14,7 | 35 | 5 s (esquiva) |
| Adagas de Madeira | 10 | 11 + 11 + 11 + 11 + 26 | 46,7 | 15,5 | 35 | 2,8 s |
| Adagas de Madeira | 20 | 11 + 11 + 11 + 11 + 26 | 49,4 | 16,4 | 39 | 2,8 s |
| Adagas de Madeira | 30 | 11 + 11 + 11 + 11 + 26 | 52 | 17,3 | 39 | 2,46 s |
| Arco de Madeira | 1 | 55 | 38,7 | 14,8 | 60 | 5 s (esquiva) |
| Arco de Madeira | 10 | 65 | 47,3 | 15,3 | 60 | 4,5 s |
| Arco de Madeira | 20 | 71 | 53,7 | 16 | 66 | 4,5 s |
| Arco de Madeira | 30 | 77 | 60,4 | 16,6 | 66 | 3,96 s |
| Manoplas de Madeira | 1 | 12 + 19 + 20 + 29 | 44 | 40,7 | 40 | 5 s (esquiva) |
| Manoplas de Madeira | 10 | 13 + 21 + 23 + 33 | 49,3 | 44,3 | 40 | 5 s |
| Manoplas de Madeira | 20 | 13 + 22 + 24 + 34 | 51,3 | 48,4 | 45 | 5 s |
| Manoplas de Madeira | 30 | 13 + 23 + 25 + 36 | 53,3 | 52,5 | 45 | 4,4 s |
| Katana | 1 | 25 + 25 + 30 + 44 (sem crítico) | 67,5 | 21,4 | 62 com crítico até 112 | 5 s (esquiva) |
| Katana | 10 | 27 + 27 + 32 + 48 (sem crítico) | 75,3 | 21,4 | 62 com crítico até 122 | 5 s |
| Katana | 20 | 27 + 27 + 32 + 48 (sem crítico) | 77,8 | 21,4 | 69 com crítico até 149 | 5 s |
| Katana | 30 | 27 + 27 + 32 + 48 (sem crítico) | 80,4 | 21,4 | 69 com crítico até 161 | 4,4 s |
| Foice | 1 | 34 + 32 + 40 + 56 | 53,3 | 23,7 | 66 | 5 s (esquiva) |
| Foice | 10 | 37 + 38 + 47 + 66 | 61,6 | 24,7 | 66 | 6 s |
| Foice | 20 | 37 + 41 + 51 + 72 | 66,2 | 25,9 | 74 | 6 s |
| Foice | 30 | 37 + 45 + 56 + 78 | 70,7 | 27,1 | 74 | 5,28 s |
| Manoplas Slime | 1 | 20 + 32 + 34 + 48 | 73,6 | 35,2 | 70 | 5 s (esquiva) |
| Manoplas Slime | 10 | 22 + 36 + 38 + 54 | 82,6 | 38,3 | 70 | 5 s |
| Manoplas Slime | 20 | 22 + 38 + 40 + 57 | 85,9 | 41,8 | 78 | 5 s |
| Manoplas Slime | 30 | 22 + 40 + 42 + 59 | 89,3 | 45,4 | 78 | 4,4 s |
| Lupinas | 1 | 17 | 68 | 16 | 58 | 5 s (esquiva) |
| Lupinas | 10 | 18 | 77,4 | 16,9 | 58 | 3,2 s |
| Lupinas | 20 | 18 | 81,8 | 17,8 | 65 | 3,2 s |
| Lupinas | 30 | 18 | 86,2 | 18,8 | 65 | 2,82 s |
| Manoplas Basalto | 1 | 20 + 32 + 34 + 48 | 73,6 | 35,2 | 70 | 5 s (esquiva) |
| Manoplas Basalto | 10 | 22 + 36 + 38 + 54 | 82,6 | 38,3 | 70 | 5 s |
| Manoplas Basalto | 20 | 22 + 38 + 40 + 57 | 85,9 | 41,8 | 78 | 5 s |
| Manoplas Basalto | 30 | 22 + 40 + 42 + 59 | 89,3 | 45,4 | 78 | 4,4 s |
| Arco Silvestre | 1 | 92 | 64,8 | 18,3 | 102 | 5 s (esquiva) |
| Arco Silvestre | 10 | 108 | 79,1 | 19 | 102 | 4,5 s |
| Arco Silvestre | 20 | 118 | 89,9 | 19,8 | 114 | 4,5 s |
| Arco Silvestre | 30 | 128 | 101,1 | 20,5 | 114 | 3,96 s |

As Presas foram medidas com o ×1,2 da Voltriz; o DPS da tabela não o inclui. Arcos medidos com a corda cheia.

**Metas de Tier, segundo o diagnóstico do próprio jogo:**

| Categoria | Meta | DPS de um lado | DPS do outro | Cumpre? |
|---|---|---|---|---|
| Espadas | T1 LV 30 > T2 LV 1 | 49,4 | 53,3 | ⚠️ não |
| Espadas | T1 LV 30 ≈ T2 LV 5 | 49,4 | 59,9 | ⚠️ não |
| Espadas | T2 LV 10 > T1 LV 30 | 62,8 | 49,4 | ✅ |
| Adagas | T1 LV 30 > T2 LV 1 | 52 | 68 | ⚠️ não |
| Adagas | T1 LV 30 ≈ T2 LV 5 | 52 | 75,2 | ⚠️ não |
| Adagas | T2 LV 10 > T1 LV 30 | 77,4 | 52 | ✅ |
| Adagas | T3 LV 1 > T1 LV 30 | 76,1 | 52 | ✅ |
| Manoplas | T1 LV 30 > T2 LV 1 | 53,3 | 73,6 | ⚠️ não |
| Manoplas | T1 LV 30 ≈ T2 LV 5 | 53,3 | 80,9 | ⚠️ não |
| Manoplas | T2 LV 10 > T1 LV 30 | 82,6 | 53,3 | ✅ |

Duas comparações que chamam atenção:

- **Arco Silvestre (T2)** tem o maior DPS no LV 30: 101,1.
- **Presas (T3, lendárias)** ficam em 82,1 no LV 30, abaixo de Manoplas (89,3), Adagas (86,2), Lança (87,7) e Pistola (87,8). O choque, a armadura rachada e o ×1,2 da Voltriz não entram nessa conta, e o ×1,2 vale para qualquer arma.

## 3.4 Transformações visuais

As 7 formas foram montadas no jogo para as 17 armas. Em 16 delas, as sete têm geometria diferente entre si; na Katana, LV 1 e LV 5 têm a mesma geometria e mudam só na cor (G).

| Arma | Formas diferentes | Triângulos em LV 1 / 5 / 10 / 15 / 20 / 25 / 30 | Refinamento muda o modelo |
|---|---|---|---|
| Manopla | 7 | 4848 / 5168 / 6016 / 3776 / 2720 / 3576 / 3384 | sim |
| Espada Larga | 7 | 2468 / 2748 / 3156 / 1680 / 1552 / 2284 / 2144 | sim |
| Pistola | 7 | 2080 / 1728 / 1276 / 1612 / 1168 / 2700 / 1472 | sim |
| Besta | 7 | 5896 / 4528 / 3272 / 2932 / 2784 / 4048 / 4420 | sim |
| Lança | 7 | 4624 / 1640 / 1788 / 1748 / 1792 / 2580 / 2056 | sim |
| 2 Adagas | 7 | 4032 / 4432 / 4960 / 2472 / 2976 / 2952 / 3800 | sim |
| Presas | 7 | 2808 / 3512 / 3640 / 3736 / 5816 / 6112 / 6992 | sim |
| Espada de Madeira | 7 | 2208 / 2676 / 1484 / 1680 / 1552 / 2284 / 2144 | sim |
| Adagas de Madeira | 7 | 3792 / 2744 / 2120 / 2472 / 2976 / 2952 / 3800 | sim |
| Arco de Madeira | 7 | 4092 / 5340 / 4108 / 3996 / 2292 / 5660 / 3676 | sim |
| Manoplas de Madeira | 7 | 2384 / 5104 / 4144 / 3776 / 2720 / 3576 / 3384 | sim |
| Katana | 6 (LV 1 e 5 mudam só na cor) | 1660 / 1660 / 1540 / 2124 / 1852 / 2092 / 2420 | sim |
| Foice | 7 | 3716 / 1848 / 1512 / 7120 / 2276 / 7408 / 2320 | sim |
| Manoplas Slime | 7 | 2600 / 2920 / 3240 / 3576 / 3808 / 4144 / 5360 | sim |
| Lupinas | 7 | 2504 / 2904 / 3160 / 2472 / 2976 / 2952 / 3800 | sim |
| Manoplas Basalto | 7 | 6380 / 6700 / 6812 / 3776 / 2720 / 3576 / 3384 | sim |
| Arco Silvestre | 7 | 4772 / 4948 / 5132 / 3996 / 2292 / 5660 / 3676 | sim |

**Materiais por marco:**

| Linha | LV 1 | LV 5 | LV 10 | LV 15 | LV 20 | LV 25 | LV 30 |
|---|---|---|---|---|---|---|---|
| T1 (madeira, Lança, Besta, Pistola, Katana, Foice) | Madeira e corda | Madeira escura e bronze | Ferro rebitado | Aço polido | Aço escuro e cristal | Aço e ouro | Forma definitiva |
| T2 e Basalto | Original | Original com bronze | Original com ferro rebitado | Aço polido | Aço escuro e cristal | Aço e ouro | Forma definitiva |
| Manoplas de Slime | Gel leve | Gel e bronze | Gel e ferro | Gel denso e aço | Gel denso e núcleo | Gel e ouro | Forma definitiva |
| Presas da Tempestade | Original | Escamas | Serrilha | Cristais elétricos | Raios nas lâminas | Pontas energizadas | Asas da Voltriz |

**Efeitos por marco** (Espada, em combate, qualidade Alta):

| Efeito | LV 1 | LV 10 | LV 15 | LV 20 | LV 25 | LV 30 |
|---|---|---|---|---|---|---|
| Reflexo na lâmina | 0 | 0,55 | 0,70 | 0,75 | 0,90 | 1,00 |
| Rastro do golpe | 0 | 0,35 | 0,55 | 0,70 | 0,90 | 1,10 |
| Cristais acesos | 0 | 0 | ✓ | ✓ | ✓ | ✓ |
| Impacto reforçado | 0 | 0 | 0,35 | 0,55 | 0,75 | 1,00 |
| Aura | não | não | não | sim | sim | sim |
| Partículas | não | não | não | sim | sim | sim |
| Pulso | não | não | não | não | sim | sim |
| Assinatura do LV 30 | não | não | não | não | não | sim |

| Item | Estado | Detalhe | Prova |
|---|---|---|---|
| Formas nos LV 1, 5, 10, 15, 20, 25 e 30 | ✅ | 17 armas | G |
| Refinamentos entre os marcos | ✅ | até 4 por marco, mudam a peça a cada nível | G |
| Formas próprias das variantes do LV 15 ao 30 | 🟡 | ver achado 5 | G |
| Auras, partículas e rastros | ✅ | intensidade muda com a arma guardada, na mão ou em combate | G+C |
| Cor pelo pacto | ✅ | sem pacto fica neutra; Presas sempre raio; Slime sempre slime | G+C |
| Perfis Baixa, Média e Alta | ✅ | no toque começa em Média, no PC em Alta | C |
| Efeito de ascensão ao passar um marco | ✅ | guardado para depois do combate | C |
| Modelos definitivos em .glb por marco | 🔴 | `ARQUIVOS_ASCENSAO` está vazio; todas as formas são procedurais | C |

---

# 4. Armaduras e equipamentos

## 4.1 Todas as armaduras

| Nome | Modelo | Tier | Defesa | Dano sofrido de um golpe de 100 (G) | Atributos | Passiva | Benefícios | Desvantagens | Obtenção | Receita | Disponibilidade | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Armadura de Ferro Lisa | procedural definitivo | T1 (sem Tier cadastrado) | 40% | 60 | nenhum | nenhuma | — | nenhuma | Loja do Bram, 580 AC, depois de reconstruir a oficina e com afinidade 40 | — | Aventura | ⚠️ texto diz "inicial" |
| Vanguarda do Cristal do Vazio | .glb | T1 (sem Tier cadastrado) | 40% | 60 | nenhum | nenhuma | — | nenhuma | **Nenhuma em aventura nova** | — | Só save antigo e Laboratório | ⚠️ sem obtenção em aventura nova |
| Armadura Sentinela de Slime | .glb | T2 | 20% | 40 no 1º, 80 nos seguintes | nenhum | **Corpo Elástico**: A cada 15 s, o próximo golpe tira metade do dano e solta uma onda que afasta os inimigos. | — | nenhuma | Fabricar ou contratar o Bram (−25% de material) | 20× Gelatina de Slime, 1× Núcleo de Slime, 3× Tecido (Bancada) | Aventura, após descobrir os materiais | ✅ |
| Armadura do Lobo | procedural, provisório | T2 | 15% | 85 | nenhum | **Instinto de Caça**: Cada ataque básico que acerta dá +4% de velocidade de ataque por 4 s, até 3 vezes. | — | nenhuma | Fabricar ou contratar o Bram (−25% de material) | 12× Pelagem de Lobo, 6× Couro, 4× Corda (Bancada) | Aventura, após descobrir os materiais | 🟡 modelo provisório |
| Armadura do Morcego da Tempestade | procedural, provisório | T3 | 20% | 80 | vida −10%, recarga −10% | **Impulso Voltaico**: Depois de usar a habilidade de movimento, o próximo ataque básico que acerta solta uma descarga elétrica. | Habilidades com 10% menos recarga | Vida máxima −10% (500 vira 450) | Fabricar ou contratar o Bram (−25% de material) | 15× Escama de Voltrix, 6× Membrana de Morcego, 1× Núcleo da Tempestade (Bigorna) | Aventura, após descobrir os materiais e vencer a Voltriz | 🟡 modelo provisório |
| Armadura do Besouro de Basalto | procedural, provisório | T3 | 45% | 55 | velocidade −10% | **Carapaça**: Parado por 2 s, o próximo golpe que vier pela frente tira 25% menos do que passaria da armadura. Pelas costas não protege. | Maior defesa do jogo | Movimento −10% | Fabricar ou contratar o Bram (−25% de material) | 15× Carapaça de Basalto, 6× Lingote de Ferro, 4× Couro (Bigorna) | Aventura, após descobrir os materiais e derrotar 1 Besouro | 🟡 modelo provisório |
| Armadura da Mata | procedural, provisório | T2 | 15% | 85 | nenhum | **Agilidade Selvagem**: Fora de combate, o sprint gasta 20% menos estamina e ela volta 15% mais rápido. | Fôlego para explorar | nenhuma | Fabricar ou contratar o Bram (−25% de material) | 12× Pelagem Vegetal, 8× Fibra Resistente, 3× Tecido (Bancada) | Aventura, após descobrir os materiais | 🟡 modelo provisório |

A opção 0 é "Sem armadura". Só a armadura equipada conta: há um único espaço de armadura, sem capacete, botas ou luvas separadas.

## 4.2 Equipamentos de criaturas (9 peças)

| Peça | Passiva | O que faz | Recarga interna | Acúmulos | Receita | Passiva em gameplay |
|---|---|---|---|---|---|---|
| Sentinela de Slime | Corpo Elástico | A cada 15 s, o próximo golpe tira metade do dano e solta uma onda que afasta os inimigos. | 15 s | 1 | 20× Gelatina de Slime, 1× Núcleo de Slime, 3× Tecido (Bancada) | ✅ |
| Manoplas de Slime | Impacto Elástico | O último soco do combo solta uma onda de gelatina que deixa os inimigos 40% mais lentos por 2,5 s. | 1 s | 1 | 12× Gelatina de Slime, 1× Núcleo de Slime, 2× Couro (Bancada) | ✅ |
| Armadura do Lobo | Instinto de Caça | Cada ataque básico que acerta dá +4% de velocidade de ataque por 4 s, até 3 vezes. | sem recarga | 3 | 12× Pelagem de Lobo, 6× Couro, 4× Corda (Bancada) | ✅ |
| Adagas Lupinas | Caçador | +10% de dano contra inimigos com menos de 30% da vida. | sem recarga | 1 | 6× Presa, 3× Lingote de Ferro, 2× Couro (Bigorna) | ✅ |
| Morcego da Tempestade | Impulso Voltaico | Depois de usar a habilidade de movimento, o próximo ataque básico que acerta solta uma descarga elétrica. | 3 s | 1 | 15× Escama de Voltrix, 6× Membrana de Morcego, 1× Núcleo da Tempestade (Bigorna) | ✅ |
| Besouro de Basalto | Carapaça | Parado por 2 s, o próximo golpe que vier pela frente tira 25% menos do que passaria da armadura. Pelas costas não protege. | sem recarga | 1 | 15× Carapaça de Basalto, 6× Lingote de Ferro, 4× Couro (Bigorna) | ✅ |
| Manoplas de Basalto | Impacto Sísmico | O último soco do combo treme o chão e quebra mais a postura de quem está em volta. Não dá dano a mais. | 1 s | 1 | 8× Carapaça de Basalto, 2× Chifre Resistente, 4× Lingote de Ferro (Bigorna) | ✅ |
| Armadura da Mata | Agilidade Selvagem | Fora de combate, o sprint gasta 20% menos estamina e ela volta 15% mais rápido. | sem recarga | 1 | 12× Pelagem Vegetal, 8× Fibra Resistente, 3× Tecido (Bancada) | ✅ |
| Arco Silvestre | Caçador Silvestre | Com a corda puxada, você perde só metade da velocidade que perderia. | sem recarga | 1 | 5× Madeira Tratada, 6× Fibra Resistente, 2× Tendão (Bancada) | ✅ |

## 4.3 Runas

| Runa | Efeito medido | Receita | Estado | Prova |
|---|---|---|---|---|
| Lâmina Afiada | +15% ATK | 4× Escama de Voltrix | ✅ | G+C |
| Botas Leves | +10% Vel. Mov | 4× Escama de Voltrix | ✅ | G+C |
| Núcleo Voltaico | +20% Elementaria | 3× Escama de Voltrix, 1× Núcleo da Tempestade | ✅ | G+C |
| Vigor | +100 HP | 5× Escama de Voltrix | ✅ | G+C |
| Pulso Rápido | +10% Vel. de ATK | 6× Escama de Voltrix | ✅ | G+C |
| Olho da Tempestade | +10% Crítico Elemental | 2× Núcleo da Tempestade | ✅ | G+C |

## 4.4 Verificações

| Verificação | Estado | Resultado | Prova |
|---|---|---|---|
| Aventura nova começa sem armadura | ✅ | a personalização só mostra "Sem armadura" | G |
| Equipar e desequipar | ✅ | os atributos voltam exatamente ao valor inicial | G |
| Acúmulo indevido de armadura | ✅ | 80 trocas seguidas: nenhum resto de bônus ou passiva | G |
| Trocar de peça para zerar recarga interna | ✅ | não funciona: a recarga continua contando | G |
| Runas repetidas | ✅ | não entram duas iguais; 3 espaços; 40 trocas sem sobra | G |
| Tetos com tudo no máximo | ✅ | velocidade de ataque e de movimento param em +60%; crítico em 100%; vida 2.900 | G |
| Teto de defesa | ✅ | 80%, somando qualquer fonte | G+C |
| Defesa física e elemental separadas | 🔴 | existe um só valor de defesa para todo dano | C |
| Fraqueza da Sentinela de Slime à Pira | 🟡 | o campo existe com valor 0: desligada de propósito | G+C |
| Combinação de passivas de armadura e arma | ✅ | as duas funcionam juntas, sem repetir | G |
| Compatibilidade com animações | ✅ | ver a bateria no fim: armaduras × armas × Essências e saque em todos os estágios | G |
| Encaixe da arma guardada em cada armadura | ✅ | afastamento medido por peça | G+C |
| Acessórios (anel, amuleto, capa) | 🔴 | não existe espaço nem item | C |
| Atributos aleatórios ou refino de armadura | 🔴 | não existe | C |

---

# 5. Essências e mascotes

## 5.1 As quatro Essências

Dano contra alvo do mesmo elemento (neutro), sem Elementaria.

|  | Pira (fogo) | Maré (água) | Zéfiro (vento) | Basalto (terra) |
|---|---|---|---|---|
| **Passiva** | Brasa: a cada 3 básicos certeiros, 22 de dano e queima 3 s | Escudo de 60 a cada 8 s | +10% de velocidade por 3 s ao acertar habilidade | Pisão: a cada 4 básicos certeiros, 16 de dano e defesa reduzida por 3 s |
| **Elemental (E)** | Explosão Solar | Maré Baixa | Lâmina de Vento | Pilar Sísmico |
| Dano medido | 80 + queima | 62 | 66 | 72 |
| Recarga | 7 s | 7 s | 5 s | 8 s |
| Efeito | salto até 6,5 m, área de 3 m, queima 3 s | cone de 5,5 m, lentidão 2,5 s, empurra | projétil de 13 m que atravessa | área de 2,2 m a até 8 m, atordoa 1,1 s |
| **Suprema (R)** | Supernova | Vórtice Abissal | Ciclone | Colapso |
| Dano da ficha | 4 ondas de 68 = 272 | 7 pulsos de 40 = 280 | 10 pulsos de 30 = 300 | 1 impacto de 210 |
| Dano medido em 1 alvo | 307 (com a queima) | 340 (quebrou a postura no meio) | 354 (quebrou a postura no meio) | 210 |
| Área | cresce de 3,2 a 6,4 m em volta do herói | 4,4 m, puxa os inimigos, a até 9 m | 3,4 m em volta do herói, desvia projéteis | 4,6 m, a até 9 m, atordoa 0,8 s, 100 de postura |
| Recarga | 22 s | 22 s | 22 s | 22 s |
| **Modificador da 2ª habilidade** | 14 de dano e queima na saída | 8 de dano e lentidão na saída | 25% mais longe (4,4 vira 5,5 m) | 12 de dano e postura na chegada |
| Vence / perde de | Zéfiro / Maré | Pira / Basalto | Basalto / Pira | Maré / Zéfiro |
| **Estado** | ✅ G | ✅ G | ✅ G | ✅ G |

- O modificador da 2ª habilidade **não vale para a Esquiva Básica**: só aparece a partir do LV 10 da arma (G+C).
- O escudo da Maré segurou um golpe de 50 inteiro e ficou com 10 (G).

## 5.2 Mascotes

|  | Pira | Maré | Zéfiro | Basalto |
|---|---|---|---|---|
| Modelo 3D | `gecko.glb` | `mare.glb` | `zefiro.glb` | `basalto.glb` |
| Carregou e apareceu | ✅ G | ✅ G | ✅ G | ✅ G |
| Triângulos com contorno | 21.120 | 11.864 | 22.970 | 14.476 |
| Expressões vistas | normal, feliz, dor | normal, feliz, dor | normal, feliz, dor | normal, carrancudo, calmo, dor |
| Como se move | no chão | flutua | flutua | no chão |
| Segue o herói | ✅ G | ✅ G | ✅ G | ✅ G |
| Vai até o ponto da habilidade | ✅ G | ✅ G | ✅ G | ✅ G |

Os desenhos 2D antigos dos mascotes continuam como reserva, usados só se o .glb falhar (C).

## 5.3 Confirmações pedidas

| Pergunta | Resposta | Estado | Prova |
|---|---|---|---|
| O pacto é permanente? | **Sim.** Testado com a cerimônia completa (os quatro elementos) e com tentativas de burlar: depois de firmar, tentar Pira, Zéfiro, Basalto ou nenhuma, firmar outro pacto, treinar outro elemento e apertar Z, X, C, V não mudou nada. Continuou depois de recarregar a página. Só uma aventura nova recomeça; no Laboratório a troca é livre | ✅ | G |
| A Suprema exige LV 20 e pacto? | **Sim, em aventura nova.** LV 20 sem Essência: não sai. Com pacto no LV 1 e no LV 19: não sai. Com pacto no LV 20: sai | ✅ | G |
| Há exceção? | **Sim, em saves antigos.** Quem já tinha Essências usa a Suprema sem pacto, troca de Essência livremente até confirmar a migração e mantém a Suprema mesmo no LV 5 | 🔗 | G+C |
| O treinamento permite testar sem desbloquear? | **Sim.** Os quatro elementos foram usados com elemental e Suprema. Ao encerrar, nada ficou: sem Essência, sem pacto, sem XP e sem mudança no kit salvo | ✅ | G |
| O mascote aparece no treinamento? | **Não**, só depois da cerimônia | ✅ | G |
| Cair no treinamento mata? | **Não.** A vida volta e o treino recomeça | ✅ | G |
| O mascote tem vida própria? | **Não.** Nem campo de vida nem barra | ✅ | G+C |
| O mascote recebe dano? | **Não.** Não está na lista de alvos. Quando o herói apanha, só faz cara de dor | ✅ | G+C |
| Gera penalidade? | **Não.** Continua ao lado do herói mesmo quando ele cai, e pacto e Essência ficam iguais no renascimento | ✅ | G |

---

# 6. Restos no projeto ligados a esta etapa

| Arquivo ou campo | Situação | Prova |
|---|---|---|
| `assets/bodyF.webp`, `bodyM.webp`, `face.webp`, `hair.webp`, `weapons.webp` | 🔴 nenhum trecho do jogo os carrega; somam cerca de 1,55 MB | C |
| `assets/mascots.webp` | reserva, só se os .glb falharem; é baixado mesmo assim | C |
| Campos `gender`, `eyes`, `nose`, `mouth`, `hair`, `hairColor`, `acc`, `accColor` do save | 🔴 gravados e nunca lidos | C |
| `EYE_STYLES`, `BROW_STYLES` e `setStyle` do rosto | 🔴 prontos, sem ninguém que os chame | C |
| `EXTRAS_MAESTRIA`, `ARQUIVOS_ASCENSAO` | 🔴 estruturas vazias, à espera de conteúdo | C |
| `CONFIG_ESTAMINA_MONTARIA` | 🔴 desligado | C |

# 7. O que não foi possível verificar

- ❓ FPS, aquecimento e resposta ao toque no Xiaomi Pad 7, no celular e no PC reais.
- ❓ Sensação de peso, ritmo e legibilidade dos golpes: é julgamento de quem joga.
- ❓ Quanto tempo de jogo leva para chegar ao LV 30: a curva foi confirmada, o ritmo de caça não foi simulado.

# 8. Testes executados nesta etapa

**Testes novos desta auditoria:** velocidades, estamina, esquiva, invulnerabilidade, morte, checkpoint, teclado, mouse e toque real em 3 telas; dano, alcance, postura, crítico, estados e sincronia das 17 armas; dano nos LV 1, 10, 20 e 30; XP, LV 10 e as 7 formas; 7 armaduras, 6 runas e tetos; 4 Essências, 4 mascotes, treinamento e pacto. Nenhum erro de página.

**Baterias anteriores, repetidas na cópia isolada:**

| Bateria | Passaram | Falharam |
|---|---|---|
| Estamina: gasto, recuperação, exaustão, vários FPS | 8 | 0 |
| Estamina: HUD, botão, manche e save | 23 | 0 |
| Katana: combo e habilidades | 26 | 0 |
| Katana: corrida, bainha e guarda | 20 | 0 |
| Foice: combo, crescente e gancho | 25 | 1 |
| Maestria: níveis, desbloqueios e save | 20 | 0 |
| Maestria: divisão do XP em combate | 10 | 0 |
| Ferreiro: compra, parcial e híbrida | 23 | 0 |
| Energia visual e identidade das armas | 25 | 0 |
| Passivas de Slime, Lobo e Tempestade | 26 | 0 |
| Equipamentos de criaturas: saves, Bram, venda | 11 | 0 |
| Central dos Equipamentos de Criaturas | 13 | 0 |
| Passivas de Besouro, Basalto, Mata e Silvestre | 18 | 0 |
| Receitas e materiais das peças | 20 | 0 |
| 240 combinações de armadura, arma e Essência; 120 de saque; 300 trocas | 14 | 0 |
| Armas guardadas: Central e save | 23 | 0 |
| Slots rápidos | 26 | 0 |
| Treinamento, cerimônia e trava do pacto | 23 | 0 |
| Pacto dos 4 elementos e save antigo | 10 | 0 |
| Balanço dos braços | 17 | 0 |
| Refeições e tetos de atributos | 14 | 0 |
| Economia: itens e lojas | 19 | 0 |
| Guia de navegação | 15 | 0 |

Notas sobre as baterias:

- **Maestria e Ferreiro** foram escritas para a curva antiga (passo de 20 XP). Com o passo atual, de 40, nove conferências de número não batem por isso. Repetidas com o passo antigo, só no teste, passam todas. A curva atual foi conferida à parte (3.1 e 3.2).
- **Foice:** a falha é a comparação de tempo de quadro com a Lança, que varia com a carga da máquina de teste. Não é problema de combate. O teste é anterior à estamina e precisou recarregá-la entre os usos.
