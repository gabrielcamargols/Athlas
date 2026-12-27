# ATHLAS, Atualização 04A: estrutura das montarias

- **Espécie** (`ESPECIES_MONTARIA`, cadastro por `addMontaria`): ficha igual para todas daquele tipo. Fica no código, não vai para o save.
- **Indivíduo** (`Montarias.L`): id permanente, nome, dono, nível, XP, vida, estamina, equipamentos, estado e lugar. Chave `athlas-montarias`, por personagem.
- Atributo final = base da espécie + nível + equipamentos. Nada é sorteado.
- `Montarias.domesticar`, `mudar` (estado), `ferir`, `nivelar`, `ganhar` são as portas únicas das regras.
- O corpo é uma `Entidade` (cilindro provisório). Para trocar pelo definitivo, preencher `modelo` com o endereço do .glb.
- Espécie desconhecida num save volta ao arquivo como veio.
- Vespar e Bumblebear seguem no Pacto Elemental (`P.monta`), separados deste sistema.
- Ainda sem efeito: habilidades, passivas, equipamentos, cavalgada, combate e domesticação de verdade.
