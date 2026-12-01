<#
.SYNOPSIS
  Cài môi trường phòng studio trên Windows (phong-studio plugin).

.DESCRIPTION
  -CheckOnly   chỉ báo cái gì đã có / còn thiếu; không cài gì. Nếu có -Workspace thì vẫn tạo khung workspace
               (thư mục + .phong/config.json) trong đúng thư mục đó, không đụng chỗ khác.
  (mặc định)   cài: winget (ffmpeg, Node LTS, Python 3.12, Git, yt-dlp), gói Python, HyperFrames 0.8.177 vào
               npx cache, @hyperframes/core cho bo-cong-cu, mô hình mặt OpenCV, rồi hỏi khoá (không hiện ra màn hình).
  -SkipKeys    bỏ bước hỏi khoá (dùng khi Claude chạy script, vì Claude không gõ được vào ô nhập).
  -KeysOnly    chỉ hỏi khoá. Chạy trong cửa sổ PowerShell của bạn.
  Biến môi trường PHONG_SETUP_CHECKONLY=1 ép chế độ -CheckOnly (dùng cho test).

  Ghi chú Windows:
  - App Control chặn các .exe do pip cài: luôn gọi "python -m pip", "python -m yt_dlp".
  - Git Bash: đặt MSYS_NO_PATHCONV=1 trước lệnh có tham số kiểu /path để Git Bash không đổi đường dẫn.
  - curl tới ElevenLabs: thêm --ssl-no-revoke (Windows không kiểm được chứng chỉ thu hồi).

.EXAMPLE
  powershell -ExecutionPolicy Bypass -File setup.ps1 -CheckOnly -Workspace "D:\phong"
#>
[CmdletBinding()]
param(
    [switch]$CheckOnly,
    [string]$Workspace = "",
    [switch]$SkipKeys,
    [switch]$KeysOnly
)

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false) } catch {}
$env:PYTHONIOENCODING = 'utf-8'
if ($env:PHONG_SETUP_CHECKONLY -eq '1') { $CheckOnly = $true }

$PluginRoot = Split-Path -Parent $PSScriptRoot
$HfVersion = '0.8.177'
$Utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$ModelDir = Join-Path $HOME '.cache\opencv-face'
$Models = [ordered]@{
    'yunet.onnx' = 'https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx'
    'sface.onnx' = 'https://github.com/opencv/opencv_zoo/raw/main/models/face_recognition_sface/face_recognition_sface_2021dec.onnx'
}
$WingetTools = @(
    @{ Cmd = 'ffmpeg'; Id = 'Gyan.FFmpeg';        Name = 'ffmpeg (full)' },
    @{ Cmd = 'node';   Id = 'OpenJS.NodeJS.LTS';  Name = 'Node.js LTS' },
    @{ Cmd = 'python'; Id = 'Python.Python.3.12'; Name = 'Python 3.12' },
    @{ Cmd = 'git';    Id = 'Git.Git';            Name = 'Git' },
    @{ Cmd = 'yt-dlp'; Id = 'yt-dlp.yt-dlp';      Name = 'yt-dlp' }
)
$KeyFiles = [ordered]@{ 'ElevenLabs' = '.elevenlabs-key'; 'Higgsfield' = '.higgsfield-key' }
$KeyEnvs = [ordered]@{ 'Gemini' = 'GEMINI_API_KEY'; 'ScrapeCreators' = 'SCRAPECREATORS_API_KEY' }
$WorkspaceDirs = @('kol', 'san-pham', 'results', 'results\creative-tracker', 'kho-nhac', '_nganh-hang', '.phong')

function Write-Step($text) { Write-Host ""; Write-Host "== $text" }
function Write-Ok($text) { Write-Host "  [có]    $text" }
function Write-Miss($text) { Write-Host "  [thiếu]  $text" }
function Write-Do($text) { Write-Host "  [cài]   $text" }

function Find-Python {
    foreach ($c in @('python', 'py', 'python3')) {
        $cmd = Get-Command $c -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($cmd -and $cmd.Source -notmatch 'WindowsApps') { return $cmd.Source }
    }
    return $null
}

function Update-SessionPath {
    $m = [Environment]::GetEnvironmentVariable('Path', 'Machine')
    $u = [Environment]::GetEnvironmentVariable('Path', 'User')
    $env:Path = "$m;$u"
}

function Test-Tool($cmd) {
    $c = Get-Command $cmd -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $c) { return $null }
    if ($c.Source -match 'WindowsApps' -and $cmd -match 'python') { return $null }  # Microsoft Store stub
    return $c.Source
}

function Read-Secret($prompt) {
    $sec = Read-Host -Prompt $prompt -AsSecureString
    $b = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec)
    try { return [Runtime.InteropServices.Marshal]::PtrToStringBSTR($b) }
    finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($b) }
}

