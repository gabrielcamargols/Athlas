# ATHLAS — Atualização 04K: O Potro Fujão

- **Onde mexer:** `CONFIG_POTRO` (lugar, lobos, cenouras, distâncias), `ETAPAS_POTRO` (textos e pontos dos rastros), `DOMA_POTRO` (confiança e medo), `CORPO_POTRO` (cilindro provisório), `ROTEIRO.potro_volta` (cena final).
- **Módulos:** `Potro` (etapas, campo, retorno, entrega, tutorial) e `DevPotro` (Central, aba O Potro Fujão).
- **Missão:** `potro_fujao`, com Davi (`campones_4`). Abre com o moinho reconstruído, para quem ainda não tem um Cavalo de Amora.

| Etapa | O que faz avançar |
|---|---|
| 1 Reparar o estábulo | Estábulo no nível 1. Davi dá 2 cenouras ao aceitar |
| 2 Pegadas | 3 pontos fora do portão |
| 3 Vestígios | 3 pontos na floresta |
| 4 Localizar | Chegar a 15 m do potro |
| 5 Lobos | Vencer os 2 que o cercam |
| 6 Aproximar | Ficar perto por um instante sem assustá-lo |
| 7 Cenoura | Oferecer 1. Sem nenhuma, Davi dá outra (até 4) ou a horta produz |
| 8 Confiança | Carinho até encher |
| 9 Retorno | Ele segue a pé, sem sela. A cena começa ao chegar com ele ao estábulo |

**Posse:** até o fim o potro é do Davi e não está em `Montarias`. `Potro.concluir()` é a única porta: missão, Sela Simples e cavalo entram juntos, uma vez. O cavalo guarda `jovem: true`, que muda só o corpo e a altura da sela; os números são os de qualquer Cavalo de Amora.

**Trava:** `Potro.livre` esconde domesticação, criaturas raras, receitas de montaria e a parte de montaria do Bestiário até a conclusão. Quem já tinha montaria não perde nada. No Laboratório tudo fica liberado, com a opção "Aplicar aqui a trava da aventura".

**Tutorial:** 7 passos, com cada botão aparecendo só a partir do passo dele. "Pular" libera tudo.

**Save:** `athlas-potro` = etapa, passo do tutorial, cenouras extras dadas e aviso já mostrado.
