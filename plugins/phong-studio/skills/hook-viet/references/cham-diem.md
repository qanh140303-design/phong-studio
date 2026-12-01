# Chấm hook: the gates, the two scorecards and the match check

One hook = a spoken line + on-screen text + a first shot with its sound. It is judged in this order: **gates** (any fail = the hook is out, whatever its score), **Chấm lời** (/24), **Chấm hình** (/16), **Khớp lời–hình** (pass/fail). The room's teardown, options A/B/C and hook variants use the same cards, so a score means the same thing everywhere.

**Quick test before scoring** (the memo's "two silent questions", and Kallaway's topic clarity + on-target curiosity [FL][K1]): after the first 2 s, with and without sound, can a stranger answer *"Video này nói về cái gì?"* and *"Ở lại thì mình được gì?"* If not, the hook fails L1/L6 or H2 before any scoring.

## 1 · Gates (pass or out)
Each gate cites the House rule (`quy-tac-nha`) or owner rule behind it. These carry over the "rules on every hook" that used to close `hook-bank-vn.md`.

| # | Gate | Out when |
|---|---|---|
| G1 | Facts only | a number, claim, price, offer or ingredient about the product is not in the facts (`product-facts.md`, the shop page on the day, a KOL run's locked lines and `san-pham.json`, or the owner's notes in review); the product called "nhất / duy nhất / số một / 100% / tốt nhất", or anything "chữa", without the brand's legal proof (House rule 1). Scene-setting about the viewer's day ("mười giờ tối mới tan ca", "mỗi sáng") is not a product claim and may be made up, as long as it states no measured fact |
| G2 | No first-person results | the KOL or an AI voice says she used, ate, tasted or got a result; a review line in first person with no matching sentence in his notes; a duration of use, a feeling or a family reaction he never wrote; a number he measured said over anything but his own footage of that thing (House rule 4; `review-khong-mat.md` "Honesty" and hook formula 8) |
| G3 | No fake proof | a before/after, an AI "after" shot, an invented review, rating, sold count, screenshot or scarcity ("chỉ còn X suất"); a generated shot used where a real result is implied (House rule 4; owner pick rule) |
| G4 | Lengths | KOL spoken line > 24 tiếng; Gọn or review spoken hook > 12 words; on-screen text > 7 words; digits in a spoken line (`scripts/dem_hook.py`) |
| G5 | No condition-naming | the line names the viewer's condition or body ("Bạn bị…?", "Con bạn biếng ăn?"), or a regulated health or beauty effect (Meta personal-attribute rule, House rules 1–2) |
| G6 | No rival, no celebrity | another brand named or recognisably mocked; a real person's or celebrity's name, face or voice without consent on file (House rules 1, 5; owner rule on real people) |
| G7 | No label lines | an ad or AI label in the hook (owner decision 26/10: the owner adds them when posting) (House rules 3–4) |
| G8 | Story logic (picture) | KOL: two bodies, the camera in two places, the product going back to an earlier state, eating or drinking on camera, an AI-drawn label; any mode: a real child who can be identified (House rule 7, `kol-run`) |
| G9 | Paid off | the video never delivers what the hook promises (scorecard rule 9 at 0 is also a gate) |

## 2 · Chấm lời: the spoken line and the on-screen text (12 rules × 0–2, max 24, keep ≥ 18)
The room's hook scorecard, moved here from `noi-dung/references/teardown-va-nghe.md`. 0 = misses, 1 = partly, 2 = clearly meets. The principle in brackets says how to fix a low score.

1. Names the person or the situation in the first 1.5 s, in the spoken line or the on-screen text (L1, L3, L4).
2. One idea only (L2).
3. The pain or desire is concrete: a moment, a number, an object (L4, L9).
4. The on-screen text reads in 1 s or less: ≤ 7 words, one line or two short ones (L11).
5. Opens a loop that the video closes (L6, L8). The product must be in frame by 1 s (H3), so a loop about *what the product is* closes at frame 1: score it 1 at most. Build the loop on what the frame can't show yet: inside, how long, the result, the catch (H8).
6. Frame 1 matches the words: no logo intro, no slow fade (H1, H2 and the match check).
7. No brand name in the first second, unless the product itself is the hook. (KOL scene 1 still names the product within the line.)
8. Uses the audience's own words, from research's customer words or the owner's notes (L3, L12). With no research and no notes, the brief's voice sample or the angle's own words score 1 at most; say so.
9. Delivers on its promise; no clickbait (L6, L17). A 0 here is gate G9.
10. Native to the platform's style (`dang-bai/references/nen-tang/<platform>.md`, `nghien-cuu/references/viral/<platform>.md`) and spoken, not ad copy (L12).
11. Compliant with the House rules. Any gate fail is a 0 here and the hook is out anyway.
12. Different from the last 3 hooks posted on that platform (`results/creative-tracker/<platform>.csv`, columns `hook_id`, `hook_text`). No tracker yet: score 2 and say so.

