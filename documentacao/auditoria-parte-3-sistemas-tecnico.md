# ATHLAS: auditoria, parte 3 de 4: história, montarias, ambiente, Central, técnica e progressão

- **Versão auditada:** a mesma das partes 1 e 2 (`index.html` de 2.685.213 bytes, sha256 `0f6a5b8abcc2…`).
- **Código e saves:** nada foi alterado. Tudo rodou numa cópia isolada, com saves descartáveis.
- **Aparelhos físicos:** nenhum foi testado. Onde isso importa, está ❓.

## Como ler

✅ funcional | 🟡 parcial | 🔴 não implementado | 🧪 só para testes | ⚠️ com problemas | 🔗 sem integração completa | ❓ não verificado

**Prova:** **G** = testado com o jogo rodando na cópia isolada (navegador automatizado, sem placa de vídeo); **C** = só leitura de código; **G+C** = as duas.

**Sobre o robô da parte 6:** ele joga pelo direcional, ataque, esquiva e botão de ação. Tem reflexo perfeito e sabe onde ficam as coisas. Os tempos dele são um piso, não o tempo de uma pessoa.

## Principais achados

| # | Estado | Achado | Prova |
|---|---|---|---|
| 1 | ✅ | **A aventura nova vai do começo ao fim sem nenhum bloqueio.** As 14 missões, os 2 chefes, as 2 névoas e todas as regiões abertas foram concluídos numa jogada só, sem DEV | G |
| 2 | ⚠️ | **O conteúdo acaba cedo.** O robô terminou tudo em 41 min de jogo, no nível 8. A Suprema pede nível 20 e as armas vão até o LV 30, mas não há mais missão, chefe ou região depois disso | G |
| 3 | ⚠️ | **Falta orientação depois do Pacto Elemental.** A seta apaga e nada diz o que fazer. As missões da floresta começam sozinhas, mas só aparecem para quem abre o Diário. Acontece de novo quando a última missão é entregue | G |
| 4 | ⚠️ | **O quadro de missões trava na tela com uma missão já concluída.** Quando não sobra nenhuma missão acompanhada, ele continua mostrando a última, como "Fazer o Pacto Elemental 0/1", e sobe para cima do minimapa. Só sai ao aceitar outra missão ou recarregar a página. Causa: `Missoes.draw` só esconde o quadro se a chave interna mudar, e salvar o jogo já a deixou vazia | G+C |
| 5 | ⚠️ | **O Pacto pode vir antes de tudo.** A seta leva ao Elementalista logo depois da primeira arma. O jogador ganha a Essência no nível 1, sem ter lutado com nenhum monstro, coletado madeira nem conhecido a vila | G |
| 6 | 🔴 | **A história para no Pacto.** Guerreiro misterioso, dragão, portal e origem dos monstros não têm continuação. Não há missão depois do Templo | G+C |
| 7 | 🔴 | **Não existe montaria utilizável.** A Sela não tem uso. Montar só acontece dentro da cena da viagem ao Templo | G+C |
| 8 | 🟡 | **Clima e estação são quase só visuais.** Chuva, tempestade, neblina e neve não mudam velocidade, dano, defesa nem estamina. Só mexem na horta e em dois peixes, e nunca mudam sozinhos | G |
| 9 | 🔴 | **Não há eventos dinâmicos** no mundo. Muaniris é só o nome da noite: dois avisos na tela e a luz | G+C |
| 10 | ⚠️ | **Quatro controles da Central estão com defeito:** "Chance de peixe comum, incomum, raro e lendário" (aba Pesca) aparecem vazios e os botões + e − não funcionam. Digitar o número funciona | G+C |
| 11 | ⚠️ | **Cinco imagens antigas estão no projeto sem uso:** `bodyF`, `bodyM`, `face`, `hair` e `weapons.webp`, 1,55 MB (13% do total) | G+C |
| 12 | ⚠️ | **O carregamento baixa coisas de que quase ninguém precisa:** a armadura Vanguarda (1,2 MB), que não dá para obter em aventura nova, e duas folhas 2D reserva (0,39 MB) | G+C |
| 13 | ⚠️ | **Avisos se cobrem.** "Level up", "Local descoberto", "Nova receita" e "Missão concluída" aparecem um em cima do outro na Torre, na Ravina e no Pântano | G |
| 14 | ⚠️ | **No celular em pé, dois elementos se encostam:** o direcional cobre parte do botão da 1ª habilidade, e o medidor de treino fica atrás dos slots 1 e 2. Deitado e no tamanho de tablet, nada se sobrepõe | G |
| 15 | ⚠️ | **Maior risco técnico: um arquivo só, com 12.271 linhas de código** e 939 linhas com mais de 500 caracteres. A divisão em 267 arquivos está planejada nos comentários, mas não existe | G+C |
| 16 | 🔴 | **Nenhuma preparação para multiplayer** além de falas no plural | C |
| 17 | ✅ | **O Laboratório é isolado de verdade.** Com nível 50, itens, armas e vida alterados lá dentro, nenhum byte do save da Aventura mudou | G |

---

# 1. História, NPCs e missões

## 1.1 Etapas da história

| Etapa | Estado | O que acontece | Prova |
|---|---|---|---|
| Nova aventura | ✅ | começa sozinha quando não há save; "Novo jogo" guarda uma cópia do anterior | G |
| Introdução da vila | ✅ | cena de campos, moinho, praça e casa; com a fala da mãe, 25 s | G |
| Mãe do jogador | ✅ | NPC com rotina, 16 falas, 2 missões; cilindro provisório | G |
| Tarefas iniciais | ✅ | 1 água, 3 galhos e 2 frutas, com losangos dourados e dicas de controle | G |
| Ataque dos monstros | ✅ | 8 invasores e um maior; objetivo "Encontre sua mãe!" com seta; o herói só empurra e esquiva e não morre | G |
| Guerreiro misterioso | 🟡 | salva a vila com um golpe e parte. Nunca mais aparece | G+C |
| Dragão | 🟡 | só na cena; leva o guerreiro embora. Sem continuação | G+C |
| Portal | 🟡 | só na cena; não pode ser usado | G+C |
| Treinamento no quintal | ✅ | 4 armas para experimentar, 8 bonecos, medidor e treino de esquiva | G |
| Escolha da primeira arma | ✅ | Espada, Adagas, Arco ou Manoplas de madeira; as outras três viram receita | G |
| Liberação da floresta | ✅ | o portão abre na mesma hora | G |
| Elementalista Embriagado | ✅ | encontro, luta de até 60 s e fim garantido. No nível 1 o robô venceu em 29 s com 321 de 500 de vida | G |
| Bumblebear (Bombarus) | 🟡 | espera ao lado do pórtico depois da luta; só recebe carinho. O dono nunca volta para buscá-lo | G+C |
| Monge do Vento | ✅ | interrompe a luta, convida e conduz a cerimônia | G |
| Monge da Pedra | ✅ | cuida dos soldados de treino | G |
| Cabrito-Vespa (Vespar) | 🟡 | leva o herói ao Templo na cena; depois fica parado lá | G |
| Viagem ao Templo | ✅ | 14 s em cena; depois, sinos na vila e na estrada levam e trazem | G |
| Soldados de Pedra | ✅ | 3 tipos; cair não mata e refaz o treino | G |
| Treinamento elemental | ✅ | as 4 Essências podem ser testadas nas plataformas ou pelo menu | G |
| Pacto | ✅ | permanente, com confirmação dupla e opção de pensar mais; grava antes da festa | G |
| Continuação | 🔴 | não há missão, cena ou objetivo depois do Pacto | G+C |
| Jogar com irmãos nas falas | 🧪 | as falas têm versão no plural, ligada só pela Central | C |

**Fechar o jogo no meio:** recarreguei em cada uma das 11 etapas do prólogo, no meio da busca pela mãe e em cada marco do Pacto. Em todas, a cena que faltava recomeçou e a história seguiu (G).

**Pular prólogo:** deixa o jogador diante das armas de treino, com a vila atacada, como quem assistiu (G).

## 1.2 Cenas

São 21 cenas e a conversa comum. Toda cena de história pode ser pulada, menos a cerimônia.

| Bloco | Cenas |
|---|---|
| Prólogo | 01 A vila, 02 A mãe chama, lembrete, entrega, 03 O aviso, 04 Invasão, 05 Proteger a mãe, 06 O dragão, 07 O golpe, 08 O guerreiro, 09 O portal, 10 Novo começo |
| Pacto | O encontro, A intervenção, O convite, A viagem |
| Ordem Elemental | O treinamento, Monge da Pedra, A cerimônia, Reconhecimento, Depois do pacto |

## 1.3 Todos os NPCs

| Nome | Ofício | Função | Onde | Modelo | Estado |
|---|---|---|---|---|---|
| Mãe | Família | missões Um Novo Começo e Cuidando da Horta; lareira | Vila de Amora | cilindro provisório | ✅ G |
| Bram | Ferreiro | loja, 1 missão, serviços, aprimorar arma, fornalha | Vila de Amora | cilindro provisório | ✅ G |
| Otto | Carpinteiro | loja, 1 missão, serviços, bancada | Vila de Amora | cilindro provisório | ✅ G |
| Lina | Herbalista | loja, 1 missão, serviços | Vila de Amora | cilindro provisório | ✅ G |
| Tobias | Caçador | loja, 1 missão, serviços | Vila de Amora | cilindro provisório | ✅ G |
| Marta | Comerciante | loja, 1 missão, serviços | Vila de Amora | cilindro provisório | ✅ G |
| Nilo | Pescador | loja, 1 missão | Vila de Amora | cilindro provisório | ✅ G |
| Aldren | Chefe da vila | missão da reconstrução | Vila de Amora | cilindro provisório | ✅ G |
| Joana | Lavradora | só conversa | Vila de Amora | cilindro provisório | ✅ G |
| Caio | Moleiro | só conversa | Vila de Amora | cilindro provisório | ✅ G |
| Rute | Lavradora | só conversa | Vila de Amora | cilindro provisório | ✅ G |
| Davi | Pastor | só conversa | Vila de Amora | cilindro provisório | ✅ G |
| Iara | Feirante | só conversa | Vila de Amora | cilindro provisório | ✅ G |
| Sálvio | Carregador | só conversa | Vila de Amora | cilindro provisório | ✅ G |
| Cida | Lavadeira | só conversa | Vila de Amora | cilindro provisório | ✅ G |
| Beto | Aprendiz | só conversa | Vila de Amora | cilindro provisório | ✅ G |
| Mensageiro | História | avisa do ataque | prólogo | cilindro provisório | ✅ G |
| Guerreiro desconhecido | História | salva a vila | prólogo | cilindro provisório | 🟡 G |
| Elementalista Embriagado | Adversário | luta de história | estrada da mata | cilindro provisório | ✅ G |
| Monge do Vento | Mestre | convite, treino, pacto | mata e Templo | cilindro provisório | ✅ G |
| Monge da Pedra | Mestre | soldados de treino | Templo | cilindro provisório | ✅ G |
| Zéfiro do Monge | Companheiro | acompanha o Monge | mata e Templo | GLB | ✅ G |
| Vespar | Animal | viagem na cena | Templo | GLB | 🟡 G |
| Bombarus | Animal | carinho | pórtico da vila | GLB | 🟡 G |
| Sir Towerfield | Aliado | descanso e checkpoint depois de vencido; não conversa | Clareira da Torre | 3D procedural | 🟡 G |
| Woodanyks | — | a vila deles existe, mas não há nenhum | Vila dos Woodanyks | — | 🔴 G |

## 1.4 Rotinas

Cada habitante segue o relógio, anda por uma rede de caminhos e entra em casa para dormir. Conferido em 7 horários (G).

| Quem | Rotina |
|---|---|
| Mãe | 21h a 5,6h dorme; 5,6h a 7,6h cozinha; 7,6h a 10h colhe; 10h a 11,4h passeia; 11,4h a 13,4h cozinha; 13,4h a 17,4h colhe; 17,4h a 21h cozinha |
| Bram | 20,4h a 5,8h dorme; 5,8h a 7,4h passeia; 7,4h a 12h forja; 12h a 13,6h come; 13,6h a 18,2h forja; 18,2h a 20,4h conversa |
| Otto | 20h a 6,2h dorme; 6,2h a 8h passeia; 8h a 12h serra; 12h a 13,8h come; 13,8h a 18h serra; 18h a 20h conversa |
| Lina | 20,6h a 5,6h dorme; 5,6h a 8,6h colhe; 8,6h a 12,2h vende; 12,2h a 14h come; 14h a 16h colhe; 16h a 18,4h vende; 18,4h a 20,6h conversa |
| Tobias | 19,4h a 4,4h dorme; 4,4h a 9h vigia; 9h a 11,6h vigia; 11,6h a 13,4h come; 13,4h a 17,4h vigia; 17,4h a 19,4h conversa |
| Marta | 20,8h a 6h dorme; 6h a 8h carrega; 8h a 12,4h vende; 12,4h a 14h come; 14h a 18,6h vende; 18,6h a 20,8h conversa |
| Nilo | 20,8h a 5,4h dorme; 5,4h a 12h pesca; 12h a 13,8h come; 13,8h a 19h pesca; 19h a 20,8h conversa |
| Aldren | 20h a 6,6h dorme; 6,6h a 9h passeia; 9h a 12h vigia; 12h a 14,2h come; 14,2h a 17,6h vigia; 17,6h a 20h conversa |
| Joana | 20h a 6h dorme; 6h a 8h passeia; 8h a 12h colhe; 12h a 14h come; 14h a 18h colhe; 18h a 20h conversa |
| Caio | 20h a 6h dorme; 6h a 8h passeia; 8h a 12h carrega; 12h a 14h come; 14h a 18h carrega; 18h a 20h conversa |
| Rute | 20h a 6h dorme; 6h a 8h passeia; 8h a 12h colhe; 12h a 14h come; 14h a 18h colhe; 18h a 20h conversa |
| Davi | 20h a 6h dorme; 6h a 8h passeia; 8h a 12h vigia; 12h a 14h come; 14h a 18h vigia; 18h a 20h conversa |
| Iara | 20h a 6h dorme; 6h a 8h passeia; 8h a 12h vende; 12h a 14h come; 14h a 18h vende; 18h a 20h conversa |
| Sálvio | 20h a 6h dorme; 6h a 8h passeia; 8h a 12h carrega; 12h a 14h come; 14h a 18h carrega; 18h a 20h conversa |
| Cida | 20h a 6h dorme; 6h a 8h passeia; 8h a 12h colhe; 12h a 14h come; 14h a 18h colhe; 18h a 20h conversa |
| Beto | 20h a 6h dorme; 6h a 8h passeia; 8h a 12h serra; 12h a 14h come; 14h a 18h serra; 18h a 20h conversa |

- **Falas:** 145 no total. Mudam com a hora, o clima, a estação, a arma, o estado da vila e o que o jogador já fez (G+C).
- **Loja e missão pelo horário:** à noite, os donos de loja dormem dentro de casa e não atendem. Nenhum aviso diz isso antes de chegar lá; quem fala com eles fora do posto é informado do horário (G).

