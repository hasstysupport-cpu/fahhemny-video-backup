#!/bin/bash
cd /downloads/v3/b2; S=$(date +%s)
ls enc/*.tmp 2>/dev/null | xargs -r rm -f
for n in hook $(seq -w 1 39); do
  [ -f enc/$n.mp4 ] && continue
  [ $(( $(date +%s)-S )) -gt 70 ] && break
  if [ $n = hook ]; then src=../fahhemny_hook_v3b_50s.mp4; br=800k; else src=parts/$n.mp4; br=520k; fi
  ffmpeg -y -v error -i $src -an -c:v libx264 -preset fast -b:v $br -maxrate 1000k -bufsize 2000k -r 30 -pix_fmt yuv420p -g 60 -f mp4 enc/$n.tmp && mv enc/$n.tmp enc/$n.mp4
done
ls enc | grep -c '^[0-9a-z]*\.mp4$'
