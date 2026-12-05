#!/bin/bash
# base picture + transparent overlay + mastered audio -> v1.mp4 (R1)
set -e
cd "$(dirname "$0")/.."
ffmpeg -hide_banner -loglevel error -y -i build/base.mp4 -i "${1:-build/overlay2.mov}" -i build/master.wav \
  -filter_complex "[1:v]format=yuva444p[o];[0:v][o]overlay=0:0:format=auto,format=yuv420p[v]" \
  -map "[v]" -map 2:a -c:v libx264 -profile:v high -preset slow -b:v 14M -maxrate 20M -bufsize 28M -r 30 \
  -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "${2:-v1.mp4}"
ffprobe -v error -show_entries format=duration,bit_rate:stream=codec_name,profile,width,height,r_frame_rate,sample_rate -of compact "${2:-v1.mp4}"