## 1.5 Todas as missões

| Missão | Tipo | Quem dá | Objetivos | Pré-requisitos | Recompensas | Possíveis bloqueios | Estado |
|---|---|---|---|---|---|---|---|
| Um Novo Começo | principal | Mãe | 5 Madeira | primeira arma escolhida | 25 AC; 5 Fruta, 2 Carne assada | nenhum | ✅ G |
| Cercas Quebradas | secundária | Otto | 8 Madeira; 2 Corda | primeira arma escolhida | 60 AC; receita Madeira tratada; 15 de afinidade | nenhum | ✅ G |
| Ferramentas de Verdade | secundária | Bram | 10 Pedra; 3 Sílex | primeira arma escolhida | 70 AC; receita Picareta de Sílex; 15 de afinidade | nenhum; gastar a pedra em outra coisa só atrasa | ✅ G |
| Remédio para os Feridos | secundária | Lina | 5 Erva medicinal | primeira arma escolhida | 40 AC; 3 Poção de Vida; 15 de afinidade | nenhum | ✅ G |
| Pegadas Estranhas | secundária | Tobias | Pegadas examinadas | primeira arma escolhida | 30 AC; 80 XP; 15 de afinidade | nenhum | ✅ G |
| Estoque Perdido | secundária | Marta | Caixas recuperadas | primeira arma escolhida | 50 AC; 3 Corda, 4 Tábua, 2 Resina; 15 de afinidade | nenhum | ✅ G |
| À Beira do Lago | secundária | Nilo | Vara de pesca encontrada | primeira arma escolhida | 20 AC; 1 Vara Improvisada; 15 de afinidade | nenhum; quem já tem vara recebe corda | ✅ G |
| Reconstruindo Nosso Lar | principal | Aldren | Construções prontas | A vila precisa ter sofrido o ataque | 250 AC; 150 XP; 15 de afinidade | nenhum; Moinho não é obrigatório | ✅ G |
| Cuidando da Horta | secundária | Mãe | Fabricar uma Enxada de Pedra; Preparar um canteiro; Plantar cenoura; Regar um canteiro; Fazer a primeira colheita | primeira arma escolhida | 40 AC; 2 Semente de Tomate, 2 Semente de Morango, 2 Fertilizante Simples | nenhum; exige esperar 1 dia de jogo | ✅ G |
| A Vila dos Woodanyks | principal | automática | Vila encontrada; examinar 3 barracas | Entre na Floresta de Büdun | 100 AC | nenhum; não aparece no quadro, só no Diário | ✅ G |
| Faíscas na Mata | secundária | automática | derrotar 3 Voltrix | Entre na Floresta de Büdun | 80 AC | nenhum; idem | ✅ G |
| Através da Névoa | secundária | automática | Névoa da Torre dissipada; Névoa da Ravina dissipada | Entre na Floresta de Büdun | 150 AC | nenhum; idem | ✅ G |
| O Guardião de Pedra | principal | automática | vencer Sir Towerfield | Dissipe a névoa da Torre | 100 AC | nenhum; idem | ✅ G |
| O Pacto Elemental | principal | automática | Ver quem grita na estrada; Aguentar o Elementalista Embriagado; Ouvir o Monge do Vento; Chegar ao Templo Elemental; Fazer o Pacto Elemental | Escolha antes sua primeira arma | Essência e mascote | nenhum; cair na luta não é derrota | ✅ G |

Todas foram concluídas na jogada da parte 6. As 3 encomendas por dia do quadro são missões repetíveis e estão na parte 2.

| Sistema de missões | Estado | Comportamento real | Prova |
|---|---|---|---|
| Diário | ✅ | principais, secundárias, disponíveis e concluídas | G |
| Quadro na tela | ⚠️ | até 3 missões acompanhadas. Sem nenhuma, congela na última concluída e cobre o minimapa | G+C |
| Seta e marcador | ✅ | segue a missão em foco, com distância; acompanha NPC andando | G |
| Marcas sobre os NPCs | ✅ | disponível, em andamento, pronta e principal | G |
| Missões automáticas no quadro | ⚠️ | não entram, por isso não há objetivo na tela depois do Pacto | G+C |
| Abandonar missão | 🔴 | não existe | C |
| Missão com escolha ou ramificação | 🔴 | não existe | C |

## 1.6 Afinidade, profissões e reconstrução

| Item | Estado | Comportamento real | Prova |
|---|---|---|---|
| Afinidade | ✅ | 7 moradores, 0 a 100; missão dá 15, presente 4 ou 10, obra 4 a 6 | G |
| Efeitos da afinidade | ✅ | desconto na loja e itens que só amigos vendem, como a Armadura de Ferro (Amigo do Bram) | G |
| Cenas ou missões de amizade | 🔴 | o lugar no código está pronto e vazio | C |
| Profissões dos NPCs | ✅ | 8 ofícios com posto, gesto e horário | G |
| Profissão do jogador | 🔴 | não existe | C |
| Reconstrução | ✅ | 6 obras, entrega parcial, muda o cenário e amplia lojas | G |
| Vila totalmente reconstruída | 🟡 | só tira as marcas do ataque; não há cena, prêmio ou construção nova por completar as 6 | C |

---

# 2. Montarias

| Item | Estado | Situação | Prova |
|---|---|---|---|
| Sela de Montaria | 🔗 | item-chave na Passagem Secreta; diz "Montarias (em breve)" | G |
| Montar e desmontar | 🔴 | não há botão nem comando. Só a cena da viagem senta o herói no Vespar | G+C |
| Invocação ou assobio | 🔴 | o assobio existe só como som da cena | C |
| Domesticação | 🔴 | não existe | C |
| Estábulo | 🔴 | não existe; o Curral da vila é cenário | G+C |
| Equipamentos de montaria | 🔴 | não existem | C |
| Velocidade montado | 🔴 | não existe para o jogador | C |
| Estamina de montaria | 🔴 | números prontos (160 de máximo, 10 por s no sprint), desligados e sem uso | C |
| Combate montado | 🔴 | não existe; o código já impede sacar arma na garupa | C |
| Montarias narrativas | 🟡 | Vespar (viagem), Bombarus (carinho), Dragão (prólogo) | G |

## 2.1 Modelos que já existem

| Animal | Modelo | Triângulos | Ossos | Animações prontas | O que falta para montar |
|---|---|---|---|---|---|
| Vespar | GLB definitivo, rosto 2D com 5 expressões | 16.750 | 79 | parado, andar, salto, viagem no ar | corrida no chão, controle do jogador, câmera, colisão |
| Bombarus | GLB definitivo, rosto 2D | 6.163 | 20 | parado, andar, salto, sono, farejar, ofegar | corrida, assento do jogador, controle |
| Dragão | cilindro provisório | — | — | voo e pouso de cena | modelo e tudo o mais |

## 2.2 O que dá para reaproveitar

| Estrutura | Para quê | Pronta? |
|---|---|---|
| Entidade com altura da sela e "quem está em cima de quem" | sentar o herói ou um NPC no animal | ✅ usada nas cenas |
| Posição do herói presa ao dorso, com balanço | acompanhar o passo do animal | ✅ usada na viagem |
| Assentos do Vespar para jogador e Monge | dois ocupantes | ✅ |
| Classe da reserva de estamina | a montaria ter a própria | ✅ a do herói usa a mesma |
| Bloqueio de arma, dash, slots e coleta na garupa | não quebrar o combate | ✅ |
| Animações andar e parado, a 12 quadros | locomoção lenta | ✅ |
| Terreno, colisões e névoas | mover corpos maiores | 🟡 calculados para um corpo do tamanho do herói |
| Save versionado e aba de criaturas na Central | guardar e testar montarias | ✅ padrão existente |

---

# 3. Ambiente e eventos

## 3.1 Ciclo do dia

O dia dura **8 minutos**. Medido em 2 dias seguidos, com valores iguais (G).

| Período | Horas do jogo | Duração real | O que muda |
|---|---|---|---|
| Manhã | 6h às 10h | 91 s | NPCs saem para trabalhar; Truta Azul morde |
| Dia | 10h às 16h | 136 s | lojas abertas; Lobos e Gambás em menor número, como de manhã |
| Entardecer | 16h às 19h30 | 95 s | grupos completos de Lobos e Gambás |
| Noite | 19h30 às 6h | 158 s | NPCs dormem; Bagre, Peixe-Lanterna e Rei do Lago; lanternas, vaga-lumes e halo do herói |

## 3.2 Visual ou mecânico

Medi velocidade de corrida, dano dado, dano recebido e recuperação de estamina em cada situação. **Os quatro foram idênticos em todas:** 6,08 m/s, 18, 50 e 18 por segundo (G).

| Elemento | Estado | Efeito visual | Efeito mecânico | Prova |
|---|---|---|---|---|
| Muaniris | 🟡 | avisos "A energia de Muaniris se aproxima…" e "Muaniris despertou"; luz da noite | nenhum próprio: não fortalece criaturas, Essências nem drops | G+C |
| Dia e noite | ✅ | luz, sombras, céu, lanternas, janelas | rotina dos NPCs, lojas, 5 peixes, quantidade de Lobos e Gambás | G |
| Primavera | ✅ | copas rosadas, pétalas | Morango e Erva +20% | G |
| Verão | ✅ | verde e luz forte | Tomate e Milho +20% | G |
| Outono | ✅ | copas laranja, folhas caindo | Trigo e Abóbora +20% | G |
| Inverno | ✅ | neve no chão, névoa fria | Tomate, Milho, Abóbora, Morango e Erva −20%. O lago não congela | G |
| Chuva | ✅ | gotas, respingos, chão molhado, menos vaga-lumes | rega a horta; peixes menos comuns mordem mais; Rei do Lago | G+C |
| Tempestade | ✅ | chuva forte, raios e trovão | rega a horta; Enguia e Rei do Lago. O raio é só luz e som: não fere | G+C |
| Neve | ✅ | flocos e acúmulo | nenhum | G |
| Neblina | ✅ | névoa densa | nenhum: criaturas enxergam igual | G |
| Vento | ✅ | folhas, capim, capas, fumaça e moinho | nenhum | C |
| Mudança automática de clima | 🔴 | — | nunca acontece | G |
| Mudança automática de estação | 🔴 | — | nunca acontece | G |
| Essência e clima | 🔴 | — | fogo não enfraquece na chuva, raio não fortalece na tempestade | G+C |
| Coleta e clima | 🔴 | — | nenhuma fonte muda com clima, hora ou estação | C |

**Painel de Ambiente:** hora, estação e clima podem ser trocados à vontade dentro da Aventura. Durante o prólogo, a hora fica presa à história (G+C).

## 3.3 Eventos dinâmicos

| Evento | Estado | Situação | Prova |
|---|---|---|---|
| Invasão à vila | 🟡 | só no prólogo; não se repete | G+C |
| Chefe do mundo com horário | 🔴 | não existe; a revanche da Voltriz volta em 15 min, a pedido do jogador | G+C |
| Mercador viajante, feira, festival | 🔴 | não existem | C |
| Evento de Muaniris | 🔴 | não existe | C |
| Encomendas e estoque diários | ✅ | renovam ao amanhecer | G |
| Lobos caçando presas | ✅ | acontece sozinho na mata | G |

---

# 4. Central de Desenvolvimento

São **27 abas e 1.898 controles** com a seleção padrão: 649 números, 602 botões, 319 leituras, 175 chaves, 140 escolhas, 8 cores e 5 painéis de texto ou imagem. Trocar a arma, a criatura ou o item escolhido troca parte dos números.

**Como foram testados (G):** cada um foi acionado no Laboratório pela mesma função da tela. Número, chave e escolha precisavam mudar o valor e voltar ao original; leitura precisava mostrar um valor válido; botão precisava mudar algo no jogo, sem erro. Isso prova que o controle age. Não prova que cada número tem o efeito ideal no combate.

**Resultado:** 1.894 funcionam e 4 têm defeito.

## 4.1 Resumo das abas

| Aba | Controles | Funcionam | Abre na Aventura | Estado |
|---|---|---|---|---|
| Personagem | 17 | 17 | não, só no Laboratório | ✅ G |
| Combate | 38 | 38 | não, só no Laboratório | ✅ G |
| Equipamentos de Criaturas | 110 | 110 | não, só no Laboratório | ✅ G |
| Maestria e Progressão | 72 | 72 | não, só no Laboratório | ✅ G |
| Aprimoramento do Ferreiro | 83 | 83 | não, só no Laboratório | ✅ G |
| Armas e Posturas | 165 | 165 | não, só no Laboratório | ✅ G |
| Ascensão Visual das Armas | 106 | 106 | não, só no Laboratório | ✅ G |
| Fauna e Respawn | 67 | 67 | não, só no Laboratório | ✅ G |
| Criaturas | 197 | 197 | não, só no Laboratório | ✅ G |
| Mundo | 68 | 68 | não, só no Laboratório | ✅ G |
| Vila Inicial | 26 | 26 | não, só no Laboratório | ✅ G |
| Narrativa | 63 | 63 | não, só no Laboratório | ✅ G |
| NPCs e Missões | 63 | 63 | não, só no Laboratório | ✅ G |
| Economia | 110 | 110 | não, só no Laboratório | ✅ G |
| Agricultura | 48 | 48 | não, só no Laboratório | ✅ G |
| Pesca | 62 | 58 | não, só no Laboratório | ⚠️ G |
| Culinária | 37 | 37 | não, só no Laboratório | ✅ G |
| Consumíveis e alquimia | 54 | 54 | não, só no Laboratório | ✅ G |
| Gerenciamento de Ícones | 1 | 1 | sim | ✅ G |
| Estamina e fadiga | 61 | 61 | não, só no Laboratório | ✅ G |
| Slots e consumíveis | 50 | 50 | não, só no Laboratório | ✅ G |
| Treinamento Inicial | 39 | 39 | não, só no Laboratório | ✅ G |
| Progressão | 126 | 126 | não, só no Laboratório | ✅ G |
| Recursos e craft | 54 | 54 | não, só no Laboratório | ✅ G |
| Ordem Elemental | 129 | 129 | não, só no Laboratório | ✅ G |
| Diagnóstico | 29 | 29 | sim | ✅ G |
| Salvar | 23 | 23 | sim | ✅ G |

## 4.2 Todos os controles, por aba e seção

Tipo entre parênteses: n número, c chave, e escolha, b botão, l leitura.

### Personagem

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Nível e pontos | Nível (n), Experiência (n), Pontos livres (n), +1 nível pelo XP (b), +10 pontos (b) | 5 | ✅ |
| Atributos | Ataque Físico (n), Vida (n), Velocidade de ATK (n), Velocidade de Movimento (n), Elementaria (n), Redefinir atributos (b) | 6 | ✅ |
| Vida | Vida agora (n), Vida inicial do herói (n), Imortal (c), Curar tudo (b), Receber 50 de dano (b) | 5 | ✅ |
| Aparência | Abrir customização (b) | 1 | ✅ |

