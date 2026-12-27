# ATHLAS, Atualização 04B: estábulo da Vila de Amora

- `CONFIG_ESTABULO`: vagas, moedas e materiais dos seis níveis, e vagas do cercadinho. Editável na aba Estábulo da Central.
- `Estabulo`: nível e liberação, por personagem, na chave `athlas-estabulo`. As montarias continuam em `athlas-montarias`.
- **Desbloqueio:** a futura missão do Davi deve chamar `Estabulo.liberar()`, que exige o moinho pronto. Até lá nada aparece na aventura.
- **Obra à parte:** aparece na tela Reconstrução, mas não entra na conta das seis construções nem no portão.
- `Estabulo.evoluir()` é a única cobrança, dentro de `Economia.transacao`: ou grava tudo, ou devolve tudo.
- **Vagas:** toda montaria domesticada ocupa uma, na baia ou com o jogador. Com o estábulo cheio, a nova vai para o cercadinho; com os dois cheios, a domesticação é recusada.
- **Cenário:** `PECAS_ESTABULO` diz de qual nível até qual cada peça aparece. Há oito lugares à vista; além disso a criatura fica recolhida no galpão.
