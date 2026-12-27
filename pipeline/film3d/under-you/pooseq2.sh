r(){ node film/poo_seq.mjs "$1" .7 poo/seq toon=1 > poo/log_$2.txt 2>&1; }
r crowd,point a & r end,gone:0:50 b & r gone:50,jump,up:0:40 c & r up:40,walk d & wait
grep -hE "ERR|FAIL|PAGE" poo/log_?.txt | grep -v 404; ls poo/seq | sed 's/_.*//' | sort | uniq -c | tr '\n' ' '
