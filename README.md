# Phòng studio

Phòng studio là một plugin cho Claude Code. Nó biến đội làm video của bạn thành một "phòng" gồm 7 agent, mỗi agent một việc, và một người điều phối (phiên Claude chính, skill `phong`). Phòng làm hai loại video:

- **Gọn**: video UGC sản phẩm, làm bằng Higgsfield (nghiên cứu, mổ xẻ đối thủ, kịch bản, bản master, dựng cho từng nền tảng).
- **KOL**: video có nhân vật, quay clip bằng Google Flow trong Chrome, hậu kỳ đầy đủ như quy trình KOL hiện tại.

Làm xong, phòng soạn sẵn gói đăng bài cho từng nền tảng. Có Buffer thì phòng lên lịch đăng, nhưng chỉ sau khi bạn duyệt ở Cổng 4.

| Agent | Làm gì | Làm cùng lúc |
|---|---|---|
| Nghiên cứu (`nghien-cuu`) | thông tin sản phẩm, ảnh tách nền, 3 bài đối thủ tốt nhất, xu hướng | 2 việc |
| Nội dung (`noi-dung`) | mổ xẻ, phương án A/B/C, hook, caption gốc | 1 |
| Biên kịch (`bien-kich`) | kịch bản Gọn hoặc kich-ban.json KOL, giọng đọc | 1 |
| Kiểm duyệt (`kiem-duyet`) | chấm kịch bản, khung hình, clip, bản cuối; đưa một danh sách sửa | 1 |
| Sản xuất hình (`san-xuat-hinh`) | hồ sơ nhân vật, ảnh khởi đầu, clip Flow, ảnh Higgsfield | 1 (chỉ một Chrome tự động một lúc) |
| Dựng (`dung`) | hậu kỳ và dựng cho từng nền tảng, nhạc, phụ đề, âm lượng | 4 làn: TikTok, Facebook, Instagram, Threads |
| Đăng bài (`dang-bai`) | gói đăng bài, Cổng 4, Buffer, dòng theo dõi, trang điện thoại | 1 |

Mỗi lúc phòng làm tối đa **2 sản phẩm**. Agent nào rảnh thì nhận việc tiếp theo trong hàng.

**4 cổng bạn duyệt** (giống nhau ở cả hai loại video):

1. **Cổng 1 · Chọn hướng**: Gọn chọn phương án A/B/C (sau 30 phút phòng tự chọn, trừ khi bạn nói "để tôi chọn"); KOL duyệt lời thoại và khung hình.
2. **Cổng 2 · Duyệt chi phí**: credit Higgsfield hoặc Flow, nhạc, thử preset.
3. **Cổng 3 · Xem bản dựng**: xem bản dựng thô, quay lại hay làm lại cảnh nào (kèm credit).
4. **Cổng 4 · Duyệt đăng**: video xong, caption và lịch đăng.

## Cài trên máy mới (khoảng 15 phút)

Cần: Windows 10/11 (macOS/Linux cũng chạy được phần lớn), Claude Code đã đăng nhập, mạng ổn.

1. **Cài Git** (nếu máy chưa có). Mở PowerShell và gõ:
   `winget install --id Git.Git -e`
   Repo là repo riêng, nên Git cần đăng nhập GitHub. Lần đầu Git sẽ mở cửa sổ đăng nhập.
2. **Thêm chợ plugin và cài plugin.** Trong Claude Code gõ:
   ```
   /plugin marketplace add qanh140303-design/phong-studio
   /plugin install phong-studio@phong-studio
   ```
   (Cách khác, gõ trong terminal: `claude plugin marketplace add qanh140303-design/phong-studio` rồi `claude plugin install phong-studio@phong-studio`.)
