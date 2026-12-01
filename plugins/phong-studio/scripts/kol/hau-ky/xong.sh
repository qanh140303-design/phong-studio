#!/bin/bash
# After tho.py: food pass + clock + kol.py nhanh + true-peak guard + copies + speech check + continuity check (owner 01/12)
# usage: bash xong.sh <run dir> <vlog|bamgio|none> <BROLL list>
set -e
. "$(dirname "${BASH_SOURCE[0]}")/../../common/phong-paths.sh"   # PHONG_HOME (workspace), PHONG_SCRIPTS
cd "$PHONG_HOME"
S="$PHONG_SCRIPTS/kol/hau-ky"
K="$PHONG_SCRIPTS/kol"
R=$1; MODE=$2; B=$3
BROLL=$B python -X utf8 "$S/dung_food.py" $R 1.2
[ "$MODE" != "none" ] && python -X utf8 "$S/dong_ho.py" $R $MODE 1.2
python -X utf8 "$K/kol.py" nhanh $R tiktok > $R/nhanh-log.txt 2>&1 || { tail -30 $R/nhanh-log.txt; exit 1; }
grep -E "^FAIL|RESULT|giao( \(thu\))?:|Chữ thừa" $R/nhanh-log.txt
D=$(grep -oE "giao( \(thu\))?: .*" $R/nhanh-log.txt | tail -1 | sed -E 's/^giao( \(thu\))?: //')  # KOL_THU=1 prints "giao (thu): <dir>"
F=$(ls "$D"/tiktok\ 0*.mp4 | head -1); B2=$(basename "$F" .mp4); ST=${B2#tiktok }
for X in "$F" "$D/tiktok-khong-nhac $ST.mp4"; do
  if bash "$PHONG_SCRIPTS/edit/kiem-tra-video.sh" "$X" tiktok 2>&1 | grep -q "FAIL  true peak"; then
    ffmpeg -v error -y -i "$X" -c:v copy -af "loudnorm=I=-14.3:TP=-2.5:LRA=11,aresample=192000,alimiter=limit=0.74:attack=1:release=50:level=false,aresample=48000" -c:a aac -b:a 256k -movflags +faststart "$D/tmp.mp4" && mv "$D/tmp.mp4" "$X"
    echo "peak fixed: $(basename "$X")"
  fi
  bash "$PHONG_SCRIPTS/edit/kiem-tra-video.sh" "$X" tiktok 2>&1 | grep -E "RESULT"
  ffmpeg -v error -y -i "$X" -c:v copy -c:a libmp3lame -q:a 2 "$D/xem VS Code/$(basename "$X" .mp4) (xem VS Code).mp4"
done
ffmpeg -v error -y -i "$F" -c:v libx264 -b:v 9M -maxrate 10M -bufsize 18M -preset fast -c:a aac -b:a 192k -movflags +faststart "$D/xem VS Code/$B2 (gui dt).mp4"
ffmpeg -v error -y -i "$D/tiktok-khong-nhac $ST.mp4" -vn -ac 1 -ar 16000 $R/qa/final.wav
python -X utf8 -c "
import sys,os;sys.path.insert(0,os.environ['PHONG_SCRIPTS']+'/kol');import kol
d=kol.stt('$R/qa/final.wav','$R/qa/final-stt.json');print('NGHE:',d.get('text'))"
# second judge only on request (owner 01/12: judge ONCE per video, then one fix list): GK=1 bash xong.sh ...
[ "$GK" = "1" ] && python -X utf8 "$K/qa/giam_khao.py" "$F" $R $R/qa/giam-khao ${POV:+--pov} --model gemini-3-flash-preview > $R/qa/giam-khao.log 2>&1 &
python -X utf8 "$K/qa/kiem_lien_mach.py" "$F" $R/qa/lien-mach ${POV:+--no-face} 2>&1 | grep -v WARN
wait
[ "$GK" = "1" ] && grep -v WARN $R/qa/giam-khao.log | tail -20
python -X utf8 "$K/qa/tong_hop_sua.py" $R > /dev/null 2>&1 && echo "SUA: $R/qa/sua.md"
echo "PHONE $D/xem VS Code/$B2 (gui dt).mp4"
