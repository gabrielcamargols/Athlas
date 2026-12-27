# ATHLAS, Atualização 04C: cavalgada

- `CONFIG_CAVALGADA`: assobio, montar, ritmos, física, câmera e estamina. Por espécie: `base` (velocidade, aceleração, frenagem, salto), `rodar` (giro, inércia) e `assento` (altura, frente).
- `FisicaMontaria`: um só movimento para quem vem ao assobio e para quem é conduzido, em fatias de até 1/120 s, independente dos quadros.
- `Cavalgada.chamar`, `montar`, `descer` são as portas únicas. Montado, `P.monta = 'mt:' + id` e `P.pos` é o meio da montaria. `P.y` é só a altura do salto; o assento é visual.
- `Cavalgada.proibido(x, z)`: onde não se entra montado (casa, mina, templo, gruta escondida, arenas de chefe).
- No alto do salto, cercas e objetos baixos deixam passar. Portões, névoas e limites do mapa seguram sempre.
- `Zone.teleport` leva a montaria junto quando o destino permite; senão ela fica onde estava.
- O chão do jogo é plano. `FIELD.decl` lê a inclinação do relevo desenhado e muda o ritmo e o corpo da montaria.
- Teclas por aparelho em `athlas-cavalgada`; a sela fica em `m.eq.sela`, equipada pela Central até a 04E.
- Vespar (`P.monta = 'cabrito'`) continua no Pacto, sem passar por aqui.
