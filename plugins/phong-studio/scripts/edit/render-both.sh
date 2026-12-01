#!/usr/bin/env bash
# Renders the SAME composition twice, one after the other (toolkit copy of the TikTok edit's script, 20/10/2026;
# phong-studio: lives in <plugin>/scripts/edit/, the toolkit itself in <plugin>/templates/bo-cong-cu/):
#   1. index.html as authored         -> <out>/<platform>.mp4            (voice + SFX + room tone + music bed)
#   2. a temporary copy with the music -> <out>/<platform>-khong-nhac.mp4 (voice + SFX + room tone, no music)
#      group hidden (data-hidden on <hf-audio-group id="music">), with its own master loudness trim if you give one.
# Picture, timing and frame count are identical; only the audio differs. The script checks the frame counts at the end.
#
# Contract: the music bed sits in exactly one <hf-audio-group id="music" ...>; voice, SFX and room tone stay outside it.
# The optional trims rewrite a master effect labelled "Loudness trim" with id "m1" (as in the TikTok edit); leave them out otherwise.
#
# Usage: bash render-both.sh <hf-dir> <platform> <delivery|draft> <out-dir> [trim_with_music_dB] [trim_no_music_dB]
#   Files in final/ always use delivery. Draft is for previews only, and the script refuses draft into a final/ folder.
#   Workers: HF_WORKERS (default 2, because four platforms may render at once on this laptop).
#   A render that may pass the 10-minute Bash limit goes to the background (run_in_background), never down to a lower quality.
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../common/phong-paths.sh"   # ffmpeg from .phong/config.json, PHONG_HOME
set -euo pipefail
usage() {
  echo "Usage: bash render-both.sh <hf-dir> <platform> <delivery|draft> <out-dir> [trim_with_music_dB] [trim_no_music_dB]" >&2
  exit 2
}
[ $# -ge 4 ] || usage
hf="$1"; pl="$2"; q="$3"; out="$4"; tw="${5:-}"; tn="${6:-}"
case "$pl" in facebook|instagram|tiktok|threads) ;; *) echo "Unknown platform: $pl" >&2; usage ;; esac
case "$q" in delivery|draft) ;; *) echo "Quality must be delivery or draft, got: $q" >&2; usage ;; esac
[ -f "$hf/index.html" ] || { echo "No index.html in $hf" >&2; exit 2; }
mkdir -p "$out"
out="$(cd "$out" && (pwd -W 2>/dev/null || pwd))"
if [ "$q" = draft ] && [[ "$out" == */final || "$out" == */final/* ]]; then
  echo "Draft renders never go into final/: use delivery, or render the preview elsewhere." >&2
  exit 2
fi
cd "$hf"
HF="npx --no -- hyperframes@0.8.177"
W="${HF_WORKERS:-2}"
tmp="index-khong-nhac.html"
trap 'rm -f "$tmp"' EXIT

set_trim() { # set_trim <file> <dB>: rewrite the master "Loudness trim" gain on the root
  python -X utf8 -I - "$1" "$2" <<'EOF'
import sys, re
p, g = sys.argv[1], sys.argv[2]
s = open(p, encoding="utf-8").read()
pat = r'(&quot;id&quot;:&quot;m1&quot;,&quot;label&quot;:&quot;Loudness trim&quot;,&quot;params&quot;:\{&quot;gain&quot;:)(-?[0-9.]+)'
s2, n = re.subn(pat, lambda m: m.group(1) + g, s)
assert n == 1, "master trim not found (a master effect id m1 labelled Loudness trim)"
open(p, "w", encoding="utf-8", newline="\n").write(s2)
EOF
}

# The music group must exist once, and must not already be hidden in index.html.
python -X utf8 -I - <<'EOF'
import re
s = open("index.html", encoding="utf-8").read()
groups = re.findall(r'<hf-audio-group\b[^>]*>', s)
music = [g for g in groups if re.search(r'(?<![\w-])id="music"', g)]
assert len(music) == 1, f'expected one <hf-audio-group id="music">, found {len(music)}'
assert "data-hidden" not in music[0], 'the music group is hidden in index.html: the with-music file would have no music'
EOF

# 1) with music
if [ -n "$tw" ]; then set_trim index.html "$tw"; fi
$HF render --quality "$q" --workers "$W" --output "$out/$pl.mp4" 2>&1 | tail -4

# 2) without music: a temporary sibling composition, removed afterwards
cp index.html "$tmp"
python -X utf8 -I - "$tmp" <<'EOF'
import re, sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
s2, n = re.subn(r'<hf-audio-group(?=\s[^>]*(?<![\w-])id="music")', '<hf-audio-group data-hidden', s, count=1)
assert n == 1, 'music group not found'
open(p, "w", encoding="utf-8", newline="\n").write(s2)
EOF
if [ -n "$tn" ]; then set_trim "$tmp" "$tn"; fi
$HF render --quality "$q" --workers "$W" --composition "$tmp" --output "$out/$pl-khong-nhac.mp4" 2>&1 | tail -4

# Same picture length: compare the video frame counts of the two files.
frames() { ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$1"; }
a="$(frames "$out/$pl.mp4")"; b="$(frames "$out/$pl-khong-nhac.mp4")"
echo "frames: $pl.mp4 $a · $pl-khong-nhac.mp4 $b"
[ "$a" = "$b" ] || { echo "The two files have different frame counts." >&2; exit 1; }
ls -la "$out"
