# ATHLAS: auditoria, parte 2 de 4: itens, economia, mundo e criaturas

- **Versão auditada:** a mesma da parte 1 (`index.html` de 2.685.213 bytes, sha256 `0f6a5b8abcc2…`).
- **Código e saves:** nada foi alterado. Os testes rodaram numa cópia isolada, em navegador automatizado, com save descartável.
- **Aparelhos físicos:** nenhum foi testado.

## Como ler

✅ funcional | 🟡 parcial | 🔴 não implementado | 🧪 só para testes | ⚠️ com problemas | 🔗 sem integração completa | ❓ não verificado

**Prova:** **G** = testado em gameplay na cópia isolada; **C** = só leitura de código; **G+C** = as duas.

## Principais achados

| # | Estado | Achado | Prova |
|---|---|---|---|
| 1 | ⚠️ | **O clima e as estações nunca mudam sozinhos.** Em 6 dias de jogo seguidos ficou sempre verão e tempo limpo. Só mudam quando o jogador escolhe no painel de Ambiente, que está aberto na Aventura. Efeitos: a Enguia Voltaica (tempestade) e o Rei do Lago (chuva) só existem para quem mexe no painel, as estações da horta viram escolha livre e um toque em "Chuva" rega tudo de graça | G+C |
| 2 | 🔴 | **O Golem de Basalto não existe.** A arena dele, na Ravina, está vazia, e os 2 baús dourados respondem para sempre "Selado pelo Golem de Basalto" | G+C |
| 3 | 🔴 | **Tôkko e Kóru não existem no jogo.** Tôkko não aparece em nenhum trecho do código. Kóru só é citado como "falta" em duas peças futuras | C |
| 4 | 🔴 | **A Vila dos Woodanyks não tem habitantes nem comércio.** São 4 cabanas fechadas e 3 barracas que só podem ser examinadas uma vez, para a missão | G+C |
| 5 | 🔴 | **A Aldeia da Guilda Primitiva é só cenário:** totens e tendas, sem NPC, criatura, recurso, missão ou interação | G+C |
| 6 | 🔴 | **A Sela de Montaria não serve para nada ainda.** É o único conteúdo da Passagem Secreta, e não há montarias | G+C |
| 7 | ⚠️ | **O Osso tem origem falsa.** O texto diz "Ossadas e baús", mas nada no mundo o entrega: só se compra de Tobias. Também não entra em receita nenhuma | C |
| 8 | 🔗 | **Nove materiais não entram em receita nem aprimoramento** e servem só para vender, presentear ou encomenda: Cola, Pena, Presa Sônica, Membrana da Tempestade, Fragmento mineral, Glândula venenosa, Pelagem do Pântano, Cauda Mímica e Gelatina Venenosa | C |
| 9 | ⚠️ | **Itens com texto desatualizado:** 13 itens ainda dizem "Fabricação (em breve)" (lista em 1.5) | C |
| 10 | ⚠️ | **Janela de duplicação de 0,5 s.** O drop é salvo no instante da morte, mas a morte só é gravada quando o corpo some. Recarregar nesse meio segundo devolve o monstro vivo e mantém itens e XP. Difícil de fazer e pouco rentável | G |
| 11 | ⚠️ | **Recursos naturais voltam pelo relógio do aparelho.** Adiantar o relógio do tablet faz árvores e minérios voltarem na hora. Criaturas, lojas e horta usam o tempo do jogo e não sofrem disso | C |
| 12 | ⚠️ | **Há pontos de pesca sem peixe.** O riacho só tem Truta Azul de manhã, e as 6 nascentes da mata só têm peixe em tempestade. Fora disso, o jogador espera e nada morde | G |
| 13 | ⚠️ | **Aprimorar no Bram é caro para o que o jogo paga.** Levar uma arma do LV 1 ao 30 custa de 41 mil a 77 mil AC; todas as missões juntas dão 1.015 AC | G+C |
| 14 | ⚠️ | **Um Besouro de Basalto (elite) está ao alcance antes de qualquer névoa,** no ponto `rav-4`, a oeste da Ravina | G+C |
| 15 | ✅ | **Nenhum exploit de dinheiro infinito.** Foram testadas todas as compras, vendas, recompras, receitas e serviços com o maior desconto e o maior bônus possíveis | G |
| 16 | ✅ | **Nenhuma dependência circular** e nenhuma região presa: com as duas névoas abertas, tudo que o mapa oferece é alcançável | G |

---

# 1. Inventário e consumíveis

São **136 itens** cadastrados. Preços são os de tabela, sem desconto; "Compra" é quanto o jogador paga e "Venda" é quanto recebe, em AC. Todo item tem nome, descrição, categoria e raridade.

Empilhamento: a pilha é só visual. O limite real por item é 9.999; ferramentas, armas, armaduras, runas e itens-chave são únicos. Não há limite de espaço nem de peso na mochila.

## 1.1 Todos os itens

### Recurso natural (32)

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

### Material processado (11)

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

### Material de criatura (24)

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

### Consumível (20)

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

### Ferramenta (10)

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

### Peixe (8)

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

### Arma (17)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Manopla com Espinhos | `arma_manopla` | Arma | incomum | Loja: Bram | equipar | Sequência de socos (ver Parte 1) | único | 450 em Bram | 160 | definitivo | — | ✅ |
| Espada com Lâmina Larga | `arma_espada` | Arma | comum | Loja: Bram | equipar | Corte amplo (ver Parte 1) | único | 420 em Bram | 150 | definitivo | — | ✅ |
| Pistola | `arma_pistola` | Arma | incomum | Loja: Bram | equipar | Disparo rápido (ver Parte 1) | único | 620 em Bram | 220 | definitivo | — | ✅ |
| Besta | `arma_besta` | Arma | incomum | Loja: Tobias | equipar | Virote (ver Parte 1) | único | 620 em Tobias | 220 | definitivo | — | ✅ |
| Lança | `arma_lanca` | Arma | incomum | Loja: Bram | equipar | Estocada (ver Parte 1) | único | 480 em Bram | 170 | definitivo | — | ✅ |
| Duas Adagas | `arma_adagas` | Arma | incomum | Loja: Bram | equipar | Cortes rápidos (ver Parte 1) | único | 450 em Bram | 160 | definitivo | — | ✅ |
| Presas da Tempestade | `arma_presas` | Arma | lendário | Prêmio da 1ª vitória contra a Voltriz | equipar | Garras de raio (ver Parte 1) | único | não vende em loja | não pode vender | definitivo | — | ✅ |
| Espada de Madeira | `arma_espada_madeira` | Arma | comum | Escolha da primeira arma; Receita; Loja: Otto | equipar | Sequência de cortes (ver Parte 1) | único | 60 em Otto | 18 | definitivo | 3× Madeira, 1× Corda (Bancada) | ✅ |
| Adagas de Madeira | `arma_adagas_madeira` | Arma | comum | Escolha da primeira arma; Receita; Loja: Tobias | equipar | Cortes alternados (ver Parte 1) | único | 50 em Tobias | 15 | definitivo | 2× Madeira, 1× Corda (Bancada) | ✅ |
| Arco de Madeira | `arma_arco_madeira` | Arma | comum | Escolha da primeira arma; Receita; Loja: Tobias | equipar | Tiro de arco (ver Parte 1) | único | 65 em Tobias | 20 | definitivo | 2× Madeira, 2× Corda (Bancada) | ✅ |
| Manoplas de Madeira | `arma_manopla_madeira` | Arma | comum | Escolha da primeira arma; Receita; Loja: Otto | equipar | Sequência de socos (ver Parte 1) | único | 60 em Otto | 18 | definitivo | 3× Madeira, 2× Corda (Bancada) | ✅ |
| Katana | `arma_katana` | Arma | incomum | **nenhuma na Aventura** | equipar | Sequência do Samurai (ver Parte 1) | único | não vende em loja | não pode vender | definitivo | — | 🧪 sem obtenção na Aventura |
| Foice de Combate | `arma_foice_combate` | Arma | incomum | **nenhuma na Aventura** | equipar | Dança da Ceifa (ver Parte 1) | único | não vende em loja | não pode vender | definitivo | — | 🧪 sem obtenção na Aventura |
| Manoplas de Slime | `arma_manopla_slime` | Arma | raro | Receita | equipar | Sequência de socos (ver Parte 1) | único | não vende em loja | 120 | provisório | 12× Gelatina de Slime, 1× Núcleo de Slime, 2× Couro (Bancada) | ✅ |
| Adagas Lupinas | `arma_adagas_lupinas` | Arma | raro | Receita | equipar | Cortes rápidos (ver Parte 1) | único | não vende em loja | 150 | provisório | 6× Presa, 3× Lingote de ferro, 2× Couro (Bigorna) | ✅ |
| Manoplas de Basalto | `arma_manopla_basalto` | Arma | épico | Receita | equipar | Sequência de socos (ver Parte 1) | único | não vende em loja | 330 | provisório | 8× Carapaça de Basalto, 2× Chifre resistente, 4× Lingote de ferro (Bigorna) | ✅ |
| Arco Silvestre | `arma_arco_silvestre` | Arma | raro | Receita | equipar | Tiro de arco (ver Parte 1) | único | não vende em loja | 180 | provisório | 5× Madeira tratada, 6× Fibra resistente, 2× Tendão (Bancada) | ✅ |

