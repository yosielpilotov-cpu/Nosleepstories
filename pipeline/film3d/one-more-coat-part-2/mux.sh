cd /tmp/claude-0/s/175181972410/scratchpad; rm -f co2/p?.mp4
for i in 1 2 3 4; do set -- $(echo "0 21.75|21.75 43.5|43.5 65.25|65.25 86.7084" | cut -d'|' -f$i); node film/render24.mjs co2_comp.html video $1 $2 co2/p$i.mp4 dir=seq > co2/c$i.log 2>&1 & done; wait; grep -hE "ERR|FAIL|missing" co2/c?.log | grep -v 404 | sort | uniq -c | head
for i in 1 2 3 4; do echo "file 'p$i.mp4'"; done > co2/l.txt
ffmpeg -v error -y -f concat -safe 0 -i co2/l.txt -i co2/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 23 -maxrate 5M -bufsize 10M -preset medium -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.76:level=false:attack=2:release=60" -c:a aac -b:a 192k -movflags +faststart -t 86.7084 co2/final.mp4
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,width,height,r_frame_rate:format=duration,size -of csv=p=0 co2/final.mp4
ffmpeg -hide_banner -i co2/final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -hide_banner -i co2/final.mp4 -vf blackdetect=d=0.2:pix_th=0.06 -an -f null - 2>&1 | grep black_start; echo DONE
