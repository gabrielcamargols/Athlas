# ATHLAS: relatório do que existe hoje

**Data:** 24/12/2026
**Versão analisada:** a que está no ar ("Armadura de Slime"). Nenhum código foi alterado.
**Como foi feito:** leitura do código inteiro e uma passada pelo jogo em navegador simulado (golpes, mobs, chefes, missões, névoas, zonas e save), sem nenhum erro. O desempenho no Xiaomi Pad 7 **não** foi medido aqui.

**Legenda**

| Marca | Significado |
|---|---|
| ✅ | Funciona e está integrado ao jogo |
| 🧪 | Funciona, mas é ferramenta de teste ou solução provisória |
| 🟡 | Pela metade: existe o cenário, o item ou o dado, falta o sistema |
| ❌ | Não existe no código |

---

## Resumo em uma página

ATHLAS é um Action RPG 2.5D isométrico em Three.js, para tablet, celular e PC, salvo no próprio aparelho.

**O que já é jogo de verdade**
- Combate completo: 7 armas, 4 Essências, 5 botões de ação, vantagem elemental, postura, estados e recarga.
- Progressão: nível 1 a 99, 5 atributos, itens, 6 runas e troca de skills.
- Floresta de Büdun aberta (cerca de 500 × 500 m), com 8 zonas, mapa, descobertas e 2 barreiras de névoa.
- 2 mobs (Voltrix e Múgo) e 2 chefes (Voltriz e Sir Towerfield).
- 3 armaduras e 4 mascotes em 3D com rosto 2D animado.

**O que ainda não existe:** NPCs com diálogo, montarias, loja, moedas (Athlas Coins), tutorial, multiplayer/PvP, inimigo Slime e Golem de Basalto.

**O caminho jogável hoje**

Arena → Mata → Ninho (3 Voltrix → Voltriz) → Névoa 1 abre → Torre (Sir Towerfield) → Névoa 2 abre → Ravina e Pântano, que ainda não têm inimigos.

---

## 1. Personagem, Controles e Combate

### 1.1 Controles ✅

| Ação | Tablet / celular | Teclado e mouse |
|---|---|---|
| Andar | Joystick flutuante na metade esquerda da tela | WASD ou setas |
| Mirar | Automática no inimigo mais próximo | Cursor do mouse |
| Ataque básico | Segurar o botão grande | Clique esquerdo (segurar) |
| Secundária | Botão | Clique direito |
| Movimento (dash) | Botão | Espaço |
| Elemental | Botão | E |
| Suprema | Botão | R |
| Interagir | Botão que aparece perto do objeto | F |
| Inventário / Status | Botão | I |
| Mapa | Tocar no minimapa | M |
| Painel de Ambiente | Indicador no minimapa | N |
| Trocar arma | Painel de testes 🧪 | 1 a 7 |
| Trocar Essência | Aba Skills ou painel de testes | Z, X, C, V |

**Detalhes do toque:** tocar usa mira automática; segurar e arrastar mostra a área e mira na mão; voltar ao centro cancela. Um comando dado cedo demais fica guardado por 0,25 s.

**Pausa:** o jogo pausa com o Inventário ou o mapa grande abertos.

### 1.2 Armas ✅

Todas as armas têm modelo 3D, animação e som próprios. As seis primeiras já vêm liberadas.

| Arma | Básico (dano / recarga) | Secundária (dano / recarga) | Movimento (recarga) |
|---|---|---|---|
| Manopla com Espinhos | Combo de 4: Jab 20, Direto 32, Cruzado 34, Uppercut 48 | Quebra-Crânio: 70, atordoa / 6 s | Avanço Brutal / 5 s |
| Espada com Lâmina Larga | Corte amplo: 48 / 0,9 s | Giro Cortante: 75 / 6 s | Salto Esmagador / 7 s |
| Pistola | Disparo rápido: 18 / 0,26 s | Rajada: 3 tiros de 30 / 5 s | Rolamento Tático / 4 s |
| Besta | Virote: 64 / 1,05 s | Virote Perfurante: 95 / 7 s | Recuo com Gancho / 6 s |
| Lança | Estocada: 34 / 0,54 s | Varredura: 46, empurra / 6 s | Investida / 6 s |
| Duas Adagas | Cortes: 17, sangra / 0,25 s | Corte Cruzado: 58, dobra abaixo de 40% de vida / 5 s | Passo Sombrio / 3,2 s |
| **Presas da Tempestade** (prêmio da Voltriz) | Combo de 2: Garras 22 e Giro 32, que quebra armadura | Mordida Cruzada: 68 / 5 s | Dash Duplo: 2 cargas / 3,4 s |

