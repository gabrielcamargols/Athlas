# ATHLAS: Atualização 02, orientação do jogador e continuidade após o Pacto Elemental

- **Data:** 26/12/2026
- **Versão anterior:** `1798258013-235e` (Atualização 01)
- **Versão nova:** `1798261554-2a15` (`index.html` de 2.752.222 bytes, sha256 `e1ef9a8d620d…`)
- **Cópia de segurança:** `ATHLAS-2026-12-26-antes-da-atualizacao-02.tar.gz`, com o projeto inteiro antes de qualquer mudança
- **Onde os testes rodaram:** navegador isolado e vazio. A sua aventura não foi lida nem alterada
- **Aparelho físico:** nenhum foi usado. O que depende disso está na seção 12

## 1. Situação final dos dois problemas

| Problema | Antes | Agora | Situação |
|---|---|---|---|
| **P1-02** O jogador fica sem objetivo depois do Pacto e no fim | A cena acabava e nada dizia para onde ir. As missões da floresta corriam sem aparecer. No fim, silêncio | O Monge do Vento se despede e indica a Floresta de Büdun. "Uma nova jornada" leva até lá. As quatro missões da floresta avisam, aparecem no Diário e no quadro e avisam ao terminar. O fim do capítulo é anunciado uma vez, com o que ainda dá para fazer | **Resolvido nos testes automáticos** |
| **P1-09** O começo não ensina a vila e a ordem fica trocada | Depois da primeira arma, a seta mandava direto para o Pacto, passando por cima das missões que ensinam o básico | A primeira sugestão é falar com a mãe. Uma sequência opcional segue pela vila. Doze dicas curtas aparecem na hora em que o assunto surge. A Poção de Vida já vem no 1º atalho | **Resolvido nos testes automáticos** |

Falta confirmar os dois jogando num aparelho de verdade, principalmente se dá tempo de ler as dicas e se a sequência soa natural.

Dos 46 problemas da auditoria, continuam abertos **34**: 0 P0, 5 P1, 18 P2 e 11 P3.

## 2. Alterações realizadas

**Primeiros passos**
- Com a primeira arma na mão, o jogo sugere "Um Novo Começo", com a mãe.
- Depois vêm, sempre como sugestão: As Cercas Quebradas, Ferramentas de Verdade, Remédio para os Feridos e Pegadas Estranhas.
- Nenhuma delas é exigida para o Pacto. O Elementalista continua disponível desde o começo. Quando o jogador o encontra, o Pacto passa à frente.
- Posição dos habitantes, custos, prêmios e exigências ficaram iguais.

**Depois do Pacto**
- Nova conversa de despedida com o Monge do Vento. As falas mudam para quem já conhece a floresta, a vila dos Woodanyks ou já recuperou o Bumblebear.
- "Uma nova jornada" é um objetivo de passagem, sem prêmio. Ele se conclui ao chegar à floresta.

**Missões da floresta**

| Missão | Prêmio | O que mudou |
|---|---|---|
| A Vila dos Woodanyks | 100 AC | Aviso de início, objetivo legível, quadro, marca, aviso de conclusão |
| Faíscas na Mata | 80 AC | O mesmo, com contagem de Voltrix |
| Através da Névoa | 150 AC | O mesmo |
| O Guardião de Pedra | 100 AC | O mesmo |

As condições que iniciam cada uma são as de antes. Cada prêmio sai uma vez, num total de 430 AC. Voltrix e Voltriz continuam contados separadamente. A luta do Sir Towerfield não mudou.

**Fim do capítulo**
- Uma mensagem discreta, uma única vez, quando as missões principais existentes terminam. Não há créditos nem bloqueio.
- O Diário ganha a parte "O que fazer", com até 11 tipos de atividade e números reais do save.
- "Reconstruir a vila" conta como atividade restante e não segura o fim do capítulo.
- Se uma missão principal nova entrar no jogo, o capítulo reabre sozinho, sem save novo.

## 3. Funcionamento da orientação

1. **Escolha do jogador primeiro.** No Diário, "Seguir com a seta" fixa uma missão. "Voltar ao automático" solta.
2. **Automático só com vaga.** O quadro mostra no máximo 3 missões. Uma missão retirada pelo jogador não volta sozinha.
3. **Dá para desligar.** Em Ambiente, no bloco Orientação, e no Diário, em Dicas.
4. **Atualiza na hora.** Ao concluir, saem juntos o quadro, a seta e as marcas.
5. **Sem missão, sem quadro.**
6. **Nada impossível.** Se falta ferramenta, o objetivo diz antes o que fabricar, como "Antes: Machado de Pedra". A seta não aponta para inimigo derrotado.
7. **Outra região.** A seta leva à passagem ou ao sino que serve de caminho.
8. **Sem estragar surpresas.** Lugar ainda não descoberto aparece só como direção geral. Baús, recursos raros, passagens secretas, eventos e chefes secretos não são citados. Os baús do Golem seguem lacrados.

