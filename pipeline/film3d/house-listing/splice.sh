# splice.sh <a|b> from:to,from:to ... : joins the four parts, swaps in the re-rendered seconds (house/<n>x1.mp4 ..., made with render3d.mjs house.html video from to), adds the mastered sound
n=$1; IFS=, read -ra P <<< "$2"; K=${#P[@]}
IN="-f concat -safe 0 -i house/$n.txt"; F="[0:v]split=$((K+1))"; for ((k=0;k<=K;k++)); do F="$F[s$k]"; done; F="$F;"; C=""; prev=0
for ((k=0;k<K;k++)); do IFS=: read -r a b <<< "${P[k]}"; IN="$IN -i house/${n}x$((k+1)).mp4"; F="$F[s$k]trim=start_frame=$prev:end_frame=$a,setpts=PTS-STARTPTS[p$k];[$((k+1)):v]setpts=PTS-STARTPTS[x$k];"; C="$C[p$k][x$k]"; prev=$b; done
F="$F[s$K]trim=start_frame=$prev,setpts=PTS-STARTPTS[p$K];$C[p$K]concat=n=$((2*K+1)):v=1:a=0,fps=30,format=yuv420p[v]"
ffmpeg -v error -y $IN -i house/master.wav -filter_complex "$F" -map "[v]" -map $((K+1)):a -c:v libx264 -preset medium -crf 23 -maxrate 10M -bufsize 20M -c:a aac -b:a 256k -movflags +faststart -t 42.7 house/final_$n.mp4
ls -la house/final_$n.mp4 | awk '{print $5}'; ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets:format=duration -of csv=p=0 house/final_$n.mp4 | tr '\n' ' '; date +%T
