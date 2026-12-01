#!/usr/bin/env bash
# Agent 04 QA helper (2026-10-20): checks one render against the team's platform specs.
# Usage: bash kiem-tra-video.sh <video.mp4> <facebook|instagram|tiktok|threads> [output folder] [--stems <voice-stem> <music-stem>]
# Prints one line per check (OK / FAIL / WARN) and writes a 3×3 frame grid with the safe zones drawn,
# into a temporary folder outside the project unless you pass one. Read the grid image after running.
# --stems (25/10/2026) also runs the music stem check kiem-tra-nhac.sh (next to this script) on the voice-only and
# music-only stems of the same composition; its FAIL fails this QA too.
# Needs ffmpeg and ffprobe. Changes nothing in the video.

. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../common/phong-paths.sh"   # ffmpeg from .phong/config.json, PHONG_HOME
set -u
usage="Usage: bash kiem-tra-video.sh <video.mp4> <facebook|instagram|tiktok|threads> [output folder] [--stems <voice-stem> <music-stem>]"
pos=(); sv=""; sm=""
while [ $# -gt 0 ]; do
  case "$1" in
    --stems)
      if [ $# -lt 3 ]; then echo "$usage"; exit 2; fi
      sv="$2"; sm="$3"; shift 3 ;;
    *) pos+=("$1"); shift ;;
  esac
done
f="${pos[0]:-}"; pl="${pos[1]:-}"; out="${pos[2]:-}"
if [ -z "$f" ] || [ -z "$pl" ] || [ ! -f "$f" ]; then
  echo "$usage"; exit 2
fi
if [ -n "$sv" ] && { [ ! -f "$sv" ] || [ ! -f "$sm" ]; }; then
  echo "Stem file not found: $sv / $sm"; echo "$usage"; exit 2
fi
case "$pl" in
  facebook)  min=20; max=40 ;;
  instagram) min=15; max=30 ;;
  tiktok)    min=20; max=35 ;;
  threads)   min=15; max=30 ;;
  *) echo "Unknown platform: $pl"; exit 2 ;;
esac
base=$(basename "$f" .mp4)
[ -n "$out" ] || out="${TMPDIR:-/tmp}/qa-$pl-$base-$(date +%H%M%S)"
mkdir -p "$out"
fails=0
ok()   { echo "OK    $*"; }
bad()  { echo "FAIL  $*"; fails=$((fails+1)); }
warn() { echo "WARN  $*"; }

# 1. Container, video and audio streams
v=$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt -of default=nw=1 "$f")
a=$(ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,sample_rate -of default=nw=1 "$f")
dur=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$f")
get() { echo "$1" | sed -n "s/^$2=//p" | head -1; }
w=$(get "$v" width); h=$(get "$v" height); vc=$(get "$v" codec_name); fr=$(get "$v" r_frame_rate); pf=$(get "$v" pix_fmt)
ac=$(get "$a" codec_name); sr=$(get "$a" sample_rate)
[ "$w" = 1080 ] && [ "$h" = 1920 ] && ok "size 1080x1920" || bad "size ${w}x${h} (want 1080x1920)"
[ "$vc" = h264 ] && ok "video codec h264" || bad "video codec $vc (want h264)"
[ "$pf" = yuv420p ] && ok "pixel format yuv420p" || warn "pixel format $pf (yuv420p is safest)"
fps=$(awk -F/ -v r="$fr" 'BEGIN{split(r,p,"/"); if (p[2]>0) printf "%.2f", p[1]/p[2]; else print r}')
awk -v x="$fps" 'BEGIN{exit !(x>=29.9 && x<=30.1)}' && ok "fps $fps" || bad "fps $fps (want 30)"
[ "$ac" = aac ] && ok "audio codec aac" || bad "audio codec ${ac:-none} (want aac)"
[ "$sr" = 48000 ] && ok "audio 48 kHz" || bad "audio sample rate ${sr:-none} (want 48000)"
awk -v d="$dur" -v lo="$min" -v hi="$max" 'BEGIN{exit !(d>=lo && d<=hi)}' && ok "length ${dur%.*} s (range $min-$max s)" || bad "length $dur s (range $min-$max s for $pl)"

