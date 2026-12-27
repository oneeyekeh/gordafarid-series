#!/bin/bash
# check.sh EPISODE : every check a finished cut must pass before anyone sees it. Run from the repo root.
n=$1; python3 tools/voiceonly.py $n
python3 tools/ends.py $n > out/$n-ends.txt & python3 tools/sync.py $n > out/$n-sync.txt & python3 tools/mix.py $n > out/$n-mix.txt &
ffmpeg -hide_banner -i out/$n.mp4 -vf "scale=360:-1,blackdetect=d=0.1,freezedetect=n=0.001:d=0.5" -af ebur128=peak=true -f null - </dev/null 2>&1 | grep -E "black_start|freeze_start|^ +I:|^ +Peak:" | tail -8 > out/$n-picture.txt &
wait
echo "== Pronunciation"; python3 tools/say.py out/vo-$n.wav:$n
echo "== Rhythm (silence under 20%, no gap over .7 s)"; python3 tools/rhythm.py out/vo-$n.wav
echo "== Words cut off (should be empty)"; grep -E "CUT OFF|CLIPPED" out/$n-ends.txt
echo "== Picture against plan"; tail -1 out/$n-sync.txt
echo "== Music and loudness"; head -1 out/$n-mix.txt; cat out/$n-picture.txt
