# Intake

## Gọn: `/video <product link> [platform …]`
1. Take the product link (required). Make the slug: lowercase letters, digits and hyphens. If `san-pham/<slug>/brief.md` exists, ask whether to continue (resume) or start again.
2. **Ask in one message, only what's missing** (AskUserQuestion for the closed ones, a plain question for links):
   - **The ONE platform to scrape**: TikTok, Facebook, Instagram or Threads. Research covers only that one; the edit platforms are picked at Cổng 3. On Facebook, Instagram and Threads the research runs the Meta Ad Library pass by itself, so the top 3 may include ads; TikTok gets none.
   - **The category** (optional): "Sản phẩm này có cùng ngành hàng với sản phẩm cũ không?" List the folders in `_nganh-hang/` (each `nganh.md` names its products), plus "Ngành mới (đặt tên)" and "Không cần". A niche slug (e.g. `do-an-dam-cho-be`) is passed to research, teardown and the reach checks, which reuse that folder's files while their `Cập nhật:` date is at most 30 days old and write their new findings back. "Không cần": nothing is reused or saved.
   - **Sample posts** (optional): "Bạn có sẵn bài viết mẫu (1–3 link trên nền tảng đó) không?" They fill the top 3 first, with no search or ranking for them; with fewer than 3, research finds the rest. With 3 on a Meta platform, the Meta pass is skipped. All links must be on the platform to scrape (a Meta Ad Library link counts for the Meta platforms).
   - **The label** for the results folders (default: the slug).
   - **The affiliate link** from the partner dashboard (never built or guessed).
   - Posting as the shop or as a partner; real product to film or photos only; claims or words to avoid and the target customer (e.g. child age range); the credit budget or "quote first".
   - **Paid data tools:** ScrapeCreators is always approved (about 1 credit per request, about 40 per research run). Ask only whether another paid tool is approved for this product. If the owner says "không dùng ScrapeCreators", write it in the brief.
   - **The usage-limit guard:** one line asking the owner to check `/usage`.
   If the owner wants to start at once, mark the missing items `[cần owner]` in the brief and go on.
3. Copy `brief-mau.md` (this folder) to `san-pham/<slug>/brief.md` and fill what the owner gave, including the `## Gọn (quyết định của owner)` section. Add each later gate decision there with its time.
4. **Preflight** while you write the brief: `python "${CLAUDE_PLUGIN_ROOT}/setup/check_env.py" --workspace "<workspace>"` (tools, HyperFrames, face models, keys present, without printing them); agents read the machine facts in `.phong/moi-truong.txt` (written by `/phong-setup`). Put each MISS, and each note that needs the owner (a download, an install, an ElevenLabs permission), in the intake questions so nothing fails halfway. Read the Higgsfield balance through the API client (`san-xuat-hinh` reference `higgsfield-api.md`).
5. **Readiness:** the seven room agents must be loaded (they come with the plugin; a CRLF agent file or a "word: " pattern in a description can silently drop an agent: if `phong-studio:<agent>` is missing from the agent list, say so before the first launch).
6. **Reuse:** the shop's context `san-pham/_cua-hang/product-marketing.md` and the approved voice in `giong-doc.md` are reused automatically. Music is never reused automatically: every product gets a new track; an old `kho-nhac/` track is only offered at Cổng 2 for the owner to hear.
7. `board.py plan …` and dispatch `research` (facts and the scrape run at the same time; facts are skipped when `san-pham/<slug>/nghien-cuu/product-facts.md` exists).

## KOL: `/kol <nv> <links…> [aff] [tiktok|facebook] [label]`
- The character must exist (`kol/<nv>/nhan-vat.json`). A new character runs the bible first (`kol-run` references `nhan-vat-moi.md`), with the owner's OK.
- Ask only what is missing: the affiliate link per product (or `[LINK]`), the platforms (default TikTok), the label, standard / fast / batch mode (fast or batch when the character and the product were done before), and any standing credit limit for the pair.
- One run folder per product: `kol/<nv>/<slug>/`. Product facts are shared with Gọn in `san-pham/<slug>/nghien-cuu/`.
- Character rules in `kol/<nv>/nhan-vat.md` apply (some characters have the script auto-approved, raw cut first, no caption): read it before planning the gates.

## Review: `/review <link or product name> [platform …]`
The intake is in `review.md`: the resource checklist goes out first (`tai_nguyen.py yeu-cau --kieu checklist --ghi`), then the brief, then the board (`plan --mode review`, `gate <slug>-audit 0`). No scrape platform, sample posts or teardown in this mode.

## When the owner sends several products
Queue them all; at most 2 are in flight. Research and voice files are reused while the cache is warm. Tell the owner the order and the ETA of each.

## Product facts the owner gave earlier
Facts come from the maker's own pages (owner, 29/10/2026). If the owner insists on a line the label doesn't support, follow the owner, keep the papers note in the tips ("source: the owner"), and flag it in the review.
