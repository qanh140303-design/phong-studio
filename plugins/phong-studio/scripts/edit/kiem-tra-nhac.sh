#!/usr/bin/env bash
# Agent 04 stem check (25/10/2026): is the music bed audible, and does it sit under the voice?
# Usage: bash kiem-tra-nhac.sh <voice-stem.wav> <music-stem.wav> [hook_s=3] [end_s=2]
#
# The stems come from the same composition and the same timeline (hf-ugc §5):
#   voice stem = the voice-only render (or the -khong-nhac mix: voice + SFX + room tone)
#   music stem = the music-only render (the music group alone, with its carve and gain lanes)
# Any audio or video file that ffmpeg reads works. Both stems must start at 0 s.
#
# Method: ffmpeg ebur128 momentary loudness M (0.4 s window, read every 0.1 s) on both stems.
#   speech level = 90th percentile of the voice's M (windows above -70 LUFS)
#   speech window = voice M within 10 dB of the speech level
#   pause window  = voice M at least 20 dB under the speech level (the voice is quiet)
#   body = the windows between hook_s and (length - end_s). The hook and the end are lifted on purpose
#          (hf-ugc §5: 3-6 dB under the voice there), so they are reported but not gated.
# Gates (any FAIL: exit 1):
#   1. median of (voice M - music M) over the body's speech windows is 8-14 dB
#   2. lift in the pauses: median music M over the body's pause windows is at least 2 dB above
#      the median music M under the body's speech
#   3. voice coverage (26/10/2026: test 3's master passed with a voice that went silent after 5.9 s): from 0 s
#      to (length - end_s) the voice is never quiet (M more than 25 dB under the speech level) for more than
#      3.0 s in a row, and it speaks in at least half of that span
# Prints one line per check (OK / FAIL / WARN / INFO), then RESULT. Needs ffmpeg. Changes nothing.

. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../common/phong-paths.sh"   # ffmpeg from .phong/config.json, PHONG_HOME
set -u
v="${1:-}"; m="${2:-}"; hook="${3:-3}"; endt="${4:-2}"
if [ -z "$v" ] || [ -z "$m" ] || [ ! -f "$v" ] || [ ! -f "$m" ]; then
  echo "Usage: bash kiem-tra-nhac.sh <voice-stem.wav> <music-stem.wav> [hook_s=3] [end_s=2]"; exit 2
fi
tmp=$(mktemp -d "${TMPDIR:-/tmp}/kiem-tra-nhac.XXXXXX") || exit 2
trap 'rm -rf "$tmp"' EXIT
fails=0
ok()   { echo "OK    $*"; }
bad()  { echo "FAIL  $*"; fails=$((fails+1)); }
warn() { echo "WARN  $*"; }
info() { echo "INFO  $*"; }

# Momentary loudness series: one "t M" line per 0.1 s (t = end of the 0.4 s window, rounded to 0.1 s).
# Digital silence prints "nan" or "-inf": it counts as -120.7, the meter's floor.
mser() {
  ffmpeg -hide_banner -nostats -i "$1" -vn -af ebur128 -f null - 2>&1 \
    | sed -n 's/.* t: *\([0-9.]*\) .* M: *\([-+a-z0-9.]*\) S:.*/\1 \2/p' \
    | awk '{x=$2; if (x !~ /^-?[0-9.]+$/) x=-120.7; printf "%.1f %s\n", $1, x}'
}
mser "$v" > "$tmp/v.txt"
mser "$m" > "$tmp/m.txt"
nv=$(wc -l < "$tmp/v.txt"); nm=$(wc -l < "$tmp/m.txt")
if [ "$nv" -lt 10 ] || [ "$nm" -lt 10 ]; then
  echo "FAIL  could not read loudness (voice $nv windows, music $nm windows)"; echo "RESULT FAIL (1)  $v  $m"; exit 1
fi
awk -v a="$nv" -v b="$nm" 'BEGIN{d=a-b; if (d<0) d=-d; exit !(d>5)}' \
  && warn "stem lengths differ by more than 0.5 s (voice $nv, music $nm windows): same composition, same timeline?"
