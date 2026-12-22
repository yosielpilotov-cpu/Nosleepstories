#!/bin/bash
# run.sh <log> <scene...> : full-resolution render of each scene to c_<scene>.mp4, skipping the finished ones
L=$1; shift; for s in "$@"; do [ -f c_$s.mp4 ] && continue; d=$(python3 -c "import json;print(json.load(open('timeline.json'))['scenes']['$s'])"); node /home/claude/nosleepstories/pipeline/film3d/render3d.mjs ep1.html video 0 $d t_$s.mp4 "s=$s" 2>&1 | grep -v PAGE >> $L && mv t_$s.mp4 c_$s.mp4; echo "done $s $(date +%T)" >> $L; done; echo ALL >> $L
