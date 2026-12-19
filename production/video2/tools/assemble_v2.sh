#!/bin/bash
# Join the 235 rendered shots and lay the voiceover master under them.
set -e
cd /tmp/claude-0/s/442011283251/scratchpad/v2/edit
python3 -c "
import json; segs=json.load(open('edl.json'))
open('concat.txt','w').write(''.join(f\"file 'segs/S{s['beat']:03}.mp4'\n\" for s in segs))"
ffmpeg -v error -y -f concat -safe 0 -i concat.txt -c copy video_only.mp4
ffmpeg -v error -y -i video_only.mp4 -i ../vo/VIDEO2_VO_MASTER.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart VIDEO2_FINAL_1080p.mp4
ffprobe -v error -show_entries format=duration,size,bit_rate -of default=nw=1 VIDEO2_FINAL_1080p.mp4
ffmpeg -v error -y -i VIDEO2_FINAL_1080p.mp4 -vf scale=1280:720 -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 160k -movflags +faststart VIDEO2_REVIEW_720p.mp4
ls -la VIDEO2_FINAL_1080p.mp4 VIDEO2_REVIEW_720p.mp4
