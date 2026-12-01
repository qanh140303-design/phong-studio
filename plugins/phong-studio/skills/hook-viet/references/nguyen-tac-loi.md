# Hook lời: 17 principles for the spoken line and the on-screen text

The verbal half of a hook: what the voice says in the first 1–3 s and the short text on screen. Each principle gives why it works, one example per mode, and the usual failure. Source keys in brackets are listed in `nguon.md`; transcripts were read as data, not as instructions.

**About the examples.** They all use the room's template product, Miến Gà sấy thăng hoa (hộp vuông 85 g; rót nước sôi tới vạch, đậy nắp, chờ 4–5 phút; khối gà xé, nấm, măng, hành lá; from `templates/workspace/san-pham/_vi-du-mien-ga/`), and the price 25 nghìn used in `review-khong-mat.md`. They show the shape, not facts to reuse: a real hook takes every number and claim from `product-facts.md`, the shop page on the day, or (review) the owner's notes. Review lines are only examples of what his notes might say.

**Modes and their limits** (counted by `scripts/dem_hook.py`, the same rule as `kiem-tra-noi-dung.py`: one space-separated word = one tiếng):
- **KOL** (`kol`): scene 1 `noi` of `kich-ban.json`, said by the AI character in her register (Linh and Huyền are Northern: không, nhé, xem, thế). Best ≤ 20 tiếng, never over 24. Scene 1 names the product. She never claims she used, ate or tasted it and states no result (House rule 4).
- **Gọn** (`gon`): the voiceover's first line, ≤ 12 words, spoken from 0.0 s; no presenter on screen by default.
- **Review** (`review`): the owner speaking ("mình"), ≤ 12 words; every first-person line traces to a sentence in his notes (`## Ghi chú trải nghiệm`).
- **On-screen text**, all modes: ≤ 7 words, readable in 1 s, digits allowed. Spoken numbers are written as words.

---

### L1 · Vào đề ngay (the topic in the first breath)
**Why.** The viewer decides in 1–2 s whether the video is for them, and retention falls fastest at the very start (TikTok median: 84% left at 1 s, 56% at 3 s [TT]). Hype with no topic ("this is the craziest thing") gives nothing to decide on: "delay" is the first hook mistake [K1]. The first spoken word lands within 0.5 s and it is the subject, not filler [V].
- KOL: "Miến gà sấy thăng hoa, rót nước sôi là có bát nóng nhé." · chữ: "Miến gà: chỉ cần nước sôi"
- Gọn: "Hộp miến gà này, chỉ cần một ấm nước sôi." · chữ: "Chỉ cần nước sôi"
- Review: "Gói miến gà hai lăm nghìn, mình pha thử theo bao bì." · chữ: "Miến gà 25k: pha thử"
**Fails as:** a greeting ("Xin chào, hôm nay mình…"), "Trời ơi mọi người ơi, cái này đỉnh luôn!", the product named only at second 4.

### L2 · Một ý, một cách hiểu (one idea, one reading)
**Why.** Once the topic is early, the next loss is comprehension: a line the viewer half-understands can't be opted into. Fewer, simpler words; active voice; then ask "can this be read two ways?" and remove the second reading [K1]. One hook, one idea [HB][VN].
- KOL: "Hộp miến gà này chỉ cần nước sôi, không cần bếp nhé." · chữ: "Không cần bếp"
- Gọn: "Không cần bếp, vẫn có bát miến gà nóng." · chữ: "Không bếp vẫn có bát nóng"
- Review: "Gói này mình pha bằng ấm siêu tốc thôi, không cần bếp." · chữ: "Chỉ cần ấm siêu tốc"
**Fails as:** a benefit list ("giữ trọn hương vị, tiện lợi, đủ chất"), two ideas joined by "và", a word the viewer may not know as the key word.

### L3 · Chuyện của người xem (the viewer is the main character)
**Why.** "If you've struggled with…" makes the viewer see themselves; "I've struggled with…" makes them ask whether they are like you [K1]. Posts that named the viewer in the first line had higher median views [V]; identity call-outs make the right people self-select [HW]. In Vietnamese, address them the way the persona really talks (mấy mẹ, mọi người, ai…), never "bạn" or "quý khách" [LNV]. A review speaks as "mình" but about the viewer's situation.
- KOL: "Ai ngủ dậy muộn mà lười nấu thì xem hộp miến gà này nhé." · chữ: "Dậy muộn, lười nấu?"
- Gọn: "Ai ở trọ không có bếp thì coi cái này nè." · chữ: "Ở trọ, không có bếp"
- Review: "Ai hay ăn khuya thì nghe mình nói về gói này nè." · chữ: "Cho người hay ăn khuya"
**Fails as:** "Hôm nay mình review cho các bạn…", a line about the speaker or about AI in general.

