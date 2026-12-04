set -e
cd /downloads/v3/full
: > list.txt
echo "file 'parts/v9.mp4'" >> list.txt
for i in $(seq -w 1 39); do echo "file 'parts/$i.mp4'" >> list.txt; done
ffmpeg -y -v error -f concat -safe 0 -i list.txt -i mix_full.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest /downloads/v3/full/fahhemny_full.mp4
ls -la fahhemny_full.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 fahhemny_full.mp4
