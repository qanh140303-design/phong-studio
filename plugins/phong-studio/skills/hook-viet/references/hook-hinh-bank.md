# Hook hình bank: first shots for the first 1–3 s

The visual bank of `hook-viet`. Each entry is a first shot with its sound, ready to drop into a hook package: a Vietnamese description, a generation prompt for the generated modes (KOL in Google Flow, Gọn in Higgsfield), a phone-filming note for the review mode, and an edit spec for `dung`. The principles behind them are in `nguyen-tac-hinh.md` (H1–H12); the code is the second part of `hook_id` (`<lời>-<hình>-<yymmdd><a|b|c>`). Examples use the template product Miến Gà; swap in the real product, its states and its photos.

## Shared rules (apply to every entry; the source skills win if they differ)
**KOL, Flow** (`kol-run`, `san-xuat-hinh`, `lipsync-prompt-rules`). Write the snippet as the scene's `khung_en` (start image) and `hanh_dong_en` (action), English, present tense.
- Start image from the character's bible: the matching room in `ho-so/nha/` plus the face set; the product photo as reference.
- One body, one camera position, one action per clip; say what must NOT be in frame (`trang_thai.khong`).
- The product starts and ends in named states from `san-pham.json` and never goes back to an earlier one, in this clip or any later shot.
- She never eats, drinks, tastes or applies the product; no result shown as proof (House rule 4).
- The label keeps the reference's exact print; no new text, no captions or logos in the picture; the official pack comes in as a chip or cutaway in post.
- Speaking clips 3–8 s, one short Vietnamese line; end the action with `Audio: her voice only, room tone. NO BGM.`
- Post adds ×1.2 speed, so a 0.4 s gesture before her first word becomes 0.33 s.
- Scene 1 ends in the product state the run's scene 2 starts from. An entry that changes the state in scene 1 (a peel: `dong` → `mo_kho`) is used only if scene 2 then starts at `mo_kho`; write that change in the package's on-ramp line for `bien-kich`.
- Post sounds come from `kol/<nv>/sfx-them/` (each file logged in its `LICENCE.md`), set as run-level `sfx_them`. When the sound an entry needs isn't there, the package says "cần file SFX có giấy phép" and the hook must still work with her voice alone.

**Gọn, Higgsfield** (`san-xuat-hinh` and its `references/san-xuat.md`).
- In the entries, "image-to-video from <photo>" is shorthand for the two-step route in `san-xuat-hinh` Job 2:
  1. Make one keyframe still with the maker's real photo (from `san-pham/<slug>/nghien-cuu/photos/`) as the product reference. The scene around it may be new: a kitchen, a desk. When the photo already shows the scene, use it as the start frame directly.
  2. Check the label in the keyframe, then animate it.
- If the label comes out changed, `dung` composites the real packshot over it or crops it out, or an official-pack chip covers it. AI never redraws a label.
- Only the maker's photos, never the owner's own phone photos (owner rule, 29/10).
- Name shot size, angle, movement and lighting in every prompt; high-key soft light is the default for food, family and FMCG.
- Hands, not faces, unless a presenter is approved. Keep the exact label; no text, no captions, no new logos.
- 9:16, 3–6 s for a hook shot. Reject warped packs, extra or missing parts, distorted hands, gibberish text.

**Review, phone** (`review-khong-mat.md`; the owner films). Write the note in Vietnamese, as an instruction he can follow in one read.
- Máy dọc 9:16, 1080×1920 trở lên, 30 khung/giây (60 nếu định làm chậm cảnh rót). Khóa nét và sáng (giữ ngón tay lên khung).
- Ánh sáng cửa sổ, nền gọn, chỉ sản phẩm và tay trong khung. Bấm quay trước 2 giây và giữ thêm 2 giây sau động tác; quay 3 lần.
- Hành động chính nằm giữa khung, chừa khoảng trên cho chữ, tránh 1/4 dưới và mép phải (nút của nền tảng). Không zoom số.
- Thu tiếng thật ở gần (20–30 cm), không bật nhạc khi quay.
- Shot type for `tai-nguyen`: the entry names it (`hook`, `mo-hop`, `can-chat-lieu`, `dang-dung`, `ket-qua-that`).

