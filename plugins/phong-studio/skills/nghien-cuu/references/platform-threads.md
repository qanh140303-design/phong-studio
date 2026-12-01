> **Adapted for phong-studio (2026-12-02)** from the studio's research manual for threads. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# nghien-cuu · Research · Threads

This manual narrows `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/SKILL.md` to Threads. Read the shared manual first. Where this file is more specific, it wins, but it never overrides the House rules.

## 1. Scope
- The owner named **Threads** as the one platform to scrape. You find its top 3 posts or ads and its reach signals, nothing for other platforms.
- **Read:** product facts from `san-pham/<slug>/nghien-cuu/product-facts.md` and the real photos in `chung/output/<slug>/photos/`. They are written at the same time as your scrape: if `product-facts.md` isn't there yet, work from the brief and the product page, never write it yourself, read it again just before you write the sheet, and say so in section 1.
- **Meta Ad Library first (automatic):** for Threads, the `research` stage starts with the Meta Ad Library pass (shared manual, "Meta Ad Library chung"). It writes `san-pham/<slug>/nghien-cuu/meta-ad-library.md` and its `raw/` folder, the only files you write in `chung/`. Take the Threads-placement ads from it; the top 3 may include ads, ranked by longevity and versions because the Ad Library shows no reach.
- **Write** only inside `san-pham/<slug>/nghien-cuu/threads/`:
  - `output/<slug>/competitor-sheet.md`: the shared Gọn template (0 Product · 1 Sources & coverage · 2 Top 3 · 3–5 the three posts · 6 Reach signals · 7 Customer words · 8 Do-not-copy). Section 0 points to `chung/output/<slug>/product-facts.md`.
  - `output/<slug>/top3/<ID>/` for each pick: `post.md`, `transcript.txt`, `frames/` (the first 3 s at 2 fps), as the shared manual says.
  - `output/<slug>/data/` and `raw/`, with `_source` and `_fetched` in every file. Downloaded videos stay in `data/` for analysis only: never in `results/`, never reused (House rule 6).
- **Post IDs:** `TH1`–`TH3`, ranked by proof of reach (the outlier score, or ad longevity and versions for ads), or fewer with the reason.
- **No review round follows** (the owner wants exactly two, both later): end with the self-check list in your task, and fix what fails before you return.
- **Search terms:** build the Step 2 list in Vietnamese. Threads is conversational, so add question and opinion phrasings people would write ("có ai…", "… có đáng tiền không", "mọi người hay…").
- **Before sweeping, record:** that Playwright MCP is available, that the bridge is connected (`agent-reach doctor --json`), and whether a ScrapeCreators key is set (the API is the first route).

## 2. Where to look, in order
Expect login walls. In past runs, search was blocked on the very first query once, and on 3 of 5 queries another time. Stop at the **first** wall. Neither yt-dlp nor opencli has a Threads adapter, so use a browser.

0. **Shared file, then API.** If `chung/output/<slug>/meta-ad-library.md` exists, read it first and take the Threads-placement ads from it; search only for what is missing. Then use `scrapecreators-api`: `/v1/threads/search`, `/v1/threads/user/posts`, `/v1/threads/post`, `/v1/threads/profile`. Save raw JSON to `output/<slug>/raw/` and print only the extracted fields (shared manual, Step 3 "API first, browser for gaps"; about 40 requests per run, logged in section 1).
1. **Threads search in the browser (logged out), only if the API left a gap:** the bridge (`timeout 60 opencli browser research-threads open "https://www.threads.com/search?q=<term>&serp_type=default"`, then `extract`, then `close`), or Playwright on the same URL. Use Vietnamese terms first.
   - On each card, record the author, the time (the `datetime` attribute is UTC; convert to +07), the text and the counts shown.
2. **Public post pages** (`https://www.threads.com/@<handle>/post/<code>`): the full text, the author's own replies (link placement, the rest of a numbered list), and views where shown.
   - Jina Reader (`curl -s "https://r.jina.ai/<post url>"`) can return the first part and the counts without a login, but it can miss the views and replies. Write down what is missing.
