rm -f fac/seq/*.jpg
r(){ node film/fac_seq.mjs "$1" .7 fac/seq toon=1 > fac/log_$2.txt 2>&1; }
r wide a & r eyes,top b & r look,ceil:0:12 c & r ceil:12 d & wait
grep -hE "ERR|FAIL|PAGE" fac/log_?.txt | grep -v 404; ls fac/seq | wc -l
