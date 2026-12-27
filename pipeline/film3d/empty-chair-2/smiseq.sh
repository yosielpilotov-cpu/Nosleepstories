cd /tmp/claude-0/s/175181972410/scratchpad; rm -f smi/seq/*.jpg
r(){ node film/smi_seq.mjs "$1" .7 smi/seq toon=1 > smi/log_$2.txt 2>&1; }
r grin,two,bg a & r shut,shot,vf b & r look c & r ahead:0:104,rev:0:46 d & wait; r rev:46:100 a & r rev:100 b & wait
grep -hE "ERR|FAIL|PAGE" smi/log_?.txt | grep -v 404; ls smi/seq | wc -l; echo DONE
