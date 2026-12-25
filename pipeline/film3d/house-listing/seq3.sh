mkdir -p house/seqc
r(){ nice -n 8 node film/house_seq.mjs "$1" .7 house/seq > house/log3_$2.txt 2>&1; }
q(){ nice -n 8 node film/house_seq.mjs "$1" .7 house/seqc toon=1 > house/log4_$2.txt 2>&1; }
r yard,living a & r refl,kitchen b & r bed,street,end c & r door,stairs,bath d & wait
grep -hE "ERR|FAIL|PAGE" house/log3_?.txt; echo "A done $(date +%T)"
q yard,living,call a & q refl,kitchen,end b & q bed,street,stairs c & q you,door,bath d & wait
grep -hE "ERR|FAIL|PAGE" house/log4_?.txt; ls house/seq | wc -l; ls house/seqc | wc -l; echo "B done $(date +%T)"
