# ATHLAS — Atualização 04G: Habilidades Naturais e Atropelamento

- **Onde mexer:** `ACOES_MONTARIA` (números, texto e ícone de cada habilidade), `habilidades` na ficha de cada espécie (quem tem e a partir de que nível), `CONFIG_ATROPELO` (impacto e peso dos inimigos).
- **Módulos:** `Atropelo` (conta e passagem), `Montado` (efeitos), `DevHabMontaria` (Central, aba Habilidades e atropelamento).

## Impacto
`K = velocidade/10 × raiz(peso dela/500) × alinhamento`; `q = peso dela / (peso dela + peso do alvo)`.
Dano = Ataque × força da passada × K × q. Derruba quando `K × q × tomba` passa da resistência do alvo (postura e porte). Chefes: 35% do dano, sem empurrão nem derrubada.
Quem pesa mais de 40% do peso dela não sai da frente e freia a passagem. Um impacto por passagem: só volta a contar depois de 0,8 m de distância por 0,4 s.

## Habilidades
| Espécie | Botão 1 | Botão 2 | Botão 3 | Sempre ativa |
|---|---|---|---|---|
| Cavalo de Amora | Galope Acelerado | Recuperação de Viagem | — | Passos Resistentes |
| Lebre de Amora | Salto Impulsionado | Arrancada Evasiva | Audição Aguçada | — |
| Bisão da Serra | Cabeçada | Investida Brutal | Pisoteio Sísmico | — |
| Caracol gigante | Proteção da Concha | — | — | Resistência Ambiental, Transporte Ampliado (+6 espaços) |
| Coruja-urso | Garra Selvagem | Salto Predatório | Rugido Intimidador | — |
| Pintinho gigante | Corridinha | Bater de Asas | Faro de Colheita | — |
| Besouro-rinoceronte | Golpe de Chifre | Investida Pesada | Carapaça Defensiva | — |

## Para a árvore da 04I
- `m.arv` guarda os nós de cada criatura e já vai no save.
- Nó que **abre** uma habilidade: na ficha da espécie, `{ id, no: 'id_do_no' }`.
- Nó que **melhora**: `MELHORIAS_MONTARIA[id] = { hab, par, mul }` ou `{ hab, par, soma }`. Todo número passa por `Montado.par`.
