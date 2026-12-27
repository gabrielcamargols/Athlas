# ATHLAS: relatório geral atualizado

Documentação central do projeto. Reúne as três partes da auditoria e serve de índice para elas.

> **Depois deste relatório:** a Atualização 01, de 26/12/2026, corrigiu P1-01, P1-06, P2-01, P2-03, P2-14, P2-17, P3-01, P3-02, P3-07 e P3-10, e em parte P1-07 e P2-04. Depois dela, ficaram abertos 36 de 46: 0 P0, 7 P1, 18 P2 e 11 P3. Detalhes em `ATHLAS-Atualizacao-01-Estabilidade.md`. A Atualização 02, do mesmo dia, resolveu P1-02 e P1-09 nos testes automáticos: ficam abertos 34 (0 P0, 5 P1, 18 P2 e 11 P3). Detalhes em `ATHLAS-Atualizacao-02-Orientacao.md`. O texto abaixo descreve a versão anterior.

> **Atualização 02.1, Parte 1 (26/12/2026):** a aventura nova começa com o portão da vila fechado. Reconstrução, moinho, XP até o LV 6 e animais da vila estão em `ATHLAS-Atualizacao-02-1-Parte-1.md`. Onde os dois textos discordarem sobre o começo do jogo, vale o novo.
>
> **Atualização 02.1 completa (26/12/2026):** Tobias, Adagas do Velho Caçador, despedida e primeira expedição estão em `ATHLAS-Atualizacao-02-1-Alem-dos-Portoes.md`.

- **Data:** 25/12/2026.
- **Versão auditada:** a que está no ar (`index.html` de 2.685.213 bytes, sha256 `0f6a5b8abcc2…`).
- **Código e saves:** nada foi alterado em nenhuma das quatro etapas.
- **Aparelhos físicos:** nenhum foi testado. Tudo que dependia disso está com ❓.

## Como ler

✅ funcional | 🟡 parcial | 🔴 não implementado | 🧪 só para testes | ⚠️ com problemas | 🔗 sem integração completa | ❓ não verificado

**Prova:** **G** = testado com o jogo rodando numa cópia isolada, em navegador automatizado e sem placa de vídeo; **C** = só leitura de código; **G+C** = as duas.

## Índice

