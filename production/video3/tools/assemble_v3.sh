#!/bin/bash
# Join the rendered shots in edit order and lay the voiceover master under them; then make the HEVC send copy.
set -e
cd /tmp/claude-0/s/442011283251/scratchpad/v3/edit
python3 -c "
import json; segs=json.load(open('edl.json'))
open('concat.txt','w').write(''.join(f\"file 'segs/S{s['id']}.mp4'\n\" for s in segs))"
ffmpeg -v error -y -f concat -safe 0 -i concat.txt -c copy video_only.mp4
ffmpeg -v error -y -i video_only.mp4 -i ../vo/VIDEO3_VO_MASTER.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart VIDEO3_FINAL_1080p.mp4
ffprobe -v error -show_entries format=duration,size,bit_rate -of default=nw=1 VIDEO3_FINAL_1080p.mp4
ffmpeg -v error -y -i VIDEO3_FINAL_1080p.mp4 -c:v libx265 -preset faster -b:v 2400k -tag:v hvc1 -pix_fmt yuv420p -x265-params log-level=error -c:a aac -b:a 192k -movflags +faststart VIDEO3_SEND_1080p_HEVC.mp4
ls -la VIDEO3_FINAL_1080p.mp4 VIDEO3_SEND_1080p_HEVC.mp4