## 4. Dicas implementadas

Cada uma aparece uma vez por aventura. O texto muda entre toque e teclado e usa os números reais do jogo.

| Dica | Quando aparece | O que ensina |
|---|---|---|
| Coletar | Primeira coleta | O que sai com a mão e o que pede ferramenta |
| Fabricar | Primeiro material suficiente para uma receita | Onde abrir a Fabricação |
| Ferramentas | Primeira ferramenta | Basta estar na mochila |
| Correr | Primeira corrida | A barra verde e como ela volta |
| Cansaço | Primeira vez sem estamina | Quando a corrida volta |
| Itens rápidos | Primeiro consumível | Como usar e trocar o atalho |
| Pontos de atributo | Primeiro nível | Onde gastar os pontos |
| Maestria | Primeiro progresso de arma | Cada arma evolui lutando |
| O ferreiro Bram | Primeira conversa com ele | Subir a arma com moedas e materiais |
| Sua Essência | Depois do Pacto e da despedida | O botão da habilidade e o nível da Suprema |
| Missão pronta | Primeira missão para entregar | O sinal verde e como entregar |
| Quando você cai | Primeira morte | Nada se perde e onde você volta |

Elas esperam o fim de luta, cena, conversa, menu, treino, pesca, escolha de arma ou Essência e viagem. Se forem interrompidas antes da metade, voltam para a fila. Todas podem ser relidas no Diário.

**Poção de Vida no 1º atalho:** vale uma vez, só com poção de verdade na mochila e com os quatro atalhos vazios. Nada é criado, gasto ou substituído. Se o jogador mexer nos atalhos antes, o jogo não interfere mais.

## 5. Arquivos modificados

| Arquivo | Mudança |
|---|---|
| `index.html` | Todo o código desta atualização. É o único arquivo do jogo que mudou |
| `testes/atualizacao-02/` | Novo: 10 testes e 5 saves antigos usados neles |
| `testes/atualizacao-01/quadro-de-missoes` e `atalhos-de-armas` | Ajustados à regra nova (seção 9) |
| `testes/antigos/sl1` | Começa com os atalhos vazios, porque a poção agora ocupa o 1º |
| `testes/rodar.sh`, `testes/README.md` | Incluem os testes novos |
| `documentacao/` | Este relatório e a nota no Relatório Geral |

Modelos, imagens, sons e bibliotecas não mudaram.

## 6. Sistemas reaproveitados

- **Missões e Diário:** as missões da floresta e "Uma nova jornada" usam o mesmo cadastro, estados e recompensas.
- **Seta, marcas e quadro:** os mesmos, agora com a distinção entre escolha manual e automática.
- **Fila de avisos da Atualização 01:** dicas, avanço, início e fim passam por ela.
- **Diálogos e cenas:** a despedida usa o motor de cenas da história.
- **Slots rápidos, Ambiente e Laboratório:** os mesmos.

A única peça nova é um módulo pequeno, que decide qual missão sugerir e guarda as dicas vistas.

## 7. Novos controles DEV

Nova aba **Orientação e Tutoriais**, com 35 controles:

- **Dicas:** ligar e desligar, ver as descobertas e a fila, mostrar ou reiniciar uma, reiniciar todas.
- **Testar notificações:** primeiros passos, nova missão, progresso, conclusão, nova jornada e fim do capítulo.
- **Duração:** tempo da dica e do capítulo, descanso entre dicas, distância de inimigo, tempo geral dos avisos.
- **Acompanhamento:** automático, missão em foco, para onde vai a seta, o que está no quadro, soltar a escolha.
- **Simular a história:** antes e depois do Pacto (com ou sem a cena), rumo a Büdun, entrada na floresta, missões automáticas, fim do capítulo, poção no atalho e Restaurar.
- **Reinício:** só a orientação, sem tocar no progresso.

As simulações ficam no Laboratório e não dão prêmio. O save da Aventura ficou idêntico depois delas.

## 8. Compatibilidade com saves

- O formato principal do save não mudou. A orientação guarda os dados dela numa entrada própria.
- Num save antigo, o jogo reconhece missões, Pacto, regiões e nível. As dicas do que já foi vivido são marcadas como vistas.
- Os atalhos de quem já joga não são alterados.
- Testado com cinco saves feitos antes desta atualização, do começo ao fim da história. Missões, moedas, poções e atalhos ficaram iguais, e nenhuma dica básica se repetiu.

## 9. Resultados dos testes

**Como ler:** *automático* é o jogo rodando de verdade, num navegador sem placa de vídeo. *Visual* é foto da tela conferida. *Código* é só leitura.

### Os 22 cenários pedidos

