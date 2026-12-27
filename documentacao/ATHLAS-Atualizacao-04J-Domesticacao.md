# ATHLAS — Atualização 04J: Domesticação de montarias selvagens

- **Onde mexer:** `DOMA_ESPECIE` (alimento, medo, limites, desafio e se pode morrer), `CONFIG_DOMA` (regras gerais), `RARAS` e `REGIOES_RARA` (aparição), fichas com `montaria` em `CRIATURAS` (vida, ataques, materiais), pontos `sel-*` em `PONTOS`.
- **Módulos:** `Doma` (regras, medo, confiança, desafio, entrega), `Raras` (condições, rastros, espera), `DevDoma` (Central, aba Domesticação).
- **Porta única:** `Doma.adquirir(espécie, x, z)`. Missões usam `Doma.recompensa(espécie)`; devolve `''` ou o motivo da recusa.

| Espécie | Obtenção | Onde | Como |
|---|---|---|---|
| Lebre de Amora | comum | Arredores e Mata | Cenoura. Para nas horas em que ela levanta as orelhas |
| Cavalo de Amora | comum | Mata | Fruta. Odeia ser pego por trás |
| Caracol gigante | comum | Pântano | Cogumelo. Não foge, se esconde na concha |
| Pintinho gigante | missão | só pela Central, até existir a missão | Milho. Vem até quem fica parado |
| Bisão da Serra | comum | Mata | Vida até 35% e postura quebrada. Se derrubar você, volta a atacar |
| Coruja-urso | rara | Mata, à noite | Vida até 30%. Não morre: foge |
| Besouro-rinoceronte | rara | Ravina, com a Névoa 1 aberta | Vida até 30%. Não morre: foge |

**Capacidade:** uma de cada espécie; uma a caminho da vila por vez; estábulo e, cheio, cercadinho. Sem estábulo: a ativa e uma no cercadinho. Tudo é conferido antes de gastar o alimento e de novo na entrega.

**Save:** a criatura domesticada é gravada na hora (`athlas-montarias`), inclusive a caminho da vila. A espera das raras fica em `athlas-raras`. As descobertas do Bestiário ficam em `m` na página da criatura.
