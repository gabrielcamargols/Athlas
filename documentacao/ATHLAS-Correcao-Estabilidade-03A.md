# ATHLAS — Estabilidade 03A

## Armaduras no protagonista

`Rigs.dress()` solta as peças antes de mudar o corpo. Os conjuntos 5/5 de Cristal do Vazio e Slime usam os respectivos GLBs quando disponíveis. Nas demais combinações, o protagonista mantém o GLB original e usa o corpo procedural se o modelo estiver indisponível.

`Protagonista.vestirPecas()` reaproveita os grupos de Ferro e de `VESTES`. Os suportes usam a orientação de repouso e a distância entre juntas do arquivo. A cabeça permanece em `K.neck`. Tronco, ombros, antebraços, mãos, quadril, coxas, canelas e pés acompanham os ossos Mixamo. As proteções articuladas usam a pose após o IK. A camada 31 oculta o corpo auxiliar sem atingir as peças.

Os índices de mãos e pés do protagonista são separados pelos pesos dominantes, com atributos compartilhados entre as partes. Botas e luvas fechadas de ferro ocultam as extremidades cobertas. Os demais membros usam folga. A Máscara do Golem ocupa o capacete e mantém o rosto animado. O Slime completo mantém o capacete fechado e a oscilação original.

O porte considera as luvas nas mãos, o peitoral nas costas e as calças na cintura e lombar. A folga do braço usa o maior raio entre essas três peças. O perfil de repouso inclui a geometria equipada no tronco e na bacia.

## Limites e conferência

Cada arquivo `assets/voidcrystal.glb` e `assets/slime.glb` contém uma malha com uma única primitiva. Os pesos indicam articulações, sem delimitar as costuras entre equipamentos. Para usar os desenhos originais por slot, ambos precisam de separação externa e acabamento das bordas. As combinações usam as peças provisórias existentes. Os arquivos originais permanecem intactos.

Na Central DEV, alternar corpo sem peças, Ferro, Cristal e Slime completos e a combinação de Máscara do Golem, peitoral de Ferro, luvas de Basalsito, calças de Lobo e botas da Mata. Conferir rosto, cabelo, sola e contato da arma em movimento e na sela. Os testes de hierarquia, visibilidade e transformações no Chromium headless não medem interseções visuais finas nem desempenho no Xiaomi Pad 7.
