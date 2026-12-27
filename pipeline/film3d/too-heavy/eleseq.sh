rm -f ele/seq/*.jpg
r(){ node film/ele_seq.mjs "$1" .7 ele/seq toon=1 > ele/log_$2.txt 2>&1; }
r cab,panel,out,relief,run a & r two,stairs,last b & r three,home:0:80,scale c & r four,home:80 d & wait
grep -hE "ERR|FAIL|PAGE" ele/log_?.txt | grep -v 404; ls ele/seq | wc -l; cat ele/log_?.txt | grep "ms/frame"
