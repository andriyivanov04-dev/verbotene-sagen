# bash folge.sh 01 : Ton mischen, rendern, zusammenfügen -> fertig.mp4
set -e
python3 ae$1.py; (python3 e$1.py r 0 2 & python3 e$1.py r 1 2 & wait)
printf "file p0.mp4\nfile p1.mp4\n" > l.txt; ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 160k -shortest -movflags +faststart fertig.mp4
