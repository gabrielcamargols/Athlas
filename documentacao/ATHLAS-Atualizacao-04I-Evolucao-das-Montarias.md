# ATHLAS — Atualização 04I: Evolução individual das montarias

- **Onde mexer:** `CONFIG_EVOLUCAO` (marcos, degraus, preços, XP e tetos), `CRESCE_MONTARIA` (crescimento por espécie), `FX_PASSIVA` (efeito das passivas), `ARVORES_MONTARIA` (o que cada marco ensina e os três ramos).
- **Módulos:** `Evolucao` (regras, XP, comparação e save), telas `montEvo`/`evLado`, `DevEvolucao` (Central, aba Evolução das montarias).
- **Efeito em texto:** `velocidade .04` = atributo; `galope.dura .2` = número de uma habilidade; `+gasto .1` = passiva; `xp.exploracao .1` = aprende mais.

## Marcos
| Nível | Marco | Cavalo | Lebre | Bisão | Caracol | Coruja-urso | Pintinho | Besouro |
|---|---|---|---|---|---|---|---|---|
| 1 | Habilidade natural | Galope Acelerado | Salto Impulsionado | Cabeçada | Proteção da Concha | Garra Selvagem | Corridinha | Golpe de Chifre |
| 3 | Primeira passiva | Fôlego de Estrada | Orelhas Atentas | Muralha Viva | Bagageiro | Olhos da Noite | Curioso | Carapaça Rija |
| 5 | Especialização | escolha de 1 entre 3 ramos ||||||| 
| 10 | Segunda habilidade | Recuperação de Viagem | Arrancada Evasiva | Investida Brutal | Resistência Ambiental | Salto Predatório | Bater de Asas | Investida Pesada |
| 15 | Passiva avançada | Passos Resistentes | Pés de Vento | Lombo Firme | Casca Grossa | Instinto de Caça | Penugem Macia | Quitina Viva |
| 20 | Habilidade característica | Disparada | Audição Aguçada | Pisoteio Sísmico | Transporte Ampliado | Rugido Intimidador | Faro de Colheita | Carapaça Defensiva |
| 25 | Especialização avançada | segundo bônus do ramo escolhido |||||||
| 30 | Habilidade máxima | Galope Real | Salto Lunar | Terremoto | Fortaleza Viva | Caçada Suprema | Faro Dourado | Avanço Colossal |

A habilidade máxima ocupa o botão da que ela aprimora e herda as melhorias dela.

## XP
Curva: `60 × nível^1,15`. Fontes: combate, região nova (uma vez por criatura), missão, encomenda, terreno novo (trecho de 24 m, uma vez por dia), transporte até a vila e dois desafios por dia. Tetos diários para combate, encomenda, terreno e transporte. Só conta com ela ativa, sem ferimento e ao seu lado.

## Save
`m.arv` = escolhas (`esp_viagem`, `viagem1_2`); `m.ev` = regiões já vistas e o que rendeu hoje. Ao carregar, o que o nível ou os pontos não sustentam é devolvido como ponto livre. Habilidades liberadas pela Central só existem no Laboratório.