3. **Public profiles** (`https://www.threads.com/@<handle>`): only about the last 20–30 posts are public. They give the account's median for the outlier score, if the page loads without a wall.
4. **Web index:** WebSearch refuses threads.com and threads.net, and Exa returns few Threads URLs (mostly profiles). Run one or two Exa queries at most.
5. **Links from the owner:** Threads search works best logged in, which we never do. When Threads is thin, ask the owner in section 1 to paste 3–5 Vietnamese thread URLs from their own browsing. You then read those public pages.
6. **Fallback: Meta Ad Library with the Threads placement.** Read the shared file and the API first; open the browser only for gaps. Use the Facebook search URL plus `&publisher_platforms[0]=threads`.
   - Most of these ads are general Meta ads that also run on Threads. Check the placement icons on the card. They are not Threads-native text posts.
   - Use them for the idea only, labelled "chưa có reach chứng minh được trên Threads".
7. **API endpoints** are route 0 (section 6).

**Stop rules (House rule 8):**
- Stop all Threads browsing for the run when you hit any of these:
  - a login wall
  - a sign-up dialog over the content ("Say more with Threads… Continue with Instagram")
  - HTTP 429
  - a repeating "Something went wrong"
- Don't run more queries hoping one opens. Don't dismiss the dialog. Never log in (a Threads login is an Instagram login).
- Read only: never like, reply, repost or follow.

## 3. Proof of reach
- **Counts:** Threads is text-first. Record the likes, replies, reposts, quotes and shares as shown.
  - Threads hides counts that are zero, so a card can show fewer numbers. Note the order you read them in.
  - Views appear on some public post pages. Record them when visible; never estimate them.
- **ER** = (likes + replies + reposts + shares) ÷ views when views are visible. Otherwise divide by the account's followers (from the profile) and mark it.
- **Outlier score** = the post's likes (or total engagement) ÷ the median of the account's recent posts. With fewer than 10 posts to compare, write "low confidence".
- **Conversation signals:**
  - replies ÷ likes (Threads ranks conversation), plus reply depth (Viral playbook 1)
  - shares ÷ likes, which spots save-and-send posts (cheat sheets, numbered lists)
- **Ad Library picks:** longevity and versions only, labelled "chưa có reach chứng minh được trên Threads". If every pick is an ad, put that warning at the top of section 5.
- **Recency:** prefer the last 90 days. An older high-reach thread may fill a slot only if nothing recent beats it; label it "cũ hơn 90 ngày".
- **Language:** prefer Vietnamese posts. A strong English or other foreign post is allowed for its pattern, but flag it: Content must rewrite the hook and tag natively, never translate them.
- **Format:** dates DD-MM-YYYY, times +07.

## 4. Reach signals to collect
- **Topic tag (one per post):** Meta's developer docs say only the first valid tag counts. A tag holds up to 50 characters and may contain spaces.
  - Record the single tag each **Vietnamese** winner uses. If you only saw tags on foreign posts, say so and propose none as verified: a foreign tag pushes our post into a foreign feed.
  - Tag pages often need a login, so mark a tag "chưa kiểm chứng" if you couldn't open it.
  - Never propose a drug name or a treatment word as a tag.
- **Disclosure vs. the tag:** a `#word` in the text can become the post's one topic tag, so "#QuangCao" could take the tag slot. Tell Content to check this in the composer, and if needed to write the disclosure as plain text ("Quảng cáo · Link tiếp thị liên kết").
- **Link placement:** a link in the post, or in the author's own first reply. Note which winners keep the main post link-free and put the link in a reply.
- **Length and shape:**
  - the winners' length against the 500-character limit
  - a numbered list carried on in the author's replies (chuỗi)
  - one question line, or a text attachment