3. **Tạo thư mục làm việc** (workspace), ví dụ `D:\phong`. Mở Claude Code trong thư mục đó. Muốn dùng thư mục khác, đặt biến `PHONG_HOME`.
4. **Gõ `/phong-studio:phong-setup`.** Lệnh này:
   - kiểm tra ffmpeg, Node LTS, Python 3.12, Git, yt-dlp, các gói Python, HyperFrames 0.8.177, mô hình nhận mặt OpenCV và khoá (chỉ xem có hay chưa, không bao giờ đọc khoá);
   - tạo khung workspace: `kol/`, `san-pham/`, `results/`, `kho-nhac/`, `_nganh-hang/`, `.phong/config.json`, `.gitignore`;
   - hỏi bạn một lần trước khi cài cái còn thiếu.
5. **Nhập khoá.** Claude không gõ được vào ô nhập ẩn, nên bạn tự chạy trong PowerShell của mình (lệnh `/phong-studio:phong-setup` in sẵn đường dẫn đầy đủ):
   `powershell -ExecutionPolicy Bypass -File "<thư mục plugin>\setup\setup.ps1" -KeysOnly`
   Khoá được lưu vào `~/.elevenlabs-key`, `~/.higgsfield-key`, và hai biến người dùng `GEMINI_API_KEY`, `SCRAPECREATORS_API_KEY`. Đặt biến xong thì mở lại Claude Code.
6. **Mấy việc phải làm tay, một lần trên mỗi máy:**
   - Chrome có cài tiện ích **Claude in Chrome**, và đăng nhập **Google Flow** trong đúng hồ sơ Chrome đó. Muốn agent điều khiển Chrome thì mở phiên Claude Code có kèm Chrome.
   - Trên claude.ai, vào Settings > Connectors và bật **Higgsfield**.
   - **ElevenLabs**: kiểm tra giọng của từng nhân vật đã có trong tài khoản.
   - **Buffer** (tuỳ chọn): nối Buffer, rồi đặt `"buffer_connected": true` trong `.phong/config.json`.
   - **Dữ liệu riêng**: clone repo riêng `phong-studio-data` (hồ sơ nhân vật, kho nhạc) vào workspace.
7. Gõ lại `/phong-studio:phong-setup`. Khi mọi dòng đều "OK" là máy đã sẵn sàng.

Mỗi lần mở Claude Code trong workspace, phòng tự kiểm tra nhanh môi trường và tóm tắt bảng việc. Bước này không dùng mạng. Ở các thư mục khác, plugin không in gì.

## Dùng hằng ngày

Lệnh của plugin có tiền tố `phong-studio:`. Gõ `/video` rồi chọn `phong-studio:video` trong menu cũng được.

- `/phong-studio:video <link sản phẩm> [tiktok facebook instagram threads]`: làm video Gọn cho một sản phẩm.
- `/phong-studio:kol <nhân vật> <link…> [aff] [tiktok|facebook] [nhãn]`: làm video KOL với một nhân vật.
- `/phong-studio:tuan [2026-W50]`: lên lịch đăng cả tuần (mặc định 7 ngày, mỗi ngày 3 bài). Phòng soạn trước góc quay và hook cho từng bài, bạn duyệt một lần, rồi phòng làm dần từng video. Mặc định mỗi tối 20:00 phòng gửi bạn video của ngày mai để duyệt (Cổng 4); duyệt xong phòng lên lịch trên Buffer, chưa có Buffer thì tới giờ đăng phòng gửi gói đăng tay. Muốn bỏ bước duyệt hằng tối, đặt `"duyet_hang_ngay": false` trong `.phong/config.json`: video qua vòng kiểm duyệt cuối là được lên lịch luôn. YouTube Shorts tắt sẵn; muốn đăng thêm Shorts thì nói với phòng, hoặc thêm `"youtube"` vào `"nen_tang_mac_dinh"` trong `.phong/config.json`.
- `/phong-studio:review <link hoặc tên sản phẩm> [nền tảng…]`: làm video review không lộ mặt từ video và ảnh bạn tự quay. Phòng gửi bạn danh sách cảnh cần quay trước (Cổng 0 · Tài nguyên), thiếu cảnh nào thì hỏi bạn quay thêm hay dựng bằng Flow hoặc Higgsfield. Bạn gửi file thẳng trong chat.
- `/phong-studio:phong`: xem bảng việc. Bảng cho biết agent nào đang làm gì, tiến độ, giờ xong dự kiến, cổng nào đang chờ bạn. Bạn cũng trả lời cổng ở đây, ví dụ `/phong-studio:phong Cổng 1: B`.
- Trang điện thoại: `/phong-studio:phong-setup` tạo một trang claude.ai cho mỗi máy. Trang hiện cùng bảng đó và có nút để gửi việc hoặc trả lời cổng. Phòng xem trang này 5 phút một lần.