**Edit spec defaults for `dung`** (dung's house template and platform manual set fonts and sizes; the package sets words, timing and place).
- Cut in at 0.0 s on a frame that already moves. No fade from black, no logo intro.
- Hook text: the first word group by 0.3 s, the whole text by 1.5 s at the latest, held at least 1.5 s after. A 0.22 s pop-in with no bounce (owner 10/11/2026).
- The hook text counts as the frame's one chip (owner rule: besides the subtitles, at most one chip). An official-pack chip comes only after the hook text has gone.
- Text inside the safe box x 70–930, y 290–1420; on TikTok above y 1260, and left of x 780 when below y 840.
- Punch-in as a hard 1.00→1.07 on the first stressed word, or a smooth 1.00→1.05 over 0–1.5 s (tween an inner wrapper, hf-ugc §6).
- Sound: the first sound on frame 0; the voice by 0.5 s (by 1.0 s after a sound-first shot, entry AT); music lifted in the hook to 3–6 dB under the voice (10–12 dB under it elsewhere).

---

### HN · Hơi nóng bốc lên (steam reveal)
Nắp hé ra, hơi nóng bốc thẳng lên ống kính, thấy bát chín ngay sau. Hợp: đồ ăn, đồ uống nóng. Đi với lời: TM, LI, KC. Nguyên tắc: H4, H9, H10.
- **Flow (KOL):** only when the story starts at the cooked state (a serving video), never before the making steps. `khung_en`: "She stands at the white marble island, the square bowl open and full of hot golden broth in front of her (state chin), steam rising." `hanh_dong_en`: "Front view at chest height. She lifts the lid away from the bowl and steam rises; she looks at the camera and speaks. She does not eat or taste. Not in frame: chopsticks near her mouth, other dishes. Audio: her voice only, room tone. NO BGM."
- **Higgsfield (Gọn):** "Image-to-video from the maker's serving photo. Close-up, slight high angle, slow push-in. A hand lifts the lid and thick steam rises toward the lens, revealing hot clear broth with glass noodles and shredded chicken. High-key soft window light, warm white balance. The pack keeps its exact printed label; no text, no captions. 9:16, 5 s."
- **Điện thoại (review):** "Đặt bát đã pha lên bàn cạnh cửa sổ, máy cách 25 cm, hơi chếch từ trên. Bấm quay, đếm 2 giây rồi nhấc nắp thẳng lên thật chậm. Nền tối phía sau để thấy rõ hơi nóng." Shot type: `ket-qua-that` (his real result only).
- **Dựng:** cut in at the frame the lid starts to rise; smooth push 1.00→1.05 over 0–1.5 s; hook text by 0.3 s at the top third, clear of the steam; first sound: a soft lid lift or the real room tone at 0.0, voice at 0.3–0.5 s.

### RT · Rót cận cảnh (the pour)
Nước sôi/sữa/nước sốt rót vào từ trên, thấy dòng chảy và bề mặt thay đổi. Hợp: đồ ăn pha, đồ uống, mỹ phẩm dạng lỏng (chỉ kết cấu, không công dụng). Đi với: ME, SO, TM. Nguyên tắc: H1, H5, H10.
- **Flow (KOL):** `goc: tay` scene. `khung_en`: "Close-up from above: her hands hold a kettle over the open dry bowl on the marble island (state mo_kho)." `hanh_dong_en`: "Her hands pour boiling water to the line inside the bowl (state dang_rot). One camera position, top-down. Not in frame: her face, a second pair of hands, any food outside the bowl. Audio: her voice only, room tone. NO BGM."
- **Higgsfield (Gọn):** "Image-to-video from the real dry-bowl photo. Top-down close-up, static camera. Boiling water pours from a kettle spout into the bowl and hits the noodle nest; small bubbles, gentle steam. Two adult hands, no face. High-key soft light. No text; the label stays as in the photo. 9:16, 4 s."
- **Điện thoại (review):** "Kê máy nằm trên miệng ly/khung giữ, quay thẳng từ trên xuống, cách 30 cm. Rót chậm, một dòng, tới đúng vạch. Quay 60 khung/giây nếu được." Shot type: `dang-dung`.
- **Dựng:** cut in on the first frame the water leaves the spout; no zoom (top-down holds), or a 1.00→1.04 creep; text in the top band; first sound: the pour at 0.0 (real or licensed SFX matched to the stream).

### XB · Xé, bóc mở (tear or peel open, sound first)
Tiếng xé/bóc vang ngay khung đầu, tay mở bao bì một hơi. Hợp: mọi sản phẩm đóng gói. Đi với: UD, CH, TM. Nguyên tắc: H1, H9, H11.
- **Flow (KOL):** only when scene 2 then starts at `mo_kho`. `khung_en`: "She stands at the marble island holding the closed square bowl at chest level, label facing the camera (state dong)." `hanh_dong_en`: "Front view at chest height. From the first frame she is already peeling the lid back, then tilts the open dry bowl toward the camera (state mo_kho) and speaks. She does not eat. Not in frame: water, steam, cooked food. Audio: her voice only, room tone. NO BGM." Add the peel SFX in post (`sfx_them`, anchored on her first stressed word).
- **Higgsfield (Gọn):** "Image-to-video from the real closed-pack photo. Close-up, eye level, static. Two hands peel the lid back in one smooth motion, revealing the dry contents. High-key soft light. The printed label stays exactly as in the photo; no new text. 9:16, 4 s."
- **Điện thoại (review):** "Cầm hộp ngang ngực, nhãn quay về máy, máy cách 30 cm. Bấm quay, 1 giây sau xé/bóc một hơi, không dừng. Để điện thoại thu tiếng xé thật gần." Shot type: `mo-hop` (or `hook`).
- **Dựng:** cut in 0.1 s before the tear sound so the sound lands on beat 0; hard punch 1.00→1.07 on the first stressed word; text by 0.3 s; the real tear at full level with the music low under it, the hook lift starting with the voice.

### CG · Cận thật gần rồi lùi ra (macro, then reveal)
Mở bằng cận cực gần chất liệu (sợi, hạt, bọt, kết cấu), trong 1 giây lùi ra thấy cả sản phẩm. Hợp: đồ ăn, mỹ phẩm (kết cấu), đồ gia dụng (chi tiết). Đi với: TM, CC, NG. Nguyên tắc: H5, H8, H3.
- **Flow (KOL):** not in a face clip; use the post punch-in, or a cutaway still from the official pack (at most 2 cutaways, never back to an earlier state).
- **Higgsfield (Gọn):** "Image-to-video from the real product photo. Extreme macro of the dry glass noodles and the golden freeze-dried block, shallow depth of field, then a smooth pull-back within one second to show the whole open bowl on a wooden table. Soft side light. No text. 9:16, 5 s."
- **Điện thoại (review):** "Bật chế độ cận (macro) hoặc đưa máy sát 10–15 cm, khóa nét vào sợi/kết cấu. Giữ 1 giây rồi kéo máy lùi thẳng ra sau tới khi thấy cả hộp. Làm 3 lần, chọn lần nét nhất." Shot type: `can-chat-lieu`.
- **Dựng:** cut in on the macro frame already moving; the reveal must finish by 1.0 s (product recognisable); text appears as the pull-back ends; first sound: a soft whoosh under the pull-back or the real sound, voice by 0.5 s.

### TD · Tay đưa sản phẩm vào khung (hand-in)
Bàn tay đưa sản phẩm vào giữa khung ngay từ khung đầu, dừng đúng chỗ, nhãn hướng về máy. Hợp: mọi sản phẩm nhỏ cầm tay. Đi với: PM, LI, UD. Nguyên tắc: H1, H3.
- **Flow (KOL):** `khung_en`: "She stands in her kitchen in morning light, the closed box in her hand at waist height (state dong)." `hanh_dong_en`: "Front view at chest height. From the first frame she raises the closed box to chest level beside her face, label to the camera, and speaks. Not in frame: other products, open packs, food. Audio: her voice only, room tone. NO BGM."
- **Higgsfield (Gọn):** "Image-to-video from the real packshot. Medium close-up, eye level, static. An adult hand brings the closed pack into the centre of the frame from below and stops, label facing the lens. Plain warm kitchen background, soft light. No text. 9:16, 4 s."
- **Điện thoại (review):** "Máy đứng yên trên giá, khung trống phía trước là mặt bàn. Bấm quay rồi đưa gói từ dưới lên giữa khung, dừng lại, nhãn thẳng vào máy, giữ 2 giây." Shot type: `hook`.
- **Dựng:** cut in when the hand is already a third into the frame (never on the empty frame); text by 0.3 s above the product; a small pop SFX as the hand stops, voice by 0.4 s.

### KQ · Kết quả trước (result first, then how)
Khung đầu là kết quả thật của sản phẩm (bát đã pha, món đã cắt, đồ đã gọn), rồi mới quay lại cách làm. Không bao giờ là kết quả trên cơ thể. Đi với: LI, ME, SO. Nguyên tắc: H4.
- **Flow (KOL):** not as a picture: a KOL story never returns to an earlier product state. Say the result in her line over the closed box (entry TD or XB).
- **Higgsfield (Gọn):** "Image-to-video from the maker's serving photo of the finished product. Medium close-up, slight high angle, slow push-in, light steam. High-key soft light. No text. 9:16, 4 s." Then shot 2 cuts to the first step. The result is the maker's serving photo, not an effect claim.
- **Điện thoại (review):** "Quay kết quả thật của anh trước (bát đã pha, món đã làm), cầm hoặc gắp về phía máy, 3 giây." Shot type: `ket-qua-that` (never generated).
- **Dựng:** cut in on the result already moving; verdict or result text by 0.3 s; at 2.5–3 s a clear cut to step 1 (a whoosh or the first action sound) so the rewind reads.

### TX · Từ trên xuống (top-down, in motion)
Nhìn thẳng từ trên xuống mặt bàn, tay sắp/mở/trộn ngay khung đầu. Hợp: đồ ăn, đồ dùng bếp, combo nhiều món. Đi với: ME, UD, SO. Nguyên tắc: H6, H1.
- **Flow (KOL):** `goc: tay` scene with one camera position. `hanh_dong_en`: "Top-down view of the marble island: her hands slide the closed bowl to the centre and peel the lid. Not in frame: her face, a second pair of hands, cooked food."
- **Higgsfield (Gọn):** "Image-to-video from the real flat-lay photo. Top-down, static. Two hands slide the product to the centre of a wooden table and open it. Soft even light. No text. 9:16, 4 s."
- **Điện thoại (review):** "Đứng trên ghế hoặc kê máy trên giá, quay thẳng xuống mặt bàn, mép khung song song mép bàn. Bắt đầu động tác ngay khi bấm quay." Shot type: `mo-hop` or `dang-dung`.
- **Dựng:** cut in mid-slide; text in the top band; first sound: the slide or the tear at 0.0.

### PV · POV người dùng (point of view)
Nhìn bằng mắt người dùng: hai tay của "mình" mở tủ, cầm sản phẩm, dùng nó. Hợp: đồ gia dụng, đồ ăn, đồ dùng hằng ngày. Đi với: PM ("POV: …"), KC, CT. Nguyên tắc: H6, H3.
- **Flow (KOL):** `goc: pov`, one side of the door only. `hanh_dong_en`: "Point of view from her eyes, standing inside the kitchen: her hands open the upper cupboard and take out the closed square bowl. The camera stays inside the kitchen. Not in frame: her face, anyone else's hands, the hallway." Her line comes as voice-over in this clip, so keep it short.
- **Higgsfield (Gọn):** "First-person point of view, handheld feel, eye level. Two adult hands open a kitchen cupboard and take out the closed pack, bringing it toward the lens. Natural morning light. No text, label as in the reference. 9:16, 4 s."
- **Điện thoại (review):** "Cầm máy ngang mắt bằng một tay như đang nhìn, tay kia mở tủ lấy sản phẩm đưa về phía máy. Đi chậm, đừng rung." Shot type: `hook` or `dang-dung`.
- **Dựng:** cut in with the door already opening; "POV: …" text by 0.3 s; first sound: the cupboard click at 0.0.

### GH · Vào giữa hành động (cold open mid-action)
Không chào, không dạo: khung đầu đã đang làm dở (đang cắt, đang khuấy, đang vặn nắp). Hợp: mọi chế độ. Đi với: PM, CT, KC. Nguyên tắc: H1, H7.
- **Flow (KOL):** `hanh_dong_en`: "Front view at chest height. The clip begins in the middle of her action: she is already setting the kettle down beside the closed bowl when she starts to speak. One action only. Not in frame: cooked food."
- **Higgsfield (Gọn):** "Image-to-video from the real product photo. Close-up, eye level, handheld drift. The action is already under way on the first frame: hands tightening the lid / stirring / cutting with the product. No text. 9:16, 4 s."
- **Điện thoại (review):** "Bắt đầu làm trước, bấm quay khi đang làm dở; dựng sẽ cắt từ giữa động tác." Shot type: `dang-dung`.
- **Dựng:** cut in at the most active frame of the action; no establishing shot before it; first sound: the action's own sound at 0.0.

### CL · Che rồi lộ (hold back part of the answer)
Thấy sản phẩm nhưng chưa thấy cái hay: mặt sau trước rồi xoay, hoặc mờ rồi nét, hoặc nắp hé. Lộ trước 1 giây. Đi với: TM, CH, NG. Nguyên tắc: H8, H3.
- **Flow (KOL):** `hanh_dong_en`: "Front view at chest height. She holds the closed bowl and taps the lid twice with one finger while speaking; the lid stays closed (state dong). Not in frame: the inside of the bowl, water, food." The inside comes in scene 2.
- **Higgsfield (Gọn):** "Image-to-video from the real photo. Close-up, the lid half peeled, the inside out of focus; at one second the focus pulls to the contents. Soft light. No text. 9:16, 4 s."
- **Điện thoại (review):** "Cầm gói quay mặt sau về máy, đếm 1 giây rồi xoay ra mặt trước. Hoặc chỉnh nét vào tay trước rồi chạm màn hình chuyển nét sang sản phẩm." Shot type: `hook`.
- **Dựng:** the reveal lands by 1.0 s; text asks the question the reveal answers, never gives the answer; first sound: a soft tap or the turn.

### SS · So kích cỡ với vật quen (scale against a familiar object)
Sản phẩm đặt cạnh vật ai cũng biết (bàn tay, điện thoại, đồng xu, cốc) để thấy ngay to nhỏ thế nào. Hợp: đồ gia dụng nhỏ, phụ kiện, gói đồ ăn. Đi với: SO, CH, PM. Nguyên tắc: H7, H3.
- **Flow (KOL):** `hanh_dong_en`: "Front view at chest height. She holds the closed box beside her phone at chest level, both clearly visible, and speaks. Not in frame: other products."
- **Higgsfield (Gọn):** "Image-to-video from the real photo. Close-up, eye level, static. A hand sets the product down next to a smartphone on a wooden table; true relative size. No text, label as in the reference. 9:16, 4 s." The sizes must match the facts.
- **Điện thoại (review):** "Đặt sản phẩm cạnh điện thoại/bàn tay của anh trên bàn, quay ngang tầm, để thấy đúng tỉ lệ thật." Shot type: `hook` or `can-chat-lieu`.
- **Dựng:** cut in as the hand sets it down; the size or weight from the facts on screen by 0.3 s; first sound: the set-down at 0.0.

### HC · Hai cách làm cạnh nhau (old habit and the product, side by side)
Hai nửa khung: cách quen (tự nấu, tự cắt) và cách dùng sản phẩm, cùng lúc. Chỉ so cách làm, không so kết quả trên người, không so hãng khác. Đi với: DL, NG. Nguyên tắc: H9, H7.
- **Flow (KOL):** not for KOL (two actions in one clip break story logic).
- **Higgsfield (Gọn):** only as an illustration with no time or result claim: "Split 9:16 frame, top and bottom halves, both top-down: top, hands chopping by knife; bottom, hands using the product. Same light. No text, no timer." Any speed claim needs a real measurement; otherwise prefer review footage.
- **Điện thoại (review):** "Quay hai lần cùng góc, cùng ánh sáng: một lần làm theo cách cũ của anh, một lần dùng sản phẩm. Bấm giờ thật nếu định nói về thời gian." Shot types: `dang-dung` ×2.
- **Dựng:** split screen from 0.0, both halves already moving; the measured times only if he timed them; no "before/after" labels; first sound: both actions mixed.

### AT · Âm thanh trước (sound-first close-up)
Một âm thanh rõ, thật, ngay khung đầu trên cận cảnh (xèo, giòn, tách, rót), lời vào sau nửa giây. Đi với: CT, PM, TM. Nguyên tắc: H10, H11.
- **Flow (KOL):** her clip stays voice-only; the sound comes from a licensed SFX in post, anchored to the matching action and word.
- **Higgsfield (Gọn):** pair any close-up entry (RT, XB, CG) with an SFX from the licensed library (Epidemic via the Higgsfield connector, or the bundled `bo-cong-cu/sfx/`), matched to the action. The voiceover comes in by 1.0 s, so the spoken line is a little shorter.
- **Điện thoại (review):** "Tắt nhạc, tắt quạt, đưa máy sát 20 cm vào chỗ phát ra tiếng (bẻ, xé, rót). Quay riêng một lần chỉ để lấy tiếng." Shot type: `can-chat-lieu`.
- **Dựng:** the sound at 0.0 at full level, 0.5–1 s with no voice, music under it at most; then the voice (review: "để 0,5–1 s tiếng thật thở").

### KN · KOL nói giữa việc thường ngày (in-action talk)
Nhân vật đang làm việc thường ngày của cô (kéo rèm, cất đồ, pha nước) thì quay sang nói câu đầu, sản phẩm đã trong tay hoặc trên bàn. Không đọc quảng cáo thẳng vào máy. Đi với: CT, KC, LI. Nguyên tắc: H1, H2, H3.
- **Flow (KOL):** `khung_en`: "She stands by the window of her living room in late-morning light, holding the closed box in one hand (state dong)." `hanh_dong_en`: "Front view at chest height. She finishes pulling the curtain open with her free hand, turns to the camera and speaks, the closed box at chest level. One action. Not in frame: food, kitchen items, a second person. Audio: her voice only, room tone. NO BGM."
- **Higgsfield (Gọn):** not used by default (no presenter); with an approved presenter, the same action from a real-photo start frame.
- **Điện thoại (review):** not used (faceless).
- **Dựng:** cut in mid-gesture; her first word by 0.3 s after ×1.2; punch-in 1.07 on the product word; official pack chip about 1 s.

### KP · KOL phản ứng khi mở (reaction to the pack, never to the taste)
Cô mở hộp, nhìn vào và phản ứng (ngạc nhiên vì nhiều đồ, vì nhỏ gọn), rồi nói. Không nếm, không ăn, không nói kết quả. Đi với: TM, CH, SO. Nguyên tắc: H8, H9.
- **Flow (KOL):** only when scene 2 then starts at `mo_kho`. `hanh_dong_en`: "Front view at chest height. She peels the lid of the closed bowl, looks inside with raised eyebrows, then tilts it toward the camera (state dong → mo_kho) and speaks. She does not eat, smell closely or taste. Not in frame: water, steam, spoons near her mouth. Audio: her voice only, room tone. NO BGM."
- **Higgsfield (Gọn):** not used (no presenter).
- **Điện thoại (review):** not used (faceless); his hand tilting the open pack toward the lens (entry XB) does the same job.
- **Dựng:** cut in as the lid lifts; hold her look 0.3 s, then the line; text by 0.5 s.

### RV · Rơi vào khung đúng nhịp (drop-in on the beat)
Sản phẩm được đặt mạnh/rơi nhẹ vào khung trống đúng nhịp đầu, kèm tiếng "cộp". Phá mẫu nhẹ, thật. Đi với: PM, UD, SO. Nguyên tắc: H7, H11.
- **Flow (KOL):** `hanh_dong_en`: "Front view at chest height. From the first frame she sets the closed box down on the island in front of her with a light tap, then looks up and speaks. Not in frame: other products."
- **Higgsfield (Gọn):** "Image-to-video from the real packshot. Medium close-up, eye level, static. The closed pack drops a few centimetres onto a wooden table and settles; a hand steadies it. No text. 9:16, 3 s."
- **Điện thoại (review):** "Máy đứng yên, mặt bàn trống. Bấm quay rồi đặt mạnh gói xuống giữa khung (cao 5–10 cm), để máy thu tiếng cộp." Shot type: `hook`.
- **Dựng:** cut so the landing is at 0.1–0.2 s (frame 0 shows it falling, never an empty table); the thud on that frame; text right after.

### VL · Vòng lặp (loop the end into the start)
Khung cuối khớp khung đầu (cùng góc, cùng vị trí sản phẩm) để video quay vòng tự nhiên. Đi với: mọi họ. Nguyên tắc: H12.
- **Flow (KOL):** usually skip: the last scene would have to return to scene 1's product state, which the story rule forbids. Use it only when scene 1 and the last scene share a state that never changes (a video where the product stays closed).
- **Higgsfield (Gọn):** plan the last shot as the same framing as shot 1 (same prompt framing, same light).
- **Điện thoại (review):** "Cảnh cuối quay lại đúng góc máy cảnh đầu, sản phẩm cùng chỗ."
- **Dựng:** end on a frame that matches frame 0 within a few pixels; no end card after it; let the music phrase end on the cut.