## 3 · Chấm hình: the first shot and its sound (8 rules × 0–2, max 16, keep ≥ 12, no 0 on rules 1–5)
Rules 1–5 are the owner's must-haves: a 0 on any of them drops the hook even when the total is 12 or more. Score from the first-shot spec (prompt or filming note) and the edit spec; when only a description exists, score what it promises and say so.

1. **Reads on mute.** From the frame and the on-screen text alone, a viewer knows what it is about by 1 s (H2).
2. **Motion before 0.5 s.** Something already moves on frame 0, enough to catch the eye, not so much that it hides the point (H1).
3. **Product by 1 s.** The real product is visible and recognisable by 1.0 s, in use or in hand; the label from the official pack (H3).
4. **Inside the safe zones.** Hook text and the key action inside x 70–930, y 290–1420 of 1080×1920; on TikTok the hook block also stays above y 1260, and left of x 780 when below y 840 (`dung/references/hf-ugc.md` §4, `dang-bai/references/nen-tang/tiktok.md`). Nothing important under the caption band.
5. **Doesn't look like an ad.** A real setting, phone-like framing, hands or a person; no logo intro, studio packshot, title card or stock-looking glamour shot (H2; [IG][TT] native beats glossy).
6. **One subject.** ≤ 3 objects, a clear text area, the product owns a large part of the frame (H2, H5).
7. **Sound on beat 0.** The first word within 0.5 s, or a real action sound on frame 0; music under the voice, never instead of it (H10, H11).
8. **Bridges into shot 2.** The motion or the product state carries into the next shot; KOL: never back to an earlier state (H12).

## 4 · Khớp lời–hình: the match check (pass/fail, one line)
Write it as: `Lời: <ý> · Chữ: <ý> · Hình: <ý> → cùng một ý: <ý chung>`.

Pass when all three serve **one** idea, **that idea is the chosen angle**, and each part does its own job: the picture shows, the voice tells, the text names or sharpens it [VN]. Whatever the line names is in frame by the time it is said [TH]. The text may repeat one or two key words of the line (the product, the number): that helps search and mute viewers. Fail when:
- the picture ignores or contradicts the line (the line says "rót nước sôi", the frame shows a closed box on a shelf);
- the three say the same words (the text repeats the whole spoken line or nearly all of it, the picture is just a face talking): two of the three slots are wasted [VN];
- the picture or the line pulls away from the chosen angle (the angle is "drink it on the way", the frame pours into a glass at home);
- the text gives away the loop the line opens (H8), or promises something the picture can't show.

## 5 · Ranking and the critique line
- **Total** = lời + hình, out of 40. Only hooks with every gate passed, lời ≥ 18, hình ≥ 12 (no 0 on rules 1–5) and the match check passed can be finalists.
- Among those, prefer different hook families in the top 3 (verbal and visual), then the higher total; on a tie, the one that is easier to make for real (fewer credits, footage the owner already has).
- **Critique line** for each candidate, in Vietnamese, ≤ 2 sentences: the strongest point and the weakest, naming principles by code, e.g. "Vào đề nhanh (L1), nhưng chữ lặp nguyên lời nói và hình là cận mặt nói: phí hai ô (Khớp). Sản phẩm vào khung muộn ở 2 s (H3)."

## 6 · Reading a weak result later (for the learn step)
From `_vn-mkt-references/hook-formulas-vn.md` (minhnv0807/ai-business-skills @0360adc, MIT), in our words. The tracker has views and buying signals but no thumb-stop or hold rate, so use this only as a guide:
- People scroll past (low views for the platform) → the first shot and the text: change the picture first, keep the line.
- They stop but leave by 5–15 s → the on-ramp (the lines after the hook), not the hook: rewrite the next line (L17).
- Many views and no buying signal → the hook pulled the wrong people or promised something the video didn't pay: the family may still be good for reach; don't reuse its sales angle.
- Change one part per test, except hook + on-ramp, which are one pair.
