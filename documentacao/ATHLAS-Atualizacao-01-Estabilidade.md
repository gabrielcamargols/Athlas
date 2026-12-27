# ATHLAS: Atualização 01, estabilidade e correções gerais

- **Data:** 26/12/2026
- **Versão anterior:** `1798246347-a33f` (`index.html` de 2.685.213 bytes, sha256 `0f6a5b8abcc2…`)
- **Versão nova:** `1798258013-235e` (sha256 `de4050da8bbb…`)
- **Cópia de segurança:** `ATHLAS-2026-12-26-antes-da-atualizacao-01.tar.gz`, com o projeto inteiro antes de qualquer mudança
- **Onde os testes rodaram:** navegador isolado e vazio. A aventura de quem joga não foi lida nem alterada
- **Aparelho físico:** nenhum foi usado. O que depende disso está na seção 5

## 1. Resumo

| | Quantidade |
|---|---|
| Comprovadamente corrigidos (no navegador de teste) | **10** |
| Parcialmente corrigidos | **2** (P1-07 e P2-04) |
| Fora desta atualização, não verificados de novo | **34** |

| Prioridade | Antes | Corrigidos | Parciais | Não tratados | Ainda abertos |
|---|---|---|---|---|---|
| P0 | 0 | 0 | 0 | 0 | **0** |
| P1 | 9 | 2 | 1 | 6 | **7** |
| P2 | 22 | 4 | 1 | 17 | **18** |
| P3 | 15 | 4 | 0 | 11 | **11** |
| Total | 46 | 10 | 2 | 34 | **36** |

## 2. O que mudou, problema por problema

| ID | Situação anterior | Alteração realizada | Resultado dos testes | Estado final | Pendências |
|---|---|---|---|---|---|
| P1-01 Quadro de missões | A última missão ficava na tela depois de concluída, por cima do minimapa | O quadro some sempre que não há missão acompanhada. Concluída sai na hora. "Tirar da tela" também tira a seta dessa missão | 9 de 9: Pacto, última missão, tirar, aceitar, salvar, recarregar, posição. Confirmado também na aventura jogada pelo robô | Corrigido | Nenhuma |
| P1-06 Avanço com Corte | Dano zero de 0,5 a 2,3 m; cortava através de parede | O corte acompanha o trajeto. Cada alvo leva dano uma vez por uso. Parede no meio segura o golpe | Acerta 1 vez a 0,5, 1, 2, 2,3, 2,6, 3,2, 4, 5 e 6 m; não acerta a 6,4, 7 e 8 m. Igual de 10 a 120 quadros por segundo | Corrigido | Nenhuma. Dano, recarga, estamina e alcance são os mesmos |
| P1-07 Arquivo único, sem testes nem histórico | Testes ficavam fora do projeto e não havia registro de versão | Testes na pasta `testes/`, cópia datada e versão anterior registrada | Os testes rodam a partir do projeto com um comando | **Parcial** | Dividir o arquivo principal, que ficou fora do escopo a pedido |
| P2-01 Controles da Pesca | Comum, incomum, raro e lendário não liam nem gravavam | Os 4 leem e gravam o peso real | Campo, −, +, barra deslizante, valor negativo e restaurar nos 4. Aba inteira: 62 de 62 | Corrigido | Nenhuma |
| P2-03 Avisos sobrepostos | Nível, lugar, receita e missão se cobriam | Fila única por importância. Repetidos se juntam. Menu, mapa e cena seguram a fila sem perder avisos | 33 de 33, em 6 tamanhos de tela: nunca há dois avisos grandes juntos | Corrigido | Nos celulares, os botões Customizar e DEV e o quadro de missões somem enquanto há um aviso grande e voltam sozinhos. Vida, minimapa, itens e botões de luta nunca somem |
| P2-04 Celular em pé | Direcional sobre a 1ª habilidade; treino atrás dos slots; botão de ação sobre o minimapa | Novas posições padrão para celular em pé e deitado | 13 tamanhos, de 360 × 640 a 1200 × 800, em 4 situações: 52 de 52 sem sobreposição | **Parcial** | Telas de 320 px (320 × 568 e 568 × 320) ainda têm sobreposição. Falta conferir em aparelho |
| P2-14 Toque curto | Tocar e soltar entre dois quadros não atacava | O toque entra na mesma fila de 0,25 s das habilidades | Mouse e toque, de 10 a 120 quadros por segundo: um toque, um ataque. Segurar, mira arrastada, arco, cancelamento e estamina iguais a antes | Corrigido | Conferir a sensação em aparelho |
| P2-17 Three.js externo | Sem internet, o jogo não abria | Three.js 0.170, a mesma versão, dentro do projeto. As letras do jogo também | Com a internet bloqueada: abre, carrega os modelos GLB e não pede nada para fora | Corrigido | A página em si ainda precisa ser baixada de onde está hospedada |
| P3-01 Alt + número | Não funcionava antes do Pacto e alcançava 7 armas | Alt + 1 a 9 e 0 usam só as armas que você tem. Alt + − e Alt + = passam por todas. Cada atalho pode ser escolhido em Personalizar HUD, Teclado | 10 de 10, com 15 armas. Não libera arma, não gasta item e fica salvo | Corrigido | Nenhuma |
| P3-02 Textos | "Em breve" e "inicial" em itens que já têm origem | Origens e usos vêm dos dados reais de lojas, receitas e obras | 136 itens lidos. Só a Sela diz "em breve", porque montarias não existem | Corrigido | Katana, Foice e Vanguarda dizem que ainda não podem ser obtidas em uma aventura nova |
| P3-07 Botões do topo | Área de toque de 38 px de altura | Área de 44 px, com o mesmo desenho | Armas, sacar, som e tela cheia com pelo menos 44 × 44 nos 3 formatos medidos | Corrigido | Relógio (42 px no tablet) e Ambiente (38 px no celular em pé) cresceram, mas não cabem 44 sem encostar no vizinho |
| P3-10 Passagem Secreta | Aparecia como Pântano Sombrio | Nome próprio na tela e marca própria no mapa | Antes de descobrir: sem nome e sem marca. Depois: identificada. A conta de lugares continua "de 8" | Corrigido | Nenhuma |

