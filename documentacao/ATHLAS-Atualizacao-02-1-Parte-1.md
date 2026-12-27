# ATHLAS: Atualização 02.1, Parte 1 de 3

**Capítulo 1, Além dos Portões:** portão, reconstrução, moinho, XP e fauna. 26/12/2026.

A cópia de segurança `ATHLAS-2026-12-26-antes-da-atualizacao-02-1.tar.gz` foi feita antes da primeira mudança.

## XP até o LV 6

A curva não mudou: do LV 1 ao 6 são 100 + 150 + 200 + 250 + 300 = **1.000 XP**. Antes, a vila pagava só 230, e 80 deles agora ficam do lado de fora.

| Origem dentro da vila | XP |
|---|---|
| Fabricar a primeira arma | 50 |
| Cerca da Mãe 60, Ponte 90, Barraca 90, Oficina 110, Celeiro 120 | 470 |
| Missão Reconstruindo Nosso Lar | 150 |
| Descobrir a falta de ferro no moinho | 40 |
| **Caminho obrigatório** | **710** |
| Primeira fabricação de 12 receitas, 10 cada (30 a 40 saem sozinhas no caminho) | até 120 |
| Missões dos moradores | 215 |
| Treino: 10 por arma, 5 por arma testada, 20 pela esquiva | até 80 |
| Peixe de espécie nova 12, colheita 5, encomenda 15 | variável |
| Animais: ganso 10, galinha e pato 5, coelho e ave 4 | cerca de 100 por volta |

- Faltam cerca de 250 XP depois do caminho obrigatório, à escolha do jogador.
- Tudo é pago uma vez, menos colheita, encomenda e animais, que são a fonte renovável. A partir do LV 6 os animais valem 25%.
- Os 150 XP de Tobias estão reservados para a Parte 2 e ainda não são pagos.
- A Maestria continua separada.

**Partidas automáticas do começo, sem DEV:** só com o obrigatório e animais, LV 6 aos 19 min. Com missões, fabricação e treino, sem caçar, LV 6 aos 26 min. É o tempo de um robô, que não lê diálogos nem se perde: uma pessoa leva mais.

## O que mudou

| Parte | Como ficou |
|---|---|
| Portão | Cinco estados salvos. Fechado, segura passagem, colisão, viagem rápida, sino, atalhos de região e renascimento. Examinar mostra os 6 requisitos e a seta para o que falta. No Laboratório a passagem é livre |
| Primeira arma | É preciso acertar um golpe com cada uma das 4 armas antes de fabricar. O número muda na Central, de 0 a 4 |
| Reconstrução | Cinco essenciais, todas sem ferro e com material de dentro da vila. O Moinho fica por último. Há 12 pontos novos de madeira solta, que não pedem machado |
| Moinho | Cena com Caio e Bram depois das cinco. A receita não mudou: 15 Tábuas e 5 Lingotes |
| Ferro | Nenhuma loja, serviço, encomenda, prêmio ou fonte da vila entrega antes da saída. Bram volta a vender depois do primeiro minério trazido de fora. Na primeira expedição, cada veio rende o máximo |
| Missões | Nova missão principal, Além dos Portões. Pegadas Estranhas e o Pacto só começam depois da saída |
| Animais | Ganso avança com aviso e desiste logo. Galinha e coelho mudam de rumo na fuga. Pato vive perto da água. Ave voa. Os da vila se espantam e voltam em 2 min, sem deixar material. São cilindros provisórios com nome |
| Moradores | Falas novas para os 16, em cinco momentos do capítulo |
| Central | Aba Portão e Reconstrução, com 55 controles |

## Saves antigos

- Quem já saiu da vila, tem Pacto ou já avançou nas missões de fora: portão aberto e nada muda.
- Quem nunca saiu: o portão fecha e o capítulo começa, com o XP do que já tinha feito pago uma vez.

Conferido com 8 saves reais de antes desta atualização.

## Testes

Automáticos, em navegador isolado. Nenhum aparelho físico foi testado e o desempenho não foi medido.

| Teste | Resultado |
|---|---|
| Teste final na versão entregue: portão, 5 obras, XP, 5 animais, saída e volta, save com Pacto | 5 de 5 |
| Bloqueio do portão com contraprova: 12 saídas testadas com ele fechado e depois aberto | Certo |
| Capítulo inteiro, do moinho recusado até a missão concluída | 10 de 10 |
| Animais: comportamento, volta, paz em casa e em cena | 7 de 7 |
| As 4 armas iniciais contra os animais | Todas espantam ganso, galinha, pato e coelho. A ave, que voa, só o arco derrubou |
| Celular deitado, celular em pé e tablet: tela do portão e Reconstrução | 6 de 6 |
| Suítes das Atualizações 01 e 02 | 126 e 74 conferências, sem falha. Três expectativas foram ajustadas à regra nova |
| Central: abas Portão, Orientação e Jornada | 153 controles, sem defeito |

### Bateria antiga: interrompida a pedido

Rodaram 32 baterias: 19 sem falha e 13 com falha. **Nada foi corrigido nem repetido depois disso.**

| Bateria | Situação |
|---|---|
| `g1`, `j4`, `k3`, `ma1`, `fo_t` | Já falhavam antes, por seguirem regras de etapas antigas |
| `fa1`, `fa3`, `g2` | Provável regra nova: a vila agora tem animais, e Bram esconde o ferro |
| `kat2`, `kat4` (Katana) | **Não investigadas.** O teste escolhe a criatura mais próxima como alvo, e agora ela pode ser um animal da vila. É a causa provável, não confirmada |
| `cr2`, `fa2` (criaturas da floresta), `gu1` (mapa) | **Não investigadas** |

As demais baterias antigas não rodaram nesta etapa.

## Abrir no PC

`ATHLAS-PC.html` é o jogo inteiro em um arquivo: abre com dois cliques, sem servidor e sem internet. O progresso dele é separado do ATHLAS. Ele é gerado por `ferramentas/montar-pc.py`.
