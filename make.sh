#!/usr/bin/env bash
# Single-worker entry point. See BUILD.md for CUDA workers sharing the queue.
set -euo pipefail
cd "$(dirname "$0")"
work=${WORK:-"$PWD/work"}
export OUT="$work/frames"
mkdir -p "$OUT" "$work/print"
py=${PYTHON:-python3}
mode=${1:-all}
case "$mode" in all|render|score|grade|encode|scenes) ;; *) echo 'Choose all, render, score, grade, encode or scenes'; exit 1;; esac
if [[ $mode == render || $mode == all || $mode == scenes ]]; then
    if [[ $mode == scenes ]];then export SAVE_BLEND=1; fi
    for spec in gate:384 library:108 ride:300 rohm:180; do
        setname=${spec%:*}
        count=${spec#*:}
        if [[ $mode == scenes ]];then count=0; fi
        "${BLENDER:-blender}" -b --factory-startup --disable-autoexec -t "${THREADS:-4}" --python-exit-code 5 -P device.py -P shoot.py -- "$setname" --frames 0 "$count" 1
    done
fi
if [[ $mode == score || $mode == all ]];then
    "$py" score.py "$work/sound.wav"
fi
if [[ $mode == grade || $mode == all ]];then
    "$py" finish.py "$OUT" "$work/print"
fi
if [[ $mode == encode || $mode == all ]];then
    for i in {0000..1067};do test -s "$work/print/$i.png" || { echo "Missing $i.png";exit 2; };done
    ffmpeg -hide_banner -y -loglevel warning -framerate 24 -start_number 0 -i "$work/print/%04d.png" -i "$work/sound.wav" \
        -map 0:v -map 1:a -vf 'scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p' \
        -c:v libx264 -profile:v high -level:v 4.1 -threads 8 -preset slow -crf 15 -maxrate 16400k -bufsize 19000k -g 48 \
        -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
        -c:a aac -b:a 256k -ar 48000 -movflags +faststart \
        -metadata title='清华印象 · Tsinghua Impressions' -metadata comment='Instrumental adaptation of the Tsinghua school song by Zhang Lizhen. Piano samples by Alexander Holm, CC BY 3.0. VSCO 2 CE, CC0.' \
        "$work/Tsinghua-Impressions.mp4"
fi
