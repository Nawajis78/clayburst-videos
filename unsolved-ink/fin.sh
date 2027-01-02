cd /home/claude/work/ink
node -e "const T=require('./timeline.js');require('fs').writeFileSync('l.txt',T.SH.map(q=>\"file 'seg/\"+q.n+\".mp4'\").join('\n'))"
ffmpeg -y -v error -f concat -safe 0 -i l.txt -c copy /tmp/o/vid.mp4 && ffmpeg -y -v error -i /tmp/o/vid.mp4 -i ../mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.3:LRA=11,aresample=48000 -c:a aac -b:a 256k -shortest -movflags +faststart ../unsolved-ink-001-cooper.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames -show_entries format=size,duration -of csv=p=0 ../unsolved-ink-001-cooper.mp4
