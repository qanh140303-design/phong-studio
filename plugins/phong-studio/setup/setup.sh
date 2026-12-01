#!/usr/bin/env bash
# Phòng studio · setup for macOS / Linux (mirror of setup.ps1 as far as sensible).
#
#   setup.sh --check-only [--workspace DIR]   report what is present / missing; installs nothing.
#                                             With --workspace it still creates the workspace skeleton
#                                             (folders + .phong/config.json) in that folder only.
#   setup.sh [--workspace DIR] [--skip-keys]  install: brew (macOS) or print apt commands (Linux), pip packages,
#                                             HyperFrames 0.8.177 into the npx cache, @hyperframes/core for
#                                             bo-cong-cu, OpenCV face models, then ask for keys (hidden input).
#   setup.sh --keys-only                      only ask for keys (run it in your own terminal).
#   PHONG_SETUP_CHECKONLY=1 forces --check-only (tests).
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd "$HERE/.." && pwd)"
HF_VERSION="0.8.177"
MODEL_DIR="$HOME/.cache/opencv-face"
YUNET_URL="https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx"
SFACE_URL="https://github.com/opencv/opencv_zoo/raw/main/models/face_recognition_sface/face_recognition_sface_2021dec.onnx"

CHECK_ONLY=0; WORKSPACE=""; SKIP_KEYS=0; KEYS_ONLY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --check-only) CHECK_ONLY=1 ;;
    --workspace) WORKSPACE="${2:?--workspace needs a folder}"; shift ;;
    --skip-keys) SKIP_KEYS=1 ;;
    --keys-only) KEYS_ONLY=1 ;;
    -h|--help) sed -n '2,14p' "$0"; exit 0 ;;
    *) echo "Không rõ tham số: $1" >&2; exit 2 ;;
  esac
  shift
done
[ "${PHONG_SETUP_CHECKONLY:-}" = "1" ] && CHECK_ONLY=1

ok()   { echo "  [có]    $*"; }
miss() { echo "  [thiếu]  $*"; }
doit() { echo "  [cài]   $*"; }
step() { echo; echo "== $*"; }

find_python() {
  for c in python3 python; do
    if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null; then
      command -v "$c"; return 0
    fi
  done
  return 1
}

set_keys() {
  step "Khoá (gõ vào sẽ không hiện; Enter để bỏ qua; không bao giờ in ra)"
  for pair in "ElevenLabs:.elevenlabs-key" "Higgsfield:.higgsfield-key"; do
    name="${pair%%:*}"; file="$HOME/${pair#*:}"
    if [ -s "$file" ]; then ok "$name (~/${pair#*:})"; continue; fi
    printf "  Khoá %s: " "$name"; IFS= read -rs v || v=""; echo
    if [ -n "$v" ]; then (umask 077; printf '%s' "$v" > "$file"); doit "đã lưu khoá $name vào ~/${pair#*:}"; else miss "$name: bỏ qua"; fi
    unset v
  done
  for pair in "Gemini:GEMINI_API_KEY" "ScrapeCreators:SCRAPECREATORS_API_KEY"; do
    name="${pair%%:*}"; var="${pair#*:}"
    if [ -n "${!var:-}" ]; then ok "$name ($var)"; continue; fi
    echo "  $name: thêm dòng  export $var=...  vào ~/.zshrc hoặc ~/.bashrc (tự gõ, script không ghi khoá vào file shell)."
  done
}

new_workspace() {
  local dir="$1"
  step "Khung workspace: $dir"
  mkdir -p "$dir"
  for d in kol san-pham results results/creative-tracker kho-nhac _nganh-hang .phong; do
    if [ -d "$dir/$d" ]; then ok "$d/"; else mkdir -p "$dir/$d"; doit "tạo $d/"; fi
  done
  if [ -d "$PLUGIN_ROOT/templates/workspace" ]; then
    (cd "$PLUGIN_ROOT/templates/workspace" && find . -type f) | while read -r f; do
      if [ ! -e "$dir/$f" ]; then mkdir -p "$dir/$(dirname "$f")"; cp "$PLUGIN_ROOT/templates/workspace/$f" "$dir/$f"; doit "chép mẫu ${f#./}"; fi
    done
  fi
  if [ -f "$dir/.phong/config.json" ]; then
    ok ".phong/config.json (giữ nguyên)"
  else
    cat > "$dir/.phong/config.json" <<'JSON'
{
  "keys": {"elevenlabs_file": "~/.elevenlabs-key", "higgsfield_file": "~/.higgsfield-key"},
  "ffmpeg": "",
  "downloads_dir": "~/Downloads",
  "opencv_models": "~/.cache/opencv-face",
  "bo_cong_cu": "",
  "carve": "",
  "font_dong_ho": "",
  "phone_page_url": "",
  "board_url": "",
  "buffer_connected": false,
  "chrome_profile_note": "",
  "max_products": 2
}
JSON
    doit "tạo .phong/config.json"
  fi
  if [ ! -f "$dir/.gitignore" ]; then
    printf '# phong-studio: không đưa lên git (máy, bảng, sản phẩm đầu ra, khoá)\n.phong/\nresults/\n*.key\n*-key\n.env\n' > "$dir/.gitignore"
    doit "tạo .gitignore"
  fi
}

