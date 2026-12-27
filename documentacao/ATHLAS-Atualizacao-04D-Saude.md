# ATHLAS, Atualização 04D: saúde das montarias

- `CONFIG_SAUDE_MONTARIA`: defesa, queda, kit, tratamento e repouso. Consumo e fadiga em `CONFIG_CAVALGADA.estamina`.
- Um golpe novo de inimigo deve avisar a montaria: `SaudeMontaria.zona(zona, dano, fonte)` para área, `direto(dano, fonte)` para contato. Projéteis já passam por `tiro`.
- A mesma fonte não fere a mesma montaria duas vezes em `repete` segundos.
- `Cavalgada.gastar(tipo)` é a porta única da estamina dela. `investida` e `habilidade` já têm custo, à espera das ações.
- No save, cada montaria guarda `fer` (ferida) e `exa` (cansada). Ferida em campo abre recolhida: no estábulo ou, sem ele, em repouso.
- `SaudeMontaria.tempo(q)` recebe a passagem do dia: o repouso é grátis e vale em qualquer lugar.
- `kit_montaria`: aprendido com a primeira montaria, feito na bancada, recarga própria.
