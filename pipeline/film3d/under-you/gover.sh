# picture from poo/pic.mp4 + one sound version:  gover.sh A|B|C
f(){ MUS=$1 MG=$2 OUT=poo/mix_$3.wav python3 film/poo_audio.py > poo/a_$3.txt 2>&1
I=$(ffmpeg -hide_banner -nostats -i poo/mix_$3.wav -af ebur128 -f null - 2>&1 | grep " I: " | tail -1 | awk '{print $2}')
ffmpeg -v error -y -i poo/pic.mp4 -i poo/mix_$3.wav -map 0:v -map 1:a -c:v copy -af "volume=$(python3 -c "print(round(-13.5-($I),2))")dB,aresample=192000,alimiter=limit=0.80:attack=1.5:release=60:level=0,aresample=48000" -c:a aac -b:a 256k -movflags +faststart -t 55.2333 poo/ver_$3.mp4
ffmpeg -v error -y -i poo/ver_$3.mp4 -ar 48000 poo/ms_$3.wav; sed "s#poo/master.wav#poo/ms_$3.wav#" poo/st.py > poo/st_$3.py
echo "== $3 clarity $(python3 poo/st_$3.py)"; tail -1 poo/a_$3.txt; grep "^1 " poo/a_$3.txt; ffmpeg -hide_banner -nostats -i poo/ver_$3.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E " I: |Peak:" | tail -2; }
case $1 in A) f poo/mus1.wav .05 A;; B) f poo/mus2.wav .030 B;; C) f none 0 C;; esac
