#!/bin/bash
# One KOL run end to end (owner 01/12): raw x1.2 -> food pass (<=2 cutaways + action sounds) -> clock -> kol.py nhanh -> phone copy + speech check
# usage: bash lam.sh <run dir> <vlog|bamgio|none> <BROLL list>
set -e
. "$(dirname "${BASH_SOURCE[0]}")/../../common/phong-paths.sh"   # PHONG_HOME (workspace), PHONG_SCRIPTS
cd "$PHONG_HOME"
S="$PHONG_SCRIPTS/kol/hau-ky"
K="$PHONG_SCRIPTS/kol"
R=$1; MODE=$2; B=$3
python -X utf8 "$K/qa/mat_nhan_vat.py" $R 2>&1 | grep -v WARN
HE_SO=1.2 python -X utf8 "$S/tho.py" $R | tail -6
BROLL=$B python -X utf8 "$S/dung_food.py" $R 1.2
[ "$MODE" != "none" ] && python -X utf8 "$S/dong_ho.py" $R $MODE 1.2
python -X utf8 "$K/kol.py" nhanh $R tiktok > $R/nhanh-log.txt 2>&1 || { tail -30 $R/nhanh-log.txt; exit 1; }
grep -E "^FAIL|RESULT|giao:|Chữ thừa" $R/nhanh-log.txt
D=$(grep -oE "giao: .*" $R/nhanh-log.txt | tail -1 | sed 's/^giao: //')
F=$(ls "$D"/tiktok\ 0*.mp4 | head -1); B2=$(basename "$F" .mp4)
ffmpeg -v error -y -i "$F" -c:v libx264 -b:v 9M -maxrate 10M -bufsize 18M -preset fast -c:a aac -b:a 192k -movflags +faststart "$D/xem VS Code/$B2 (gui dt).mp4"
ffmpeg -v error -y -i "$D/tiktok-khong-nhac ${B2#tiktok }.mp4" -vn -ac 1 -ar 16000 $R/qa/final.wav
python -X utf8 -c "
import sys,os;sys.path.insert(0,os.environ['PHONG_SCRIPTS']+'/kol');import kol
d=kol.stt('$R/qa/final.wav','$R/qa/final-stt.json');print('NGHE:',d.get('text'))"
ffmpeg -v error -y -i "$F" -vf "fps=1.2,scale=150:-1,tile=12x2" -frames:v 1 $R/qa/final-sheet.jpg
echo "PHONE $D/xem VS Code/$B2 (gui dt).mp4"
