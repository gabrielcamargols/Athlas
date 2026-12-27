# Arquitetura e Guia de Estruturação — Projeto RPG 2.5D (Three.js)

Este documento é a **fonte única da verdade** do projeto. Sempre que iniciar uma nova conversa com uma IA (Claude, Gemini ou ChatGPT) para programar ou ajustar um módulo, envie este arquivo junto para manter a consistência do código e do game design.

---

## 1. Visão Geral do Jogo
* **Gênero:** Action RPG / PvPvE Isométrico no navegador.
* **Referência de Loop:** Combate tático e modo *Brumas (Mists)* de **Albion Online** em escala indie — mapas instanciados com monstros, coleta de recursos, baús disputados, Bosses e portais de extração para partidas solo ou salas pequenas (2x2 ou 4 a 10 jogadores).
* **Progressão sem Classes Fixas:** O estilo de luta é definido pela combinação de **Arma Equipada** + **Essência Inicial (com Mascote Flutuante)**.

---

## 2. Stack Técnica e Ambiente de Desenvolvimento
* **Engine 3D/2.5D:** `Three.js` (JavaScript/TypeScript modular).
* **Bundler:** `Vite` (para recarregamento rápido e organização em módulos ES).
* **Interface (HUD):** `HTML / CSS` puro sobreposto ao `<canvas>` (responsivo para PC, celular e tablet).
* **Multiplayer (Fase 2):** `Colyseus` (Node.js + WebSockets) para sincronização de salas pequenas.
* **Ambiente do Desenvolvedor:** Sem PC local; desenvolvimento feito em **Xiaomi Pad 7** e celular via **GitHub Codespaces** (VS Code no navegador), com deploy automático no **GitHub Pages** ou **Vercel**.
* **Edição de Assets 2D:** Recorte e transparência de PNGs no tablet via *ibisPaint X*, *HiPaint* ou *Photopea*.

---

## 3. Estrutura Técnica do 2.5D (Rig Procedural via Código)
O jogo mistura **cenário 3D estilizado** com **personagens 2D rigados via código** (sem spritesheets e sem Blender/Spine):

1. **Hierarquia por `THREE.Group`:**
   ```text
   playerRoot (posição no mapa + rotação/espelhamento)
   ├── shadowBlob (sombra circular no chão em y = 0.02)
   ├── pelvisGroup
   │   ├── leftLegGroup -> leftShinGroup -> leftBoot
   │   ├── rightLegGroup -> rightShinGroup -> rightBoot
   │   └── torsoGroup
   │       ├── headGroup
   │       ├── backArmGroup -> backForearm -> backHand -> offhandSocket
   │       └── frontArmGroup -> frontForearm -> frontHand -> weaponSocket
   └── mascotRoot (flutua seguindo o ombro com atraso suave via lerp)
   ```
2. **Regras de Renderização para evitar bugs no WebGL:**
   * Usar `PlaneGeometry` com `MeshLambertMaterial` ou `MeshToonMaterial` (para reagir à luz e à névoa do cenário).
   * Ativar `alphaTest: 0.5` e `transparent: false` nas peças do corpo para evitar conflitos de transparência.
   * Ativar `side: THREE.DoubleSide` para permitir virar o personagem (`scale.x = -1`) sem que as peças desapareçam.
   * Aplicar micro-espaçamentos no eixo `Z` local de cada camada (ex: `-0.02`, `0`, `+0.02`, `+0.04`) para evitar *Z-fighting*.
3. **Câmera Isométrica:**
   * `PerspectiveCamera` com FOV baixo (`30` a `40`), inclinada entre 45° e 55°, seguindo o jogador suavemente com `vector.lerp()`.
   * `Raycaster` projetado em um plano matemático invisível (`y = 0`) para capturar a posição exata da mira do mouse.

---

## 4. Sistema de Controles (Slots Desacoplados)
No código, **nunca amarre habilidades diretamente às teclas**. Use nomes de slots funcionais para facilitar o suporte simultâneo a PC e Touch:

