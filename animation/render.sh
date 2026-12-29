#!/usr/bin/env bash
set -euo pipefail
ulimit -c 0
name=Four-of-a-kind
test ! -e "$name.mp4"
test ! -e "$name.gif"
python3 -B motion.py
python3 -B draw.py 1080 60 | ffmpeg -hide_banner -loglevel error -nostdin -threads 1 -filter_threads 1 -f rawvideo -pixel_format bgra -video_size 1080x1080 -framerate 60 -i - -vf 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p' -an -c:v libx264 -crf 13 -tune animation -threads 1 -preset fast -movflags +faststart -colorspace bt709 -color_primaries bt709 -color_trc bt709 -metadata title="Four of a kind" -metadata comment="Four congruent copies, one regular pentagon." "$name.mp4"
python3 -B draw.py 720 25 | ffmpeg -hide_banner -loglevel error -nostdin -threads 1 -filter_complex_threads 1 -f rawvideo -pixel_format bgra -video_size 720x720 -framerate 25 -i - -filter_complex '[0:v]split[p][v];[p]palettegen=stats_mode=full:reserve_transparent=1[colors];[v][colors]paletteuse=dither=none:diff_mode=rectangle' -loop 0 -threads 1 "$name.gif"
for f in "$name.mp4" "$name.gif";do
 ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of compact "$f"
 ffmpeg -v error -threads 1 -xerror -i "$f" -f null -
done
sha256sum "$name.mp4" "$name.gif" motion.py draw.py render.sh 182.svg
ls -lh "$name.mp4" "$name.gif"