Todo dash dá um instante de invencibilidade. Os que causam dano são os da Manopla, Espada, Lança e Presas, mais o gancho da Besta.

### 1.3 Essências (elementos) ✅

Ciclo de vantagem: **Pira → Zéfiro → Basalto → Maré → Pira**. Vantagem dá +25% de dano; desvantagem, −20%.

| Essência | Passiva | Elemental | Suprema (22 s) | Extra no dash |
|---|---|---|---|---|
| Pira (Fogo) | A cada 3 acertos do básico, o mascote dispara uma brasa | Explosão Solar: 80 / 7 s | Supernova: 4 ondas de 68 | Queima na saída |
| Maré (Água) | Escudo de 60 a cada 8 s | Maré Baixa: 62, lentidão / 7 s | Vórtice Abissal: puxa, 40 por pulso | Lentidão na saída |
| Zéfiro (Vento) | +10% de velocidade por 3 s ao acertar skill | Lâmina de Vento: 66 / 5 s | Ciclone: 30 por pulso, devolve projéteis | Dash 25% mais longo |
| Basalto (Terra) | A cada 4 acertos do básico, o mascote dá um pisão e baixa a defesa | Pilar Sísmico: 72, atordoa / 8 s | Colapso: 210 | Impacto na chegada |

### 1.4 Regras de combate ✅

- **Restrição:** 1 arma e 1 Essência por vez. Skill de outra arma ou elemento fica trancada, com aviso. Trocar no meio do golpe cancela o golpe.
- **Vida:** 500 no início. Depois de 4 s sem apanhar, recupera 8% por segundo.
- **Postura:** golpes gastam a barra de postura; quando quebra, o alvo fica 2,6 s parado e recebe +30% de dano.
- **Estados nos inimigos:** queimadura, sangramento (até 5 acúmulos), eletrocutamento, lentidão, atordoamento, defesa reduzida e armadura quebrada.
- **Críticos:** Crítico Elemental (×1,75) e críticos de execução das adagas e das Presas.
- **Avisos no chão:** todo golpe, seu ou do inimigo, mostra antes a área exata do acerto.
- **Morte:** 2 s caído e renascimento com vida cheia, sem perder nada.

### 1.5 Progressão ✅

- **Nível 1 a 99.** O próximo nível pede 100 XP + 50 por nível já subido. Cada nível dá 1 ponto.

| Atributo | Por ponto | Limite de pontos |
|---|---|---|
| Ataque Físico | +8% dano das armas | 60 |
| Vida | +40 HP | 60 |
| Velocidade de ATK | +5% (teto +60%) | 12 |
| Velocidade de Movimento | +4% (teto +60%) | 15 |
| Elementaria | +10% dano elemental e do mascote, +2% crítico | 60 |

- **Troca de skills:** os 4 botões podem ser rearranjados com as skills da arma e da Essência atuais.
- **Runas:** 6 no total, 3 espaços, forjadas com materiais.

| Runa | Efeito | Custo |
|---|---|---|
| Lâmina Afiada | +15% ATK | 4 Escamas |
| Botas Leves | +10% movimento | 4 Escamas |
| Núcleo Voltaico | +20% Elementaria | 3 Escamas + 1 Núcleo |
| Vigor | +100 HP | 5 Escamas |
| Pulso Rápido | +10% velocidade de ATK | 6 Escamas |
| Olho da Tempestade | +10% Crítico Elemental | 2 Núcleos |

---

## 2. Armaduras e Customização

### 2.1 Corpo e armaduras ✅

| Opção | Tipo | Defesa | Observação |
|---|---|---|---|
| Sem armadura | Corpo 3D feito por código | 0% | Rosto 2D animado: pisca, dano, esforço, alegria, desmaio |
| Ferro Lisa | Placas 3D feitas por código | 40% | Rosto à mostra |
| Vanguarda do Cristal do Vazio | `.glb` Mixamo | 40% | Usa Walking e Running do arquivo; cabeça do herói à mostra. **É a que vem vestida num jogo novo** |
| Sentinela de Slime | `.glb` Mixamo | 40% | Capacete fechado, material de gelatina, estica e achata |

### 2.2 Como a troca funciona ✅

- Dois caminhos: **Customizar Personagem → Armadura** ou **Inventário → Itens**.
- A troca é na hora, sem animação de vestir. Não há tecla de atalho.
- O único bônus é a defesa, igual nas três: a escolha hoje é só visual.
- Se um `.glb` não carregar, o corpo base aparece no lugar.

### 2.3 Customização ✅