function Set-Keys {
    Write-Step 'Khoá (gõ vào sẽ không hiện; Enter để bỏ qua; không bao giờ in ra)'
    foreach ($name in $KeyFiles.Keys) {
        $f = Join-Path $HOME $KeyFiles[$name]
        if ((Test-Path $f) -and ((Get-Item $f).Length -gt 0)) { Write-Ok "$name (~/$($KeyFiles[$name]))"; continue }
        $v = Read-Secret "Khoá $name"
        if ($v -and $v.Trim()) {
            [IO.File]::WriteAllText($f, $v.Trim(), $Utf8NoBom)
            Write-Do "đã lưu khoá $name vào ~/$($KeyFiles[$name])"
        } else { Write-Miss "${name}: bỏ qua" }
        $v = $null
    }
    foreach ($name in $KeyEnvs.Keys) {
        $envName = $KeyEnvs[$name]
        if ([Environment]::GetEnvironmentVariable($envName, 'User') -or [Environment]::GetEnvironmentVariable($envName, 'Process')) {
            Write-Ok "$name ($envName)"; continue
        }
        $v = Read-Secret "Khoá $name (biến $envName)"
        if ($v -and $v.Trim()) {
            [Environment]::SetEnvironmentVariable($envName, $v.Trim(), 'User')
            Write-Do "đã đặt biến người dùng $envName (mở lại Claude Code để nhận)"
        } else { Write-Miss "${name}: bỏ qua" }
        $v = $null
    }
}

function New-Workspace($dir) {
    Write-Step "Khung workspace: $dir"
    if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir | Out-Null }
    $dir = (Resolve-Path $dir).Path
    foreach ($d in $WorkspaceDirs) {
        $p = Join-Path $dir $d
        if (Test-Path $p) { Write-Ok "$d\" } else { New-Item -ItemType Directory -Path $p | Out-Null; Write-Do "tạo $d\" }
    }
    $tpl = Join-Path $PluginRoot 'templates\workspace'
    if (Test-Path $tpl) {
        Get-ChildItem -Path $tpl -Recurse -File | ForEach-Object {
            $rel = $_.FullName.Substring($tpl.Length).TrimStart('\')
            $dst = Join-Path $dir $rel
            if (-not (Test-Path $dst)) {
                New-Item -ItemType Directory -Force -Path (Split-Path -Parent $dst) | Out-Null
                Copy-Item -LiteralPath $_.FullName -Destination $dst
                Write-Do "chép mẫu $rel"
            }
        }
    }
    $cfgPath = Join-Path $dir '.phong\config.json'
    if (Test-Path $cfgPath) {
        Write-Ok '.phong\config.json (giữ nguyên)'
    } else {
        $cfg = [ordered]@{
            keys                = [ordered]@{ elevenlabs_file = '~/.elevenlabs-key'; higgsfield_file = '~/.higgsfield-key' }
            ffmpeg              = ''
            downloads_dir       = '~/Downloads'
            opencv_models       = '~/.cache/opencv-face'
            bo_cong_cu          = ''
            carve               = ''
            font_dong_ho        = ''
            phone_page_url      = ''
            board_url           = ''
            buffer_connected    = $false
            chrome_profile_note = ''
            max_products        = 2
        }
        if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
            $wg = Get-ChildItem -Path (Join-Path $env:LOCALAPPDATA 'Microsoft\WinGet\Packages') -Filter ffmpeg.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
            if ($wg) { $cfg.ffmpeg = $wg.FullName }
        }
        [IO.File]::WriteAllText($cfgPath, ($cfg | ConvertTo-Json -Depth 4), $Utf8NoBom)
        Write-Do 'tạo .phong\config.json'
    }
    $gi = Join-Path $dir '.gitignore'
    if (-not (Test-Path $gi)) {
        $lines = "# phong-studio: không đưa lên git (máy, bảng, sản phẩm đầu ra, khoá)`n.phong/`nresults/`n*.key`n*-key`n.env`n"
        [IO.File]::WriteAllText($gi, $lines, $Utf8NoBom)
        Write-Do 'tạo .gitignore'
    }
}

# ------------------------------------------------------------------ main
if ($KeysOnly) {
    if ($CheckOnly) { Write-Host 'PHONG_SETUP_CHECKONLY/-CheckOnly: không hỏi khoá.'; exit 0 }
    Set-Keys
    exit 0
}

$mode = if ($CheckOnly) { 'CHỈ KIỂM TRA (không cài gì)' } else { 'CÀI ĐẶT' }
Write-Host "Phòng studio · setup.ps1 · $mode"
Write-Host "Plugin: $PluginRoot"

