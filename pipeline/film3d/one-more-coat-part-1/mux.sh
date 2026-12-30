cd /tmp/claude-0/s/175181972410/scratchpad; rm -f cop/p?.mp4
r(){ node film/cop_seq.mjs "$1" .7 cop/seq toon=1 2>&1 | grep -v 404 | grep -E "ERR|FAIL|PAGE"; }
python3 film/cop_audio.py > cop/audio.log
for i in 1 2 3 4; do set -- $(echo "0 11|11 22|22 33|33 44" | cut -d'|' -f$i); node film/render3d.mjs cop.html video $1 $2 cop/p$i.mp4 > cop/r_$i.log 2>&1 & done; wait; grep -hE "ERR|FAIL|missing" cop/r_?.log | grep -v 404
for i in 1 2 3 4; do echo "file 'p$i.mp4'"; done > cop/l.txt
ffmpeg -v error -y -f concat -safe 0 -i cop/l.txt -i cop/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.76:level=false:attack=2:release=60" -c:a aac -b:a 192k -movflags +faststart -t 44 cop/final.mp4
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,width,height:format=duration -of csv=p=0 cop/final.mp4
ffmpeg -hide_banner -i cop/final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -v error -y -i cop/final.mp4 -vf "fps=1/1.2,scale=250:-1,tile=8x4" -frames:v 1 cop/sheet.png; echo DONE
