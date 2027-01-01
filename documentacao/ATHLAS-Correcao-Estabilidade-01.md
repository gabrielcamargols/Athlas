# ATHLAS — Correção de estabilidade 01

Isolamento dos saves e persistência dos equipamentos. Sem mecânicas novas e sem mudança de atributos.

## Fonte única de verdade
- `LOOK.pecas` (salvo em `brumas-look`) diz o que está vestido nos 5 slots, máscara incluída (`capacete: 'golem'`).
- `MascaraGolem.equipada` é só leitura e vem de `LOOK.pecas`. Não há como os dois discordarem.
- `athlas-golem` guarda a posse da máscara, a vitória e os três baús. O campo `equipada` continua no arquivo por compatibilidade e só é lido em save sem `pecas`.

## Ordem de leitura
- `loadLook()` chama `MascaraGolem.ler()` antes de tudo, no boot, em `Saves.reload()` e em `Previa.vestir()`.
- `Saves.reload()` lê o Golem antes da aparência. `Saves.quiet()` encerra a luta do Golem.

## Vestir e tirar
- Todo caminho passa por `ArmaduraPartes` e termina em `salvar()`. `Cust.set('armor', id)` chama `vestirConjunto()`.
- `ArmaduraPartes.pode(id)` confere a posse. A Central DEV passa `livre = true` em `Cust.set('armor', id, false, true)`.
- `Economia.foto()` guarda as 5 peças e `por()` as devolve com `ArmaduraPartes.devolver()`.

## Testes
`testes/correcao-estabilidade-01/`: `est1.body` (cenários 1 a 7) e `est2.body` (save antigo com máscara e prévia do menu).
