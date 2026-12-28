#!/bin/bash
# Video 4: join the rendered shots in edit order, print the word-by-word captions onto the picture,
# lay the voiceover master under it, and make the HEVC send copy.
set -e
cd /tmp/claude-0/s/442011283251/scratchpad/v4/edit
python3 -c "
import json; segs=json.load(open('edl.json'))
open('concat.txt','w').write(''.join(f\"file 'segs/S{s['id']}.mp4'\n\" for s in segs))"
ffmpeg -v error -y -f concat -safe 0 -i concat.txt -c copy video_only.mp4
ffmpeg -v error -y -i video_only.mp4 -i ../vo/VIDEO4_VO_MASTER.wav -map 0:v -map 1:a -vf "ass=VIDEO4_BURN.ass" \
  -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -r 30 -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart VIDEO4_FINAL_1080p.mp4
ffprobe -v error -show_entries format=duration,size,bit_rate -of default=nw=1 VIDEO4_FINAL_1080p.mp4
ffmpeg -v error -y -i VIDEO4_FINAL_1080p.mp4 -c:v libx265 -preset faster -b:v 2600k -tag:v hvc1 -pix_fmt yuv420p -x265-params log-level=error -c:a aac -b:a 192k -movflags +faststart VIDEO4_SEND_1080p_HEVC.mp4
ls -la VIDEO4_FINAL_1080p.mp4 VIDEO4_SEND_1080p_HEVC.mp4
