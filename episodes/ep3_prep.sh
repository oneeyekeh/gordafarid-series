#!/bin/bash
# Three whole sentences said a little slower (never a single word). Makes takes/op1s.mov, g2s.mov, rb3s.mov.
sl(){ ffmpeg -v error -y -ss $2 -to $3 -i takes/$1.mp4 -filter_complex "[0:v]setpts=PTS/$5,fps=24[v];[0:a]atempo=$5[a]" -map '[v]' -map '[a]' -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a pcm_s16le -ar 48000 takes/$4.mov </dev/null; }
sl op1 9.80 11.27 op1s .88
sl g2 14.08 16.49 g2s .88
ffmpeg -v error -y -i takes/rb3-1080.mp4 -filter_complex "[0:v]setpts=PTS/.93,fps=24[v];[0:a]atempo=.93[a]" -map '[v]' -map '[a]' -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a pcm_s16le -ar 48000 takes/rb3s.mov </dev/null