### Combate

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Armas de madeira (teste rápido) | Espada de Madeira (b), Adagas de Madeira (b), Arco de Madeira (b), Manoplas de Madeira (b), Desarmado (c), Sem Essência (c) | 6 | ✅ |
| Equipar agora | Arma (e), Armadura (e), Essência (e), Runa 1 (e), Runa 2 (e), Runa 3 (e) | 6 | ✅ |
| Equipamentos de criaturas | Abrir a aba Equipamentos de Criaturas (b) | 1 | ✅ |
| Armas guardadas | Estado (l), Abrir Armas e Posturas (b) | 2 | ✅ |
| Testes de luta | Sem recarga (c), Forçar críticos (c), Bonecos de treino atacam (c), Girar Essência dos bonecos (b), Reiniciar arena (b) | 5 | ✅ |
| Alcance e acertos | Mostrar alcance e hitboxes (c), Alcance de (e) | 2 | ✅ |
| Medidor de dano | DPS (5 s) (l), Último golpe (l), Maior dano (l), Dano total (l), Zerar medidor (b) | 5 | ✅ |
| Editar habilidade | Habilidade (e), Recarga (s) (n), Preparo (s) (n), Dano (n), Área: Raio (m) (n), Área: Abertura (graus para cada lado) (n), Velocidade ao andar (vezes) (n), Restaurar esta (b), Restaurar todas (b) | 9 | ✅ |
| Outros valores desta habilidade (1) | Dano de postura (n) | 1 | ✅ |
| Regras gerais de dano | Restaurar regras (b) | 1 | ✅ |

### Equipamentos de Criaturas

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Peça | Criatura (e), Equipamento (e), Situação (l), Tier e conjunto (l), Materiais (l), Moedas (l), Ignorar AC (c), Ignorar ingredientes (c), Equipar (b), Adicionar materiais (b), Fabricar agora (b), Pedir ao Bram agora (b), Desbloquear receita (b), Tirar da mochila (b), Abrir a ficha (b), Ver no Bestiário (b) | 16 | ✅ |
| Equipar qualquer item | Arma (e), Armadura (e), Tirar armadura e arma (b) | 3 | ✅ |
| Defesa, vantagens e desvantagens | Defesa (%) (n), Vida máxima (%) (n), Velocidade ao andar (%) (n), Redução de recarga (%) (n), Ataque (%) (n), Velocidade de ataque (%) (n), Dano elemental (%) (n), Dano a mais de Pira (%) (n), Dano a mais de Maré (%) (n), Dano a mais de Zéfiro (%) (n), Dano a mais de Basalto (%) (n) | 11 | ✅ |
| Passiva em detalhe | Passiva (e), Passiva ligada (c), Gatilho (l), Agora (l), Intensidade (%) (n), Recarga interna (s) (n), Alcance da onda (m) (n), Empurrão (n), Forçar ativação (b), Remover efeitos ativos (b), Restaurar valores de fábrica (b) | 11 | ✅ |
| Receita, Bram e quedas | Gelatina de Slime (n), Núcleo de Slime (n), Tecido (n), Incluir ingrediente (e), Serviço do Bram (AC) (n), Material a menos no Bram (%) (n), O Bram pede (l), Slime Verde: Gelatina de Slime, chance (%) (n), Slime Verde: Núcleo de Slime, chance (%) (n) | 9 | ✅ |
| Original x oficial | Original (l), Oficial (l), Em teste agora (l), Como é a conta (l), Testar a original (b), Usar a oficial (b), Seus ajustes (l), Ajustes em texto, Restaurar esta peça (b), Restaurar todas as peças (b) | 10 | ✅ |
| Diagnóstico de combate | Medir combate (c), Último golpe recebido (l), Recebido no total (l), Segurado pela armadura (l), Absorvido por passivas (l), Absorvido por escudo (l), Dano causado (l), Dano a mais dos equipamentos (l), Postura a mais (l), Velocidade (l), Velocidade de ataque (l), Estamina (l), Recarga de 10 s (l), Tempo medido (l), Receber um golpe de 100 pela frente (b), Receber um golpe de 100 pelas costas (b), Zerar medidas (b) | 17 | ✅ |
| Todas as peças | Armadura Sentinela de Slime (b), Manoplas de Slime (b), Armadura do Lobo (b), Adagas Lupinas (b), Armadura do Morcego da Tempestade (b), Armadura do Besouro de Basalto (b), Manoplas de Basalto (b), Armadura da Mata (b), Arco Silvestre (b), Presas da Tempestade (b), Dar materiais de todas (b), Conferir cadastro (b), Passivas ativas (l), Último gatilho (l), Desligar as passivas (c), Zerar recargas internas (b) | 16 | ✅ |
| Descoberta de equipamentos | Peça (e), Situação (l), Derrotar Besouro de Basalto (l), Carapaça de Basalto (l), Lingote de ferro (l), Couro (l), Dar o que falta (1 de cada) (b), Dar todos os materiais (b), Esquecer só esta peça (b), Liberar as 9 receitas (b), Conferir origem dos ingredientes (b) | 11 | ✅ |
| Linhas futuras (bloqueadas) | Armadura do Pântano (Pântano) (l), Foice Venenosa (Pântano) (l), Armadura da Coruja do Vento (Coruja do Vento) (l), Besta da Coruja (Coruja do Vento) (l), Armadura Guardião da Cordilheira (Cordilheira) (l), Espada da Cordilheira (Cordilheira) (l) | 6 | ✅ |

### Maestria e Progressão

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Arma | Arma (e), Nível (l), XP (l), Origem do XP (l), Bônus agora (l), Habilidades (l), Equipar esta arma (b), Ver no inventário (b) | 8 | ✅ |
| Nível e experiência | Nível (n), XP neste nível (n), Origem do XP somado (e), XP para somar (n), Adicionar XP (b), Subir 1 nível (b), Nível máximo (b), Um passo antes do LV 10 (b), Redefinir esta arma (b), Redefinir todas (b) | 10 | ✅ |
| De onde veio o XP da última derrota | Parte de cada arma (l) | 1 | ✅ |
| Bloqueios | 1ª: Giro Cortante (e), 2ª: Salto Esmagador (e), Ignorar todos os requisitos (c), Botão de movimento (e), Suprema (e), Suprema agora (l), Personagem no LV 19 (b), Personagem no LV 20 (b), Testar manifestação da Suprema (b) | 9 | ✅ |
| Níveis de desbloqueio | 1ª habilidade no LV (n), 2ª habilidade no LV (n), Suprema no LV do personagem (n) | 3 | ✅ |
| Curva e XP | Nível máximo das armas (n), XP do LV 1 para o 2 (n), XP a mais por nível (n), XP de combate (vezes) (n), Total até o LV 10 (l), Total até o máximo (l) | 6 | ✅ |
| Especialidades: Espadas | Principal (e), Secundária (e), Principal (% por nível) (n), Secundária (% por nível) (n), Execução abaixo de (parte da vida) (n) | 5 | ✅ |
| Marcos | Básico aprimorado no LV (n), Dano a mais no básico (%) (n), 1ª habilidade aprimorada no LV (n), Dano a mais na 1ª (%) (n), 2ª habilidade aprimorada no LV (n), Recarga a menos na 2ª (%) (n) | 6 | ✅ |
| Peso de cada atributo | Dano físico (n), Quebra de postura (n), Velocidade de ataque (n), Dano de execução (n), Dano carregado (n), Velocidade de carregamento (n), Dano de estocadas (n), Penetração de defesa (n), Dano de projéteis (n), Dano perfurante (n), Cadência (n), Mobilidade durante ataques (n), Dano crítico físico (n), Velocidade de saque (n), Dano de combos consecutivos (n), Mobilidade (n) | 16 | ✅ |
| Esquiva básica universal | Recarga (s) (n), Distância (m) (n), Duração (s) (n), Invencível (s) (n) | 4 | ✅ |
| Saves antigos | Mantido do save antigo (l), Usar regras de aventura nova (b), Simular save antigo (b) | 3 | ✅ |
| Restaurar | Restaurar padrão (b) | 1 | ✅ |

### Aprimoramento do Ferreiro

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Ferreiro | Abrir ferreiro daqui (b), Ir até a ferraria (b), Arma (e), Situação (l), Saldo (l), Já pago neste nível (l) | 6 | ✅ |
| Testar aprimoramento | Até o nível (n), XP parcial (n), Custo deste teste (l), Falta (l), Simular sem gastar (b), Aprimorar de verdade (b), Dar tudo que falta (b), Dar só moedas (b), Dar só materiais (b), Provar: 10 compras = 1 compra (b), Arma de volta ao LV 1 (b) | 11 | ✅ |
| Chaves | Modo gratuito (c), Ignorar moedas (c), Ignorar materiais (c), Ignorar horário de Bram (c) | 4 | ✅ |
| Custo acumulado: Espada Larga | Próximo nível (l), LV 1 ao 10 (l), LV 1 ao 30 (l), Do ponto atual ao máximo (l), Média por nível (l) | 5 | ✅ |
| Diagnóstico de combate | Dano por golpe (l), Golpes por segundo (l), Dano por segundo (l), Postura por golpe (l), Postura por segundo (l), Medido agora (5 s) (l) | 6 | ✅ |
| Diagnóstico econômico | Espada Larga: origem do XP (l), Espada Larga: gasto (l), XP por minuto de luta (l), Até o LV 10 só lutando (l), Até o máximo só lutando (l), Todas as armas: XP (l), Todas as armas: gasto (l), Custo médio por nível pago (l), Comparar até o LV 10 (l), Zerar contadores (b) | 10 | ✅ |
| Preço de cada faixa (AC) | LV 2 a 5: primeiro nível (n), LV 2 a 5: último nível (n), LV 6 a 10: primeiro nível (n), LV 6 a 10: último nível (n), LV 11 a 15: primeiro nível (n), LV 11 a 15: último nível (n), LV 16 a 20: primeiro nível (n), LV 16 a 20: último nível (n), LV 21 a 25: primeiro nível (n), LV 21 a 25: último nível (n), LV 26 a 30: primeiro nível (n), LV 26 a 30: último nível (n) | 12 | ✅ |
| Modificadores | Moedas (vezes) (n), Materiais (vezes) (n), A mais por nível (%) (n), Modelo: Espada Larga (vezes) (n), Material: Metal (vezes) (n), Raridade: Comum (vezes) (n), Multiplicador final (l) | 7 | ✅ |
| Materiais: Espada Larga | Material 1 (e), Lingote de ferro, LV 2 a 5 (por nível) (n), Lingote de ferro, LV 6 a 10 (por nível) (n), Lingote de ferro, LV 11 a 15 (por nível) (n), Lingote de ferro, LV 16 a 20 (por nível) (n), Lingote de ferro, LV 21 a 25 (por nível) (n), Lingote de ferro, LV 26 a 30 (por nível) (n), Material 2 (e), Carvão, LV 2 a 5 (por nível) (n), Carvão, LV 6 a 10 (por nível) (n), Carvão, LV 11 a 15 (por nível) (n), Carvão, LV 16 a 20 (por nível) (n), Carvão, LV 21 a 25 (por nível) (n), Carvão, LV 26 a 30 (por nível) (n), Material 3 (e), Madeira tratada, LV 2 a 5 (por nível) (n), Madeira tratada, LV 6 a 10 (por nível) (n), Madeira tratada, LV 11 a 15 (por nível) (n), Madeira tratada, LV 16 a 20 (por nível) (n), Madeira tratada, LV 21 a 25 (por nível) (n), Madeira tratada, LV 26 a 30 (por nível) (n) | 21 | ✅ |
| Restaurar | Restaurar padrão (b) | 1 | ✅ |

### Armas e Posturas

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Câmera de inspeção | Câmera livre em volta do herói (c), Frente (b), Costas (b), Direita (b), Esquerda (b), Girar 360° (b), Distância da câmera (m) (n) | 7 | ✅ |
| Armas guardadas | Estado (l), Categoria e ponto (l), Sai de combate em (l), Sacar agora (b), Guardar agora (b), Forçar postura (e), Movimento (e), Repetir saque e guardar (c), Sacar e guardar sozinho (c), Guardar depois de (s) (n), Botão de sacar na tela (c) | 11 | ✅ |
| Braços com a arma guardada | Ombro direito e esquerdo (l), Cotovelo direito e esquerdo (l), Quem move os braços (l), Ritmo (e), Balanço do ombro (graus) (n), Centro do balanço (graus) (n), Dobra do cotovelo (graus) (n), Quanto o cotovelo mexe (graus) (n), Giro a mais dos ombros (graus) (n), Tempo para o balanço pegar (s) (n), Tempo para descansar ao parar (s) (n), Atraso do cotovelo (parte da passada) (n), Folga até a arma guardada (cm) (n), Ver neste ritmo (b), Parar (b), Restaurar balanço (b) | 16 | ✅ |
| Corrida com a arma na mão | Pose própria de cada arma (c), Arma (e), Ritmo (e), Pose agora (l), Tronco na corrida (radianos) (n), Ângulo da arma (graus a mais) (n), Balanço do ombro direito (n), Balanço do ombro esquerdo (n), Cotovelo direito fecha na frente (n), Cotovelo esquerdo fecha na frente (n), Giro dos ombros (n), Ver em movimento (b), Parar (b), Restaurar esta arma (b) | 14 | ✅ |
| Origem dos disparos | Pistola (b), Besta (b), Arco (b), Mostrar o ponto de disparo (c), Último tiro nasceu (l), Desce até a altura do combate em (m) (n), Restaurar disparos (b) | 7 | ✅ |
| Tempo e quadros | Velocidade do saque (vezes) (n), Velocidade do guardar (vezes) (n), Saque: Espadas (s) (n), Guardar: Espadas (s) (n), Gesto para ver (e), Pausar a animação (c), Quadro do gesto (l), Voltar um quadro (b), Avançar um quadro (b) | 9 | ✅ |
| Ver no cenário | Pontos de fixação (c), Esqueleto (c), Posição das mãos (c), Encaixe das armas (c), Trajetória das armas (c) | 5 | ✅ |
| Editor: o que editar | Categoria (e), Modelo (e), Armadura (e), Estado (e), Ponto de fixação (e) | 5 | ✅ |
| Editor: posição e giro | Posição X: frente (n), Posição Y: altura (n), Posição Z: direita (n), Giro X (graus) (n), Giro Y (graus) (n), Giro Z (graus) (n), Distância do corpo (m) (n), Abertura do braço (graus) (n), Escala (vezes) (n), Troca ao sacar (%) (n), Troca ao guardar (%) (n) | 11 | ✅ |
| Editor: aplicar e salvar | Ajustes (l), Situação (l), Aplicar para toda a categoria (b), Aplicar só em Espada com Lâmina Larga (b), Aplicar ajuste da armadura (b), Descartar mudança (b), Restaurar categoria (b), Remover ajustes individuais (b), Remover ajuste da armadura (b), Salvar (b), Restaurar padrão (b) | 11 | ✅ |
| JSON: exportar e importar | JSON de armas e posturas | 1 | ✅ |
| Aparência das armas | Abrir Ascensão Visual das Armas (b) | 1 | ✅ |
| Curva entre tiers | Metas entre tiers (l), Poder do T1 no LV 1 (vezes) (n), Ganho do T1 por nível (%) (n), Poder do T2 no LV 1 (vezes) (n), Ganho do T2 por nível (%) (n), Poder do T3 no LV 1 (vezes) (n), Ganho do T3 por nível (%) (n), Folga da meta ≈ (%) (n), Restaurar curva (b) | 9 | ✅ |
| Katana: conjunto de combate | Equipar a Katana (b), Agora (l), LV 1 (b), LV 9 (b), LV 10 (b), LV 30 (b), 1. Kesa-giri (b), 2. Gyaku-kesa (b), 3. Suihei (b), 4. Kabuto-wari (b), Saque Relâmpago (b), Movimento (o do nível atual) (b), Mãos na bainha e no cabo (c), Também sem perigo por perto (c), Sprint: tronco à frente (graus a mais) (n), Sprint: abertura da passada (vezes) (n), Sprint: altura do joelho (vezes) (n), Ver em movimento (e), Bainha em movimento (graus a mais) (n), Repetir (e), Chance de crítico, golpes 1 a 3 (n), Chance de crítico, golpe 4 (n), Força do crítico, golpe 4 (vezes) (n), Chance de crítico, Saque Relâmpago (n), Alcance do Saque Relâmpago (m) (n), Preparo do Saque Relâmpago (s) (n), Distância do Passo da Névoa (m) (n), Invencível no Passo da Névoa (s) (n), Atraso do corte da névoa (s) (n), Dano do corte da névoa (n), Restaurar a Katana (b) | 31 | ✅ |
| Foice de Combate: conjunto de combate | Equipar a Foice (b), Agora (l), LV 1 (b), LV 9 (b), LV 10 (b), LV 30 (b), 1. Varredura Ampla (b), 2. Gancho Ascendente (b), 3. Ceifa Circular (b), 4. Cravada em Gancho (b), Lâmina Crescente (b), Movimento (o do nível atual) (b), Repetir (e), Tratar todo alvo como pesado (c), Último gancho (l), Alcance da Varredura (m) (n), Raio da Ceifa Circular (m) (n), Puxão do golpe 4 (negativo puxa) (n), Alcance da Lâmina Crescente (m) (n), Velocidade da onda (m/s) (n), Largura da onda (raio, m) (n), Alcance do gancho (m) (n), Distância em que o alvo para (m) (n), Postura aberta depois do puxão (s) (n), Distância do deslize (m) (n), Invencível no deslize (s) (n), Restaurar a Foice (b) | 27 | ✅ |

