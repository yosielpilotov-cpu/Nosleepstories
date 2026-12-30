cd /tmp/claude-0/s/175181972410/scratchpad; O=$1;shift;rm -f bur/t/*;L=();A=($@);n=${#A[@]};g(){ node film/bur_seq.mjs $1 .5 bur/t toon=1 2>&1|grep -v 404|grep -E "ERR|FAIL|PAGE"; }
P=(""  "" "" "");for i in "${!A[@]}";do k=$((i*4/n));P[$k]+="${P[$k]:+,}${A[$i]}";done;for p in "${P[@]}";do [ -n "$p" ]&&g "$p"& done;wait
for a in "${A[@]}";do L+=("bur/t/${a%@*}_t${a#*@}.jpg");done;bash sheet.sh $O ${COLS:-5} "${L[@]}"