- Tom de pele (8 tons ou cor livre), altura (85% a 115%), peso (80% a 135%), girar e sortear.
- 🟡 Cabelo, roupas, corpo feminino, olhos, nariz, boca e acessórios: só restaram os dados salvos e as folhas antigas. Não há opção na tela desde que o personagem virou 3D.

---

## 3. Pets e Montarias

### 3.1 Mascotes ✅

O mascote é ligado à **Essência**: trocar de elemento troca de mascote. Todos seguem o herói, reagem a dano e a interações, piscam e olham para você ou para o inimigo.

| Mascote | Como segue | Animação do corpo | Rosto 2D | Em combate |
|---|---|---|---|---|
| **Zéfiro** (criatura-pipa de um olho) | Voa | Asas, orelhas e cauda; inclina nas curvas | Um olho só | Vento a favor, Lâmina de Vento e Ciclone |
| **Basalto** (tartaruga de pedra) | Anda | Patas, mandíbula e cauda; cochila depois de 9 s parado | Olhos sobre os pintados | Pisão, Pilar Sísmico e Colapso |
| **Maré** (criatura de água com tentáculos) | Flutua, com atraso | Tentáculos em onda | Olhos e boca | Escudo, Maré Baixa e Vórtice |
| **Pira** (lagarto de fogo) | Anda, rebolando | Trote diagonal, cabeça atrasada, cauda em onda | Olhos, boca e dois olhos falsos na cauda | Brasa, Explosão Solar e Supernova. O fogo pela boca é só visual |

**Limites de hoje:** o mascote não tem vida, nível, nome, captura nem ataque por conta própria. Ele só age pela passiva e pelas skills da Essência.

### 3.2 Montarias 🟡

**O sistema não existe.** Há só a peça inicial:
- A **Sela de Montaria**, item-chave achado na Passagem Secreta do Pântano. Fica no inventário e não faz nada.
- Faltam: montar e desmontar, qual animal é montável, velocidade, pose sentada e regras de combate.

---

## 4. Mundo, NPCs e Inimigos

### 4.1 Áreas ✅

| Zona | O que tem hoje | Falta |
|---|---|---|
| Arena das Brumas | Início do jogo, 3 bonecos de treino | — |
| Mata Fechada | Trilha sinuosa, clareiras, vegetação com colisão nos troncos | Mobs: 23 clareiras já reservadas |
| Ninho da Tempestade | 3 Voltrix, 2 Múgos e a Voltriz | — |
| Vila dos Woodanyks | 4 cabanas, 3 barracas, lanternas | Moradores, loja, diálogos |
| Clareira da Torre | Chefe Sir Towerfield, fogueira, checkpoint | Diálogo |
| Aldeia da Guilda Primitiva | Paliçada, tendas, totens, entrada escondida | NPCs e função |
| Ravina do Basalto | Arena circular do Golem, 2 baús selados | O Golem e o conteúdo dos baús |
| Pântano Sombrio | Poças que atrasam, árvores retorcidas | Mobs: 3 pontos reservados |
| Passagem Secreta | Gruta com a Sela | — |

**Exploração:** minimapa e mapa grande com névoa de guerra, 6 lugares para descobrir com aviso na primeira visita, 2 barreiras de névoa que barram andar, dash e salto.

### 4.2 Dia/noite, estações e clima ✅ (só visual)

- **Dia:** manhã/dia, entardecer e noite (Muaniris). A volta completa leva 8 min e pode ser pausada.
- **Estações:** primavera, verão, outono e inverno. Mudam copas, grama, luz, folhas no ar e neve. A troca é manual.
- **Clima:** limpo, chuva, tempestade, neblina e neve. A troca é manual.
- 🟡 **Nada disso afeta o jogo ainda:** não muda inimigos, drops nem dano. O código já avisa quando hora, estação ou clima mudam, então dá para ligar regras a isso.

### 4.3 NPCs 🟡

- **Não há nenhum NPC com diálogo.** Não existe caixa de fala nem sistema de conversa.
- **Sir Towerfield** é o mais próximo disso: começa como chefe, diz frases em aviso na tela e, vencido, vira aliado e **checkpoint** (cura, zera recargas e vira seu ponto de renascimento).

### 4.4 Inimigos ✅

| Inimigo | Vida | Elemento | IA e ataques | Prêmios |
|---|---|---|---|---|
| **Voltrix** (3, em 3D) | 520 | Zéfiro | Voa em volta; um ataca por vez: investida em zigue-zague, faísca sônica, raios do alto. Vulnerável por 1,1 s depois | 45 XP; 1–2 Escamas; Poção 40%; Elixir 20% |
| **Múgo** (2, em 2D) | 380 | Maré | Foge aos pulos, cospe seiva que vira poça lenta, chicoteia de perto | 40 XP; Poção 50%; Elixir 20% |
| **Esqueleto** (invocado) | 120 | Basalto | Persegue e corta | Nada |
| Boneco de treino | 1200 | Variável | Parado; pode atacar no modo de teste | Nada |

