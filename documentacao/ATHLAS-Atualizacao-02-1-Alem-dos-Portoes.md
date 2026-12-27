# ATHLAS: Atualização 02.1, Além dos Portões

Relatório final do Capítulo 1, reunindo as Partes 1, 2 e 3. 26/12/2026.

O capítulo está completo, do portão fechado até a vila reconstruída. Um robô jogou a história inteira sem DEV com cada uma das 4 armas iniciais, e uma quinta vez concluindo Tobias. Nenhum aparelho físico foi testado e o desempenho não foi medido.

## 1. O que foi implementado

| Parte | Conteúdo |
|---|---|
| 1 | Portão com cinco estados, reconstrução de 5 obras sem ferro, moinho por último, XP da vila até o LV 6, animais da vila, falas por momento do capítulo |
| 2 | Arco do Tobias em 10 etapas, 15 boatos, Adagas do Velho Caçador, estrutura de identidade por arma |
| 3 | Despedida com os 16 moradores, conferência de ferramentas, primeira saída, etapas do ferro, cena da vila inteira, aba nova na Central |

### A despedida

- Aldren dá a autorização e pergunta se é agora. Dá para adiar e voltar depois, falando com ele ou examinando o portão.
- Os 16 moradores aparecem em duas fileiras, sem sobreposição e com a estrada livre. A rotina de cada um para durante a cena e volta no fim.
- A cena acontece uma vez por aventura e dura cerca de 1 min 35 s no ritmo do robô.
- Pular executa as mesmas mudanças: ferramentas, portão, saída, rotinas e objetivo novo.
- Se o jogo fechar antes de o portão abrir, a cena recomeça do início na próxima vez.

### Ferramentas de Tobias

Ele confere machado, picareta e faca. Vale para qualquer aventura, com ou sem a missão dele.

| Situação | O que acontece |
|---|---|
| Já tem uma do tipo, básica ou melhor | Nada muda |
| Está só no baú | Vem do baú para a mochila |
| Não tem nenhuma | Recebe a de pedra. A picareta de pedra minera ferro |

Enxada, regador e vara ficaram de fora, porque a expedição não precisa deles.

### Primeira expedição

- Ao sair, Além dos Portões vira o objetivo da seta, com rumo aos veios da Mata Fechada.
- A missão mostra minério, carvão, lingotes, tábuas e moinho. As quatro primeiras contam o que está na mochila, no baú e no próprio moinho, então fundir ou guardar não faz a conta voltar.
- O Elementalista só aparece depois da primeira saída. Quem já tinha essa missão aberta não a perde.
- Depois do Pacto, a seta volta para o moinho. Antes desta parte, ela passava direto para a jornada da floresta.
- Com o moinho pronto, Aldren declara a vila reconstruída em uma cena curta, que também pode ser pulada.

## 2. Mudanças narrativas, missões e diálogos

- **Missões novas:** Além dos Portões (principal, 10 objetivos) e Um Homem de Coragem (especial de Tobias, 10 etapas).
- **Cenas novas:** o moinho parado, a despedida e a vila inteira.
- **Maioridade:** Aldren reconhece os 17 anos diante de todos, antes de abrir o portão.
- **Falas na Parte 3:** 28 na despedida, 9 na cena do moinho e uma nova para cada um dos 16 moradores depois da vila pronta.
- **Tobias:** a causa verdadeira do acidente continua sem ser contada.

## 3. Progressão

A curva não mudou: 100 + 150 + 200 + 250 + 300 = **1.000 XP** do LV 1 ao LV 6.

| Origem dentro da vila | XP |
|---|---|
| Primeira arma | 50 |
| Cerca 60, Ponte 90, Barraca 90, Oficina 110, Celeiro 120 | 470 |
| Missão Reconstruindo Nosso Lar | 150 |
| Descobrir a falta de ferro | 40 |
| **Obrigatório** | **710** |
| Um Homem de Coragem: 10 por etapa e 50 no fim | 150 |
| Primeira fabricação de 12 receitas | até 120 |
| Missões dos moradores | 215 |
| Treino no quintal | até 80 |
| Peixe novo 12, colheita 5, encomenda 15 | variável |
| Ganso 10, galinha 5, pato 5, coelho 4, ave 4 | renovável |

Sobram 290 XP à escolha do jogador. A Parte 3 não acrescentou XP nem mudou preço, dano ou vida.

### Tempo observado

Tempo de jogo do robô, contado desde o começo da aventura. Ele lê cada fala em 1,4 s e não se perde, então uma pessoa leva mais.

| Aventura | LV 6 | 15 minérios na mochila | Moinho pronto |
|---|---|---|---|
| Espada, com Pacto antes do moinho | 20,7 min | 27,7 min | 35,4 min |
| Adagas | 18,6 min | 26,1 min | 29,2 min |
| Arco | 13,7 min | 25,1 min | 28,0 min |
| Manoplas | 16,1 min | 24,5 min | 29,0 min |
| Espada, concluindo Tobias | 20,8 min | 31,4 min | 36,2 min |

- **Com Tobias:** o arco terminou no LV 5, a 8 XP do LV 6. Um ganso bastou para completar.
- **Sem Tobias:** o robô precisou de 6 a 8 minutos de animais para sair do LV 5.

## 4. Animais, arma e identidade

