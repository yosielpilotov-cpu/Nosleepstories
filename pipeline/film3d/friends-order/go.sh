cd /tmp/claude-0/s/175181972410/scratchpad; rm -f ord/seq/*.jpg ord/p?.mp4
r(){ node film/ord_seq.mjs "$1" .7 ord/seq toon=1 2>&1 | grep -v 404 | grep -E "ERR|FAIL|PAGE"; }
r hook,five,lift,cap & r rule,joke,dead,pee,belt & r laugh,sleep,knock,open & r me,loyal,alone,locks,turn & wait
echo frames $(ls ord/seq | wc -l)
python3 film/ord_audio.py > ord/audio.log
for i in 1 2 3 4; do set -- $(echo "0 9.4|9.4 18.8|18.8 28.2|28.2 37.6" | cut -d'|' -f$i); node film/render3d.mjs ord.html video $1 $2 ord/p$i.mp4 > ord/r_$i.log 2>&1 & done; wait; grep -hE "ERR|FAIL|missing" ord/r_?.log | grep -v 404
for i in 1 2 3 4; do echo "file 'p$i.mp4'"; done > ord/l.txt
ffmpeg -v error -y -f concat -safe 0 -i ord/l.txt -i ord/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k -movflags +faststart -t 37.6 ord/final.mp4
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,width,height:format=duration -of csv=p=0 ord/final.mp4
ffmpeg -hide_banner -i ord/final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -v error -y -i ord/final.mp4 -vf "fps=1/1.2,scale=250:-1,tile=8x4" -frames:v 1 ord/sheet.png; echo DONE