### Armadura (7)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Armadura de Ferro Lisa | `armadura_1` | Armadura | comum | Loja: Bram | equipar | 40% de defesa | único | 580 em Bram | 200 | definitivo | — | ✅ |
| Vanguarda do Cristal do Vazio | `armadura_2` | Armadura | épico | **nenhuma na Aventura** | equipar | 40% de defesa | único | não vende em loja | não pode vender | definitivo | — | ⚠️ sem obtenção em aventura nova |
| Armadura Sentinela de Slime | `armadura_3` | Armadura | raro | Receita | equipar | 20% de defesa | único | não vende em loja | não pode vender | definitivo | 20× Gelatina de Slime, 1× Núcleo de Slime, 3× Tecido (Bancada) | ✅ |
| Armadura do Lobo | `armadura_4` | Armadura | raro | Receita | equipar | 15% de defesa | único | não vende em loja | 200 | provisório | 12× Pelagem de Lobo, 6× Couro, 4× Corda (Bancada) | ✅ |
| Armadura do Morcego da Tempestade | `armadura_5` | Armadura | épico | Receita | equipar | 20% de defesa | único | não vende em loja | 380 | provisório | 15× Escama de Voltrix, 6× Membrana de Morcego, 1× Núcleo de Tempestade (Bigorna) | ✅ |
| Armadura do Besouro de Basalto | `armadura_6` | Armadura | épico | Receita | equipar | 45% de defesa | único | não vende em loja | 480 | provisório | 15× Carapaça de Basalto, 6× Lingote de ferro, 4× Couro (Bigorna) | ✅ |
| Armadura da Mata | `armadura_7` | Armadura | raro | Receita | equipar | 15% de defesa | único | não vende em loja | 220 | provisório | 12× Pelagem vegetal, 8× Fibra resistente, 3× Tecido (Bancada) | ✅ |

### Runa (6)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lâmina Afiada | `runa_lamina` | Runa | raro | Receita | equipar | +15% ATK | único | não vende em loja | 55 | provisório | 4× Escama de Voltrix (à mão) | ✅ |
| Botas Leves | `runa_botas` | Runa | raro | Receita | equipar | +10% Vel. Mov | único | não vende em loja | 55 | provisório | 4× Escama de Voltrix (à mão) | ✅ |
| Núcleo Voltaico | `runa_voltaico` | Runa | épico | Receita | equipar | +20% Elementaria | único | não vende em loja | 200 | provisório | 3× Escama de Voltrix, 1× Núcleo de Tempestade (à mão) | ✅ |
| Vigor | `runa_vigor` | Runa | raro | Receita | equipar | +100 HP | único | não vende em loja | 70 | provisório | 5× Escama de Voltrix (à mão) | ✅ |
| Pulso Rápido | `runa_pulso` | Runa | raro | Receita | equipar | +10% Vel. de ATK | único | não vende em loja | 80 | provisório | 6× Escama de Voltrix (à mão) | ✅ |
| Olho da Tempestade | `runa_olho` | Runa | épico | Receita | equipar | +10% Crítico Elemental | único | não vende em loja | 320 | provisório | 2× Núcleo de Tempestade (à mão) | ✅ |

### Item-chave (1)

| Nome | ID | Categoria | Raridade | Origem real | Utilidade | Efeito | Empilhamento | Compra | Venda | Ícone | Receita | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sela de Montaria | `sela` | Item-chave | lendário | Achada na Passagem Secreta | **nenhuma ainda** | — | único | não vende em loja | não pode vender | definitivo | — | 🔴 obtida, mas sem função |

## 1.2 Consumíveis em uso

Cada um foi usado de verdade, com 100 de vida e 20 de estamina.

| Item | Efeito medido | Duração | Recarga (grupo) | Usar de novo em seguida | Gastou | Estado |
|---|---|---|---|---|---|---|
| Poção de Vida | +200 de vida | na hora | 15 s (Poção de Vida) | Recarga: 15 s | 1 de 2 | ✅ G |
| Elixir Elemental | dano elemental ×1,3 (visto na Parte 1: 635 → 826) | 20 s | 30 s (Elixir) | Recarga: 30 s | 1 de 2 | ✅ G |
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

- **Refeição e bebida:** uma de cada por vez. Comer outra substitui; a mesma renova o tempo (G).
- **O tempo da comida** só corre com o jogador no comando: para em menu, conversa, cena e personalização (G).
- **Recargas** são do grupo do item, nunca do slot: trocar de slot não zera (G).

## 1.3 Verificações do inventário

| Sistema | Estado | Comportamento real | Prova |
|---|---|---|---|
| Slots de acesso rápido | ✅ | 4 na tela, estrutura para 8; teclas 1 a 4 trocáveis; tocar, segurar e arrastar | G |
| Vinculação | ✅ | o slot guarda o item, não a quantidade; só entram itens de uso (madeira é recusada) | G |
| Slots começam vazios | 🟡 | numa aventura nova o jogador tem 2 poções e 1 elixir, mas nenhum slot preenchido | G |
| Reabastecimento automático | ✅ | acabou o item, o slot continua vinculado; quando entra mais na mochila, volta a funcionar | G |
| Baú da casa | ✅ | sem limite de espaço; guarda e devolve sem perder nem criar; recusa item-chave e quantidade negativa | G |
| O que o baú não conta | 🔗 | material no baú não vale para fabricar, entregar missão nem encomenda; armas, armaduras e runas não podem ser guardadas | C |
| Ferramentas repetidas pelo baú | ⚠️ | guardar o machado permite fabricar outro. Não é lucro: custa material igual | G |
| Ferramentas automáticas | ✅ | machado, picareta, faca, enxada, regador, foice e vara entram sozinhos na mão; a melhor é escolhida | G |
| Durabilidade | 🔴 | não existe, por decisão do projeto | C |
| Alimentos, bebidas, poções, elixir, antídoto | ✅ | 23 consumíveis, todos com efeito real | G |
| Buffs temporários | ✅ | 12 refeições e bebidas de 10 min e o Elixir de 20 s | G |
| Proteger item da venda | ✅ | item protegido não é vendido nem usado sozinho pela Cozinha | G+C |
| Ordenar e filtrar | ✅ | recentes, nome, quantidade e raridade; 9 filtros | C |
| Descartar item | 🔴 | não há como jogar fora; só vender, usar, dar ou guardar | C |

## 1.4 Itens sem função, sem origem, sem ícone ou sem integração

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

## 1.5 Textos desatualizados

Ainda dizem "Fabricação (em breve)" (13): Cristal bruto, Osso, Pena, Tábua, Cola, Presa Sônica, Fragmento Voltaico, Membrana da Tempestade, Fragmento mineral, Glândula venenosa, Pelagem do Pântano, Cauda Mímica, Gelatina Venenosa. A Sela diz "Montarias (em breve)", o que está correto (C).