- **Conversation hooks:** the first lines that drew replies, each with its reply count. Common types:
  - an open question ("có ai… giống mình không?")
  - a warning ("DỪNG làm X sai cách!")
  - a cheat sheet or list
  - a Q&A series ("… thắc mắc: …❓")
  - honest expectation-setting ("không hứa … như quảng cáo")
- **Posting times:** from the card timestamps, converted to +07, with the weekday (they feed the test windows in Viral playbook 4).
- **Customer words:** the replies on public post pages. Without a login only the first few load, so note the sample size.

## 5. Threads red flags for Vietnam
Put the ones that apply in each post's "Watch out" and in section 8.
- **Claims are plain text:** nothing hides in visuals, so every cure, absolute or treatment word in a rival thread goes on the do-not-copy list, along with result promises ("you'll get…", "da sẽ…").
- **Borrowed authority:** "as a … student", "dược sĩ", "bác sĩ", "chuyên gia". We never claim expertise or a profession (House rules 2 and 5).
- **Disclosure** must fit inside the 500 characters as visible text (House rule 3), plus Meta's label where available. Luật 75/2025/QH15 (in force 01-01-2026) requires a clear "Quảng cáo" sign (Art. 23) and a notice before and during the ad (Art. 15a) from whoever carries the ad.
- **AI:** Meta's "AI info" label applies to images and video on Threads. Vietnam's AI Law (134/2025/QH15, in force 01-03-2026) requires visible labels on AI that imitates real people or voices; Nghị định 142/2026 (in force 01-05-2026) adds that the label shows before or at the moment of viewing. Never write as an AI "me" with first-person results.
- **Ad Library sources** are general Meta ads. They often carry medical uniforms, before/after or product claims that a text thread would not show. Read the whole ad before borrowing its first line.
- **Children and health:** the same House rules apply to text. No real child's numbers or story as proof, and no health-supplement post without its disclaimer.
- **Engagement bait and giveaways:** "reply 'LINK' để nhận link", "tag 3 người bạn", minigames and giveaways fall outside Meta's Recommendation Guidelines, which Threads applies (official, 21-10-2024). Flag a winner that relies on them (Viral playbook 5).