### Ascensão Visual das Armas

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Câmera de inspeção | Mostrar (e), Frente (b), Costas (b), Direita (b), Esquerda (b), Isométrica (b), Girar 360° (b), Rotação livre (c), Distância da câmera (m) (n), Pausar animações (c) | 10 | ✅ |
| Seleção | Categoria (e), Arma (e), Tier de teste (e), Nível do desenho (n), Estágio (e), Essência visual (e), Armadura (e), Postura (e), Movimento (e), Agora (l) | 10 | ✅ |
| Evolução | Nível anterior (b), Próximo nível (b), Estágio anterior (b), Próximo estágio (b), LV 1 (b), LV 5 (b), LV 10 (b), LV 15 (b), LV 20 (b), LV 25 (b), LV 30 (b), Simular LV 1 a 30 (b), Retroceder (b), Níveis por segundo (n), Efeito de ascensão nos marcos (c), Comparar dois estágios (c), Abrir VISUALIZAR EVOLUÇÕES (b), LV 1 metálico na lança, besta e pistola (c) | 18 | ✅ |
| O que o editor muda | Valer para (e), Situação (l), Ver como era antes (c) | 3 | ✅ |
| Materiais | Cor principal (cor), Cor secundária (cor), Detalhes (cor), Metal (cor), Madeira (cor), Empunhadura (cor), Cristal (cor), Emissão (vezes) (n), Brilho do metal (vezes) (n), Sombras (vezes) (n), Espessura do contorno (vezes) (n), Materiais originais (b) | 12 | ✅ |
| Componentes | Ornamentos (c), Reforços (c), Cristais (c), Núcleos (c), Mover (e), Posição: frente (m) (n), Posição: altura (m) (n), Posição: lado (m) (n), Rotação (graus) (n), Escala (vezes) (n), Pontos de fixação (c), Componentes originais (b) | 12 | ✅ |
| Efeitos | Aura (c), Partículas (c), Rastros (c), Impactos (c), Efeito de saque (c), Cor da energia (cor), Intensidade (vezes) (n), Tamanho da aura (vezes) (n), Pulsação (vezes) (n), Quantidade de partículas (vezes) (n), Duração das partículas (vezes) (n), Efeitos originais (b) | 12 | ✅ |
| Testar efeitos | Ver ascensão (b), Ver vários marcos (b), Efeito de saque (b), Impacto (b), Rastro (um golpe) (b), Partículas (b), Pira (b), Maré (b), Zéfiro (b), Basalto (b), Estado (e), Energia agora (l) | 12 | ✅ |
| Salvar e restaurar | Salvar experimental (b), Descartar mudanças (b), Aplicar à categoria (b), Só nesta arma (b), Copiar ajustes (b), Colar ajustes (b), Restaurar esta arma (b), Restaurar tudo (b), JSON da ascensão visual | 9 | ✅ |
| Qualidade e diagnóstico | Qualidade dos efeitos (e), Quadros por segundo (l), Quadro inteiro (l), Materiais e partículas ativas (l), Peso da arma (l), Peças guardadas (l), Medição (l), Medir com e sem efeitos (b) | 8 | ✅ |

### Fauna e Respawn

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Agora | Criaturas soltas no mapa (c), Em campo (l), Por região (l), Esperando para voltar (l), Mostrar o que cada uma está fazendo (c), Velocidade do respawn (e), Trazer todas de volta (b) | 7 | ✅ |
| Ponto: ar-1 | Ponto de respawn (e), Estado (l), Vivas (l), Próxima volta (l), Tempo de respawn (l), Condições (l), Lugar (l), Ir até este ponto (b), Esvaziar este ponto (b), Completar este ponto (b) | 10 | ✅ |
| Ecossistema | Mais próxima (l), Checagens feitas (l), Assustar a mais próxima (b), Lobos caçando um Coelho (b), Provocar o Javali mais próximo (b) | 5 | ✅ |
| Colmeias (3) | Colmeia 1 (l), Colmeia 2 (l), Colmeia 3 (l), Ir à colmeia 1 (b), Ir à colmeia 2 (b), Ir à colmeia 3 (b), Encher de mel (b), Perturbar a mais próxima (b), Colher sem se aproximar (b) | 9 | ✅ |
| Trava do Voltrix | Situação (l), Trava ligada (c), Voltrix vivos (l) | 3 | ✅ |
| Revanche da Voltriz | Revanche ligada (c), Situação (l), Prêmio (l), Ir ao Ninho e desafiar (b), Liberar agora (b), Começar a espera (b), Encerrar a luta (b), Espera entre revanches (s) (n) | 8 | ✅ |
| Minério antes das névoas | Veios de ferro inteiros (l), Ir ao próximo veio de ferro (b), Repor os veios (b) | 3 | ✅ |
| Limites e tempos | Criaturas em campo, no máximo (n), Arredores da Vila: máximo (n), Mata Fechada: máximo (n), Ravina do Basalto: máximo (n), Pântano Sombrio: máximo (n), Pausar além de (m) (n), Distância mínima do jogador ao voltar (m) (n), Voltrix volta em (s) (n), Múgo volta em (s) (n), Mel volta em (s) (n), Slime Verde volta em (s) (n), Lobo da Floresta volta em (s) (n), Primata-Moita volta em (s) (n), Besouro de Basalto volta em (s) (n), Gambá Mímico volta em (s) (n), Slime Venenoso volta em (s) (n), Coelho volta em (s) (n), Veado volta em (s) (n), Ave Silvestre volta em (s) (n), Javali volta em (s) (n), Abelha volta em (s) (n), Restaurar limites e tempos (b) | 22 | ✅ |

### Criaturas

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Criaturas da 9ª etapa | Slime Verde (b), Lobo da Floresta (b), Primata-Moita (b), Besouro de Basalto (b), Gambá Mímico (b), Slime Venenoso (b), Coelho (b), Veado (b), Ave Silvestre (b), Javali (b), Abelha (b), Alcateia (3 lobos) (b), Remover invocados (b) | 13 | ✅ |
| Testar ataques: Slime Verde | Criatura (e), Mais próxima (l), Salto (b), Pancada corporal (b), Poça de gelatina (b), Derrotar a mais próxima (b) | 6 | ✅ |
| Drops: Slime Verde | Gelatina de Slime, 1 a 3 (%) (n), Núcleo de Slime, 1 (%) (n), Simular 500 derrotas (b), Resultado (l) | 4 | ✅ |
| Números: Slime Verde | Vida (n), Dano (n), Defesa (0 a 1) (n), Postura (n), Velocidade (m/s) (n), Giro (rad/s) (n), XP (n), Percebe a (m) (n), Persegue até (m) (n), Desiste longe de casa (m) (n), Renasce em (s) (n), Salto: serve a partir de (m) (n), Salto: serve até (m) (n), Salto: aviso (s) (n), Salto: tempo no ar (s) (n), Salto: altura (m) (n), Salto: descanso (s) (n), Salto: recarga (s) (n), Salto: raio (m) (n), Salto: Dano (n), Salto: chance no sorteio (n), Pancada corporal: serve a partir de (m) (n), Pancada corporal: serve até (m) (n), Pancada corporal: aviso (s) (n), Pancada corporal: descanso (s) (n), Pancada corporal: recarga (s) (n), Pancada corporal: Dano (n), Pancada corporal: chance no sorteio (n), Pancada corporal: raio (m) (n), Poça de gelatina: serve a partir de (m) (n), Poça de gelatina: serve até (m) (n), Poça de gelatina: aviso (s) (n), Poça de gelatina: descanso (s) (n), Poça de gelatina: recarga (s) (n), Poça de gelatina: chance no sorteio (n), Poça de gelatina: raio (m) (n), Poça de gelatina: duração (s) (n), Restaurar esta (b) | 38 | ✅ |
| Natureza: Slime Verde | Elemento (e), Comportamento (e), Agressividade desta espécie (e), Uso futuro (l) | 4 | ✅ |
| Montar um grupo | Criatura (e), Quantidade (n), Pôr no grupo (b), Esvaziar grupo (b), Grupo (l), Região (e), Invocar o grupo (b) | 7 | ✅ |
| IA e combate | IA de todas as criaturas (c), Mais próxima (l), Ligar ou desligar a IA da mais próxima (b), Religar as desligadas (b), Envenenar a mais próxima (b), Tirar o veneno das criaturas (b), Ver percepção e perseguição (c), Ver territórios (c), Ver hitboxes (c) | 9 | ✅ |
| Forçar golpe: Voltrix | Criatura (e), Investida em zigue-zague (b), Faísca sônica (b), Raios do alto (b) | 4 | ✅ |
| Envenenamento | No jogador (l), Envenenar jogador (b), Envenenar criaturas em campo (b), Curar veneno (b), Poça venenosa à frente (b), Poça de gelatina à frente (b), Duração (s) (n), Intervalo do dano (s) (n), Dano por acúmulo no jogador (n), Dano por acúmulo nas criaturas (n), Limite de acúmulos (n), Proteção depois do Antídoto (s) (n), Veneno pode derrubar o jogador (c), Restaurar veneno (b) | 14 | ✅ |
| Respawn e ecossistema | Região (e), Vivas (l), Próximas voltas (l), Forçar respawn da região (b), Forçar respawn geral (b), Multiplicador do tempo (n), Congelar ecossistema (c), Limpar criaturas temporárias (b), Ver pontos e tempos (b) | 9 | ✅ |
| Bestiário | Progresso (l), Ficha (e), Situação (l), Só encontrar (b), Liberar esta ficha (b), Esquecer esta ficha (b), Liberar Bestiário completo (b), Redefinir Bestiário (b), Abrir Bestiário (b) | 9 | ✅ |
| Banco de criaturas (26) | Ficha (e), Categoria (l), Descrição (l), Região (l), Elemento (l), Comportamento (l), Vida, dano, defesa (l), Postura, velocidade (l), XP (l), Percebe, persegue, desiste (l), Ataques (l), Resiste (l), Fraqueza (l), Uso futuro (l), Drops (l), Horário e clima (l), Renasce em (l), Corpo (l) | 18 | ✅ |
| Invocar | Criatura (e), Quantidade (n), Invocar aqui (b), Remover invocados (b), Invocados em campo (l) | 5 | ✅ |
| Comportamento | Inteligência artificial (c), Agressividade (e), Renascimento dos mobs (e), Recompensas (c), Voltriz vem sozinha (c), Eliminar todas (b), Reiniciar mobs do Ninho (b) | 7 | ✅ |
| Grupos do mapa | Voltrix (3) (c), Múgo (2) (c), Bonecos de treino (11) (c) | 3 | ✅ |
| Chefe: Voltriz | Situação (l), Começar luta (b), Reiniciar encontro (b), Forçar fase 1 (b), Forçar fase 2 (b) | 5 | ✅ |
| Chefe: Sir Towerfield | Situação (l), Começar luta (b), Reiniciar encontro (b), Forçar fase 1 (b), Forçar fase 2 (b) | 5 | ✅ |
| Chefe: Elementalista Embriagado | Situação (l), Começar luta (b), Reiniciar encontro (b) | 3 | ✅ |
| Vida e dano | Criatura (e), Vida (n), Investida: Dano (n), Faísca: sônica Dano (n), Raios: do alto Dano (n), Restaurar esta (b), Restaurar todas (b) | 7 | ✅ |
| Outros valores desta criatura (26) | Raio (m) (n), hover (n), Voo: Distância (m) (n), Voo: Velocidade (m/s) (n), Voo: pause 1 (n), Voo: pause 2 (n), Descanso: Duração (s) (n), Descanso: Altura (m) (n), Descanso: dmgMul (n), Investida: Aviso (s) (n), Investida: back (n), Investida: Comprimento (m) (n), Investida: Largura (m) (n), Investida: Velocidade (m/s) (n), Faísca: sônica Aviso (s) (n), Faísca: sônica Raio (m) (n), Faísca: sônica Abertura (graus para cada lado) (n), Faísca: sônica shots (n), Faísca: sônica Espalhamento (graus) (n), Faísca: sônica Velocidade (m/s) (n), Faísca: sônica Alcance (m) (n), Raios: do alto Aviso (s) (n), Raios: do alto Raio (m) (n), Raios: do alto near 1 (n), Raios: do alto near 2 (n), Raios: do alto rise (n) | 26 | ✅ |
| Voltar ao original | Restaurar valores padrão das criaturas (b) | 1 | ✅ |

