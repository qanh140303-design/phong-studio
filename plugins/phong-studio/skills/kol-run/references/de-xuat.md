> **Adapted for phong-studio (2026-12-02)** from the studio's `workflow/kol/DE-XUAT.md` (27/11/2026), kept because its open owner questions still set the defaults for mass runs. Decided since: the character bible (01/12), ×1.2 speed (01/12), fix once (01/12), batch mode (02/12). The defaults below still apply until the owner answers: one credit approval per batch, a dropped line fixed with a cutaway plus the library voice, TikTok as the default platform, music asked at the gate.

# Quy trình KOL AI hàng loạt (27/11/2026)

> **Trạng thái (27/11/2026):** đã xây xong và chạy thử trên video Lotte.
> - Gõ `/kol linh <link sản phẩm>` (gửi nhiều link một lần được).
> - Hướng dẫn chi tiết: `the `kol-run` skill`. Công cụ: `${CLAUDE_PLUGIN_ROOT}/scripts/kol/kol.py`. Thẻ nhân vật: `kol/linh/`.
> - Trong lúc chờ owner trả lời các câu hỏi ở cuối file, quy trình chạy theo mặc định:
>   - duyệt credit một lần cho cả đợt
>   - câu bị AI bỏ thì tự sửa bằng cảnh chèn và giọng thư viện
>   - nền tảng mặc định là TikTok
>   - nhạc thì hỏi owner ở bước duyệt

Bản này dành cho owner đọc và chốt. Nó dựa trên video Lotte làm với nhân vật Linh ngày 27/11/2026. Lần đó:
- Từ lúc có prompt đến lúc có video TikTok mất khoảng 2 giờ.
- Phần dựng thật chỉ khoảng 20 phút. Thời gian còn lại là dò đường, như mở Chrome và tải file từ Flow.

## Ý tưởng
Mỗi nhân vật (ví dụ Linh) có một "thẻ nhân vật" và một ngách riêng. Owner chỉ gửi:

`/kol <tên nhân vật> <link sản phẩm> [link tiếp thị] [nền tảng]`

Claude chạy hết các bước và giao vào `results/`. Owner chỉ chạm vào 2 chỗ: duyệt kịch bản kèm số credit, và nghe video trước khi đăng.

## Thẻ nhân vật (làm một lần cho mỗi nhân vật)
Mỗi nhân vật có một thư mục `kol/<tên>/`. Linh có sẵn mọi thứ trừ phần nhạc nền.

| Mục | Linh (đã có) |
|---|---|
| Ngoại hình, đồ, bối cảnh (đoạn mô tả dán vào mọi prompt) | Mẹ 29 tuổi người Hà Nội, cardigan kem, căn hộ hướng Hồ Tây |
| Nhân vật trong Flow | "Linh" (nút + → Nhân vật) |
| Giọng | Giọng có sẵn của Flow (giọng Bắc). Khi cần sửa một câu: giọng thư viện ElevenLabs "Linh" (giọng Bắc, cao độ gần với giọng Flow) |
| Ngách | Đồ ăn uống, đồ dùng cho bé đi học, mẹ và bé |
| Trang đăng, giọng caption | Hương Chất Kids, xưng "Hương", gọi "mẹ" |
| Nhạc nền | Chưa có, cần owner chốt (xem câu hỏi 2) |

Nhân vật mới: tạo ảnh trong Flow bằng prompt mẫu, lưu thành Nhân vật trong Flow, chọn giọng, ghi ngách. Mất khoảng 20 phút cho mỗi nhân vật.

