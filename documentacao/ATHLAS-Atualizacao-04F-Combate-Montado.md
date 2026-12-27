# ATHLAS — Atualização 04F: Combate Montado

- **Onde mexer:** `CONFIG_MONTADO` (origem, altura, alcance, faixa lateral e peso da velocidade por família), `ACOES_MONTARIA` (ações das criaturas), `NATURAIS_MONTARIA` (o que cada espécie já faz), `CONFIG_CAVALGADA.estamina` (custos).
- **Módulos:** `Montado` (regras, pose, ações) e `DevMontado` (Central, aba Combate montado).
- **Cavaleiro:** usa `tryCast`, `resolveCast` e `hitZone` do chão. Ficha, dano, recarga e maestria são os mesmos. `Montado` só decide direção, origem, altura e obstáculos.
- **Criatura:** `m.rec` guarda as recargas de cada uma; `fere` usa só o Ataque dela, sem atributos, Essência ou maestria do herói.
- **Exigem desmontar:** esquivas, avanços, saltos, giros completos das habilidades e a Fissura das Manoplas de Basalto.

| Família | Faixa (graus da frente) | Dano a mais a 10 m/s |
|---|---|---|
| Espada | 25 a 150 | 12% |
| Lança | 0 a 140 | 45%, na direção do golpe |
| Adagas e Presas | 55 a 130 | — |
| Manoplas | 55 a 130 | 10% |
| Katana | 20 a 155 | 25% |
| Foice | 15 a 165 | 12% |
| Arco, Besta, Pistola | todas | — |

## Para a próxima etapa
Ação nova = uma linha em `ACOES_MONTARIA`. Com o id em `HABILIDADES_MONTARIA` e na ficha da espécie, abre pelo nível; em `NATURAIS_MONTARIA`, vem de nascença. A tela mostra as duas primeiras.