### Mundo

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Teletransportar | Vila de Amora (b), Arena das Brumas (b), Mata Fechada (b), Clareira da Torre (b), Vila dos Woodanyks (b), Aldeia da Guilda Primitiva (b), Pântano Sombrio (b), Ravina do Basalto (b), Ninho da Tempestade (b), Templo Elemental (b) | 10 | ✅ |
| Vila de Amora | Saída da vila liberada (c), Este save começa na vila (c), Abrir o Baú de longe (b), Pôr 20 de cada recurso no Baú (b), Esvaziar o Baú (b), Telhado e frente da casa (c), Construções e objetos com id (l) | 7 | ✅ |
| Ir para um ponto da vila | Casa do Jogador (b), Dentro da casa (b), Quintal de Treino (b), Praça Central (b), Ferreiro (b), Serraria (b), Lago (b), Colina (b), Campos (b), Curral (b), Saída da vila (b), Moinho (b), Entrada da Floresta (b), Arena das Brumas (b) | 14 | ✅ |
| Barreiras de névoa | Névoa 1 aberta (c), Névoa 2 aberta (c) | 2 | ✅ |
| Hora, estação e clima | Hora do dia (e), Momento do ciclo (%) (n), Estação (e), Clima (e) | 4 | ✅ |
| Luz da noite | Agora (l), Manhã (b), Dia (b), Entardecer (b), Noite (b), Escuridão da noite (%) (n), Lanternas e halos (%) (n), Quantidade de vagalumes (%) (n), Brilho dos vagalumes (%) (n), Restaurar luz da noite (b), Vagalumes em volta (l) | 11 | ✅ |
| Tempo | Ciclo do dia andando (c), Velocidade do dia (e), Velocidade do jogo (e) | 3 | ✅ |
| Navegação | Alvo atual (l), Seta direcional (c), Estilo da seta (e), Marcador some ao chegar (c), Missão focada (e), Pessoa (e), Seguir esta pessoa (b), Marcar 30 m à frente (b), Ver o alvo no mapa (b), Limpar marcadores (b) | 10 | ✅ |
| Mapa e descobertas | Revelar mapa (c), Lugares descobertos (l), Descobrir todos (b), Reiniciar descobertas (b), Fechar todas as névoas e zerar missões (b) | 5 | ✅ |
| Checkpoint | Checkpoint da Torre (c), Renascer agora (b) | 2 | ✅ |

### Vila Inicial

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Teleportes rápidos | Casa do Jogador (b), Praça Central (b), Quintal de Treinamento (b), Ferreiro (b), Moinho (b), Lago (b), Colina (b), Entrada da Floresta (b), Arena das Brumas (b) | 9 | ✅ |
| Estado narrativo | Estado da vila (e), Restaurar construções (b) | 2 | ✅ |
| Ambiente da vila | Incêndios (e), Fumaça (c), Luz das casas (e), Lanternas (e), Velocidade do moinho (n), Hora do dia (e) | 6 | ✅ |
| Utilidades de teste | Acesso à floresta liberado (c), Ver colisões (c), Restaurar recursos da vila (b), Ponto inicial (e), Ir ao ponto inicial agora (b) | 5 | ✅ |
| Medições | FPS (l), Draw calls (l), Triângulos (l), Luz real acesa (máx. 1) (l) | 4 | ✅ |

### Narrativa

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Fluxo | Etapa da história (l), Cena (l), Iniciar prólogo (b), Reiniciar prólogo (b), Pular prólogo (b), Cena anterior (b), Pausar ou continuar (b), Próxima cena (b), Concluir tarefas (b), Liberar treinamento (b), Restaurar estado anterior (b), Limpar estado narrativo (b) | 12 | ✅ |
| Ir para uma cena | 01 A vila (b), 02 A mãe chama (b), 03 O aviso (b), 04 Invasão (b), 05 Proteger a mãe (b), 06 O dragão (b), 07 O golpe (b), 08 O guerreiro (b), 09 O portal (b), 10 Novo começo (b) | 10 | ✅ |
| Ir para uma parte jogável | Tarefas da mãe (b), Encontre sua mãe! (b), Escolher a primeira arma (b) | 3 | ✅ |
| O Pacto Elemental | Último marco (l), Luta (l), Ver o encontro (b), Começar a luta (b), Encerrar por tempo (b), Encerrar pela vida (b), Encerrar por golpe fatal (b), Ver a intervenção (b), Ver o convite e a viagem (b), Ir ao Templo Elemental (b), Reiniciar a missão (b), Duração máxima da luta (s) (n), Intervenção com vida abaixo de (fração) (n), Vulnerável depois do tropeço (s) (n) | 14 | ✅ |
| Velocidade e falas | Velocidade das cenas (vezes) (n), Velocidade dos diálogos (vezes) (n), Jogadores nas falas (e), Ouvir a conversa da Cena 08 (b) | 4 | ✅ |
| Câmera | Câmera livre (c), Distância (m) (n), Inclinação (graus) (n), Giro (graus) (n), Restaurar câmera normal (b), Mostrar pontos de câmera (c), Mostrar trajetórias (c) | 7 | ✅ |
| Invocar perto do herói | Mãe (b), Camponeses (b), Guerreiro (b), Dragão (b), Monstros invasores (b), Monstro maior (b) | 6 | ✅ |
| Invasores | Quantidade de monstros (n), Ligar ou desligar o ataque (b), Recolher invocados (b) | 3 | ✅ |
| Testar ações | Pouso do dragão (b), Golpe do guerreiro (b), Abrir ou fechar portal (b) | 3 | ✅ |
| Estado da vila | Vila de Amora (e) | 1 | ✅ |

### NPCs e Missões

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Todos os habitantes | Hora na vila (l), Habitantes (l), Habitantes na vila (c), Inteligência dos habitantes (c), Congelar rotinas (c), Mostrar nomes e profissões (c), Velocidade de todos (vezes) (n), Ver caminhos e destinos (c), Ver estados sobre os habitantes (c), Esquecer conversas (b) | 10 | ✅ |
| Um habitante | Habitante (e), Estado (l), Posição (l), Trazer Bram até mim (b), Ir até ele (b), Inteligência deste habitante (c), Mostrar o nome deste (c), Posição leste-oeste (n), Posição norte-sul (n), Velocidade de Bram (m/s) (n) | 10 | ✅ |
| Rotina de Bram | Agora (l), Começa a trabalhar às (n), Para de trabalhar às (n), Restaurar horário e velocidade (b), Comportamento (e), Lugar (e), Fazer isso agora (b), Voltar à rotina (b) | 8 | ✅ |
| Testar diálogos | Fala (e), Ouvir esta fala (b), Conversar normalmente (b) | 3 | ✅ |
| Afinidade e presentes | Bram (l), Afinidade (n), Presente de hoje (l), Reiniciar limite diário de todos (b), Pegar um presente de que gosta (b), Redefinir afinidade de todos (b) | 6 | ✅ |
| Missões | Missão (e), Situação (l), Disponibilizar (b), Aceitar (b), Madeira (l), Avançar: madeira (b), Concluir e receber (b), Reiniciar esta missão (b), Testar recompensa (b), Disponibilizar todas (b), Reiniciar todas as missões da vila (b) | 11 | ✅ |
| Reconstrução | Prontas (l), Construção (e), Situação (l), Custo: madeira (n), Pegar o material que falta (b), Ir até a construção (b), Reconstruir esta (b), Destruir esta (b), Entregar material de longe (c), Completar toda a reconstrução (b), Restaurar o pós-ataque (b) | 11 | ✅ |
| Tempo | Ir para a hora (n), Duração do dia (minutos) (n), Dias vividos (l), Passar para o dia seguinte (b) | 4 | ✅ |

### Economia

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Saldo e regras | Saldo (AC) (n), +10 AC (b), +100 AC (b), +1.000 AC (b), +10.000 AC (b), Zerar saldo (b), Desfazer última transação (b), Dinheiro ilimitado (c), Comprar gratuitamente (c), Ignorar horário comercial (c), Ignorar requisitos comerciais (c) | 11 | ✅ |
| Loja | Comerciante (e), Abrir comércio daqui (b), Reabastecer Marta (b), Reabastecer todas (b), Estoque infinito (c) | 5 | ✅ |
| Item: preço e estoque | Item (e), Preço de compra (n), Preço de venda (n), Com Marta, hoje (l), Estoque de Marta (n), Estoque máximo (n), Dias até repor (n), Restaurar este item (b) | 8 | ✅ |
| Multiplicadores | Preços de compra (%) (n), Preços de venda (%) (n), Bônus de especialidade (%) (n) | 3 | ✅ |
| Afinidade no comércio | Grande amigo: desconto (%) (n), Grande amigo: bônus na venda (%) (n), Confidente: desconto (%) (n), Confidente: bônus na venda (%) (n), Amigo próximo: desconto (%) (n), Amigo próximo: bônus na venda (%) (n), Amigo: desconto (%) (n), Amigo: bônus na venda (%) (n), Colega: desconto (%) (n), Colega: bônus na venda (%) (n) | 10 | ✅ |
| Encomendas | No quadro (l), Quantas por dia (n), Prazo (dias) (n), Trocar as não aceitas (b), Reiniciar todas (b), Abrir o quadro (b), Encomenda (e), Situação (l), Aceitar esta (b), Concluir esta (b) | 10 | ✅ |
| Modelo de encomenda | Modelo (e), Pode aparecer hoje (l), Quantidade (n), Recompensa (AC) (n), Recompensa (afinidade) (n) | 5 | ✅ |
| Recompensas em AC | Missão (e), Moedas da missão (n), Voltriz: primeira vitória (n), Voltriz: outras vitórias (n), Testar prêmio: Voltriz (b), Sir Towerfield: primeira vitória (n), Sir Towerfield: outras vitórias (n), Testar prêmio: Sir Towerfield (b), Esquecer prêmios únicos de chefes (b) | 9 | ✅ |
| Serviços pagos | Bram: Lingote de ferro (taxa) (n), Bram: Carvão (taxa) (n), Bram: Machado de Pedra (taxa) (n), Bram: Picareta de Pedra (taxa) (n), Bram: Picareta de Sílex (taxa) (n), Bram: Armadura Sentinela de Slime (taxa) (n), Bram: Manoplas de Slime (taxa) (n), Bram: Armadura do Lobo (taxa) (n), Bram: Adagas Lupinas (taxa) (n), Bram: Armadura do Morcego da Tempestade (taxa) (n), Bram: Armadura do Besouro de Basalto (taxa) (n), Bram: Manoplas de Basalto (taxa) (n), Bram: Armadura da Mata (taxa) (n), Bram: Arco Silvestre (taxa) (n), Otto: Tábua (taxa) (n), Otto: Corda (taxa) (n), Otto: Madeira tratada (taxa) (n), Otto: Cola (taxa) (n), Otto: Espada de Madeira (taxa) (n), Otto: Manoplas de Madeira (taxa) (n), Lina: Curativo (taxa) (n), Lina: Poção de Vida (taxa) (n), Lina: Frasco de barro (taxa) (n), Marta: Tecido (taxa) (n), Tobias: Couro (taxa) (n), Tobias: Faca de Pedra (taxa) (n), Tobias: Arco de Madeira (taxa) (n), Tobias: Adagas de Madeira (taxa) (n) | 28 | ✅ |
| Relatório do Laboratório | Saldo inicial (l), Saldo atual (l), Ganho por vendas (l), Ganho por missões (l), Ganho por encomendas (l), Ganho por chefes (l), Ganho por baús (l), Gasto em produtos (l), Gasto em serviços (l), Gasto aprimorando armas (l), Total ganho e gasto (l), Lucro líquido (l), AC por minuto de jogo (l), Tempo de jogo (l), Moedas DEV (fora da conta) (l), Mais vendidos (l), Mais comprados (l), Reiniciar relatório (b) | 18 | ✅ |
| Alertas de balanceamento | Lucro infinito (l) | 1 | ✅ |
| Últimas transações (0 de 50) | Histórico (l) | 1 | ✅ |
| Restaurar | Restaurar valores padrão da economia (b) | 1 | ✅ |

### Agricultura

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Sementes e ferramentas | Espécie (e), Quantidade (n), Dar sementes de Cenoura (b), Dar de todas as espécies (b), Liberar ferramentas (b), Dar 5 fertilizantes (b), Carga do regador (n) | 7 | ✅ |
| Um canteiro | Canteiro (e), Situação (l), Progresso (l), Água (l), Deve render (l), Plantação (e), Estágio (e), Crescimento instantâneo (b), Regar este (b), Fertilizar este (b), Colher este (b), Ir até a horta (b) | 12 | ✅ |
| Horta inteira | Canteiros (l), Preparar todos (b), Plantar Cenoura nos vazios (b), Regar todos (b), Fertilizar todos (b), Crescer tudo agora (b), Colher tudo (b), Passar 1 dia só na horta (b), Número de canteiros (n), Redefinir horta (b) | 10 | ✅ |
| Regras | Velocidade do crescimento (vezes) (n), Rendimento (vezes) (n), Irrigação infinita (c), Estações mudam o crescimento (c), Estação e clima (l), Ritmo de Cenoura agora (l), Bônus da estação certa (%) (n), Perda no inverno (%) (n), Bônus do fertilizante (%) (n), Capacidade do regador (n), Sementes por colheita usada (n), Sementes por Semente comum (n) | 12 | ✅ |
| Espécie: Cenoura | Dias até colher (n), Rende no mínimo (n), Rende no máximo (n), Colheitas por plantio (n), Dias para rebrotar (n), Estação favorável (e) | 6 | ✅ |
| Restaurar | Restaurar valores padrão (b) | 1 | ✅ |