## Các bước cho mỗi sản phẩm
| # | Bước | Ai làm | Thời gian |
|---|---|---|---|
| 1 | Đọc trang nhà sản xuất, ghi các điều được nói và không được nói | Claude | 10–15 phút |
| 2 | Kịch bản 4 cảnh × 8 giây, mỗi cảnh tối đa khoảng 20 tiếng, qua humanizer và bản kiểm lời nói tiếng Việt, kèm prompt Flow | Claude | 10 phút |
| 3 | **Duyệt kịch bản và credit Flow** (khoảng 96–144 credit) | Owner | 2 phút (hoặc tự duyệt nếu nằm trong mức chi đã cho phép) |
| 4 | Tạo ảnh đầu (0 credit) và 4 clip trên Flow, nối cảnh, tải về | Claude, qua Chrome của owner | 30–40 phút |
| 5 | Tự kiểm tra: chuyển giọng nói thành chữ rồi so với kịch bản, xem khung hình, tìm chữ bị bỏ, chỗ quay đi chỗ khác, khoảng lặng | Claude | 5 phút |
| 6 | Dựng HyperFrames: cắt lặng, zoom che vết nối, thẻ gói thật, cảnh chèn và giọng thư viện cho câu bị mất, phụ đề, nhạc, kiểm tra nhạc | Claude | 15–20 phút |
| 7 | Xuất từng nền tảng (TikTok 2 file, Facebook 1 file) và chạy kiểm tra kỹ thuật | Claude | 10 phút |
| 8 | Giao `results/`, caption, mẹo đăng, sổ theo dõi, trang điện thoại | Claude | 5 phút |
| 9 | **Nghe video, thay [LINK], bật nhãn AI, đăng** | Owner | 3 phút |

**Từ lúc gửi link đến lúc có video trong results: khoảng 1 giờ 30 đến 2 giờ cho video đầu tiên.**
- Gửi nhiều link một lúc thì Flow vẫn phải làm lần lượt trên một Chrome. Trong lúc Flow làm video sau, Claude dựng video trước.
- Từ video thứ hai trở đi, mỗi video thêm khoảng 45–60 phút.
- Ví dụ 5 sản phẩm trong một lần chạy: khoảng 5 giờ.

## Bài học từ lần đầu (đã đưa vào quy trình)
- **Một clip chỉ nói một cảnh.** Clip gộp cảnh 3 và cảnh 4 đã bỏ mất "là lê với rễ cát cánh".
- **Chữ trên bao bì luôn bị AI vẽ méo.** Luôn có thẻ hoặc cảnh chèn ảnh gói chính hãng.
- **Flow không cho kéo dài video quá 15 giây.** Phải cắt thành Scene rồi mới kéo dài tiếp. Cách làm đã ghi vào ghi nhớ.
- **Giọng nói Flow phải được kiểm tra bằng máy.** Máy này chặn chương trình chuyển giọng nói thành chữ chạy tại chỗ (Whisper), nên dùng ElevenLabs Scribe.
- **Chrome chỉ điều khiển được từ phiên khởi động có bật Chrome.** Cửa sổ Chrome tự động bị Google chặn đăng nhập.
- **Nhạc phải được hạ âm lượng ngay trong làn tự động hóa (automation lane),** vì làn này ghi đè thông số âm lượng (data-volume). Khoảng nghỉ cần nâng nhạc lên thì đặt trực tiếp trên làn.

## Cần owner chốt trước khi xây
1. **Duyệt credit:** duyệt từng video, hay cho phép một mức chi cố định mỗi video (ví dụ tối đa 150 credit Flow) để Claude chạy luôn?
2. **Nhạc:** luật hiện tại là mỗi sản phẩm một bài mới. Làm hàng loạt thì đề xuất mỗi nhân vật có 2–3 bài riêng, xoay vòng.
3. **Nền tảng mặc định:** TikTok, Facebook, hay cả hai?
4. **Câu bị AI bỏ:** tự sửa bằng cảnh chèn và giọng thư viện (0 credit, như vị cam lần này), hay tạo lại clip trên Flow (khoảng 24 credit mỗi lần)?
5. **(Tùy chọn) Khóa ElevenLabs:** bật quyền `voices_write` thì Claude nhái được đúng giọng nhân vật, câu sửa sẽ giống giọng gốc hơn.

## Sẽ xây sau khi chốt
- Lệnh `/kol` (một skill điều phối).
- Thư mục `kol/linh/` (thẻ nhân vật).
- Các script dùng chung cho mọi nhân vật trong `${CLAUDE_PLUGIN_ROOT}/scripts/kol/`. Chúng lấy từ dự án Lotte lần này rồi làm thành bản tổng quát:
  - `build.py` và `prep_cut.py`: dựng và cắt video
  - `make_stems.py`: tách tiếng nói và tiếng nhạc để kiểm tra
  - bản kiểm tra lời nói
  - lệnh mẫu cho phiên Chrome làm việc với Flow
- Chạy thử 1 sản phẩm trước khi dùng thật.
