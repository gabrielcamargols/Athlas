# ATHLAS — Atualização 04L.2B — Potro de Davi: rosto e personalidade

**Implementado**
- Rosto com os 4 SVGs do autor, sem redesenho (`assets/potro_davi_svg/`; originais em `arte/`), recortados sobre os triângulos da cabeça e com os pesos do esqueleto. Uma máscara feita da cor da textura limita a arte à pele do rosto.
- 11 estados: normal, piscada, curiosidade, felicidade, medo, cansaço, dano, ferimento, sono, alimentação e relincho, com prioridades.
- Ossos auxiliares criados ao carregar, sem tocar no arquivo: queixo (abre a boca sem mover a cabeça) e quatro para a crina solta. A franja não se move.
- Orelhas independentes, cauda com mola em cinco juntas.
- Raspar o casco, curiosidade, carinho, susto, relincho, contente, teimosia, deitar, dormir, cair ferido e levantar.
- O Potro Fujão: medo com os lobos, cenoura na mão, carinho e cena final. Falas, etapas e recompensas iguais.
- Central DEV → MONTARIAS → "Potro de Davi": Personalidade, Movimentos secundários, Rosto e Expressões.

**Mudou no que já existia**
- Para dormir, ele deita (antes, só baixava a cabeça). Solto, cochila em pé e deita depois de 40 s parado. Ferido e parado, também deita.

**Limitações**
- Atrás da franja não há superfície de rosto: o segundo olho fica desligado.
- A sela é fundida ao corpo e não há lombo por baixo (escondê-la abre um buraco), então aparece também no potro perdido.
- Na distância normal da câmera, o olho é um ponto pequeno, visível quando ele mostra o lado esquerdo.
- Testado em navegador simulado, não em aparelho.

Testes: `testes/atualizacao-04l2b/`.
