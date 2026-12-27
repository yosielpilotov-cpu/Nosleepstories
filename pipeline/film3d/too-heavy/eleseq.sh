rm -f ele/seq/*.jpg
r(){ node film/ele_seq.mjs "$1" .7 ele/seq toon=1 > ele/log_$2.txt 2>&1; }
r cab,panel,out,down,stairs a & r two,three,home,free b & r four,relief,back,inn:0:20 c & r inn:20,jump,last d & r scale e & wait
grep -hE "ERR|FAIL|PAGE" ele/log_?.txt | grep -v 404; ls ele/seq | wc -l
