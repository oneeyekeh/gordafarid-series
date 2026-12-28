#!/bin/bash
# sharpen.sh TAKE SHARPENED : makes takes/TAKE-1080.mp4, half the AI-sharpened file and half the original, with light camera grain.
# The sharpened file alone flattens skin and turns small marks into hard lines; the mix keeps faces real.
ffmpeg -v error -y -i "takes/$1.mp4" -i "$2" -filter_complex "[0:v]scale=1080:1920:flags=lanczos,format=yuv420p[a];[1:v]format=yuv420p[b];[a][b]blend=all_mode=average,noise=c0s=7:c0f=t+u,format=yuv420p[v]" -map "[v]" -map 0:a -c:v h264_videotoolbox -b:v 22M -c:a copy "takes/$1-1080.mp4" </dev/null