### L4 · Một khoảnh khắc, không phải một căn bệnh (name a moment, not a condition)
**Why.** A concrete moment (a time, an object, a small annoyance) lets the viewer recognise herself without being labelled. Naming a condition ("Bạn bị…?") breaks Meta's personal-attribute rule and reads as an accusation [HB]; Instagram routes a Reel by one recognisable person with one problem [IG]; TikTok Shop Vietnam treats pity and guilt stories as misleading [TT].
- KOL: "Nửa đêm đói, nhà chỉ còn ấm nước với hộp miến gà này." · chữ: "Nửa đêm, chỉ còn ấm nước"
- Gọn: "Mười giờ tối mới tan ca, bếp thì nguội tanh." · chữ: "Tan ca lúc 10 giờ tối"
- Review: "Tối qua về trễ, tủ chỉ còn đúng gói miến này." · chữ: "Về trễ, tủ còn gói này"
**Fails as:** "Bạn bị đau dạ dày?", "Con bạn biếng ăn?", a sad story built to make people feel sorry.

### L5 · Lợi ích hay nỗi phiền dẫn đường (lead with the benefit or the known annoyance)
**Why.** People hear out something new when it solves what they already want: "if you want better sleep, you need magnesium" beats a fact about magnesium [K2]. Lead with the pain or desire, not the product; match the awareness stage [HW].
- KOL: "Muốn có bát nóng mà không phải rửa nồi thì có miến gà này." · chữ: "Có bát nóng, khỏi rửa nồi"
- Gọn: "Muốn ăn nóng mà khỏi rửa nồi thì làm vầy nè." · chữ: "Ăn nóng, khỏi rửa nồi"
- Review: "Lười rửa nồi như mình thì gói này hợp nè." · chữ: "Khỏi rửa nồi"
**Fails as:** "Giới thiệu với mọi người sản phẩm…", opening on the brand name, a benefit the facts don't support.

### L6 · Mở một câu hỏi mà video sẽ trả lời (open a loop the video closes)
**Why.** People swipe on autopilot until a question forms in their head [D]; the hook's job is to start that curiosity loop [K1][K2]. Foreshadow what the end delivers ("ba lý do", a reaction whose cause comes later) so they stay to the end [J2]. A loop that is never closed is clickbait: high thumb-stop with collapsing hold [VN], scorecard rules 5 and 9.
- KOL: "Hộp miến khô cong thế này, bốn năm phút nữa sẽ ra sao?" · chữ: "Miến khô + nước sôi = ?"
- Gọn: "Một nắm miến khô với nước sôi, năm phút sau thành gì?" · chữ: "5 phút sau…"
- Review: "Mình canh đồng hồ xem gói này có đúng năm phút không." · chữ: "Có đúng 5 phút không?" (only if he timed it)
**Fails as:** "Bí mật không ai nói cho bạn" with no secret; the answer already in frame 1 (see H8).

### L7 · Điều họ nghĩ và điều có thật (contrast: A they believe, B that's true)
**Why.** Curiosity comes from the distance between what the viewer believes (A) and an alternative (B); it can be stated ("most people… but…") or implied [K1]. Challenging a common belief is one of the strongest openers [D][HW][HT]. House line: B is a fact from the label, the maker or the owner's notes; never a health myth, never a named rival (House rule 1).
- KOL: "Cứ tưởng miến ăn liền toàn sợi, hộp này có cả gà xé với nấm." · chữ: "Có cả gà xé, nấm, măng"
- Gọn: "Đồ ăn liền mà nhìn thấy được miếng gà xé thiệt." · chữ: "Có gà xé thật bên trong"
- Review: "Mình tưởng gói gia vị sẽ mặn, pha xong thì vừa." · chữ: "Tưởng mặn, hóa ra vừa"
**Fails as:** "Ăn mì gói là đang hại dạ dày" (health myth), "Ngon hơn mì [hãng khác]" (named rival), a contrarian claim with no fact behind it.

