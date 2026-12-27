# ATHLAS 04L.1, Parte 2: animações, encaixe e cavalgada do Bisão da Serra

## Gestos calculados (GestosBisao)
Cada gesto soma deslocamentos do corpo e giros de osso por cima do clipe do arquivo, sempre a partir da pose do clipe daquele quadro. Por isso nada se acumula.

| Gesto | Quando |
|---|---|
| Cabeçada | preparo e golpe seguem a fase da habilidade, montado, na IA e no bisão selvagem |
| Investida e frenagem | preparo (raspa o chão quando o aviso é longo), corrida de cabeça baixa, freada com as patas à frente |
| Pisoteio | senta o peso atrás, empina e cai no instante da onda |
| Levar dano | recuo de meio segundo, para um lado sorteado |
| Comer | cabeça no chão, mastiga com `jaw`, ergue a cabeça de vez em quando |
| Deitar e levantar | ajoelha na frente, senta atrás; levanta ao contrário. `cattle_dead` fica só para o ferimento |
| Carinho | aproxima a cabeça do jogador, inclina e fecha os olhos |
| Vida | respiração, troca de peso, cauda, orelhas, olhar, curva, aceleração, salto, aterrissagem, poeira |

Os cascos ficam onde o clipe os pôs: cada pata dobra em dois ossos mais o casco. Dano, alcance e recarga não mudaram.

## Mount_Seat
Média de cinco manchas do assento marrom, deformadas pelos ossos reais: `spine_08` 54%, `hips` 22%, `root` 9%, `spine_06` e `spine_07` 7% cada. A âncora da sela segue esse ponto.

## Cavaleiro (PosturaCavaleiro)
Pernas por IK de dois ossos até o alvo de cada pé, mãos na juba quando livres, tronco com reação própria (andar, correr, curva, freio, investida, empinada, salto). Montar 1 s e descer 0,8 s, pela lateral, com a mão na sela e a perna por cima.

## Central DEV
MONTARIAS > "Bisão da Serra: ajustes visuais": seções novas Cavaleiro e Animações. Tudo entra no salvar, restaurar e JSON da Parte 1. JSON antigo continua válido.

## Pendências
- Só validado em navegador simulado.
- `cattle_dead` é uma pose parada. A sela integrada continua aparecendo no bisão selvagem e sem sela equipada.
- Equipamentos provisórios continuam sem desenho no modelo.
- Resta algum deslize dos cascos nos clipes de andar e correr.