### Pesca

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Testar agora | Testar minigame agora (b), Próxima captura (e), Forçar raridade (e), Tamanho em % (0 = sorteado) (n), Peso (vezes o normal) (n), Situação (l), Peixe na linha (l), Disputa (l) | 8 | ✅ |
| Varas e iscas | Liberar todas as varas (b), Quantidade (n), Dar todas as iscas (b), Vara em uso (l), Isca escolhida (l), Tirar varas da mochila (b) | 6 | ✅ |
| Regras | Tempo de espera em s (0 = normal) (n), Fisgada instantânea (c), Resistência do peixe (vezes) (n), Tensão máxima da linha (vezes) (n), Peixe nunca foge (c), Captura automática (c), Ignorar horário e clima (c) | 7 | ✅ |
| Pontos de pesca | Mostrar pontos no chão (c), Ponto (e), Ir até lá (b), Onde estou (l), Vivem nesse ponto (l), Mordem agora (l), Hora e clima (l) | 7 | ✅ |
| Coleção | Descobertas (l), Abrir a coleção (b), Redefinir coleção (b) | 3 | ✅ |
| Espécie | Espécie (e), Horário (e), Clima (e), Dificuldade (0 a 1) (n), Dar um Barrigudinho (b) | 5 | ✅ |
| Medidas: Barrigudinho | Comprimento mínimo (cm) (n), Comprimento máximo (cm) (n), Peso mínimo (kg) (n), Peso máximo (kg) (n), Resiste no mínimo (s) (n), Resiste no máximo (s) (n), Descansa no mínimo (s) (n), Descansa no máximo (s) (n) | 8 | ✅ |
| Números do minigame | Espera mínima (s) (n), Espera máxima (s) (n), Tempo para fisgar (s) (n), Tempo até a força máxima (s) (n), Velocidade ao puxar (m/s) (n), Velocidade da fuga (m/s) (n), Tensão sobe por segundo (n), Tensão desce por segundo (n), Tempo no máximo até arrebentar (s) (n), Distância extra até escapar (m) (n), Linha mínima na disputa (m) (n), Peso da isca certa (vezes) (n), Peixes menos comuns na chuva (vezes) (n), Chance de peixe comum (n) **⚠️**, Chance de peixe incomum (n) **⚠️**, Chance de peixe raro (n) **⚠️**, Chance de peixe lendário (n) **⚠️** | 17 | ⚠️ |
| Restaurar | Restaurar valores padrão (b) | 1 | ✅ |

### Culinária

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Refeição | Refeição ativa (l), Refeição (e), Aplicar (b), Remover (b), Tempo restante (s) (n) | 5 | ✅ |
| Bebida | Bebida ativa (l), Bebida (e), Aplicar (b), Remover (b), Tempo restante (s) (n) | 5 | ✅ |
| Tempo e força | Congelar a duração (c), Duração dos próximos (s) (n), Força dos efeitos (vezes) (n), Contagem (l) | 4 | ✅ |
| Atributos sem e com comida | Ataque Físico (l), Vida (l), Velocidade de ATK (l), Velocidade de Movimento (l), Elementaria (l) | 5 | ✅ |
| Receitas e ingredientes | Liberar receitas de culinária (b), Ingrediente (e), Quantidade (n), Dar ingrediente (b), Dar todos os ingredientes (b), Dar um de cada prato (b), Cozinhar de graça (c), Ignorar estações (c), Preparo instantâneo (c), Abrir a culinária (b) | 10 | ✅ |
| Estações | Moinho (l), Ao alcance agora (l), Ir até a cozinha (b), Ir até o moinho (b) | 4 | ✅ |
| Prato: Pão | Prato (e), Vida (%) (n) | 2 | ✅ |
| Restaurar | Lucro infinito (l), Restaurar valores padrão (b) | 2 | ✅ |

### Consumíveis e alquimia

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Testar | Item (e), Efeito (l), Situação (l), Na mochila (l), Quantidade (n), Dar os ingredientes (b), Dar pronto (b), Usar (b), Abrir a receita (b), Dar ingredientes das 7 (b), Dar um de cada (b), Liberar as 7 receitas (b), Envenenar o herói (b) | 13 | ✅ |
| Modificadores | Estamina (l), Fadiga (l), Veneno (l), Estamina máxima agora (l), Regeneração de estamina agora (l), Economia ao correr agora (l), Último teste (l) | 7 | ✅ |
| Valores: Poção de Estamina | Recuperação de estamina (%) (n), Erva medicinal (n), Fruta (n), Água (n), Frasco de barro (n), Quantidade produzida (n), Tempo de fabricação (s) (n), Venda (AC) (n), Compra (AC) (n) | 9 | ✅ |
| Poção de Vida | Cura (% da vida máxima) (n), Testar com 10% de vida (b) | 2 | ✅ |
| Itens rápidos e recargas | Slots (l), Em recarga (l), Sem recarga de itens (c), Zerar recargas (b), Preencher os slots (b), Esvaziar os slots (b), Quantos slots aparecem (n), Poção de Vida (s) (n), Poções de estamina (s) (n), Elixires (s) (n), Curativo (s) (n), Antídoto (s) (n), Alimentos e bebidas de efeito na hora (s) (n), Recarga só de Poção de Estamina (s) (n) | 14 | ✅ |
| Estações | Ao alcance agora (l), Ir até a Mesa de Alquimia (b), Ir até a cozinha (b), Ignorar estações (c), Fabricação instantânea (c) | 5 | ✅ |
| Auditoria do banco | Banco (l), Conferir tudo agora (b), Lucro infinito (l) | 3 | ✅ |
| Restaurar | Restaurar valores padrão (b) | 1 | ✅ |

### Gerenciamento de Ícones

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Ícones dos itens | Painel de ícones, com busca, filtros, prévia, importação de imagens e relatório | 1 | ✅ |

### Estamina e fadiga

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Agora | Estamina (l), Locomoção (l), Fadiga (l), Sprint (l), Estamina atual (n), Estamina máxima (n), Recuperar tudo (b), Zerar (b), 40% (b), 20% (b), Estamina infinita (c), Congelar (c), Consumo ligado (c), Recuperação ligada (c) | 14 | ✅ |
| Diagnóstico da estamina em tempo real | Estamina (l), Consumo (l), Recuperação (l), Até a exaustão (l), Até 100% (l), Fadiga (l), Locomoção (l), Velocidade real (l), Modificadores (l), Benefícios ativos (l), Consumíveis usados (l), Recargas ativas (l) | 12 | ✅ |
| Fadiga e aparência | Estado (e), Cansaço no corpo (c), Suor e poeira (c), Força da respiração (%) (n), Ver Ofegante (b), Ver Cansado (b), Ver Exausto (b), Ver Sprint em círculo (b), Parar teste (b) | 9 | ✅ |
| Sprint e recuperação | Gasto do sprint (por s) (n), Velocidade extra do sprint (%) (n), Tempo até pegar (s) (n), Tempo até soltar (s) (n), Recupera parado (por s) (n), Recupera caminhando (por s) (n), Recupera correndo (por s) (n), Espera para recuperar (s) (n), Sai da exaustão em (%) (n), Ofegante até (%) (n), Cansado até (%) (n), Zona de sprint do joystick (%) (n) | 12 | ✅ |
| Custo por tipo de ação | Esquiva Básica (n), Habilidades de movimento (n), Ataque básico (n), Habilidade da arma (n), Elemental (n), Suprema (n), Golpe de ferramenta (n) | 7 | ✅ |
| Custo de cada habilidade (-1 = o do tipo) | Arma (e), Movimento: Dash Duplo (n), Básico: Garras de raio (n), Habilidade: Mordida Cruzada (n), Elemental com esta arma (n), Suprema com esta arma (n) | 6 | ✅ |
| Restaurar | Restaurar valores padrão (b) | 1 | ✅ |

### Slots e consumíveis

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Slots | Quantidade de slots (n), Slot 1 (e), Slot 2 (e), Slot 3 (e), Slot 4 (e), Preencher (b), Limpar (b) | 7 | ✅ |
| Item | Consumível (e), Efeito (l), Dá para usar? (l), Na mochila (n), Pôr num slot (b), Usar (b), Simular esgotado (b), Reabastecer (b), Consumo infinito (c) | 9 | ✅ |
| Efeito: Poção de Vida | Cura (% da vida máxima) (n), Aplicar o efeito agora (b) | 2 | ✅ |
| Recargas | Sem recarga de itens (c), Em recarga (l), Zerar recargas (b), Grupo de Poção de Vida (e), Recarga só de Poção de Vida (s) (n), Grupo: Poção de Vida (s) (n), Grupo: Poções de estamina (s) (n), Grupo: Elixires (s) (n), Grupo: Curativo (s) (n), Grupo: Antídoto (s) (n), Grupo: Alimentos e bebidas de efeito na hora (s) (n) | 11 | ✅ |
| Benefícios ativos | Agora (l), Modificador direto (e), Pontos (n), Duração (s, 0 = até tirar) (n), Aplicar modificador (b), Tirar refeição (b), Tirar bebida (b), Tirar elixir e curativo (b), Tirar modificadores (b), Tirar tudo (b) | 10 | ✅ |
| Lugar na tela | Abrir o editor da HUD (b), Da esquerda para a direita (%) (n), De cima para baixo (%) (n), Tamanho (%) (n), Espaço (px) (n), Opacidade (%) (n), Em pé (c), Mostrar a quantidade (c), Mostrar a recarga (c), Restaurar layout (b) | 10 | ✅ |
| Restaurar | Restaurar valores padrão (b) | 1 | ✅ |

### Treinamento Inicial

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Fluxo | Situação (l), Reiniciar treinamento (b), Pular treinamento (b), Redefinir primeira arma (b), Teletransportar para o quintal (b), Saída da vila liberada (c) | 6 | ✅ |
| Escolher como primeira arma | Espada de Madeira (b), Adagas de Madeira (b), Arco de Madeira (b), Manoplas de Madeira (b) | 4 | ✅ |
| Equipar arma de madeira | Espada de Madeira (b), Adagas de Madeira (b), Arco de Madeira (b), Manoplas de Madeira (b) | 4 | ✅ |
| Equipamento e estado | Liberar todas as receitas (b), Desarmado (c), Essência ativa (c), Mascote visível (c), Equipamento avançado na mochila (c) | 5 | ✅ |
| Bonecos | Reiniciar bonecos (b), Zerar medidor (b), Treino defensivo (c), Todos os bonecos atacam (c), Alvo perto (m) (n), Alvo médio (m) (n), Alvo longe (m) (n) | 7 | ✅ |
| Visualização | Hitboxes e alcance (c), Medidor de DPS em qualquer lugar (c), DPS da série (l), Último combo (l) | 4 | ✅ |
| Balanceamento (vezes o original) | Arma (e), Dano (n), Velocidade dos combos (n), Alcance (n), Recargas (n), Dano de postura (n), Tempo para carregar o arco (n), Velocidade das flechas (n), Restaurar valores originais (b) | 9 | ✅ |

### Progressão

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Itens e materiais | Poção de Vida (n), Elixir Elemental (n), Escama de Voltrix (n), Núcleo de Tempestade (n), Sela de Montaria (c), Galho (n), Madeira (n), Fibra vegetal (n), Folha (n), Resina (n), Erva medicinal (n), Fruta (n), Semente (n), Cogumelo (n), Pedra (n), Sílex (n), Argila (n), Carvão (n), Minério de ferro (n), Cristal bruto (n), Água (n), Mel (n), Carne crua (n), Pele (n), Osso (n), Presa (n), Pena (n), Tendão (n), Machado de Pedra (c), Picareta de Pedra (c), Faca de Pedra (c), Corda (n), Tábua (n), Tecido (n), Couro (n), Cola (n), Madeira tratada (n), Lingote de ferro (n), Frasco de barro (n), Curativo (n), Carne assada (n), Farinha (n), Peixe Assado (n), Pão (n), Sopa de Legumes (n), Espetinho (n), Salada (n), Ensopado de Peixe (n), Torta de Abóbora (n), Suco de Morango (n), Banquete do Caçador (n), Poção de Estamina (n), Suco de Frutas (n), Batata Assada (n), Pão com Mel (n), Ensopado Energético (n), Tônico Revigorante (n), Antídoto (n), Cenoura (n), Semente de Cenoura (n), Trigo (n), Semente de Trigo (n), Batata (n), Semente de Batata (n), Tomate (n), Semente de Tomate (n), Milho (n), Semente de Milho (n), Abóbora (n), Semente de Abóbora (n), Morango (n), Semente de Morango (n), Semente de Erva Medicinal (n), Enxada de Pedra (c), Regador de Madeira (c), Foice Primitiva (c), Fertilizante Simples (n), Picareta de Sílex (c), Barrigudinho (n), Carpa Dourada (n), Truta Azul (n), Bagre Barbudo (n), Piranha do Brejo (n), Peixe-Lanterna (n), Enguia Voltaica (n), Rei do Lago (n), Massa de Farinha (n), Vara Improvisada (c), Vara de Madeira Tratada (c), Vara Reforçada (c), Membrana de Morcego (n), Presa Sônica (n), Fragmento Voltaico (n), Membrana da Tempestade (n), Gelatina de Slime (n), Núcleo de Slime (n), Pelagem de Lobo (n), Fibra resistente (n), Pelagem vegetal (n), Carapaça de Basalto (n), Chifre resistente (n), Fragmento mineral (n), Glândula venenosa (n), Pelagem do Pântano (n), Cauda Mímica (n), Gelatina Venenosa (n) | 106 | ✅ |
| Runas forjadas | Lâmina Afiada (c), Botas Leves (c), Núcleo Voltaico (c), Vigor (c), Pulso Rápido (c), Olho da Tempestade (c) | 6 | ✅ |
| Missão: Explorar a Vila | Barracas examinadas (l), Avançar 1 (b), Concluir (b), Iniciar do zero (b) | 4 | ✅ |
| Missão: Derrotar os Voltrix | Voltrix derrotados (l), Avançar 1 (b), Concluir (b), Iniciar do zero (b) | 4 | ✅ |
| Missão: Vencer Sir Towerfield | Sir Towerfield (l), Avançar 1 (b), Concluir (b), Iniciar do zero (b) | 4 | ✅ |
| Recompensas permanentes | Presas da Tempestade e bônus da Voltriz (c) | 1 | ✅ |
| Tudo de uma vez | Liberar tudo (b) | 1 | ✅ |

### Recursos e craft

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Itens | Item (e), Quantidade por toque (n), Na mochila (l), Adicionar (b), Remover (b), Adicionar 50 de cada recurso (b), Dar 1 Machado e 1 Picareta de Pedra (b), Dar 1 Faca de Pedra (b), Esvaziar mochila (b) | 9 | ✅ |
| Invocar e ver | Fonte (e), Invocar fonte aqui (b), Estação (e), Invocar estação aqui (b), Remover o que invoquei (b), Mostrar pontos de coleta (c), Fontes esgotadas (l) | 7 | ✅ |
| Ações rápidas | Regenerar recursos agora (b), Desativar regeneração (c), Coleta instantânea (c), Coletar sem ferramentas (c), Recursos infinitos (c), Fabricação gratuita (c), Fabricação instantânea (c), Ignorar estações (c) | 8 | ✅ |
| Todas as fontes (multiplicadores) | Quantidade por coleta (n), Chance dos extras (n), Número de golpes (n), Velocidade de coleta (n), Tempo de regeneração (n), Voltar tudo a 1 (b) | 6 | ✅ |
| Só esta fonte: Árvore | Madeira: mínimo (n), Madeira: máximo (n), Madeira: chance (n), Galho: mínimo (n), Galho: máximo (n), Galho: chance (n), Resina: mínimo (n), Resina: máximo (n), Resina: chance (n), Golpes (n), Regeneração (s) (n), Restaurar esta (b), Restaurar todas (b) | 13 | ✅ |
| Receitas | Conhecidas (l), Guardadas para depois (l), Desbloquear todas (b), Redefinir receitas (b) | 4 | ✅ |
| Editar receita | Receita (e), Fibra vegetal (n), Incluir ingrediente (e), Quantidade produzida (n), Tempo de fabricação (s) (n), Restaurar esta (b), Restaurar todas (b) | 7 | ✅ |

