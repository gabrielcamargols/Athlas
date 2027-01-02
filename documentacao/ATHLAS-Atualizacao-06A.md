# ATHLAS — Atualização 06A

Os sete conjuntos existentes agora têm 35 itens individuais. Cada peça aparece na mochila e pode ser comparada com o equipamento do mesmo slot. Equipar e retirar uma peça afeta só aquele slot. A tela informa quantas peças do conjunto estão vestidas. Os bônus e passivas do conjunto continuam exigindo 5/5.

As peças de Ferro ficam no Bram, com a oficina reconstruída e 40 de afinidade. Slime, Lobo, Morcego, Basalsito e Mata têm receitas individuais nas estações originais. Os requisitos de descoberta e de derrota são compartilhados pelas receitas de cada conjunto. Cristal do Vazio e Máscara do Golem mantêm suas origens. As peças de Cristal, as de Slime e a Máscara do Golem têm venda bloqueada.

## Custos

A divisão usa 30% para o peitoral, 25% para as calças e 15% para cada um dos demais slots. Os maiores restos recebem as unidades de arredondamento. Núcleo de Slime e Núcleo da Tempestade ficam no peitoral. A soma dos materiais, das taxas e dos preços-base conserva os valores anteriores. O desconto de materiais do Bram é arredondado sobre o total de cada ingrediente antes de ser distribuído.

## Saves e Central DEV

O Cofre converte os dados para a versão 4 na abertura. A migração expande conjuntos possuídos, restaura a posse legada de Ferro e Cristal em perfis com arsenal liberado e mantém as peças equipadas válidas. Vendas legadas são convertidas em vendas por slot. Proteções, histórico da mochila, descobertas, favoritas e receitas concluídas são migrados. Um conjunto rastreado passa a apontar para o peitoral.

Em **Central DEV → Personagem → Armaduras**, use a seleção dos ajustes visuais para indicar uma peça. Os controles de posse ficam disponíveis no Laboratório. A seção de combinações continua mostrando os atributos e o bônus ativo.

## Arte

Os 35 ícones estão marcados como provisórios. O peitoral reaproveita a arte de conjunto. Capacetes, luvas, calças e botas usam silhuetas por slot com a cor de cada conjunto. Os modelos 3D, a Máscara do Golem e os ajustes da 03B continuam usando os mesmos encaixes.

## Validação

O Chromium headless verificou a migração única e separada nos cinco slots e no Laboratório, as somas econômicas, a fabricação, a compra, a combinação de peças, a venda e seu desfazimento. Também conferiu a posse após recarregar, os bloqueios de venda e a diferença entre 5/5 e 4/5. A conferência visual manual em navegador real e no Xiaomi Pad 7 ficou fora desse teste.