---

# 2. Coleta e fabricação

## 2.1 Recursos coletáveis

Quantidade e chance foram conferidas colhendo as fontes no jogo. Toda fonte guarda o próprio tempo de volta no save.

| Origem | Localização (fontes por região) | Total | Ao alcance antes das névoas | Ferramenta | Tempo medido | Quantidade | Chance | Regeneração | Utilização (exemplos) | Estado |
|---|---|---|---|---|---|---|---|---|---|---|
| Galho no chão | Mata Fechada 252, Vila de Amora 35, Arena das Brumas 10, Ninho da Tempestade 4 | 301 | 227 | nenhuma | 0,33 s | Galho 1 a 2 | Galho 100% | 2 min | Machado de Pedra; Enxada de Pedra; Foice Primitiva | ✅ G |
| Pedrinhas no chão | Mata Fechada 138, Vila de Amora 27, Arena das Brumas 12, Ninho da Tempestade 4, Ravina do Basalto 2 | 183 | 131 | nenhuma | 0,33 s | Pedra 1 a 2 | Pedra 100% | 2 min | Machado de Pedra; Enxada de Pedra; Picareta de Pedra | ✅ G |
| Capim alto | Mata Fechada 349, Vila de Amora 68, Arena das Brumas 11, Pântano Sombrio 10, Ninho da Tempestade 4 | 442 | 325 | nenhuma; Faca acelera | 0,6 s | Fibra vegetal 1 a 3, Semente 1 | Fibra vegetal 100%, Semente 30% | 3 min | Fertilizante Simples; Corda; Tecido | ✅ G |
| Arbusto | Mata Fechada 870, Pântano Sombrio 37, Vila de Amora 31 | 938 | 634 | nenhuma; Faca acelera | 0,6 s | Folha 1 a 3, Fruta 1, Semente 1 | Folha 100%, Fruta 25%, Semente 25% | 3 min | Fertilizante Simples; Curativo; Suco de Frutas; Poção de Estamina | ✅ G |
| Arbusto com frutas | Mata Fechada 471, Vila de Amora 21, Pântano Sombrio 20 | 512 | 332 | nenhuma | 0,87 s | Fruta 1 a 3, Semente 1 | Fruta 100%, Semente 30% | 5 min | Suco de Frutas; Poção de Estamina | ✅ G |
| Flor | Mata Fechada 212, Vila de Amora 43 | 255 | 197 | nenhuma | 0,77 s | Semente 1 a 2 | Semente 100% | 5 min | ver 1.1 | ✅ G |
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
| Cristal bruto | Ravina do Basalto 4, Mata Fechada 2 | 6 | 0 | Picareta (obrigatória), 5 golpes | 3,85 s | Cristal bruto 1 a 3 | Cristal bruto 100% | 40 min | ver 1.1 | ✅ G |

| Outras origens | Localização | Ferramenta | Quantidade | Chance | Regeneração | Estado |
|---|---|---|---|---|---|---|
| Colmeia | 3 na Mata Fechada: perto de (−61, 196), (178, 186) e (186, −120) | nenhuma | Mel 1 a 3 | 100% | 8 min de jogo; acorda 3 a 4 abelhas | ✅ G |
| Criaturas | ver parte 6 | arma | ver 6.3 | ver 6.3 | 2 a 15 min | ✅ G |
| Pesca | lago, riacho, 46 poças do Pântano, 6 nascentes | vara | 1 peixe | ver 4.3 | sem limite | ✅ G |
| Horta | Vila de Amora, 12 canteiros | enxada, regador | ver 4.1 | 100% | 1 a 4 dias | ✅ G |

- **Interrupção:** andar, atacar ou apanhar cancela a coleta sem gastar nada (G+C).
- **Descrição do Cristal e do Carvão:** dizem "Ravina do Basalto", mas há 2 cristais e 9 veios de carvão também na Mata em volta dela (G).

## 2.2 Progressão inicial, jogada do zero

Feita com as interações do jogo, de mãos vazias, na Vila de Amora e na mata próxima. Só a coleta somou 33 s, sem contar a caminhada.

| Passo | Resultado | Estado |
|---|---|---|
| Cortar árvore sem machado | recusa: "Você precisa de um Machado para cortar" | ✅ G |
| Galhos | 13 em 8 fontes | ✅ G |
| Pedras | 14 em 8 fontes | ✅ G |
| Fibras | 25 em 12 capins | ✅ G |
| Corda (à mão) | 8 cordas com 24 fibras | ✅ G |
| Machado de Pedra (à mão) | receita já descoberta ao juntar galho e pedra | ✅ G |
| Corte de árvores | 17 madeiras em 4 árvores | ✅ G |
| Picareta de Pedra (à mão) | feita | ✅ G |
| Sílex | há 4 pontos na margem do riacho da vila | ✅ G |
| Faca de Pedra | feita | ✅ G |
| Tábua (Bancada) | 2 feitas | ✅ G |
| Carvão (Fogueira ou Fornalha, 2 madeiras) | feito, sem precisar da Ravina | ✅ G |
| Mineração de ferro | 6 minérios em 4 veios da Mata Fechada, todos antes da 1ª névoa | ✅ G |
| Lingote (Fornalha) | 1 com 3 minérios e 1 carvão | ✅ G |
| Ferramentas avançadas | Picareta de Sílex pela missão do Bram; varas Tratada e Reforçada na Bancada | ✅ G |
| Machado de ferro ou melhor | não existe: o Machado de Pedra é o único | 🔴 C |

**Dependências circulares:** nenhuma. **Materiais impossíveis:** nenhum que uma receita peça. Conferido partindo só do que o mundo dá e repetindo as receitas até não aparecer nada novo (C), e fabricando todas as receitas (G).

## 2.3 Todas as receitas (61)

As 61 receitas foram feitas na estação certa: consumiram só os ingredientes e entregaram a quantidade prevista (G). Sem a receita descoberta ou sem material, todas recusaram.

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

- **Custo em AC:** fabricar por conta própria não custa moedas; só o serviço cobra taxa.
- **Moinho:** só funciona depois de reconstruído. Sem ele, a farinha sai à mão, mais devagar (G).
- **Estações na vila:** Bancada (casa, quintal e serraria), Lareira, Cozinha, Moinho, Fornalha, Bigorna e Mesa de Alquimia. Na Arena das Brumas: Bancada, Fogueira e Fornalha (G).
- **Receita sem uso:** a da Cola funciona, mas nenhuma outra receita pede Cola (🔗).

---

# 3. Economia e profissões

## 3.1 Sistemas

| Sistema | Estado | Comportamento real | Prova |
|---|---|---|---|
| Athlas Coins | ✅ | começa com 0; cada operação grava inteira ou volta tudo | G |
| Compra | ✅ | 92 das 93 ofertas testadas: 91 cobraram o preço certo e 1 foi recusada porque o jogador já tinha o item | G |
| Venda | ✅ | 297 combinações de item e comerciante; todas pagaram o certo | G |
| Recompra | ✅ | as mesmas 297 devolvidas pelo valor exato recebido; guarda as 8 últimas por comerciante | G |
| Estoque | ✅ | comum 20, incomum 10, processado 8, consumível 5, equipamento 2, especial 1; metade enquanto a construção está danificada | G+C |
| Reposição | ✅ | 1 dia; equipamento 3 dias; especial 4 dias. O dia do jogo dura 8 min | G+C |
| Limite de venda do jogador | 🔴 | os comerciantes compram qualquer quantidade, sem baixar o preço | G+C |
| Horário de atendimento | ✅ | cada comerciante atende em certos períodos e diz quando volta | G+C |
| Encomendas | ✅ | 3 por dia no quadro da praça, só do que o jogador consegue obter; prazo de 2 dias; sem multa por vencer | G |
| Serviços profissionais | ✅ | 28 serviços de 5 pessoas; ver 3.5 | G+C |
| Ferreiro e aprimoramento | ✅ | vende XP de maestria com pagamento parcial; preço em 3.6 | G |
| Afinidade | ✅ | 7 moradores, de 0 a 100; 1 presente por dia: 10 pontos se for o preferido, 4 se não; encomendas dão de 3 a 6 | G |
| Afinidade da mãe | ✅ | fora do sistema: ela é "Família" | C |
| Descontos | ✅ | ver 3.3 | G |
| Prêmio por criatura comum | 🔴 | criaturas não dão moedas, só itens e XP | G |
| Baús com moedas | 🔴 | a tabela existe, vazia; não há baú de tesouro que abra | C |
| Nilo como serviço | 🟡 | vende e compra, mas não tem serviço pago | C |

