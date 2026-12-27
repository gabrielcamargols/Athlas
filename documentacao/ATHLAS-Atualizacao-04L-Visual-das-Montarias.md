# ATHLAS — Atualização 04L: Integração visual e animações das montarias

- **Onde mexer:** `VISUAL_MONTARIA` (cavaleiro, equipamentos, escala e ritmo por espécie), `PERFIS_CORPO` (jeito de andar), `MODELOS_MONTARIA` (endereço do .glb), `OSSOS_MONTARIA` (ossos, quando o reconhecimento errar).
- **Módulos:** `CorpoMontaria` (pose e desenho), `ModelosMontaria` (.glb), `Cavaleiro` (sela, mãos, subir e descer), `DevVisualMontaria` (Central, aba Visual das montarias).
- **Física à parte:** a posição continua em todo quadro; só a pose segue os quadros marcados.

| Espécie | Jeito de andar | Modelo |
|---|---|---|
| Cavalo de Amora | Passo, trote e galope nas quatro patas; rosto e corpo em contratempo | falta |
| Lebre de Amora | Comprime, impulsiona, voa e amortece | falta |
| Bisão da Serra | Passada pesada, com o ombro cedendo em cada apoio | falta |
| Caracol gigante | Onda contínua, sem sair do chão | falta |
| Coruja-urso e Pintinho gigante | Peso de um lado para o outro; asas no rugido, no salto e na habilidade | falta |
| Besouro-rinoceronte | Passinhos alternados, carapaça firme | falta |
| Vespar e Bombarus | Animação própria, não alterada | definitivo |

**No cilindro:** tronco, rosto e quatro patas se mexem. Pescoço, orelhas, antenas, asas e cauda já são calculados, mas só aparecem quando um .glb tiver esses ossos.

**Para entregar um .glb:** frente em +Z, em pé, um esqueleto, até cerca de 2 MB. Ajuda se os ossos tiverem nomes como head, neck, ear, tail, wing e antenna. Pernas são reconhecidas pela posição: cada uma precisa de pelo menos 2 ossos. Clipes com nomes como idle, walk, run, gallop, jump, attack, eat e sleep são usados no lugar da animação calculada.

**Desempenho:** fora da câmera não há pose nem desenho; corpos da mesma espécie dividem geometria e material; as malhas de equipamento sem uso saem da memória.