# Join the two series on t: "t voiceM t musicM", only where both stems have a window
awk 'NR==FNR{m[$1]=$2; next} ($1 in m){print $1, $2, $1, m[$1]}' "$tmp/m.txt" "$tmp/v.txt" > "$tmp/vm.txt"

median() { sort -n "$1" | awk '{a[NR]=$1} END{if (NR==0) exit; if (NR%2) printf "%.1f\n", a[(NR+1)/2]; else printf "%.1f\n", (a[NR/2]+a[NR/2+1])/2}'; }

# Speech level of the voice stem
awk '$2>-70{print $2}' "$tmp/v.txt" | sort -n > "$tmp/vloud.txt"
nl=$(wc -l < "$tmp/vloud.txt")
if [ "$nl" -lt 5 ]; then
  echo "FAIL  the voice stem is silent"; echo "RESULT FAIL (1)  $v  $m"; exit 1
fi
ref=$(awk -v n="$nl" '{a[NR]=$1} END{i=int(0.9*n+0.5); if (i<1) i=1; if (i>n) i=n; printf "%.1f", a[i]}' "$tmp/vloud.txt")
dur=$(awk 'NF==4{t=$1} END{printf "%.1f", t}' "$tmp/vm.txt")

# Classify the windows
awk -v ref="$ref" -v hook="$hook" -v endt="$endt" -v dur="$dur" -v d="$tmp" '
  NF==4 {
    t=$1; mv=$2; mm=$4
    sp = (mv >= ref-10); pa = (mv <= ref-20)
    body = (t-0.4 >= hook-0.001 && t <= dur-endt+0.001)
    if (body && sp) { print mv-mm > (d "/gap.txt"); print mm > (d "/sm.txt") }
    if (body && pa) { print t, mm > (d "/pause.txt") }
    if (t <= hook+0.001 && sp) print mv-mm > (d "/hookgap.txt")
    if (t-0.4 >= dur-endt-0.001) { print mm > (d "/endm.txt"); if (sp) print mv-mm > (d "/endgap.txt") }
  }' "$tmp/vm.txt"
touch "$tmp/gap.txt" "$tmp/sm.txt" "$tmp/pause.txt" "$tmp/hookgap.txt" "$tmp/endm.txt" "$tmp/endgap.txt"
ns=$(wc -l < "$tmp/gap.txt"); np=$(wc -l < "$tmp/pause.txt")
info "length $dur s · voice speech level $ref LUFS (M, p90) · body ${hook}-$(awk -v d="$dur" -v e="$endt" 'BEGIN{printf "%.1f", d-e}') s: $ns speech windows, $np pause windows"

# 1. Music under speech, in the body
if [ "$ns" -lt 5 ]; then
  bad "too few speech windows in the body ($ns): is the first file the voice stem?"
  sm=""
else
  g=$(median "$tmp/gap.txt"); sm=$(median "$tmp/sm.txt")
  if awk -v x="$g" 'BEGIN{exit !(x>=8 && x<=14)}'; then
    ok "music under speech: median $g dB under the voice (want 8-14) · music M $sm LUFS"
  elif awk -v x="$g" 'BEGIN{exit !(x>14)}'; then
    bad "music under speech: median $g dB under the voice (want 8-14): too quiet, raise the bed or lower the carve"
  else
    bad "music under speech: median $g dB under the voice (want 8-14): too loud, lower the bed"
  fi
fi

# Hook and end, reported only (hf-ugc §5 lifts them to 3-6 dB under the voice)
hg=$(median "$tmp/hookgap.txt"); eg=$(median "$tmp/endgap.txt"); em=$(median "$tmp/endm.txt")
[ -n "$hg" ] && info "hook 0-${hook} s: music $hg dB under the voice (hf-ugc §5 target 3-6)" || info "hook 0-${hook} s: no speech"
if [ -n "$eg" ]; then info "end (last ${endt} s): music $eg dB under the voice"
elif [ -n "$em" ]; then info "end (last ${endt} s): no speech, music M $em LUFS"; fi