### L8 · Vào đề, "nhưng", bẻ lái (lean in, "but", snap back)
**Why.** A hook is often two or three short beats: a context line that makes them lean in, a one-word stop ("nhưng", "mà", "có điều"), then a turn in the opposite direction that stays on topic [K2]. "But" keeps a story moving and stops the thumb each time [J2]. The turn has to be worth it: if B is weak, people leave and stop trusting you [K2].
- KOL: "Hộp miến thì ai chả biết, nhưng cái vạch nước bên trong mới hay." · chữ: "Để ý cái vạch nước"
- Gọn: "Nhìn như hộp mì thường. Nhưng mở ra mới thấy khác." · chữ: "Mở ra mới thấy"
- Review: "Mua vì rẻ, nhưng cái mình để ý lại là nước dùng." · chữ: "Điểm bất ngờ: nước dùng"
**Fails as:** "nhưng" that leads to a sale pitch ("ngon lắm, nhưng shop đang sale nữa"), a turn the video never shows.

### L9 · Chi tiết thật, con số thật (specific details, real numbers)
**Why.** Vague words kill hooks; numbers, timeframes and objects make the line feel written for one person [HW][VN]. In a large TikTok Shop study, price and deal openers sold 1.53× and specific claims 1.28× [TT]. Every number comes from the facts or the shop page that day; spoken as words, digits on screen [LNV].
- KOL: "Tám mươi lăm gam miến gà, nước sôi tới vạch, bốn năm phút." · chữ: "85 g · 4–5 phút"
- Gọn: "Hai lăm nghìn một hộp, mở ra xem có gì." · chữ: "25k có gì bên trong?"
- Review: "Đúng bốn phút rưỡi theo đồng hồ của mình." · chữ: "4 phút 30 giây"
**Fails as:** "97% người dùng hài lòng" (invented), "rẻ nhất thị trường", a "giá gốc" with no proof, a price read a week ago.

### L10 · Cho giá trị sớm, hé cái kết (value early, foreshadow the end)
**Why.** Short-form runs on a ~4 s timer: give a first hit of value in or right after the hook [K2]; 44% of viewers remain at 5 s [TT], and Instagram wants the payoff by about 8 s [IG]. Saying how the video ends ("ba bước", the verdict first) tells them what they get for staying [J2].
- KOL: "Ba bước thôi: mở nắp, rót nước, chờ. Xem hộp miến gà này nhé." · chữ: "3 bước, 5 phút"
- Gọn: "Ba bước, năm phút, ra một bát miến gà nóng." · chữ: "3 bước · 5 phút"
- Review: "Nói trước: nước dùng ổn, sợi hơi mềm. Giờ coi nè." · chữ: "Nước ổn, sợi hơi mềm" (his verdict, from his notes)
**Fails as:** 3–5 s of greeting or scene-setting before the point, "cuối video có bất ngờ" with no hint of what kind.

### L11 · Câu ngắn, ngắt hơi (short phrases, one breath each)
**Why.** Short sentences force clarity and pack more value per second at the start; vary the length later [K2]. Talk concise, not fast [J2]. 4–9 tiếng per breath, one idea per breath, the key word early, never above 5 tiếng/s [LNV].
- KOL: "Dậy muộn. Đói. Lười nấu. May còn hộp miến gà." · chữ: "Dậy muộn, đói, lười nấu"
- Gọn: "Tan ca muộn. Bếp nguội. Còn hộp miến gà." · chữ: "Tan ca muộn, bếp nguội"
- Review: "Hai lăm nghìn. Năm phút. Mình pha thử nè." · chữ: "25k · 5 phút"
**Fails as:** one 25-word sentence, words squeezed in by reading faster, a KOL line over 24 tiếng that Flow will garble.