# 2. Loudness: about -14 LUFS integrated (±1), true peak ≤ -1 dBTP
ld=$(ffmpeg -hide_banner -nostats -i "$f" -af ebur128=peak=true -f null - 2>&1 | tail -n 14)
il=$(echo "$ld" | sed -n 's/^ *I: *\(-\{0,1\}[0-9.]*\) LUFS.*/\1/p' | tail -1)
tp=$(echo "$ld" | sed -n 's/^ *Peak: *\(-\{0,1\}[0-9.]*\) dBFS.*/\1/p' | tail -1)
if [ -n "$il" ]; then
  awk -v x="$il" 'BEGIN{exit !(x>=-15.0 && x<=-13.0)}' && ok "loudness $il LUFS" || bad "loudness $il LUFS (want -14 ±1)"
else warn "loudness not measured"; fi
if [ -n "$tp" ]; then
  awk -v x="$tp" 'BEGIN{exit !(x<=-1.0)}' && ok "true peak $tp dBTP" || bad "true peak $tp dBTP (want ≤ -1)"
else warn "true peak not measured"; fi

# 3. Black bars or borders (Instagram makes framed or letterboxed Reels "less visible")
crop=$(ffmpeg -hide_banner -nostats -ss 1 -i "$f" -vf cropdetect=24:2:0 -frames:v 90 -f null - 2>&1 | sed -n 's/.*crop=\([0-9:]*\).*/\1/p' | tail -1)
cw=${crop%%:*}; rest=${crop#*:}; ch=${rest%%:*}
if [ -n "$crop" ] && [ "${cw:-0}" -ge 1064 ] && [ "${ch:-0}" -ge 1904 ]; then ok "no black bars (crop $crop)"
elif [ -n "$crop" ]; then warn "possible black bars or a dark frame edge: cropdetect $crop (check the grid)"
else warn "black-bar check not run"; fi

# 4. Frame grid with the safe zones drawn (red = keep text inside, yellow = TikTok CTA band)
zones="drawbox=x=70:y=290:w=860:h=1130:color=red@0.9:t=4,drawbox=x=0:y=1420:w=1080:h=500:color=red@0.15:t=fill,drawbox=x=0:y=0:w=1080:h=250:color=red@0.15:t=fill"
if [ "$pl" = tiktok ]; then
  zones="$zones,drawbox=x=0:y=1260:w=1080:h=4:color=yellow@0.9:t=fill,drawbox=x=780:y=840:w=4:h=1080:color=yellow@0.9:t=fill"
fi
n=0
for frac in 0.02 0.12 0.24 0.36 0.48 0.60 0.72 0.84 0.96; do
  n=$((n+1)); t=$(awk -v d="$dur" -v p="$frac" 'BEGIN{printf "%.2f", d*p}')
  ffmpeg -hide_banner -loglevel error -y -ss "$t" -i "$f" -frames:v 1 -vf "$zones,scale=360:640" "$out/f$n.png"
done
ffmpeg -hide_banner -loglevel error -y -i "$out/f%d.png" -vf "tile=3x3" -frames:v 1 "$out/grid.png" 2>/dev/null \
  && echo "GRID  $out/grid.png  (Read it: captions inside the red box, nothing important in the shaded bands${pl:+, }$( [ "$pl" = tiktok ] && echo "hook/CTA above the yellow line and left of x 780 below y 840" ))" \
  || warn "frame grid not made"

# 5. Music stem check (only with --stems): the bed 8-14 dB under the voice, lifted in the pauses
if [ -n "$sv" ]; then
  echo "--- stem check: kiem-tra-nhac.sh"
  bash "$(dirname "$0")/kiem-tra-nhac.sh" "$sv" "$sm" | sed 's/^/      /'
  if [ "${PIPESTATUS[0]}" -eq 0 ]; then ok "music stem check (kiem-tra-nhac.sh)"
  else bad "music stem check (kiem-tra-nhac.sh): see the lines above"; fi
fi

echo "RESULT $([ $fails -eq 0 ] && echo PASS || echo "FAIL ($fails)")  $f  [$pl]"
exit $([ $fails -eq 0 ] && echo 0 || echo 1)
