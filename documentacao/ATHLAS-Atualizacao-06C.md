# ATHLAS — Atualização 06C: aprimoramento individual de armaduras

Bram aprimora cada peça de armadura de +0 a +5, com sucesso garantido. Na tela do ferreiro há duas abas, **Armas** (maestria, sem mudança) e **Armaduras**.

## Fórmula
`defesaEfetiva = defesaOriginal * (1 + nivel * .04)`

Linear, só para a defesa. A original inclui `extraDef` uma vez. O teto global continua em 80%. Peitoral de Ferro: 11%, 11,44%, 11,88%, 12,32%, 12,76% e 13,2%.

Conjuntos em +5: Ferro 30%, Slime 24%, Lobo 18%, Mata 18%, Morcego 24%, Basalsito 54%.

## Elegíveis
Ferro (T1), Slime, Lobo e Mata (T2), Morcego e Basalsito (T3). Cristal do Vazio, Máscara do Golem, equipamentos de montaria e armas ficam de fora. A peça precisa pertencer ao jogador.

## Custos

| Nível | T1 | T2 | T3 |
|---|---|---|---|
| +1 | 20 | 50 | 75 |
| +2 | 35 | 80 | 115 |
| +3 | 50 | 120 | 170 |
| +4 | 70 | 170 | 240 |
| +5 | 100 | 230 | 330 |

Multiplicador das moedas: capacete 1, peitoral 1,4, luvas 0,8, calças 1, botas 0,8. `Math.round()` em cada nível, antes da soma.

| Conjunto | Material | +1 a +5 |
|---|---|---|
| Ferro | Lingote de ferro | 1, 1, 1, 1, 1 |
| Slime | Gelatina | 2, 3, 4, 5, 6 |
| Lobo | Pelagem de lobo | 1, 2, 2, 3, 3 |
| Mata | Pelagem vegetal | 1, 2, 2, 3, 3 |
| Morcego | Escama | 2, 2, 3, 4, 4 |
| Basalsito | Carapaça de basalto | 1, 1, 2, 3, 3 |

## Propriedade e recompra
- O nível é da peça possuída (`Reforco.N`, por ID). Sai com ela na venda, e peça nova começa em +0.
- O registro de recompra guarda o nível em `r`. Peças de níveis diferentes ficam em entradas separadas, com chave `item:preço:+nível`. Recomprar devolve o nível.
- Quem já tem uma peça daquele ID não pode recomprar outra. Preços não mudam com o reforço.

## Saves
- Campo opcional `reforcos` em `athlas-treino`, a chave que já guarda a posse. Entra nos cinco saves, no backup, na exportação e no laboratório sem chave nova nem migração.
- Save ou recompra sem o campo vale +0. Na leitura só entram inteiros de 1 a 5, de peça elegível e possuída.
- `Economia.foto()` e `por()` incluem os reforços, e `gravar()` confere se ficaram gravados. Falha ou "desfazer" devolve moedas, materiais, posse, reforços e equipamento.

## Central DEV (laboratório)
Personagem > Armaduras: seção "Aprimoramento das peças" (peça, nível, defesas, custo simulado, modo gratuito, compra pelas regras do Bram), custos em AC, multiplicadores e materiais. Caminhos `Tune`: `reforco/ac`, `reforco/pecas`, `reforco/materiais`.

## Testes (`testes/atualizacao-06c/`, Chromium sem tela)
As 30 peças até +5 com custo exato, compra de vários níveis, recusas, falha de gravação simulada, desfazer, venda e recompra com recarga, peça nova em +0, duas aventuras e o laboratório isolados, save antigo, reset do inventário, Tune, toques repetidos, ferreiro sem armas, compra de nível de arma e largura de 390 px.

## Limitações
- Sem teste no Xiaomi Pad 7.
- O isolamento foi exercitado em duas das cinco aventuras; as demais usam o mesmo caminho de código.
- Exportar e importar o save com reforços não foi testado.
- O horário do Bram usa a mesma entrada de antes e não foi testado de novo.