- **Animais da vila:** ganso, galinha, pato, coelho e ave. Voltam em 2 minutos. Acima do LV 6, valem 25% do XP.
- **Adagas do Velho Caçador:** T1, Incomum, LV 1 a 30. O Passo de Lado vai mais longe e recarrega antes. O Contragolpe soma 25% no golpe depois da esquiva, ou 50% se ela evitou um ataque.
- **Identidade por arma:** a estrutura separa movimento, habilidades, animações, esquiva, passiva, especialidade e árvore pelo ID da arma. Só as adagas novas a usam. As outras não mudaram.

## 5. Central de Desenvolvimento

Nenhum controle foi removido. São três abas do capítulo, e tudo que simula história só funciona no Laboratório.

| Aba | Controles | Cobre |
|---|---|---|
| Portão e Reconstrução | 55 | Portão, nível mínimo, falta de ferro, XP das atividades, falas, recomeçar o capítulo |
| Tobias e Adagas | 46 | Etapas, perna, horta, boatos, entrega das adagas |
| Despedida e Expedição (nova) | 43 | Despedida inteira e pulada, ferramentas, primeira saída, ferro, obras uma a uma, reiniciar a reconstrução, retorno com ferro, reconstrução completa, animais, confiança de Tobias |

## 6. Compatibilidade com saves

- Quem já saía da vila continua livre, sem a cena da despedida, e pode jogar Tobias.
- Quem nunca saiu entra no capítulo.
- Save da Parte 1 com o portão aberto segue de onde estava.
- Save com o moinho já pronto não recebe a cena da vila inteira.

## 7. Testes

### Automáticos, em navegador isolado

| Teste | Resultado |
|---|---|
| Aventura nova sem DEV até o moinho, com espada, adagas, arco e manoplas | 4 de 4 |
| A mesma aventura concluindo Tobias | Certo |
| Pacto feito antes do moinho, e moinho depois (com a espada) | Certo |
| Despedida inteira: 16 moradores, nenhum sobreposto, ferramentas certas | Certo |
| Despedida pulada no escuro, no meio das falas e com o portão já aberto | 3 de 3 |
| Fechar o jogo no meio da despedida e no meio da festa | Certo |
| Salvar e reabrir em 8 momentos, de Aldren à vila pronta | 8 de 8 |
| Ferro antes da saída: nenhuma fonte na vila, nenhuma venda no Bram | Certo |
| Conta do ferro com minério, lingote, baú e entrega parcial | Certo |
| Tobias: pesca e peixe assado feitos de verdade, horta, lições e entrega única | Certo |
| Saves antigos reais (7) e saves da Parte 1 (2) | 9 de 9 |
| Central: abas Despedida e Expedição e Portão e Reconstrução | 98 de 98 |

As partidas foram divididas em trechos, cada um continuando o save do anterior. Nas etapas 6 a 10 de Tobias, o robô foi levado direto a alguns lugares, em vez de andar até eles. O Pacto antes do moinho foi jogado só com a espada; nas outras aventuras, o moinho veio antes.

### Conferido só no código

- Textos no plural, para quando houver mais de um jogador.
- Aviso de região nova, que usa o mesmo painel de local descoberto.

### Pendente de aparelho físico

- Leitura das falas e enquadramento da despedida no celular e no Xiaomi Pad 7.
- Desempenho com os 16 moradores juntos.

## 8. O LV 6 deixou o lado de fora fácil?

**Para o robô, sim.** Nada foi alterado, é só o registro. Ele saiu no LV 6, com arma de madeira, 500 de vida e 5 pontos sem gastar.

| Inimigos | Espada | Adagas | Arco | Manoplas |
|---|---|---|---|---|
| 1 Lobo | 7,5 s, vida 472 | 8,9 s, 500 | 4,2 s, 500 | 5,6 s, 500 |
| 3 Lobos | 18,1 s, 464 | 20,4 s, 464 | 24,2 s, 500 | 11,9 s, 500 |
| 3 Javalis | 18,3 s, 479 | 16,5 s, 469 | 13,5 s, 500 | 17,1 s, 500 |
| 1 Múgo | 12,5 s, 500 | 10,8 s, 500 | 5,7 s, 458 | 9,4 s, 500 |
| 3 Múgos | 41,3 s, 335 | 41,6 s, 464 | 26,4 s, 393 | 27,3 s, 500 |

O número é a menor vida durante a luta. Não houve nenhuma queda nas cinco aventuras. O robô desvia de quase todo ataque anunciado, então uma pessoa vai sofrer mais. Vale decidir o balanceamento depois de jogar.

## 9. Problemas encontrados

**Corrigidos nesta parte**

- Depois do Pacto, a seta abandonava o moinho.
- Árvores cobriam moradores e a câmera nas falas da despedida. Posições e ângulos foram refeitos.

**Em aberto**

- Falhas antigas da Katana, das criaturas da floresta e do mapa, vistas na bateria antiga, continuam sem investigação.
- A casa de Tobias não tem interior. A limpeza é em volta dela.

## 10. Assets provisórios

- Os 16 moradores e os animais da vila são formas provisórias com contorno.
- Os retratos das conversas são silhuetas.
- A Floresta de Büdun usa um ícone simples no aviso de região.
- As cenas novas usam sons que o jogo já tinha.