1. [Resumo executivo](#1-resumo-executivo)
2. [Sistemas funcionais](#2-sistemas-funcionais)
3. [Sistemas incompletos](#3-sistemas-incompletos)
4. [Sistemas ausentes](#4-sistemas-ausentes)
5. [Sistemas provisórios](#5-sistemas-provisórios)
6. [Tabelas completas de armas](#6-tabelas-completas-de-armas)
7. [Tabelas completas de equipamentos](#7-tabelas-completas-de-equipamentos)
8. [Tabelas completas de criaturas](#8-tabelas-completas-de-criaturas)
9. [Tabelas completas de itens](#9-tabelas-completas-de-itens)
10. [Tabelas completas de receitas](#10-tabelas-completas-de-receitas)
11. [Missões e história](#11-missões-e-história)
12. [Regiões](#12-regiões)
13. [Recursos visuais](#13-recursos-visuais)
14. [Controles DEV](#14-controles-dev)
15. [Diagnóstico técnico](#15-diagnóstico-técnico)
16. [Resultados dos testes](#16-resultados-dos-testes)
17. [Problemas classificados por prioridade](#17-problemas-classificados-por-prioridade)
18. [Dependências entre sistemas](#18-dependências-entre-sistemas)
19. [Conteúdo efetivamente jogável hoje](#19-conteúdo-efetivamente-jogável-hoje)
20. [Ordem recomendada das próximas implementações](#20-ordem-recomendada-das-próximas-implementações)

## Documentos do projeto

| Arquivo | Para que serve | Situação |
|---|---|---|
| [auditoria-parte-1-combate.md](auditoria-parte-1-combate.md) | personagem, 17 armas, maestria, armaduras, Essências e mascotes | atual |
| [auditoria-parte-2-mundo-economia.md](auditoria-parte-2-mundo-economia.md) | 136 itens, 61 receitas, economia, horta, pesca, regiões e criaturas | atual |
| [auditoria-parte-3-sistemas-tecnico.md](auditoria-parte-3-sistemas-tecnico.md) | história, NPCs, montarias, ambiente, Central, técnica e jogada completa | atual |
| `ATHLAS-Icones-Pendentes.md` | lista dos 36 ícones provisórios, com nome de arquivo e padrão de arte | atual |
| `Arquitetura_e_Guia_Inicial_do_Projeto.md` | visão original do jogo | vale como visão. O estado descrito lá (6 armas iniciais, projeto em módulos com Vite) não é o de hoje |
| `ATHLAS-relatorio-do-jogo.md` | retrato de 24/12/2026 | ⚠️ superado por este: diz que não há NPCs, loja, moedas nem Slime |
| Três relatórios em `.docx` | entregas da Maestria e Ferreiro, da Ascensão Visual e dos Equipamentos de Criaturas | histórico; não foram conferidos nesta auditoria |

---

# 1. Resumo executivo

O ATHLAS é hoje um Action RPG 2.5D completo do primeiro minuto até o nível 8. Combate, coleta, fabricação, economia, vila, horta, pesca e missões funcionam juntos e sem travar. O que falta é continuação: a história para no Pacto Elemental, duas regiões estão vazias e os sistemas feitos para o nível 20 ou 30 não têm conteúdo que leve até lá.

| Pergunta | Resposta | Prova |
|---|---|---|
| Dá para jogar do começo ao fim sem DEV? | ✅ Sim. Um robô concluiu as 14 missões, os 2 chefes e as 2 névoas numa jogada só, sem bloqueio | G |
| Quanto dura? | cerca de 41 min para o robô, que tem reflexo perfeito e sabe onde fica tudo. Uma pessoa leva mais; quanto mais, ❓ | G |
| Há defeito que impeça de jogar ou apague o progresso? | Nenhum encontrado (P0 vazio) | G |
| Há defeito visível para qualquer jogador? | ⚠️ Sim. Para quem segue a seta, o quadro de missões congela sobre o minimapa logo depois do Pacto | G+C |
| O Laboratório pode estragar a Aventura? | ✅ Não. O save da Aventura ficou idêntico, byte a byte | G |
| Roda bem no Xiaomi Pad 7? | ❓ Precisa ser medido no aparelho | — |
| Está pronto para multiplayer? | 🔴 Não, e cada sistema novo encarece a mudança | C |

## O jogo em números

| Conteúdo | Quantidade | Observação |
|---|---|---|
| Armas | 17 | 15 podem ser obtidas na Aventura |
| Armaduras | 7 | 6 podem ser obtidas em aventura nova |
| Peças de criatura | 9 | 5 armaduras e 4 armas, todas com passiva |
| Runas | 6 | 3 espaços |
| Essências e mascotes | 4 e 4 | pacto permanente |
| Fichas de criatura e personagem de luta | 26 | 8 monstros comuns ou elite, 5 animais, 2 chefes e 11 de história, treino ou invocação |
| Itens | 136 | 100 ícones definitivos e 36 provisórios |
| Receitas | 61 | todas fabricadas no teste |
| Serviços pagos e encomendas | 28 e 61 | 5 profissionais |
| Missões | 14 | 4 delas começam sozinhas na floresta |
| Regiões | 10 | mais a Casa do jogador e a Passagem Secreta |
| Habitantes da vila | 16 | 8 com função e 8 só com conversa |
| Plantações e peixes | 8 e 8 | 2 peixes dependem de clima escolhido à mão |
| Controles DEV | 1.898 em 27 abas | 1.894 funcionam |
| Tamanho | 12,18 MB | 24 arquivos, sem documentação |

## Problemas por prioridade

| Prioridade | Quantos | O que significa |
|---|---|---|
| P0 Crítico | 0 | impede jogar, trava o progresso ou apaga o save |
| P1 Alta | 9 | qualquer jogador encontra, ou segura todo o desenvolvimento seguinte |
| P2 Média | 22 | atrapalha parte dos jogadores ou limita um sistema |
| P3 Baixa | 15 | acabamento, limpeza ou caso raro |

**Próximo passo recomendado:** guardar uma cópia do projeto, corrigir o quadro de missões e os outros consertos pequenos, e dar um objetivo ao jogador depois do Pacto. A ordem inteira está na [seção 20](#20-ordem-recomendada-das-próximas-implementações).

---

# 2. Sistemas funcionais

Sistemas que funcionam de ponta a ponta na Aventura. Os defeitos pontuais dentro deles estão na seção 17.

| Área | Sistema | O que faz de verdade | Estado | Onde ler |
|---|---|---|---|---|
| Personagem | Movimento em 8 direções e analógico | caminhada, corrida (6,2 m/s) e sprint (+40%) | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Estamina, sprint e fadiga | 100 de estamina, 8 por segundo no sprint, exaustão com volta em 30 | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Esquiva Básica | 2,8 m, recarga de 5 s, 15 de estamina | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Atributos | 5 atributos com teto; nível até 99 | ✅ G+C | [Parte 1](auditoria-parte-1-combate.md) |
|  | Morte, renascimento e checkpoint | volta com vida cheia, sem perda; checkpoint na Torre | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Aparência: pele, altura e porte | salva no aparelho | ✅ G+C | [Parte 1](auditoria-parte-1-combate.md) |
| Combate | 17 armas com combo, 1ª e 2ª habilidade | dano no quadro do golpe, com até 0,03 s de diferença | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Postura, atordoamento, lentidão, empurrão | quebrada, a postura dá +30% de dano por 2,6 s | ✅ G+C | [Parte 1](auditoria-parte-1-combate.md) |
|  | Queimadura, sangramento, choque, veneno | com duração e acúmulo | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Vantagem elemental | +25% de dano com vantagem, −20% em desvantagem | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Mira automática e manual, com prévia | mouse e toque | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Saque e guarda automáticos | 17 armas, 7 armaduras; tecla H e botão | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
| Evolução | Maestria por arma, do LV 1 ao 30 | XP repartido pelo dano de cada arma | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Aprimoramento no Bram | pagamento parcial e XP misto | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | 7 formas visuais por arma | com refinamentos entre os marcos | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Passivas das 9 peças de criatura | sem acúmulo indevido em 80 trocas | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Runas | 6 runas, 3 espaços, sem repetir | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
| Essências | 4 Essências com passiva, elemental, Suprema e modificador | todas usadas em jogo | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | Treinamento sem compromisso e Pacto permanente | nada fica gravado antes de confirmar | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
|  | 4 mascotes 3D | seguem, vão até a habilidade, sem vida própria | ✅ G | [Parte 1](auditoria-parte-1-combate.md) |
| Itens e fabricação | Inventário, baú, proteção e filtros | sem perda nem criação de itens | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | Slots rápidos | 4 na tela, com recarga por grupo | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | 23 consumíveis | todos com efeito real | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | Coleta em 17 tipos de fonte | 6.544 fontes, com regeneração salva | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | 61 receitas | consomem e entregam o previsto | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
| Economia e vila | Moedas, compra, venda e recompra | nenhum lucro infinito encontrado | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | Estoque e reposição diários | 6 comerciantes | ✅ G+C | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | Serviços, encomendas, afinidade e descontos | 28 serviços, 61 encomendas, 7 moradores | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | Reconstrução em 6 obras | entrega parcial; amplia as lojas | ✅ G | [Parte 3](auditoria-parte-3-sistemas-tecnico.md) |
|  | Rotina dos 16 habitantes | seguem o relógio, andam e dormem | ✅ G | [Parte 3](auditoria-parte-3-sistemas-tecnico.md) |
| Horta, pesca e cozinha | 12 canteiros e 8 plantações | rega, fertilizante e colheita em área | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | Pesca com minigame e coleção | 55 pontos, 3 varas, 4 iscas | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | 16 receitas culinárias | 12 refeições e bebidas com benefício de 10 min | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
| Mundo | Mapa contínuo, minimapa e névoa de guerra | tudo alcançável com as 2 névoas abertas | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | Barreiras de Névoa | seguram o herói e abrem com a missão certa | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | 11 criaturas da floresta com IA e ecossistema | lobos caçam, animais fogem, javali reage | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | Voltriz, revanche e Sir Towerfield | vencidos em jogo | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | Respawn | por espécie; o Voltrix comum não reinvoca a Voltriz | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
|  | Dia e noite | 8 min; muda rotina, lojas, peixes e lobos | ✅ G | [Parte 3](auditoria-parte-3-sistemas-tecnico.md) |
| História | Prólogo, treino no quintal, escolha da arma, luta na estrada e Pacto | retoma de qualquer ponto depois de recarregar | ✅ G | [Parte 3](auditoria-parte-3-sistemas-tecnico.md) |
|  | 14 missões, Diário, seta e marcas | todas concluídas | ✅ G | [Parte 3](auditoria-parte-3-sistemas-tecnico.md) |
|  | Bestiário | vistos, derrotados e materiais | ✅ G | [Parte 2](auditoria-parte-2-mundo-economia.md) |
| Ferramentas e base | Laboratório isolado | saves separados | ✅ G | [Parte 3](auditoria-parte-3-sistemas-tecnico.md) |
|  | Central com edição ao vivo e restauração | 27 abas | ✅ G | [Parte 3](auditoria-parte-3-sistemas-tecnico.md) |
|  | Save automático, exportar e importar | 31 chaves; abre mesmo com qualquer uma estragada | ✅ G | [Parte 3](auditoria-parte-3-sistemas-tecnico.md) |
|  | Memória | sem vazamento em 20 idas e voltas | ✅ G | [Parte 3](auditoria-parte-3-sistemas-tecnico.md) |
|  | Reserva visual | sem os arquivos de `assets/`, o jogo abre com versões provisórias | ✅ G | [Parte 3](auditoria-parte-3-sistemas-tecnico.md) |

---

# 3. Sistemas incompletos

Existem e rodam, mas falta uma parte. O código entre parênteses leva ao problema na seção 17.

| Sistema | Estado | O que já existe | O que falta | Prova |
|---|---|---|---|---|
| História principal | 🟡 | prólogo e Pacto completos | tudo depois do Pacto; o guerreiro, o dragão e o portal só aparecem em cena (P1-03) | G+C |
| Orientação do jogador | ⚠️ | Diário, seta, quadro e marcas | objetivo depois do Pacto, no fim e nas missões da floresta (P1-02) | G |
| Quadro de missões na tela | ⚠️ | até 3 missões | sumir quando não há nenhuma (P1-01) | G+C |
| Clima e estações | ⚠️ | 5 climas e 4 estações, com efeito na horta e em 2 peixes | mudar sozinhos; ter efeito em combate, coleta ou criaturas (P1-04) | G+C |
| Muaniris | 🟡 | dois avisos e a luz da noite | qualquer efeito próprio (P1-04) | G+C |
| Ravina do Basalto | 🟡 | minérios, arena e 2 baús | Golem, abertura dos baús e missão (P1-05) | G |
| Vila dos Woodanyks | 🟡 | 4 cabanas e 3 barracas | habitantes, lojas e diálogos (P2-05) | G |
| Pântano Sombrio | 🟡 | 2 criaturas, pesca e recursos | missão, chefe e uso dos materiais (P2-05, P2-13) | G |
| Passagem Secreta | 🔗 | entrada escondida e a Sela | uso da Sela e nome próprio no mapa (P2-06, P3-10) | G |
| Tier das armas | 🟡 | T1 a T3 cadastrados | efeito nos números; T4 a T7 só têm o nome (P2-10) | G+C |
| Armas de criatura | 🟡 | 4 armas com passiva | números próprios em 3 delas; forma própria do LV 15 em diante em 3 delas (P2-10, P3-05) | G+C |
| Marcos de maestria | 🟡 | LV 1, 5, 10, 15 e 25 | passiva do LV 20 e técnica do LV 30 (P2-12) | C |
| Crítico físico | 🟡 | só na Katana | atributo ou chance nas outras armas | G+C |
| Slots rápidos | 🟡 | funcionam | vir com a poção ou ensinar a preencher (P1-09) | G |
| Baú da casa | 🔗 | guarda e devolve | contar para fabricar e entregar (P2-19) | C |
| Materiais de criatura | 🔗 | caem e são vendidos | uso em receita para 8 deles e para o Osso (P2-13) | C |
| Pontos de pesca | ⚠️ | 55 pontos | peixe a qualquer hora no riacho e nas nascentes (P2-07) | G |
| Regra da Suprema | 🔗 | LV 20 e pacto em aventura nova | valer também para saves antigos (P3-08) | G+C |
| Nilo | 🟡 | loja e missão | serviço pago | C |
| Sir Towerfield aliado | 🟡 | descanso e checkpoint | conversa e revanche | G |
| Bombarus | 🟡 | carinho | o dono voltar para buscá-lo | G+C |
| Vespar | 🟡 | leva o herói na cena | viagem ou montaria fora da cena | G |
| Vila reconstruída | 🟡 | as 6 obras | cena ou prêmio por completar (P3-09) | C |
| Casas dos moradores e lavouras | 🟡 | 7 casas e 6 lavouras de cenário | interior e interação | G+C |
| Saves | 🟡 | 31 chaves, 19 com versão | versão nas outras 12, aviso de dano, cópia automática (P2-02) | G+C |
| Qualidade adaptativa | 🟡 | reduz a resolução com FPS baixo | voltar a subir; opção para o jogador (P2-18) | C |
| Central: importar modelos | 🟡 | só .glb de armadura, para testar | salvar e aceitar armas, criaturas e NPCs | C |
| Central: editor de materiais | 🟡 | cores, metal e brilho das armas | cenário, criaturas e armaduras | G |
| Central: editor de animações | 🟡 | posições, giros e tempo do saque | criar e gravar animação | G |
| Central: exportação | 🟡 | posturas, ascensão, equipamentos e o save | exportar os outros ajustes em separado | G |
| Central: diagnóstico | 🟡 | FPS, chamadas de desenho, triângulos, entidades | memória, carregamento e histórico | G |

---

# 4. Sistemas ausentes

Não existem no jogo hoje, ou há só o nome ou o lugar reservado no código.

| Sistema | O que há no lugar | Falta por decisão? | Prova |
|---|---|---|---|
| Golem de Basalto | arena, 2 baús selados e 2 peças futuras cadastradas | não | G+C |
| Kóru | só o nome, como requisito de 2 peças futuras | não | C |
| Tôkko | nada | não | C |
| Peças futuras: Armadura da Coruja do Vento, Besta da Coruja, Armadura Guardião da Cordilheira, Espada da Cordilheira | cadastro vazio, à espera das criaturas | não | C |
| Continuação da história depois do Pacto | nada | não | G+C |
| Montarias: montar, invocar, domar, estábulo, equipamento, estamina, combate | a Sela e números desligados | não | G+C |
| Eventos dinâmicos, chefe com horário, mercador viajante, festival | nada | não | C |
| Mudança automática de clima e estação | nada | não | G+C |
| Vida na Aldeia da Guilda Primitiva | só cenário | não | G+C |
| Habitantes Woodanyks | nada | não | G+C |
| Passiva do LV 20 e técnica do LV 30 | listas vazias | não | C |
| Cenas ou missões de amizade | lugar pronto e vazio | não | C |
| Acessórios: anel, amuleto, capa | nada | não informado | C |
| Capacete, botas e luvas separados | um só espaço de armadura | não informado | C |
| Defesa física e elemental separadas | um só valor de defesa | não informado | C |
| Rosto, cabelo, gênero e acessórios do herói | campos no save que nada lê | não informado | G+C |
| Ferramentas acima da pedra e do sílex | machado só de pedra | não informado | C |
| Baús de tesouro e moedas em criaturas | tabela vazia | não informado | G+C |
| Descartar item e abandonar missão | nada | não informado | C |
| Profissão do jogador | nada | não informado | C |
| Missão com escolha | nada | não informado | C |
| Pragas e planta que morre | nada | não informado | C |
| Penalidade por morrer | nada | não informado | G |
| Soco e esquiva sem arma | aviso "Escolha sua primeira arma." | não informado | G |
| Multiplayer | falas no plural | previsto na visão original como fase 2 | C |
| Vários personagens e save na nuvem | uma Aventura e um Laboratório por aparelho | não informado | C |
| Opções gráficas gerais e controle de videogame | nada | não informado | C |
| Testes dentro do projeto, módulos e histórico de versões | 267 arquivos planejados nos comentários; nenhum existe | não | G+C |
| Fome, sede e durabilidade | nada | **sim, regra do projeto: não implementar** | C |

---

# 5. Sistemas provisórios

Funcionam, mas com aparência ou solução temporária. **Modelo provisório com lógica pronta não é erro:** cilindros com cel shading e contorno são a regra do projeto até o modelo definitivo chegar.

| O que é provisório | Quais | Quantos | O que falta |
|---|---|---|---|
| Pessoas em cilindro | Mãe, Bram, Otto, Lina, Tobias, Marta, Nilo, Aldren, Joana, Caio, Rute, Davi, Iara, Sálvio, Cida, Beto, Mensageiro, Guerreiro desconhecido, Elementalista Embriagado, Monge do Vento, Monge da Pedra | 21 | modelo 3D de cada um |
| Criaturas e lutadores em cilindro | Slime Verde, Lobo da Floresta, Primata-Moita, Besouro de Basalto, Gambá Mímico, Slime Venenoso, Coelho, Veado, Ave Silvestre, Javali, Abelha, Elementalista Embriagado, Soldado Comum, Soldado Defensor, Soldado Arremessador, Monstro, Monstro grande, Dragão | 18 | modelo 3D; o Elementalista também está na linha de cima |
| Criaturas em desenho 2D recortado | Voltriz, Múgo | 2 | modelo 3D. A Voltriz é o primeiro chefe do jogo |
| Armas de criatura | Manoplas de Slime, Adagas Lupinas, Manoplas de Basalto, Arco Silvestre | 4 | modelo definitivo |
| Armaduras de criatura | Lobo, Morcego da Tempestade, Besouro de Basalto, Mata | 4 | modelo definitivo |
| Ícones de item | lista em `ATHLAS-Icones-Pendentes.md` | 36 | imagem PNG de 512 × 512 |
| Formas das armas por marco | todas as 17 armas | 17 | opcional: o espaço para .glb por marco existe e está vazio |

## Só para testes

| Item | Situação | Prova |
|---|---|---|
| 🧪 Laboratório e as 24 abas exclusivas dele | não abrem na Aventura | G |
| 🧪 Katana e Foice de Combate | completas, mas só pelo Laboratório ou save antigo | G+C |
| 🧪 Falas no plural | ligadas só pela Central | C |
| 🧪 Artes e ícones de teste | ficam no aparelho e valem para Aventura e Laboratório | G |

---

# 6. Tabelas completas de armas

São **17 armas**. As tabelas de identidade, números, habilidades e DPS por nível estão completas aqui. Passivas, animações, saque, pontos de suporte, curva de XP e as 7 formas visuais ficam na [Parte 1](auditoria-parte-1-combate.md), seções 2.4, 3.2, 3.3 e 3.4.

## 6.1 Identidade e obtenção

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

## 6.2 Números do ataque básico no LV 1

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

## 6.3 Habilidades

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

## 6.4 DPS do ataque básico por nível

| Arma | LV 1 | LV 10 | LV 20 | LV 30 | Básico no LV 30 | 1ª habilidade no LV 30 |
|---|---|---|---|---|---|---|
| Manopla | 73,6 | 82,6 | 85,9 | 89,3 | 22 + 40 + 42 + 59 | 78 |
| Espada Larga | 53,3 | 62,8 | 68,5 | 74,3 | 67 | 108 |
| Pistola | 69,2 | 78,8 | 83,3 | 87,8 | 19 | 102 |
| Besta | 61 | 71,8 | 78,3 | 84,9 | 89 | 153 |
| Lança | 63 | 74,1 | 80,9 | 87,7 | 47 | 52 |
| 2 Adagas | 68 | 77,4 | 81,8 | 86,2 | 18 | 65 |
| Presas | 76,1 | 82,1 | 82,1 | 82,1 | 29 + 41 | 91 |
| Espada de Madeira | 35,5 | 41,8 | 45,6 | 49,4 | 25 + 25 + 42 | 58 |
| Adagas de Madeira | 41 | 46,7 | 49,4 | 52 | 11 + 11 + 11 + 11 + 26 | 39 |
| Arco de Madeira | 38,7 | 47,3 | 53,7 | 60,4 | 77 | 66 |
| Manoplas de Madeira | 44 | 49,3 | 51,3 | 53,3 | 13 + 23 + 25 + 36 | 45 |
| Katana | 67,5 | 75,3 | 77,8 | 80,4 | 27 + 27 + 32 + 48 (sem crítico) | 69 com crítico até 161 |
| Foice | 53,3 | 61,6 | 66,2 | 70,7 | 37 + 45 + 56 + 78 | 74 |
| Manoplas Slime | 73,6 | 82,6 | 85,9 | 89,3 | 22 + 40 + 42 + 59 | 78 |
| Lupinas | 68 | 77,4 | 81,8 | 86,2 | 18 | 65 |
| Manoplas Basalto | 73,6 | 82,6 | 85,9 | 89,3 | 22 + 40 + 42 + 59 | 78 |
| Arco Silvestre | 64,8 | 79,1 | 89,9 | 101,1 | 128 | 114 |

Sem atributos, runas nem o bônus de +20% da Voltriz. Arcos com a corda cheia.

## 6.5 Passivas

| Arma | Passiva | Especialidades |
|---|---|---|
| Manopla | nenhuma | Quebra de postura e Dano de combos consecutivos |
| Espada Larga | nenhuma | Dano físico e Quebra de postura |
| Pistola | nenhuma | Cadência e Mobilidade durante ataques |
| Besta | nenhuma | Dano de projéteis e Dano perfurante |
| Lança | nenhuma | Dano de estocadas e Penetração de defesa |
| 2 Adagas | Sem passiva; cada golpe sangra 3 s | Velocidade de ataque e Dano de execução |
| Presas | Sem passiva própria. O giro racha a armadura (4 s) e dá choque (3 s) | Dano de execução e Mobilidade |
| Espada de Madeira | nenhuma | Dano físico e Quebra de postura |
| Adagas de Madeira | nenhuma | Velocidade de ataque e Dano de execução |
| Arco de Madeira | nenhuma | Dano carregado e Velocidade de carregamento |
| Manoplas de Madeira | nenhuma | Quebra de postura e Dano de combos consecutivos |
| Katana | nenhuma | Dano crítico físico e Velocidade de saque |
| Foice | nenhuma | Dano de combos consecutivos e Quebra de postura |
| Manoplas Slime | **Impacto Elástico**: O último soco do combo solta uma onda de gelatina que deixa os inimigos 40% mais lentos por 2,5 s. | Quebra de postura e Dano de combos consecutivos |
| Lupinas | **Caçador**: +10% de dano contra inimigos com menos de 30% da vida. Cada golpe sangra 3 s | Velocidade de ataque e Dano de execução |
| Manoplas Basalto | **Impacto Sísmico**: O último soco do combo treme o chão e quebra mais a postura de quem está em volta. Não dá dano a mais. | Quebra de postura e Dano de combos consecutivos |
| Arco Silvestre | **Caçador Silvestre**: Com a corda puxada, você perde só metade da velocidade que perderia. | Dano carregado e Velocidade de carregamento |

## 6.6 Custo de aprimorar no Bram, do LV 1 ao 30

| Arma | AC do LV 1 ao 30 | Materiais do LV 1 ao 30 |
|---|---|---|
| Manopla com Espinhos | 53.842 | 64× Couro, 49× Lingote de ferro, 44× Presa |
| Espada com Lâmina Larga | 51.276 | 64× Lingote de ferro, 44× Carvão, 35× Madeira tratada |
| Pistola | 59.225 | 64× Lingote de ferro, 44× Carvão, 35× Cristal bruto |
| Besta | 59.225 | 64× Madeira tratada, 49× Lingote de ferro, 44× Tendão |
| Lança | 53.842 | 64× Madeira tratada, 49× Lingote de ferro, 35× Couro |
| Duas Adagas | 53.842 | 49× Lingote de ferro, 44× Couro, 64× Sílex |
| Presas da Tempestade | 76.914 | 64× Escama de Voltrix, 35× Membrana de Morcego, 20× Fragmento Voltaico, 10× Núcleo de Tempestade |
| Espada de Madeira | 41.020 | 64× Madeira tratada, 44× Resina, 35× Corda |
| Adagas de Madeira | 41.020 | 49× Madeira tratada, 44× Corda, 35× Sílex |
| Arco de Madeira | 41.020 | 64× Madeira tratada, 44× Tendão, 44× Resina |
| Manoplas de Madeira | 41.020 | 49× Madeira tratada, 44× Corda, 35× Couro |
| Katana | 53.842 | 64× Lingote de ferro, 44× Carvão, 35× Couro |
| Foice de Combate | 53.842 | 64× Madeira tratada, 64× Lingote de ferro, 35× Couro |
| Manoplas de Slime | 56.404 | 64× Gelatina de Slime, 35× Couro, 20× Núcleo de Slime |
| Adagas Lupinas | 56.404 | 64× Presa, 49× Lingote de ferro, 44× Pelagem de Lobo |
| Manoplas de Basalto | 64.863 | 64× Carapaça de Basalto, 49× Lingote de ferro, 20× Chifre resistente |
| Arco Silvestre | 56.404 | 64× Madeira tratada, 49× Fibra resistente, 44× Tendão |

Também dá para evoluir só lutando: são 17.690 de XP até o LV 30.

---

# 7. Tabelas completas de equipamentos

## 7.1 Armaduras (7)

| Nome | Modelo | Tier | Defesa | Dano sofrido de um golpe de 100 (G) | Atributos | Passiva | Benefícios | Desvantagens | Obtenção | Receita | Disponibilidade | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Armadura de Ferro Lisa | procedural definitivo | T1 (sem Tier cadastrado) | 40% | 60 | nenhum | nenhuma | — | nenhuma | Loja do Bram, 580 AC, depois de reconstruir a oficina e com afinidade 40 | — | Aventura | ⚠️ texto diz "inicial" |
| Vanguarda do Cristal do Vazio | .glb | T1 (sem Tier cadastrado) | 40% | 60 | nenhum | nenhuma | — | nenhuma | **Nenhuma em aventura nova** | — | Só save antigo e Laboratório | ⚠️ sem obtenção em aventura nova |
| Armadura Sentinela de Slime | .glb | T2 | 20% | 40 no 1º, 80 nos seguintes | nenhum | **Corpo Elástico**: A cada 15 s, o próximo golpe tira metade do dano e solta uma onda que afasta os inimigos. | — | nenhuma | Fabricar ou contratar o Bram (−25% de material) | 20× Gelatina de Slime, 1× Núcleo de Slime, 3× Tecido (Bancada) | Aventura, após descobrir os materiais | ✅ |
| Armadura do Lobo | procedural, provisório | T2 | 15% | 85 | nenhum | **Instinto de Caça**: Cada ataque básico que acerta dá +4% de velocidade de ataque por 4 s, até 3 vezes. | — | nenhuma | Fabricar ou contratar o Bram (−25% de material) | 12× Pelagem de Lobo, 6× Couro, 4× Corda (Bancada) | Aventura, após descobrir os materiais | 🟡 modelo provisório |
| Armadura do Morcego da Tempestade | procedural, provisório | T3 | 20% | 80 | vida −10%, recarga −10% | **Impulso Voltaico**: Depois de usar a habilidade de movimento, o próximo ataque básico que acerta solta uma descarga elétrica. | Habilidades com 10% menos recarga | Vida máxima −10% (500 vira 450) | Fabricar ou contratar o Bram (−25% de material) | 15× Escama de Voltrix, 6× Membrana de Morcego, 1× Núcleo da Tempestade (Bigorna) | Aventura, após descobrir os materiais e vencer a Voltriz | 🟡 modelo provisório |
| Armadura do Besouro de Basalto | procedural, provisório | T3 | 45% | 55 | velocidade −10% | **Carapaça**: Parado por 2 s, o próximo golpe que vier pela frente tira 25% menos do que passaria da armadura. Pelas costas não protege. | Maior defesa do jogo | Movimento −10% | Fabricar ou contratar o Bram (−25% de material) | 15× Carapaça de Basalto, 6× Lingote de Ferro, 4× Couro (Bigorna) | Aventura, após descobrir os materiais e derrotar 1 Besouro | 🟡 modelo provisório |
| Armadura da Mata | procedural, provisório | T2 | 15% | 85 | nenhum | **Agilidade Selvagem**: Fora de combate, o sprint gasta 20% menos estamina e ela volta 15% mais rápido. | Fôlego para explorar | nenhuma | Fabricar ou contratar o Bram (−25% de material) | 12× Pelagem Vegetal, 8× Fibra Resistente, 3× Tecido (Bancada) | Aventura, após descobrir os materiais | 🟡 modelo provisório |

## 7.2 Peças de criatura (9)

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

O Bram faz qualquer uma delas gastando 25% menos material, mais a taxa em moedas (seção 10.2).

## 7.3 Runas (6)

| Runa | Efeito medido | Receita | Estado | Prova |
|---|---|---|---|---|
| Lâmina Afiada | +15% ATK | 4× Escama de Voltrix | ✅ | G+C |
| Botas Leves | +10% Vel. Mov | 4× Escama de Voltrix | ✅ | G+C |
| Núcleo Voltaico | +20% Elementaria | 3× Escama de Voltrix, 1× Núcleo da Tempestade | ✅ | G+C |
| Vigor | +100 HP | 5× Escama de Voltrix | ✅ | G+C |
| Pulso Rápido | +10% Vel. de ATK | 6× Escama de Voltrix | ✅ | G+C |
| Olho da Tempestade | +10% Crítico Elemental | 2× Núcleo da Tempestade | ✅ | G+C |

## 7.4 Essências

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

## 7.5 Mascotes

|  | Pira | Maré | Zéfiro | Basalto |
|---|---|---|---|---|
| Modelo 3D | `gecko.glb` | `mare.glb` | `zefiro.glb` | `basalto.glb` |
| Carregou e apareceu | ✅ G | ✅ G | ✅ G | ✅ G |
| Triângulos com contorno | 21.120 | 11.864 | 22.970 | 14.476 |
| Expressões vistas | normal, feliz, dor | normal, feliz, dor | normal, feliz, dor | normal, carrancudo, calmo, dor |
| Como se move | no chão | flutua | flutua | no chão |
| Segue o herói | ✅ G | ✅ G | ✅ G | ✅ G |
| Vai até o ponto da habilidade | ✅ G | ✅ G | ✅ G | ✅ G |

## 7.6 Tetos e verificações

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
| Compatibilidade com animações | ✅ | testado: armaduras × armas × Essências e saque em todos os estágios | G |
| Encaixe da arma guardada em cada armadura | ✅ | afastamento medido por peça | G+C |
| Acessórios (anel, amuleto, capa) | 🔴 | não existe espaço nem item | C |
| Atributos aleatórios ou refino de armadura | 🔴 | não existe | C |

---

# 8. Tabelas completas de criaturas

## 8.1 Ficha de todas (26)

| Nome | Tipo | Vida | Dano por golpe | Elemento | Postura | Velocidade | Comportamento | IA | Ataques | Região (quantos) | Quantidade | XP | Respawn | Modelo visual | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Slime Verde | Monstro | 140 | 22 | Maré | 60 | 2,1 m/s | Territorial | persegue 11 m e desiste rápido | Salto, Pancada corporal, Poça de gelatina | Mata Fechada (12) | 12 | 15 | 3 min | cilindro provisório | ✅ G |
| Lobo da Floresta | Monstro | 260 | 28 | Zéfiro | 80 | 4,4 m/s | Alcateia | cerca em bando de 2 a 3, um ataca por vez, uiva; caça coelhos e veados | Mordida, Ataque lateral, Investida, Uivo | Mata Fechada (12) | 12 | 30 | 5 min | cilindro provisório | ✅ G |
| Primata-Moita | Monstro | 320 | 26 | Zéfiro | 90 | 3,7 m/s | Emboscada | finge ser arbusto e recua para a vegetação | Salto de emboscada, Arremesso de frutos, Sequência de golpes, Recuo para a vegetação | Mata Fechada (6) | 6 | 35 | 8 min | cilindro provisório | ✅ G |
| Besouro de Basalto | Elite | 650 | 42 | Basalto | 220 | 2 m/s | Defensivo | vira devagar; pela frente recebe 40% do dano, pelas costas 125% | Investida com chifre, Pancada sísmica, Defesa de carapaça, Contra-ataque | Mata Fechada (4) | 4 | 60 | 15 min | cilindro provisório | ✅ G |
| Gambá Mímico | Monstro | 460 | 30 | Maré | 90 | 3,3 m/s | Evasivo | finta com a cauda, recua e envenena | Cauda enganosa, Nuvem venenosa, Projétil irritante, Recuo evasivo | Pântano Sombrio (3) | 3 | 50 | 8 min | cilindro provisório | ✅ G |
| Slime Venenoso | Monstro | 350 | 26 | Maré | 80 | 2,3 m/s | Territorial | igual ao verde, incha e explode ao morrer | Salto, Pancada corporal, Poça venenosa, Explosão ao morrer | Pântano Sombrio (6) | 6 | 35 | 3 min | cilindro provisório | ✅ G |
| Coelho | Animal passivo | 40 | nenhum | nenhum | 30 | 1,9 m/s | Foge | descansa, pasta, foge a 6 m | nenhum | Mata Fechada (11) | 11 | 4 | 2 min | cilindro provisório | ✅ G |
| Veado | Animal passivo | 130 | nenhum | nenhum | 70 | 2,2 m/s | Foge | percebe a 12 m e foge a 8 m/s | nenhum | Mata Fechada (9) | 9 | 12 | 2 min | cilindro provisório | ✅ G |
| Ave Silvestre | Animal passivo | 28 | nenhum | nenhum | 20 | 1,5 m/s | Foge | pousa em árvores e voa | nenhum | Mata Fechada (7) | 7 | 4 | 2 min | cilindro provisório | ✅ G |
| Javali | Animal territorial | 260 | 26 | nenhum | 120 | 3 m/s | Só se provocado | avisa antes de investir | Investida, Cabeçada | Mata Fechada (4) | 4 | 24 | 2 min | cilindro provisório | ✅ G |
| Abelha | Animal territorial | 22 | 8 | nenhum | 20 | 4,6 m/s | Enxame | defende a colmeia | Ferroada | Mata Fechada (11) | 11 | 3 | 2 min | cilindro provisório | ✅ G |
| Voltrix | Monstro | 520 | 40 a 60 | Zéfiro | 100 | 3,4 m/s | Roteiro próprio | orbita e alterna 3 ataques | Investida em zigue-zague, Faísca sônica, Raios do alto | Ninho da Tempestade (3) | 3 | 45 | 6 min | GLB definitivo (`voltrix.glb`) | ✅ G |
| Voltriz | Chefe | 3800 | 18 a 90 | Zéfiro | 380 | 5,2 m/s | Roteiro próprio | 2 fases; na 2ª fica 25% mais rápida | Rasante, Queda, Nuvens de tempestade | Ninho da Tempestade | 1 | 500 | 15 min, por desafio | sprite 2D recortado (`voltriz.webp`), com olhos e boca animados | ✅ G |
| Múgo | Monstro | 380 | 36 a 42 | Maré | 100 | saltos de 2,3 m | Roteiro próprio | mantém distância e salta | Cuspe de seiva, Chicotada de língua | Mata Fechada (4), Ninho da Tempestade (2) | 6 | 40 | 4 min | sprite 2D recortado (`mugo.webp`) | ✅ G |
| Sir Towerfield | Chefe | 3600 | 20 a 55 | Basalto | 320 | fixo | Roteiro próprio | fixo; 2 fases; invoca esqueletos | Tijolos flamejantes, Chuva de flechas, Portão dos esqueletos | Clareira da Torre | 1 | 300 | não volta: vira aliado | 3D procedural definitivo | ✅ G |
| Esqueleto | Invocação | 120 | 26 | Basalto | — | 3,3 m/s | Roteiro próprio | persegue e golpeia | Golpe de espada | Clareira da Torre | até 3 juntos | — | invocado na luta | 3D procedural definitivo | ✅ G |
| Elementalista Embriagado | História | 1500 | 28 a 95 | nenhum | 170 | 2,5 m/s | Roteiro próprio | cambaleia, tropeça e fica vulnerável; a luta termina com a chegada do Monge | Fogo, Água, Pedra, Vento, Explosão | Mata Fechada, na estrada | 1 | — | não volta | cilindro provisório | ✅ G |
| Soldado Comum | Treinamento | 420 | 26 | nenhum | 100 | 3,3 m/s | Treino | corpo a corpo | Golpe em cone | Templo Elemental | configurável | — | 6 s, no treino | cilindro provisório | ✅ G |
| Soldado Defensor | Treinamento | 900 | 58 | nenhum | 260 | 1,9 m/s | Treino | lento, golpe em área | Pancada em círculo | Templo Elemental | configurável | — | 8 s, no treino | cilindro provisório | ✅ G |
| Soldado Arremessador | Treinamento | 320 | 22 | nenhum | 70 | 2,9 m/s | Treino | mantém distância | Pedra em linha | Templo Elemental | configurável | — | 6 s, no treino | cilindro provisório | ✅ G |
| Boneco de treino | Treinamento | 1200 | fraco, só com a opção ligada | nenhum | 100 | fixo | Treino | parado; pode contra-atacar por opção | nenhum | Arena das Brumas (outros 8 no quintal) | 3 | — | 2,4 s | 3D procedural definitivo | ✅ G |
| Monstro | História | — | 60 (prólogo, sem matar) | nenhum | — | 4,6 m/s | Roteiro próprio | cena do prólogo | nenhum | Vila de Amora, prólogo | 8 a 10 | — | — | cilindro provisório | ✅ G+C |
| Monstro grande | História | — | roteiro | nenhum | — | 2,2 m/s | Roteiro próprio | cena do prólogo | nenhum | Vila de Amora, prólogo | 1 | — | — | cilindro provisório | ✅ G+C |
| Dragão | História | — | nenhum | nenhum | — | 5 m/s | Roteiro próprio | cena do prólogo | nenhum | Vila de Amora, prólogo | 1 | — | — | cilindro provisório | ✅ G+C |
| Cabrito-Vespa da Montanha | História | — | nenhum | nenhum | — | 5 m/s | Manso | espera e transporta | nenhum | Templo Elemental | 1 | — | — | GLB definitivo (`vespar.glb`) | ✅ G |
| Bumblebear | História | — | nenhum | nenhum | — | 2,6 m/s | Manso | espera e recebe carinho | nenhum | Vila de Amora | 1 | — | — | GLB definitivo (`bombarus.glb`) | ✅ G |

## 8.2 Ataques e dano medido

Herói parado, sem armadura, com 500 de vida.

| Criatura | Ataque | Dano | Aviso antes do golpe | Efeito | Prova |
|---|---|---|---|---|---|
| Slime Verde | Salto | 22 | 0,6 s | — | G |
| Slime Verde | Pancada corporal | 18 | 0,5 s | — | G |
| Slime Verde | Poça de gelatina | — | 0,75 s | poça que deixa lento | G |
| Lobo da Floresta | Mordida | 28 | 0,42 s | — | G |
| Lobo da Floresta | Ataque lateral | 31 | 0,55 s | — | G |
| Lobo da Floresta | Investida | 36 | 0,65 s | empurra | G |
| Lobo da Floresta | Uivo | — | 0,8 s | chama até 3 lobos do próprio bando | G |
| Primata-Moita | Salto de emboscada | 36 | 0,65 s | — | G |
| Primata-Moita | Arremesso de frutos | 42 | 0,6 s | 2 frutos | G |
| Primata-Moita | Sequência de golpes | 16 | 0,45 s | 3 golpes | G |
| Primata-Moita | Recuo para a vegetação | — | 0,1 s | manobra de fuga | G |
| Besouro de Basalto | Investida com chifre | 59 | 0,95 s | empurra | G |
| Besouro de Basalto | Pancada sísmica | 46 | 1 s | — | G |
| Besouro de Basalto | Defesa de carapaça | — | 0,2 s | fecha a carapaça e recebe 15% do dano | G |
| Besouro de Basalto | Contra-ataque | 42 | 0,5 s | empurra | G |
| Gambá Mímico | Cauda enganosa | 36 | 0,5 s | — | G |
| Gambá Mímico | Nuvem venenosa | — | 0,85 s | envenena quem fica dentro | G |
| Gambá Mímico | Projétil irritante | 18 | 0,5 s | irrita a visão por 1,8 s | G |
| Gambá Mímico | Recuo evasivo | — | 0,1 s | manobra de fuga | G |
| Slime Venenoso | Salto | 26 | 0,6 s | envenena | G |
| Slime Venenoso | Pancada corporal | 21 | 0,5 s | — | G |
| Slime Venenoso | Poça venenosa | — | 0,75 s | poça que envenena | G |
| Javali | Investida | 31 | 0,8 s | empurra | G |
| Javali | Cabeçada | 21 | 0,5 s | empurra | G |
| Abelha | Ferroada | 8 | 0,42 s | medido na colmeia, com o enxame bravo | G |
| Slime Venenoso | Explosão ao morrer | 36 | 1,15 s | 2 acúmulos de veneno, raio de 2,7 m | G |
| Voltrix | Investida em zigue-zague | 60 | 0,60 s | — | G |
| Voltrix | Faísca sônica | 40 | 0,70 s | 3 projéteis | G |
| Voltrix | Raios do alto | 55 | 0,90 s | — | G |
| Múgo | Cuspe de seiva | 42 | 0,55 s | poça que reduz a velocidade à metade por 4 s | G |
| Múgo | Chicotada de língua | 36 | 0,30 s | aviso mais curto do jogo | G |
| Voltriz | Rasante | 75 | 0,55 s | repete até 2 vezes | G |
| Voltriz | Queda | 90, onda 35 | 0,75 s | onda atordoa 1,2 s | G |
| Voltriz | Nuvens de tempestade | 38 | 0,42 s | 1 a 2 nuvens que perseguem | G |
| Voltriz | Encostar nela | 18 | — | empurra | G |
| Sir Towerfield | Tijolos flamejantes | 55 | até 1,1 s de voo | 4 a 6 tijolos | G |
| Sir Towerfield | Chuva de flechas | 20 | 0,65 s | 3 a 4 salvas | G |
| Sir Towerfield | Portão dos esqueletos | — | 1,15 s | invoca 2 a 3, até 3 em campo | G |
| Esqueleto | Golpe de espada | 26 | 0,55 s | — | G |
| Elementalista | Fogo / Água / Pedra / Vento / Explosão | 28 / 38 / 42 / 34 / 95 | 0,60 a 2,40 s | luta de até 60 s; nunca mata o herói | C, luta em G |
| Soldados de Pedra | Comum / Defensor / Arremessador | 26 / 58 / 22 | 0,55 / 1,05 / 0,75 s | cair não mata | C, luta em G |

## 8.3 XP, materiais e chances

| Criatura | XP | Material | Quantidade | Chance na ficha | Chance medida | Estado |
|---|---|---|---|---|---|---|
| Slime Verde | 15 | Gelatina de Slime | 1 a 3 | 100% | 100% | ✅ G |
| Slime Verde | 15 | Núcleo de Slime | 1 | 10% | 9% | ✅ G |
| Lobo da Floresta | 30 | Pelagem de Lobo | 1 a 2 | 85% | 86% | ✅ G |
| Lobo da Floresta | 30 | Presa | 1 a 2 | 40% | 40% | ✅ G |
| Lobo da Floresta | 30 | Carne crua | 1 a 2 | 70% | 72% | ✅ G |
| Lobo da Floresta | 30 | Tendão | 1 | 35% | 31% | ✅ G |
| Primata-Moita | 35 | Fibra resistente | 1 a 2 | 75% | 72% | ✅ G |
| Primata-Moita | 35 | Pelagem vegetal | 1 | 50% | 53% | ✅ G |
| Primata-Moita | 35 | Fruta | 1 a 3 | 70% | 72% | ✅ G |
| Besouro de Basalto | 60 | Carapaça de Basalto | 1 | 60% | 67% | ✅ G |
| Besouro de Basalto | 60 | Chifre resistente | 1 | 40% | 47% | ✅ G |
| Besouro de Basalto | 60 | Fragmento mineral | 1 a 3 | 90% | 91% | ✅ G |
| Gambá Mímico | 50 | Glândula venenosa | 1 | 55% | 55% | ✅ G |
| Gambá Mímico | 50 | Pelagem do Pântano | 1 a 2 | 70% | 71% | ✅ G |
| Gambá Mímico | 50 | Cauda Mímica | 1 | 18% | 17% | ✅ G |
| Slime Venenoso | 35 | Gelatina de Slime | 1 a 2 | 80% | 79% | ✅ G |
| Slime Venenoso | 35 | Gelatina Venenosa | 1 a 2 | 70% | 70% | ✅ G |
| Slime Venenoso | 35 | Núcleo de Slime | 1 | 14% | 17% | ✅ G |
| Coelho | 4 | Carne crua | 1 | 90% | 90% | ✅ G |
| Coelho | 4 | Pele | 1 | 50% | 48% | ✅ G |
| Veado | 12 | Carne crua | 1 a 3 | 100% | 100% | ✅ G |
| Veado | 12 | Pele | 1 a 2 | 80% | 80% | ✅ G |
| Veado | 12 | Tendão | 1 a 2 | 60% | 59% | ✅ G |
| Ave Silvestre | 4 | Pena | 1 a 3 | 100% | 100% | ✅ G |
| Ave Silvestre | 4 | Carne crua | 1 | 50% | 51% | ✅ G |
| Javali | 24 | Carne crua | 1 a 3 | 100% | 100% | ✅ G |
| Javali | 24 | Pele | 1 a 2 | 80% | 79% | ✅ G |
| Javali | 24 | Presa | 1 a 2 | 55% | 55% | ✅ G |
| Voltrix | 45 | Escama de Voltrix | 1 a 2 | 100% | 100% | ✅ G |
| Voltrix | 45 | Poção de Vida | 1 | 40% | 40% | ✅ G |
| Voltrix | 45 | Elixir Elemental | 1 | 20% | 25% | ✅ G |
| Voltrix | 45 | Membrana de Morcego | 1 | 60% | 56% | ✅ G |
| Voltrix | 45 | Presa Sônica | 1 | 30% | 26% | ✅ G |
| Voltrix | 45 | Fragmento Voltaico | 1 | 35% | 36% | ✅ G |
| Voltriz | 500 | Núcleo de Tempestade | 1 | 100% | 1 vitória testada | ✅ G |
| Voltriz | 500 | Escama de Voltrix | 3 a 5 | 100% | 1 vitória testada | ✅ G |
| Voltriz | 500 | Poção de Vida | 2 | 100% | 1 vitória testada | ✅ G |
| Voltriz | 500 | Elixir Elemental | 1 | 100% | 1 vitória testada | ✅ G |
| Voltriz | 500 | Membrana da Tempestade | 1 a 2 | 100% | 1 vitória testada | ✅ G |
| Múgo | 40 | Poção de Vida | 1 | 50% | 54% | ✅ G |
| Múgo | 40 | Elixir Elemental | 1 | 20% | 21% | ✅ G |
| Sir Towerfield | 300 | Poção de Vida | 2 a 3 | 100% | 1 vitória testada | ✅ G |
| Sir Towerfield | 300 | Elixir Elemental | 1 | 100% | 1 vitória testada | ✅ G |
| Sir Towerfield | 300 | Escama de Voltrix | 2 a 4 | 100% | 1 vitória testada | ✅ G |
| Abelha | 3 | nenhum (o Mel vem da colmeia) | — | — | — | ✅ G |

## 8.4 Citadas e inexistentes

| Criatura | Estado | Situação |
|---|---|---|
| Tôkko | 🔴 | não existe em nenhum trecho do jogo |
| Kóru | 🔴 | não existe; citado só como requisito de duas peças futuras (Armadura da Coruja do Vento e Besta da Coruja) |
| Golem de Basalto | 🔴 | não existe; há arena, baús selados e duas peças futuras à espera |

---

# 9. Tabelas completas de itens

São **136 itens**. Preços de tabela em Athlas Coins (AC). A pilha é só visual: o limite real por item é 9.999.

## 9.1 Recurso natural (32)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Galho | `galho` | Recurso natural | comum | Coleta: Galho no chão, Árvore marcada; Loja: Marta | ingrediente de Machado de Pedra, Enxada de Pedra, Foice Primitiva, Vara Improvisada e mais 3 | — | pilha de 99 | 3 em Marta | 1 | definitivo | — | ✅ |
| Madeira | `madeira` | Recurso natural | comum | Coleta: Árvore marcada; Loja: Marta, Otto | ingrediente de Regador de Madeira, Tábua, Madeira tratada, Carvão e mais 4; reconstruir Cerca da Mãe, Ponte Danificada, Celeiro; missão Um Novo Começo, Cercas Quebradas; encomenda de Otto; presente preferido de Otto | — | pilha de 99 | 8 em Marta, Otto | 3 | definitivo | — | ✅ |
| Fibra vegetal | `fibra` | Recurso natural | comum | Coleta: Capim alto; Loja: Marta, Nilo | ingrediente de Fertilizante Simples, Corda, Tecido; presente preferido de Nilo | — | pilha de 99 | 3 em Marta, Nilo | 1 | definitivo | — | ✅ |
| Folha | `folha` | Recurso natural | comum | Coleta: Arbusto; Loja: Marta, Lina | ingrediente de Fertilizante Simples, Curativo; encomenda de Lina; presente preferido de Lina | — | pilha de 99 | 3 em Marta, Lina | 1 | definitivo | — | ✅ |
| Resina | `resina` | Recurso natural | incomum | Coleta: Árvore marcada; Loja: Otto; Missão: Estoque Perdido | ingrediente de Regador de Madeira, Vara de Madeira Tratada, Cola, Madeira tratada; aprimorar 2 armas no Bram; encomenda de Otto; presente preferido de Otto | — | pilha de 99 | 13 em Otto | 5 | definitivo | — | ✅ |
| Erva medicinal | `erva` | Recurso natural | incomum | Coleta: Erva medicinal; Horta; Loja: Lina | ingrediente de Curativo, Poção de Vida, Poção de Estamina, Tônico Revigorante e mais 1; missão Remédio para os Feridos; encomenda de Lina; presente preferido de Lina | — | pilha de 99 | 15 em Lina | 5 | definitivo | — | ✅ |
| Fruta | `fruta` | Recurso natural | comum | Coleta: Arbusto, Arbusto com frutas; Cai de: Primata-Moita; Loja: Marta; Missão: Um Novo Começo | ingrediente de Suco de Frutas, Poção de Estamina; isca de pesca; encomenda de Mãe; presente preferido de Aldren | +15 de estamina | pilha de 99 | 8 em Marta | 3 | definitivo | — | ✅ |
| Semente | `semente` | Recurso natural | comum | Coleta: Capim alto, Arbusto, Arbusto com frutas, Flor; Loja: Marta, Lina | encomenda de Mãe; presente preferido de Lina; separar em sementes comuns | vira 1 semente de Cenoura, Trigo, Batata, sorteada | pilha de 99 | 6 em Marta, Lina | 2 | definitivo | — | ✅ |
| Cogumelo | `cogumelo` | Recurso natural | comum | Coleta: Cogumelo; Loja: Lina, Nilo | ingrediente de Espetinho, Banquete do Caçador, Tônico Revigorante, Antídoto; isca de pesca; encomenda de Lina; presente preferido de Lina | — | pilha de 99 | 12 em Lina, Nilo | 4 | definitivo | — | ✅ |
| Pedra | `pedra` | Recurso natural | comum | Coleta: Pedrinhas no chão, Rocha; Loja: Marta, Bram | ingrediente de Machado de Pedra, Enxada de Pedra, Picareta de Pedra; reconstruir Oficina do Ferreiro; missão Ferramentas de Verdade; encomenda de Bram | — | pilha de 99 | 3 em Marta, Bram | 1 | definitivo | — | ✅ |
| Sílex | `silex` | Recurso natural | incomum | Coleta: Sílex solto, Rocha; Loja: Bram; Missão: Ferramentas de Verdade | ingrediente de Foice Primitiva, Picareta de Sílex, Faca de Pedra; aprimorar 2 armas no Bram; missão Ferramentas de Verdade; encomenda de Bram; presente preferido de Bram | — | pilha de 99 | 15 em Bram | 5 | definitivo | — | ✅ |
| Argila | `argila` | Recurso natural | comum | Coleta: Monte de argila; Loja: Marta, Nilo | ingrediente de Frasco de barro; encomenda de Nilo; presente preferido de Nilo | — | pilha de 99 | 8 em Marta, Nilo | 3 | definitivo | — | ✅ |
| Carvão | `carvao` | Recurso natural | comum | Coleta: Veio de carvão; Receita; Loja: Bram; Missão: Ferramentas de Verdade | ingrediente de Lingote de ferro; aprimorar 3 armas no Bram; encomenda de Bram; presente preferido de Bram | — | pilha de 99 | 20 em Bram | 8 | definitivo | 2× Madeira (Fogueira/Fornalha) | ✅ |
| Minério de ferro | `minerio_ferro` | Recurso natural | incomum | Coleta: Rocha de ferro, Veio pequeno de ferro; Loja: Bram | ingrediente de Lingote de ferro; encomenda de Bram; presente preferido de Bram | — | pilha de 99 | 24 em Bram | 8 | definitivo | — | ✅ |
| Cristal bruto | `cristal` | Recurso natural | raro | Coleta: Cristal bruto; Loja: Bram | aprimorar 1 arma no Bram; presente preferido de Bram, Marta | — | pilha de 99 | 75 em Bram | 25 | definitivo | — | ✅ |
| Água | `agua` | Recurso natural | comum | Coleta: Nascente, poça, rio, lago e poço; Loja: Marta, Lina, Nilo | ingrediente de Massa de Farinha, Pão, Sopa de Legumes, Ensopado de Peixe e mais 7 | +10 de estamina | pilha de 99 | 2 em Marta, Lina, Nilo | não pode vender | definitivo | — | ✅ |
| Mel | `mel` | Recurso natural | incomum | Colmeias (3); Loja: Marta, Lina | ingrediente de Pão com Mel, Tônico Revigorante; encomenda de Lina; presente preferido de Lina, Aldren | +25 de estamina | pilha de 99 | 24 em Marta, Lina | 8 | definitivo | — | ✅ |
| Cenoura | `cenoura` | Recurso natural | comum | Horta | ingrediente de Sopa de Legumes, Salada, Ensopado Energético; encomenda de Mãe; tirar 2 sementes | — | pilha de 99 | não vende em loja | 3 | definitivo | — | ✅ |
| Semente de Cenoura | `sem_cenoura` | Recurso natural | comum | Tirada da própria colheita ou separada da Semente; Loja: Marta, Lina | plantar | — | pilha de 99 | 6 em Marta, Lina | 2 | provisório | — | ✅ |
| Trigo | `trigo` | Recurso natural | comum | Horta | ingrediente de Massa de Farinha, Farinha, Farinha à Mão; encomenda de Marta; tirar 2 sementes | — | pilha de 99 | não vende em loja | 3 | definitivo | — | ✅ |
| Semente de Trigo | `sem_trigo` | Recurso natural | comum | Tirada da própria colheita ou separada da Semente; Loja: Marta, Lina | plantar | — | pilha de 99 | 6 em Marta, Lina | 2 | provisório | — | ✅ |
| Batata | `batata` | Recurso natural | comum | Horta | ingrediente de Sopa de Legumes, Ensopado de Peixe, Banquete do Caçador, Batata Assada e mais 1; encomenda de Marta; tirar 2 sementes | — | pilha de 99 | não vende em loja | 5 | definitivo | — | ✅ |
| Semente de Batata | `sem_batata` | Recurso natural | comum | Tirada da própria colheita ou separada da Semente; Loja: Marta, Lina | plantar | — | pilha de 99 | 7 em Marta, Lina | 2 | provisório | — | ✅ |
| Tomate | `tomate` | Recurso natural | comum | Horta | ingrediente de Salada; encomenda de Lina; tirar 2 sementes | — | pilha de 99 | não vende em loja | 3 | definitivo | — | ✅ |
| Semente de Tomate | `sem_tomate` | Recurso natural | comum | Tirada da própria colheita; Loja: Marta, Lina; Missão: Cuidando da Horta | plantar | — | pilha de 99 | 10 em Marta, Lina | 3 | provisório | — | ✅ |
| Milho | `milho` | Recurso natural | incomum | Horta | ingrediente de Banquete do Caçador; encomenda de Marta; tirar 2 sementes | — | pilha de 99 | não vende em loja | 8 | definitivo | — | ✅ |
| Semente de Milho | `sem_milho` | Recurso natural | incomum | Tirada da própria colheita; Loja: Marta, Lina | plantar | — | pilha de 99 | 9 em Marta, Lina | 3 | provisório | — | ✅ |
| Abóbora | `abobora` | Recurso natural | incomum | Horta | ingrediente de Torta de Abóbora; encomenda de Aldren; tirar 2 sementes | — | pilha de 99 | não vende em loja | 16 | definitivo | — | ✅ |
| Semente de Abóbora | `sem_abobora` | Recurso natural | incomum | Tirada da própria colheita; Loja: Lina | plantar | — | pilha de 99 | 13 em Lina | 4 | provisório | — | ✅ |
| Morango | `morango` | Recurso natural | incomum | Horta | ingrediente de Suco de Morango; encomenda de Lina; tirar 2 sementes | — | pilha de 99 | não vende em loja | 5 | definitivo | — | ✅ |
| Semente de Morango | `sem_morango` | Recurso natural | incomum | Tirada da própria colheita; Loja: Lina; Missão: Cuidando da Horta | plantar | — | pilha de 99 | 14 em Lina | 4 | provisório | — | ✅ |
| Semente de Erva Medicinal | `sem_erva` | Recurso natural | incomum | Tirada da própria colheita; Loja: Lina | plantar | — | pilha de 99 | 7 em Lina | 2 | provisório | — | ✅ |

## 9.2 Material processado (11)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corda | `corda` | Material processado | comum | Receita; Loja: Marta, Otto, Nilo; Missão: Estoque Perdido, À Beira do Lago | ingrediente de Machado de Pedra, Enxada de Pedra, Regador de Madeira, Foice Primitiva e mais 10; aprimorar 3 armas no Bram; reconstruir Ponte Danificada, Celeiro; missão Cercas Quebradas; encomenda de Marta, Nilo; presente preferido de Nilo | — | pilha de 99 | 15 em Marta, Otto, Nilo | 5 | definitivo | 3× Fibra vegetal (à mão) | ✅ |
| Tábua | `tabua` | Material processado | comum | Receita; Loja: Marta, Otto; Missão: Estoque Perdido | reconstruir Barraca Comercial, Oficina do Ferreiro, Moinho; encomenda de Otto; presente preferido de Otto | — | pilha de 99 | 22 em Marta, Otto | 8 | definitivo | 2× Madeira (Bancada) | ✅ |
| Tecido | `tecido` | Material processado | comum | Receita; Loja: Marta | ingrediente de Armadura Sentinela de Slime, Armadura da Mata; encomenda de Marta; presente preferido de Marta, Aldren | — | pilha de 99 | 25 em Marta | 9 | definitivo | 5× Fibra vegetal (Bancada) | ✅ |
| Couro | `couro` | Material processado | incomum | Receita; Loja: Tobias | ingrediente de Manoplas de Slime, Armadura do Lobo, Adagas Lupinas, Armadura do Besouro de Basalto; aprimorar 7 armas no Bram; encomenda de Tobias; presente preferido de Marta | — | pilha de 99 | 55 em Tobias | 20 | definitivo | 2× Pele (Bancada) | ✅ |
| Cola | `cola` | Material processado | incomum | Receita; Loja: Otto; Missão: Cercas Quebradas | presente preferido de Otto | — | pilha de 99 | 38 em Otto | 14 | definitivo | 2× Resina (à mão/Fogueira) | 🔗 só vender ou presentear |
| Madeira tratada | `madeira_tratada` | Material processado | incomum | Receita; Loja: Otto; Missão: Cercas Quebradas | ingrediente de Vara de Madeira Tratada, Vara Reforçada, Arco Silvestre; aprimorar 9 armas no Bram; encomenda de Aldren; presente preferido de Otto | — | pilha de 99 | 40 em Otto | 15 | definitivo | 2× Madeira, 1× Resina (Bancada) | ✅ |
| Lingote de ferro | `lingote_ferro` | Material processado | raro | Receita; Loja: Bram | ingrediente de Vara Reforçada, Adagas Lupinas, Armadura do Besouro de Basalto, Manoplas de Basalto; aprimorar 10 armas no Bram; reconstruir Moinho; presente preferido de Bram | — | pilha de 99 | 110 em Bram | 40 | definitivo | 3× Minério de ferro, 1× Carvão (Fornalha) | ✅ |
| Frasco de barro | `frasco_barro` | Material processado | comum | Receita; Loja: Marta, Lina | ingrediente de Poção de Vida, Poção de Estamina, Tônico Revigorante, Antídoto; encomenda de Marta; presente preferido de Marta | — | pilha de 99 | 20 em Marta, Lina | 8 | definitivo | 2× Argila (Fogueira/Fornalha) | ✅ |
| Farinha | `farinha` | Material processado | comum | Receita | ingrediente de Pão, Torta de Abóbora; encomenda de Otto | — | pilha de 99 | não vende em loja | 7 | definitivo | 2× Trigo (Moinho) **ou** 2× Trigo (à mão) | ✅ |
| Fertilizante Simples | `fertilizante` | Material processado | comum | Receita; Missão: Cuidando da Horta | fertilizar um canteiro | +25% na próxima colheita, no mínimo +1 | pilha de 99 | não vende em loja | 8 | definitivo | 5× Folha, 2× Fibra vegetal (à mão/Bancada) | ✅ |
| Massa de Farinha | `massa_farinha` | Material processado | comum | Receita; Loja: Nilo | isca de pesca | — | pilha de 99 | 5 em Nilo | 1 | definitivo | 1× Trigo, 1× Água → 3 (à mão/Bancada) | ✅ |

## 9.3 Material de criatura (24)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Escama de Voltrix | `escama` | Material de criatura | incomum | Cai de: Voltrix, Voltriz, Sir Towerfield | ingrediente de Armadura do Morcego da Tempestade, Lâmina Afiada, Botas Leves, Núcleo Voltaico e mais 2; aprimorar 1 arma no Bram; encomenda de Tobias; presente preferido de Marta | — | pilha de 99 | não vende em loja | 12 | definitivo | — | ✅ |
| Núcleo de Tempestade | `nucleo` | Material de criatura | épico | Cai de: Voltriz | ingrediente de Armadura do Morcego da Tempestade, Núcleo Voltaico, Olho da Tempestade; aprimorar 1 arma no Bram | — | pilha de 99 | não vende em loja | 150 | definitivo | — | ✅ |
| Carne crua | `carne` | Material de criatura | comum | Cai de: Lobo da Floresta, Coelho, Veado, Ave Silvestre, Javali; Loja: Marta, Tobias | ingrediente de Carne assada, Espetinho, Banquete do Caçador, Ensopado Energético; isca de pesca; encomenda de Marta | — | pilha de 99 | 15 em Marta, Tobias | 5 | definitivo | — | ✅ |
| Pele | `pele` | Material de criatura | comum | Cai de: Coelho, Veado, Javali; Loja: Tobias | ingrediente de Couro; presente preferido de Tobias | — | pilha de 99 | 20 em Tobias | 8 | definitivo | — | ✅ |
| Osso | `osso` | Material de criatura | comum | Loja: Tobias | presente preferido de Nilo | — | pilha de 99 | 12 em Tobias | 4 | definitivo | — | ⚠️ origem falsa e sem receita |
| Presa | `presa` | Material de criatura | incomum | Cai de: Lobo da Floresta, Javali; Loja: Tobias | ingrediente de Adagas Lupinas; aprimorar 2 armas no Bram; encomenda de Tobias; presente preferido de Tobias | — | pilha de 99 | 30 em Tobias | 10 | definitivo | — | ✅ |
| Pena | `pena` | Material de criatura | comum | Cai de: Ave Silvestre; Loja: Tobias | encomenda de Marta; presente preferido de Tobias | — | pilha de 99 | 9 em Tobias | 3 | definitivo | — | 🔗 só vender e encomenda |
| Tendão | `tendao` | Material de criatura | incomum | Cai de: Lobo da Floresta, Veado; Loja: Tobias | ingrediente de Vara Reforçada, Arco Silvestre; aprimorar 3 armas no Bram; encomenda de Tobias; presente preferido de Tobias | — | pilha de 99 | 18 em Tobias | 6 | definitivo | — | ✅ |
| Membrana de Morcego | `membrana_morcego` | Material de criatura | comum | Cai de: Voltrix | ingrediente de Armadura do Morcego da Tempestade; aprimorar 1 arma no Bram | — | pilha de 99 | não vende em loja | 7 | provisório | — | ✅ |
| Presa Sônica | `presa_sonica` | Material de criatura | incomum | Cai de: Voltrix | **só vender** | — | pilha de 99 | não vende em loja | 12 | definitivo | — | 🔗 só serve para vender |
| Fragmento Voltaico | `fragmento_voltaico` | Material de criatura | incomum | Cai de: Voltrix | aprimorar 1 arma no Bram; encomenda de Bram | — | pilha de 99 | não vende em loja | 15 | definitivo | — | ✅ |
| Membrana da Tempestade | `membrana_tempestade` | Material de criatura | raro | Cai de: Voltriz | **só vender** | — | pilha de 99 | não vende em loja | 70 | provisório | — | 🔗 só serve para vender |
| Gelatina de Slime | `gelatina_slime` | Material de criatura | comum | Cai de: Slime Verde, Slime Venenoso | ingrediente de Armadura Sentinela de Slime, Manoplas de Slime; aprimorar 1 arma no Bram; encomenda de Lina | — | pilha de 99 | não vende em loja | 3 | provisório | — | ✅ |
| Núcleo de Slime | `nucleo_slime` | Material de criatura | raro | Cai de: Slime Verde, Slime Venenoso | ingrediente de Armadura Sentinela de Slime, Manoplas de Slime; aprimorar 1 arma no Bram; encomenda de Lina | — | pilha de 99 | não vende em loja | 28 | definitivo | — | ✅ |
| Pelagem de Lobo | `pelagem_lobo` | Material de criatura | comum | Cai de: Lobo da Floresta | ingrediente de Armadura do Lobo; aprimorar 1 arma no Bram; encomenda de Tobias | — | pilha de 99 | não vende em loja | 9 | provisório | — | ✅ |
| Fibra resistente | `fibra_resistente` | Material de criatura | incomum | Cai de: Primata-Moita | ingrediente de Armadura da Mata, Arco Silvestre; aprimorar 1 arma no Bram; encomenda de Otto | — | pilha de 99 | não vende em loja | 8 | definitivo | — | ✅ |
| Pelagem vegetal | `pelagem_vegetal` | Material de criatura | incomum | Cai de: Primata-Moita | ingrediente de Armadura da Mata; encomenda de Otto | — | pilha de 99 | não vende em loja | 11 | provisório | — | ✅ |
| Carapaça de Basalto | `carapaca_basalto` | Material de criatura | raro | Cai de: Besouro de Basalto | ingrediente de Armadura do Besouro de Basalto, Manoplas de Basalto; aprimorar 1 arma no Bram; encomenda de Bram | — | pilha de 99 | não vende em loja | 26 | definitivo | — | ✅ |
| Chifre resistente | `chifre_resistente` | Material de criatura | incomum | Cai de: Besouro de Basalto | ingrediente de Manoplas de Basalto; aprimorar 1 arma no Bram; encomenda de Bram | — | pilha de 99 | não vende em loja | 19 | definitivo | — | ✅ |
| Fragmento mineral | `fragmento_mineral` | Material de criatura | comum | Cai de: Besouro de Basalto | encomenda de Bram | — | pilha de 99 | não vende em loja | 6 | definitivo | — | 🔗 só vender e encomenda |
| Glândula venenosa | `glandula_venenosa` | Material de criatura | incomum | Cai de: Gambá Mímico | encomenda de Lina | — | pilha de 99 | não vende em loja | 14 | definitivo | — | 🔗 só vender e encomenda |
| Pelagem do Pântano | `pelagem_pantano` | Material de criatura | incomum | Cai de: Gambá Mímico | encomenda de Tobias | — | pilha de 99 | não vende em loja | 12 | provisório | — | 🔗 só vender e encomenda |
| Cauda Mímica | `cauda_mimica` | Material de criatura | raro | Cai de: Gambá Mímico | encomenda de Tobias | — | pilha de 99 | não vende em loja | 30 | definitivo | — | 🔗 só vender e encomenda |
| Gelatina Venenosa | `gelatina_venenosa` | Material de criatura | incomum | Cai de: Slime Venenoso | encomenda de Lina | — | pilha de 99 | não vende em loja | 9 | provisório | — | 🔗 só vender e encomenda |

## 9.4 Consumível (20)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Poção de Vida | `pocao` | Consumível | incomum | Cai de: Voltrix, Voltriz, Múgo, Sir Towerfield; Receita; Loja: Marta, Lina; Missão: Remédio para os Feridos; Aventura nova começa com 2 | usar; encomenda de Aldren; presente preferido de Aldren | cura 40% da vida | pilha de 99 | 65 em Marta, Lina | 25 | definitivo | 2× Erva medicinal, 1× Água, 1× Frasco de barro (à mão/Fogueira) | ✅ |
| Elixir Elemental | `elixir` | Consumível | raro | Cai de: Voltrix, Voltriz, Múgo, Sir Towerfield; Loja: Marta, Lina; Aventura nova começa com 1 | usar | +30% de dano elemental por 20 s | pilha de 99 | 160 em Marta, Lina | 60 | definitivo | — | ✅ |
| Curativo | `curativo` | Consumível | comum | Receita; Loja: Marta, Lina | usar; encomenda de Tobias; presente preferido de Tobias | cura 30% da vida em 8 s | pilha de 99 | 25 em Marta, Lina | 10 | definitivo | 2× Folha, 1× Erva medicinal (à mão) | ✅ |
| Carne assada | `carne_assada` | Consumível | comum | Receita; Loja: Marta; Missão: Um Novo Começo | usar; presente preferido de Tobias | cura 20% da vida | pilha de 99 | 22 em Marta | 8 | definitivo | 1× Carne crua (Fogueira/Cozinha) | ✅ |
| Peixe Assado | `peixe_assado` | Consumível | comum | Receita | usar | cura 15% da vida | pilha de 99 | não vende em loja | 5 | definitivo | 1× peixe comum à escolha (Fogueira/Cozinha) | ✅ |
| Pão | `pao` | Consumível | comum | Receita | usar; ingrediente de Pão com Mel; encomenda de Otto | +5% de vida máxima, 10 min | pilha de 99 | não vende em loja | 9 | definitivo | 1× Farinha, 1× Água (Cozinha) | ✅ |
| Sopa de Legumes | `sopa_legumes` | Consumível | comum | Receita | usar; encomenda de Aldren | +10% de vida máxima, 10 min | pilha de 99 | não vende em loja | 11 | definitivo | 1× Cenoura, 1× Batata, 1× Água (Cozinha) | ✅ |
| Espetinho | `espetinho` | Consumível | comum | Receita | usar; encomenda de Bram | +8% de ataque, 10 min | pilha de 99 | não vende em loja | 12 | definitivo | 1× Carne crua, 1× Cogumelo (Fogueira/Cozinha) | ✅ |
| Salada | `salada` | Consumível | comum | Receita | usar; encomenda de Lina | +8% de velocidade, 10 min | pilha de 99 | não vende em loja | 9 | definitivo | 1× Tomate, 1× Cenoura (Cozinha) | ✅ |
| Ensopado de Peixe | `ensopado_peixe` | Consumível | incomum | Receita | usar; encomenda de Nilo | +8% de velocidade de ataque, 10 min | pilha de 99 | não vende em loja | 13 | definitivo | 1× peixe à escolha, 1× Batata, 1× Água (Cozinha) | ✅ |
| Torta de Abóbora | `torta_abobora` | Consumível | incomum | Receita | usar; encomenda de Mãe | +12% de vida máxima, 10 min | pilha de 99 | não vende em loja | 30 | definitivo | 1× Abóbora, 1× Farinha (Cozinha) | ✅ |
| Suco de Morango | `suco_morango` | Consumível | incomum | Receita | usar; encomenda de Marta | +10% de Elementaria, 10 min | pilha de 99 | não vende em loja | 13 | definitivo | 2× Morango, 1× Água (Cozinha) | ✅ |
| Banquete do Caçador | `banquete_cacador` | Consumível | raro | Receita | usar; encomenda de Tobias | +10% de ataque e +5% de vida máxima, 10 min | pilha de 99 | não vende em loja | 32 | definitivo | 1× Carne crua, 1× Milho, 1× Batata, 1× Cogumelo (Cozinha) | ✅ |
| Poção de Estamina | `pocao_estamina` | Consumível | incomum | Receita; Loja: Lina | usar | +40% da estamina | pilha de 99 | 65 em Lina | 25 | provisório | 2× Erva medicinal, 1× Fruta, 1× Água, 1× Frasco de barro (Mesa de Alquimia) | ✅ |
| Suco de Frutas | `suco_frutas` | Consumível | comum | Receita; Loja: Marta | usar | +20% de regeneração de estamina, 10 min | pilha de 99 | 40 em Marta | 15 | provisório | 3× Fruta, 1× Água (Cozinha) | ✅ |
| Batata Assada | `batata_assada` | Consumível | comum | Receita; Loja: Marta | usar | +15 de estamina máxima, 10 min | pilha de 99 | 16 em Marta | 6 | provisório | 1× Batata (Fogueira/Cozinha) | ✅ |
| Pão com Mel | `pao_mel` | Consumível | incomum | Receita; Loja: Marta | usar | −15% de gasto ao correr, 10 min | pilha de 99 | 55 em Marta | 22 | provisório | 1× Pão, 1× Mel (Cozinha) | ✅ |
| Ensopado Energético | `ensopado_energetico` | Consumível | incomum | Receita; Loja: Marta | usar | +25 de estamina máxima, 10 min | pilha de 99 | 80 em Marta | 30 | provisório | 1× Carne crua, 1× Batata, 1× Cenoura, 1× Água (Cozinha) | ✅ |
| Tônico Revigorante | `tonico_revigorante` | Consumível | raro | Receita; Loja: Lina | usar | estamina cheia e fim da exaustão | pilha de 99 | 170 em Lina | 65 | provisório | 3× Erva medicinal, 2× Mel, 1× Cogumelo, 1× Água, 1× Frasco de barro (Mesa de Alquimia) | ✅ |
| Antídoto | `antidoto` | Consumível | comum | Receita; Loja: Lina | usar | remove o veneno e protege por 3 s | pilha de 99 | 50 em Lina | 20 | provisório | 2× Erva medicinal, 1× Cogumelo, 1× Água, 1× Frasco de barro (Mesa de Alquimia) | ✅ |

## 9.5 Ferramenta (10)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Machado de Pedra | `machado_pedra` | Ferramenta | comum | Receita; Loja: Bram, Otto | cortar árvores | 3 golpes por árvore | único | 35 em Bram, Otto | 10 | definitivo | 2× Galho, 2× Pedra, 1× Corda (à mão/Bancada) | ✅ |
| Picareta de Pedra | `picareta_pedra` | Ferramenta | comum | Receita; Loja: Bram | minerar rochas, carvão, ferro e cristais | 3 a 5 golpes por rocha | único | 35 em Bram | 10 | definitivo | 2× Galho, 3× Pedra, 1× Corda (à mão/Bancada) | ✅ |
| Faca de Pedra | `faca_pedra` | Ferramenta | comum | Receita; Loja: Tobias | colher plantas mais depressa | colhe plantas 35% mais rápido | único | 28 em Tobias | 8 | definitivo | 1× Galho, 1× Sílex, 1× Corda (à mão/Bancada) | ✅ |
| Enxada de Pedra | `enxada_pedra` | Ferramenta | comum | Receita | preparar canteiros | prepara canteiros | único | não vende em loja | 10 | definitivo | 2× Galho, 2× Pedra, 1× Corda (à mão/Bancada) | ✅ |
| Regador de Madeira | `regador_madeira` | Ferramenta | comum | Receita | regar canteiros | 12 regas por carga | único | não vende em loja | 15 | definitivo | 3× Madeira, 1× Resina, 1× Corda (à mão/Bancada) | ✅ |
| Foice Primitiva | `foice_primitiva` | Ferramenta | incomum | Receita | colher em área | colhe até 9 canteiros vizinhos | único | não vende em loja | 14 | definitivo | 2× Galho, 2× Sílex, 1× Corda (à mão/Bancada) | ✅ |
| Picareta de Sílex | `picareta_silex` | Ferramenta | incomum | Receita; Loja: Bram | minerar rochas, carvão, ferro e cristais | 1 golpe a menos, bate 23% mais rápido | único | 95 em Bram | 30 | definitivo | 2× Galho, 3× Sílex, 2× Corda (à mão/Bancada) | ✅ |
| Vara Improvisada | `vara_pesca` | Ferramenta | comum | Receita; Loja: Nilo; Missão: À Beira do Lago | pescar | força 1, alcance 7 m | único | 120 em Nilo | não pode vender | definitivo | 2× Galho, 2× Corda (à mão/Bancada) | ✅ |
| Vara de Madeira Tratada | `vara_tratada` | Ferramenta | incomum | Receita; Loja: Nilo | pescar | força 1,22, alcance 8 m, +20% de sorte | único | 210 em Nilo | 45 | definitivo | 3× Madeira tratada, 2× Corda, 1× Resina (Bancada) | ✅ |
| Vara Reforçada | `vara_reforcada` | Ferramenta | raro | Receita; Loja: Nilo | pescar | força 1,5, alcance 9 m, +45% de sorte | único | 330 em Nilo | 70 | definitivo | 2× Madeira tratada, 1× Lingote de ferro, 2× Tendão (Bancada) | ✅ |

## 9.6 Peixe (8)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Barrigudinho | `barrigudinho` | Peixe | comum | Pesca | ingrediente de Peixe Assado, Ensopado de Peixe; encomenda de Nilo | — | pilha de 99 | não vende em loja | 3 | definitivo | — | ✅ |
| Carpa Dourada | `carpa_dourada` | Peixe | comum | Pesca | ingrediente de Peixe Assado, Ensopado de Peixe; encomenda de Nilo | — | pilha de 99 | não vende em loja | 6 | definitivo | — | ✅ |
| Truta Azul | `truta_azul` | Peixe | comum | Pesca | ingrediente de Peixe Assado, Ensopado de Peixe; encomenda de Marta | — | pilha de 99 | não vende em loja | 7 | definitivo | — | ✅ |
| Bagre Barbudo | `bagre_barbudo` | Peixe | incomum | Pesca | ingrediente de Ensopado de Peixe; encomenda de Nilo | — | pilha de 99 | não vende em loja | 14 | definitivo | — | ✅ |
| Piranha do Brejo | `piranha_brejo` | Peixe | incomum | Pesca | ingrediente de Ensopado de Peixe; encomenda de Tobias | — | pilha de 99 | não vende em loja | 15 | definitivo | — | ✅ |
| Peixe-Lanterna | `peixe_lanterna` | Peixe | raro | Pesca | ingrediente de Ensopado de Peixe | — | pilha de 99 | não vende em loja | 35 | definitivo | — | ✅ |
| Enguia Voltaica | `enguia_voltaica` | Peixe | raro | Pesca | ingrediente de Ensopado de Peixe | — | pilha de 99 | não vende em loja | 45 | definitivo | — | ⚠️ depende de clima escolhido à mão |
| Rei do Lago | `rei_lago` | Peixe | lendário | Pesca | ingrediente de Ensopado de Peixe | — | pilha de 99 | não vende em loja | 180 | definitivo | — | ⚠️ depende de clima escolhido à mão |

## 9.7 Arma (17)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Manopla com Espinhos | `arma_manopla` | Arma | incomum | Loja: Bram | equipar | Sequência de socos (seção 6) | único | 450 em Bram | 160 | definitivo | — | ✅ |
| Espada com Lâmina Larga | `arma_espada` | Arma | comum | Loja: Bram | equipar | Corte amplo (seção 6) | único | 420 em Bram | 150 | definitivo | — | ✅ |
| Pistola | `arma_pistola` | Arma | incomum | Loja: Bram | equipar | Disparo rápido (seção 6) | único | 620 em Bram | 220 | definitivo | — | ✅ |
| Besta | `arma_besta` | Arma | incomum | Loja: Tobias | equipar | Virote (seção 6) | único | 620 em Tobias | 220 | definitivo | — | ✅ |
| Lança | `arma_lanca` | Arma | incomum | Loja: Bram | equipar | Estocada (seção 6) | único | 480 em Bram | 170 | definitivo | — | ✅ |
| Duas Adagas | `arma_adagas` | Arma | incomum | Loja: Bram | equipar | Cortes rápidos (seção 6) | único | 450 em Bram | 160 | definitivo | — | ✅ |
| Presas da Tempestade | `arma_presas` | Arma | lendário | Prêmio da 1ª vitória contra a Voltriz | equipar | Garras de raio (seção 6) | único | não vende em loja | não pode vender | definitivo | — | ✅ |
| Espada de Madeira | `arma_espada_madeira` | Arma | comum | Escolha da primeira arma; Receita; Loja: Otto | equipar | Sequência de cortes (seção 6) | único | 60 em Otto | 18 | definitivo | 3× Madeira, 1× Corda (Bancada) | ✅ |
| Adagas de Madeira | `arma_adagas_madeira` | Arma | comum | Escolha da primeira arma; Receita; Loja: Tobias | equipar | Cortes alternados (seção 6) | único | 50 em Tobias | 15 | definitivo | 2× Madeira, 1× Corda (Bancada) | ✅ |
| Arco de Madeira | `arma_arco_madeira` | Arma | comum | Escolha da primeira arma; Receita; Loja: Tobias | equipar | Tiro de arco (seção 6) | único | 65 em Tobias | 20 | definitivo | 2× Madeira, 2× Corda (Bancada) | ✅ |
| Manoplas de Madeira | `arma_manopla_madeira` | Arma | comum | Escolha da primeira arma; Receita; Loja: Otto | equipar | Sequência de socos (seção 6) | único | 60 em Otto | 18 | definitivo | 3× Madeira, 2× Corda (Bancada) | ✅ |
| Katana | `arma_katana` | Arma | incomum | **nenhuma na Aventura** | equipar | Sequência do Samurai (seção 6) | único | não vende em loja | não pode vender | definitivo | — | 🧪 sem obtenção na Aventura |
| Foice de Combate | `arma_foice_combate` | Arma | incomum | **nenhuma na Aventura** | equipar | Dança da Ceifa (seção 6) | único | não vende em loja | não pode vender | definitivo | — | 🧪 sem obtenção na Aventura |
| Manoplas de Slime | `arma_manopla_slime` | Arma | raro | Receita | equipar | Sequência de socos (seção 6) | único | não vende em loja | 120 | provisório | 12× Gelatina de Slime, 1× Núcleo de Slime, 2× Couro (Bancada) | ✅ |
| Adagas Lupinas | `arma_adagas_lupinas` | Arma | raro | Receita | equipar | Cortes rápidos (seção 6) | único | não vende em loja | 150 | provisório | 6× Presa, 3× Lingote de ferro, 2× Couro (Bigorna) | ✅ |
| Manoplas de Basalto | `arma_manopla_basalto` | Arma | épico | Receita | equipar | Sequência de socos (seção 6) | único | não vende em loja | 330 | provisório | 8× Carapaça de Basalto, 2× Chifre resistente, 4× Lingote de ferro (Bigorna) | ✅ |
| Arco Silvestre | `arma_arco_silvestre` | Arma | raro | Receita | equipar | Tiro de arco (seção 6) | único | não vende em loja | 180 | provisório | 5× Madeira tratada, 6× Fibra resistente, 2× Tendão (Bancada) | ✅ |

## 9.8 Armadura (7)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Armadura de Ferro Lisa | `armadura_1` | Armadura | comum | Loja: Bram | equipar | 40% de defesa | único | 580 em Bram | 200 | definitivo | — | ✅ |
| Vanguarda do Cristal do Vazio | `armadura_2` | Armadura | épico | **nenhuma na Aventura** | equipar | 40% de defesa | único | não vende em loja | não pode vender | definitivo | — | ⚠️ sem obtenção em aventura nova |
| Armadura Sentinela de Slime | `armadura_3` | Armadura | raro | Receita | equipar | 20% de defesa | único | não vende em loja | não pode vender | definitivo | 20× Gelatina de Slime, 1× Núcleo de Slime, 3× Tecido (Bancada) | ✅ |
| Armadura do Lobo | `armadura_4` | Armadura | raro | Receita | equipar | 15% de defesa | único | não vende em loja | 200 | provisório | 12× Pelagem de Lobo, 6× Couro, 4× Corda (Bancada) | ✅ |
| Armadura do Morcego da Tempestade | `armadura_5` | Armadura | épico | Receita | equipar | 20% de defesa | único | não vende em loja | 380 | provisório | 15× Escama de Voltrix, 6× Membrana de Morcego, 1× Núcleo de Tempestade (Bigorna) | ✅ |
| Armadura do Besouro de Basalto | `armadura_6` | Armadura | épico | Receita | equipar | 45% de defesa | único | não vende em loja | 480 | provisório | 15× Carapaça de Basalto, 6× Lingote de ferro, 4× Couro (Bigorna) | ✅ |
| Armadura da Mata | `armadura_7` | Armadura | raro | Receita | equipar | 15% de defesa | único | não vende em loja | 220 | provisório | 12× Pelagem vegetal, 8× Fibra resistente, 3× Tecido (Bancada) | ✅ |

## 9.9 Runa (6)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lâmina Afiada | `runa_lamina` | Runa | raro | Receita | equipar | +15% ATK | único | não vende em loja | 55 | provisório | 4× Escama de Voltrix (à mão) | ✅ |
| Botas Leves | `runa_botas` | Runa | raro | Receita | equipar | +10% Vel. Mov | único | não vende em loja | 55 | provisório | 4× Escama de Voltrix (à mão) | ✅ |
| Núcleo Voltaico | `runa_voltaico` | Runa | épico | Receita | equipar | +20% Elementaria | único | não vende em loja | 200 | provisório | 3× Escama de Voltrix, 1× Núcleo de Tempestade (à mão) | ✅ |
| Vigor | `runa_vigor` | Runa | raro | Receita | equipar | +100 HP | único | não vende em loja | 70 | provisório | 5× Escama de Voltrix (à mão) | ✅ |
| Pulso Rápido | `runa_pulso` | Runa | raro | Receita | equipar | +10% Vel. de ATK | único | não vende em loja | 80 | provisório | 6× Escama de Voltrix (à mão) | ✅ |
| Olho da Tempestade | `runa_olho` | Runa | épico | Receita | equipar | +10% Crítico Elemental | único | não vende em loja | 320 | provisório | 2× Núcleo de Tempestade (à mão) | ✅ |

## 9.10 Item-chave (1)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sela de Montaria | `sela` | Item-chave | lendário | Achada na Passagem Secreta | **nenhuma ainda** | — | único | não vende em loja | não pode vender | definitivo | — | 🔴 obtida, mas sem função |

## 9.11 Consumíveis medidos em uso (23)

| Item | Efeito medido | Duração | Recarga (grupo) | Usar de novo em seguida | Gastou | Estado |
|---|---|---|---|---|---|---|
| Poção de Vida | +200 de vida | na hora | 15 s (Poção de Vida) | Recarga: 15 s | 1 de 2 | ✅ G |
| Elixir Elemental | dano elemental ×1,3 (635 → 826) | 20 s | 30 s (Elixir) | Recarga: 30 s | 1 de 2 | ✅ G |
| Fruta | +15 de estamina | na hora | 10 s (Alimento) | Recarga: 10 s | 1 de 2 | ✅ G |
| Água | +10 de estamina | na hora | 10 s (Alimento) | Recarga: 10 s | 1 de 2 | ✅ G |
| Mel | +25 de estamina | na hora | 10 s (Alimento) | Recarga: 10 s | 1 de 2 | ✅ G |
| Curativo | cura aos poucos em 8 s | 8 s | 8 s (Curativo) | liberado quando os 8 s acabam | 1 de 2 | ✅ G |
| Carne assada | +100 de vida | na hora | 10 s (Alimento) | Recarga: 10 s | 1 de 2 | ✅ G |
| Peixe Assado | +75 de vida | na hora | 10 s (Alimento) | Recarga: 10 s | 1 de 2 | ✅ G |
| Pão | vida máxima 500 → 525 | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Sopa de Legumes | vida máxima 500 → 550 | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Espetinho | ataque 1 → 1,08 | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Salada | velocidade 1 → 1,08 | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Ensopado de Peixe | velocidade de ataque 1 → 1,08 | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Torta de Abóbora | vida máxima 500 → 560 | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Suco de Morango | Elementaria 1 → 1,1 | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Banquete do Caçador | ataque 1 → 1,1; vida máxima 500 → 525 | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Poção de Estamina | +40 de estamina | na hora | 12 s (Estamina) | Recarga: 12 s | 1 de 2 | ✅ G |
| Suco de Frutas | +20% de regeneração de estamina | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Batata Assada | +15 de estamina máxima | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Pão com Mel | −15% de gasto ao correr | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Ensopado Energético | +25 de estamina máxima | 10 min | sem recarga | Já está ativo | 1 de 2 | ✅ G |
| Tônico Revigorante | +80 de estamina | na hora | 60 s (própria) | Recarga: 60 s | 1 de 2 | ✅ G |
| Antídoto | 2 acúmulos de veneno → 0 | na hora | 10 s (Antídoto) | Recarga: 10 s | 1 de 2 | ✅ G |

## 9.12 Itens com alguma pendência

| Situação | Itens | Estado |
|---|---|---|
| Sem forma de obter na Aventura | Katana, Foice de Combate | 🧪 |
| Sem forma de obter em aventura nova | Vanguarda do Cristal do Vazio (a auditoria interna do jogo não acusa) | ⚠️ |
| Origem declarada que não existe | Osso ("Ossadas e baús") | ⚠️ |
| Sem função nenhuma | Sela de Montaria | 🔴 |
| Só servem para vender | Presa Sônica, Membrana da Tempestade | 🔗 |
| Só vender, presentear ou encomenda | Cola, Pena, Osso, Fragmento mineral, Glândula venenosa, Pelagem do Pântano, Cauda Mímica, Gelatina Venenosa | 🔗 |
| Uso único | Cristal bruto: só aprimora a Pistola | 🔗 |
| Só com loja ou missão, nunca no mundo | Osso; Tomate, Milho, Abóbora e Morango (a 1ª semente vem de Lina, de Marta ou da missão da horta) | ✅ não é erro |
| Sem ícone | nenhum | ✅ |
| Ícone provisório (36) | Poção de Estamina, Suco de Frutas, Batata Assada, Pão com Mel, Ensopado Energético, Tônico Revigorante, Antídoto, Semente de Cenoura, Semente de Trigo, Semente de Batata, Semente de Tomate, Semente de Milho, Semente de Abóbora, Semente de Morango, Semente de Erva Medicinal, Membrana de Morcego, Membrana da Tempestade, Gelatina de Slime, Pelagem de Lobo, Pelagem vegetal, Pelagem do Pântano, Gelatina Venenosa, Manoplas de Slime, Adagas Lupinas, Manoplas de Basalto, Arco Silvestre, Armadura do Lobo, Armadura do Morcego da Tempestade, Armadura do Besouro de Basalto, Armadura da Mata, Lâmina Afiada, Botas Leves, Núcleo Voltaico, Vigor, Pulso Rápido, Olho da Tempestade | 🟡 |

## 9.13 De onde vêm os recursos

| Origem | Localização (fontes por região) | Total | Ao alcance antes das névoas | Ferramenta | Tempo medido | Quantidade | Chance | Regeneração | Utilização (exemplos) | Estado |
|---|---|---|---|---|---|---|---|---|---|---|
| Galho no chão | Mata Fechada 252, Vila de Amora 35, Arena das Brumas 10, Ninho da Tempestade 4 | 301 | 227 | nenhuma | 0,33 s | Galho 1 a 2 | Galho 100% | 2 min | Machado de Pedra; Enxada de Pedra; Foice Primitiva | ✅ G |
| Pedrinhas no chão | Mata Fechada 138, Vila de Amora 27, Arena das Brumas 12, Ninho da Tempestade 4, Ravina do Basalto 2 | 183 | 131 | nenhuma | 0,33 s | Pedra 1 a 2 | Pedra 100% | 2 min | Machado de Pedra; Enxada de Pedra; Picareta de Pedra | ✅ G |
| Capim alto | Mata Fechada 349, Vila de Amora 68, Arena das Brumas 11, Pântano Sombrio 10, Ninho da Tempestade 4 | 442 | 325 | nenhuma; Faca acelera | 0,6 s | Fibra vegetal 1 a 3, Semente 1 | Fibra vegetal 100%, Semente 30% | 3 min | Fertilizante Simples; Corda; Tecido | ✅ G |
| Arbusto | Mata Fechada 870, Pântano Sombrio 37, Vila de Amora 31 | 938 | 634 | nenhuma; Faca acelera | 0,6 s | Folha 1 a 3, Fruta 1, Semente 1 | Folha 100%, Fruta 25%, Semente 25% | 3 min | Fertilizante Simples; Curativo; Suco de Frutas; Poção de Estamina | ✅ G |
| Arbusto com frutas | Mata Fechada 471, Vila de Amora 21, Pântano Sombrio 20 | 512 | 332 | nenhuma | 0,87 s | Fruta 1 a 3, Semente 1 | Fruta 100%, Semente 30% | 5 min | Suco de Frutas; Poção de Estamina | ✅ G |
| Flor | Mata Fechada 212, Vila de Amora 43 | 255 | 197 | nenhuma | 0,77 s | Semente 1 a 2 | Semente 100% | 5 min | ver 9.1 | ✅ G |
| Erva medicinal | Mata Fechada 165, Vila de Amora 20, Pântano Sombrio 8, Ninho da Tempestade 4 | 197 | 134 | nenhuma; Faca acelera | 0,6 s | Erva medicinal 1 a 2 | Erva medicinal 100% | 5 min | Curativo; Poção de Vida; Poção de Estamina | ✅ G |
| Cogumelo | Mata Fechada 468, Pântano Sombrio 77 | 545 | 294 | nenhuma | 0,77 s | Cogumelo 1 a 2 | Cogumelo 100% | 5 min | Espetinho; Banquete do Caçador; Tônico Revigorante | ✅ G |
| Monte de argila | Pântano Sombrio 66, Mata Fechada 26, Vila de Amora 8 | 100 | 14 | nenhuma | 1,07 s | Argila 1 a 3 | Argila 100% | 5 min | Frasco de barro | ✅ G |
| Sílex solto | Mata Fechada 19, Ninho da Tempestade 8, Vila de Amora 4 | 31 | 21 | nenhuma | 0,54 s | Sílex 1 a 2 | Sílex 100% | 10 min | Foice Primitiva; Picareta de Sílex; Faca de Pedra | ✅ G |
| Nascente, poça, rio, lago e poço | Pântano Sombrio 39, Vila de Amora 23, Mata Fechada 13 | 75 | 26 | nenhuma | 0,91 s | Água 1 a 2 | Água 100% | nunca acaba | Massa de Farinha; Pão; Sopa de Legumes | ✅ G |
| Árvore marcada | Mata Fechada 2373, Pântano Sombrio 72, Vila de Amora 49 | 2494 | 1608 | Machado (obrigatório), 3 golpes | 2,15 s | Madeira 3 a 6, Galho 1 a 3, Resina 1 | Madeira 100%, Galho 100%, Resina 20% | 10 min | Regador de Madeira; Tábua; Madeira tratada; Machado de Pedra; Enxada de Pedra; Foice Primitiva; Vara de Madeira Tratada; Cola | ✅ G |
| Rocha | Mata Fechada 417, Pântano Sombrio 14, Vila de Amora 5 | 436 | 233 | Picareta (obrigatória), 3 golpes | 2,28 s | Pedra 3 a 5, Sílex 1 | Pedra 100%, Sílex 20% | 10 min | Machado de Pedra; Enxada de Pedra; Picareta de Pedra; Foice Primitiva; Picareta de Sílex; Faca de Pedra | ✅ G |
| Veio de carvão | Mata Fechada 9, Ravina do Basalto 5 | 14 | 4 | Picareta (obrigatória), 3 golpes | 2,28 s | Carvão 2 a 4 | Carvão 100% | 20 min | Lingote de ferro | ✅ G |
| Rocha de ferro | Mata Fechada 6, Ravina do Basalto 3 | 9 | 1 | Picareta (obrigatória), 4 golpes | 3,07 s | Minério de ferro 2 a 4 | Minério de ferro 100% | 20 min | Lingote de ferro | ✅ G |
| Veio pequeno de ferro | Mata Fechada 6 | 6 | 6 | Picareta (obrigatória), 3 golpes | 2,28 s | Minério de ferro 1 a 3 | Minério de ferro 100% | 20 min | Lingote de ferro | ✅ G |
| Cristal bruto | Ravina do Basalto 4, Mata Fechada 2 | 6 | 0 | Picareta (obrigatória), 5 golpes | 3,85 s | Cristal bruto 1 a 3 | Cristal bruto 100% | 40 min | ver 9.1 | ✅ G |

| Outras origens | Localização | Ferramenta | Quantidade | Chance | Regeneração | Estado |
|---|---|---|---|---|---|---|
| Colmeia | 3 na Mata Fechada: perto de (−61, 196), (178, 186) e (186, −120) | nenhuma | Mel 1 a 3 | 100% | 8 min de jogo; acorda 3 a 4 abelhas | ✅ G |
| Criaturas | ver seção 8 | arma | ver 8.3 | ver 8.3 | 2 a 15 min | ✅ G |
| Pesca | lago, riacho, 46 poças do Pântano, 6 nascentes | vara | 1 peixe | ver 9.15 | sem limite | ✅ G |
| Horta | Vila de Amora, 12 canteiros | enxada, regador | ver 9.14 | 100% | 1 a 4 dias | ✅ G |

## 9.14 Plantações (8)

| Planta | Semente | Tempo | Medido no verão | Colheita | Colheu no teste | Colheitas por pé | Estação favorável (+20%) | Sofre no inverno (−20%) | Estado |
|---|---|---|---|---|---|---|---|---|---|
| Cenoura | 6 AC (Marta, Lina) | 1 dia (8 min) | 1 dia | 2 a 4 | 4 | 1 | nenhuma | não | ✅ G |
| Trigo | 6 AC (Marta, Lina) | 2 dias (16 min) | 2 dias | 3 a 5 | 5 | 1 | outono | não | ✅ G |
| Batata | 7 AC (Marta, Lina) | 2 dias (16 min) | 2 dias | 2 a 4 | 4 | 1 | nenhuma | não | ✅ G |
| Tomate | 10 AC (Marta, Lina) | 2 dias (16 min) | 1,7 dias | 3 a 5 | 4 | 3, a cada 1 dia | verão | sim | ✅ G |
| Milho | 9 AC (Marta, Lina) | 3 dias (24 min) | 2,5 dias | 2 a 4 | 2 | 1 | verão | sim | ✅ G |
| Abóbora | 13 AC (Lina) | 4 dias (32 min) | 4 dias | 1 a 2 | 2 | 1 | outono | sim | ✅ G |
| Morango | 14 AC (Lina) | 3 dias (24 min) | 3 dias | 3 a 5 | 5 | 3, a cada 1 dia | primavera | sim | ✅ G |
| Erva Medicinal | 7 AC (Lina) | 2 dias (16 min) | 2 dias | 2 a 3 | 3 | 1 | primavera | sim | ✅ G |

## 9.15 Peixes (8)

| Peixe | Raridade | Onde | Hora | Clima | Tamanho | Peso | Iscas preferidas | Maior chance (vara simples, sem isca) | Duração da disputa: vara simples / tratada / reforçada | Venda | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Barrigudinho | comum | Lago da Vila | a qualquer hora | qualquer clima | 6 a 16 cm | 0,05 a 0,3 kg | Massa de Farinha, Fruta | até 72% | 3,7 s / 3 s / 2,5 s | 3 | ✅ G |
| Carpa Dourada | comum | Lago da Vila | 5h30 às 18h30 | qualquer clima | 25 a 60 cm | 0,6 a 5 kg | Massa de Farinha, Fruta | até 50% | 4,5 s / 3,5 s / 2,8 s | 6 | ✅ G |
| Truta Azul | comum | Riacho da Vila | 5h30 às 11h30 | qualquer clima | 20 a 50 cm | 0,3 a 2,5 kg | Cogumelo, Massa de Farinha | até 100% | 4,8 s / 3,8 s / 3,3 s | 7 | ✅ G |
| Bagre Barbudo | incomum | Lago da Vila | 18h30 às 5h30 | qualquer clima | 35 a 90 cm | 1 a 9 kg | Carne crua, Massa de Farinha | até 31% | 6,3 s / 5 s / 3,9 s | 14 | ✅ G |
| Piranha do Brejo | incomum | Pântano Sombrio | a qualquer hora | qualquer clima | 15 a 35 cm | 0,3 a 1,8 kg | Carne crua | até 100% | 7 s / 5,3 s / 4,3 s | 15 | ✅ G |
| Peixe-Lanterna | raro | Pântano Sombrio | 18h30 às 5h30 | qualquer clima | 18 a 45 cm | 0,4 a 3 kg | Cogumelo | até 28% | 11,7 s / 7,3 s / 5,1 s | 35 | ✅ G |
| Enguia Voltaica | raro | Pântano Sombrio, Nascentes da mata | a qualquer hora | tempestade | 50 a 140 cm | 1,2 a 8 kg | Carne crua, Cogumelo | até 100% | 14,3 s / 8,9 s / 6,1 s | 45 | ⚠️ só com clima escolhido à mão |
| Rei do Lago | lendário | Lago da Vila | 18h30 às 5h30 | chuva ou tempestade | 120 a 220 cm | 25 a 90 kg | Carne crua, Massa de Farinha | até 4% | 44,2 s / 20,9 s / 10 s | 180 | ⚠️ só com clima escolhido à mão |

---

# 10. Tabelas completas de receitas

## 10.1 Todas as receitas (61)

| Receita | Produto | Grupo | Ingredientes e quantidades | Estação | Desbloqueio | Tempo | Serviço pago (custo) | Estado |
|---|---|---|---|---|---|---|---|---|
| Machado de Pedra | Machado de Pedra | Ferramentas | 2× Galho, 2× Pedra, 1× Corda | à mão ou Bancada | juntar Galho, Pedra | 1,6 s | Bram, 8 AC | ✅ G |
| Enxada de Pedra | Enxada de Pedra | Ferramentas | 2× Galho, 2× Pedra, 1× Corda | à mão ou Bancada | juntar Galho, Pedra | 1,6 s | só pelo jogador | ✅ G |
| Regador de Madeira | Regador de Madeira | Ferramentas | 3× Madeira, 1× Resina, 1× Corda | à mão ou Bancada | juntar Madeira, Resina | 1,8 s | só pelo jogador | ✅ G |
| Foice Primitiva | Foice Primitiva | Ferramentas | 2× Galho, 2× Sílex, 1× Corda | à mão ou Bancada | juntar Galho, Sílex | 1,6 s | só pelo jogador | ✅ G |
| Fertilizante Simples | Fertilizante Simples | Materiais | 5× Folha, 2× Fibra vegetal | à mão ou Bancada | juntar Folha, Fibra vegetal | 1,2 s | só pelo jogador | ✅ G |
| Vara Improvisada | Vara Improvisada | Ferramentas | 2× Galho, 2× Corda | à mão ou Bancada | conhecida desde o início | 1,6 s | só pelo jogador | ✅ G |
| Vara de Madeira Tratada | Vara de Madeira Tratada | Ferramentas | 3× Madeira tratada, 2× Corda, 1× Resina | Bancada | juntar Madeira tratada | 2 s | só pelo jogador | ✅ G |
| Vara Reforçada | Vara Reforçada | Ferramentas | 2× Madeira tratada, 1× Lingote de ferro, 2× Tendão | Bancada | juntar Madeira tratada, Lingote de ferro | 2,4 s | só pelo jogador | ✅ G |
| Massa de Farinha | Massa de Farinha ×3 | Materiais | 1× Trigo, 1× Água | à mão ou Bancada | juntar Trigo | 0,8 s | só pelo jogador | ✅ G |
| Picareta de Sílex | Picareta de Sílex | Ferramentas | 2× Galho, 3× Sílex, 2× Corda | à mão ou Bancada | missão Ferramentas de Verdade (Bram) | 2 s | Bram, 15 AC | ✅ G |
| Picareta de Pedra | Picareta de Pedra | Ferramentas | 2× Galho, 3× Pedra, 1× Corda | à mão ou Bancada | juntar Galho, Pedra | 1,6 s | Bram, 8 AC | ✅ G |
| Faca de Pedra | Faca de Pedra | Ferramentas | 1× Galho, 1× Sílex, 1× Corda | à mão ou Bancada | juntar Galho, Pedra | 1,2 s | Tobias, 6 AC | ✅ G |
| Corda | Corda | Materiais | 3× Fibra vegetal | à mão | juntar Fibra vegetal | 0,8 s | Otto, 2 AC | ✅ G |
| Tábua | Tábua | Materiais | 2× Madeira | Bancada | juntar Madeira | 1 s | Otto, 4 AC | ✅ G |
| Tecido | Tecido | Materiais | 5× Fibra vegetal | Bancada | juntar Corda | 1,2 s | Marta, 4 AC | ✅ G |
| Couro | Couro | Materiais | 2× Pele | Bancada | juntar Pele | 1,4 s | Tobias, 8 AC | ✅ G |
| Cola | Cola | Materiais | 2× Resina | à mão ou Fogueira | juntar Resina | 1 s | Otto, 5 AC | ✅ G |
| Madeira tratada | Madeira tratada | Materiais | 2× Madeira, 1× Resina | Bancada | juntar Madeira, Resina | 1,4 s | Otto, 7 AC | ✅ G |
| Carvão | Carvão | Materiais | 2× Madeira | Fogueira ou Fornalha | juntar Madeira | 1,4 s | Bram, 3 AC | ✅ G |
| Lingote de ferro | Lingote de ferro | Materiais | 3× Minério de ferro, 1× Carvão | Fornalha | juntar Minério de ferro | 2,4 s | Bram, 12 AC | ✅ G |
| Frasco de barro | Frasco de barro | Materiais | 2× Argila | Fogueira ou Fornalha | juntar Argila | 1,4 s | Lina, 4 AC | ✅ G |
| Curativo | Curativo | Consumíveis | 2× Folha, 1× Erva medicinal | à mão | juntar Folha, Erva medicinal | 0,8 s | Lina, 4 AC | ✅ G |
| Carne assada | Carne assada | Culinária | 1× Carne crua | Fogueira ou Cozinha | juntar Carne crua | 1,4 s | só pelo jogador | ✅ G |
| Farinha | Farinha | Culinária | 2× Trigo | Moinho | juntar Trigo | 0,5 s | só pelo jogador | ✅ G |
| Farinha à Mão | Farinha | Culinária | 2× Trigo | à mão | juntar Trigo | 3 s | só pelo jogador | ✅ G |
| Peixe Assado | Peixe Assado | Culinária | 1× peixe comum à escolha | Fogueira ou Cozinha | pescar um peixe comum | 1,4 s | só pelo jogador | ✅ G |
| Pão | Pão | Culinária | 1× Farinha, 1× Água | Cozinha | juntar Farinha | 1,8 s | só pelo jogador | ✅ G |
| Sopa de Legumes | Sopa de Legumes | Culinária | 1× Cenoura, 1× Batata, 1× Água | Cozinha | juntar Cenoura, Batata | 2 s | só pelo jogador | ✅ G |
| Espetinho | Espetinho | Culinária | 1× Carne crua, 1× Cogumelo | Fogueira ou Cozinha | juntar Carne crua, Cogumelo | 1,6 s | só pelo jogador | ✅ G |
| Salada | Salada | Culinária | 1× Tomate, 1× Cenoura | Cozinha | juntar Tomate, Cenoura | 1 s | só pelo jogador | ✅ G |
| Ensopado de Peixe | Ensopado de Peixe | Culinária | 1× peixe à escolha, 1× Batata, 1× Água | Cozinha | juntar Batata e pescar qualquer peixe | 2,2 s | só pelo jogador | ✅ G |
| Torta de Abóbora | Torta de Abóbora | Culinária | 1× Abóbora, 1× Farinha | Cozinha | juntar Abóbora, Farinha | 2,4 s | só pelo jogador | ✅ G |
| Suco de Morango | Suco de Morango | Culinária | 2× Morango, 1× Água | Cozinha | juntar Morango | 1 s | só pelo jogador | ✅ G |
| Banquete do Caçador | Banquete do Caçador | Culinária | 1× Carne crua, 1× Milho, 1× Batata, 1× Cogumelo | Cozinha | juntar Carne crua, Milho, Batata, Cogumelo | 2,8 s | só pelo jogador | ✅ G |
| Suco de Frutas | Suco de Frutas | Culinária | 3× Fruta, 1× Água | Cozinha | juntar Fruta, Água | 1 s | só pelo jogador | ✅ G |
| Batata Assada | Batata Assada | Culinária | 1× Batata | Fogueira ou Cozinha | juntar Batata | 1,4 s | só pelo jogador | ✅ G |
| Pão com Mel | Pão com Mel | Culinária | 1× Pão, 1× Mel | Cozinha | juntar Pão, Mel | 1 s | só pelo jogador | ✅ G |
| Ensopado Energético | Ensopado Energético | Culinária | 1× Carne crua, 1× Batata, 1× Cenoura, 1× Água | Cozinha | juntar Carne crua, Batata, Cenoura | 2,4 s | só pelo jogador | ✅ G |
| Poção de Vida | Poção de Vida | Consumíveis | 2× Erva medicinal, 1× Água, 1× Frasco de barro | à mão ou Fogueira | juntar Erva medicinal, Água | 1,4 s | Lina, 9 AC | ✅ G |
| Poção de Estamina | Poção de Estamina | Consumíveis | 2× Erva medicinal, 1× Fruta, 1× Água, 1× Frasco de barro | Mesa de Alquimia | juntar Erva medicinal, Fruta | 1,6 s | só pelo jogador | ✅ G |
| Tônico Revigorante | Tônico Revigorante | Consumíveis | 3× Erva medicinal, 2× Mel, 1× Cogumelo, 1× Água, 1× Frasco de barro | Mesa de Alquimia | juntar Erva medicinal, Mel, Cogumelo | 2,4 s | só pelo jogador | ✅ G |
| Antídoto | Antídoto | Consumíveis | 2× Erva medicinal, 1× Cogumelo, 1× Água, 1× Frasco de barro | Mesa de Alquimia | juntar Erva medicinal, Cogumelo | 1,6 s | só pelo jogador | ✅ G |
| Espada de Madeira | Espada de Madeira | Armas | 3× Madeira, 1× Corda | Bancada | escolher a 1ª arma ou juntar Madeira, Corda | 2 s | Otto, 15 AC | ✅ G |
| Adagas de Madeira | Adagas de Madeira | Armas | 2× Madeira, 1× Corda | Bancada | escolher a 1ª arma ou juntar Madeira, Corda | 2 s | Tobias, 12 AC | ✅ G |
| Arco de Madeira | Arco de Madeira | Armas | 2× Madeira, 2× Corda | Bancada | escolher a 1ª arma ou juntar Madeira, Corda | 2 s | Tobias, 15 AC | ✅ G |
| Manoplas de Madeira | Manoplas de Madeira | Armas | 3× Madeira, 2× Corda | Bancada | escolher a 1ª arma ou juntar Madeira, Corda | 2 s | Otto, 15 AC | ✅ G |
| Armadura Sentinela de Slime | Armadura Sentinela de Slime | Equip. de criatura | 20× Gelatina de Slime, 1× Núcleo de Slime, 3× Tecido | Bancada | ter todos os materiais | 5 s | Bram, 250 AC e −25% de material | ✅ G |
| Manoplas de Slime | Manoplas de Slime | Equip. de criatura | 12× Gelatina de Slime, 1× Núcleo de Slime, 2× Couro | Bancada | ter todos os materiais | 4 s | Bram, 150 AC e −25% de material | ✅ G |
| Armadura do Lobo | Armadura do Lobo | Equip. de criatura | 12× Pelagem de Lobo, 6× Couro, 4× Corda | Bancada | ter todos os materiais | 5 s | Bram, 350 AC e −25% de material | ✅ G |
| Adagas Lupinas | Adagas Lupinas | Equip. de criatura | 6× Presa, 3× Lingote de ferro, 2× Couro | Bigorna | ter todos os materiais | 4 s | Bram, 220 AC e −25% de material | ✅ G |
| Armadura da Mata | Armadura da Mata | Equip. de criatura | 12× Pelagem vegetal, 8× Fibra resistente, 3× Tecido | Bancada | ter todos os materiais | 5 s | Bram, 300 AC e −25% de material | ✅ G |
| Arco Silvestre | Arco Silvestre | Equip. de criatura | 5× Madeira tratada, 6× Fibra resistente, 2× Tendão | Bancada | ter todos os materiais | 4 s | Bram, 250 AC e −25% de material | ✅ G |
| Armadura do Morcego da Tempestade | Armadura do Morcego da Tempestade | Equip. de criatura | 15× Escama de Voltrix, 6× Membrana de Morcego, 1× Núcleo de Tempestade | Bigorna | ter todos os materiais, vencer a Voltriz | 6 s | Bram, 600 AC e −25% de material | ✅ G |
| Armadura do Besouro de Basalto | Armadura do Besouro de Basalto | Equip. de criatura | 15× Carapaça de Basalto, 6× Lingote de ferro, 4× Couro | Bigorna | ter todos os materiais, derrotar 1 Besouro | 6 s | Bram, 750 AC e −25% de material | ✅ G |
| Manoplas de Basalto | Manoplas de Basalto | Equip. de criatura | 8× Carapaça de Basalto, 2× Chifre resistente, 4× Lingote de ferro | Bigorna | ter todos os materiais | 5 s | Bram, 450 AC e −25% de material | ✅ G |
| Lâmina Afiada | Lâmina Afiada | Runas | 4× Escama de Voltrix | à mão | conhecida desde o início | na hora | só pelo jogador | ✅ G |
| Botas Leves | Botas Leves | Runas | 4× Escama de Voltrix | à mão | conhecida desde o início | na hora | só pelo jogador | ✅ G |
| Núcleo Voltaico | Núcleo Voltaico | Runas | 3× Escama de Voltrix, 1× Núcleo de Tempestade | à mão | conhecida desde o início | na hora | só pelo jogador | ✅ G |
| Vigor | Vigor | Runas | 5× Escama de Voltrix | à mão | conhecida desde o início | na hora | só pelo jogador | ✅ G |
| Pulso Rápido | Pulso Rápido | Runas | 6× Escama de Voltrix | à mão | conhecida desde o início | na hora | só pelo jogador | ✅ G |
| Olho da Tempestade | Olho da Tempestade | Runas | 2× Núcleo de Tempestade | à mão | conhecida desde o início | na hora | só pelo jogador | ✅ G |

## 10.2 Serviços pagos (28)

| Quem | Produto | Taxa | Material | Condição | Estado |
|---|---|---|---|---|---|
| Bram | Lingote de ferro | 12 AC | 3× Minério de ferro, 1× Carvão | nenhuma | ✅ |
| Bram | Carvão | 3 AC | 2× Madeira | nenhuma | ✅ |
| Bram | Machado de Pedra | 8 AC | 2× Galho, 2× Pedra, 1× Corda | nenhuma | ✅ |
| Bram | Picareta de Pedra | 8 AC | 2× Galho, 3× Pedra, 1× Corda | nenhuma | ✅ |
| Bram | Picareta de Sílex | 15 AC | 2× Galho, 3× Sílex, 2× Corda | missão Ferramentas de Verdade | ✅ |
| Bram | Armadura Sentinela de Slime | 250 AC | 20× Gelatina de Slime, 1× Núcleo de Slime, 3× Tecido (−25%) | receita descoberta | ✅ |
| Bram | Manoplas de Slime | 150 AC | 12× Gelatina de Slime, 1× Núcleo de Slime, 2× Couro (−25%) | receita descoberta | ✅ |
| Bram | Armadura do Lobo | 350 AC | 12× Pelagem de Lobo, 6× Couro, 4× Corda (−25%) | receita descoberta | ✅ |
| Bram | Adagas Lupinas | 220 AC | 6× Presa, 3× Lingote de ferro, 2× Couro (−25%) | receita descoberta | ✅ |
| Bram | Armadura do Morcego da Tempestade | 600 AC | 15× Escama de Voltrix, 6× Membrana de Morcego, 1× Núcleo de Tempestade (−25%) | receita descoberta | ✅ |
| Bram | Armadura do Besouro de Basalto | 750 AC | 15× Carapaça de Basalto, 6× Lingote de ferro, 4× Couro (−25%) | receita descoberta | ✅ |
| Bram | Manoplas de Basalto | 450 AC | 8× Carapaça de Basalto, 2× Chifre resistente, 4× Lingote de ferro (−25%) | receita descoberta | ✅ |
| Bram | Armadura da Mata | 300 AC | 12× Pelagem vegetal, 8× Fibra resistente, 3× Tecido (−25%) | receita descoberta | ✅ |
| Bram | Arco Silvestre | 250 AC | 5× Madeira tratada, 6× Fibra resistente, 2× Tendão (−25%) | receita descoberta | ✅ |
| Otto | Tábua | 4 AC | 2× Madeira | nenhuma | ✅ |
| Otto | Corda | 2 AC | 3× Fibra vegetal | nenhuma | ✅ |
| Otto | Madeira tratada | 7 AC | 2× Madeira, 1× Resina | nenhuma | ✅ |
| Otto | Cola | 5 AC | 2× Resina | nenhuma | ✅ |
| Otto | Espada de Madeira | 15 AC | 3× Madeira, 1× Corda | nenhuma | ✅ |
| Otto | Manoplas de Madeira | 15 AC | 3× Madeira, 2× Corda | nenhuma | ✅ |
| Lina | Curativo | 4 AC | 2× Folha, 1× Erva medicinal | nenhuma | ✅ |
| Lina | Poção de Vida | 9 AC | 2× Erva medicinal, 1× Água, 1× Frasco de barro | nenhuma | ✅ |
| Lina | Frasco de barro | 4 AC | 2× Argila | nenhuma | ✅ |
| Marta | Tecido | 4 AC | 5× Fibra vegetal | nenhuma | ✅ |
| Tobias | Couro | 8 AC | 2× Pele | nenhuma | ✅ |
| Tobias | Faca de Pedra | 6 AC | 1× Galho, 1× Sílex, 1× Corda | nenhuma | ✅ |
| Tobias | Arco de Madeira | 15 AC | 2× Madeira, 2× Corda | nenhuma | ✅ |
| Tobias | Adagas de Madeira | 12 AC | 2× Madeira, 1× Corda | nenhuma | ✅ |

O que cada comerciante vende (93 ofertas) está na [Parte 2](auditoria-parte-2-mundo-economia.md), seção 3.4; as 61 encomendas, na 3.7.

---

# 11. Missões e história

## 11.1 Etapas da história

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

## 11.2 Todas as missões (14)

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

Somadas, pagam 1.015 AC, uma vez por aventura. As encomendas do quadro da praça, 3 por dia, são missões que se repetem.

## 11.3 Sistema de missões

| Sistema de missões | Estado | Comportamento real | Prova |
|---|---|---|---|
| Diário | ✅ | principais, secundárias, disponíveis e concluídas | G |
| Quadro na tela | ⚠️ | até 3 missões acompanhadas. Sem nenhuma, congela na última concluída e cobre o minimapa | G+C |
| Seta e marcador | ✅ | segue a missão em foco, com distância; acompanha NPC andando | G |
| Marcas sobre os NPCs | ✅ | disponível, em andamento, pronta e principal | G |
| Missões automáticas no quadro | ⚠️ | não entram, por isso não há objetivo na tela depois do Pacto | G+C |
| Abandonar missão | 🔴 | não existe | C |
| Missão com escolha ou ramificação | 🔴 | não existe | C |

## 11.4 NPCs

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

## 11.5 Comerciantes

| Quem | Ofício | Itens à venda | Compra do jogador | Paga mais por | Construção que amplia a loja | Atende |
|---|---|---|---|---|---|---|
| Marta | Comerciante | 28 | quase tudo | nada | Barraca Comercial | 8h às 12,4h e 14h às 18,6h |
| Bram | Ferreiro | 15 | metais e minérios, partes minerais, ferramentas, armas, armaduras | metais e minérios, partes minerais (+25%) | Oficina do Ferreiro | 7,4h às 12h e 13,6h às 18,2h |
| Otto | Carpinteiro | 9 | madeira e construção, fibras de criatura, ferramentas | madeira e construção, fibras de criatura (+25%) | Celeiro | 8h às 12h e 13,8h às 18h |
| Lina | Herbalista | 21 | plantas, ingredientes de alquimia, remédios, alimentos | plantas, ingredientes de alquimia (+25%) | Barraca Comercial | 8,6h às 12,2h e 16h às 18,4h |
| Tobias | Caçador | 11 | caça, ingredientes de alquimia, partes minerais, fibras de criatura, armas | caça (+25%) | Celeiro | 4,4h às 9h e 9h às 11,6h e 13,4h às 17,4h |
| Nilo | Pescador | 9 | água e margem, plantas, diversos | água e margem (+25%) | Ponte Danificada | 5,4h às 12h e 13,8h às 19h |

## 11.6 Reconstrução da vila

| Construção | Material | O que libera |
|---|---|---|
| Cerca da Mãe | 5× Madeira | missão Um Novo Começo |
| Ponte Danificada | 10× Madeira, 3× Corda | loja completa do Nilo |
| Barraca Comercial | 8× Tábua | lojas completas de Marta e Lina |
| Oficina do Ferreiro | 15× Pedra, 5× Tábua | armas, armadura e cristal no Bram |
| Celeiro | 20× Madeira, 5× Corda | lojas completas de Otto e Tobias |
| Moinho | 15× Tábua, 5× Lingote de ferro | uso do Moinho |

As rotinas dos 16 habitantes, hora a hora, estão na [Parte 3](auditoria-parte-3-sistemas-tecnico.md), seção 1.4.

---

# 12. Regiões

## 12.1 Ficha de todas

| Região | Dimensões | Função | Criaturas | NPCs | Recursos | Construções | Missões | Chefes | Recompensas | Requisitos de acesso | Conteúdo ausente | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vila de Amora (vila inicial) | 153 × 154 m, 19.462 m² de terreno | base: casa, comércio, missões, horta, pesca | nenhuma hostil; no prólogo, invasores de roteiro | 16: Mãe, Bram, Otto, Lina, Tobias, Marta, Nilo, Aldren e 8 moradores; Bumblebear | Rocha 5, Arbusto 31, Árvore marcada 49, Arbusto com frutas 21, Flor 43, Pedrinhas no chão 27, Galho no chão 35, Capim alto 68, Erva medicinal 20, Sílex solto 4, Nascente, poça, rio, lago e poço 23, Monte de argila 8 | casa, 7 casas, oficina, serraria, celeiro, moinho, curral, poço, 3 bancas, quadro, 2 pontes, cais, quintal de treino | 9 missões de moradores, encomendas | nenhum | moedas, afinidade, receitas | nenhum | interior das 7 casas; os 8 moradores comuns só conversam | ✅ G |
| Casa do jogador | cerca de 10 × 8 m, dentro da vila | baú, cozinha, lareira, bancada | nenhuma | Mãe | horta ao lado | 1 cômodo com teto que some ao entrar | Um Novo Começo, Cuidando da Horta | nenhum | — | nenhum | dormir na cama; decoração | ✅ G |
| Arena das Brumas | 36 × 35 m, 1.228 m² de terreno | treino de combate e segundo ponto de fabricação | 3 bonecos de treino | nenhum | Pedrinhas no chão 12, Galho no chão 10, Capim alto 11 | bancada, fogueira, fornalha, pilares | nenhuma | nenhum | — | nenhum | motivo para voltar depois do começo | ✅ G |
| Mata Fechada | 445 × 487 m, 161.849 m² de terreno | exploração, caça, coleta | 11× Coelho, 7× Ave Silvestre, 4× Javali, 9× Veado, 12× Lobo da Floresta, 12× Slime Verde, 11× Abelha, 6× Primata-Moita, 4× Múgo, 4× Besouro de Basalto | Elementalista e Monge, na missão do Pacto | Rocha 417, Arbusto 870, Cogumelo 468, Árvore marcada 2373, Arbusto com frutas 471, Flor 212, Pedrinhas no chão 138, Galho no chão 252, Capim alto 349, Erva medicinal 165, Sílex solto 19, Rocha de ferro 6, Veio de carvão 9, Cristal bruto 2, Nascente, poça, rio, lago e poço 13, Monte de argila 26, Veio pequeno de ferro 6 | 3 colmeias, 6 nascentes, trilha, 2 névoas | Pegadas Estranhas, O Pacto Elemental, Através da Névoa | Elementalista Embriagado (luta de história) | materiais, XP | partes atrás das névoas 1 e 2 | — | ✅ G |
| Ninho da Tempestade | 35 × 35 m, 973 m² de terreno | primeiro chefe | 3× Voltrix, 2× Múgo | nenhum | Pedrinhas no chão 4, Galho no chão 4, Capim alto 4, Erva medicinal 4, Sílex solto 8 | clareira com marca da revanche | Faíscas na Mata | Voltriz e revanche | Presas da Tempestade, +15% de velocidade, +20% de ataque, 350 AC | nenhum | — | ✅ G |
| Vila dos Woodanyks | 45 × 45 m, 1.597 m² de terreno | abrir a névoa 1 pela exploração | nenhuma | **nenhum** | **nenhum** | 4 cabanas fechadas, 3 barracas | A Vila dos Woodanyks | nenhum | 100 AC da missão | nenhum | habitantes, lojas, diálogos, interior | 🟡 G |
| Aldeia da Guilda Primitiva | 31 × 31 m, 795 m² de terreno | nenhuma por enquanto | nenhuma | **nenhum** | **nenhum** | 5 totens, tendas, paliçada | nenhuma | nenhum | só a descoberta no mapa | achar a fenda no espinheiro, a oeste | tudo: NPCs, missões, lojas, chefe | 🔴 G |
| Clareira da Torre | 33 × 33 m, 889 m² de terreno | segundo chefe e checkpoint | Esqueletos invocados na luta | Sir Towerfield, depois de vencido | nenhum | torre viva, fogueira de cenário | O Guardião de Pedra | Sir Towerfield | 250 AC, itens, checkpoint, abre a névoa 2 | névoa 1 | revanche; conversa com o aliado | ✅ G |
| Ravina do Basalto | 39 × 69 m, 1.209 m² de terreno | mineração avançada | nenhuma: os 4 Besouros vivem em volta dela, em terreno contado como Mata | nenhum | Pedrinhas no chão 2, Rocha de ferro 3, Veio de carvão 5, Cristal bruto 4 | arena gravada no chão, câmara, 2 baús | nenhuma | **Golem de Basalto ausente** | minérios e cristal | névoas 1 e 2 | Golem, abertura dos baús, missão | 🟡 G |
| Pântano Sombrio | 116 × 128 m, 9.085 m² de terreno | caça e pesca avançadas | 6× Slime Venenoso, 3× Gambá Mímico | nenhum | Rocha 14, Arbusto 37, Cogumelo 77, Árvore marcada 72, Arbusto com frutas 20, Capim alto 10, Erva medicinal 8, Nascente, poça, rio, lago e poço 39, Monte de argila 66 | 46 poças que deixam o herói 28% mais lento | nenhuma | nenhum | materiais de veneno, peixes | névoas 1 e 2 | missão, chefe, uso dos materiais | 🟡 G |
| Passagem Secreta | gruta de cerca de 9 m, no leste do Pântano | segredo | nenhuma | nenhum | nenhum | pedestal, grades de raiz | nenhuma | nenhum | Sela de Montaria | névoas 1 e 2 e achar a entrada | montarias; nome próprio no mapa (aparece como Pântano Sombrio) | 🔗 G |
| Templo Elemental | 67 × 80 m, 1.982 m² de terreno | pacto e treinamento | Soldados de Pedra, só no treino | Monge do Vento, Monge da Pedra, Cabrito-Vespa | nenhum | pátio, arena, santuário, 4 plataformas, sinos | O Pacto Elemental | nenhum | pacto, mascote, Essência | missão do Pacto; depois, viagem pelos sinos | conteúdo depois do pacto | ✅ G |

## 12.2 Quanto dá para alcançar a pé

| Região | Névoas fechadas | Névoa 1 aberta | As duas abertas |
|---|---|---|---|
| Vila de Amora | 100% | 100% | 100% |
| Arena das Brumas | 100% | 100% | 100% |
| Mata Fechada | 63% | 78% | 100% |
| Ninho da Tempestade | 100% | 100% | 100% |
| Vila dos Woodanyks | 100% | 100% | 100% |
| Aldeia da Guilda Primitiva | 100% | 100% | 100% |
| Clareira da Torre | 0% | 100% | 100% |
| Ravina do Basalto | 0% | 0% | 100% |
| Pântano Sombrio | 0% | 1% | 100% |
| Templo Elemental | 0% | 0% | 0% |

O Templo é uma região separada, alcançada na garupa do Vespar ou pelos sinos. É intencional.

## 12.3 Problemas encontrados

| Tipo | O que foi visto | Estado | Prova |
|---|---|---|---|
| Regiões vazias | Aldeia da Guilda Primitiva (sem nada) e Vila dos Woodanyks (sem vida) | 🔴 | G |
| Arena sem dono | círculo do Golem, na Ravina, com 10 m de raio | 🔴 | G |
| Construções sem interação | 7 casas de moradores, celeiro, curral, poço (só enche o regador e dá água), 4 cabanas, 5 totens, tendas, fogueira da Torre | 🟡 | G+C |
| Interação que nunca se resolve | 2 baús da Ravina | 🔴 | G |
| Áreas inacessíveis | nenhuma relevante: sobram 14 m² de cantos isolados em 142 mil m² livres de obstáculo na mata | ✅ | G |
| Colisão: portas, cercas, móveis, paredes | sem travas nos trajetos testados: casa, quintal, praça, trilhas | ✅ | G |
| Colisão: dash e saltos | param antes de parede, névoa e espinheiro | ✅ | G+C |
| Criatura nascendo dentro de obstáculo | nenhuma nos 37 pontos | ✅ | G |
| Névoas | seguram andar, dash, salto, aves e abelhas; abrem com a missão certa | ✅ | G |
| Elite cedo demais | 1 dos 4 Besouros fica do lado de fora da névoa 2 | ⚠️ | G |

## 12.4 Ambiente

| Período | Horas do jogo | Duração real | O que muda |
|---|---|---|---|
| Manhã | 6h às 10h | 91 s | NPCs saem para trabalhar; Truta Azul morde |
| Dia | 10h às 16h | 136 s | lojas abertas; Lobos e Gambás em menor número, como de manhã |
| Entardecer | 16h às 19h30 | 95 s | grupos completos de Lobos e Gambás |
| Noite | 19h30 às 6h | 158 s | NPCs dormem; Bagre, Peixe-Lanterna e Rei do Lago; lanternas, vaga-lumes e halo do herói |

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

---

# 13. Recursos visuais

## 13.1 Arquivos do projeto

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

## 13.2 Gráficos e animação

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

## 13.3 Formas das armas por marco

| Linha | LV 1 | LV 5 | LV 10 | LV 15 | LV 20 | LV 25 | LV 30 |
|---|---|---|---|---|---|---|---|
| T1 (madeira, Lança, Besta, Pistola, Katana, Foice) | Madeira e corda | Madeira escura e bronze | Ferro rebitado | Aço polido | Aço escuro e cristal | Aço e ouro | Forma definitiva |
| T2 e Basalto | Original | Original com bronze | Original com ferro rebitado | Aço polido | Aço escuro e cristal | Aço e ouro | Forma definitiva |
| Manoplas de Slime | Gel leve | Gel e bronze | Gel e ferro | Gel denso e aço | Gel denso e núcleo | Gel e ouro | Forma definitiva |
| Presas da Tempestade | Original | Escamas | Serrilha | Cristais elétricos | Raios nas lâminas | Pontas energizadas | Asas da Voltriz |

## 13.4 Efeitos por marco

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

## 13.5 Situação da arte

| Tipo | Definitivo | Provisório ou ausente |
|---|---|---|
| Mascotes | 4 de 4 em GLB, com rosto animado | — |
| Animais de história | Vespar e Bombarus em GLB | Dragão em cilindro |
| Chefes | Sir Towerfield em 3D procedural | Voltriz em desenho 2D |
| Monstros | Voltrix em GLB; Esqueleto em 3D procedural | Múgo em 2D; 6 monstros da floresta e do pântano em cilindro |
| Animais da mata | — | 5 em cilindro |
| Pessoas | — | 21 em cilindro |
| Armaduras | Ferro Lisa (procedural), Vanguarda e Slime (GLB) | 4 procedurais provisórias |
| Armas | 13 procedurais definitivas | 4 procedurais provisórias |
| Corpo do herói | rig procedural e rig GLB, com expressões | rosto e cabelo personalizáveis: ausentes |
| Ícones | 100 desenhos definitivos | 36 provisórios |
| Cenário | vila, mata, ruínas, ravina, pântano, templo | interior das casas e cabanas: ausente |

---

# 14. Controles DEV

São **27 abas e 1.898 controles**; 1.894 funcionam e 4 têm defeito. Cada controle, com nome e tipo, está listado na [Parte 3](auditoria-parte-3-sistemas-tecnico.md), seção 4.2.

## 14.1 As 27 abas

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

## 14.2 O que a Central oferece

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

## 14.3 Sistemas que ainda não têm controle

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

## 14.4 Isolamento do Laboratório

| Ponto | Situação |
|---|---|
| Saves | separados; os do Laboratório têm o prefixo `lab:` |
| Preferências do aparelho | iguais nos dois, de propósito: som, HUD, teclas, luz da noite, quadros de animação |
| Artes e ícones de teste | valem para os dois, porque ficam no aparelho |
| Abas na Aventura | só Ícones, Diagnóstico e Salvar |
| Importar por cima da Aventura | pede confirmação e guarda uma cópia |
| Botão DEV | aparece sempre na Aventura, também para quem não é desenvolvedor |

---

# 15. Diagnóstico técnico

## 15.1 Tamanho e estrutura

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

## 15.2 Dependências

| Dependência | Origem | Se faltar | Estado |
|---|---|---|---|
| Three.js 0.170 | internet (jsdelivr, com unpkg de reserva) | o jogo não abre e explica o motivo na tela | ⚠️ G |
| GLTFLoader | `lib/`, junto do jogo | modelos viram as versões provisórias | ✅ C |
| Fontes Alegreya Sans e Grenze | Google Fonts | usa a fonte do aparelho | ✅ C |
| Arquivos de `assets/` | junto do jogo | testado sem nenhum: o jogo abre com as versões provisórias | ✅ G |

## 15.3 Desempenho medido

Sem FPS, de propósito: o ambiente de teste não tem placa de vídeo.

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

## 15.4 Saves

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

## 15.5 Telas

Simuladas no navegador, não em aparelho.

| Tela | Fora da tela | Sobreposição | Estado |
|---|---|---|---|
| Celular em pé, 390 × 844 | nada | direcional sobre a 1ª habilidade; medidor de treino atrás dos slots | ⚠️ |
| Celular deitado, 844 × 390 | nada | nenhuma | ✅ |
| Tablet deitado, 1200 × 800 | nada | nenhuma | ✅ |
| Tablet em pé, 800 × 1200 | nada | nenhuma | ✅ |
| PC, 1920 × 1080 | nada | nenhuma | ✅ |

## 15.6 Multiplayer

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

## 15.7 Riscos de crescimento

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

# 16. Resultados dos testes

Todos os testes rodaram na cópia isolada, com saves descartáveis. **Nenhum foi feito em aparelho físico.**

## 16.1 Testes feitos na auditoria

| Etapa | O que foi testado | Resultado |
|---|---|---|
| 1 | velocidades, estamina de 20 a 144 quadros por segundo, esquiva, morte, checkpoint, teclado, mouse e toque simulado em 3 telas | ✅ sem erro de página; ⚠️ toque muito curto e Alt+número |
| 1 | dano, alcance, postura, crítico e sincronia das 17 armas, nos LV 1, 10, 20 e 30 | ✅; ⚠️ Avanço com Corte |
| 1 | 7 armaduras, 6 runas, 9 passivas, 240 combinações de armadura, arma e Essência | ✅ |
| 1 | 4 Essências, 4 mascotes, treinamento e tentativas de burlar o pacto | ✅ |
| 1 | 23 baterias antigas | ✅ 429 verificações aprovadas e 1 falha, que é do próprio teste (compara tempo de quadro) |
| 2 | 17 fontes, 61 receitas, 23 consumíveis | ✅ |
| 2 | 92 das 93 ofertas, 297 vendas e 297 recompras; busca de lucro infinito | ✅ nenhum |
| 2 | 8 plantações; 8 peixes em 36 combinações de lugar, hora e clima | ✅; ⚠️ 2 peixes só com clima escolhido |
| 2 | alcance a pé do mapa inteiro em 3 situações de névoa | ✅ |
| 2 | 5.200 mortes para medir os drops; os 2 chefes | ✅ chances iguais às da ficha |
| 2 | 20 baterias antigas | ✅ 249 verificações, nenhuma falha. Outras 21 tinham scripts desatualizados ou não terminaram; parte do assunto foi refeita nas etapas 2 e 3 |
| 3 | aventura completa, do primeiro segundo ao fim das missões, e 10 min de caça | ✅ sem bloqueio nem morte |
| 3 | 1.898 controles da Central | ✅ 1.894; ⚠️ 4 |
| 3 | retomada em 12 pontos do prólogo e 8 do Pacto | ✅ |
| 3 | 5 climas, 4 estações e 4 períodos; 2 dias completos | ✅; nenhum efeito em combate |
| 3 | 12 lugares de dia e de noite, memória, sem internet, sem arquivos, 5 tamanhos de tela | ✅; ⚠️ celular em pé |
| 4 | cada uma das 31 chaves do save trocada por 3 tipos de lixo | ✅ o jogo abriu nas 93 tentativas |
| 4 | rótulos de bonecos sobre a barra de vida, em 130 posições da vila | ❓ não se repetiu (P3-13) |

## 16.2 Jogada completa, sem DEV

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

## 16.3 Tempo para o que vem depois

Conta feita com o ritmo medido do robô, 55 XP por minuto.

| Objetivo | XP que falta | Tempo só caçando |
|---|---|---|
| Nível 20 (libera a Suprema), a partir do nível 8 | cerca de 8.700 | 2 h 38 min |
| Uma arma no LV 10 (2ª habilidade), do zero | 1.890 | 34 min |
| Uma arma no LV 30 (forma final), do zero | 17.690 | 5 h 20 min |

## 16.4 Correções feitas nas partes 1, 2 e 3

Ao cruzar as três partes, encontrei cinco dados errados ou incompletos. Já estão corrigidos nos arquivos:

| Onde | Estava | Agora |
|---|---|---|
| Parte 1, 2.1 e 4.1 | as armas e a armadura de loja pediam só a oficina ou o celeiro | pedem também afinidade: Manopla e Lança 20, Besta e Armadura de Ferro 40, Pistola 60 |
| Parte 2, 3.1 e 3.10 | 29 serviços pagos | 28, conferido no jogo e na própria tabela |
| Parte 2, 3.1 | 92 ofertas testadas | 92 das 93 |
| Parte 3, 5.6 e 8 | teste de save estragado com 57 tentativas, que cobria 19 das 31 chaves | refeito com as 31 chaves: 93 tentativas, todas abriram |
| Parte 3, 1.5 e 6.4 (corrigido antes da entrega) | o quadro sumia depois do Pacto | ele congela na tela |

## 16.5 O que continua sem verificação

- ❓ FPS, aquecimento, bateria e toque real no Xiaomi Pad 7, em celular ou em PC com placa de vídeo.
- ❓ Tempo de carregamento pela internet.
- ❓ Navegadores fora do Chromium, como Safari e Firefox.
- ❓ Dificuldade, ritmo e tempo de jogo para uma pessoa.
- ❓ Importar um .glb de armadura e imagens de ícone pela tela.
- ❓ Efeito de adiantar o relógio do aparelho: lido no código, não reproduzido.
- ❓ Se cada número da Central tem o efeito ideal no combate: foi testado se ele muda e volta.

---

# 17. Problemas classificados por prioridade

## 17.1 Critérios

| Prioridade | Critério |
|---|---|
| **P0 Crítico** | impede jogar, trava o progresso ou apaga o save |
| **P1 Alta** | qualquer jogador encontra no caminho normal, ou segura todo o desenvolvimento seguinte |
| **P2 Média** | atrapalha parte dos jogadores ou limita um sistema |
| **P3 Baixa** | acabamento, limpeza ou caso raro |

| Complexidade | Significa |
|---|---|
| Baixa | mudança em um ponto do código, com teste curto |
| Média | mexe em um sistema inteiro, com save, Central e testes |
| Alta | conteúdo novo ou mudança em vários sistemas |

A complexidade é estimativa minha, feita pela leitura do código. **Decisão sua** marca o que muda balanceamento ou rumo do jogo: não deve ser feito sem você escolher.

## 17.2 Lista rápida

| ID | Problema | Estado | Sistema | Complexidade | Decisão sua? |
|---|---|---|---|---|---|
| P1-01 | O quadro de missões congela na tela | ⚠️ G+C | Missões, HUD | Baixa | — |
| P1-02 | O jogador fica sem objetivo depois do Pacto e no fim | ⚠️ G | Missões, guia | Média | — |
| P1-03 | A história para no Pacto e o conteúdo acaba no nível 8 | 🔴 G+C | História, progressão | Alta | sim |
| P1-04 | Clima, estações e Muaniris quase não têm efeito e nunca mudam sozinhos | ⚠️ G+C | Ambiente, horta, pesca | Média | sim |
| P1-05 | O Golem de Basalto não existe e os baús da Ravina nunca abrem | 🔴 G+C | Regiões, chefes | Alta | — |
| P1-06 | Avanço com Corte erra o inimigo que está perto | ⚠️ G | Combate | Baixa | — |
| P1-07 | O jogo inteiro está em um arquivo, sem testes nem histórico | ⚠️ G+C | Base técnica | Alta | — |
| P1-08 | Três equipamentos prontos não têm como ser obtidos | 🧪 e ⚠️ G+C | Armas, armaduras, economia | Baixa | sim |
| P1-09 | O começo não ensina a vila e a ordem fica trocada | ⚠️ G | Guia, tutorial | Média | sim |
| P2-01 | Quatro controles da aba Pesca com defeito | ⚠️ G+C | Central | Baixa | — |
| P2-02 | O save tem pontos frágeis | 🟡 G+C | Saves | Média | — |
| P2-03 | Avisos aparecem um em cima do outro | ⚠️ G | HUD | Baixa | — |
| P2-04 | No celular em pé, dois elementos se encostam | ⚠️ G | HUD | Baixa | — |
| P2-05 | Regiões sem vida: Woodanyks e Guilda | 🔴 G+C | Mundo | Alta | — |
| P2-06 | A Sela não serve para nada e não há montaria | 🔴 G+C | Montarias | Alta | — |
| P2-07 | Há pontos de pesca onde nada morde | ⚠️ G | Pesca | Baixa | — |
| P2-08 | Janela de meio segundo que duplica o prêmio de um monstro | ⚠️ G | Criaturas, save | Baixa | — |
| P2-09 | Adiantar o relógio do aparelho faz os recursos voltarem | ⚠️ C | Coleta | Média | sim |
| P2-10 | O Tier não dá força e três armas de criatura batem como a comum | 🟡 G+C | Armas, balanceamento | Média | sim |
| P2-11 | Aprimorar até o LV 30 custa muito mais do que o jogo paga | ⚠️ G+C | Economia | Baixa | sim |
| P2-12 | Os marcos do LV 20 e do LV 30 estão vazios | 🔴 C | Maestria | Alta | sim |
| P2-13 | Materiais sem uso | 🔗 C | Itens, receitas | Média | — |
| P2-14 | Toque muito curto no ataque se perde | ⚠️ G | Controles | Baixa | — |
| P2-15 | Rosto, cabelo, gênero e acessórios não são personalizáveis | 🔴 G+C | Personagem | Média | sim |
| P2-16 | O carregamento baixa o que quase ninguém usa | ⚠️ G+C | Desempenho | Baixa | — |
| P2-17 | Sem internet, o jogo não abre | ⚠️ G | Base técnica | Baixa | — |
| P2-18 | A qualidade cai com FPS baixo e não volta | 🟡 C | Desempenho | Média | — |
| P2-19 | O que está no baú não conta | 🔗 C | Inventário | Média | sim |
| P2-20 | Sistemas sem controle na Central, e ela não tem busca | 🟡 G+C | Central | Média | — |
| P2-21 | Pessoas e criaturas ainda em cilindro ou desenho 2D | 🟡 G | Arte | Alta | — |
| P2-22 | Nada está preparado para multiplayer | 🔴 C | Base técnica | Alta | sim |
| P3-01 | Alt+1 a Alt+7 não troca a arma sem Essência | ⚠️ G+C | Controles no PC | Baixa | — |
| P3-02 | Textos desatualizados | ⚠️ C | Itens | Baixa | — |
| P3-03 | Arquivos e campos sem uso | ⚠️ G+C | Base técnica | Baixa | — |
| P3-04 | Um Besouro de Basalto aparece antes das névoas | ⚠️ G+C | Criaturas | Baixa | sim |
| P3-05 | Do LV 15 em diante, armas diferentes ficam com a mesma forma | 🟡 G | Ascensão visual | Média | — |
| P3-06 | O botão DEV aparece para todo jogador | ⚠️ G | HUD | Baixa | sim |
| P3-07 | Botões do topo menores que o recomendado para toque | ⚠️ G | HUD | Baixa | — |
| P3-08 | Saves antigos fogem da regra da Suprema | 🔗 G+C | Essências | Baixa | sim |
| P3-09 | Completar não dá prêmio | 🔴 C | Vila, pesca, Bestiário | Média | — |
| P3-10 | A Passagem Secreta não tem nome no mapa | 🔗 G | Mundo | Baixa | — |
| P3-11 | A Armadura de Ferro protege mais que quase todas | ⚠️ G+C | Balanceamento | Baixa | sim |
| P3-12 | Venda sem limite | 🔴 G+C | Economia | Média | sim |
| P3-13 | Rótulos de bonecos atrás da barra de vida | ❓ G | HUD | Baixa | — |
| P3-14 | 36 ícones provisórios | 🟡 G | Arte | Baixa | — |
| P3-15 | Pequenas lacunas de uso | 🔴 G+C | Vários | Baixa a média | — |

## 17.3 P0 Crítico

**Nenhum problema crítico foi encontrado.** Procurei por eles assim: aventura inteira sem DEV, recarga no meio de todas as cenas, venda da única arma e das ferramentas, as 31 chaves do save estragadas, aparelho sem espaço para gravar, jogo sem os arquivos de arte e 20 idas e voltas entre regiões. O que não pude descartar é um problema grave que só apareça em aparelho físico (❓).

## 17.4 P1 Alta

### P1-01: O quadro de missões congela na tela

- **Estado:** ⚠️ G+C
- **Descrição:** Quando não sobra nenhuma missão acompanhada, o quadro continua mostrando a última, já concluída, e sobe para cima do minimapa.
- **Sistema afetado:** Missões, HUD
- **Como reproduzir:** Fazer o Pacto sem ter aceitado outra missão. O quadro fica em "Fazer o Pacto Elemental 0/1". Só sai ao aceitar outra missão ou recarregar a página.
- **Causa provável:** `Missoes.draw` só esconde o quadro quando a chave interna muda, e salvar o jogo já deixou essa chave vazia (confirmada no código).
- **Solução recomendada:** Esconder o quadro sempre que a lista estiver vazia, sem depender da chave. Testar depois do Pacto e depois da última missão.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa

### P1-02: O jogador fica sem objetivo depois do Pacto e no fim

- **Estado:** ⚠️ G
- **Descrição:** Depois do Pacto a seta apaga e nada diz o que fazer. As 4 missões da floresta começam em silêncio e só aparecem no Diário. Depois da última missão não há mensagem.
- **Sistema afetado:** Missões, guia
- **Como reproduzir:** Concluir o Pacto e olhar a tela; entrar na Floresta de Büdun; entregar "Cuidando da Horta" por último.
- **Causa provável:** Missões automáticas não entram no quadro nem na seta (confirmada no código). Não há missão depois do Pacto.
- **Solução recomendada:** Acompanhar sozinha a próxima missão principal, avisar quando uma começa e dar um próximo passo ao sair do Templo. No fim, mostrar o que ainda dá para fazer.
- **Dependências:** P1-01
- **Complexidade estimada:** Média

### P1-03: A história para no Pacto e o conteúdo acaba no nível 8

- **Estado:** 🔴 G+C
- **Descrição:** O guerreiro, o dragão e o portal não têm continuação. O robô terminou tudo em 41 min, no nível 8, mas a Suprema pede o 20 e as armas vão até o 30.
- **Sistema afetado:** História, progressão
- **Como reproduzir:** Jogar uma aventura nova até a última missão.
- **Causa provável:** Conteúdo ainda não criado.
- **Solução recomendada:** Escrever o próximo capítulo com as cenas e missões que já têm motor pronto, usando as regiões vazias.
- **Dependências:** P1-02; de preferência P1-05
- **Complexidade estimada:** Alta. **Decisão sua**

### P1-04: Clima, estações e Muaniris quase não têm efeito e nunca mudam sozinhos

- **Estado:** ⚠️ G+C
- **Descrição:** Em 6 dias de jogo ficou sempre verão e tempo limpo. Só mudam pelo painel de Ambiente, aberto na Aventura. Por isso a Enguia Voltaica e o Rei do Lago só existem para quem mexe nele, e um toque em "Chuva" rega toda a horta de graça. Muaniris é só um aviso e a luz da noite.
- **Sistema afetado:** Ambiente, horta, pesca
- **Como reproduzir:** Jogar vários dias sem abrir o painel; depois escolher "Chuva" com a horta seca.
- **Causa provável:** Nenhum trecho do código agenda a mudança (confirmada no código).
- **Solução recomendada:** Sortear o clima por dia e virar a estação a cada certo número de dias, com save e controles na Central. Decidir se o painel continua livre na Aventura. Efeitos em combate só se você quiser.
- **Dependências:** relógio do jogo (pronto)
- **Complexidade estimada:** Média. **Decisão sua**

### P1-05: O Golem de Basalto não existe e os baús da Ravina nunca abrem

- **Estado:** 🔴 G+C
- **Descrição:** A arena da Ravina está vazia e os 2 baús dourados respondem para sempre "Selado pelo Golem de Basalto".
- **Sistema afetado:** Regiões, chefes
- **Como reproduzir:** Abrir as 2 névoas, ir à Ravina e examinar um baú.
- **Causa provável:** O chefe não foi criado; os baús só mostram o aviso (confirmada no código).
- **Solução recomendada:** Criar o Golem, a abertura dos baús, uma missão e as 2 peças da Cordilheira, com cilindro provisório se o modelo não estiver pronto.
- **Dependências:** nenhuma técnica
- **Complexidade estimada:** Alta

### P1-06: Avanço com Corte erra o inimigo que está perto

- **Estado:** ⚠️ G
- **Descrição:** A 2ª habilidade da Espada de Madeira (LV 10 da arma) dá dano zero de 1 a 2,3 m do alvo. Acerta de 2,6 a 6 m.
- **Sistema afetado:** Combate
- **Como reproduzir:** No Laboratório, Espada de Madeira no LV 10, usar a habilidade encostado num boneco.
- **Causa provável:** O herói avança 3,2 m, atravessa o alvo, e o corte sai só para a frente do ponto final (confirmada no código).
- **Solução recomendada:** Parar o avanço ao encostar no alvo ou acertar também o caminho percorrido, como já fazem a Lança e a Manopla. Manter dano e recarga.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa

### P1-07: O jogo inteiro está em um arquivo, sem testes nem histórico

- **Estado:** ⚠️ G+C
- **Descrição:** São 12.271 linhas de código, 939 com mais de 500 caracteres e 1.031 nomes globais. Os testes ficam fora do projeto e não há controle de versões.
- **Sistema afetado:** Base técnica
- **Como reproduzir:** Abrir o `index.html`.
- **Causa provável:** O jogo cresceu a partir de um protótipo. A divisão em 267 arquivos está nos comentários e não foi feita (confirmada no código).
- **Solução recomendada:** Primeiro guardar cópias datadas e trazer os testes para o projeto. Depois dividir por sistema, um de cada vez, comparando o comportamento a cada passo.
- **Dependências:** nenhuma
- **Complexidade estimada:** Alta

### P1-08: Três equipamentos prontos não têm como ser obtidos

- **Estado:** 🧪 e ⚠️ G+C
- **Descrição:** Katana e Foice de Combate só existem no Laboratório ou em save antigo. A Vanguarda do Cristal do Vazio diz "começo da aventura", mas a aventura nova começa sem armadura.
- **Sistema afetado:** Armas, armaduras, economia
- **Como reproduzir:** Procurar os três em lojas, receitas, prêmios e missões numa aventura nova.
- **Causa provável:** Nunca receberam origem. A verificação interna de itens não acusa a Vanguarda porque a conta como "história" (confirmada no código).
- **Solução recomendada:** Escolher uma origem para cada um: loja, receita, missão ou chefe. Corrigir a verificação interna.
- **Dependências:** sua escolha
- **Complexidade estimada:** Baixa. **Decisão sua**

### P1-09: O começo não ensina a vila e a ordem fica trocada

- **Estado:** ⚠️ G
- **Descrição:** Depois da primeira arma, a única indicação é a luta na estrada. O jogador ganha a Essência no nível 1, antes de coletar madeira ou ver um monstro comum. Slots vazios, pontos de atributo, Maestria, Ferreiro e estamina não são apresentados.
- **Sistema afetado:** Guia, tutorial
- **Como reproduzir:** Seguir só a seta numa aventura nova. O robô viu o primeiro monstro comum aos 29 min e terminou com 7 pontos sem gastar.
- **Causa provável:** O foco do guia passa direto para a missão do Pacto; não há tutorial desses sistemas.
- **Solução recomendada:** Indicar primeiro a missão da mãe, ou as duas lado a lado. Dicas curtas na primeira vez de cada sistema e poção já no slot 1.
- **Dependências:** P1-02
- **Complexidade estimada:** Média. **Decisão sua**

## 17.5 P2 Média

### P2-01: Quatro controles da aba Pesca com defeito

- **Estado:** ⚠️ G+C
- **Descrição:** "Chance de peixe comum, incomum, raro e lendário" aparecem vazios e os botões + e − não funcionam. Digitar funciona.
- **Sistema afetado:** Central
- **Como reproduzir:** Laboratório, Central, aba Pesca, números do minigame.
- **Causa provável:** O controle procura o valor `pesos/comum` como se fosse um nome só, em vez de entrar em `pesos` e depois em `comum` (confirmada no código).
- **Solução recomendada:** Ler e gravar o valor pelo caminho em duas partes.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa

### P2-02: O save tem pontos frágeis

- **Estado:** 🟡 G+C
- **Descrição:** 12 das 31 chaves não têm versão, incluindo a principal (nível, itens e atributos). Se uma se estraga, aquele sistema volta ao padrão sem aviso. Só há cópia ao começar novo jogo, importar ou desfazer. Limpar os dados do navegador apaga tudo.
- **Sistema afetado:** Saves
- **Como reproduzir:** Trocar uma chave por texto inválido e recarregar: o jogo abre, mas a parte some sem aviso.
- **Causa provável:** Cada sistema grava o seu, e os mais antigos não receberam versão.
- **Solução recomendada:** Pôr versão nas 12, guardar uma cópia automática por dia de uso, avisar quando uma parte não puder ser lida e lembrar de exportar.
- **Dependências:** fazer antes de sistemas novos com save
- **Complexidade estimada:** Média

### P2-03: Avisos aparecem um em cima do outro

- **Estado:** ⚠️ G
- **Descrição:** "Level up", "Local descoberto", "Nova receita" e "Missão concluída" se cobrem.
- **Sistema afetado:** HUD
- **Como reproduzir:** Vencer a Torre ou entrar na Ravina e no Pântano pela primeira vez.
- **Causa provável:** Os avisos de receita e de local usam quase a mesma posição na tela, e não há fila (confirmada no código).
- **Solução recomendada:** Criar uma fila única, com ordem de importância e tempo de leitura, e controles na Central.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa

### P2-04: No celular em pé, dois elementos se encostam

- **Estado:** ⚠️ G
- **Descrição:** O direcional cobre parte do botão da 1ª habilidade e o medidor de treino fica atrás dos slots 1 e 2.
- **Sistema afetado:** HUD
- **Como reproduzir:** Tela simulada de 390 × 844.
- **Causa provável:** Posições fixas para telas mais largas.
- **Solução recomendada:** Ajustar as posições padrão abaixo de cerca de 430 px, sem mexer no que o jogador personalizou.
- **Dependências:** conferir em aparelho
- **Complexidade estimada:** Baixa

### P2-05: Regiões sem vida: Woodanyks e Guilda

- **Estado:** 🔴 G+C
- **Descrição:** A Vila dos Woodanyks tem 4 cabanas fechadas e 3 barracas de uso único. A Aldeia da Guilda é só cenário. O Pântano não tem missão nem chefe.
- **Sistema afetado:** Mundo
- **Como reproduzir:** Visitar as três.
- **Causa provável:** Conteúdo ainda não criado.
- **Solução recomendada:** Ocupar as regiões junto com a continuação da história: habitantes em cilindro, falas, uma loja e uma missão em cada.
- **Dependências:** P1-03
- **Complexidade estimada:** Alta

### P2-06: A Sela não serve para nada e não há montaria

- **Estado:** 🔴 G+C
- **Descrição:** A única recompensa da Passagem Secreta não tem uso.
- **Sistema afetado:** Montarias
- **Como reproduzir:** Achar a gruta no leste do Pântano e abrir o item.
- **Causa provável:** Sistema ainda não criado; há assento, bloqueio de armas e números de estamina prontos, desligados (confirmada no código).
- **Solução recomendada:** Começar com um animal só, andar e correr, sem combate. Vespar e Bombarus já têm modelo e animação de andar; falta a de correr.
- **Dependências:** colisão de corpo maior, câmera, aba na Central
- **Complexidade estimada:** Alta

### P2-07: Há pontos de pesca onde nada morde

- **Estado:** ⚠️ G
- **Descrição:** O riacho só tem peixe de manhã e as 6 nascentes só em tempestade. Fora disso o jogador espera à toa.
- **Sistema afetado:** Pesca
- **Como reproduzir:** Pescar no riacho à tarde.
- **Causa provável:** A lista de peixes do lugar fica vazia naquela hora ou clima (confirmada no código).
- **Solução recomendada:** Avisar "Nada morde aqui agora" antes de lançar, ou pôr um peixe comum como garantia.
- **Dependências:** em parte, P1-04
- **Complexidade estimada:** Baixa

### P2-08: Janela de meio segundo que duplica o prêmio de um monstro

- **Estado:** ⚠️ G
- **Descrição:** Recarregar logo depois de matar devolve o monstro vivo e mantém itens e XP.
- **Sistema afetado:** Criaturas, save
- **Como reproduzir:** Matar um monstro e recarregar em menos de 0,5 s.
- **Causa provável:** O prêmio é salvo na hora da morte, mas a morte só quando o corpo some (confirmada no código).
- **Solução recomendada:** Gravar os dois no mesmo instante.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa

### P2-09: Adiantar o relógio do aparelho faz os recursos voltarem

- **Estado:** ⚠️ C
- **Descrição:** Árvores e minérios usam a hora do aparelho; o resto do jogo usa o próprio tempo.
- **Sistema afetado:** Coleta
- **Como reproduzir:** Adiantar o relógio e abrir o jogo. Lido no código, não reproduzido.
- **Causa provável:** A volta é calculada com a data do aparelho (confirmada no código).
- **Solução recomendada:** Usar o tempo de jogo ou ignorar saltos grandes. Isso muda a volta dos recursos com o jogo fechado.
- **Dependências:** converter os tempos já salvos
- **Complexidade estimada:** Média. **Decisão sua**

### P2-10: O Tier não dá força e três armas de criatura batem como a comum

- **Estado:** 🟡 G+C
- **Descrição:** Todos os Tiers valem 1. As armas de madeira no LV 30 perdem para as de loja no LV 1 em Espadas, Adagas e Manoplas. Basalto (T3) e Slime batem igual à Manopla com Espinhos; Lupinas, igual às Duas Adagas.
- **Sistema afetado:** Armas, balanceamento
- **Como reproduzir:** Comparar o DPS na seção 6.4.
- **Causa provável:** `poder` vale 1 em todos os Tiers e essas armas herdam os números da categoria (confirmada no código).
- **Solução recomendada:** Definir o que cada Tier deve render e testar no Laboratório antes de mudar o padrão. As Presas ficam de fora.
- **Dependências:** sua escolha
- **Complexidade estimada:** Média. **Decisão sua**

### P2-11: Aprimorar até o LV 30 custa muito mais do que o jogo paga

- **Estado:** ⚠️ G+C
- **Descrição:** De 41 mil a 77 mil AC por arma; todas as missões somam 1.015 AC. Até o LV 10 custa cerca de 2 mil, o que é viável.
- **Sistema afetado:** Economia
- **Como reproduzir:** Ver os preços no Bram.
- **Causa provável:** Preços feitos para um jogo mais longo do que o atual.
- **Solução recomendada:** Rever quando houver conteúdo do nível 10 ao 30. Evoluir lutando já é um caminho alternativo.
- **Dependências:** P1-03
- **Complexidade estimada:** Baixa. **Decisão sua**

### P2-12: Os marcos do LV 20 e do LV 30 estão vazios

- **Estado:** 🔴 C
- **Descrição:** A passiva exclusiva do LV 20 e a técnica do LV 30 não existem em nenhuma arma.
- **Sistema afetado:** Maestria
- **Como reproduzir:** Evoluir uma arma no Laboratório até o 30.
- **Causa provável:** `EXTRAS_MAESTRIA` está vazio (confirmada no código).
- **Solução recomendada:** Criar por categoria, não por arma, para reduzir o trabalho.
- **Dependências:** P1-03, P2-10
- **Complexidade estimada:** Alta. **Decisão sua**

### P2-13: Materiais sem uso

- **Estado:** 🔗 C
- **Descrição:** Cola, Pena, Presa Sônica, Membrana da Tempestade, Fragmento mineral, Glândula venenosa, Pelagem do Pântano, Cauda Mímica e Gelatina Venenosa não entram em receita nem aprimoramento. O Osso também não, e diz vir de ossadas que não existem. O Cristal só aprimora a Pistola.
- **Sistema afetado:** Itens, receitas
- **Como reproduzir:** Abrir cada item e ver para que serve.
- **Causa provável:** Receitas do Pântano e outras ainda não criadas.
- **Solução recomendada:** Usar nas peças do Pântano e em consumíveis novos. Dar origem real ao Osso ou corrigir o texto.
- **Dependências:** P2-05
- **Complexidade estimada:** Média

### P2-14: Toque muito curto no ataque se perde

- **Estado:** ⚠️ G
- **Descrição:** Um toque mais curto que um quadro não ataca. Fica mais provável com FPS baixo.
- **Sistema afetado:** Controles
- **Como reproduzir:** Tocar e soltar entre dois quadros.
- **Causa provável:** O ataque básico olha se o botão está apertado naquele quadro; as habilidades usam uma fila de 0,25 s (confirmada no código).
- **Solução recomendada:** Fazer o ataque básico usar a mesma fila.
- **Dependências:** conferir o arco, que carrega ao segurar
- **Complexidade estimada:** Baixa

### P2-15: Rosto, cabelo, gênero e acessórios não são personalizáveis

- **Estado:** 🔴 G+C
- **Descrição:** O herói é careca. Os campos existem no save, mas nada os lê.
- **Sistema afetado:** Personagem
- **Como reproduzir:** Abrir "Customizar Personagem".
- **Causa provável:** Campos do personagem 2D antigo que não passaram para o 3D (confirmada no código).
- **Solução recomendada:** Ligar primeiro os 3 estilos de olhos e sobrancelhas, já desenhados. Cabelo pede modelos.
- **Dependências:** arte do cabelo
- **Complexidade estimada:** Média. **Decisão sua**

### P2-16: O carregamento baixa o que quase ninguém usa

- **Estado:** ⚠️ G+C
- **Descrição:** A Vanguarda (1,2 MB), sem obtenção em aventura nova, e 2 folhas 2D de reserva (0,39 MB) são sempre baixadas.
- **Sistema afetado:** Desempenho
- **Como reproduzir:** Ver os arquivos pedidos ao abrir.
- **Causa provável:** Carregamento fixo no começo (confirmada no código).
- **Solução recomendada:** Baixar a armadura só para quem a tem e as folhas só se o 3D falhar.
- **Dependências:** P1-08
- **Complexidade estimada:** Baixa

### P2-17: Sem internet, o jogo não abre

- **Estado:** ⚠️ G
- **Descrição:** O Three.js vem de um site externo, com um segundo de reserva. Sem ele, só aparece uma mensagem.
- **Sistema afetado:** Base técnica
- **Como reproduzir:** Bloquear a internet e abrir.
- **Causa provável:** Biblioteca fora do projeto (confirmada no código).
- **Solução recomendada:** Guardar o Three.js em `lib/`, como já é feito com o carregador de modelos. O jogo inteiro sem internet ainda depende de onde ele é hospedado.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa

### P2-18: A qualidade cai com FPS baixo e não volta

- **Estado:** 🟡 C
- **Descrição:** Abaixo de 42 FPS a resolução diminui e não sobe mais até recarregar. Não há opção de gráficos para o jogador.
- **Sistema afetado:** Desempenho
- **Como reproduzir:** Lido no código; não testado em aparelho.
- **Causa provável:** A regra só reduz (confirmada no código).
- **Solução recomendada:** Subir de novo depois de um tempo estável e criar as opções baixa, média e alta.
- **Dependências:** medir no Xiaomi Pad 7
- **Complexidade estimada:** Média

### P2-19: O que está no baú não conta

- **Estado:** 🔗 C
- **Descrição:** Material no baú não serve para fabricar nem entregar. Armas, armaduras e runas não podem ser guardadas.
- **Sistema afetado:** Inventário
- **Como reproduzir:** Guardar madeira e tentar fabricar ao lado do baú.
- **Causa provável:** As receitas só olham a mochila (confirmada no código).
- **Solução recomendada:** Somar o baú quando a estação estiver dentro de casa. Decidir se vale para missões.
- **Dependências:** nenhuma
- **Complexidade estimada:** Média. **Decisão sua**

### P2-20: Sistemas sem controle na Central, e ela não tem busca

- **Estado:** 🟡 G+C
- **Descrição:** Som, runas, avisos na tela e comportamento dos mascotes não têm controle. A regra do projeto pede controle para todo sistema novo. Achar um entre 1.898 controles é demorado.
- **Sistema afetado:** Central
- **Como reproduzir:** Procurar volume ou o efeito de uma runa.
- **Causa provável:** Ficaram fora das entregas anteriores.
- **Solução recomendada:** Criar a busca primeiro; depois os controles de som, runas e avisos.
- **Dependências:** nenhuma
- **Complexidade estimada:** Média

### P2-21: Pessoas e criaturas ainda em cilindro ou desenho 2D

- **Estado:** 🟡 G
- **Descrição:** 21 pessoas, os 6 monstros e 5 animais da mata e do pântano, soldados e figuras do prólogo em cilindro; Voltriz e Múgo em 2D; 8 peças de criatura provisórias. É a regra do projeto, não um erro.
- **Sistema afetado:** Arte
- **Como reproduzir:** Andar pela vila e pela mata.
- **Causa provável:** Modelos definitivos ainda não feitos.
- **Solução recomendada:** Trocar por ordem de visibilidade: Voltriz, Mãe, Bram, Monges, Lobo e Slime.
- **Dependências:** carregamento por região (P1-07)
- **Complexidade estimada:** Alta

### P2-22: Nada está preparado para multiplayer

- **Estado:** 🔴 C
- **Descrição:** O herói é único e citado em 1.875 lugares; cerca de 400 pontos usam sorteio livre; o passo do jogo varia com o quadro.
- **Sistema afetado:** Base técnica
- **Como reproduzir:** Leitura do código.
- **Causa provável:** O jogo nasceu para uma pessoa.
- **Solução recomendada:** Só começar depois da divisão em módulos: vários heróis, passo fixo, sorteio com semente e, por fim, rede.
- **Dependências:** P1-07
- **Complexidade estimada:** Alta. **Decisão sua**

## 17.6 P3 Baixa

### P3-01: Alt+1 a Alt+7 não troca a arma sem Essência

- **Estado:** ⚠️ G+C
- **Descrição:** O atalho não faz nada antes do Pacto e só alcança 7 das 17 armas.
- **Sistema afetado:** Controles no PC
- **Como reproduzir:** Aventura nova, com arma, apertar Alt+2.
- **Causa provável:** O atalho exige Essência, regra feita para Z, X, C e V, e conta só até 7 (confirmada no código).
- **Solução recomendada:** Separar as duas regras e usar as armas que o jogador tem.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa

### P3-02: Textos desatualizados

- **Estado:** ⚠️ C
- **Descrição:** 13 itens dizem "Fabricação (em breve)"; 6 armas de loja, a Katana e a Foice dizem "Equipamento inicial"; a Armadura de Ferro diz "inicial"; Cristal e Carvão dizem só "Ravina do Basalto", mas há na Mata.
- **Sistema afetado:** Itens
- **Como reproduzir:** Ler a descrição desses itens. A lista está na Parte 2, seção 1.5.
- **Causa provável:** Textos escritos antes das receitas e lojas.
- **Solução recomendada:** Revisar os textos, sem mexer nos IDs.
- **Dependências:** P2-13 para os que ainda não têm uso
- **Complexidade estimada:** Baixa

### P3-03: Arquivos e campos sem uso

- **Estado:** ⚠️ G+C
- **Descrição:** 5 imagens antigas (1,55 MB), 8 campos do save, estilos de olhos e 2 nomes soltos no código. As imagens não são baixadas pelo jogador.
- **Sistema afetado:** Base técnica
- **Como reproduzir:** Procurar `bodyF`, `bodyM`, `face`, `hair` e `weapons.webp` no código.
- **Causa provável:** Restos do personagem 2D.
- **Solução recomendada:** Guardar uma cópia e remover as imagens. Os campos do save podem ficar até o P2-15 ser decidido.
- **Dependências:** P2-15
- **Complexidade estimada:** Baixa

### P3-04: Um Besouro de Basalto aparece antes das névoas

- **Estado:** ⚠️ G+C
- **Descrição:** O elite, com 650 de vida, está ao alcance de quem acabou de entrar na mata.
- **Sistema afetado:** Criaturas
- **Como reproduzir:** Ir ao oeste da Ravina sem abrir névoa.
- **Causa provável:** O ponto `rav-4` fica do lado de fora da névoa 2 (confirmada no código).
- **Solução recomendada:** Mover o ponto ou manter como desafio.
- **Dependências:** sua escolha
- **Complexidade estimada:** Baixa. **Decisão sua**

### P3-05: Do LV 15 em diante, armas diferentes ficam com a mesma forma

- **Estado:** 🟡 G
- **Descrição:** Lupinas = Duas Adagas; Basalto = Espinhos = Madeira; Silvestre = Arco de Madeira. Só a cor muda. Na Katana, LV 1 e LV 5 também só mudam a cor.
- **Sistema afetado:** Ascensão visual
- **Como reproduzir:** Ver as evoluções de cada uma.
- **Causa provável:** As formas altas são por categoria.
- **Solução recomendada:** Dar um detalhe próprio a cada variante a partir do LV 15.
- **Dependências:** arte
- **Complexidade estimada:** Média

### P3-06: O botão DEV aparece para todo jogador

- **Estado:** ⚠️ G
- **Descrição:** Fica sempre visível na Aventura. Ícones, Diagnóstico e Salvar abrem sem ser o Laboratório.
- **Sistema afetado:** HUD
- **Como reproduzir:** Abrir a Aventura.
- **Causa provável:** Escolha da fase de desenvolvimento.
- **Solução recomendada:** Quando o jogo for para outras pessoas, levar Salvar para um menu comum e esconder o resto.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa. **Decisão sua**

### P3-07: Botões do topo menores que o recomendado para toque

- **Estado:** ⚠️ G
- **Descrição:** Armas, sacar, som e tela cheia têm 38 px; o recomendado é 44.
- **Sistema afetado:** HUD
- **Como reproduzir:** Medir na tela simulada.
- **Causa provável:** Tamanho definido para caber no topo.
- **Solução recomendada:** Aumentar a área de toque sem aumentar o desenho.
- **Dependências:** P2-04
- **Complexidade estimada:** Baixa

### P3-08: Saves antigos fogem da regra da Suprema

- **Estado:** 🔗 G+C
- **Descrição:** Quem já tinha Essências usa a Suprema sem pacto e abaixo do LV 20.
- **Sistema afetado:** Essências
- **Como reproduzir:** Carregar um save anterior ao Pacto.
- **Causa provável:** Exceção criada para não tirar nada de ninguém (confirmada no código).
- **Solução recomendada:** Manter, ou convidar para a cerimônia. Nunca remover sem avisar.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa. **Decisão sua**

### P3-09: Completar não dá prêmio

- **Estado:** 🔴 C
- **Descrição:** As 6 obras, a coleção de 8 peixes e o Bestiário não têm recompensa.
- **Sistema afetado:** Vila, pesca, Bestiário
- **Como reproduzir:** Completar no Laboratório.
- **Causa provável:** Ainda não criado.
- **Solução recomendada:** Uma cena para a vila e um item decorativo para cada coleção.
- **Dependências:** item novo segue a regra permanente
- **Complexidade estimada:** Média

### P3-10: A Passagem Secreta não tem nome no mapa

- **Estado:** 🔗 G
- **Descrição:** Aparece como Pântano Sombrio.
- **Sistema afetado:** Mundo
- **Como reproduzir:** Entrar na gruta e abrir o mapa.
- **Causa provável:** O lugar fica dentro de outra região.
- **Solução recomendada:** Dar nome próprio ao entrar.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa

### P3-11: A Armadura de Ferro protege mais que quase todas

- **Estado:** ⚠️ G+C
- **Descrição:** É T1, custa 580 AC e dá 40%. Só a do Besouro (45%) passa dela.
- **Sistema afetado:** Balanceamento
- **Como reproduzir:** Comparar na seção 7.1.
- **Causa provável:** Valores definidos em momentos diferentes.
- **Solução recomendada:** Escolher entre baixar a de Ferro e reforçar as passivas das outras. Você já manteve a de Slime em 20%.
- **Dependências:** sua escolha
- **Complexidade estimada:** Baixa. **Decisão sua**

### P3-12: Venda sem limite

- **Estado:** 🔴 G+C
- **Descrição:** Os comerciantes compram qualquer quantidade pelo mesmo preço. Cortar árvores vira a renda mais estável.
- **Sistema afetado:** Economia
- **Como reproduzir:** Vender centenas de madeiras ao Otto.
- **Causa provável:** Regra não criada.
- **Solução recomendada:** Só mexer se a renda fácil incomodar: preço que cai no dia ou limite por item.
- **Dependências:** P2-11
- **Complexidade estimada:** Média. **Decisão sua**

### P3-13: Rótulos de bonecos atrás da barra de vida

- **Estado:** ❓ G
- **Descrição:** Em 2 capturas da jogada, o nome e a barra de um boneco apareceram nas frestas da barra de vida, com o herói dentro de casa.
- **Sistema afetado:** HUD
- **Como reproduzir:** Não se repetiu em 130 posições da vila.
- **Causa provável:** Provável: o rótulo demora a apagar quando o boneco sai de perto.
- **Solução recomendada:** Observar durante o uso. Se voltar, esconder rótulos na área da HUD.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa

### P3-14: 36 ícones provisórios

- **Estado:** 🟡 G
- **Descrição:** Consumíveis de estamina, sementes, alguns materiais, peças de criatura e runas usam desenho provisório.
- **Sistema afetado:** Arte
- **Como reproduzir:** Abrir o inventário ou `ATHLAS-Icones-Pendentes.md`.
- **Causa provável:** Arte ainda não feita.
- **Solução recomendada:** Enviar os PNGs com os nomes da lista. A aba de Ícones já os recebe.
- **Dependências:** arte
- **Complexidade estimada:** Baixa

### P3-15: Pequenas lacunas de uso

- **Estado:** 🔴 G+C
- **Descrição:** No PC não há tecla para caminhar; não há controle de videogame, descarte de item nem abandono de missão; Nilo não tem serviço; o Múgo não tem material próprio.
- **Sistema afetado:** Vários
- **Como reproduzir:** Procurar cada função.
- **Causa provável:** Não foram pedidas até agora.
- **Solução recomendada:** Resolver aos poucos, quando mexer no sistema de cada uma.
- **Dependências:** nenhuma
- **Complexidade estimada:** Baixa a média

## 17.7 De onde veio cada achado

Todo achado principal das três partes está coberto aqui.

| Parte | Achado → problema ou seção |
|---|---|
| 1 | 1 e 2 → P1-08; 3 e 4 → P2-10; 5 → P3-05; 6 → P1-06; 7 → P3-01; 8 → P2-15; 9 → P2-12; 10 → P3-08; 11 → P3-11; 12 → seção 4; 13 → P2-14; 14 → P3-02 |
| 2 | 1 → P1-04; 2 → P1-05; 3 → seção 4; 4 e 5 → P2-05; 6 → P2-06; 7 e 8 → P2-13; 9 → P3-02; 10 → P2-08; 11 → P2-09; 12 → P2-07; 13 → P2-11; 14 → P3-04; 15 e 16 → sem problema |
| 3 | 1 e 17 → sem problema; 2 e 6 → P1-03; 3 → P1-02; 4 → P1-01; 5 → P1-09; 7 → P2-06; 8 e 9 → P1-04; 10 → P2-01; 11 → P3-03; 12 → P2-16; 13 → P2-03; 14 → P2-04; 15 → P1-07; 16 → P2-22 |

---

# 18. Dependências entre sistemas

Quem depende de quem hoje. Serve para saber o que testar de novo ao mexer em cada parte.

| Sistema | Precisa de | Se mudar, afeta |
|---|---|---|
| Relógio do jogo | nada | rotina dos NPCs, lojas, estoque, encomendas, horta, peixes, Lobos e Gambás, luz |
| Clima e estação | painel de Ambiente (troca manual) | horta, 2 peixes, luz e cenário |
| Banco de itens | ícones | inventário, receitas, lojas, encomendas, missões, horta, pesca, aprimoramento, slots |
| Coleta | ferramentas, banco de itens | receitas, reconstrução, missões, renda do jogador |
| Receitas | banco de itens, estações, descoberta | ferramentas, armas, armaduras, comida, runas |
| Economia | banco de itens, afinidade, reconstrução, relógio | lojas, serviços, aprimoramento, encomendas, prêmios |
| Reconstrução da vila | ataque do prólogo, coleta, receitas | lojas completas, moinho, armas à venda |
| Afinidade | missões, presentes, encomendas | descontos e quais armas e armadura são vendidas |
| Prólogo | cenas, vila | quintal, primeira arma, portão da floresta, reconstrução |
| Primeira arma | prólogo | missões da vila, horta, Pacto, receitas das outras 3 armas |
| Pacto Elemental | primeira arma, Monges, Templo | Essência, mascote, Suprema, cor dos efeitos |
| Armas | categorias, postura, animações | maestria, saque, efeitos, passivas, Central |
| Maestria | XP das criaturas, armas | 2ª habilidade no LV 10, forma visual, custo no Bram |
| Aprimoramento no Bram | economia, materiais, maestria | forma visual, ritmo de evolução |
| Passivas | armadura e arma equipadas | combate, estamina |
| Estamina | movimento, comida | sprint, esquiva, 2ª habilidade |
| Criaturas | respawn, relógio, regiões, névoas | XP, materiais, Bestiário, peças de criatura |
| Voltriz | ficar no Ninho | Presas, bônus, Morcego da Tempestade, 2 runas que pedem Núcleo |
| Missão dos Woodanyks e Torre | névoas | Torre, Ravina, Pântano, Passagem Secreta |
| Checkpoint | Torre vencida | lugar do renascimento na mata |
| Save | 31 chaves, uma por sistema | tudo; não há gravação única |
| Laboratório | prefixo `lab:` no save | Central; nada na Aventura |
| Central | todos os sistemas | só o Laboratório, menos Ícones, Diagnóstico e Salvar |
| Three.js | internet | o jogo inteiro |

## 18.1 O que precisa vir antes do quê

| Para fazer | Antes é preciso |
|---|---|
| Baús da Ravina, Armadura e Espada da Cordilheira | Golem de Basalto |
| Armadura da Coruja do Vento e Besta da Coruja | Kóru |
| Montarias | assento, colisão de corpo maior, câmera, aba na Central; a Sela já existe |
| Clima que afeta combate | clima automático |
| Eventos de Muaniris | relógio com agenda de eventos |
| Trocar cilindros por modelos | carregamento por região, para não aumentar a espera de todos |
| Novos sistemas com save | versão e cópia automática do save principal |
| Multiplayer | separar em módulos, tirar o herói único, passo fixo e sorteio controlado |
| Continuação da história | nada técnico: cenas, missões e diálogos já têm motor pronto |

---

# 19. Conteúdo efetivamente jogável hoje

O que uma pessoa encontra hoje em aventura nova, sem Laboratório. Os tempos são do robô e servem de piso.

| Trecho | Tempo do robô | O que se joga |
|---|---|---|
| 1. Prólogo | 0 a 2 min 43 s | casa e mãe, tarefas, ataque à vila, guerreiro e dragão, treino no quintal, escolha entre 4 armas |
| 2. Pacto Elemental | até 7 min 19 s | luta com o Elementalista, Monge do Vento, viagem de Vespar, treino com as 4 Essências, cerimônia e mascote |
| 3. Vila de Amora | até cerca de 28 min | coleta, primeiras ferramentas, missões dos moradores, reconstrução, lojas, horta, pesca e cozinha |
| 4. Mata e Ninho | até 32 min | 6 criaturas e 5 animais, Vila dos Woodanyks, Névoa 1, Voltriz e Presas da Tempestade |
| 5. Torre e além | até 39 min | Sir Towerfield, Névoa 2, Ravina, Pântano, Passagem Secreta e Aldeia da Guilda |
| 6. Fechamento | até 41 min | primeira peça de criatura e última missão, a horta |

## Depois da última missão

| Atividade | Tem fim? | Limite real |
|---|---|---|
| 9 peças de criatura | sim | a mais cara em material pede cerca de 25 Besouros, e há 4 a cada 15 min |
| Revanche da Voltriz | não | 60 AC e 1 Núcleo a cada 15 min |
| Encomendas | não | 3 por dia de jogo (8 min) |
| Evoluir armas | LV 30 | por conta, cerca de 5 h 20 min de caça por arma no ritmo do robô |
| Nível do personagem | LV 99 | LV 20 pede cerca de 2 h 38 min só caçando, a partir do 8 |
| Coleção de peixes | 8 espécies | 2 pedem mexer no clima à mão |
| Bestiário, afinidade e obras restantes | sim | sem prêmio por completar |

## O que o jogador vê e ainda não leva a nada

- 2 baús dourados "Selado pelo Golem de Basalto".
- Sela de Montaria, "Montarias (em breve)".
- Aldeia da Guilda Primitiva e cabanas dos Woodanyks.
- O guerreiro, o dragão e o portal do prólogo.
- A Suprema bloqueada até o LV 20, sem conteúdo que leve até lá.
- O aviso "Muaniris despertou".

---

# 20. Ordem recomendada das próximas implementações

A ordem segue três critérios: primeiro o que qualquer jogador vê, depois o que barateia o resto, depois conteúdo novo. É recomendação; você decide.

| Ordem | Implementação | Problemas que resolve | Por que nesta posição | Complexidade |
|---|---|---|---|---|
| 1 | **Cópia de segurança e teste mínimo:** guardar uma cópia datada antes de cada etapa e deixar no projeto os testes que já existem fora dele | parte do P1-07 | protege tudo que vem depois | Baixa |
| 2 | **Consertos pequenos:** quadro de missões, Avanço com Corte, 4 controles da Pesca, avisos sobrepostos, celular em pé, toque curto, Alt+número, textos | P1-01, P1-06, P2-01, P2-03, P2-04, P2-14, P3-01, P3-02 | rápidos, visíveis e sem risco para o balanceamento | Baixa |
| 3 | **Orientação:** objetivo depois do Pacto, missões da floresta no quadro, primeiros passos da vila, poção no slot e aviso de fim | P1-02, P1-09 | usa o motor de missões que já existe | Média |
| 4 | **Save mais seguro:** versão nas 12 chaves que faltam, cópia automática e aviso | P2-02, P2-08 | precisa vir antes de sistemas novos que gravam dados | Média |
| 5 | **Decisões sobre equipamentos:** onde se ganha Katana, Foice e Vanguarda | P1-08, parte do P2-16 | são 3 equipamentos prontos parados | Baixa |
| 6 | **Divisão do arquivo único em módulos, com carregamento por região** | P1-07, P2-16, P3-03 | quanto mais conteúdo, mais cara fica | Alta |
| 7 | **Clima e estações automáticos,** com controles na Central | P1-04, P2-07 | faz funcionar a horta, 2 peixes e as nascentes, que já estão prontos | Média |
| 8 | **Golem de Basalto:** chefe, baús, missão e as 2 peças da Cordilheira | P1-05, parte do P1-03 | a arena, os baús e o cadastro das peças já esperam por ele | Alta |
| 9 | **Continuação da história:** guerreiro, dragão e portal, passando pelos Woodanyks e pela Guilda | P1-03, P2-05, P2-13 | dá motivo para subir do LV 8 ao 20 e ocupa as regiões vazias | Alta |
| 10 | **Marcos do LV 20 e do LV 30** das armas | P2-12, P2-10 | só faz sentido com conteúdo nesses níveis | Média a alta |
| 11 | **Montarias,** começando pelo Vespar ou Bombarus | P2-06 | dá uso à Sela; os dois modelos já existem | Alta |
| 12 | **Eventos dinâmicos e Muaniris** | resto do P1-04 | depende do clima e do relógio com agenda | Média |
| 13 | **Kóru e Tôkko,** com as peças da Coruja | seção 4 | conteúdo novo sobre a base pronta | Alta |
| 14 | **Multiplayer** | P2-22 | só depois dos módulos; é uma reforma grande | Alta |

## Onde encaixar os outros problemas

| Problema | Quando |
|---|---|
| P2-17 Three.js no projeto, P3-07 botões do topo, P3-10 nome da Passagem Secreta | junto com a ordem 2 |
| P2-20 busca e controles que faltam na Central | junto com a ordem 3 |
| P2-09 relógio do aparelho, P2-19 baú | junto com a ordem 4 |
| P2-18 qualidade e opções gráficas | junto com a ordem 6, depois de medir no Xiaomi Pad 7 |
| P3-09 prêmio por completar, P3-15 pequenas lacunas | junto com a ordem 9 |
| P2-11, P3-04, P3-08, P3-11 e P3-12, de balanceamento | quando você decidir; nada obriga a mexer |
| P2-15 rosto e cabelo, P3-05 formas próprias | em paralelo, conforme a arte |
| P3-06 botão DEV | antes de liberar o jogo para outras pessoas |
| P3-13 rótulos de bonecos | só se voltar a aparecer |

**Em paralelo, a qualquer momento:** ícones definitivos (P3-14) e modelos no lugar dos cilindros (P2-21). Vale começar pela Voltriz, por Bram e pela Mãe, que todo jogador vê. Modelos em grande quantidade devem esperar o item 6.

**Se o multiplayer for prioridade para você,** ele muda a ordem: o item 6 sobe para logo depois do 2, e cada sistema novo já deve nascer sem depender do herói único.

## 20.1 Decisões que só você pode tomar

1. **Katana e Foice de Combate:** como se consegue cada uma na Aventura?
2. **Vanguarda do Cristal do Vazio:** volta a ser obtida ou fica só para saves antigos?
3. **Tier:** deve dar força, ou só aparência e raridade?
4. **Armadura de Ferro:** continua em 40% ou baixa?
5. **Clima:** deve afetar o combate, ou só horta, pesca e visual? O painel de Ambiente continua livre na Aventura?
6. **Ordem do começo:** primeiro a vila ou primeiro o Pacto?
7. **Preço do Bram:** fica como está até existir conteúdo do nível 10 ao 30?
8. **Próximo capítulo:** quem é o guerreiro, de onde vem o dragão e para onde leva o portal?
9. **Multiplayer:** é prioridade ou fica para depois da história?

## 20.2 Regras permanentes que valem para qualquer implementação

- Todo sistema novo ganha controles na Central de Desenvolvimento.
- Saves existentes continuam funcionando.
- O balanceamento padrão não muda sem pedido.
- Animações a 12 quadros por segundo e física lisa.
- NPC sem modelo definitivo é cilindro com cel shading e contorno.
- Todo item novo tem ID único, nome, descrição, categoria, raridade, forma legítima de obter, receita ou origem sem dependência circular, estação, desbloqueio, efeito, valor, empilhamento, regra para slots rápidos e ícone registrado.
- IDs existentes nunca mudam.
- Sem fome, sede, durabilidade ou novo atributo distribuível.
- O respawn do Voltrix comum nunca reinvoca a Voltriz, duplica recompensa permanente, reinicia missão nem fecha névoa aberta.
- As Presas da Tempestade não são recriadas nem alteradas.
- O suporte de arma nas costas foi removido de vez e não volta.
- Alcance, área de acerto, dano e recarga dos projéteis não mudam.
- Ícones do jogo nunca são emoji.
- A compatibilidade com os modelos GLB é preservada.
- Nada de botão decorativo.
- **Agilidade primeiro (26/12/2026, fase de protótipo).** Cada atualização testa só o que mudou, mais sintaxe, inicialização e erros do console, em 1 a 3 minutos quando der, com a Central e estados prontos. Campanha completa, bateria antiga e auditoria só a pedido. Mudança crítica de save pode pedir verificação a mais. A entrega diz o que foi feito, o que foi testado e o que ficou pendente. Nada é dado como testado sem ter sido verificado.
