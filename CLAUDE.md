# ATHLAS — diretrizes permanentes

RPG de ação 2.5D isométrico em Three.js 0.170 (local, em `lib/`), visual cartoon cel-shaded, animação em 12 FPS com física fluida. Falar com o Gabriel em português do Brasil, com respostas curtas.

## Projeto
- `index.html` é o jogo (um único módulo). `assets/` tem modelos `.glb`, `.svg` e `.webp`. Usar só caminhos relativos (GitHub Pages).
- Aparelho-alvo: **Xiaomi Pad 7**. Preservar desempenho.
- Protótipo: priorizar agilidade.

## Testes
- Testar só o que mudou, mais sintaxe, inicialização e erros do console, em **1 a 3 minutos**, pela **Central DEV** (estados simulados).
- Dividir em comandos curtos com timeout.
- **Sem** campanha completa, **sem** auditoria massiva (só se ele pedir), **sem** relatórios longos.
- Nunca declarar como testado o que não foi verificado. Não afirmar FPS nem teste em aparelho físico.

## Entrega
Apenas: o que foi implementado, o que foi testado e pendências relevantes.

## Regras do jogo e do código
- **Sem permissão de download automático no navegador.** Não mexer em permissões da página (risco para os saves).
- Preservar todos os sistemas, saves (5 aventuras), IDs existentes e ferramentas da Central DEV. Todo sistema novo ganha controles na Central DEV.
- Não alterar balanceamento, animações, personagens ou cenário sem pedido. Manter compatibilidade com os GLB.
- Sem multiplayer, servidores ou nuvem.
- Fazer backup datado antes de modificar arquivos.
- NPCs sem modelo definitivo: cilindros provisórios cel-shaded com contorno. Ícones nunca são emoji.
- Item novo: ID único, nome, descrição, categoria, raridade, obtenção legítima, receita sem dependência circular, estação, desbloqueio, efeito, valor, empilhamento, slots rápidos e ícone.
- Sem fome, sede, durabilidade ou novo atributo distribuível.
- Interface progressiva: o que não foi desbloqueado fica totalmente ausente da HUD (sem cadeados nem botões apagados).
- O suporte de armas nas costas foi removido definitivamente; não recriar.
- Não avançar sozinho para a próxima grande atualização.

## Texturas de montarias
`python3 ferramentas/otimizar-textura-glb.py entrada.glb saida.glb --fonte original.glb --q 85` (1024 px, usa `cwebp -sharp_yuv`).
