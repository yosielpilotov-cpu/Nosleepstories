cd /tmp/claude-0/s/175181972410/scratchpad
r(){ nice -n 8 node film/nye_seq.mjs "$1" .7 nye/seq toon=1 > nye/log_$2.txt 2>&1; }
r open:0:70,mirror,yell a & r look:28,win:20,side,door b & r party,quiet:0:25,stairs c & r open:70,lock,quiet:25,face d & wait
grep -hE "ERR|FAIL|PAGE" nye/log_?.txt | grep -v 404; grep -h "ms/frame" nye/log_?.txt; ls nye/seq | wc -l; echo DONE