### Ordem Elemental

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Boss | Luta (l), Invocar Elementalista (b), Reiniciar confronto (b), Vida agora (%) (n), Vida máxima (n), Dano (vezes) (n), Erro de mira (graus): 0 acerta sempre (n), Tropeços (e), Duração do tropeço (s) (n), Duração máxima da luta (s) (n), Ataque (e), Forçar este ataque (b), Monge pode intervir (c), Forçar intervenção (b), Testar arremesso do Zéfiro (b) | 15 | ✅ |
| Narrativa | Invocar Monge do Vento (b), Invocar Monge da Pedra (b), Invocar Cabrito-Vespa (b), Invocar Bumblebear (b), Cena (e), Ver esta cena (b), Ver a viagem ao templo (b), Ir ao templo (b), Ir à vila (b), Etapa da missão (e), Ir para esta etapa (b) | 11 | ✅ |
| Cabrito-Vespa: corpo e asas | Modelo (l), Agora (l), Trazer o Vespar (b), Câmera no rosto (c), Animação (e), Asas: batidas por segundo (n), Asas: amplitude (rad) (n), Teste: bater só o grupo escolhido (c), Grupo de ossos (e), Identificado como asa (l) | 10 | ✅ |
| Cabrito-Vespa: rosto 2D | Posição X (m) (n), Posição Y (m) (n), Posição Z (m) (n), Escala (n), Rotação X (graus) (n), Curvatura do rosto (n), Mostrar a textura original (c), Mostrar o rosto 2D (c), Imprimir valores no console (b), Valores impressos (l), Restaurar calibração (b) | 11 | ✅ |
| Cabrito-Vespa: expressões | Neutro (b), Feliz (b), Alerta (b), Chamado (b), Piscar (b), Automática (b) | 6 | ✅ |
| Cabrito-Vespa: microanimações | Farejar (c), Boca (c), Redesenhos do rosto (l) | 3 | ✅ |
| Bombarus (Bumblebear): corpo e asinhas | Invocar Bombarus (b), Ir até ele na vila (b), Já foi encontrado (c), Modelo (l), Agora (l), Câmera no rosto (c), Remover (b), Animação (e), Asinhas: batidas por segundo (n), Asinhas: amplitude (rad) (n), Teste: bater só o grupo escolhido (c), Grupo de ossos (e), Identificado como asinha (l), Identificado como pata (l) | 14 | ✅ |
| Bombarus: rosto 2D | Posição X (m) (n), Posição Y (m) (n), Posição Z (m) (n), Escala (n), Rotação X (graus) (n), Curvatura do rosto (n), Mostrar a textura original (c), Mostrar o rosto 2D (c), Copiar valores no console (b), Valores impressos (l), Restaurar calibração (b) | 11 | ✅ |
| Bombarus: expressões | Neutro (b), Feliz (b), Sonolento (b), Comendo (b), Lambendo (b), Piscar (b), Automática (b) | 7 | ✅ |
| Bombarus: microanimações | Mel escorrendo (c), Farejar (c), Redesenhos do rosto (l) | 3 | ✅ |
| Treinamento | Treinar Pira (b), Treinar Maré (b), Treinar Zéfiro (b), Treinar Basalto (b), Encerrar treinamento (b), Reiniciar soldados (b) | 6 | ✅ |
| Manifestação e recargas | Mascote durante o treino (c), Recargas instantâneas (c) | 2 | ✅ |
| Soldados | Em campo (l), Tipo (e), Invocar mais um (b), Tirar um (b), Vida deste tipo (n), Postura deste tipo (n), Dano deste tipo (n), Velocidade deste tipo (n), Resistência elemental (e), Restaurar números dos soldados (b) | 10 | ✅ |
| Comparar Essências | Pira (l), Maré (l), Zéfiro (l), Basalto (l), Sem Essência (l), Maior DPS até agora (l), Quadro de treino na tela (c), Zerar comparação (b) | 8 | ✅ |
| Pacto | Pacto do Laboratório (l), Experimentadas (l), Essência do teste (e), Simular cerimônia (b), Firmar sem cerimônia (b), Remover pacto (b), Refazer pacto (b), Invocar este mascote (b), Testar manifestação (b), Travar como na Aventura (c), Ver a tela de saves antigos (b), Restaurar estado anterior (b) | 12 | ✅ |

### Diagnóstico

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Desempenho | FPS (l), Tempo por quadro (l), Chamadas de desenho (l), Triângulos (l), Geometrias e texturas (l), Shaders (l), Resolução (l) | 7 | ✅ |
| Entidades | Criaturas vivas (l), Projéteis (l), Efeitos e avisos (l), Colisores por perto (l) | 4 | ✅ |
| Diagnóstico da estamina em tempo real | Estamina (l), Consumo (l), Recuperação (l), Até a exaustão (l), Até 100% (l), Fadiga (l), Locomoção (l), Velocidade real (l), Modificadores (l), Benefícios ativos (l), Consumíveis usados (l), Recargas ativas (l) | 12 | ✅ |
| Visualização | Mostrar colisões (c), Sombras (c), Contornos (c), Animação (quadros por segundo) (e) | 4 | ✅ |
| Artes e modelos | Carregar artes e modelos .glb (b), Testar .glb de armadura (b) | 2 | ✅ |

### Salvar

| Seção | Controles | Quantos | Estado |
|---|---|---|---|
| Onde você está | Modo atual (l), Continuar aventura (b), Entrar no laboratório (b) | 3 | ✅ |
| Aventura | Novo jogo (b), Nenhuma cópia guardada (b) | 2 | ✅ |
| Laboratório | Criar laboratório vazio (b), Duplicar aventura para testes (b), Resetar laboratório inteiro (b) | 3 | ✅ |
| Reiniciar só uma parte | Personagem (b), Inventário (b), Mundo (b), Criaturas (b), Bestiário (b), Receitas (b), Missões (b), Maestria das armas (b), Armas e posturas (b), Horta (b), Pesca (b), Estamina, slots e recargas (b), Benefícios de comida (b), Economia (b) | 14 | ✅ |
| Exportar e importar | Exportar aventura, exportar laboratório, copiar texto, escolher arquivo, importar no laboratório, importar na aventura | 1 | ✅ |

## 4.3 Condições para alguns controles

| Controle | Condição |
|---|---|
| Tempo restante da comida (Culinária) | só com uma refeição ou bebida ativa |
| Ver o alvo no mapa (Mundo) | fica desligado sem alvo |
| Distância, inclinação e giro da câmera (Narrativa) | pede a câmera livre ligada |
| Câmera no rosto (Ordem Elemental) | pede o Vespar ou o Bombarus em cena |
| Incluir ingrediente | acrescenta o item e volta a ficar vazio; é o esperado |

## 4.4 O que a Central oferece, tema a tema

| Tema | Estado | Situação | Prova |
|---|---|---|---|
| Edição em tempo real | ✅ | muda os números do próprio jogo na hora e guarda no Laboratório | G |
| Restauração de padrões | ✅ | por número (↺), por seção e por aba | G |
| Atributos do personagem | ✅ | nível, XP, pontos, 5 atributos, vida, imortal | G |
| Invocação | ✅ | criaturas, chefes, grupos, NPCs do prólogo, soldados, fontes e estações; até 40 invocados | G |
| Progressão | ✅ | nível, maestria, receitas, itens, missões, história e pacto | G |
| Equipamentos | ✅ | armas, armaduras, runas, Essências e passivas de criatura | G |
| Teletransporte | ✅ | lugares da vila, todas as regiões, pontos de fauna, estações e colmeias | G |
| Ambiente | ✅ | hora, estação, clima, luz da noite, duração do dia | G |
| Editor de materiais | 🟡 | cores, metal e brilho das armas; não edita cenário, criaturas nem armaduras | G |
| Editor de animações | 🟡 | posições, giros, tempo do saque e quadro a quadro; não cria nem grava animações novas | G |
| Importação de modelos | 🟡 | só .glb de armadura, para testar na hora; não fica salvo e não vale para armas, criaturas ou NPCs | C |
| Ícones | ✅ | 136 itens; imagem de teste fica no aparelho, com exportação da lista de pendentes | G |
| Exportação de configurações | 🟡 | posturas e ascensão visual em JSON, equipamentos em texto e o save inteiro. Os outros ajustes só saem dentro do save do Laboratório | G |
| Diagnóstico de desempenho | 🟡 | FPS, tempo por quadro, chamadas de desenho, triângulos, geometrias, texturas, shaders, resolução e entidades. Falta memória, tempo de carregamento e histórico | G |
| Barra rápida | ✅ | até 10 favoritos | G |
| Busca de controles | 🔴 | não existe; com quase 1.900 controles, faz falta | G |

## 4.5 Sistemas sem controle próprio

| Sistema | O que falta |
|---|---|
| Som | nenhum controle de volume, música ou teste de efeitos |
| Montarias | só ganhar ou perder a Sela |
| Mascotes | mostrar, invocar e Essência; sem dano, recarga ou comportamento |
| Runas | ganhar e equipar; os números do efeito não são editáveis |
| Avisos na tela | sem fila, duração ou teste |
| Minimapa e névoa de guerra | revelar tudo e reiniciar; sem ajuste de alcance |
| Memória e carregamento | sem leitura |
| Eventos e clima automático | não existem no jogo nem na Central |

## 4.6 O Laboratório é isolado?

**Sim (G).** Dentro dele, mudei nível para 50, dei 500 madeiras, moedas, arma, Essência, vida base, imortalidade e estação, e gravei. O save da Aventura ficou idêntico, byte a byte. De volta à Aventura, tudo estava como antes, inclusive depois de recarregar.

| Ponto | Situação |
|---|---|
| Saves | separados; os do Laboratório têm o prefixo `lab:` |
| Preferências do aparelho | iguais nos dois, de propósito: som, HUD, teclas, luz da noite, quadros de animação |
| Artes e ícones de teste | valem para os dois, porque ficam no aparelho |
| Abas na Aventura | só Ícones, Diagnóstico e Salvar |
| Importar por cima da Aventura | pede confirmação e guarda uma cópia |
| Botão DEV | aparece sempre na Aventura, também para quem não é desenvolvedor |

---

# 5. Auditoria técnica

## 5.1 Tamanho e estrutura

| Medida | Valor | Prova |
|---|---|---|
| Tamanho total do jogo, sem documentação | 12,18 MB em 24 arquivos | G |
| `index.html` | 2,69 MB, 12.879 linhas | G |
| Código JavaScript | 12.271 linhas, 2,5 milhões de caracteres | G |
| Estilos (CSS) | 530 linhas, 133 mil caracteres | G |
| Linhas de comentário | 2.595 | G |
| Linhas com mais de 500 caracteres | 939; a maior tem 5.745 | G |
| Nomes globais no módulo | 1.031 | G |
| Classes | 32 | G |
| Funções declaradas, métodos e setas | 113, 2.797 e 5.685 | G |
| Pastas | `assets/`, `assets/icones/`, `lib/`, `documentacao/` | G |
| Divisão planejada | 267 arquivos em 27 pastas de `src/`, citados nos comentários. 🔴 Nenhum existe | C |
| Código repetido | 0,4% (13 trechos de 60 ou mais símbolos iguais) | G |
| Código sem uso | 2 nomes soltos (`flashObj`, `WHITE`); `voltrix` e a estamina de montaria só são citados na lista de depuração | G |
| Testes automáticos dentro do projeto | 🔴 não há | C |
| Controle de versões (git) | 🔴 não há no projeto | G |

## 5.2 Dependências

| Dependência | Origem | Se faltar | Estado |
|---|---|---|---|
| Three.js 0.170 | internet (jsdelivr, com unpkg de reserva) | o jogo não abre e explica o motivo na tela | ⚠️ G |
| GLTFLoader | `lib/`, junto do jogo | modelos viram as versões provisórias | ✅ C |
| Fontes Alegreya Sans e Grenze | Google Fonts | usa a fonte do aparelho | ✅ C |
| Arquivos de `assets/` | junto do jogo | testado sem nenhum: o jogo abre com as versões provisórias | ✅ G |

## 5.3 Arquivos

| Arquivo | Tamanho | Conteúdo | Uso |
|---|---|---|---|
| `vespar.glb` | 1.348 KB | 16.750 triângulos, 79 ossos | ao chegar perto |
| `slime.glb` | 1.237 KB | 7.940 triângulos, 50 ossos, 2 animações | sempre carrega; armadura de Slime |
| `voidcrystal.glb` | 1.217 KB | 18.333 triângulos, 46 ossos, 2 animações | ⚠️ sempre carrega; armadura sem obtenção em aventura nova |
| `gecko.glb` | 1.185 KB | 9.074 triângulos, 37 ossos | mascote Pira |
| `basalto.glb` | 556 KB | 7.079 triângulos, 40 ossos | mascote Basalto |
| `voltrix.glb` | 521 KB | 5.302 triângulos, 30 ossos | criatura |
| `bombarus.glb` | 355 KB | 6.163 triângulos, 20 ossos | ao chegar perto |
| `mare.glb` | 346 KB | 5.032 triângulos, 21 ossos | mascote Maré |
| `zefiro.glb` | 334 KB | 10.000 triângulos, sem ossos | mascote Zéfiro |
| `voltriz.webp`, `mugo.webp` | 128 e 102 KB | folhas 2D | em uso |
| `presas.webp` | 74 KB | folha 2D | em uso |
| `bestiario.webp` | 38 KB | retratos | em uso |
| `voltrix.webp`, `mascots.webp` | 212 e 177 KB | folhas 2D antigas | ⚠️ sempre baixadas, mas só aparecem se o 3D falhar |
| `hair`, `face`, `weapons`, `bodyF`, `bodyM` `.webp` | 469, 373, 280, 219 e 212 KB | folhas do personagem 2D antigo | 🔴 sem nenhum uso |
| `GLTFLoader.js`, `toTrianglesDrawMode.js` | 110 e 2 KB | carregador | em uso |
| `icones/manifesto.json` | 25 bytes | lista de ícones em arquivo | vazia |

O carregador aceita modelos comuns; nenhum GLB usa compressão de malha (Draco ou Meshopt). Os quatro maiores somam 5 MB.

## 5.4 Desempenho medido

Janela de 1138 × 711. **Não há FPS nesta tabela de propósito:** o ambiente de teste não tem placa de vídeo, então qualquer número seria enganoso. O tempo de simulação é o do processador do ambiente de teste, sem o desenho.

