rm -f poo/seq/*.jpg
r(){ node film/poo_seq.mjs "$1" .7 poo/seq toon=1 > poo/log_$2.txt 2>&1; }
r hook,wide,ask,nobody,out:0:60 a & r down,arm:0:140,girl:0:70 b & r arm:140,girl:70,still,chase:0:20 c & r chase:20,swim,out:60,crowd,end d & wait
grep -hE "ERR|FAIL|PAGE" poo/log_?.txt | grep -v 404; ls poo/seq | wc -l