## 3.2 Comerciantes

| Quem | Ofício | Itens à venda | Compra do jogador | Paga mais por | Construção que amplia a loja | Atende |
|---|---|---|---|---|---|---|
| Marta | Comerciante | 28 | quase tudo | nada | Barraca Comercial | 8h às 12,4h e 14h às 18,6h |
| Bram | Ferreiro | 15 | metais e minérios, partes minerais, ferramentas, armas, armaduras | metais e minérios, partes minerais (+25%) | Oficina do Ferreiro | 7,4h às 12h e 13,6h às 18,2h |
| Otto | Carpinteiro | 9 | madeira e construção, fibras de criatura, ferramentas | madeira e construção, fibras de criatura (+25%) | Celeiro | 8h às 12h e 13,8h às 18h |
| Lina | Herbalista | 21 | plantas, ingredientes de alquimia, remédios, alimentos | plantas, ingredientes de alquimia (+25%) | Barraca Comercial | 8,6h às 12,2h e 16h às 18,4h |
| Tobias | Caçador | 11 | caça, ingredientes de alquimia, partes minerais, fibras de criatura, armas | caça (+25%) | Celeiro | 4,4h às 9h e 9h às 11,6h e 13,4h às 17,4h |
| Nilo | Pescador | 9 | água e margem, plantas, diversos | água e margem (+25%) | Ponte Danificada | 5,4h às 12h e 13,8h às 19h |

## 3.3 Afinidade e descontos medidos no Bram

| Afinidade | Título | Desconto e bônus | Espada Larga (tabela 420) | Minério vendido | Taxa do lingote (tabela 12) |
|---|---|---|---|---|---|
| 0 | Conhecido | 0 | 420 | 10 | 12 |
| 20 | Colega | 2% | 412 | 10 | 12 |
| 40 | Amigo | 5% | 399 | 11 | 11 |
| 60 | Amigo próximo | 8% | 386 | 11 | 11 |
| 80 | Confidente | 12% | 370 | 11 | 11 |
| 100 | Grande amigo | 15% | 357 | 12 | 10 |

**Presentes preferidos:** Bram: Minério de ferro, Lingote de ferro, Carvão, Cristal bruto, Sílex; Otto: Madeira, Tábua, Madeira tratada, Cola, Resina; Lina: Erva medicinal, Folha, Semente, Cogumelo, Mel; Nilo: Corda, Fibra vegetal, Osso, Argila; Tobias: Pele, Presa, Pena, Tendão, Carne assada, Curativo; Marta: Tecido, Couro, Cristal bruto, Escama de Voltrix, Frasco de barro; Aldren: Fruta, Mel, Tecido, Poção de Vida (C).

## 3.4 Tudo que se compra

