cd /tmp/claude-0/s/175181972410/scratchpad; rm -f fou/seq/*.jpg fou/p?.mp4
r(){ node film/fou_seq.mjs "$1" .7 fou/seq toon=1 2>&1 | grep -v 404 | grep -E "ERR|FAIL|PAGE"; }
r hook,five,still,see1,see2,right2 & r locks,idea,ask,him,see3 & r owes,right1,rem,listen,see4 & r lamps,off,pov & wait
echo frames $(ls fou/seq | wc -l)
python3 film/fou_audio.py > fou/audio.log
for i in 1 2 3 4; do set -- $(echo "0 8.7|8.7 17.4|17.4 26.1|26.1 34.8" | cut -d'|' -f$i); node film/render3d.mjs fou.html video $1 $2 fou/p$i.mp4 > fou/r_$i.log 2>&1 & done; wait; grep -hE "ERR|FAIL|missing" fou/r_?.log | grep -v 404
for i in 1 2 3 4; do echo "file 'p$i.mp4'"; done > fou/l.txt
ffmpeg -v error -y -f concat -safe 0 -i fou/l.txt -i fou/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.76:level=false:attack=2:release=60" -c:a aac -b:a 192k -movflags +faststart -t 34.8 fou/final.mp4
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,width,height:format=duration -of csv=p=0 fou/final.mp4
ffmpeg -hide_banner -i fou/final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -v error -y -i fou/final.mp4 -vf "fps=1/1.2,scale=250:-1,tile=8x4" -frames:v 1 fou/sheet.png; echo DONE
