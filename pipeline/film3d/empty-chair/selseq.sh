cd /tmp/claude-0/s/175181972410/scratchpad
r(){ nice -n 8 node film/sel_seq.mjs "$1" .7 sel/seq toon=1 > sel/log_$2.txt 2>&1; }
r ph1,ph2,bg1,arm a & r t1,ph3 b & r t2 c & r dont,ph4,bg2,bg3 d & wait
grep -hE "ERR|FAIL|PAGE" sel/log_?.txt | grep -v 404; grep -h "ms/frame" sel/log_?.txt; ls sel/seq | wc -l; echo DONE
