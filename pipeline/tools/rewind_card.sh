#!/bin/bash
# Replace a black "X earlier..." card with the hook shot played backwards (no black frames, audio untouched).
# usage: rewind_card.sh in.mp4 out.mp4 CARD_START CARD_END SRC_START SRC_END "FIVE DAYS EARLIER…"   (frame numbers, end exclusive)
# SRC = a stretch of the hook without burned-in text.
set -e
IN=$1 OUT=$2 C0=$3 C1=$4 S0=$5 S1=$6 TXT=$7
F=/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf
N=$((C1-C0)); M=$((S1-S0))
ffmpeg -v error -y -i "$IN" -filter_complex "[0:v]split=3[a][b][c];
[a]trim=start_frame=0:end_frame=$C0,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[a2];
[b]trim=start_frame=$S0:end_frame=$S1,reverse,setpts=(PTS-STARTPTS)*$N/$M,fps=30,tpad=stop_mode=clone:stop_duration=1,trim=end_frame=$N,setpts=PTS-STARTPTS,hue=s=0.35,rgbashift=rh=6:bh=-6,noise=alls=14:allf=t,
drawbox=y='mod(t*2900,1920)':h=10:w=1080:x=0:color=white@0.18:t=fill,
drawtext=fontfile=$F:text='$TXT':fontsize=78:fontcolor=white:borderw=6:bordercolor=black:x=(w-tw)/2:y=1130,
drawtext=fontfile=$F:text='<< REW':fontsize=40:fontcolor=white@0.8:borderw=3:bordercolor=black:x=90:y=300,format=yuv420p,setsar=1[b2];
[c]trim=start_frame=$C1,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[c2];
[a2][b2][c2]concat=n=3:v=1[v]" -map "[v]" -map 0:a -c:v libx264 -crf 20 -preset veryfast -c:a copy -movflags +faststart "$OUT"