if [ "$KEYS_ONLY" = 1 ]; then
  [ "$CHECK_ONLY" = 1 ] && { echo "--check-only: không hỏi khoá."; exit 0; }
  set_keys; exit 0
fi

if [ "$CHECK_ONLY" = 1 ]; then echo "Phòng studio · setup.sh · CHỈ KIỂM TRA (không cài gì)"; else echo "Phòng studio · setup.sh · CÀI ĐẶT"; fi
echo "Plugin: $PLUGIN_ROOT"

step "Công cụ"
OS="$(uname -s)"
for t in ffmpeg node git yt-dlp; do
  if command -v "$t" >/dev/null 2>&1; then ok "$t: $(command -v "$t")"; continue; fi
  if [ "$CHECK_ONLY" = 1 ]; then
    if [ "$OS" = Darwin ]; then miss "$t  ->  brew install $t"; else miss "$t  ->  sudo apt-get install -y $t (node: dùng NodeSource LTS)"; fi
    continue
  fi
  if [ "$OS" = Darwin ] && command -v brew >/dev/null 2>&1; then doit "$t"; brew install "$t"
  else miss "$t: cài bằng trình quản lý gói của máy (ví dụ: sudo apt-get install -y $t)"; fi
done
PY="$(find_python || true)"
if [ -z "$PY" ]; then
  if [ "$CHECK_ONLY" = 0 ] && [ "$OS" = Darwin ] && command -v brew >/dev/null 2>&1; then doit "python@3.12"; brew install python@3.12; PY="$(find_python || true)"; fi
fi
if [ -z "$PY" ]; then
  miss "Python 3.10+ (khuyên dùng 3.12), nên chưa kiểm tra được gói Python, HyperFrames, mô hình và khoá."
  [ -n "$WORKSPACE" ] && new_workspace "$WORKSPACE"
  exit 0
fi
ok "python: $PY"

if [ "$CHECK_ONLY" = 0 ]; then
  step "Gói Python ($PY -m pip)"
  "$PY" -m pip install --upgrade -r "$HERE/requirements.txt"
  step "HyperFrames $HF_VERSION (npx cache)"
  if command -v npx >/dev/null 2>&1; then
    npx --yes "hyperframes@$HF_VERSION" --version
    core="$PLUGIN_ROOT/templates/bo-cong-cu/hyperframes-core"
    if [ -f "$core/package.json" ]; then doit "@hyperframes/core@$HF_VERSION vào bo-cong-cu"; npm install --prefix "$core" --no-save --no-package-lock "@hyperframes/core@$HF_VERSION"; fi
  else miss "npx (cài Node LTS trước)"; fi
  step "Mô hình mặt OpenCV -> $MODEL_DIR"
  mkdir -p "$MODEL_DIR"
  [ -s "$MODEL_DIR/yunet.onnx" ] && ok yunet.onnx || { doit "tải yunet.onnx"; curl -fL -o "$MODEL_DIR/yunet.onnx" "$YUNET_URL"; }
  [ -s "$MODEL_DIR/sface.onnx" ] && ok sface.onnx || { doit "tải sface.onnx"; curl -fL -o "$MODEL_DIR/sface.onnx" "$SFACE_URL"; }
  [ "$SKIP_KEYS" = 1 ] || set_keys
fi

[ -n "$WORKSPACE" ] && new_workspace "$WORKSPACE"

step "Tổng kết (check_env.py)"
if [ -n "$WORKSPACE" ]; then "$PY" "$HERE/check_env.py" --workspace "$WORKSPACE"; else "$PY" "$HERE/check_env.py"; fi

step "Việc làm tay (một lần mỗi máy)"
echo "  1. Chrome + tiện ích Claude in Chrome, đăng nhập Google Flow trong đúng hồ sơ Chrome đó."
echo "  2. claude.ai > Settings > Connectors: bật Higgsfield."
echo "  3. ElevenLabs: kiểm tra các giọng nhân vật đã có trong tài khoản."
echo "  4. Khoá còn thiếu: chạy  setup.sh --keys-only  trong terminal của bạn."
echo "  5. Tuỳ chọn: nối Buffer MCP rồi đặt \"buffer_connected\": true trong .phong/config.json."
echo "  6. Dữ liệu riêng (nhân vật, kho nhạc): git clone repo riêng phong-studio-data vào workspace."
exit 0
