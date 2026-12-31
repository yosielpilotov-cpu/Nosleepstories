cd /tmp/claude-0/s/175181972410/scratchpad; rm -f win/p?.mp4
for i in 1 2 3 4; do set -- $(echo "0 21|21 42|42 63|63 84" | cut -d'|' -f$i); node film/render24.mjs win_comp.html video $1 $2 win/p$i.mp4 dir=seq > win/c$i.log 2>&1 & done; wait; grep -hE "ERR|FAIL|missing" win/c?.log | grep -v 404 | sort | uniq -c | head
for i in 1 2 3 4; do echo "file 'p$i.mp4'"; done > win/l.txt
ffmpeg -v error -y -f concat -safe 0 -i win/l.txt -i win/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 23 -maxrate 5M -bufsize 10M -preset medium -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.76:level=false:attack=2:release=60" -c:a aac -b:a 192k -movflags +faststart -t 84 win/final.mp4
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,width,height,r_frame_rate:format=duration,size -of csv=p=0 win/final.mp4
ffmpeg -hide_banner -i win/final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -hide_banner -i win/final.mp4 -vf blackdetect=d=0.2:pix_th=0.06 -an -f null - 2>&1 | grep black_start; echo DONE
