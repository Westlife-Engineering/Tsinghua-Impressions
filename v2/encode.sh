#!/usr/bin/env bash
# input print directory, stereo PCM file, output movie and optional format
set -euo pipefail
frames=${1:?}
sound=${2:?}
out=${3:?}
mode=${4:-preview}
threads=${THREADS:-8}
count=$("${PYTHON:-python3}" "$(dirname "$0")/timeline.py" --count)
for ((i=0;i<count;i++)); do
    printf -v file '%s/%04d.png' "$frames" "$i"
    [[ -s "$file" ]] || { echo "Missing $file" >&2; exit 1; }
done
printf -v extra "%s/%04d.png" "$frames" "$count"
[[ ! -e "$extra" ]] || { echo "Frames beyond the edit in $frames" >&2; exit 1; }
mkdir -p "$(dirname "$out")"
case "$mode" in
    master)
        pix=yuv444p10le
        codec=(-c:v prores_ks -vendor apl0 -profile:v 4 -alpha_bits 0 -c:a pcm_s24le)
        ;;
    preview)
        pix=yuv420p
        codec=(-c:v libx264 -preset slow -bf 0 -crf "${CRF:-15.8}" -maxrate 15400k -bufsize 21000k -g 48 -profile:v high -level:v 4.1 -c:a aac -b:a 320k -movflags +faststart)
        ;;
    draft)
        pix=yuv420p
        codec=(-c:v libx264 -preset fast -crf 14 -g 48 -c:a aac -b:a 320k -movflags +faststart)
        ;;
    *) echo 'Unknown format' >&2; exit 2 ;;
esac
ffmpeg -hide_banner -nostdin -loglevel warning -y -framerate 24 -start_number 0 -threads 4 -i "$frames/%04d.png" -i "$sound" \
    -map 0:v:0 -map 1:a:0 -vf "scale=flags=lanczos+accurate_rnd+full_chroma_int:in_range=full:out_range=tv:out_color_matrix=bt709,format=$pix" \
    "${codec[@]}" -threads "$threads" -filter_threads 4 -ar 48000 -movie_timescale 48000 \
    -colorspace bt709 -color_trc bt709 -color_primaries bt709 -color_range tv \
    -metadata title="清华印象 · Tsinghua Impressions" \
    -metadata comment="Instrumental arrangement of Tsinghua school song by Zhang Lizhen. Piano samples by Alexander Holm, CC BY 3.0. VSCO 2 CE, CC0." \
    "$out"
