# ATHLAS — Atualização 04E: Equipamentos e Inventário das Montarias

- **Onde mexer:** `EQUIP_MONTARIA` (itens, receitas, preços, efeitos, porte), `anatomia`, `porte` e `espacos` em cada `addMontaria`, `CONFIG_SAUDE_MONTARIA.derruba/firme` (quedas), `PREMIO_DAVI` (recompensa da missão futura).
- **Módulos:** `EquipMontaria` (regras e desenho provisório), `Menu.montaria` (tela), `DevEquipMontaria` (Central).
- **Espaços:** sela, corpo, cabeca, membros, acessorio, alforjes. A tela só mostra os da anatomia da espécie.
- **Um item, um lugar:** mochila, baú, corpo da criatura (`m.eq`) ou carga (`m.carga`). Toda troca é feita no mesmo instante e vai no mesmo registro da aventura.
- **Sela da Passagem Secreta:** marcada em `Economia.unicas` (`achado:sela`). Aventuras antigas que já tinham a sela contam como recolhida.
- **Carga excedida:** só acontece ao reduzir a capacidade na Central. Nada é apagado; a criatura só aceita retirada até voltar ao limite.
- **Não vão na carga:** armas, armaduras, runas, ferramentas e itens-chave.

| Espécie | Espaços de equipamento | Carga |
|---|---|---|
| Cavalo de Amora | todos | 6 |
| Lebre de Amora | sela, corpo, cabeça, acessório (sem ferro) | — |
| Bisão da Serra | todos | 16 |
| Caracol gigante | sela, acessório, alforjes | 24 |
| Coruja-urso | sela, corpo, cabeça, membros, acessório | — |
| Pintinho gigante | sela, corpo, acessório (sem ferro) | — |
| Besouro-rinoceronte | sela, membros, acessório, alforjes | 12 |
