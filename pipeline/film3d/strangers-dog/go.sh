cd /tmp/claude-0/s/175181972410/scratchpad; rm -f str/seq/*.jpg str/p?.mp4
r(){ node film/str_seq.mjs "$1" .7 str/seq toon=1 2>&1 | grep -v 404 | grep -E "ERR|FAIL|PAGE"; }
r hook,hold,man,ran,dogs,run & r grip,bench,jog,free,open,neck & r rise,walk,out,lock,wrist & r bark,under,vote & wait
echo frames $(ls str/seq | wc -l)
python3 film/str_audio.py > str/audio.log
for i in 1 2 3 4; do set -- $(echo "0 9.5|9.5 19|19 28.5|28.5 38" | cut -d'|' -f$i); node film/render3d.mjs str.html video $1 $2 str/p$i.mp4 > str/r_$i.log 2>&1 & done; wait; grep -hE "ERR|FAIL|missing" str/r_?.log | grep -v 404
for i in 1 2 3 4; do echo "file 'p$i.mp4'"; done > str/l.txt
ffmpeg -v error -y -f concat -safe 0 -i str/l.txt -i str/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k -movflags +faststart -t 38 str/final.mp4
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,width,height:format=duration -of csv=p=0 str/final.mp4
ffmpeg -hide_banner -i str/final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -v error -y -i str/final.mp4 -vf "fps=1/1.2,scale=250:-1,tile=8x4" -frames:v 1 str/sheet.png; echo DONE