### 4.5 Chefes ✅

| Chefe | Vida | Como começa | Ataques | Prêmios |
|---|---|---|---|---|
| **Voltriz, Mãe da Tempestade** (2D) | 3800 | Ao cair o 3º Voltrix | Rasante, Queda com onda de choque que paralisa, Nuvens perseguidoras. Fase 2 aos 50%: 25% mais rápida | 500 XP; Núcleo; 3–5 Escamas; 2 Poções; Elixir; **Presas** e bônus permanente de +15% velocidade e +20% ataque |
| **Sir Towerfield** (3D) | 3600 | Ao entrar na clareira | Tijolos flamejantes, rajada de flechas, invocação de até 3 esqueletos. Fase 2 aos 50% | 300 XP; 2–3 Poções; Elixir; 2–4 Escamas; vira aliado |

### 4.6 Citados, mas inexistentes ❌

- **Slime** como inimigo (só existe a armadura).
- **Golem de Basalto** (só a arena e a mensagem dos baús).
- **Miku** (só um exemplo num comentário do código).

---

## 5. UI, Economia, Missões e Multiplayer

### 5.1 HUD ✅

Vida e escudo, nível e XP, passiva, bônus ativos, 5 botões com recarga e cargas, minimapa, indicador de ambiente, nome da zona, barra de chefe, números de dano, avisos de item, level up e descoberta.

### 5.2 Inventário ✅

| Aba | Conteúdo |
|---|---|
| Status e LV | Nível, pontos, atributos, defesa |
| Itens | Armaduras, Poção (cura 40%), Elixir (+30% elemental por 20 s), Escama, Núcleo, Sela |
| Skills | Botões, skills permitidas e Essência ativa |
| Aprimoramentos | Forja e encaixe de runas |
| Mundo 🧪 | Só no Modo Teste: teleporte, névoas, chefes, mapa |

### 5.3 Economia ❌

Não há moedas, Athlas Coins, loja, preços nem venda. A única "compra" é forjar runas com materiais. As barracas da Vila são só cenário e objetivo de missão.

### 5.4 Missões 🟡

| Missão | Objetivo | Efeito |
|---|---|---|
| Explorar a Vila | Examinar 3 barracas | Abre a Névoa 1 |
| Derrotar os Voltrix | 3 Voltrix | Abre a Névoa 1 (basta uma das duas) |
| Vencer Sir Towerfield | Derrotar o chefe | Abre a Névoa 2 |

O progresso conta e salva. **Falta:** lista de missões na tela, quem entrega, recompensa e texto. Hoje o jogador só vê o objetivo ao encostar na névoa. A Vila fica do lado de cá da Névoa 1.

### 5.5 Tutorial, multiplayer e PvP ❌

Nada implementado. O jogo é para um jogador e o save fica no aparelho, sem conta nem servidor.

### 5.6 Som ✅

Todos os efeitos são gerados por código: armas, elementos, impactos, chefes, clima e interface. **Não há música.**

---

## 6. Estrutura Técnica e Pendências

### 6.1 Arquivos

| Caminho | Conteúdo |
|---|---|
| `index.html` | O jogo inteiro: tela, estilos e código (4.280 linhas, 747 KB) |
| `assets/*.glb` | 7 modelos 3D: 2 armaduras, Voltrix e 4 mascotes (5,4 MB) |
| `assets/*.webp` | Folhas 2D: Voltriz, Múgo, Presas e reservas |
| `lib/GLTFLoader.js` | Leitor de `.glb` |
| Three.js 0.170 | Vem da internet (CDN) |

### 6.2 Módulos já demarcados no código

O arquivo é único, mas cada seção já indica o arquivo que vai virar.

| Pasta futura | O que contém |
|---|---|
| `src/core` | Cena, entrada, relógio de 12 FPS |
| `src/data` | Armas, elementos, atributos, itens, runas, inimigos, mundo |
| `src/player`, `src/rig`, `src/weapons`, `src/armor` | Rosto, corpo, animador, armas 3D, armaduras |
| `src/combat` | Combate, avisos no chão, IA do mascote |
| `src/companions` | Zéfiro, Basalto, Maré, Pira e o núcleo comum `RigPet` |
| `src/enemies` | Voltrix, Múgo, Voltriz, Towerfield, Esqueleto |
| `src/world` | Terreno, zonas, dia/noite, descobertas, luta da Voltriz |
| `src/fx`, `src/audio`, `src/ui`, `src/progress` | Efeitos, som, telas, progressão |