Write-Step 'Công cụ (winget)'
$winget = Get-Command winget -ErrorAction SilentlyContinue
if ($winget) { Write-Ok 'winget' } else { Write-Miss 'winget (cài "App Installer" từ Microsoft Store)' }
foreach ($t in $WingetTools) {
    $src = Test-Tool $t.Cmd
    if (-not $src -and $t.Cmd -eq 'yt-dlp') {
        $py0 = Find-Python
        if ($py0) {
            & $py0 -c "import importlib.util,sys; sys.exit(0 if importlib.util.find_spec('yt_dlp') else 1)" 2>$null
            if ($LASTEXITCODE -eq 0) { $src = 'python -m yt_dlp' }
        }
    }
    if ($src) { Write-Ok "$($t.Name): $src"; continue }
    if ($CheckOnly) { Write-Miss "$($t.Name)  ->  winget install --id $($t.Id) -e"; continue }
    if (-not $winget) { Write-Miss "$($t.Name): không có winget để cài"; continue }
    Write-Do "$($t.Name) ($($t.Id))"
    & winget install --id $t.Id -e --accept-source-agreements --accept-package-agreements --silent
    Update-SessionPath
}

$py = Find-Python
if (-not $py) {
    Write-Step 'Python'
    Write-Miss 'chưa có Python, nên chưa kiểm tra được gói Python, HyperFrames, mô hình và khoá.'
    if ($Workspace) { New-Workspace $Workspace }
    Write-Host ''
    Write-Host 'Cài Python 3.12 (winget install --id Python.Python.3.12 -e), mở lại PowerShell rồi chạy lại script này.'
    exit 0
}

if (-not $CheckOnly) {
    Write-Step 'Gói Python (python -m pip)'
    & $py -m pip install --upgrade -r (Join-Path $PSScriptRoot 'requirements.txt')

    Write-Step "HyperFrames $HfVersion (npx cache)"
    if (Get-Command npx -ErrorAction SilentlyContinue) {
        & npx --yes "hyperframes@$HfVersion" --version
        $core = Join-Path $PluginRoot 'templates\bo-cong-cu\hyperframes-core'
        if (Test-Path (Join-Path $core 'package.json')) {
            Write-Do "@hyperframes/core@$HfVersion vào bo-cong-cu"
            & npm install --prefix $core --no-save --no-package-lock "@hyperframes/core@$HfVersion"
        }
    } else { Write-Miss 'npx (cài Node LTS trước, mở lại PowerShell)' }

    Write-Step "Mô hình mặt OpenCV -> $ModelDir"
    New-Item -ItemType Directory -Force -Path $ModelDir | Out-Null
    foreach ($m in $Models.Keys) {
        $dst = Join-Path $ModelDir $m
        if ((Test-Path $dst) -and ((Get-Item $dst).Length -gt 0)) { Write-Ok $m; continue }
        Write-Do "tải $m"
        $old = $ProgressPreference; $ProgressPreference = 'SilentlyContinue'
        try { Invoke-WebRequest -Uri $Models[$m] -OutFile $dst -UseBasicParsing } finally { $ProgressPreference = $old }
    }

    if (-not $SkipKeys) { Set-Keys }
}

if ($Workspace) { New-Workspace $Workspace }

Write-Step 'Tổng kết (check_env.py)'
$checkArgs = @((Join-Path $PSScriptRoot 'check_env.py'))
if ($Workspace) { $checkArgs += @('--workspace', $Workspace) }
& $py @checkArgs

Write-Step 'Việc làm tay (một lần mỗi máy)'
Write-Host '  1. Chrome + tiện ích Claude in Chrome, đăng nhập Google Flow (labs.google/flow) trong đúng hồ sơ Chrome đó.'
Write-Host '  2. claude.ai > Settings > Connectors: bật Higgsfield (dùng cho phần API chưa có, ví dụ tìm SFX).'
Write-Host '  3. ElevenLabs: kiểm tra các giọng (voice) nhân vật đã có trong tài khoản.'
Write-Host '  4. Khoá: nếu còn thiếu, mở PowerShell của bạn và chạy: setup.ps1 -KeysOnly'
Write-Host '  5. Tuỳ chọn: nối Buffer MCP rồi đặt "buffer_connected": true trong .phong\config.json.'
Write-Host '  6. Dữ liệu riêng (nhân vật, kho nhạc): git clone repo riêng phong-studio-data vào workspace.'
Write-Host ''
Write-Host 'Ghi chú Windows: dùng "python -m pip" / "python -m yt_dlp" (App Control chặn .exe của pip);'
Write-Host '  Git Bash: MSYS_NO_PATHCONV=1; curl tới ElevenLabs: --ssl-no-revoke.'
exit 0
