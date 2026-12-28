cd /tmp/claude-0/s/175181972410/scratchpad; rm -f poo/seq/*.jpg
r(){ node film/poo_seq.mjs "$1" .7 poo/seq toon=1 > poo/log_$2.txt 2>&1; }
r hook,wide,ask,nobody,down,arm:0:130 a & r arm:130,girl,still,chase,swim,out:0:20 b & r out:20,crowd,end,point,jump c & r wait,sun,shrink,gone,up,walk,two d & wait
grep -hE "ERR|FAIL|PAGE" poo/log_?.txt | grep -v 404; ls poo/seq | wc -l
MUS=poo/mus3.wav MG=.050 OUT=poo/mix.wav python3 film/poo_audio.py > poo/a.txt; tail -2 poo/a.txt
bash gopoo.sh | tail -6; python3 poo/st.py
