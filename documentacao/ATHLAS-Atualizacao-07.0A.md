# ATHLAS — Atualização 07.0A: Golem de Basalto, escala, rig e locomoção serpentina

## Tamanho

| | Antes | Agora |
|---|---|---|
| Escala (`CONFIG_GOLEM.escala`) | 1,72 | 3,8 |
| Altura na guarda | 3,3 m | 7,2 m |
| Proporção com o protagonista (2,4 m) | 1,4 vez | 3,0 vezes |
| Raio de colisão | 1,45 m | 2,5 m |
| Distância de parada | 2,4 m fixos | raio dele + raio do herói + 0,7 m (3,65 m) |

- O sorteio de porte das criaturas mudava o tamanho do Golem a cada luta. Agora ele tem um tamanho só.
- O corpo foi centralizado no tronco: antes, o centro físico ficava no meio da cauda. Por isso o raio cresce menos que a escala.
- O contorno (`uK`) diminui na mesma proporção em que a escala cresce e mantém a espessura em metros.
- Alcances dos golpes aumentados em cerca de 1,36 vez, acompanhando o corpo: esmagamento 4,4 → 6 m, soco 4,1 → 5,6 m, varrida 4,9 → 6,6 m, cristais 2,1 → 2,5 m de raio. Dano, vida, defesa, postura, tempos, recargas e recompensas iguais.
- Rotação: 3,4 → 2,4 rad/s, para a cauda não chicotear nas viradas.

## Modelo

`models/Golem_de_basalto.glb` não foi alterado. Cadeia da cauda: Bone_000 > 012 > 011 > 010 > 009 > 008 > 007 > 006. Os eixos locais mudam de osso para osso, então toda rotação é feita nos eixos do corpo a partir do repouso (`C.rest`).

## Locomoção

- `TrilhaGolem` guarda o caminho feito, em vetores fixos de 96 pontos, a cada quadro e depois das colisões.
- A pose, em 12 FPS, dá a cada osso da cauda o rumo do caminho naquela distância, com limite por articulação e por volta total. A onda em S avança com a distância andada e cresce com a velocidade.
- Parado, a onda some aos poucos. O histórico passa a ser a própria cauda, e ela recomeça de onde está.
- Entre duas poses, o corpo gira liso e a cauda fica presa ao chão.
- O peito vira primeiro, o quadril fica no meio do caminho e a cauda vem depois. Cabeça no jogador, ombros na onda, punhos fechados.
- Poses dos golpes mantidas, com 0,2 s de passagem entre ações. Ajustes pela escala: afundamento no esmagamento e na queda, e cauda apoiada no chão na derrota.
- Nascer, resetar, revanche e teleporte zeram o caminho.

## Câmera

Só na luta contra o Golem: 7 m mais longe, 1,5 m mais alta e um pouco mais voltada para ele. A névoa acompanha a distância. Fora da luta, igual.

## Central DEV

Criaturas > Ataques e habilidades > "Golem: Locomoção Serpentina": escala, velocidade, aceleração, desaceleração, rotação, amplitude, frequência, suavização, inclinação, três testes de percurso, colisões, medidas e restaurar. Tudo só no Laboratório. Velocidade e rotação usam o mesmo parâmetro da ficha da criatura. O JSON ganhou `locomocao` e `colisao`. Trocar de perfil devolve os valores oficiais.

## Testes executados

Sintaxe e navegador sem tela (`testes/atualizacao-07.0A/`, com o apoio de testes local): proporção medida na malha, contorno, poses em 12 por segundo, segmentos sem esticar, cauda acima do chão, caminho seguido, distância de parada, entrada do ataque, reset, revanche, teleporte, rosto preso, controles, JSON, restauração, isolamento do Laboratório, câmera fora da luta, luta com derrota e revanche. Capturas conferidas: guarda, reta, curva, golpes, derrota, paisagem e retrato.

## Limitações

- Não testado no Xiaomi Pad 7. Desempenho não medido.
- Dificuldade da luta não avaliada por jogador: alcances maiores e rotação mais lenta mudam o ritmo.
- Luta montado não testada.
- A cauda não desvia de pedras: pode atravessar um obstáculo na borda da arena.