# 2. Lift in the pauses, in the body
if [ "$np" -eq 0 ]; then
  bad "no pause found in the body (voice quiet for about 0.5 s or more): the lift cannot be checked"
elif [ -z "$sm" ]; then
  bad "pause lift not measured (no speech reference)"
else
  # One line per pause (contiguous pause windows): its lift = median music M in the pause - median music M under speech.
  # A pause of one window (voice quiet for about 0.4-0.5 s) is listed but not gated: the 0.15-0.3 s lift ramp
  # barely shows in it. The gate is the median lift over the pauses of 2+ windows (about 0.5 s or more).
  awk -v sm="$sm" -v d="$tmp" '
    function flush(   i,j,x,med) {
      if (n==0) return
      for (i=2;i<=n;i++) { x=a[i]; j=i-1; while (j>0 && a[j]>x) { a[j+1]=a[j]; j-- } a[j+1]=x }
      med = (n%2) ? a[(n+1)/2] : (a[n/2]+a[n/2+1])/2
      printf "      pause %.1f-%.1f s: music %+.1f dB%s\n", s-0.4, e, med-sm, (n>=2 ? "" : "  (short, not gated)")
      if (n>=2) printf "%.1f\n", med-sm > (d "/lifts.txt")
      n=0
    }
    { if (n>0 && $1-e > 0.15) flush(); if (n==0) s=$1; n++; a[n]=$2; e=$1 }
    END { flush() }' "$tmp/pause.txt" > "$tmp/pauses.txt"
  touch "$tmp/lifts.txt"
  nlong=$(wc -l < "$tmp/lifts.txt"); npz=$(wc -l < "$tmp/pauses.txt")
  if [ "$nlong" -eq 0 ]; then
    warn "every pause in the body is short (one window): gating on all $npz of them"
    awk '{for (i=1;i<=NF;i++) if ($i=="music") {x=$(i+1); sub(/\+/,"",x); print x}}' "$tmp/pauses.txt" > "$tmp/lifts.txt"
    nlong=$npz
  fi
  lift=$(median "$tmp/lifts.txt")
  if awk -v x="$lift" 'BEGIN{exit !(x>=2)}'; then
    ok "lift in pauses: median +$lift dB over $nlong pause(s) (music under speech $sm LUFS; want >= 2)"
  else
    bad "lift in pauses: median $lift dB over $nlong pause(s) (music under speech $sm LUFS; want >= 2): add the pause lifts on the music gain lane"
  fi
  cat "$tmp/pauses.txt"
fi

# 3. Voice coverage: no long silence in the voice stem before the end, and speech in at least half of it
cov=$(awk -v ref="$ref" -v dur="$dur" -v endt="$endt" '
  $1 <= dur-endt+0.001 {
    n++; q = ($2 < ref-25)
    if (q) { run += 0.1; if (run > maxrun) { maxrun = run; at = $1 } } else run = 0
    if ($2 >= ref-20) voiced++
  }
  END { if (n==0) { print "0 0 0"; exit } printf "%.1f %.1f %.0f\n", maxrun, at, 100*voiced/n }' "$tmp/v.txt")
read -r maxq atq pct <<< "$cov"
if awk -v x="$maxq" -v p="$pct" 'BEGIN{exit !(x<=3.0 && p>=50)}'; then
  ok "voice coverage: longest quiet stretch $maxq s (want <= 3.0), voice in $pct% of 0-$(awk -v d="$dur" -v e="$endt" 'BEGIN{printf "%.1f", d-e}') s (want >= 50%)"
else
  bad "voice coverage: longest quiet stretch $maxq s ending about $atq s (want <= 3.0), voice in $pct% of the span (want >= 50%): a voice file is silent or missing"
fi

echo "RESULT $([ $fails -eq 0 ] && echo PASS || echo "FAIL ($fails)")  voice: $v  music: $m"
exit $([ $fails -eq 0 ] && echo 0 || echo 1)
