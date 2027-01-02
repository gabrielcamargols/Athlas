# ATHLAS — Atualização 06D: economia e valorização dos equipamentos

## Preços por conjunto completo (AC)

| Conjunto | Venda | Compra de referência |
|---|---|---|
| Ferro | 200 | 580 |
| Slime (novo) | 120 | 420 |
| Lobo | 200 | 700 |
| Mata | 220 | 760 |
| Morcego | 380 | 1300 |
| Basalsito | 480 | 1700 |

`dividirArmadura()` reparte entre as peças. No Slime: venda 18/36/18/30/18 e referência 63/126/63/105/63 (capacete, peitoral, luvas, calças, botas).

## Slime

As cinco peças saíram de `SEM_VENDA`. Compram: Bram e Marta. Não entram no catálogo de peças novas: continuam vindo da fabricação. A referência serve ao teto antirrevenda (`Loja.teto`). Cristal do Vazio, Máscara do Golem e os demais protegidos seguem sem venda.

## Valorização

    venda final = Loja.vendaBase(c, i) + Math.floor(AC padrão de +0 ao nível × 25%)

- `Loja.valorizacao(i, nivel)` usa `Reforco.custoPadraoAC`, que lê os custos de fábrica (`Tune.orig`). Custo editado, modo gratuito e dinheiro ilimitado não mudam o valor. Materiais não contam.
- Afinidade, especialidade, multiplicadores e teto valem só para a venda-base.
- Fora do Laboratório o percentual é sempre 25%.

| Peitoral +5 | AC padrão | Adicional |
|---|---|---|
| T1 (Ferro) | 385 | 96 |
| T2 | 910 | 227 |
| T3 | 1302 | 325 |

## Proteções

- O histórico guarda o valor recebido (`u`) e o nível (`r`). A recompra usa exatamente esses dados. Entradas antigas não são recalculadas.
- Peça nova começa em +0. A recompra é recusada enquanto houver outra igual, então o nível não passa para a nova.
- Venda e recompra são transações: falha de gravação desfaz tudo.
- A valorização é no máximo o AC padrão gasto e a venda-base fica abaixo do menor preço de compra, então comprar, aprimorar e revender dá prejuízo com os custos normais. No Laboratório, custos editados ou modo gratuito podem gerar lucro, sem afetar as aventuras.

## Central DEV

Itens e Economia > Lojas > "Loja: valorização do aprimoramento" (só no Laboratório): peça, nível simulado, venda normal, valorização, preço final, percentual de 0 a 100%, restaurar 25%, testar venda, testar recompra e abrir a venda.

## Testes executados

Sintaxe e navegador sem tela (`testes/atualizacao-06d/`), com a lógica do jogo via `window.DEBUG`: preços do Slime, venda e recompra das cinco peças, +0 a +5 em todas as peças vendáveis, os três exemplos, independência dos custos editados, afinidade só na base, ausência de lucro, recompra sem duplicar, falha de gravação, save criado na versão 10292a1 (recompra pelo preço antigo), cinco aventuras separadas, percentual fora do Laboratório, tela de venda e recompra (1138 px e 390 px).

## Limitações

- Não testado no Xiaomi Pad 7.
- Não testado: exportar e importar save.
- A ficha do item na mochila continua mostrando o valor de tabela em "Valor de venda", sem a valorização.
