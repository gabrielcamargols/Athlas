# ATHLAS — Atualização 06B: especializações e balanceamento das armaduras

## Alterações numéricas

| Equipamento | Atributo | Antes | Depois |
|---|---|---|---|
| Ferro Lisa (conjunto) | Defesa | 44% | 25% |
| Ferro, Capacete | Defesa | 6% | 3% |
| Ferro, Peitoral | Defesa (base + extra) | 18% (14% + 4%) | 11% (7% + 4%) |
| Ferro, Luvas | Defesa | 6% | 3% |
| Ferro, Calças | Defesa | 8% | 5% |
| Ferro, Botas | Defesa | 6% | 3% |
| Cristal do Vazio (conjunto) | Defesa | 40% | 20% |
| Cristal, Capacete | Defesa | 6% | 3% |
| Cristal, Peitoral | Defesa | 14% | 7% |
| Cristal, Luvas | Defesa | 6% | 3% |
| Cristal, Calças | Defesa | 8% | 4% |
| Cristal, Botas | Defesa | 6% | 3% |
| Máscara do Golem | Defesa | 15% | 8% |

Slime (20%), Lobo (15%), Morcego (20%), Basalsito (45%) e Mata (15%) não mudaram. Os demais atributos, passivas e bônus 5/5 também não.

## Especializações e tiers

| ID | Equipamento | Especialização | Tier |
|---|---|---|---|
| 1 | Ferro Lisa | Pesada | T1 |
| 2 | Cristal do Vazio (legado) | Elemental | T3 |
| 3 | Slime | Média | T2 |
| 4 | Lobo | Leve | T2 |
| 5 | Morcego da Tempestade | Elemental | T3 |
| 6 | Basalsito | Pesada | T3 |
| 7 | Mata | Leve | T2 |
| golem | Máscara do Golem | Especial | T3 |

São metadados (`tier`, `especializacao`) declarados em `CONFIG_ARMOR` e `MascaraGolem` e copiados para `ITEMS`. Não geram modificador, restrição nem penalidade. O Cristal não ganhou receita nem outro meio de obtenção.

## Sistemas afetados
- `PECAS_ARMADURA` e `MascaraGolem` continuam como fontes dos números. Textos da máscara, do peitoral de Ferro e de Lobo e Slime são lidos delas.
- Ficha e inventário: especialização, tier, raridade, conjunto, bônus 5/5, vantagens e desvantagens. Peça com `extraDef` mostra total, base e extra já incluído.
- `Tune`: `armaduras/<id>/def` distribui o valor entre as peças na proporção de fábrica. Antes, ajustar para 0% impedia a restauração. Novos caminhos `mascara/DEF` e `mascara/MINERIO`. `Tune.after()` redesenha o menu aberto.
- Central DEV, Personagem > Armaduras: seção "Defesa das armaduras" com os 7 conjuntos, a máscara e a restauração. O controle de defesa saiu da seção da peça escolhida para não ficar duplicado (mesmo ID e caminho).
- O editor visual da 03B não foi alterado.

## Testes (`testes/atualizacao-06b/`, Chromium sem tela)
- Defesa exata dos 7 conjuntos, peitoral 11%, máscara 8%, e dano real de um golpe de 100 (Ferro 75, Cristal 80, só peitoral 89).
- Tiers, especializações, textos, builds Leve, Média, Pesada, Elemental e mista, 19 armas sem efeito sobre as peças, bônus 5/5.
- Limites: defesa 80%, recarga 40%, vida 30%, velocidades +60%.
- Save antigo com Slime 5/5 idêntico à versão anterior, peça de Ferro após recarregar, Cristal ausente em aventura nova.
- Largura de celular (390 px) sem transbordar.

Restauração via Tune: Ferro 25%, peitoral 11%, Cristal 20%, máscara 8%, sem ajustes pendentes, inclusive depois de passar por 0%.

## Limitações e recomendações
- Sem teste no Xiaomi Pad 7. Consumíveis e maestria foram conferidos só por leitura de código.
- O teto de +60% de movimento vale para `STATS.mspd`. Arma, maestria de mobilidade, recompensa da Voltriz e efeitos temporários multiplicam depois dele, como já era.
- A máscara (8%) ainda defende 1 ponto a mais que o capacete do Basalsito (7%), mas desfaz o bônus 5/5 e perde a vida do capacete.
- O texto do Cristal ainda diz "Armadura em 3D do seu arquivo .glb". Vale uma descrição de mundo.
