o=$1;shift;A=("$@");for j in 0 1 2 3;do l="";for((i=j;i<${#A[@]};i+=4));do l="$l,${A[i]}";done;[ -n "$l" ]&& node film/dog_seq.mjs "${l#,}" .7 dog/t toon=1 2>&1|grep -v 404|grep -E "ERR|FAIL|PAGE"|head -4 & done;wait
f="";for t in "${A[@]}";do f="$f dog/t/${t/@/_t}.jpg";done;bash sheet.sh $o ${COLS:-6} $f