| Comerciante | Item | Preço | Valor de venda | Estoque | Reposição | Condição |
|---|---|---|---|---|---|---|
| Marta | Poção de Vida | 65 | 25 | 5 | 1 dia | reconstruir Barraca Comercial |
| Marta | Elixir Elemental | 160 | 60 | 1 | 4 dias | reconstruir Barraca Comercial |
| Marta | Galho | 3 | 1 | 20 | 1 dia | desde o início |
| Marta | Madeira | 8 | 3 | 20 | 1 dia | desde o início |
| Marta | Fibra vegetal | 3 | 1 | 20 | 1 dia | desde o início |
| Marta | Folha | 3 | 1 | 20 | 1 dia | desde o início |
| Marta | Fruta | 8 | 3 | 20 | 1 dia | desde o início |
| Marta | Semente | 6 | 2 | 20 | 1 dia | reconstruir Barraca Comercial |
| Marta | Pedra | 3 | 1 | 20 | 1 dia | desde o início |
| Marta | Argila | 8 | 3 | 20 | 1 dia | reconstruir Barraca Comercial |
| Marta | Água | 2 | 0 | sem fim | 1 dia | desde o início |
| Marta | Mel | 24 | 8 | 10 | 1 dia | reconstruir Barraca Comercial |
| Marta | Carne crua | 15 | 5 | 20 | 1 dia | reconstruir Barraca Comercial |
| Marta | Corda | 15 | 5 | 8 | 1 dia | desde o início |
| Marta | Tábua | 22 | 8 | 8 | 1 dia | desde o início |
| Marta | Tecido | 25 | 9 | 8 | 1 dia | reconstruir Barraca Comercial |
| Marta | Frasco de barro | 20 | 8 | 8 | 1 dia | reconstruir Barraca Comercial |
| Marta | Curativo | 25 | 10 | 5 | 1 dia | desde o início |
| Marta | Carne assada | 22 | 8 | 5 | 1 dia | desde o início |
| Marta | Suco de Frutas | 40 | 15 | 5 | 1 dia | reconstruir Barraca Comercial |
| Marta | Batata Assada | 16 | 6 | 5 | 1 dia | reconstruir Barraca Comercial |
| Marta | Pão com Mel | 55 | 22 | 5 | 1 dia | reconstruir Barraca Comercial |
| Marta | Ensopado Energético | 80 | 30 | 5 | 1 dia | reconstruir Barraca Comercial |
| Marta | Semente de Cenoura | 6 | 2 | 20 | 1 dia | reconstruir Barraca Comercial |
| Marta | Semente de Trigo | 6 | 2 | 20 | 1 dia | reconstruir Barraca Comercial |
| Marta | Semente de Batata | 7 | 2 | 20 | 1 dia | reconstruir Barraca Comercial |
| Marta | Semente de Tomate | 10 | 3 | 20 | 1 dia | reconstruir Barraca Comercial |
| Marta | Semente de Milho | 9 | 3 | 10 | 1 dia | reconstruir Barraca Comercial |
| Bram | Pedra | 3 | 1 | 20 | 1 dia | desde o início |
| Bram | Sílex | 15 | 5 | 10 | 1 dia | desde o início |
| Bram | Carvão | 20 | 8 | 20 | 1 dia | desde o início |
| Bram | Minério de ferro | 24 | 8 | 10 | 1 dia | desde o início |
| Bram | Cristal bruto | 75 | 25 | 1 | 4 dias | reconstruir Oficina do Ferreiro |
| Bram | Machado de Pedra | 35 | 10 | 2 | 3 dias | desde o início |
| Bram | Picareta de Pedra | 35 | 10 | 2 | 3 dias | desde o início |
| Bram | Lingote de ferro | 110 | 40 | 8 | 1 dia | desde o início |
| Bram | Picareta de Sílex | 95 | 30 | 2 | 3 dias | missão Ferramentas de Verdade |
| Bram | Manopla com Espinhos | 450 | 160 | 2 | 3 dias | reconstruir Oficina do Ferreiro, afinidade 20 |
| Bram | Espada com Lâmina Larga | 420 | 150 | 2 | 3 dias | reconstruir Oficina do Ferreiro |
| Bram | Pistola | 620 | 220 | 2 | 3 dias | reconstruir Oficina do Ferreiro, afinidade 60 |
| Bram | Lança | 480 | 170 | 2 | 3 dias | reconstruir Oficina do Ferreiro, afinidade 20 |
| Bram | Duas Adagas | 450 | 160 | 2 | 3 dias | reconstruir Oficina do Ferreiro |
| Bram | Armadura de Ferro Lisa | 580 | 200 | 2 | 3 dias | reconstruir Oficina do Ferreiro, afinidade 40 |
| Otto | Madeira | 8 | 3 | 20 | 1 dia | desde o início |
| Otto | Resina | 13 | 5 | 10 | 1 dia | desde o início |
| Otto | Machado de Pedra | 35 | 10 | 2 | 3 dias | desde o início |
| Otto | Corda | 15 | 5 | 8 | 1 dia | desde o início |
| Otto | Tábua | 22 | 8 | 8 | 1 dia | desde o início |
| Otto | Cola | 38 | 14 | 8 | 1 dia | reconstruir Celeiro |
| Otto | Madeira tratada | 40 | 15 | 8 | 1 dia | reconstruir Celeiro |
| Otto | Espada de Madeira | 60 | 18 | 2 | 3 dias | reconstruir Celeiro |
| Otto | Manoplas de Madeira | 60 | 18 | 2 | 3 dias | reconstruir Celeiro |
| Lina | Poção de Vida | 65 | 25 | 5 | 1 dia | desde o início |
| Lina | Elixir Elemental | 160 | 60 | 1 | 4 dias | reconstruir Barraca Comercial |
| Lina | Folha | 3 | 1 | 20 | 1 dia | desde o início |
| Lina | Erva medicinal | 15 | 5 | 10 | 1 dia | desde o início |
| Lina | Semente | 6 | 2 | 20 | 1 dia | reconstruir Barraca Comercial |
| Lina | Cogumelo | 12 | 4 | 20 | 1 dia | desde o início |
| Lina | Água | 2 | 0 | sem fim | 1 dia | reconstruir Barraca Comercial |
| Lina | Mel | 24 | 8 | 10 | 1 dia | reconstruir Barraca Comercial |
| Lina | Frasco de barro | 20 | 8 | 8 | 1 dia | desde o início |
| Lina | Curativo | 25 | 10 | 5 | 1 dia | desde o início |
| Lina | Poção de Estamina | 65 | 25 | 5 | 1 dia | reconstruir Barraca Comercial |
| Lina | Tônico Revigorante | 170 | 65 | 1 | 4 dias | reconstruir Barraca Comercial |
| Lina | Antídoto | 50 | 20 | 5 | 1 dia | desde o início |
| Lina | Semente de Cenoura | 6 | 2 | 20 | 1 dia | desde o início |
| Lina | Semente de Trigo | 6 | 2 | 20 | 1 dia | desde o início |
| Lina | Semente de Batata | 7 | 2 | 20 | 1 dia | desde o início |
| Lina | Semente de Tomate | 10 | 3 | 20 | 1 dia | reconstruir Barraca Comercial |
| Lina | Semente de Milho | 9 | 3 | 10 | 1 dia | reconstruir Barraca Comercial |
| Lina | Semente de Abóbora | 13 | 4 | 10 | 1 dia | reconstruir Barraca Comercial |
| Lina | Semente de Morango | 14 | 4 | 10 | 1 dia | reconstruir Barraca Comercial |
| Lina | Semente de Erva Medicinal | 7 | 2 | 10 | 1 dia | desde o início |
| Tobias | Carne crua | 15 | 5 | 20 | 1 dia | desde o início |
| Tobias | Pele | 20 | 8 | 20 | 1 dia | desde o início |
| Tobias | Osso | 12 | 4 | 20 | 1 dia | desde o início |
| Tobias | Presa | 30 | 10 | 10 | 1 dia | reconstruir Celeiro |
| Tobias | Pena | 9 | 3 | 20 | 1 dia | desde o início |
| Tobias | Tendão | 18 | 6 | 10 | 1 dia | reconstruir Celeiro |
| Tobias | Faca de Pedra | 28 | 8 | 2 | 3 dias | desde o início |
| Tobias | Couro | 55 | 20 | 8 | 1 dia | reconstruir Celeiro |
| Tobias | Besta | 620 | 220 | 2 | 3 dias | reconstruir Celeiro, afinidade 40 |
| Tobias | Adagas de Madeira | 50 | 15 | 2 | 3 dias | reconstruir Celeiro |
| Tobias | Arco de Madeira | 65 | 20 | 2 | 3 dias | reconstruir Celeiro |
| Nilo | Fibra vegetal | 3 | 1 | 20 | 1 dia | desde o início |
| Nilo | Cogumelo | 12 | 4 | 20 | 1 dia | desde o início |
| Nilo | Argila | 8 | 3 | 20 | 1 dia | desde o início |
| Nilo | Água | 2 | 0 | sem fim | 1 dia | desde o início |
| Nilo | Corda | 15 | 5 | 8 | 1 dia | desde o início |
| Nilo | Massa de Farinha | 5 | 1 | 8 | 1 dia | desde o início |
| Nilo | Vara Improvisada | 120 | 40 | 2 | 3 dias | desde o início |
| Nilo | Vara de Madeira Tratada | 210 | 45 | 2 | 3 dias | reconstruir Ponte Danificada |
| Nilo | Vara Reforçada | 330 | 70 | 2 | 3 dias | reconstruir Ponte Danificada |

## 3.5 Serviços profissionais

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

## 3.6 Aprimoramento de armas no Bram

Preço de tabela para subir um nível: até o LV 5, de 50 a 150 AC; até o LV 10, de 200 a 450 AC; até o LV 15, de 500 a 900 AC; até o LV 20, de 1.000 a 1.800 AC; até o LV 25, de 2.000 a 3.500 AC; até o LV 30, de 4.000 a 6.000 AC. Madeira paga 80%, elétrico 120%, basalto 110%; raridade soma até 25%.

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

## 3.7 Encomendas cadastradas (61)

A recompensa paga é a da tabela, limitada para nunca passar do custo de comprar tudo pronto.

