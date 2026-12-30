set -e; v=$1; pids=
for k in 0 1 2 3; do node render.cjs seg $k 4 p$k.mp4 30 > p$k.log 2>&1 & pids="$pids $!"; done
for p in $pids; do wait $p; done
printf "file 'p%s.mp4'\n" 0 1 2 3 > l.txt
ffmpeg -y -v error -f concat -i l.txt -i $v.mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest $v.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -show_entries format=duration,size -of compact $v.mp4