| # | Cenário | Tipo | Resultado |
|---|---|---|---|
| 1 | Aventura nova, primeira missão recomendada | Automático | Passou com as 4 armas iniciais |
| 2 | Poção no 1º atalho em aventura nova | Automático | Passou, sem criar nem gastar poção |
| 3 | Elementalista disponível sem as missões da vila | Automático | Passou |
| 4 | Pacto antes das missões da vila | Automático, robô | Passou |
| 5 | Pacto e vila intercalados | Automático, robô | Passou |
| 6 | Missões da vila antes do Pacto | Automático, robô | Passou |
| 7 | Floresta visitada antes do Pacto | Automático | Passou: o progresso é reconhecido |
| 8 | Despedida e caminho até a floresta | Automático e visual | Passou |
| 9 | Quatro missões da floresta | Automático | Passou, 430 AC uma única vez |
| 10 | Missões da floresta em ordens diferentes | Automático | Passou em 2 ordens |
| 11 | Escolha manual, 3 no quadro, tirar da tela | Automático | Passou |
| 12 | Conclusão atualiza quadro, seta e marcas | Automático | Passou |
| 13 | Atalho vazio recebe a poção | Automático | Passou |
| 14 | Atalhos já configurados ou esvaziados à mão | Automático | Passou: nada muda |
| 15 | Fechar e reabrir no meio da orientação | Automático | Passou |
| 16 | Saves antigos | Automático | Passou com 5 saves |
| 17 | Fim do capítulo | Automático e visual | Passou |
| 18 | Fim não se repete e aceita missão futura | Automático | Passou |
| 19 | Dicas: ocasião, espera, desligar, reler, morte | Automático | Passou |
| 20 | Central DEV isolada da Aventura | Automático | Passou, 35 de 35 controles |
| 21 | Prêmios sem repetição | Automático | Passou |
| 22 | Telas de celular, tablet e computador | Automático e visual | Passou em 13 tamanhos, de 360 × 640 a 1920 × 1080 |

### Jornada completa sem DEV

Um robô jogou uma aventura nova usando só direcional, ataque e botões, até entrar na Guilda. Não morreu, recebeu a mensagem do capítulo uma vez e manteve a poção no atalho. A jornada foi jogada em trechos, com o save passando de um para o outro.

O robô segue um roteiro. Ele prova que o caminho funciona, não que uma pessoa o entende.

### Regressão

| Grupo | Resultado |
|---|---|
| Testes da Atualização 01 (todos os 11) | Passaram. Dois precisaram de ajuste, explicado abaixo |
| 17 baterias antigas (combate, armas, maestria, estamina, atalhos, itens, criaturas, saves) | 0 falhas no resultado final |
| Aba Jornada da Central | 63 de 63 |
| Aba Mundo da Central | 67 de 68. A falha é do próprio teste no botão do mapa e já existia |

- **Testes ajustados:** esperavam o quadro vazio logo no começo. Agora a mãe entra nele sozinha, de propósito.
- **Bateria que falhou na primeira vez:** `c2`, com 2 falhas de tempo de espera do teste. Repetida, deu 20 de 20.
- **Depois da jornada do robô, o jogo ainda mudou em dois detalhes do Diário:** o ícone da pesca e a rolagem dos filtros. Os testes de primeira arma, dicas, floresta, despedida e capítulo foram repetidos na versão final. A jornada inteira, não.

## 10. Problemas encontrados e corrigidos

Todos apareceram durante esta atualização e foram corrigidos antes da entrega.

| Problema | Correção |
|---|---|
| No templo, a seta apontava para a mãe | O Pacto tem prioridade depois de encontrar o Elementalista |
| "Reconstruir a vila" impedia o fim do capítulo | Conta como atividade restante |
| Dicas encostavam em botões em celulares pequenos e no tablet em pé | Nova posição nesses formatos |
| Um ajuste de tela da Atualização 01 afetava outro elemento com o mesmo nome | Restrito ao elemento certo |
| No celular, o filtro aberto do Diário podia ficar fora da vista | A faixa rola até ele |
| "Pescar" aparecia com ícone de missão | Usa a vara de pesca |

## 11. Pendências

- Telas de 320 px de largura continuam apertadas, como na Atualização 01.
- A história depois do Sir Towerfield não existe ainda. O capítulo termina ali, como pedido.
- Os 34 problemas ainda abertos da auditoria não foram tratados aqui.
- Nada da lista de limites foi iniciado: bosses, Golem de Basalto, regiões, armas, economia, multiplayer, montarias, Essências, clima automático, continuação da história, tiers e balanceamento.

## 12. Testes que não puderam ser realizados

- **Aparelho físico:** Xiaomi Pad 7 ou qualquer celular. Toque em vidro, conforto dos botões e leitura das dicas ao sol ou à distância.
- **FPS, calor e bateria:** o navegador de teste não tem placa de vídeo, então nenhum número seria confiável.
- **Compreensão por uma pessoa nova no jogo:** só alguém jogando pela primeira vez pode confirmar.
- **Safari e Firefox:** os testes rodaram só no Chromium.
