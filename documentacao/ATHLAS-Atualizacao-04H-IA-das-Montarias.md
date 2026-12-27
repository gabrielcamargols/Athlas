# ATHLAS — Atualização 04H: Inteligência Artificial das Montarias

- **Onde mexer:** `CONFIG_IA_MONTARIA` (distâncias, agressividade, recuo, frequência), `ORDENS_MONTARIA` (nome, ícone, quem entende), `CONFIG_MONTARIAS.segue` (acompanhamento).
- **Módulos:** `IAMontaria` (decide, anda, luta), `Radial` (menu), `DevIAMontaria` (Central, aba IA das montarias).
- **Corpo único:** `Montado` e `Atropelo` leem `Montado.S/b/m`. Montado é a criatura da sela; a pé é a que `IAMontaria` conduz. As habilidades, custos e recargas são os mesmos nos dois casos.

## Decisão (a cada 0,25 s)
Indo ao estábulo → esperando fora (casa, mina, templo, ninho, luta de chefe) → atacando → abrigando-se → seguindo.
Pacífica nunca chega em "atacando". Agressiva só com as ordens Proteger, Combate livre ou Atacar alvo, e com vida acima do mínimo.

## Navegação
Desvio à frente (1 a 3 m); com uma parede no meio, segue as migalhas do dono. Parada, sai de perto de moradores, objetos, portão e névoas.
Resgate: presa por algumas medidas, atrasada 7 s ou a mais de 22 m. Reaparece fora da câmera, com caminho até o dono, nunca do outro lado de um portão.

## Limites
Uma montaria ativa. Estado `acompanhando`: uma recém-domesticada, só segue; ao chegar na vila vai para a baia, o cercadinho ou espera ali.
O save guarda só a ordem fixa quando ela é diferente da padrão (`m.ordem`).