### 6.3 Animação a 12 FPS ✅

- `STEPPED_ANIM_FPS = 12`, no objeto `Stepped`. São **dois relógios**:
  - **Liso** (cada quadro da tela): posição, câmera, física, dano, avisos e efeitos.
  - **Marcado** (12 por segundo): só a troca de pose de quem é vivo: ossos, clipes, rostos, inimigos.
- O painel Ambiente permite Lisa, 10, 12 ou 15.

### 6.4 Cel-shading e contorno ✅

- **Cor:** `heroMat` = `MeshToonMaterial` com luz em degraus, usado em herói, armas, armaduras, mascotes e Voltrix. O cenário usa um toon próprio.
- **Contorno:** Inverted Hull, uma casca preta por trás, com espessura única controlada por `HU.uInk`.
- **Exceções:** a Slime soma o efeito de gelatina; Múgo e Voltriz são desenhos 2D com o contorno já na arte.

### 6.5 Save

Fica no navegador, em cerca de 20 chaves com dois prefixos (`brumas-` e `athlas-`), mais um banco local para arquivos carregados por você. Limpar os dados do navegador apaga tudo.

### 6.6 O que é só teste ou provisório 🧪

- Painel de testes sempre na tela (dá para recolher): troca de arma, "Sem recarga", "Bonecos atacam", ligar mobs, medidor de DPS e FPS.
- Botões "Carregar Artes", "Testar outro .glb", "Resetar / Respawnar Mobs" e "Invocar Boss Voltriz".
- Modo Teste: níveis, pontos, imortal, liberar tudo, teleporte.
- Textos provisórios, como "Armadura em 3D do seu arquivo .glb".

### 6.7 Problemas e pontas soltas

**Vale arrumar antes de crescer**

1. **Trocar de arma só existe no painel de testes ou no teclado.** No tablet, sem o painel, não há como equipar outra arma. Falta uma aba de equipamento.
2. **Não existe "Novo jogo".** "Apagar save de teste" zera nível, itens e runas, mas mantém missões, névoas, mapa, checkpoint e Presas.
3. **Mobs não renascem sozinhos.** Os Múgos só voltam pelo botão de teste, ou junto com os Voltrix quando você retorna ao Ninho depois de vencer a Voltriz.
4. **XP infinito fácil:** o botão de respawn permite repetir Voltrix e Voltriz sem espera nenhuma.
5. **Progressão sem pressão:** morrer não custa nada, os inimigos não acompanham o nível e tudo, menos as Presas, já vem liberado.
6. **As três armaduras são iguais** nos números e já vêm todas de graça.
7. **Boa parte do mapa está sem inimigos:** 27 pontos de mobs reservados, todos vazios.
8. **Poção e Elixir só pelo Inventário:** não há botão rápido durante a luta.

**Arrumação técnica**

9. **Um arquivo só, com 747 KB:** qualquer mudança pequena mexe no jogo todo. É hora de separar os módulos.
10. **Save espalhado e sem versão:** juntar num só, com número de versão, evita perder progresso em mudanças futuras.
11. **Arquivos sem uso:** `bodyM`, `bodyF`, `face`, `hair` e `weapons` (.webp, 1,6 MB) não são mais lidos pelo jogo.
12. **Estilos misturados:** Voltriz e Múgo ainda são 2D ao lado de um elenco 3D.
13. **Dependência da internet:** sem acesso ao CDN do Three.js, o jogo não abre.

### 6.8 Ordem sugerida para estruturar

1. Separar o arquivo em módulos, sem mudar nada no jogo.
2. Unificar o save e criar "Novo jogo".
3. Criar a aba de equipamento e esconder as ferramentas de teste.
4. Criar a base de NPC: diálogo, missões com lista e recompensa.
5. Definir a economia: Athlas Coins, loja da Vila, preço das armaduras.
6. Preencher o mapa: renascimento dos mobs, Slime, Golem de Basalto e baús.
7. Montarias.
8. Multiplayer e PvP por último: pedem servidor e mudam a base do combate.

### 6.9 Decisões que só você pode tomar

- O que diferencia uma armadura da outra?
- As armas são achadas, compradas ou liberadas por nível?
- O mascote continua preso à Essência ou vira um pet escolhido à parte?
- Qual animal é a primeira montaria? A Sela já espera por ele.
- Hora, estação e clima vão mudar inimigos e drops?
- O PvP será online ou no mesmo aparelho?
