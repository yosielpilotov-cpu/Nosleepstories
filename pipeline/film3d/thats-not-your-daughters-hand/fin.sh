# join the four parts, add the sound at -14 LUFS, encode
cd /tmp/claude-0/s/175181972410/scratchpad/arm/r; printf "file '%s'\n" v_a.mp4 v_b.mp4 v_c.mp4 v_d.mp4 > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy all.mp4
M=$(ffmpeg -hide_banner -i ../mix.wav -af loudnorm=I=-14:TP=-1.8:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$M" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
G=$(python3 -c "print(-14-($(g input_i)))"); echo "in $(g input_i) LUFS, gain $G"
ffmpeg -v error -y -i ../mix.wav -af "volume=${G}dB,alimiter=limit=0.72:attack=3:release=60:level=disabled" -ar 48000 a.wav
ffmpeg -v error -y -i all.mp4 -i a.wav -c:v libx264 -preset medium -crf 21 -maxrate 5M -bufsize 10M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest ../final.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,pix_fmt:format=duration,size -of compact ../final.mp4
ffmpeg -hide_banner -i ../final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