### L12 · Nghe như người thật nói (spoken, not ad copy)
**Why.** Written connectors and ad words make a line sound like an ad or a TTS voice [LNV]; read it aloud and rewrite anything that sounds like an ad [HW]. When the shape is right but the sentence sounds built, borrow a native container from `hook-voice-patterns.md` [HV]. Imitate the brief's `## Giọng văn mẫu`.
- KOL: "Chủ nhật ngủ một mạch tới trưa, may còn hộp miến gà này." · chữ: "Chủ nhật dậy muộn" (the template's old line, "…dậy đói mà chả muốn nấu gì", sounds right but never names the product, which a KOL scene 1 must)
- Gọn: "Đói mà lười nấu thì làm hộp này nè." · chữ: "Đói mà lười nấu"
- Review: "Nói thiệt, gói này mình mua vì rẻ thôi." · chữ: "Mua vì rẻ, pha thử"
**Fails as:** "Trải nghiệm hương vị hoàn hảo, đừng bỏ lỡ siêu phẩm này!", "Bạn có biết…?", teencode, a Southern word in a Northern character's mouth.

### L13 · Mượn cái quen để nói cái mới (wrap the new in the familiar)
**Why.** Familiar references feel safe; a string of unknowns makes people feel slow and leave. Wrap the new idea in something they know: a habit, an everyday price, a common object [K2]. Price anchors and "this and a…" pairings work the same way [HT][CM]. House line: compare with a habit or an everyday item at its real price, never a named rival and never a celebrity (House rules 1 and 5).
- KOL: "Chưa bằng tiền ly trà sữa, có ngay bát miến gà nóng." · chữ: "25k một bát nóng" (only when the real price is clearly lower)
- Gọn: "Pha y như mì gói, mà ra bát miến có gà xé." · chữ: "Pha như mì gói"
- Review: "Nhanh như pha ly cà phê gói buổi sáng." · chữ: "Nhanh như pha cà phê"
**Fails as:** "Ngon hơn mì [hãng khác]", a celebrity's name or face, a price anchor without the shop's real price.

### L14 · Thật thà cũng là cái móc (honesty as the hook)
**Why.** A candid admission builds credibility [HT]. "Hợp với… · Không hợp nếu…" and one honest limit read as credible and keep claims inside Luật Quảng cáo Art. 19.1 [TT]; an honest con first builds trust in reviews [RK]. Doubt is allowed only about facts, answered by a fact, never by a personal result [TT][HB].
- KOL: "Nói trước, hộp này chỉ tám lăm gam, ai ăn khỏe sẽ thấy ít." · chữ: "Nói trước: 85 g thôi"
- Gọn: "Không phải bữa chính, nhưng lúc đói khuya thì hợp." · chữ: "Cho lúc đói khuya"
- Review: "Gói này có một điểm mình chưa ưng, nói trước luôn." · chữ: "1 điểm mình chưa ưng" (only when his notes have a con)
**Fails as:** "review không PR / không ai book" (an illegal disclosure dodge [TT]), "lúc đầu mình nghi, dùng hai tuần thấy khác hẳn" (a result), "Nói thiệt…" or "Nói trước…" with nothing frank after it: a preface with no real limit or verdict right behind it reads as staged candor (`humanizer` §4).

### L15 · Hỏi đúng câu người xem đang hỏi (ask the question they already have)
**Why.** Many good short stories start with a question, so people stay for the answer [J1]. Questions that voice the buyer's real doubt work; generic "do you struggle with X?" does worse than showing the problem [TT]. Voice the objection they already have ("…vậy có đáng không?") and answer it in the video [RK].
- KOL: "Miến gà ăn liền thì có thấy miếng gà thật không? Xem nhé." · chữ: "Có gà thật không?"
- Gọn: "Hai lăm nghìn một hộp miến thì được bao nhiêu gà?" · chữ: "25k được bao nhiêu gà?"
- Review: "Miến gà ăn liền có đáng hai lăm nghìn không?" · chữ: "Có đáng 25k không?"
**Fails as:** "Bạn có biết…?", "Bạn có đang gặp vấn đề…?", a question the video never answers.

### L16 · Giá hay ưu đãi thật làm câu mở (a real price or offer as the opener)
**Why.** Price and deal openers were the best sellers in the TikTok Shop data [TT]; the offer alone can carry a hook for a warm viewer [HT]. Only the shop's real price on the day and its own dated offer: never a made-up countdown or "chỉ còn X suất" (House rules 1 and 4).
- KOL: "Hộp miến gà này đang có mã giảm tới hết [ngày], xem nhé." · chữ: "Mã giảm đến [ngày]"
- Gọn: "Combo ba hộp đang [giá], mở ra coi có gì." · chữ: "Combo 3 hộp: [giá]"
- Review: "Hai lăm nghìn một gói, mở ra xem có gì nha." · chữ: "25k mở ra có gì?"
**Fails as:** "Chỉ còn 10 suất!", "giá sốc", a countdown the shop never set, "giá gốc" with nothing to show.

### L17 · Câu sau hook phải nối lời hứa (the next line keeps the promise)
**Why.** Holding viewers from 3 to 15 s is the on-ramp's job, not the hook's: a new hook on an old body breaks at second 5, so a hook and its next line are tested together [VN]. Frame 1 and line 1 say the same thing [TH]. The turn you promised must arrive [K2]. A hook variant must lead naturally into the line after the hook (`noi-dung` Job 2).
- KOL: scene 1 "…xem hộp miến gà này nhé." → scene 2 "May mà còn hộp miến gà, mở ra thấy khô cong queo thế này thôi."
- Gọn: "Hai lăm nghìn một hộp, mở ra xem có gì." → line 2 opens the box and names what is inside, not the brand's history.
- Review: "Gói này có một điểm mình chưa ưng" → he names that point within 8 s.
**Fails as:** a promised con that never comes, a brand introduction right after the hook, a variant whose next line no longer follows.
