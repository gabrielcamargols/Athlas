#!/usr/bin/env bash
# Testes automáticos do ATHLAS. Precisa de Node, Python 3 e Playwright com Chromium.
#   bash testes/rodar.sh                      roda os testes da atualização 01
#   bash testes/rodar.sh atualizacao-02       roda os testes da atualização 02 (orientação)
#   PORTAO=1 bash testes/rodar.sh atualizacao-02-1/final   teste curto da atualização 02.1 (portão, obras, XP, animais, save antigo)
#   PORTAO=1 bash testes/rodar.sh atualizacao-02-1-parte-2   arco de Tobias, boatos e Adagas do Velho Caçador
#   bash testes/rodar.sh atualizacao-01/avisos  roda um só
#   bash testes/rodar.sh antigos              roda a bateria antiga inteira
#   bash testes/rodar.sh robo                 joga uma aventura nova do começo ao fim, sem DEV
#   ABAS=pesca,combate bash testes/rodar.sh central   confere os controles da Central, por aba
# Cada teste abre um navegador novo e vazio: o progresso de quem joga nunca é tocado.
cd "$(dirname "$0")/.."; export PROJETO="$PWD" SAIDA="${SAIDA:-$PWD/testes/_saida}" PORTA="${PORTA:-8140}"; mkdir -p "$SAIDA"; export URLJ="${URLJ:-http://localhost:$PORTA/index.html}"
export PLAYWRIGHT_DIR="${PLAYWRIGHT_DIR:-$(npm root -g 2>/dev/null)/}"
S=""; if ! curl -s -o /dev/null "$URLJ"; then python3 -m http.server "$PORTA" >/dev/null 2>&1 & S=$!; trap '[ -n "$S" ] && kill $S' EXIT; sleep 1; fi
um() { local f="$1" n; n=$(basename "$f"); case "$f" in
    antigos/*) case $n in ma*|kat*|fo_*) cat testes/antigos/cab-a.mjs;; *) cat testes/antigos/cab-b.mjs;; esac; echo; cat "testes/$f.body";;
    atualizacao-02-1-parte-2/*) cat testes/cab.mjs testes/atualizacao-02-1-parte-2/base.inc "testes/$f.body"; echo "await fim();";;
    atualizacao-02-1/*) cat testes/cab.mjs testes/atualizacao-02-1/base.inc "testes/$f.body"; echo "await fim();";;
    atualizacao-02/*) cat testes/cab.mjs testes/atualizacao-02/base.inc "testes/$f.body"; echo "await fim();";;
    *) cat testes/cab.mjs "testes/$f.body"; echo "await fim();";; esac > "$SAIDA/$n.mjs"
  (cd "$SAIDA" && timeout "${T:-600}" node "$n.mjs" > "$n.txt" 2>&1); echo "$n: saída $?, ok $(grep -ci '^ok' "$SAIDA/$n.txt"), falhas $(grep -c 'FALHA' "$SAIDA/$n.txt")"; }
rb() { (cat testes/robo/cab.mjs; [ -n "$2" ] && cat testes/robo/cabp.txt; cat "testes/robo/$1.body"; [ -n "$2" ] && echo "console.log('log', JSON.stringify(await ev(() => B.S.log))); console.log(errs.slice(0, 5)); await b.close();") > "$SAIDA/$1.mjs"; (cd "$SAIDA" && CK="$2" timeout 900 node "$1.mjs" > "$1.txt" 2>&1); echo "robô $1: saída $?"; }
case "${1:-atualizacao-01}" in
  robo) rb p1; rb p2 ck1.json; rb p20 ck2a.json; rb p21 ck20.json; rb p3 ck2a.json; cp "$SAIDA/ck3.json" "$SAIDA/ck3a.json"; python3 -c "import json,sys; sys.exit(json.load(open(sys.argv[1]))['z'] > -100)" "$SAIDA/ck3a.json" && rb p3b ck3a.json;  # só toca o sino de volta se ainda estiver no templo
    rb p4 ck3.json; for i in 5 6 7 8 9 10; do rb p$i ck$((i-1)).json; done; rb p12 ck11.json;;
  central) cd "$SAIDA"; ABAS="${ABAS:-combate,equipamentos,maestria,ferreiro,armas,ascensao,fauna,criaturas,mundo,narrativa,jornada,economia,agricultura,pesca,culinaria,consumiveis,icones,estamina,slots,treino,progressao,recursos,ordem,diagnostico,salvamento}" node "$PROJETO/testes/central/controles.mjs";;
  */*) um "$1";;
  *) for f in testes/$1/*.body; do f=${f#testes/}; um "${f%.body}"; done;;
esac
