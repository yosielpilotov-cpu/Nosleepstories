i=0;for r in "0 1.3" "1.3 2.5" "2.5 3.75" "3.75 5";do i=$((i+1));node film/rhq.mjs hq.html video $r hq/p$i.mp4 k=.7 & done;wait
for i in 1 2 3 4;do echo "file 'p$i.mp4'";done > hq/l.txt
ffmpeg -v error -y -f concat -safe 0 -i hq/l.txt -i hq/s.wav -vf scale=1080:1920:flags=lanczos -af loudnorm=I=-16:TP=-1.5 -ar 48000 -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t 5 hq/test.mp4
ffprobe -v error -show_entries stream=codec_type,nb_frames,width,height -of csv=p=0 hq/test.mp4
ffmpeg -v error -y -i hq/test.mp4 -vf "fps=3.2,scale=240:-2,tile=8x2" -frames:v 1 hq/sheet.png
ffmpeg -hide_banner -i hq/test.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2; echo DONE
