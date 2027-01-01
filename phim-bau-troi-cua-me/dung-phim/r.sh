cd "$(dirname "$0")"; for i in 0 1 2 3; do python3 film.py $((i*6590/4)) $(((i+1)*6590/4)) p$i.mp4 & done; wait
for i in 0 1 2 3; do echo "file p$i.mp4"; done > l.txt; ffmpeg -y -loglevel error -f concat -i l.txt -i mix.wav -c:v copy -c:a aac -b:a 224k -movflags +faststart -shortest film.mp4; ls -la film.mp4; echo XONG