| Lugar | Chamadas de desenho, dia / noite | Triângulos | Alvos ativos | Simulação por quadro |
|---|---|---|---|---|
| Vila de Amora, praça | 167 / 170 | 118.905 | 16 | 0,27 ms |
| Vila de Amora, horta | 162 / 167 | 126.665 | 16 | 0,24 ms |
| Arena das Brumas | 226 / 230 | 143.262 | 16 | 0,23 ms |
| Mata Fechada | 87 / 88 | 198.119 | 16 | 0,25 ms |
| Mata Fechada, trilha | 90 / 92 | 219.891 | 19 | 0,25 ms |
| Ninho da Tempestade | 129 / 129 | 207.015 | 16 | 0,39 ms |
| Vila dos Woodanyks | 94 / 95 | 196.183 | 16 | 0,25 ms |
| Clareira da Torre | 100 / 101 | 179.728 | 16 | 0,26 ms |
| Ravina do Basalto | 84 / 85 | 177.229 | 17 | 0,21 ms |
| Pântano Sombrio | 90 / 91 | 219.525 | 23 | 0,25 ms |
| Aldeia da Guilda | 86 / 87 | 283.617 | 16 | 0,15 ms |
| Templo Elemental | 80 / 81 | 54.403 | 16 | 0,16 ms |

"Alvos ativos" inclui 11 bonecos de treino e as 5 criaturas do Ninho, que contam em qualquer lugar.

| Medida | Valor | Prova |
|---|---|---|
| 30 Lobos invocados juntos | 188 chamadas de desenho, 190 mil triângulos, 1 ms de simulação por quadro | G |
| Memória do JavaScript depois de passar por todas as regiões | 38 MB, mais 43 MB de dados de malha e textura | G |
| Dados de geometria | 12,6 MB | G |
| Texturas na memória de vídeo, estimadas pelo tamanho das imagens | cerca de 35 MB, sem contar mipmaps | G |
| Vazamento | 20 idas e voltas entre vila e mata: geometrias, texturas e objetos iguais; memória de 38,1 para 38,3 MB | G |
| Objetos na cena | 1.446, com cerca de 440 visíveis | G |
| Fontes de recurso no mapa | 6.544 | G |
| Carregamento até poder jogar | 5,1 s no ambiente de teste, com arquivos locais. Cerca de 3 s são montagem do mundo pelo processador | G |
| Baixado para abrir | 8,9 MB descomprimidos, sem contar o Three.js | G |
| FPS, calor e bateria no Xiaomi Pad 7 | ❓ | — |

## 5.5 Gráficos e animação

| Item | Situação | Estado |
|---|---|---|
| Shaders compilados | 64 programas em uso | ✅ G |
| Shaders próprios | 13 pontos com shader escrito à mão e 19 que modificam os do Three.js | ✅ C |
| Materiais na cena | 260: 149 básicos, 74 Lambert, 17 Toon, 19 próprios, 1 de pontos | ✅ G |
| Repetição de objetos | árvores, casas, NPCs e recursos usam instâncias e só o trecho perto da câmera vai para a tela | ✅ G+C |
| Ícones | 136 desenhos SVG dentro do código, 36 provisórios | ✅ G |
| Animação | poses calculadas por código a 12 quadros, física lisa; só 2 armaduras têm animações no arquivo | ✅ G+C |
| Qualidade adaptativa | abaixo de 42 FPS reduz a resolução; abaixo de 45, os efeitos | 🟡 C: a resolução só desce, não volta a subir |
| Opções gráficas para o jogador | não há baixa, média e alta para o jogo todo; só para o brilho das armas, na Central | 🔴 C |

## 5.6 Saves

| Item | Situação | Estado |
|---|---|---|
| Onde ficam | no navegador do aparelho; não há nuvem | 🟡 C |
| Tamanho | 14 KB com o jogo todo concluído | ✅ G |
| Organização | 31 chaves separadas por sistema | ✅ G |
| Versão no save | 19 das 31 chaves têm número de versão. As sem versão incluem a principal: nível, itens e atributos (`brumas-prog`) | 🟡 G |
| Save estragado | troquei cada uma das 31 chaves por 3 tipos de lixo: o jogo abriu nas 93 tentativas, voltando aquele sistema ao padrão | ✅ G |
| Aviso de save estragado | o jogador não é avisado de que perdeu algo | 🟡 C |
| Cópia de segurança | só ao começar novo jogo, importar ou desfazer | 🟡 G |
| Exportar e importar | por texto; recusa texto incompleto, de outro jogo ou de versão mais nova | ✅ G |
| Vários personagens | não há; é uma Aventura e um Laboratório | 🔴 C |
| Limpar os dados do navegador | apaga tudo, sem recuperação | ⚠️ C |

## 5.7 Compatibilidade com telas

Simulada no navegador, **não em aparelho físico** (G).

| Tela | Fora da tela | Sobreposição | Estado |
|---|---|---|---|
| Celular em pé, 390 × 844 | nada | direcional sobre a 1ª habilidade; medidor de treino atrás dos slots | ⚠️ |
| Celular deitado, 844 × 390 | nada | nenhuma | ✅ |
| Tablet deitado, 1200 × 800 | nada | nenhuma | ✅ |
| Tablet em pé, 800 × 1200 | nada | nenhuma | ✅ |
| PC, 1920 × 1080 | nada | nenhuma | ✅ |

Os botões do topo (armas, sacar, som, tela cheia) têm 38 px de altura, abaixo dos 44 px recomendados para toque. Controle de videogame não é aceito (🔴 C).

## 5.8 Multiplayer

| O que seria preciso | Situação hoje | Estado |
|---|---|---|
| Rede (servidor ou conexão direta) | nada | 🔴 |
| Mais de um jogador na simulação | o herói é um objeto único, citado em 1.875 lugares do código | 🔴 |
| Mundo igual para todos | o mapa é sempre o mesmo | ✅ |
| Sorteios iguais para todos | combate e drops usam sorteio livre em cerca de 400 pontos | 🔴 |
| Passo fixo de simulação | o passo varia com o quadro, até 34 ms | 🔴 |
| Comandos separados do jogo | teclas e toque viram comandos numa fila | 🟡 |
| Estado separado do desenho | misturados na maioria das criaturas e do herói | 🔴 |
| Falas no plural | prontas | ✅ |

Todos por leitura de código (C).

## 5.9 Riscos de crescimento

| # | Risco | Por quê | Quando pesa |
|---|---|---|---|
| 1 | Um arquivo só | qualquer mudança mexe no arquivo inteiro; as linhas muito longas dificultam achar e revisar erros | já pesa |
| 2 | Sem testes dentro do projeto | as conferências ficam fora dele; uma mudança pode quebrar algo antigo sem aviso | já pesa |
| 3 | Tudo carrega no começo | cada armadura ou criatura em GLB aumenta a espera de todo mundo. As 11 criaturas da floresta ainda são cilindros | ao trocar os cilindros por modelos |
| 4 | Peso dos GLB | cada modelo novo tem de 0,3 a 1,3 MB, sem compressão | idem |
| 5 | Save só no aparelho e em 31 chaves | não há gravação única de tudo; sistemas novos aumentam a chance de ficarem desencontrados | ao somar sistemas |
| 6 | Three.js vem da internet | sem conexão, o jogo não abre | sempre |
| 7 | 1.031 nomes globais | sistemas se chamam direto, sem fronteira; separar em arquivos fica mais caro com o tempo | já pesa |
| 8 | Central com quase 1.900 controles | sem busca, e parte deles só repete outra aba | já pesa |
| 9 | Multiplayer tarde | quanto mais sistemas usarem o herói único, maior a reforma | se o multiplayer for prioridade |

---

# 6. Teste de progressão completa

**Como foi:** aventura nova, sem save, sem Laboratório e sem nenhum controle DEV. O robô andou, coletou, conversou, lutou e entregou pelo caminho normal. Em lojas, fabricação, horta e obras, parte dos toques de menu foi substituída pela função que o botão chama. O robô seguiu a seta do jogo e depois as missões. Não gastou nenhum ponto de atributo e não morreu.

## 6.1 Linha do tempo

| Marco | Tempo de jogo | Nível | O que foi | Observação |
|---|---|---|---|---|
| Primeiro objetivo | 0 min 25 s | 1 | Ajudando em Casa: água, galhos e frutas | aparece logo depois da cena, com losangos |
| Primeira arma | 2 min 43 s | 1 | Espada de Madeira, na bancada do quintal | as cenas somam 2 min 11 s sem pular |
| Primeira região nova | 3 min 20 s | 1 | Mata Fechada | o portão abre com a arma |
| Primeiro adversário | 3 min 36 s | 1 | Elementalista Embriagado | 29 s de luta |
| Primeira Essência | 7 min 19 s | 1 | Pira, pelo Pacto | depois de testar as quatro |
| Primeira fabricação | 9 min 24 s | 1 | Corda, à mão | podia ter sido feita antes do Pacto |
| Primeira ferramenta | 9 min 25 s | 1 | Machado de Pedra | receita descoberta ao juntar os materiais |
| Primeira missão da vila entregue | cerca de 14 min | 1 | Um Novo Começo | 5 madeiras para a mãe |
| Primeira venda | 22 min 17 s | 1 | Sementes, Cola e Frutas para a Marta, 56 AC | poderia ser bem antes |
| Primeiro equipamento melhorado | 27 min 31 s | 2 | Espada de Madeira no LV 2, no Bram, por 40 AC | depois de reconstruir 3 obras (250 AC) |
| Primeira arma comprada | 28 min 19 s | 2 | Espada Larga, 412 AC | só depois de reconstruir a oficina |
| Primeiro monstro comum | 29 min 08 s | 3 | Slimes Verdes | só aos 29 min, porque a seta leva à vila e ao Templo |
| Primeira região desbloqueada | 30 min 03 s | 3 | Névoa 1, ao examinar as 3 barracas dos Woodanyks | não exige luta |
| Primeira evolução visual da arma | 32 min 23 s | 6 | Espada Larga, do LV 4 ao LV 6, com o XP da Voltriz | a forma muda no LV 5; a de madeira ficou no LV 2 |
| Primeiro chefe | 32 min 23 s | 6 | Voltriz | venceu por volta do nível 4, com a Espada Larga no LV 4; usou 1 poção e 1 carne |
| Segundo chefe | 34 min 39 s | 7 | Sir Towerfield, em 28 s de luta | menor vida: 401 de 500; abriu a Névoa 2 |
| Ravina, Pântano e Passagem Secreta | 35 a 38 min | 7 e 8 | cristal, ferro, baús selados e Sela | fim das regiões novas |
| Aldeia da Guilda | 39 min 16 s | 8 | região vazia | última região descoberta a pé |
| Primeira armadura | 40 min 31 s | 8 | Sentinela de Slime, fabricada | a de loja pede ser Amigo do Bram; depende de presentes ou encomendas |
| **Última missão do jogo** | **40 min 57 s** | **8** | Cuidando da Horta | não sobra objetivo; o quadro congela em "Fale com a Mãe" |

## 6.2 Depois do fim

Deixei o robô caçar por mais 10 min: ganhou 550 XP, cerca de **55 XP por minuto**, e foi do nível 8 ao 9 (G). Com esse ritmo, por conta:

| Objetivo | XP que falta | Tempo só caçando |
|---|---|---|
| Nível 20 (libera a Suprema), a partir do nível 8 | cerca de 8.700 | 2 h 38 min |
| Uma arma no LV 10 (2ª habilidade), do zero | 1.890 | 34 min |
| Uma arma no LV 30 (forma final), do zero | 17.690 | 5 h 20 min |

É um piso para uma pessoa. O Bram encurta o caminho da arma, mas o preço é alto (parte 2).

**Último conteúdo acessível:** fabricar as peças de criatura, revanche da Voltriz, encomendas diárias, coleção de peixes, Bestiário e as 3 obras que sobram. Não há objetivo de história.

## 6.3 Bloqueios encontrados

**Nenhum.** Também tentei travar o jogo de propósito (G):

| Tentativa | Resultado |
|---|---|
| Vender a única arma | recusado |
| Vender a vara de pesca ou a Sela | recusado |
| Vender o machado | aceito, mas dá para fazer outro à mão |
| Recarregar no meio de qualquer cena | a cena recomeça |
| Recusar o Pacto | volta ao treino, sem perder nada |

## 6.4 Falta de orientação

| Momento | O que acontece | Estado |
|---|---|---|
| Logo depois da primeira arma | a única indicação é a luta na estrada; nada apresenta a vila, a coleta ou a fabricação | ⚠️ G |
| Depois do Pacto | a seta some e o quadro congela em "Fazer o Pacto Elemental 0/1", já concluído; o jogador fica no Templo sem objetivo | ⚠️ G |
| Missões da floresta | começam em silêncio; só o Diário mostra | ⚠️ G |
| Ferramentas | o machado só é citado na fala da mãe | 🟡 G |
| Slots rápidos | começam vazios e nada ensina a preencher | 🟡 G |
| Pontos de atributo | o robô terminou o jogo com 7 pontos sem gastar; só o número no botão do inventário avisa | 🟡 G |
| Maestria, Ferreiro, estamina e comida | sem tutorial; textos dentro dos menus | 🟡 C |
| Aldeia da Guilda | o caminho escondido não tem pista em missão ou fala | 🟡 C |
| Depois da última missão | nenhuma mensagem de fim ou de próximo passo; o quadro congela na missão entregue | ⚠️ G |

## 6.5 Ritmo e dificuldade

- **Chefes ao alcance de um jogador fraco:** a Voltriz pode ser enfrentada assim que a floresta abre. O robô a venceu saindo do nível 3 (G).
- **Dificuldade para uma pessoa:** ❓ o robô desvia de quase tudo. O teste não diz se o jogo está fácil ou difícil.
- **Ordem dos sistemas:** Essência, treino e mascote vêm antes de coleta, fabricação e do primeiro monstro (G).

---

# 7. O que não foi possível verificar

- ❓ FPS, aquecimento, bateria e toque real no Xiaomi Pad 7, em celular ou em PC com placa de vídeo.
- ❓ Tempo de carregamento pela internet; só foi medido com arquivos locais.
- ❓ Importar um .glb de armadura e imagens de ícone pela tela: só leitura de código nesta etapa.
- ❓ Navegadores diferentes do Chromium, como Safari e Firefox.
- ❓ Se cada número da Central tem o efeito esperado no combate; foi testado se ele muda e volta.

# 8. Testes executados nesta etapa

- **Aventura completa:** 12 trechos encadeados, do primeiro segundo ao fim das missões, e 10 min de caça.
- **Central:** 1.898 controles acionados; exportação e importação de save, posturas e cores.
- **História:** retomada em 12 pontos do prólogo e 8 do Pacto.
- **Ambiente:** 5 climas, 4 estações e 4 períodos, com 4 medidas cada; 2 dias completos de ciclo.
- **Técnica:** 12 lugares de dia e de noite; memória em 20 idas e voltas; 93 saves estragados; sem internet; sem arquivos; 5 tamanhos de tela.
- **Pendências da parte 2:** as baterias antigas de prólogo, Laboratório, saves e missões que ficaram com ❓ não foram consertadas. O assunto delas foi refeito aqui com testes novos, e passou.
