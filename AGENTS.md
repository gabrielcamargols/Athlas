# ATHLAS — orientações para o Codex

Estas instruções valem para todo o repositório `gabrielcamargols/Athlas`. Fale com Gah em português do Brasil, de forma direta.

## Escopo e economia de contexto

- Em pedidos de implementação, execute a etapa solicitada, valide e publique conforme o fluxo abaixo. Resolva decisões técnicas rotineiras pelos padrões do projeto. Pergunte apenas se faltar uma decisão indispensável ou houver risco concreto de perda.
- Em conversas de planejamento, dúvidas e inspeções, preserve os arquivos. Gere prompts somente quando solicitado. “Continue” retoma a etapa em andamento. Aguarde pedido explícito para a próxima atualização.
- Use a decisão mais recente de Gah e confira a implementação atual antes de alterar uma regra. Ideias, roteiros e prompts anteriores não comprovam que algo já existe.
- Confira a raiz Git, o remoto, a branch e o estado local. Antes de editar, guarde uma cópia datada dos arquivos afetados fora da árvore publicada. Preserve alterações locais e mantenha uma forma de reversão para migrações.
- Localize símbolos e leia trechos relevantes com busca e intervalos de linhas. Evite despejar o `index.html` inteiro, binários, logs extensos ou relatórios repetidos. Revise o diff da tarefa. Evite reformatação global, refatoração paralela e alterações de balanceamento sem pedido.

## Estrutura e plataforma

- RPG de ação isométrico em Three.js para navegador. A lógica está concentrada em `index.html`. Bibliotecas locais em `lib/`, modelos e arte em `assets/` e `models/`. Confirme os caminhos reais. Alguns comentários indicam módulos planejados.
- Reutilize os sistemas existentes. Use caminhos relativos com capitalização exata para GitHub Pages. Evite dependências remotas. Preserve a aventura individual. Multiplayer, servidores, nuvem e Códex de Criaturas aguardam etapa própria.
- Preserve teclado, mouse e toque em celular e tablet, especialmente no Xiaomi Pad 7. Confira legibilidade e áreas de toque em retrato e paisagem. Reaproveite materiais e recursos gráficos, evite alocações por quadro e efeitos pesados na HUD fixa.

## Cinco aventuras e dados

- Cada personagem tem mundo, inventário, progresso, exploração, construções, montarias, Pacto e desbloqueios independentes. Separe preferências do aparelho, parâmetros DEV e simulações dos dados de aventura.
- Preserve IDs e chaves existentes. Ao mudar formatos, versione e migre de forma idempotente. Valide a cópia migrada antes de substituir dados. Proteja backups, recuperação, exportação e importação. Evite recompensas duplicadas.
- Use aventuras descartáveis em testes. Nunca apague dados pessoais, limpe o armazenamento do jogador ou altere permissões do navegador. Preserve a exportação manual sem exigir downloads automáticos.

## Regras de jogo a preservar

- O início é na Vila de Amora. A primeira saída exige uma arma fabricada, LV 6 do personagem, cinco obras essenciais e autorização de Aldren após descobrir a falta de ferro. O mapa chega na despedida. O moinho depende do ferro da expedição.
- Integre o ensino de mecânicas aos tutoriais interativos e ao Manual do Aventureiro. Pause o mundo nas explicações, libere a prática e confira a ação real. Adapte indicações a teclado e toque. Reserve ilustrações para mecânicas complexas.
- A HUD é progressiva. Oculte por completo ações indisponíveis, espaços, atalhos e alvos de toque. Preserve recargas visíveis das ações aprendidas. A primeira arma libera estamina e ataque. Mantenha a escolha entre dois golpes iniciais e o movimento característico no LV 10 da arma.
- Cada arma conserva o tier. XP de combate e evolução paga com Bram contribuem para a mesma Maestria. Reutilize `CONFIG_MAESTRIA`, `ESPECIALIDADES` e `EXTRAS_MAESTRIA`. Presas da Tempestade são adagas. O suporte de armas nas costas foi removido. Mantenha a troca livre de arsenal restrita a DEV e Laboratório.
- O Pacto é permanente por personagem. A manifestação da Essência não tem vida própria. Ocultar o mascote preserva efeitos e passivas. A Suprema exige Pacto e LV 20 do personagem.
- Preserve ferramentas automáticas e quatro atalhos de consumíveis. Defina para cada item ID, nome, descrição, categoria, raridade, ícone, obtenção legítima, efeito, valor, empilhamento e uso rápido quando aplicável. Para fabricáveis, inclua receita, estação e desbloqueio. Verifique se é possível obter os primeiros materiais sem dependência circular. Evite introduzir fome, sede, durabilidade ou atributos distribuíveis sem pedido.
- Mantenha uma montaria pessoal por espécie e a capacidade por nível do estábulo. Preserve assobio, cercadinho, sela, carga, vida, estamina, ferimentos e tratamento. Respeite temperamento, habilidades e obtenção de cada espécie. Mantenha o mesmo potro de Davi até a entrega.
- Preserve tamanho, porte, cores e raridade persistidos de criaturas e montarias. Separe variação cosmética dos atributos de combate. Respeite restrições por ambiente, inclusive a Aranha de Pedra obtida por ovo, seu acesso às cavernas e a exceção de combate montado no Ninho da Tempestade.

