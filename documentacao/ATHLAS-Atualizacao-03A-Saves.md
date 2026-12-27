# ATHLAS: como o save funciona desde a 03A

- Cada aventura é um registro único em `athlas-save:N` (N de 1 a 5, um por personagem). O Laboratório fica em `athlas-save:lab`.
- Backups: `athlas-save:N:b1` a `b3`. Save que não abriu: `athlas-save:N:ruim`. Antes de uma migração: `athlas-save:N:antes`.
- Vagas de teste do Laboratório: `athlas-save:t1` a `t5`. Nunca se misturam com as de verdade.
- `athlas-migracao` marca a conversão das chaves soltas, para ela nunca se repetir, nem depois de excluir o personagem.
- `athlas-aventuras` diz qual aventura está ativa.
- Registro: uma linha de cabeçalho (versão, identidade, número, data, tempo, resumo, tamanho e soma) e uma linha com os dados.
- Os dados são as mesmas chaves de antes (`brumas-*`, `athlas-*`), com os mesmos IDs. O jogo lê e grava por `LS`, que é memória; quem grava no aparelho é o `Salvador`.
- As chaves soltas de antes da 03A são convertidas uma vez e ficam guardadas como estavam.

## Para mudar o formato no futuro
1. Campo novo com valor padrão: não precisa de nada.
2. Mudança de formato: suba `VERSAO_SAVE` e escreva o passo em `MIGRACOES`.
3. A cada atualização do jogo, mude `VERSAO_JOGO`: isso faz um backup do save antes de jogar na versão nova.
4. Evento novo que não pode se perder: `Salvador.pedir('motivo')`.

## Cinco personagens (03B)
- Configuração do aparelho, igual para todos: as chaves de `DEVICE_KEYS`. Todo o resto é do personagem.
- Dado novo que um sistema grava por `save()` já nasce individual. Só entra em `DEVICE_KEYS` o que for configuração.
- Sistema novo com estado próprio precisa de `load()` chamado em `Saves.reload` e de limpeza em `Saves.quiet`. Depois, rode "Verificar isolamento" na aba Personagens.
- `athlas-heroi`: nome do personagem. As montarias ficam em `athlas-montarias` desde a 04A.
- `athlas-lugar` guarda posição, vida e hora do dia.

## Arquivo de aventura (03D)
- JSON com `jogo`, `tipo`, `formato` (2), `dadosV`, `jogoV`, `id`, `exportado`, `personagem`, `dados`, `tam` e `soma`. Só entram dados do personagem.
- `Transferencia.ler` confere tudo antes de mostrar. `Transferencia.importar` só grava em espaço vazio e relê o que gravou.
- Chave nova com JSON dentro: ponha em `Transferencia.TIPOS`. Chave que só serve à Central: ponha em `Transferencia.DEV`.
