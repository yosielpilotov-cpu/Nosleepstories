cd /tmp/claude-0/s/175181972410/scratchpad; rm -f bur/seq/*.jpg bur/p?.mp4
r(){ node film/bur_seq.mjs "$1" .7 bur/seq toon=1 2>&1 | grep -v 404 | grep -E "ERR|FAIL|PAGE"; }
r hook,water,head,quit,shovel & r ask,q,nose,corr,wave & r dig,one,three,lunch & r under,run,still,end & wait
echo frames $(ls bur/seq | wc -l)
python3 film/bur_audio.py > bur/audio.log
for i in 1 2 3 4; do set -- $(echo "0 9.9|9.9 19.8|19.8 29.6|29.6 39.4" | cut -d'|' -f$i); node film/render3d.mjs bur.html video $1 $2 bur/p$i.mp4 > bur/r_$i.log 2>&1 & done; wait; grep -hE "ERR|FAIL|missing" bur/r_?.log | grep -v 404
for i in 1 2 3 4; do echo "file 'p$i.mp4'"; done > bur/l.txt
ffmpeg -v error -y -f concat -safe 0 -i bur/l.txt -i bur/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.76:level=false:attack=2:release=60" -c:a aac -b:a 192k -movflags +faststart -t 39.4 bur/final.mp4
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,width,height:format=duration -of csv=p=0 bur/final.mp4
ffmpeg -hide_banner -i bur/final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -v error -y -i bur/final.mp4 -vf "fps=1/1.2,scale=250:-1,tile=8x4" -frames:v 1 bur/sheet.png; echo DONE