## 3. Controles novos na Central

29 controles, pela regra de que todo sistema novo tem controle:

- **Progressão, Avisos na tela:** tempo, agrupamento, testes de cada aviso e limpar a fila
- **Combate, Toque curto no ataque:** até quando conta como toque e quanto espera
- **Armas e Posturas, Atalhos de armas:** os 10 atalhos, próxima arma e voltar ao automático

Nenhum controle antigo saiu. A conferência de todas as abas foi repetida: resultado igual ao da auditoria, sem defeito novo, e com os 4 da Pesca funcionando.

## 4. Regressão

| O que foi repetido | Resultado |
|---|---|
| Aventura nova jogada por um robô, sem a Central: prólogo, primeira arma, Pacto, missões, coleta, fabricação, horta, comércio, Bram, Voltriz, Torre, névoas, Passagem Secreta e Guilda | Completa, 0 mortes, ritmo parecido com o da auditoria |
| 43 baterias antigas: combate, estamina, slots, maestria, ferreiro, inventário, itens, pesca, criaturas, equipamentos | 636 conferências certas e 13 falhas, todas já conhecidas |
| Saves feitos antes da atualização | Abrem com nível, moedas, itens, armas, maestria, missões, névoas e lugares iguais |
| Laboratório e Aventura | Nada feito no Laboratório mudou a Aventura |
| Personalização da HUD feita no jogo antigo | Mantida em 3 de 4 telas. Em 360 × 640, a fileira de itens que eu tinha posto no meio da tela foi afastada porque o quadro de missões agora fica ali. A posição guardada não se perde |

**Sobre as 13 falhas:** nenhuma é nova.

- Maestria e Bram (9): testes escritos para a curva antiga, de 20 XP.
- Foice (2) e pesca, cancelar em qualquer momento (1): já apareciam na auditoria.
- Pesca, atacar depois de pescar (1): refeito à parte, o ataque funciona; o problema é o teste.

**Outras observações:**

- Uma bateria de criaturas falhou uma vez, com a máquina ocupada. Repetida três vezes no jogo novo e três no antigo, passou em todas.
- As baterias antigas `g1`, `j4`, `k3`, `t5` e `w2`, que já falhavam por seguirem regras de etapas anteriores, não foram repetidas.
- Não medi desempenho: o navegador de teste não tem placa de vídeo.

## 5. O que depende de um aparelho físico

- P2-04: posição dos botões com o polegar, no celular em pé e deitado
- P2-14: sensação do toque rápido com FPS baixo
- P3-07: conforto dos botões do topo
- P2-03: tempo de leitura dos avisos em combate
- FPS, calor e memória no Xiaomi Pad 7

## 6. O que não mudou

Equipamentos, criaturas, chefes, missões, balanceamento, tiers, preços do ferreiro, história, Pacto, montarias e multiplayer. Animações a 12 FPS, física e modelos também não foram alterados. O suporte nas costas continua removido.

## 7. Continuam abertos

Fora desta atualização e sem nova verificação: P1-02, P1-03, P1-04, P1-05, P1-08 e P1-09, 17 problemas P2 e 11 problemas P3, todos descritos no Relatório Geral. A próxima grande atualização não foi iniciada.
