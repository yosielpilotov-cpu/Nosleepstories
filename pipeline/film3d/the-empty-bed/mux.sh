cd /tmp/claude-0/s/175181972410/scratchpad; rm -f hst/p?.mp4
for i in 1 2 3 4; do set -- $(echo "0 16.5|16.5 33|33 49.5|49.5 65.5834" | cut -d'|' -f$i); node film/render24.mjs hst_comp.html video $1 $2 hst/p$i.mp4 dir=seq > hst/r_$i.log 2>&1 & done; wait; grep -hE "ERR|FAIL|missing" hst/r_?.log | grep -v 404
for i in 1 2 3 4; do echo "file 'p$i.mp4'"; done > hst/l.txt
ffmpeg -v error -y -f concat -safe 0 -i hst/l.txt -i hst/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 23 -maxrate 7M -bufsize 14M -preset medium -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.76:level=false:attack=2:release=60" -c:a aac -b:a 192k -movflags +faststart -t 65.5834 hst/final.mp4
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,width,height,r_frame_rate:format=duration,size -of csv=p=0 hst/final.mp4 &
ffmpeg -hide_banner -i hst/final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 &
ffmpeg -hide_banner -i hst/final.mp4 -vf blackdetect=d=0.2:pix_th=0.06 -an -f null - 2>&1 | grep black_start &
wait; echo DONE
