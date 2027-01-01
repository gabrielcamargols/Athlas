# Correção de estabilidade 02: atributos, passivas e comparador de armaduras

## Correções
- `PECAS_ARMADURA` / `ArmaduraPartes` é a única fonte dos atributos. `CONFIG_ARMOR.def/bonus/notas/text`, textos das peças e conjuntos, itens, loja e fichas de criatura são derivados dela. Os valores aplicados não mudaram (sem rebalanceamento).
- `ArmaduraPartes.soma(pecas)`, `Prog.conta()` e `Estamina.base()` são usados pelo jogo e pelo comparador.
- Comparador por Conjunto ou por peça (e Máscara do Golem): peça x peça, personagem antes e depois, bônus de conjunto ganho ou perdido.
- Central DEV > Personagem > Armaduras: escolher cada peça, sortear, tirar tudo, ver atributos base, das peças, finais, bônus de conjunto e passivas. Os controles antigos de defesa e bônus do conjunto agora afetam o combate.
- Corrigido: aba Status e LV quebrava com peças misturadas.

## Testes (`testes/correcao-estabilidade-02/`)
Navegador sem tela: sem armadura, conjunto, mistura, máscara, bônus liga/desliga, recarga interna, equipar repetido, exibido = aplicado (42 trocas previstas e aplicadas), ficha em largura de celular e controles DEV.

## Limitações
- Sem teste em aparelho físico e sem auditoria geral.
- A previsão não inclui acúmulos temporários de passivas.
