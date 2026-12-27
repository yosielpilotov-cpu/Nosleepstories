cd /tmp/claude-0/s/175181972410/scratchpad; i=0
for r in "0.0 13.3" "13.3 26.6" "26.6 39.8667" "39.8667 53.1667"; do i=$((i+1)); node film/render3d.mjs poo.html video $r poo/p$i.mp4 > poo/r_$i.log 2>&1 & done; wait
grep -hE "ERR|FAIL|PAGE|missing" poo/r_?.log | grep -v 404 | head; for i in 1 2 3 4; do echo "file 'p$i.mp4'"; done > poo/l.txt
I=$(ffmpeg -hide_banner -nostats -i poo/mix.wav -af ebur128 -f null - 2>&1 | grep " I: " | tail -1 | awk '{print $2}')
ffmpeg -v error -y -i poo/mix.wav -af "volume=$(python3 -c "print(round(-13.5-($I),2))")dB,aresample=192000,alimiter=limit=0.80:attack=1.5:release=60:level=0,aresample=48000" -c:a pcm_s24le poo/master.wav
ffmpeg -v error -y -f concat -safe 0 -i poo/l.txt -i poo/master.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 21 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -t 53.1667 poo/final.mp4
ls -la poo/final.mp4; ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,width,height:format=duration -of csv=p=0 poo/final.mp4
ffmpeg -hide_banner -nostats -i poo/final.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E " I: |Peak:" | tail -2; echo DONE
