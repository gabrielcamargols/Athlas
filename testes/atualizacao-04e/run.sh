cd /home/claude/at38; (cat cab.mjs base.inc lib.inc; cat $1.body; echo "await fim();") > r_$1.mjs; timeout ${T:-90} node r_$1.mjs > o_$1.txt 2>&1; echo "== $1 saída $?"; cut -c1-${W:-900} o_$1.txt