| Slot no Código | PC (WASD + Mouse) | Mobile / Tablet (Touch) | Origem |
| :--- | :--- | :--- | :--- |
| `move` | `W A S D` | Joystick virtual (polegar esquerdo) | Personagem |
| `aim` | Cursor do Mouse | Direção do joystick / mira automática | Personagem |
| `basic` | Clique Esquerdo (`LMB`) | Botão principal (polegar direito) | **Arma** |
| `secondary` | Clique Direito (`RMB`) | Botão 1 | **Arma** |
| `mobility` | `Espaço` | Botão 2 | **Arma** *(+ efeito da Essência)* |
| `elemental` | `E` | Botão 3 | **Essência / Mascote** |
| `ultimate` | `R` | Botão 4 | **Essência / Mascote** |

---

## 5. As 6 Armas Iniciais (`src/data/weapons.js`)
Qualquer jogador pode trocar de arma livremente. A arma define o alcance, o ritmo de ataque, a pose do rig e os slots `basic`, `secondary` e `mobility`:

1. **Manopla com Espinhos** *(Curto alcance / Impacto — Pose: Punhos)*
   * `basic`: Sequência pesada de socos que desgasta a postura do alvo.
   * `secondary` (**Quebra-Crânio**): Soco carregado frontal que empurra e aplica *stun* curto.
   * `mobility` (**Avanço Brutal**): Investida curta que atropela e causa dano no contato.
2. **Espada com Lâmina Larga** *(Corpo a corpo / Área — Pose: 2 Mãos)*
   * `basic`: Cortes largos e pesados em arco amplo.
   * `secondary` (**Giro Cortante**): Giro de 360° atingindo todos os inimigos ao redor.
   * `mobility` (**Salto Esmagador**): Pula uma curta distância e bate a lâmina no chão.
3. **Pistola** *(Médio alcance / Ágil — Pose: 1 Mão)*
   * `basic`: Disparos rápidos e contínuos com boa mobilidade ao atirar.
   * `secondary` (**Rajada**): Dispara 3 tiros rápidos em leque ou tiro carregado explosivo.
   * `mobility` (**Rolamento Tático**): Rola na direção do movimento mantendo a pressão.
4. **Besta** *(Longo alcance / Pesado — Pose: 2 Mãos)*
   * `basic`: Virotes de alcance longo com dano alto por acerto.
   * `secondary` (**Virote Perfurante**): Disparo em linha reta que atravessa inimigos e quebra escudos.
   * `mobility` (**Recuo com Gancho**): Salta para trás (oposto à mira) deixando um virote que aplica lentidão.
5. **Lança** *(Corpo a corpo longo / Controle — Pose: Haste)*
   * `basic`: Estocadas rápidas em linha reta com alcance estendido.
   * `secondary` (**Varredura**): Golpe amplo que empurra inimigos para manter a distância ideal.
   * `mobility` (**Investida da Lança**): Avança rápido em linha reta perfurando quem estiver no caminho.
6. **Duas Adagas** *(Curto alcance / Assassino — Pose: Dupla)*
   * `basic`: Combo muito rápido de cortes curtos que aplica sangramento.
   * `secondary` (**Corte Cruzado**): Avança um passo e causa dano crítico em alvos com menos de 40% de vida.
   * `mobility` (**Passo Sombrio**): *Dash* curtíssimo e quase instantâneo com janela de esquiva.

---

## 6. As 4 Essências Iniciais e Mascotes (`src/data/elements.js`)
Cada jogador escolhe uma Essência inicial e recebe um **Mascote Flutuante** que o acompanha, executa passivas automáticas e canaliza as skills `E` e `R`.

* **Ciclo de Vantagens:** `Pira → Zéfiro → Basalto → Maré → Pira`
  * **Vantagem:** `+25%` de dano e quebra de postura mais rápida contra Bosses/inimigos.
  * **Desvantagem:** `-20%` de dano (compensável trocando de arma).

