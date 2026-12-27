# ATHLAS — Atualização 04L.2A — Potro de Davi: integração 3D e locomoção

**Implementado**
- `assets/potro_davi.glb` no lugar do cilindro do Cavalo de Amora. Mesmo ID (`cavalo_amora`), atributos, equipamentos, missões e saves. Sem o arquivo, volta o cilindro.
- Só a textura foi recomprimida (PNG → WebP 2048). Malha, ossos, pesos e os 4 clipes são os originais; a corrida usada no jogo é uma cópia sem o avanço de 1,926 unidades.
- Caminhada reconstruída casco a casco: 4 tempos (TE, FE, TD, FD), apoio, impulsão, recolhimento e extensão, jarrete com cerca de 55° (o original dobra 13°).
- Apoio dos cascos no chão, compensação da pelve, quadril, coluna, cabeça e transferência de peso.
- Ponto de montaria próprio, postura do cavaleiro, montar, desmontar (lado livre) e pernas do salto pela velocidade vertical real.
- A mais de 34 m da câmera, montaria sem cavaleiro usa só o clipe do autor.
- Central DEV → MONTARIAS → "Potro de Davi: locomoção" (110 controles), salvos à parte da aventura, com JSON.

**Mudou no que já existia**
- Montar de longe leva um pouco mais de tempo, e o lado de subir/descer passa a ser o que está livre. Vale também para o Bisão.
- Cavalo: montar 0,9 s (era 0,6) e descer 0,75 s (era 0,44).

**Limitações**
- Sem expressões faciais; os SVGs estão em `arte/potro_davi_svg/`.
- No galope em velocidade alta ainda há deslize ocasional de casco.
- Não existe clipe de trote.
- O chão do jogo é plano: subida e descida só foram verificadas na rampa de teste da Central.
- A sela faz parte do modelo, então aparece também nos cavalos selvagens e no potro da missão.
- Testado em navegador simulado, não em aparelho.

Arquivos de teste: `testes/atualizacao-04l2a/`.