Bảng trông như sau:

```
Agent                   Trạng thái  Việc                                  Tiến độ          Xong dự kiến
Nghiên cứu 1            Đang làm    Miến gà · Nghiên cứu sản phẩm          ████░░░░░░  40%  14:20
Nội dung                Chờ bạn     Lotte · Mổ xẻ + phương án A/B/C · Cổng 1  -            14:35
Dựng · tiktok           Rảnh        -                                      -                -
```

Giờ xong dự kiến lấy trung vị của 5 lần làm gần nhất cùng bước, cùng loại video. Bước làm riêng cho từng nền tảng thì nhân thêm số nền tảng. Khi chưa có lịch sử, phòng dùng số ước lượng ban đầu. Lịch sử nằm ở `.phong/history.jsonl`.

## Cập nhật và gỡ

- Cập nhật: `/plugin marketplace update phong-studio`, rồi mở lại Claude Code. Sau khi cập nhật, chạy lại `/phong-studio:phong-setup` nếu lời chào đầu phiên báo thiếu `hyperframes-core`.
- Gỡ: `/plugin uninstall phong-studio@phong-studio`. Workspace và dữ liệu của bạn vẫn giữ nguyên.

## Những thứ không bao giờ nằm trong repo này

- **Khoá**: ElevenLabs, Higgsfield, Gemini, ScrapeCreators. Khoá chỉ nằm trong file khoá ở thư mục người dùng hoặc trong biến môi trường. Script không bao giờ in giá trị khoá.
- **Dữ liệu của bạn**: hồ sơ nhân vật và kho nhạc nằm trong repo riêng `phong-studio-data`. Sản phẩm, video đầu ra (`results/`) và bảng việc (`.phong/`) nằm trong workspace, và `.gitignore` của workspace đã chặn chúng.
- **Thông tin máy**: đường dẫn cá nhân, hồ sơ Chrome, tài khoản đăng nhập. Mỗi máy ghi những thứ này vào `.phong/config.json` của riêng nó.

## Ghi chú Windows

- App Control có thể chặn các file .exe do pip cài. Luôn dùng `python -m pip`, `python -m yt_dlp`.
- Nếu gõ `python` mà Windows mở Microsoft Store, hãy cài Python 3.12 bằng `winget install --id Python.Python.3.12 -e`, rồi tắt "App execution aliases" cho python.
- Trong Git Bash, đặt `MSYS_NO_PATHCONV=1` trước các lệnh có tham số dạng `/abc`.
- Khi gọi ElevenLabs bằng curl, thêm `--ssl-no-revoke`.

## Cho người phát triển

- Cấu trúc và quyết định thiết kế: `SPEC.md`.
- Kiểm tra plugin: `claude plugin validate .` và `claude plugin validate ./plugins/phong-studio`.
- Chạy thử một phiên mà không cài: `claude --plugin-dir ./plugins/phong-studio`.
- Test bảng việc: `python -m unittest discover -s plugins/phong-studio/tests -p "test_board.py"`.
- Test lịch tuần: `python -X utf8 -m unittest discover -s plugins/phong-studio/tests -p "test_lich_tuan.py"`.
- Kiểm tra máy mà không cài gì: `powershell -ExecutionPolicy Bypass -File plugins/phong-studio/setup/setup.ps1 -CheckOnly -Workspace <thư mục>`.
