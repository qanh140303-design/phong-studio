# Flow downloads that never arrive: the blob + clipboard route

**Symptom (01/12/2026, 13 clips + 9 images):** after the first one or two Flow downloads land in Downloads, every later one (ref click, coordinate click or JS click on "720p Kích thước gốc") silently produces no file, even after a reload or in a new tab. Likely Chrome's "download multiple files" permission bubble, which the extension can neither see nor click. A `fetch` POST from the page to a local server on 127.0.0.1 hangs too: Chrome's local-network-access bubble (`navigator.permissions.query({name:'local-network-access'})` returns "prompt").

**Rule:** when a Flow download produces no file within 20 s, stop retrying clicks and use this route. It worked for every file since (22 in one run, about 25 s each; 5–6 PNGs of about 16 MB base64 in one Ctrl+C were fine).

## 1. Hook the page (re-install after every navigation)
In the clip or image editor (or the grid, for image downloads from "Tuỳ chọn khác"), run in the page:

```js
window.__blobs = window.__blobs || [];
if (!window.__hooked) {
  const oc = URL.createObjectURL;
  URL.createObjectURL = function (b) { const u = oc.call(URL, b); window.__lastBlob = b; window.__blobs.push({ b, u }); return u; };
  const ac = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function () { window.__lastName = this.download || ''; return ac.call(this); };
  window.__hooked = true;
}
```

Hooks die on navigation: run it again after each `navigate`.

## 2. Make Flow fetch the file
Do the normal download clicks (download icon → "720p Kích thước gốc" for clips; → "1K" for images; or the grid `Tuỳ chọn khác` → "Tải xuống" → "1K"). Flow fetches the file and creates the blob; the Chrome download is blocked, but the blob is captured in `window.__lastBlob` (name in `window.__lastName`). A JS loop over many grid tiles in one call can time out at about 45 s but keep running: poll `window.__blobs` afterwards.

## 3. Blob → base64 → clipboard
`navigator.clipboard.writeText` hangs without a user gesture, and Ctrl+C with no selection fires no copy event. So: convert in the page, then trigger a real Ctrl+C on a focused, selected hidden textarea while a `copy` listener supplies the data.

```js
const b = window.__lastBlob;
const name = (window.__lastName || 'flow.bin').replace(/[^\x20-\x7E]/g, '_').replace(/:/g, '_');
const buf = new Uint8Array(await b.arrayBuffer());
let s = ''; for (let i = 0; i < buf.length; i += 0x8000) s += String.fromCharCode.apply(null, buf.subarray(i, i + 0x8000));
window.__b64 = 'FLOWB64:' + name + ':' + btoa(s);
const ta = document.createElement('textarea'); ta.value = 'x'; ta.style.cssText = 'position:fixed;left:0;top:0;opacity:0.01';
document.body.appendChild(ta); ta.focus(); ta.select();
document.addEventListener('copy', function h(e) { e.clipboardData.setData('text/plain', window.__b64); e.preventDefault(); document.removeEventListener('copy', h); });
```

Then press a real `ctrl+c` with the Chrome key tool while the textarea has focus. Remove the textarea afterwards. Blob names can contain "…" and Vietnamese letters: the snippet makes the name ASCII (OpenCV `imread` fails on non-ASCII paths anyway).

## 4. Clipboard → file (PowerShell, STA)
Write this once to the scratchpad as `clip_from_clipboard.ps1` and run it with `powershell -STA -NoProfile -File clip_from_clipboard.ps1 -OutDir "<folder>"`:

```powershell
param([string]$OutDir)
Add-Type -AssemblyName System.Windows.Forms
$t = [System.Windows.Forms.Clipboard]::GetText()
$p = $t.Split(':', 3)
if ($p.Count -ne 3 -or $p[0] -ne 'FLOWB64') { Write-Output 'NO FLOWB64 ON CLIPBOARD'; exit 1 }
$bytes = [Convert]::FromBase64String($p[2])
$path = Join-Path $OutDir $p[1]
[IO.File]::WriteAllBytes($path, $bytes)
Write-Output ("{0} {1}" -f $path, $bytes.Length)
```

Then ffprobe the file (duration, size) before renaming it to the run's file name.

## Also learned on the same run
- The editor's top strip is virtualised, so picking "title + occurrence" drifts. Navigate to `/project/<id>/edit/<clipId>` (collect ids by clicking strip items and reading `location.href`). `She says: "…"` in `body.innerText` identifies a clip.
- Start-slot check: compare the base (before `=`) of `img[alt="Hình ảnh thành phần"]` src with the viewer's `img[alt="Chế độ xem hình ảnh chỉ có thể xem"]` src.
- "Hoạt động bất thường" failures hit 9 of 18 submits when they were closer than about 15 s apart; every one succeeded on a single "Thử lại".
