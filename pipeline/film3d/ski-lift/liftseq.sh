cd /tmp/claude-0/s/175181972410/scratchpad
r(){ nice -n 8 node film/lift_seq.mjs "$1" .7 lift/seq toon=1 > lift/log_$2.txt 2>&1; }
r cross,face,hold a & r yell,again,lights b & r whis,top,it c & r down,see,you d & wait
grep -hE "ERR|FAIL|PAGE" lift/log_?.txt | grep -v 404; grep -h "ms/frame" lift/log_?.txt; ls lift/seq | wc -l; echo DONE
