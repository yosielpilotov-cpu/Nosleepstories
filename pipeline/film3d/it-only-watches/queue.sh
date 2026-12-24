# queue.sh <log> scene... : renders whole scenes to raw_<s>.mp4 (dur from timeline.json)
log=$1; shift
for s in "$@"; do d=$(python3 -c "import json;print(json.load(open('timeline.json'))['scenes']['$s'])"); node film/render3d.mjs scenes.html video 0 $d tmp_$s.mp4 "s=$s" >> $log 2>&1 && mv tmp_$s.mp4 raw_$s.mp4 && echo "DONE $s $(date +%T)" >> $log; done
