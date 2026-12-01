#!/usr/bin/env bash
# Agent 04 automatic QA (owner, 25/10/2026: "QA bằng script trước"): every check a script can make, before any agent
# reads a frame. The edit, the cut and the fixes run it before they return; the final QA runs it first and only judges
# what it can't check (the frames, the voice, the on-screen spelling).
# Usage: bash qa-tu-dong.sh <facebook|instagram|tiktok|threads> <slug> [output folder]
# Checks, from the workspace layout (scripts/WORKSPACE.md; workspace = PHONG_HOME or the folder with .phong/):
#   1. the file set in san-pham/<slug>/dung/<platform>/: final/<platform>.mp4, final/<platform>-khong-nhac.mp4
#      (TikTok, Instagram), final/instagram-bia.jpg (Instagram), stems/voice.wav + stems/music.wav, caption.md
#   2. the main render: kiem-tra-video.sh with --stems (specs, length, loudness, true peak, black bars, frame grid,
#      the music stem check)
#   3. the no-music render: H.264 + AAC, 1080x1920, the same length as the main render (±0.2 s)
#   4. caption.md: kiem-tra-noi-dung.py caption (the platform's counts) and khop (script.md's caption word for word,
#      every link in the brief word for word)
# Prints one line per check (OK / FAIL / WARN, GRID = the frame grid to read) and exits 1 on any FAIL. Changes nothing.

#   --variant V<n> (26/10/2026, hook variants): check san-pham/<slug>/dung/<platform>/variants/v<n>/ instead,
#      with its caption compared to the "Caption V<n>" block of script.md

set -u
usage="Usage: bash qa-tu-dong.sh <facebook|instagram|tiktok|threads> <slug> [output folder] [--variant V<n>]"
pos=(); variant=""
while [ $# -gt 0 ]; do
  case "$1" in
    --variant) [ $# -ge 2 ] || { echo "$usage"; exit 2; }; variant="$2"; shift 2 ;;
    *) pos+=("$1"); shift ;;
  esac
done
pl="${pos[0]:-}"; slug="${pos[1]:-}"; out="${pos[2]:-}"
case "$variant" in ""|V[1-9]) ;; *) echo "--variant takes V1-V9"; exit 2 ;; esac
case "$pl" in facebook|instagram|tiktok|threads) ;; *) echo "$usage"; exit 2 ;; esac
[ -n "$slug" ] || { echo "$usage"; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
. "$here/../common/phong-paths.sh"
base="$PHONG_HOME"
e="$base/san-pham/$slug/dung/$pl"
heading=()
if [ -n "$variant" ]; then
  e="$e/variants/$(echo "$variant" | tr 'V' 'v')"
  heading=(--heading "Caption $variant")
fi
script_md="$base/san-pham/$slug/kich-ban/script.md"
brief="$base/san-pham/$slug/brief.md"
counter="$PHONG_SCRIPTS/content/kiem-tra-noi-dung.py"
[ -n "$out" ] || out="${TMPDIR:-/tmp}/qa-tu-dong-$pl-$slug${variant:+-$variant}-$(date +%H%M%S)"
mkdir -p "$out"
win() { cygpath -w "$1" 2>/dev/null || echo "$1"; }
fails=0
ok()   { echo "OK    $*"; }
bad()  { echo "FAIL  $*"; fails=$((fails+1)); }
warn() { echo "WARN  $*"; }
# Runs a checker, indents its lines, and counts its exit status as one FAIL.
sub() { local what="$1"; shift; echo "--- $what"; "$@" 2>&1 | sed 's/^/      /'; if [ "${PIPESTATUS[0]}" -eq 0 ]; then ok "$what"; else bad "$what: see the lines above"; fi; }

echo "QA tự động · $pl · $slug${variant:+ · $variant}"

# 1. The file set
main="$e/final/$pl.mp4"
want=("$main" "$e/stems/voice.wav" "$e/stems/music.wav" "$e/caption.md" "$script_md")
if [ "$pl" = tiktok ] || [ "$pl" = instagram ]; then want+=("$e/final/$pl-khong-nhac.mp4"); fi
if [ "$pl" = instagram ]; then want+=("$e/final/instagram-bia.jpg"); fi
for f in "${want[@]}"; do
  if [ -s "$f" ]; then ok "file ${f#"$base"/}"; else bad "missing or empty: ${f#"$base"/}"; fi
done

# 2. The main render, with the stems
if [ -s "$main" ] && [ -s "$e/stems/voice.wav" ] && [ -s "$e/stems/music.wav" ]; then
  sub "render $pl.mp4 + stem check (kiem-tra-video.sh --stems)" bash "$here/kiem-tra-video.sh" "$main" "$pl" "$out/main" --stems "$e/stems/voice.wav" "$e/stems/music.wav"
elif [ -s "$main" ]; then
  sub "render $pl.mp4 (kiem-tra-video.sh, no stems)" bash "$here/kiem-tra-video.sh" "$main" "$pl" "$out/main"
fi

# 3. The no-music render: the same video, voice and SFX only
nm="$e/final/$pl-khong-nhac.mp4"
if [ -s "$nm" ] && [ -s "$main" ]; then
  probe() { ffprobe -v error -select_streams "$2" -show_entries "stream=$3" -of default=nw=1:nk=1 "$1" | head -1; }
  [ "$(probe "$nm" v:0 codec_name)" = h264 ] && [ "$(probe "$nm" a:0 codec_name)" = aac ] && ok "no-music render: h264 + aac" || bad "no-music render: want h264 video + aac audio"
  [ "$(probe "$nm" v:0 width)x$(probe "$nm" v:0 height)" = 1080x1920 ] && ok "no-music render: 1080x1920" || bad "no-music render: size isn't 1080x1920"
  d1=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$main")
  d2=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$nm")
  awk -v a="$d1" -v b="$d2" 'BEGIN{x=a-b; if (x<0) x=-x; exit !(x<=0.2)}' && ok "no-music render: same length ($d2 s)" || bad "no-music render: $d2 s, the main render is $d1 s"
fi

# 4. caption.md: the platform's counts, then script.md's caption word for word and the links in the brief
if [ -s "$e/caption.md" ]; then
  sub "caption counts (kiem-tra-noi-dung.py caption)" python -X utf8 "$(win "$counter")" caption "$(win "$e/caption.md")" --platform "$pl"
  if [ -s "$script_md" ]; then
    if [ -s "$brief" ]; then
      sub "caption = script.md, links in the brief (kiem-tra-noi-dung.py khop)" python -X utf8 "$(win "$counter")" khop "$(win "$e/caption.md")" "$(win "$script_md")" --platform "$pl" --brief "$(win "$brief")" "${heading[@]}"
    else
      warn "no brief at ${brief#"$base"/}: the links aren't checked"
      sub "caption = script.md (kiem-tra-noi-dung.py khop)" python -X utf8 "$(win "$counter")" khop "$(win "$e/caption.md")" "$(win "$script_md")" --platform "$pl" "${heading[@]}"
    fi
  fi
fi

echo "RESULT $([ $fails -eq 0 ] && echo PASS || echo "FAIL ($fails)")  $pl · $slug  (frames: $(win "$out/main/grid.png"))"
exit $([ $fails -eq 0 ] && echo 0 || echo 1)
