# Testes automáticos do ATHLAS

Rodam o jogo num navegador novo, vazio e sem tela. O progresso de quem joga nunca é lido nem alterado.

- `atualizacao-01/`: um teste para cada correção da atualização de estabilidade
- `atualizacao-02/`: orientação, dicas, missões da floresta, fim do capítulo, saves antigos e telas
- `antigos/`: baterias das etapas anteriores (combate, armas, maestria, estamina, itens, criaturas, economia, saves)
- `robo/`: um robô que joga uma aventura nova inteira só com o que o jogador tem (direcional, ataque, botões), sem a Central
- `central/`: mexe em cada controle da Central de Desenvolvimento e confere se ele muda e volta
- `rodar.sh`: o comando. As instruções estão no começo do arquivo

Precisa de Node, Python 3 e Playwright com Chromium. Resultados e fotos saem em `testes/_saida/`.

## O que estes testes não dizem
FPS real, toque em vidro, calor e bateria só se conferem em um aparelho. O navegador dos testes não tem placa de vídeo.

## Falhas já conhecidas nas baterias antigas
- `ma1`, `maf1`: escritas para a curva de maestria de 20 XP; hoje são 40
- `fo_t`: compara tempo de quadro com a Lança, que varia com a máquina
- `pe1`, `pe2`: escritas para regras de etapas anteriores da pesca
- `g1`, `j4`, `k3`, `t5`, `w2`: idem; não foram repetidas na atualização 01