## Viral playbook (Threads, 2025–2026)
Evidence, numbers and sources for each line: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/threads.md` (§2.1, §3, §5). Tags: official · study · practitioner · anecdote; dates DD-MM-YYYY.
1. **Reply depth.** On each post page, count the replies that have their own sub-replies and whether the author joined in. Write `depth = replies with sub-replies ÷ visible replies (n loaded)`. Meta's Threads feed system card lists replies-to-replies in the past hour and the past 6 hours, and "how likely you are to create a reply", as ranking inputs (official, 07-03-2025; weights unpublished). Rank picks by views against the account median and by depth before likes.
2. **Views and idea, not format.** Don't drop a text winner for having no media. In Buffer's 2025 sample text had the highest median views (411 vs 314 video, 308 image), and format explained ~0.16% of the variation in engagement within an account (study, 26-02-2026).
3. **Vietnamese engagement.** Note the language of the first loaded replies ("12/15 tiếng Việt"). The system card counts engagement by viewer country (official, 07-03-2025). A winner engaged mostly by foreigners is pattern-only.
4. **Timing for Vietnam.** Buffer's "weekday mornings" (study, 04-02-2026) is global and skewed to brands posting in office hours, so it is not our default. QSearch's 36.5 M Taiwanese posts of 2025 peak Tue–Thu 20:00–22:00 (study, 25-02-2026), and a small Vietnamese Gen Z survey also points to evenings (anecdote, n=206, 13-05-2025). In section 6 propose test windows A 20:00–22:00 Tue–Thu · B 11:30–13:00 · C 07:00–09:00, each labelled "giả thuyết cần test".
5. **Recommendation risk** for each pick: none · giveaway/minigame · engagement bait · health or body claim · cosmetic procedure · reposted content. Threads limits the distribution of content against its Recommendation Guidelines and of unoriginal content (official, 21-10-2024), so those winners mostly reached followers. Anything but "none" goes on the do-not-copy list, and the pick needs a second reason to stay.
6. **Originality.** Flag aggregator and screenshot-repost accounts as weak sources. List the product photos that are shop images Content and Video must re-compose. Instagram stopped recommending repost-heavy photo and carousel accounts on 30-04-2026 (official); whether Threads does the same is uncertain.
7. **Link and backlash.** Log: disclosure yes/no, link position, the program's own domain or a third-party shortener, and reply counts like "lại link aff" or "bán hàng à". In Taiwan, users block and filter "affiliate cockroaches" who drop links in their own replies (anecdote, 2024–2026). Shopee requires its original links, with no shorteners and no bot accounts (official program rule, 2024, restated 2026).
8. **"Xin review" and deal posts.** Add the queries "xin review <loại sản phẩm>", "có nên mua <…>" and "deal <…>". Threads users ask for reviews and spread deals themselves (YouNet, study, 18-09-2025). Keep their questions verbatim and aggregated.
9. **Communities.** If a winner's topic is a Community (Meta-curated since 02-10-2025, with a custom like emoji), check that Vietnamese posts are active there. Local Communities exist only in Japan, Korea and Taiwan (official, 16-06-2026). Never propose an English community as our tag.
10. **Follower tier:** < 5K · 5–50K · 50–500K · > 500K. Since 11-2024, ranking leans toward accounts people follow (official), so a strong outlier from a small account beats a routine post from a big one.
11. **Insights loop.** Ask the owner for 24 h and 48 h Insights screenshots: views, replies, link clicks (link analytics since 05-2025, official) and discovery source. Log replies ÷ views and clicks ÷ views in the tracker, with the test window used.
12. **Not in Vietnam yet:** Dear Algo, Your Algo and Local Communities (official, 11-02-2026 / 16-06-2026). Don't use them to explain reach swings; recheck each quarter.

## 6. Platform skills
Shared references in `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/` (Gọn uses only these):
- `scrapecreators-api`: the first route; `/v1/threads/search` finds posts when the logged-out search is walled, `/v1/threads/profile` gives the account.
- `ad-library-teardown`: the method of the Meta Ad Library pass.
- `outlier-post-finder`: `/v1/threads/user/posts`. On a text-first platform it scores likes + replies + reposts.
- `transcript-intelligence` has no Threads endpoint: a video pick gets its transcript from the subtitles or `agent-reach transcribe`, or "không có" with the reason.

Platform-only skills: in `./.claude/skills/`:
- `trend-threads`: Threads search, topic tags, Communities and ghost-post capture, with Buffer timing data (global, not a Vietnamese default: see Viral playbook 4), from github.com/Muvon/octomind-tap (Apache-2.0). Read its local note first: our House rules win, so stop at the first login wall.

## 7. Done checklist additions (Threads)
- [ ] Section 1 lists each search query with its result (OK, or the wall that stopped Threads), the post pages opened, the web-index queries, and whether owner links were asked for.
- [ ] Each pick says whether it is a **native thread** (link, date, the counts shown, views if visible, ER with its base, outlier with its confidence, reply ratio) or an **Ad Library placement** ("chưa có reach chứng minh được trên Threads").
- [ ] Foreign-language picks are flagged for a native rewrite. Topic tags come from Vietnamese posts, or the sheet says none were verified.
- [ ] The "#QuangCao may take the topic-tag slot" note is in reach signals or the do-not-copy list.
- [ ] Link placement, conversation hooks with reply counts, and posting times (+07, weekday) are filled in, or marked "không có dữ liệu" with the reason; section 6 gives test windows labelled "giả thuyết cần test".
- [ ] Each native pick has reply depth, reply language, recommendation risk, link and backlash notes, and a follower tier (Viral playbook 1–10), or "không có dữ liệu".
- [ ] The top 3 are ranked by proof of reach (outlier score, or longevity and versions for ads), each easy to replicate (pure text, no faces, no other brand named) or flagged, with its `top3/<ID>/` folder.