| Quem pede | Item | Quantidade | AC | Vender por fora renderia | Afinidade |
|---|---|---|---|---|---|
| Otto | Madeira | 10 | 45 | 40 | 4 |
| Lina | Erva medicinal | 5 | 38 | 35 | 4 |
| Bram | Minério de ferro | 8 | 96 | 96 | 6 |
| Tobias | Couro | 3 | 90 | 87 | 6 |
| Marta | Corda | 5 | 38 | 35 | 4 |
| Mãe | Fruta | 10 | 45 | 30 | — |
| Otto | Resina | 4 | 32 | 28 | 4 |
| Otto | Tábua | 5 | 60 | 60 | 5 |
| Lina | Cogumelo | 6 | 38 | 36 | 4 |
| Lina | Folha | 15 | 25 | 15 | 3 |
| Bram | Pedra | 20 | 32 | 20 | 4 |
| Bram | Sílex | 6 | 45 | 42 | 4 |
| Bram | Carvão | 6 | 72 | 72 | 5 |
| Tobias | Curativo | 3 | 45 | 36 | 4 |
| Tobias | Escama de Voltrix | 4 | 85 | 68 | 5 |
| Marta | Frasco de barro | 3 | 36 | 27 | 4 |
| Marta | Tecido | 4 | 48 | 40 | 4 |
| Nilo | Argila | 8 | 38 | 32 | 4 |
| Nilo | Corda | 4 | 32 | 28 | 4 |
| Aldren | Madeira tratada | 3 | 68 | 66 | 5 |
| Aldren | Poção de Vida | 2 | 75 | 58 | 5 |
| Mãe | Semente | 8 | 24 | 24 | — |
| Mãe | Cenoura | 6 | 30 | 18 | — |
| Marta | Trigo | 8 | 40 | 24 | 4 |
| Marta | Batata | 5 | 42 | 30 | 4 |
| Lina | Tomate | 5 | 28 | 15 | 4 |
| Marta | Milho | 4 | 55 | 36 | 5 |
| Lina | Morango | 5 | 44 | 30 | 4 |
| Aldren | Abóbora | 2 | 56 | 36 | 5 |
| Nilo | Barrigudinho | 4 | 26 | 16 | 4 |
| Nilo | Carpa Dourada | 3 | 34 | 27 | 4 |
| Marta | Truta Azul | 3 | 40 | 30 | 4 |
| Nilo | Bagre Barbudo | 1 | 30 | 20 | 5 |
| Tobias | Piranha do Brejo | 2 | 56 | 44 | 5 |
| Otto | Farinha | 3 | 36 | 24 | 4 |
| Otto | Pão | 3 | 48 | 30 | 4 |
| Aldren | Sopa de Legumes | 2 | 42 | 26 | 5 |
| Bram | Espetinho | 3 | 60 | 42 | 5 |
| Lina | Salada | 2 | 34 | 20 | 4 |
| Nilo | Ensopado de Peixe | 2 | 48 | 30 | 5 |
| Mãe | Torta de Abóbora | 1 | 55 | 35 | — |
| Marta | Suco de Morango | 2 | 48 | 30 | 5 |
| Tobias | Banquete do Caçador | 1 | 62 | 37 | 6 |
| Tobias | Pelagem de Lobo | 4 | 62 | 52 | 5 |
| Tobias | Presa | 3 | 54 | 42 | 5 |
| Tobias | Tendão | 4 | 44 | 36 | 4 |
| Tobias | Pelagem do Pântano | 2 | 44 | 34 | 5 |
| Tobias | Cauda Mímica | 1 | 56 | 43 | 6 |
| Lina | Gelatina de Slime | 6 | 36 | 24 | 4 |
| Lina | Gelatina Venenosa | 3 | 48 | 39 | 5 |
| Lina | Núcleo de Slime | 1 | 52 | 40 | 6 |
| Lina | Glândula venenosa | 1 | 28 | 20 | 5 |
| Lina | Mel | 2 | 30 | 24 | 4 |
| Bram | Carapaça de Basalto | 1 | 48 | 37 | 6 |
| Bram | Chifre resistente | 1 | 36 | 27 | 6 |
| Bram | Fragmento mineral | 3 | 34 | 27 | 5 |
| Bram | Fragmento Voltaico | 1 | 28 | 22 | 5 |
| Otto | Fibra resistente | 3 | 44 | 36 | 5 |
| Otto | Pelagem vegetal | 2 | 40 | 32 | 5 |
| Marta | Pena | 5 | 28 | 20 | 4 |
| Marta | Carne crua | 5 | 46 | 35 | 4 |

"Vender por fora" usa o melhor comerciante com afinidade 100. Mesmo assim, 57 das 61 encomendas pagam mais; 4 pagam igual (Minério de ferro, Tábua, Carvão e Semente), e nenhuma paga menos.

## 3.8 Missões e moedas

| Missão | Tipo | Quem dá | Objetivo | Recompensa |
|---|---|---|---|---|
| Um Novo Começo | principal | Mãe | 5× Madeira | 25 AC; 5× Fruta, 2× Carne assada |
| Cercas Quebradas | entrega | Otto | 8× Madeira; 2× Corda | 60 AC; receita Madeira tratada; se já souber ou tiver: 2× Madeira tratada, 2× Cola |
| Ferramentas de Verdade | fabricação | Bram | 10× Pedra; 3× Sílex | 70 AC; receita Picareta de Sílex; se já souber ou tiver: 3× Sílex, 4× Carvão |
| Remédio para os Feridos | coleta | Lina | 5× Erva medicinal | 40 AC; 3× Poção de Vida |
| Pegadas Estranhas | exploração | Tobias | Pegadas examinadas | 30 AC; 80 XP |
| Estoque Perdido | secundária | Marta | Caixas recuperadas | 50 AC; 3× Corda, 4× Tábua, 2× Resina |
| À Beira do Lago | exploração | Nilo | Vara de pesca encontrada | 20 AC; 1× Vara Improvisada; se já souber ou tiver: 4× Corda |
| Reconstruindo Nosso Lar | reconstrução | Aldren | Construções prontas | 250 AC; 150 XP |
| Cuidando da Horta | coleta | Mãe | Fabricar uma Enxada de Pedra; Preparar um canteiro; Plantar cenoura; Regar um canteiro; Fazer a primeira colheita | 40 AC; 2× Semente de Tomate, 2× Semente de Morango, 2× Fertilizante Simples |
| A Vila dos Woodanyks | principal | automática | Vila encontrada; objetivo do mundo | 100 AC |
| Faíscas na Mata | caça | automática | objetivo do mundo | 80 AC |
| Através da Névoa | exploração | automática | Névoa da Torre dissipada; Névoa da Ravina dissipada | 150 AC |
| O Guardião de Pedra | principal | automática | objetivo do mundo | 100 AC |
| O Pacto Elemental | principal | automática | Ver quem grita na estrada; Aguentar o Elementalista Embriagado; Ouvir o Monge do Vento; Chegar ao Templo Elemental; Fazer o Pacto Elemental | avanço da história |

Soma das missões: **1.015 AC**, uma vez por aventura. Chefes: Voltriz 350 AC na primeira vitória e 60 na revanche; Sir Towerfield 250 AC, uma vez (G).

## 3.9 Reconstrução da vila

| Construção | Material | O que libera |
|---|---|---|
| Cerca da Mãe | 5× Madeira | missão Um Novo Começo |
| Ponte Danificada | 10× Madeira, 3× Corda | loja completa do Nilo |
| Barraca Comercial | 8× Tábua | lojas completas de Marta e Lina |
| Oficina do Ferreiro | 15× Pedra, 5× Tábua | armas, armadura e cristal no Bram |
| Celeiro | 20× Madeira, 5× Corda | lojas completas de Otto e Tobias |
| Moinho | 15× Tábua, 5× Lingote de ferro | uso do Moinho |

## 3.10 Procura por exploits

| Tentativa | Resultado | Estado | Prova |
|---|---|---|---|
| Comprar e revender, trocando de comerciante | nunca dá lucro: a venda é travada abaixo do menor preço de compra | ✅ seguro | G |
| Comprar ingredientes, fabricar e vender | 0 das 61 receitas dá lucro | ✅ seguro | G |
| Comprar ingredientes e pagar serviço | 0 dos 28 dá lucro | ✅ seguro | G |
| Encomenda feita só com itens comprados | travada para nunca lucrar | ✅ seguro | G+C |
| Vender e recomprar | saldo volta exatamente ao mesmo | ✅ seguro | G |
| 30 cliques seguidos com 10 itens | vendeu 10, recusou 20 | ✅ seguro | G |
| Quantidade negativa, quebrada ou absurda | recusada | ✅ seguro | G |
| Aparelho sem espaço para gravar | a venda é desfeita inteira | ✅ seguro | G |
| Adiantar a hora pelo painel de Ambiente | não conta como dia novo para estoque, presente e encomenda | ✅ seguro | C |
| Adiantar o relógio do aparelho | recursos naturais voltam na hora | ⚠️ | C |
| Recarregar logo depois de matar | monstro volta e o drop fica; janela de 0,5 s | ⚠️ | G |
| Escolher "Chuva" no Ambiente | rega os 12 canteiros de graça, sem limite | ⚠️ | G |
| Plantar semente comprada | dá lucro (ex.: Cenoura custa 6 e rende de 6 a 12), limitado por 12 canteiros e pelo tempo | ✅ lucro limitado | G+C |

## 3.11 Custos e obtenção natural

- **Dinheiro rápido:** uma árvore rende em média 4,5 madeiras e 2 galhos, cerca de 20 AC no Otto, em 2,2 s de corte. Há 2.494 árvores e cada uma volta em 10 min. Como a venda não tem limite, cortar árvores é a renda mais estável do jogo. É conta, não medição de uma sessão real.
- **Comparação:** a revanche da Voltriz paga 60 AC a cada 15 min; uma encomenda paga de 24 a 96 AC.
- **Armas e armadura de loja (420 a 620 AC):** compatíveis com o começo do jogo.
- **Reconstrução:** compatível. Todo material existe antes da 1ª névoa.
- **Equipamentos de criatura:** compatíveis. A peça mais cara em material, a Armadura do Besouro, pede 15 carapaças: em média 25 Besouros, e só há 4, que voltam a cada 15 min. São cerca de 90 min de espera, ou menos com os 25% de economia do Bram.
- **Aprimoramento até o LV 30:** incompatível com as rendas de missão e encomenda. Uma Espada Larga custa 51.276 AC, o equivalente a umas 2.500 árvores ou 1.100 encomendas. Até o LV 10 inteiro, custa cerca de 2 mil AC, o que é viável.
- **Runas:** baratas. As 6 pedem 22 Escamas e 3 Núcleos, e a Voltriz dá 1 Núcleo por vitória.

