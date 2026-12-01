# Đề xuất skill cho 7 agent của phòng studio (02/12/2026)

Tài liệu này liệt kê, cho từng agent, những gì agent đang có, chỗ còn thiếu và các skill hoặc công cụ nên thêm. Chưa cài, chưa nối và chưa sửa gì trong plugin, trong thư viện memo hay trong dự án studio. Mỗi dòng "cài" hoặc "trích một phần" chỉ được làm sau khi anh duyệt, theo quy trình cài của thư viện (đọc lại mã, chép đúng thư mục skill kèm giấy phép, ghi repo và commit vào `THIRD_PARTY.md`).

**Cách đọc cột "Đề xuất":**
- **cài**: chép nguyên thư mục skill (hoặc công cụ) vào plugin, kèm giấy phép.
- **trích một phần**: chỉ lấy cách làm hoặc vài đoạn, viết lại bằng lời của mình trong `references/` của agent, ghi nguồn.
- **bỏ**: không dùng (lý do ở cột "Rủi ro" hoặc "Bổ sung gì"). "Bỏ (để sau)" nghĩa là chưa cần bây giờ nhưng có thể xét lại khi điều kiện thay đổi.

**Nguồn đã xét:** thư viện `<memo>\skills\` và catalog `<memo>\thu-vien.md` (skill đã cài và bảng "Skill candidates"); hồ sơ ứng viên kèm ghi chú vet trong `%TEMP%\sm-full14\candidates\`; tìm web mới ngày 02/12/2026. Mọi repo bên thứ ba được đề xuất "cài" hoặc "trích một phần" đã được clone nông vào thư mục tạm ngoài repo, đọc SKILL.md, tìm lệnh gọi mạng, lệnh cài gói, ghi settings/hook và lời quảng cáo, kiểm giấy phép, rồi xóa bản clone. Không chạy script nào của họ. Danh sách vet ở cuối file.

**Hai quyết định của anh đã áp dụng:**
1. Anh tự lo nhãn AI, bản quyền và giấy tờ (cập nhật 02/12/2026). Vì vậy mọi skill hay công cụ chỉ để kiểm nhãn AI, nhãn quảng cáo, FTC/tuân thủ, quét bản quyền hoặc làm giấy tờ pháp lý đều được ghi **bỏ**, kể cả khi chúng an toàn.
2. Ứng viên anh đã đánh dấu "skip" trên trang duyệt (ví dụ vietnormalizer, FastMoss, PhoWhisper, meta-mcp-server, marketingskills phần còn lại) không được đề xuất lại; chúng chỉ được nhắc tên để khỏi bị tìm lại lần nữa.

**Về `dang-bai`:** phần thiếu lớn nhất (hiểu biết từng nền tảng: thông số, độ dài, caption, hashtag, giờ đăng, đăng chéo) đang được bổ sung ngay trong lần dựng này bằng `skills/dang-bai/references/nen-tang/` (tiktok, facebook, instagram, threads, youtube-shorts, lich-dang). Lịch đăng qua Buffer do một builder khác viết ở `skills/dang-bai/references/lich-buffer.md`. Vì vậy đề xuất cho `dang-bai` dưới đây chỉ tập trung vào công cụ lên lịch và đăng, đọc số liệu, và những gì bổ trợ cho bộ tài liệu đó.

---

## Tóm tắt: 8 đề xuất đáng làm nhất

| # | Skill | Agent | Đề xuất | Vì sao | Giấy phép | Rủi ro / key |
|---|---|---|---|---|---|---|
| 1 | qc-skill (kajisho5) | kiem-duyet, dung | cài | Kiểm tất định những gì `qa-tu-dong.sh` chưa kiểm: hình đứng, khoảng lặng, độ tương phản chữ ở vùng hook/CTA, phụ đề lệch so với lời nói (dùng bản Scribe có mốc từng chữ), VMAF so với bản master | MIT | Repo mới, ít sao (7); chạy bằng `python -m`, không cần key, không gọi mạng |
| 2 | ElevenLabs skills chính hãng: `speech-to-text`, `text-to-speech`, `music` | kiem-duyet, bien-kich, san-xuat-hinh | trích một phần | Plugin đang dùng `scribe_v1` và `eleven_v3`; tài liệu hãng nay ghi `scribe_v3` (có `keyterms` cho tên sản phẩm, `numbers_format`) và `eleven_v4` là mặc định; `music` có composition plan theo đoạn và "video to music" | MIT | Dùng key ElevenLabs sẵn có, tốn tiền theo lượt như hiện nay; phải thử trên giọng tiếng Việt trước khi đổi model |
| 3 | `content-pattern-analyzer-sms` + `performance-analyzer-sms` (blacktwist) | dang-bai | trích một phần | Cách đọc tracker: xếp hạng theo từng nhóm (góc, hook, định dạng, độ dài, giờ đăng), cỡ mẫu tối thiểu trước khi kết luận | MIT | Gắn với dịch vụ BlackTwist; chỉ lấy phương pháp "đường không có BlackTwist" |
| 4 | `analytics-and-reporting` (METER) + `scheduling-and-queue` (social-media-skills) | dang-bai | trích một phần | Báo cáo 24 giờ / 7 ngày theo chỉ số tín hiệu (lưu, chia sẻ, thời gian xem, CTR, đơn) thay cho chỉ số "đẹp mặt"; hợp đồng an toàn "xác nhận trước khi lên lịch" | MIT | 100/106 skill gắn với WoopSocial; chỉ viết lại ý |
| 5 | ffmpeg-skill: `look.py --safe` + `check.py --platform` (kajisho5) | dung, kiem-duyet | trích một phần | Lưới khung hình tô vùng UI của TikTok/Reels/Shorts và bảng thông số từng nền tảng, làm ý kiến thứ hai cho lưới 3×3 của `kiem-tra-video.sh` | MIT | Mô tả skill quá rộng ("mọi file video") sẽ tranh việc với HyperFrames; chỉ lấy 2 script và thư viện chung, đổi mô tả |
| 6 | Skill `buffer` gọi thẳng GraphQL (dgalarza) | dang-bai | trích một phần | Đường dự phòng khi Buffer MCP không nạp được trong phiên nền: truy vấn kênh, hàng chờ, `customScheduled` + `dueAt`, lỗi hay gặp của `editPost` | MIT | Cần `BUFFER_API_TOKEN` (key); chưa có phần video; giả User-Agent trình duyệt để qua Cloudflare |
| 7 | `_vn-mkt-references` (benchmarks-vietnam, quality-gates Gate 9) | dang-bai | trích một phần | Ngưỡng tham khảo cho số 24 giờ / 7 ngày theo tỉ lệ (view/follower, lưu, chia sẻ) và luật "đủ dữ liệu mới kết luận" | MIT (đã có trong thư viện) | Số liệu tổng hợp từ nguồn cộng đồng, phải ghi "(chưa kiểm chứng)" |
| 8 | Shopee Affiliate Open API (chính hãng) | nghien-cuu, dang-bai | trích một phần (khi anh xác nhận link là Shopee) | Lấy giá, % hoa hồng, `offerLink` hợp lệ và báo cáo chuyển đổi để điền cột `orders`, `commission` của tracker, thay cho việc cào Shopee (bị chặn) | API chính hãng, miễn phí cho tài khoản affiliate đã duyệt | Cần AppID + secret (key); phải tự viết script nhỏ; chưa vet vì không có mã để đọc |

---

## 1. `dang-bai` (đăng bài, ưu tiên 1)

**Đang có:** quy trình gói đăng bài (caption, tips 11 mục, giờ gợi ý, dòng tracker), trang điện thoại, Cổng 4, lên lịch Buffer qua MCP chính hãng khi `buffer_connected`, nhắc số 24 giờ / 7 ngày. Sắp có: `references/nen-tang/` (sổ tay nền tảng) và `references/lich-buffer.md` (lịch qua Buffer).
**Thiếu:** cách đọc tracker để biết góc và hook nào thắng (hiện chỉ có một câu "join the tracker … report which angles and hooks win"); đường dự phòng khi Buffer MCP không có trong phiên; ngưỡng để nói một video là "tốt" hay "kém"; số đơn và hoa hồng phải nhập tay.

| Skill | Nguồn / repo | Giấy phép | Bổ sung gì | Rủi ro | Đề xuất |
|---|---|---|---|---|---|
| Buffer MCP (máy chủ từ xa chính hãng) | https://buffer.com/mcp, `https://mcp.buffer.com/mcp` | Dịch vụ Buffer | Đường đăng chính, đã ghi trong spec; đăng nhập OAuth, không key | Có quyền đăng thật; giới hạn gói Free chưa kiểm | giữ như hiện nay (đã có, không cần cài thêm) |
| `content-pattern-analyzer-sms`, `performance-analyzer-sms` | https://github.com/blacktwist/social-media-skills (commit 4f85b07) | MIT | Phân tích 7 chiều (chủ đề, định dạng, hook, giọng, độ dài, ngày, giờ), xếp hạng theo tỉ lệ tương tác trung bình của từng nhóm; cỡ mẫu tối thiểu (5 bài cho đọc từng bài, 10–15 bài cho xu hướng, 30+ cho mẫu tin cậy). Viết thành `references/doc-tracker.md` dùng đúng các cột của tracker | Skill viết cho nền tảng chữ (LinkedIn, Threads, X); đường chính gọi công cụ BlackTwist (dịch vụ bán) | trích một phần |
| `analytics-and-reporting` (khung METER), `scheduling-and-queue` | https://github.com/social-media-skills/skills (commit f28cef2) | MIT | METER: gắn chỉ số với mục tiêu, bỏ chỉ số "đẹp mặt", đánh giá tương đối, thiếu số thì ghi thiếu chứ không đoán; báo cáo bắt đầu bằng kết quả rồi 3 việc nên làm. `scheduling-and-queue`: bước xác nhận trước khi lên lịch, kiểm kênh trước | 100/106 SKILL.md nhắc WoopSocial; phần tiết lộ quảng cáo trong `tiktok-video-publishing` không lấy (theo quyết định 02/12) | trích một phần |
| `19-ab-test-setup` | thư viện `<memo>\skills\marketing\` (minhnv0807/ai-business-skills, MIT) | MIT | Luật test biến thể hook: mỗi lần chỉ đổi một biến, viết giả thuyết, đủ dữ liệu mới kết luận, ghi test log. Hợp với việc `dang-bai` đặt các biến thể hook vào các ngày khác nhau | Viết cho ads trả tiền; chỉ lấy phần "một biến, đủ dữ liệu" | trích một phần |
| `_vn-mkt-references/benchmarks-vietnam.md` + `quality-gates-vn.md` (Gate 9) | thư viện `<memo>\skills\marketing\_vn-mkt-references\` | MIT | Bảng ngưỡng organic Việt Nam (TikTok view/follower > 20% là tốt, lưu 2–5%, chia sẻ 1–3%; Facebook Page, Instagram) để đọc số 24 giờ / 7 ngày | Nguồn "tổng hợp cộng đồng", không có ngày đo cụ thể: ghi "(chưa kiểm chứng)" và ưu tiên so với chính tracker của anh | trích một phần |
| Skill `buffer` (GraphQL trực tiếp) | https://github.com/dgalarza/agent-skills (`skills/buffer`, commit ce07994) | MIT | Dự phòng khi Buffer MCP không nạp được: lấy tổ chức và kênh, xem hàng chờ, tạo bài với `mode: customScheduled` và `dueAt` ISO 8601, `schedulingType: notification` (Buffer nhắc anh đăng tay), sửa bài bằng `editPost` (phải gửi kèm `text`) | Cần `BUFFER_API_TOKEN`; không có phần tải video; dùng `User-Agent: Mozilla/5.0` để tránh Cloudflare 403; không lấy `allowed-tools` của nó | trích một phần |
| `13-phan-tich-du-lieu` (decision log) | thư viện `<memo>\skills\marketing\` | MIT | Mẫu "quyết định – căn cứ – tác động kỳ vọng – ngày xem lại" cho báo cáo tuần của tracker | Trùng một phần với METER | trích một phần (chỉ mẫu decision log) |
| `01-lich-noi-dung` | thư viện `<memo>\skills\marketing\` | MIT | Lịch nội dung tháng, tỉ lệ trụ cột | `nen-tang/lich-dang.md` và `lich-buffer.md` đã lo việc này | bỏ |
| Postiz agent (CLI + skill chính hãng) | https://github.com/gitroomhq/postiz-agent (commit b4f8a11) | AGPL-3.0 | Lên lịch 28+ kênh, có lệnh analytics, MCP chính hãng | SKILL.md bảo `npm install -g postiz`; cần `POSTIZ_API_KEY` hoặc đăng nhập; bản cloud trả phí, tự host cần Docker + Redis + Temporal; AGPL; mặc định TikTok `DIRECT_POST` | bỏ (để sau, chỉ khi Buffer Free không đủ) |
| Zernio API (trước là Late / getlate) | https://github.com/zernio-dev/zernio-api (commit 5775be2) | MIT (tài liệu) | Tài liệu API lên lịch 18 nền tảng, analytics, inbox | Dịch vụ trả phí, cần `ZERNIO_API_KEY`; còn có phần chạy ads | bỏ (để sau, làm phương án B nếu rời Buffer) |
| social-media-post (Upload-Post) | https://github.com/guyaga/claude-code-social-media-skill (commit 759d7a6) | MIT | Đăng ảnh, video, chữ lên nhiều nền tảng bằng curl | Dịch vụ trả phí, cần `UPLOAD_POST_API_KEY`, tự tìm key trong `.env` và `~/.env`; `allowed-tools` mở sẵn WebFetch/Edit; repo 4 sao | bỏ |
| Schedulala agent | https://github.com/schedulala/schedulala-agent | MIT | Lên lịch 12 nền tảng qua MCP cục bộ | 2 sao, 11 MB, dịch vụ bên thứ ba; chưa vet | bỏ |
| SocialClaw | https://github.com/ndesv21/socialclaw | MIT (CLI) | Lên lịch qua dashboard getsocialclaw.com | Đã vet trước đây: tài khoản nối vào bên thứ ba | bỏ |
| Clip Drop (Pozy), Ripping, Nate Herk growth pack | không có repo công khai | không rõ | Caption từng nền tảng, giờ đăng, bảng 48 giờ, đăng lại clip thắng | Chỉ gửi qua DM, không có mã để đọc; ý tưởng "đăng lại clip thắng" đã nằm trong `nen-tang/lich-dang.md` | bỏ |
| Meta MCP Server (oliverames) | https://github.com/oliverames/meta-mcp-server | MIT | Đăng Facebook Page, Instagram, Threads, đọc insight | Anh đã đánh dấu skip | bỏ |
| `tiktok-video-publishing` (phần tiết lộ thương mại), các bộ kiểm nhãn AI | social-media-skills/skills và tương tự | MIT | Cấu hình nhãn quảng cáo, nhãn AI | Thuộc nhóm nhãn/tuân thủ: anh tự lo (02/12) | bỏ |

---

## 2. `kiem-duyet` (kiểm duyệt độc lập, ưu tiên 2)

**Đang có:** kiểm kịch bản (House rules, lời nói tiếng Việt, đếm chữ), kiểm khung đầu và clip (SFace, `soat_khung`, `soat_clip`, `mat_nhan_vat`), kiểm video cuối (`qa-tu-dong.sh`: thông số, độ dài, loudness, true peak, viền đen, lưới 3×3 có vùng an toàn, kiểm nhạc theo stem; `kiem_lien_mach.py` với `scdet`; giám khảo Gemini một lần), `lipsync-qa`, Scribe (`scribe_v1`).
**Thiếu:** kiểm tự động hình đứng/lặp khung (`freezedetect`), khoảng lặng giữa video, chữ hook/CTA có đủ tương phản và đủ cao không, phụ đề có chạy trước lời nói hay đè sai chữ không (hiện "đọc bằng mắt"); đếm chớp mắt cho người nói; Scribe dùng model cũ và chưa gợi ý tên sản phẩm.

| Skill | Nguồn / repo | Giấy phép | Bổ sung gì | Rủi ro | Đề xuất |
|---|---|---|---|---|---|
| qc-skill | https://github.com/kajisho5/qc-skill (commit df73a07, v1.4.5) | MIT | Kiểm tất định, trả PASS/WARN/FAIL/UNKNOWN kèm bằng chứng: `blackdetect`, `freezedetect`, `silencedetect`, loudness và true peak theo ngưỡng mình đưa; `text_regions` (tương phản WCAG ≥ 4,5 và chiều cao chữ cho vùng hook/cta/caption); `subtitle` so với transcript có mốc từng chữ (`speech_covered`, `cue_not_early`, `cue_boundaries_on_word_boundaries`, `max_total_chars`); `expected_cuts` so với danh sách cắt; VMAF/SSIM/PSNR so với master; cảnh báo nhấp nháy (ITU-R BT.1702). Không tự đặt ngưỡng, không tự sửa file | Repo mới, 7 sao. Python ≥ 3.9 chỉ thư viện chuẩn (`dependencies = []`), gọi ffmpeg/ffprobe bằng danh sách đối số, có xử lý nhóm tiến trình cho Windows; không gọi mạng, không ghi settings/hook. Lệnh `qc` là file .exe do pip tạo, App Control có thể chặn: chạy bằng `python -m qc_skill.cli` từ bản chép trong plugin. README có nút Sponsor (không in ra khi chạy) | cài |
| ElevenLabs `speech-to-text` | https://github.com/elevenlabs/skills (commit 6be8ff2) | MIT | `scribe_v3` ("most accurate batch model"), `keyterms` để Scribe nhận đúng tên sản phẩm và thương hiệu, `numbers_format`, `language_code`; dùng cho `kol.py kiem` và bước nghe của kiểm cuối (plugin đang gọi `scribe_v1`) | Cần key ElevenLabs (đã có); tốn tiền theo lượt như hiện nay; phải so `scribe_v1` và `scribe_v3` trên 2–3 clip tiếng Việt trước khi đổi | trích một phần |
| MediaPipe Face/Hand Landmarker | https://github.com/google-ai-edge/mediapipe (pip `mediapipe`) | Apache-2.0 | Đếm chớp mắt (blendshape) cho `lipsync-qa`, so tỉ lệ khuôn mặt giữa các khung, đếm tay trong cảnh POV (đúng loại lỗi "thừa cẳng tay" đang bắt bằng mắt) | Công cụ pip có DLL native 25 MB; cần thử App Control và anh OK cài pip; model `.task` tải một lần từ Google | cài (công cụ, sau khi thử App Control) |
| video-export-qa | https://github.com/sawizzle/video-export-qa (commit 3f2f937) | MIT hoặc Apache-2.0 | Kiểm khung hình cố định (CFR), thẻ màu, độ lệch bắt đầu audio, khoảng lặng, so hai file từng khung; thư viện chuẩn, đã thử trên Windows 11 | 0 sao; trùng phần lớn với qc-skill và `kiem-tra-video.sh` | bỏ (giữ làm dự phòng nếu qc-skill không chạy) |
| Đọc chữ trên video bằng OCR (Tesseract `vie`, PaddleOCR, videocr) | tesseract-ocr/tesseract, PaddlePaddle/PaddleOCR | Apache-2.0 | So chữ cháy trên video với script.md | Tesseract đọc dấu tiếng Việt kém (khảo sát arXiv 2506.05061); cần cài thêm. Cách rẻ hơn: so chữ ngay trong nguồn HyperFrames (`hf/`) và `kich-ban.json` với script.md, không cần OCR | bỏ |
| PySceneDetect, TransNetV2, VBench, insightface | xem `<memo>\thu-vien.md` | BSD-3 / MIT / Apache-2.0 / model phi thương mại | Phát hiện cắt cảnh, chấm chất lượng | `scdet` trong `kiem_lien_mach.py` đã đủ; các công cụ kia nặng (Torch, GPU) hoặc model cấm thương mại | bỏ |
| video-qa (ai-film-pipeline), nl-video-score | Gregory-Esman/ai-film-pipeline, rayjan0114/narrative-lion-skills | MIT / không giấy phép | Chấm điểm phim AI, 3 tầng khung hình | Ý tưởng đã nằm trong `references/de-xuat-qa-video.md` | bỏ |
| `compliance-checker`, FTC, bộ kiểm nhãn AI, quét bản quyền nhạc | Affitor và các repo tương tự | MIT | Kiểm tiết lộ quảng cáo, nhãn AI, bản quyền | Anh tự lo (02/12); không thêm công cụ nào chỉ để làm việc này | bỏ |

---

## 3. `dung` (dựng, ưu tiên 2)

**Đang có:** cả họ HyperFrames, `captions-overlay`, `embedded-captions`, `motion-doctrine`, `cut-the-curve`, `seam-craft`, `media-use`, `hf-ugc.md`, sổ tay từng nền tảng, chuỗi hậu kỳ KOL, kiểm nhạc theo stem, `qa-tu-dong.sh`.
**Thiếu:** một ý kiến thứ hai về vùng UI che chữ cho Shorts (nếu bật YouTube Shorts); kiểm tất định hình đứng và tương phản chữ trước khi giao cho `kiem-duyet` (dùng chung qc-skill); cắt khoảng chết tự động hiện làm tay.

| Skill | Nguồn / repo | Giấy phép | Bổ sung gì | Rủi ro | Đề xuất |
|---|---|---|---|---|---|
| qc-skill (dùng chung với `kiem-duyet`) | https://github.com/kajisho5/qc-skill (commit df73a07) | MIT | `dung` chạy cùng bộ luật trong "QA của chính mình" trước khi báo xong, để `kiem-duyet` ít phải trả lại | Như mục `kiem-duyet` | cài (một bản, hai agent dùng) |
| ffmpeg-skill: `look.py --safe`, `check.py --platform`, `_platforms.py` | https://github.com/kajisho5/ffmpeg-skill (commit e710a9a) | MIT | Tờ khung hình tô vùng UI của TikTok (trên 12,5%, dưới 22%, phải 17%), Reels, Shorts (trên 15%); `check.py` 12 mục theo nền tảng; `--compare` để biết bản xuất mất bao nhiêu chất lượng | 13,3k sao, script chỉ gọi ffmpeg cục bộ, từ chối đường dẫn URL; nhận dạng giọng là tùy chọn và chỉ in hướng dẫn cài. Mô tả SKILL.md bắt mọi yêu cầu về video nên sẽ tranh việc với HyperFrames; repo 136 MB và có `.claude/settings.json` cho người bảo trì (không chép). Số vùng an toàn của họ khác số trong sổ tay nhà: sổ tay nhà thắng | trích một phần |
| auto-editor | https://github.com/WyattBlue/auto-editor | Unlicense | Tự cắt khoảng lặng theo âm lượng, có lề | File chạy native, cần thử App Control; giọng ElevenLabs ít khoảng chết, quy tắc giữ hơi thở và khoảng nghỉ cảm xúc dễ bị cắt nhầm | bỏ (để sau) |
| video-use (`timeline_view.py`) | https://github.com/browser-use/video-use (commit 43cfc56) | MIT | Ảnh dải khung + sóng âm có nhãn từng chữ để soát giọng sau render | Cần pip librosa, matplotlib; Scribe + tờ khung hiện có đã đủ | bỏ (để sau) |
| `short-form-edit`, `style-library`, `talking-head-recut` | thư viện `<memo>\skills\video\` | MIT | Dựng reel từ cảnh quay người thật | Đã cố ý không mang theo (`ARCHIVED.md`): phòng dựng từ tài sản sinh ra | bỏ |
| clipify, wjs video clip kit, OpenShorts | xem `<memo>\thu-vien.md` | MIT | Cắt clip livestream, phụ đề ASS | Không phải việc của phòng; `embedded-captions` đã lo phụ đề | bỏ |

---

## 4. `nghien-cuu` (nghiên cứu)

**Đang có:** ScrapeCreators, tìm bài vượt trội, transcript, Meta Ad Library, phân tích video quảng cáo, trend TikTok/Instagram/Threads, sổ tay viral 4 nền tảng, `meta-ads-nhanh.py`.
**Thiếu:** dữ liệu hoa hồng và giá chuẩn của sản phẩm khi link là Shopee (Shopee chặn tự động hóa, hiện chỉ dùng file anh xuất); dữ liệu bán hàng TikTok Shop Việt Nam (chỉ có qua dịch vụ trả phí).

| Skill | Nguồn / repo | Giấy phép | Bổ sung gì | Rủi ro | Đề xuất |
|---|---|---|---|---|---|
| Shopee Affiliate Open API | https://open-api.affiliate.shopee.vn/graphql (chính hãng); tài liệu tiếng Việt https://github.com/bcat95/shopee-aff | API miễn phí cho affiliate đã duyệt; repo tài liệu không ghi giấy phép | `productOfferV2` (ảnh, khoảng giá, % hoa hồng, `offerLink` đã là link affiliate), `generateShortLink`, báo cáo chuyển đổi; thay cho cào Shopee | Cần AppID + secret; chỉ đáng làm nếu link của anh là Shopee; phải tự viết một script nhỏ (chưa có skill để vet) | trích một phần (khi anh xác nhận) |
| `tiktok-shop-operator`, `tiktok-category-strategy` | thư viện `<memo>\skills\marketing\` (aronhy/tiktok-agent-skills) | MIT | Quy trình chọn sản phẩm, phân tích shop và KOC | Viết tiếng Trung; lấy dữ liệu qua KSS MCP trả phí (chưa cài) | bỏ |
| FastMoss, CreatorBerry, Ootto MCP | xem `<memo>\thu-vien.md` | không có / dịch vụ | Dữ liệu TikTok Shop, video outlier, đọc tài khoản Instagram | FastMoss anh đã skip; hai dịch vụ còn lại cần tài khoản hoặc quyền vào tài khoản, không có mã để đọc | bỏ |
| faster-whisper + PhoWhisper (chép lời tiếng Việt trên máy) | SYSTRAN/faster-whisper, vinai/PhoWhisper | MIT / BSD-3 | Transcript miễn phí cho video đối thủ | Spec ghi "local Whisper blocked" trên máy này; PhoWhisper anh đã skip | bỏ |
| `09-insight-khach-hang`, `08-nghien-cuu-doi-thu` | thư viện `<memo>\skills\marketing\` | MIT | Persona, ngôn ngữ khách hàng | Đã cố ý lưu trữ cùng `comment-mining`, `competitor-profiling` (`ARCHIVED.md`) | bỏ |

---

## 5. `noi-dung` (nội dung, hook, caption)

**Đang có:** creative-mechanics, hook-tactics, hook-voice-patterns, hook-writing, hook-bank-vn, ugc-ad-structure, caption từng nền tảng, carousel-copy-vn, static-ad-families-vn, `virality`, `humanizer`.
**Thiếu:** tiêu đề và mô tả cho YouTube Shorts nếu bật nền tảng này; vài họ công thức hook và góc nội dung tiếng Việt chưa có trong hook-bank-vn.

| Skill | Nguồn / repo | Giấy phép | Bổ sung gì | Rủi ro | Đề xuất |
|---|---|---|---|---|---|
| `_vn-mkt-references`: `hook-formulas-vn.md`, `content-angles.md`, `copy-frameworks-vn.md` | thư viện `<memo>\skills\marketing\_vn-mkt-references\` (minhnv0807/ai-business-skills) | MIT | So với `hook-bank-vn.md`, chỉ thêm họ hook và góc nội dung chưa có, viết lại theo House rules | Một số mẫu thiên về quảng cáo trả tiền hoặc kiểu "trước/sau" (trái luật nhà) | trích một phần |
| YouTube agent skill: `yt-seo`, `yt-package` | https://github.com/Jakeschincariol/youtube-agent-skill (commit a2feb21) | MIT | Luật tiêu đề, từ khóa và mô tả cho Shorts; `title.py` chỉ dùng thư viện chuẩn, không gọi mạng | Viết cho kênh YouTube dài và tiếng Anh; `yt-shorts` là cắt video dài, không hợp | trích một phần (chỉ khi bật YouTube Shorts) |
| Ootto content skills (54 skill) | https://github.com/Ootto-AI/claude-content-skills | MIT | Research, hook, script, caption; script `hook-mining` | Đã vet: gần như skill nào cũng có dòng quảng cáo "Built by Ootto", liên kết chéo bằng `../`, `agent-reach` trùng tên; trùng phần lớn với noi-dung | bỏ |
| social-media-skills: `hashtag-strategy`, `tiktok-growth`, `instagram-growth`, `threads-growth`, `cross-platform-repurposing` | https://github.com/social-media-skills/skills (commit f28cef2) | MIT | Tăng trưởng từng nền tảng, hashtag, đăng chéo | Trùng `nen-tang/` và `viral/`; gắn WoopSocial | bỏ |
| Faceless hook skill, Nate Herk growth pack | không có repo | không rõ | Nguyên tắc hook từ transcript | Không có mã để đọc | bỏ |

---

## 6. `bien-kich` (kịch bản, giọng Việt)

**Đang có:** ugc-factory (khung và 4 style), video, video-spec-sheet, kich-ban-gon, lipsync-prompt-rules, `humanizer`, `loi-noi-viet` (ElevenLabs v3, long input).
**Thiếu:** cập nhật theo tài liệu ElevenLabs mới (model `eleven_v4`, `language_code`, chuẩn hóa số); chưa có skill riêng về văn phong tiếng Việt ngoài `loi-noi-viet` (không tìm được skill công khai nào đáng dùng).

| Skill | Nguồn / repo | Giấy phép | Bổ sung gì | Rủi ro | Đề xuất |
|---|---|---|---|---|---|
| ElevenLabs `text-to-speech` (và `references/voice-settings.md`) | https://github.com/elevenlabs/skills (commit 6be8ff2) | MIT | `eleven_v4` là mặc định mới (90+ ngôn ngữ, audio tag), `eleven_v3` thành thế hệ trước; `language_code` để ép phát âm; `apply_text_normalization` cho số, ngày, tiền; cài đặt giọng | Giọng đã duyệt trong `giong-doc.md` là v3: chỉ thử v4 trên 2 câu mẫu và để anh nghe trước khi đổi; tốn tiền theo lượt | trích một phần |
| vietnormalizer | https://github.com/nghimestudio/vietnormalizer | MIT | Chuẩn hóa số và đơn vị trước TTS | Anh đã skip (đọc "kids" thành "kít") | bỏ |
| vietnamese-writer (saodonga/skillcodex) và các skill văn phong tiếng Việt khác | https://github.com/saodonga/skillcodex | không có giấy phép | Viết tiếng Việt tự nhiên | Không có giấy phép, 0 sao; `loi-noi-viet` + `humanizer` đã sát nhu cầu hơn | bỏ |
| HeyGen skills, sync.so MCP | heygen-com/skills, synchronicity-labs/mcp-server | MIT | Avatar, lồng tiếng giữ khẩu hình | Trả phí; chỉ cho cảnh quay người thật | bỏ |

---

## 7. `san-xuat-hinh` (hình, clip, nhạc)

**Đang có:** flow-browser + flow-worker, Higgsfield API client, higgsfield-product-photoshoot (đã có phần prompt ảnh của OSide và cast sheet của Novoads trong `references/photoshoot/`), talking-head-analyzer, nhạc mới qua ElevenLabs music.
**Thiếu:** hướng dẫn dựng bản nhạc theo đoạn khớp đường năng lượng mà `dung` cần (hook mạnh, giữa êm, CTA lên).

| Skill | Nguồn / repo | Giấy phép | Bổ sung gì | Rủi ro | Đề xuất |
|---|---|---|---|---|---|
| ElevenLabs `music` | https://github.com/elevenlabs/skills (commit 6be8ff2) | MIT | Composition plan (đặt từng đoạn: độ dài, phong cách, năng lượng), "video to music" (nhạc theo video), giới hạn của model (không nhắc tên nghệ sĩ) | Tốn tiền theo lượt, báo giá ở Cổng 2 như hiện nay | trích một phần |
| Higgsfield `soul-id` | https://github.com/higgsfield-ai/skills | MIT | Huấn luyện nhân vật dùng lại | Tốn credit huấn luyện; KOL đã giữ mặt bằng bible + SFace trên Flow | bỏ |
| Veo 3 prompt framework | https://github.com/mysteriousmagexx/Veo-3-Meta-Framework | không có giấy phép | Cách viết prompt Veo | Không có giấy phép; quy tắc story logic của `kol-run` đã cụ thể hơn | bỏ |
| meta-ads-generator, product-shots, Tastebud image skills | xem `<memo>\thu-vien.md` | không giấy phép / MIT / không rõ | Ảnh quảng cáo | Cần key ảnh trả phí hoặc anh đã skip | bỏ |

---

## Nhật ký vet (02/12/2026)

Mỗi repo được clone nông (`git -c core.longpaths=true clone --depth 1`) vào thư mục tạm ngoài repo, đọc mọi SKILL.md, tìm trong script các lệnh gọi mạng (requests, urllib, fetch, curl, http), cài gói (pip, npm, npx), ghi settings/hook và lời quảng cáo, kiểm giấy phép, rồi xóa thư mục tạm. Không chạy script nào.

| Repo | Commit | Giấy phép | Kết quả |
|---|---|---|---|
| kajisho5/qc-skill | df73a07 | MIT | An toàn: chỉ thư viện chuẩn + ffmpeg/ffprobe, không gọi mạng, không ghi settings |
| kajisho5/ffmpeg-skill (clone thưa: SKILL.md, scripts, references) | e710a9a | MIT | An toàn cho `check.py`, `look.py`: chỉ ffmpeg cục bộ, từ chối URL; `_common/asr.py` chỉ in hướng dẫn cài engine nhận dạng; `.claude/settings.json` của người bảo trì không chép |
| sawizzle/video-export-qa | 3f2f937 | MIT hoặc Apache-2.0 | An toàn: thư viện chuẩn, không mở kết nối mạng, đã thử trên Windows 11 |
| elevenlabs/skills | 6be8ff2 | MIT | Chỉ Markdown (script duy nhất là bộ eval của người bảo trì); gọi API ElevenLabs bằng key; `setup-api-key` hướng dẫn ghi key vào `.env` (không dùng) |
| blacktwist/social-media-skills | 4f85b07 | MIT | Chỉ Markdown; đường chính dùng công cụ BlackTwist (dịch vụ bán) |
| social-media-skills/skills | f28cef2 | MIT | Chỉ Markdown + script đóng gói; 100/106 skill gắn WoopSocial |
| dgalarza/agent-skills (`skills/buffer`) | ce07994 | MIT | Gọi `api.buffer.com` bằng curl với `BUFFER_API_TOKEN`; giả User-Agent trình duyệt |
| gitroomhq/postiz-agent | b4f8a11 | AGPL-3.0 | SKILL.md yêu cầu `npm install -g postiz`; gọi `api.postiz.com`; MCP `mcp.postiz.com` |
| zernio-dev/zernio-api (trước là getlate-dev/late-api) | 5775be2 | MIT | Chỉ Markdown; dịch vụ trả phí, cần key |
| guyaga/claude-code-social-media-skill | 759d7a6 | MIT | curl tới `api.upload-post.com` với key; tự tìm key trong `.env` |
| Jakeschincariol/youtube-agent-skill | a2feb21 | MIT | Script Python chỉ thư viện chuẩn, không gọi mạng |

**Không vet (lý do):** Schedulala (2 sao, không đề xuất); Shopee Affiliate Open API (API chính hãng, không có skill để đọc; phải tự viết script); MediaPipe (đã có ghi chú vet trong hồ sơ ứng viên; cần thử App Control trước khi cài); saodonga/skillcodex và Veo-3-Meta-Framework (không có giấy phép nên không thể chép, không clone); Clip Drop, Ripping, Nate Herk, Faceless hook (không có repo công khai).

**Nguồn tìm web (02/12/2026):** danh mục skills.sh, tessl.io, claudemarketplaces.com và trang GitHub của từng repo ở trên; trang https://postiz.com/agent và https://getlate.dev/agents; khảo sát nhận dạng chữ tiếng Việt https://arxiv.org/html/2506.05061v1 (về độ chính xác dấu của Tesseract).