## Arte, animação e interface

- Mantenha cartoon com cel shading, contornos escuros, cores limpas e silhuetas legíveis. As poses estilizadas usam 12 FPS. Física, deslocamento, câmera, entrada e HUD continuam fluidos.
- Na ausência de modelo para NPC, mob, chefe ou montaria, use cilindro provisório identificado, com cor e contorno. Preserve modelos definitivos e arquivos originais.
- Ao integrar GLB, inspecione malha, escala, eixos, ossos, clipes e encaixes reais. Preserve expressões 2D, oclusão, contato das patas e posição do cavaleiro em movimento. Respeite `Mount_Seat` quando presente. Evite duplicar selas integradas com a sela procedural.
- Prefira WebP otimizado, com alvo de 1024 px quando adequado. Para montarias, consulte `ferramentas/otimizar-textura-glb.py`. Use ícones próprios em vez de emojis. Reutilize os estilos da interface 05A/05B e as receitas do Laboratório de VFX.

## Central DEV 2.0

- Toda mecânica nova deve ter controles para testar, ajustar, simular estados e restaurar padrões. Preserve os controles existentes, seus IDs, valores, limites, atalhos e persistência.
- Organize por função em categorias existentes, com subabas e seletores. Nunca crie aba principal por atualização, arma, espécie, missão ou região. Exemplos de caminhos são **Personagem → Estamina**, **Montarias → Movimentação** e **Armas → Maestria**.
- Mantenha um controle único por parâmetro. Pesquisa, favoritos, recentes e painel flutuante apontam para a mesma origem. Preserve a seleção ao trocar de subaba. Diferencie a configuração de uma espécie dos dados do exemplar selecionado.
- Cadastre localidades em **Mundo → Teletransporte**, agrupadas por região e pesquisáveis. Valide piso, colisão e espaço. Preserve a montaria em local seguro quando necessário. Viagens de teste não avançam a campanha, concedem recompensas ou revelam permanentemente o mapa.

## Validação rápida

- Para código de jogo, priorize 1 a 3 minutos de testes focados com comandos curtos e limite de tempo. Confira sintaxe, inicialização, console e comportamento alterado usando estados preparados na Central DEV. Para documentação isolada, valide texto, links e diff.
- Em mudanças de persistência, teste com cópias descartáveis a migração repetida, recarga, isolamento entre aventuras, recuperação e ausência de perda ou duplicação. Amplie apenas a verificação necessária ao risco. Campanha completa e auditoria geral dependem de pedido explícito.
- Diferencie leitura de código, simulação, execução em navegador e teste físico. Informe limitações. Só declare FPS, desempenho ou resultados no Xiaomi Pad 7 quando medidos no aparelho.

## GitHub e publicação

Gah autoriza commit, push e publicação ao concluir cada implementação, correção ou integração solicitada, salvo instrução específica para trabalhar localmente. Consultas e testes isolados não geram publicação.

1. Confirme o destino `gabrielcamargols/Athlas`, a referência `main` e a configuração efetiva do GitHub Pages. Siga o fluxo existente. Respeite proteções de branch e use PR quando exigido.
2. Revise o diff e inclua apenas as mudanças da tarefa, com os assets necessários. Exclua credenciais, ambientes privados, saves, backups, caches e arquivos temporários. Preserve o trabalho de terceiros. Nunca use push forçado.
3. Corrija falhas da etapa, faça commit descritivo com o código da atualização quando houver e envie ao GitHub. Evite commits vazios. Confirme o SHA remoto.
4. Para alterações do jogo, acompanhe a implantação do commit pelo fluxo configurado. Quando possível, valide na URL pública um trecho ou asset da nova versão. Abrir uma página antiga não comprova atualização. Em caso de falha, investigue e resolva dentro do escopo. Informe bloqueios reais sem contornar permissões.

## Resposta final

Use até três tópicos curtos. Resuma a mudança e onde testar, os testes feitos e suas limitações, e o hash curto com o estado do envio e da publicação. Inclua o link público quando verificado. Diferencie commit local, push confirmado, deploy em andamento e versão no ar. Evite reproduzir o código inteiro.