---

# 4. Agricultura, pesca e culinária

## 4.1 Espécies plantáveis (8)

Cada espécie foi plantada, regada e colhida no jogo, no verão.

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

## 4.2 Sistemas da horta

| Item | Estado | Comportamento real | Prova |
|---|---|---|---|
| Canteiros | ✅ | 12, na casa do jogador; liberados depois da primeira arma | G |
| Outros canteiros da vila | 🟡 | 6 lavouras de cenário, sem interação | G+C |
| Ferramentas | ✅ | Enxada, Regador (12 regas; enche no poço, rio ou lago) e Foice (até 9 canteiros). Sem elas, o jogo avisa | G |
| Plantio | ✅ | recusa terra não preparada, canteiro ocupado e semente que não se tem | G |
| Irrigação | ✅ | uma rega dura 1 dia; sem água a planta para, mas não morre | G |
| Crescimento | ✅ | semente, broto, jovem, adulta e pronta; segue o tempo do jogo, não o do relógio trocado à mão | G+C |
| Colheita | ✅ | quantidade sorteada ao plantar; Tomate e Morango dão 3 colheitas | G |
| Fertilizante | ✅ | 3 viraram 4 no teste | G |
| Chuva | ⚠️ | rega tudo, mas nunca chove sozinho | G |
| Estações | ⚠️ | mudam a velocidade, mas nunca viram sozinhas | G |
| Pragas e planta morrendo | 🔴 | não existem | C |
| Sementes | ✅ | toda colheita vira 2 sementes; a Semente do mato vira Cenoura, Trigo ou Batata | G |
| Erva Medicinal | ✅ | única espécie que cresce também no mundo | G |

## 4.3 Peixes (8 espécies)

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

A duração vem de 120 disputas simuladas por peixe e vara, com o mesmo cálculo do jogo e um jogador que reage na hora; todas terminaram em captura. Uma pessoa vai errar mais. No jogo rodando, do lançamento ao Guardar, foram pescados 2 Barrigudinhos e 1 Carpa Dourada com isca; as outras 6 espécies foram conferidas pelo sorteio e pela disputa simulada.

## 4.4 Sistemas da pesca

| Item | Estado | Comportamento real | Prova |
|---|---|---|---|
| Pontos de pesca | ✅ | 55: lago e cais, riacho, 46 poças do Pântano e 6 nascentes | G+C |
| Pontos sem peixe | ⚠️ | riacho fora da manhã; nascentes sem tempestade | G |
| Varas | ✅ | 3; a melhor é usada sozinha; não se gastam | G+C |
| Iscas | ✅ | 4 (Massa de Farinha, Fruta, Carne, Cogumelo); a certa multiplica a chance por 2,6 e reduz a espera; só é gasta quando morde | G+C |
| Minigame | ✅ | força do lançamento, espera de 2 a 8 s, fisgada em cerca de 1 s e disputa de tensão; um botão só, no toque e no PC | G |
| Perder o peixe | ✅ | linha arrebenta com tensão máxima por 0,55 s ou o peixe foge longe demais | G+C |
| Registro de capturas | ✅ | espécie, quantidade, maior tamanho, maior peso e onde; salvo | G |
| Coleção | ✅ | 8 espécies com pistas das que faltam | G+C |
| Prêmio por completar a coleção | 🔴 | não existe | C |
| Interrupção | ✅ | sair, apanhar ou recarregar em qualquer momento devolve a arma e não duplica nada | G |

## 4.5 Receitas culinárias e benefícios

| Prato | Ingredientes | Onde | Benefício | Duração | Mexe na estamina | Venda | Estado |
|---|---|---|---|---|---|---|---|
| Carne assada | 1× Carne crua | Fogueira ou Cozinha | cura 20% da vida | na hora | não | 8 | ✅ G |
| Farinha | 2× Trigo | Moinho | ingrediente | — | não | 7 | ✅ G |
| Farinha à Mão | 2× Trigo | à mão | ingrediente | — | não | 7 | ✅ G |
| Peixe Assado | 1× peixe comum à escolha | Fogueira ou Cozinha | cura 15% da vida | na hora | não | 5 | ✅ G |
| Pão | 1× Farinha, 1× Água | Cozinha | +5% de vida máxima | 10 min | não | 9 | ✅ G |
| Sopa de Legumes | 1× Cenoura, 1× Batata, 1× Água | Cozinha | +10% de vida máxima | 10 min | não | 11 | ✅ G |
| Espetinho | 1× Carne crua, 1× Cogumelo | Fogueira ou Cozinha | +8% de ataque | 10 min | não | 12 | ✅ G |
| Salada | 1× Tomate, 1× Cenoura | Cozinha | +8% de velocidade | 10 min | não | 9 | ✅ G |
| Ensopado de Peixe | 1× peixe à escolha, 1× Batata, 1× Água | Cozinha | +8% de velocidade de ataque | 10 min | não | 13 | ✅ G |
| Torta de Abóbora | 1× Abóbora, 1× Farinha | Cozinha | +12% de vida máxima | 10 min | não | 30 | ✅ G |
| Suco de Morango | 2× Morango, 1× Água | Cozinha | +10% de Elementaria | 10 min | não | 13 | ✅ G |
| Banquete do Caçador | 1× Carne crua, 1× Milho, 1× Batata, 1× Cogumelo | Cozinha | +10% de ataque e +5% de vida máxima | 10 min | não | 32 | ✅ G |
| Suco de Frutas | 3× Fruta, 1× Água | Cozinha | +20% de regeneração de estamina | 10 min | sim | 15 | ✅ G |
| Batata Assada | 1× Batata | Fogueira ou Cozinha | +15 de estamina máxima | 10 min | sim | 6 | ✅ G |
| Pão com Mel | 1× Pão, 1× Mel | Cozinha | −15% de gasto ao correr | 10 min | sim | 22 | ✅ G |
| Ensopado Energético | 1× Carne crua, 1× Batata, 1× Cenoura, 1× Água | Cozinha | +25 de estamina máxima | 10 min | sim | 30 | ✅ G |

**Realmente disponíveis:** as 8 plantações, as 16 receitas culinárias e 6 dos 8 peixes, sem mexer no clima. Tomate, Milho, Abóbora e Morango dependem da primeira semente comprada ou da missão da horta.

---

# 5. Mundo e regiões

O mapa tem 10 regiões oficiais. A Passagem Secreta e a Casa do jogador são lugares dentro de outra região. A área foi medida metro a metro; "alcançável" foi conferido andando a partir da porta de casa por todo o terreno, com colisões.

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

## 5.1 Acesso medido a pé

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

- **O Templo não tem caminho a pé.** É uma região separada, alcançada pela viagem de Vespar ou pelos sinos. É intencional (G+C).
- **Com as duas névoas abertas,** todas as 6.544 fontes, os 37 pontos de fauna, os 2 do Ninho, as 12 estações, os 55 pontos de pesca, as 3 colmeias, os baús e a sela são alcançáveis (G).

## 5.2 Problemas encontrados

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

## 5.3 Habitantes da Vila de Amora

