#!/usr/bin/env bash
# Compare the finished 4K master and HD preview in a common BT.709 4:2:0 space.
set -eu
full=$(realpath "$1")
stream=$(realpath "$2")
mkdir -p "$3"
cd "$3"
ffmpeg -hide_banner -nostdin -nostats -xerror -threads 8 -i "$full" -threads 4 -i "$stream" \
    -filter_complex_threads 5 -filter_complex \
    '[0:v]setpts=PTS-STARTPTS,scale=1920:1080:flags=area+accurate_rnd:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p,split[x][y];[1:v]setpts=PTS-STARTPTS,split[r][s];[x][r]ssim=stats_file=ssim.txt:shortest=1[a];[y][s]psnr=stats_file=psnr.txt:shortest=1[b]' \
    -map '[a]' -map '[b]' -an -f null -
