# goh.sh <a|b> [query]: the film in four parallel parts, joined, with the sound
n=$1; q=$2; i=0
for r in "0 10.7" "10.7 21.4" "21.4 32.0" "32.0 42.7"; do i=$((i+1)); nice -n 4 node film/render3d.mjs house.html video $r house/$n$i.mp4 "$q" > house/r_$n$i.log 2>&1 & done; wait
grep -hE "ERR|FAIL|PAGE" house/r_$n?.log | grep -v 404 | sort | uniq -c | head
for i in 1 2 3 4; do echo "file '$n$i.mp4'"; done > house/$n.txt
ffmpeg -v error -y -f concat -safe 0 -i house/$n.txt -i house/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 23 -maxrate 11M -bufsize 22M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -t 42.7 house/film_$n.mp4
ls -la house/film_$n.mp4; ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,width,height:format=duration -of csv=p=0 house/film_$n.mp4; date +%T