| Nome | Ofício | Função para o jogador | Modelo | Estado |
|---|---|---|---|---|
| Mãe | Família | missões, cozinha | cilindro provisório | ✅ |
| Bram | Ferreiro | loja, serviços, aprimoramento, fornalha | cilindro provisório | ✅ |
| Otto | Carpinteiro | loja, serviços, bancada | cilindro provisório | ✅ |
| Lina | Herbalista | loja, serviços | cilindro provisório | ✅ |
| Tobias | Caçador | loja, serviços | cilindro provisório | ✅ |
| Marta | Comerciante | loja, serviços | cilindro provisório | ✅ |
| Nilo | Pescador | loja | cilindro provisório | ✅ |
| Aldren | Chefe da vila | missão da reconstrução | cilindro provisório | ✅ |
| Joana | Lavradora | só conversa e rotina | cilindro provisório | ✅ |
| Caio | Moleiro | só conversa e rotina | cilindro provisório | ✅ |
| Rute | Lavradora | só conversa e rotina | cilindro provisório | ✅ |
| Davi | Pastor | só conversa e rotina | cilindro provisório | ✅ |
| Iara | Feirante | só conversa e rotina | cilindro provisório | ✅ |
| Sálvio | Carregador | só conversa e rotina | cilindro provisório | ✅ |
| Cida | Lavadeira | só conversa e rotina | cilindro provisório | ✅ |
| Beto | Aprendiz | só conversa e rotina | cilindro provisório | ✅ |

---

# 6. Criaturas, fauna e chefes

**Modelo provisório com lógica pronta não é erro.** As 11 criaturas de cilindro da floresta (6 monstros e 5 animais) têm combate, IA e drops completos.

## 6.1 Ficha de todas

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

- **Bumblebear** é o nome da espécie; o indivíduo se chama Bombarus. O Cabrito-Vespa é o Vespar.
- **Lobo e Gambá** aparecem completos no entardecer e à noite; de dia, só metade do grupo (G+C).
- **Limite em campo:** 16 criaturas ao mesmo tempo. O pico medido foi 10 (G).

## 6.2 Dano medido de cada ataque

O herói ficou parado, sem armadura, com 500 de vida.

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

## 6.3 XP, materiais e chances

Porcentagens medidas em 400 mortes por criatura. Voltriz e Towerfield: ficha, com uma vitória real de cada.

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

Soldados de Pedra, Esqueletos invocados, bonecos e o Elementalista não dão XP nem itens (C).

## 6.4 Verificação pedida, uma a uma

| Criatura | Estado | Situação | Prova |
|---|---|---|---|
| Voltrix | ✅ | 3 no Ninho; voltam em 6 min depois da primeira vitória e nunca chamam a mãe de novo | G |
| Voltriz | ✅ | 3.800 de vida, 2 fases; entregou Presas, bônus, 350 AC e abriu a névoa 1. A revanche pagou 60 AC e só volta em 15 min. Ainda em sprite 2D | G |
| Múgo | ✅ | 2 no Ninho e 4 na Mata; sprite 2D; só dá Poção e Elixir, nenhum material próprio | G |
| Sir Towerfield | ✅ | 3.600 de vida, 2 fases; vira aliado, abre a névoa 2 e salva o checkpoint | G |
| Esqueletos | ✅ | invocados pela Torre, até 3 | G |
| Elementalista Embriagado | ✅ | luta de história com fim garantido; cilindro provisório | G |
| Slimes (Verde e Venenoso) | ✅ | 12 verdes e 6 venenosos | G |
| Lobos | ✅ | 4 bandos de 3 | G |
| Besouros de Basalto | ✅ | 4; costas vulneráveis funcionam (36 pela frente, 113 pelas costas com o mesmo golpe) | G |
| Primatas-Moita | ✅ | 6 | G |
| Gambás Mímicos | ✅ | 3, só no Pântano | G |
| Tôkko | 🔴 | não existe em nenhum trecho do jogo | C |
| Kóru | 🔴 | não existe; citado só como requisito de duas peças futuras (Armadura da Coruja do Vento e Besta da Coruja) | C |
| Golem de Basalto | 🔴 | não existe; há arena, baús selados e duas peças futuras à espera | G+C |
| Coelho, Veado, Ave, Javali, Abelha | ✅ | ecossistema funciona: fogem, pastam, pousam, são caçados pelos lobos, e o javali só ataca provocado | G |
| Soldados de Pedra | ✅ | só no treinamento do Templo | G |
| Monstros e Dragão do prólogo | ✅ | só em cena; não entram na floresta | G+C |
| Bestiário | ✅ | registra vistos, derrotados e materiais descobertos | G |

---

# 7. O que não foi possível verificar

- ❓ Desempenho no Xiaomi Pad 7 com muitas criaturas em campo.
- ❓ Renda real por minuto de uma pessoa jogando: a parte 3.11 é conta, não sessão medida.
- ❓ Dificuldade da pesca e das lutas para um jogador comum: os testes usaram reações perfeitas ou herói parado.
- ❓ Efeito de adiantar o relógio do aparelho: lido no código, não reproduzido.

# 8. Testes executados nesta etapa

**Testes novos:** progressão inicial completa; coleta nas 17 fontes; 61 receitas; 23 consumíveis; 92 compras, 297 vendas e 297 recompras; busca de lucro em receitas e serviços; baú, slots, presentes, descontos e 12 dias de encomendas; 8 plantações; 8 peixes em 36 combinações de lugar, hora e clima; 3 pescarias completas com isca e 3 cancelamentos; escolha da primeira arma com experimentação das 4; 6 dias de clima; alcance a pé do mapa inteiro em 3 situações de névoa; 37 pontos de criaturas; 5.200 mortes para medir os drops; Voltriz, revanche e Sir Towerfield.

**Baterias anteriores, repetidas na cópia isolada:**

**20 baterias sem nenhuma falha, 249 verificações:** criaturas, fauna, respawn, materiais, bestiário, comida, economia, encomendas, agricultura, slots, Bombarus e missões.

| Bateria | Verificações aprovadas |
|---|---|
| `be5` | 10 |
| `be8` | 3 |
| `be9` | 3 |
| `c2` | 20 |
| `cr2` | 11 |
| `cu2` | 7 |
| `e1` | 19 |
| `ec9` | 12 |
| `fa1` | 7 |
| `fa2` | 25 |
| `fa3` | 14 |
| `fa4` | 14 |
| `fa5` | 3 |
| `fa7` | 3 |
| `g2` | 16 |
| `j1` | 19 |
| `sl2` | 15 |
| `rel` | 1 |
| `w1` | 15 |
| `maf2` | 32 |

**Baterias com falha ou que não terminaram.** As reprovações abaixo não foram tratadas como erro do jogo nem como prova de que algo funciona. De `cr1`, só foram aproveitadas as medidas de dano da tabela 6.2:

| Bateria | Aprovadas / reprovadas | Motivo | Situação |
|---|---|---|---|
| `cr1` | 1 / 2 | esperava 6 criaturas (hoje são 11) e media a abelha fora da colmeia | script antigo; refeito em teste novo |
| `i1` | 3 / 10 | escrita antes de existir o prólogo, que segura o quintal | refeito com o prólogo pulado: 4 armas, bancada, escolha e portão funcionam |
| `g1` | 29 / 5 | espera moinho girando e portão da versão anterior ao prólogo e à reconstrução | moinho e portão reconferidos; o resto é da Central, na Etapa 3 |
| `pe1`, `pe2`, `pe3` | 23 / 4 | cancelar, isca, ataque depois da pesca e um peso sorteado | os 3 primeiros refeitos no jogo: funcionam; o peso variou 1%, dentro do sorteio |
| `j4` | 4 / 1 | conta 14 abas na Central; hoje são 27 | script antigo |
| `w2` | 9 / 6 | missões, afinidade e rotina pela Central | ❓ não investigada; revisar na etapa de missões e Central |
| `k3`, `k5`, `t5`, `i4` | 31 / 17 | prólogo, Laboratório e saves antigos | ❓ não investigadas; fora do assunto desta etapa |
| `h1` a `h4`, `cr5`, `cu3`, `cu4`, `n3`, `pf2` | não terminaram | o script para com erro próprio antes do fim | ❓ sem resultado |

Outras 27 baterias só imprimem medidas, sem aprovar nem reprovar; rodaram até o fim e não entram na contagem.