| Essência | Passiva do Mascote | Skill Elemental (`E`) | Ultimate (`R`) | Evolução Futura |
| :--- | :--- | :--- | :--- | :--- |
| **Pira** | A cada 3 ataques seus, dispara brasa que aplica **Queimadura**. | **Explosão Solar:** Avança até o cursor e explode em círculo. | **Supernova:** Cresce em orbe gigante e dispara ondas de calor. | Magma / Lava |
| **Maré** | Gera um pequeno **Escudo de Água** a cada 8s. | **Maré Baixa:** Cone de água que empurra e aplica **Lentidão**. | **Vórtice Abissal:** Redemoinho que puxa inimigos e causa dano contínuo. | Geada / Cristal |
| **Zéfiro** | Concede **+10% de velocidade** após acertar uma skill. | **Lâmina de Vento:** Projétil rápido em linha que atravessa alvos. | **Ciclone:** Gira ao redor do jogador desviando projéteis e dando dano. | Voltagem / Raio |
| **Basalto** | A cada 4 ataques seus, bate no chão e **reduz a defesa** do alvo por 3s. | **Pilar Sísmico:** Impacto no cursor com **Atordoamento** curto. | **Colapso:** Cai como meteoro quebrando a postura de Bosses. | Vazio / Eclipse |

### Progressão do Mascote
* **Coleta de Recursos:** Evolui o núcleo do mascote (atributos e força da passiva).
* **Missões:** Desbloqueiam habilidades alternativas para o slot `E`.
* **Bosses:** Dropam Fragmentos de Essência para novas Ultimates (`R`) e despertar de Essências avançadas (Lava, Raio, etc.).

---

## 7. Estrutura Recomendada de Pastas
Manter arquivos pequenos (abaixo de 300–400 linhas) para facilitar a edição no tablet/celular e evitar que IAs quebrem código antigo:

```text
projeto-rpg/
├── ARQUITETURA.md          # Este documento
├── index.html              # Canvas do jogo + container do HUD
├── rig-editor.html         # Ferramenta auxiliar para ajustar pivôs das peças PNG
├── package.json            # Dependências (three, vite)
├── public/
│   └── assets/
│       ├── dummy/          # Peças PNG do manequim de testes
│       ├── weapons/        # PNGs das 6 armas
│       └── mascots/        # PNGs dos 4 mascotes
└── src/
    ├── main.js             # Loop principal (init, update, render)
    ├── core/
    │   ├── scene.js        # Cena, luzes, névoa e câmera isométrica
    │   └── input.js        # Leitura de WASD/Mouse + Joystick Touch
    ├── data/
    │   ├── weapons.js      # Dados e balanceamento das 6 armas
    │   └── elements.js     # Dados das 4 essências e tabela de vantagens
    ├── rig/
    │   ├── RigBuilder.js   # Monta os THREE.Group a partir do JSON de pivôs
    │   └── Animator.js     # Animações procedurais (idle, run, attack, dash)
    ├── combat/
    │   ├── Telegraph.js    # Indicadores visuais no chão (círculo, cone, linha)
    │   ├── CombatSystem.js # Execução de skills, cooldowns, dano e vantagem
    │   └── MascotAI.js     # Flutuação, passiva automática e cast de E/R
    └── ui/
        └── hud.js          # Barras de vida, cooldowns e seletor de arma/essência
```

---

## 8. Roadmap de Desenvolvimento (Passo a Passo)
1. **Etapa 1 — Setup e Arena Vazia:** Criar o repositório no GitHub com Vite + Three.js, chão 3D plano, luzes, névoa e câmera isométrica seguindo um cubo provisório via WASD + Joystick Touch.
2. **Etapa 2 — Rig de Testes:** Criar o `rig-editor.html` para encaixar as peças PNG do manequim de testes e gerar o JSON de pivôs. Implementar `RigBuilder.js` e `Animator.js` (respiração, corrida e golpe).
3. **Etapa 3 — Combate Base (6 Armas + 4 Essências):** Implementar `weapons.js`, `elements.js`, telegrafia no chão (`Telegraph.js`), boneco de treino com barra de vida e troca rápida de arma/essência na tela para testes.
4. **Etapa 4 — Loop das Brumas (Offline):** Adicionar 1 inimigo comum, 1 Boss com padrão de telegrafia, coleta de recursos, baú de loot e portal de extração.
5. **Etapa 5 — Arte Final e Multiplayer:** Substituir o manequim de testes pelos personagens definitivos e integrar salas 2x2 usando Colyseus.