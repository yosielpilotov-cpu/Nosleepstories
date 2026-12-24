# compose every scene, join, add the mix
python3 film/watch_audio.py
for s in s1 s2 s3 s4 s5 s6 s7 s8 s9 sa sb sc; do [ o_$s.mp4 -nt raw_$s.mp4 ] && [ o_$s.mp4 -nt film/compose_watch.py ] || python3 film/compose_watch.py $s; done
for s in s1 s2 s3 s4 s5 s6 s7 s8 s9 sa sb sc; do echo "file o_$s.mp4"; done > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy joined.mp4
ffmpeg -y -loglevel error -i joined.mp4 -i mix.wav -c:v libx264 -crf 25 -preset veryfast -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k -movflags +faststart -shortest it-only-watches.mp4
