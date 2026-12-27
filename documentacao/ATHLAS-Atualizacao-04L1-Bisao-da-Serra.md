# ATHLAS 04L.1, Parte 1: Bisão da Serra

## O que entrou
- `assets/bisao.glb`: 10.871 triângulos, 37 ossos, 5 clipes. Malha, ossos, pesos e clipes iguais aos do arquivo enviado. Só a textura foi regravada em WebP 2048 (qualidade 92) para carregar mais rápido.
- `assets/bisao_svg/`: os 4 SVGs frontais, sem alteração. Os de perfil não são usados.
- Identificador `bisao_serra` mantido. As mecânicas das 04A a 04L não mudaram.

## Clipes
| Clipe | Uso |
|---|---|
| `cattle_idle`, `cattle_idle02` | parado, alternando |
| `cattle_Fwalk` | caminhada, 1,84 m por ciclo |
| `cattle_Frun` | corrida 3,75 m e galope 3,95 m por ciclo |
| `cattle_dead` | ferimento; mantém a pose até a cura |

A fase do passo vem da distância percorrida, então não recomeça nem corre parada. Os clipes não têm deslocamento próprio, só uma posição fixa diferente em cada um, que é compensada. A altura do chão é corrigida por clipe e, na caminhada, por fase. `cattle_dead` é uma pose parada: a queda é a transição até ela. Salto, cabeçada, pisoteio e olhar somam rotação de ossos por cima do clipe.

## Rosto
Cada SVG é recortado sobre os triângulos da face voltados para a frente. Posição, normal e pesos dos ossos são interpolados, e o rosto vira uma malha presa ao mesmo esqueleto, com afastamento ajustável. Os SVGs são lidos uma vez. O atlas só é redesenhado quando a expressão muda.

## Central DEV
MONTARIAS > "Bisão da Serra: ajustes visuais": Modelo, Clipes, Rosto, Expressões, Câmera de inspeção, Salvamento. Os ajustes ficam na chave `athlas-visual-montarias` do aparelho, fora do progresso das aventuras. Os ajustes visuais das outras espécies usam a mesma chave.

## Pendências
- A sela faz parte da malha e aparece também no bisão selvagem e sem sela equipada.
- Os desenhos provisórios dos outros equipamentos ficam ocultos no modelo novo.
- Resta um deslize pequeno dos cascos, porque as patas do clipe não andam todas na mesma velocidade.
- Não testado em aparelho real.
