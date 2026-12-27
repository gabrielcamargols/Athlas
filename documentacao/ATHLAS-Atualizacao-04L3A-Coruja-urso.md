# ATHLAS: Atualização 04L.3A, Coruja-urso (parte 1 de 2)

## O que entrou
- Modelo definitivo em `assets/coruja_urso.glb`, carregado só quando ela aparece. Malha, 59 ossos, pesos e 6 clipes são os do arquivo; só a textura mudou de formato (PNG para WebP, 2048 px): 6,2 MB para 2,2 MB.
- Clipes: wolf_idle, wolf_walk_fight_forward, wolf_run_fight_forward, wolf_jump_start, wolf_dead e um sexto que não estava na lista, wolf_walk_forward (disponível só na Central).
- `PassadaCoruja` (src/mounts): tronco pelos clipes, quatro patas refeitas por IK de dois ossos, apoio preso ao mundo, compensação do osso hips.
- `SelaModular` (src/mounts): manta, cinta, peitoral, testeira, caneleiras e coleira são recortes da própria malha, com os pesos dela. O assento, as abas e os estribos seguem `Mount_Seat`.
- Garra, salto predatório e rugido leem o golpe que o jogo já dava. Dano, alcance, recarga e tempos não mudaram.
- `DevCoruja` (src/dev): seção Coruja-urso: ajustes visuais. Os ajustes ficam no aparelho (`athlas-visual-montarias`), fora dos saves.

## Medidas (navegador simulado)
| | Arquivo original | No jogo |
|---|---|---|
| Caminhada: malha abaixo do chão | 15,4 cm | 1,0 cm |
| Galope: malha abaixo do chão | 44,2 cm | 1,8 cm no lugar, até 5,4 cm em deslocamento |
| Galope: vaivém do quadril | 52 cm | 11 cm no lugar, 22 cm em deslocamento |

## Para a 04L.3B
- Os SVGs do rosto estão em `arte/coruja_urso_svg/`, sem uso no jogo por enquanto.
- O rugido já abre o osso `jaw`; o canal `ma` de `PassadaCoruja.canais` é o ponto de ligação do rosto.
