# `kich-ban.json`: the keys the KOL tools read

One file per run (`kol/<nv>/<slug>/kich-ban.json`), written by `bien-kich`, the single source for the spoken lines, the on-screen text and the Flow prompts. Copy the reference run's file (`kol/linh/test-lotte/kich-ban.json`) and change only what this product needs. Paths inside are workspace-relative. The authoritative list is the code: `${CLAUDE_PLUGIN_ROOT}/scripts/kol/kol.py`, `lo.py`, `trang_thai.py`, `hau-ky/dung_food.py`, `hau-ky/dong_ho.py`. A line change after the clips are made means a remake: lock the lines before Flow.

## Run level
| Key | Meaning |
|---|---|
| `slug`, `san_pham`, `san_pham_slug` | run id, product name, product folder under `san-pham/` |
| `canh` | the scenes (below), usually 4 |
| `the` | chips: one per variant, each with the official image, the name from the pack, the colour, and `cau` (the sentence that names it). `che: true` turns a chip into a full-frame pack card (hides a pouch glitch) |
| `anh_chinh`, `mau_chinh` | the main pack image and colour for the chips |
| `nhan` | 1–3 highlight words per caption chunk |
| `nhac` | the approved track (`file`, `lufs`) |
| `anchor_en`, `khung_en` | per-run setting and start-frame description (override the character's) |
| `anh_phu` | extra 0-credit Nano Banana stills |
| `ghi_chu_flow_en` | notes for the Flow helper |
| `song_song` | fast mode: submit every scene as its own Frames-to-Video clip at once |
| `khung_co_san` | start image from an earlier run (skips Nano Banana) |
| `dung_lai` | `{"video": <old scene.mp4>, "a": s, "b": s}` plus `"dung_lai": true` on reused scenes: a hook test that reuses the old body |
| `ref_sp`, `ref_chin` | product reference images for every product scene / for the cooked state |
| `mo_dau` | `[a, b]`: keep a hook with no speech (`cat` drops wordless parts otherwise) |
| `cat_bot` | `[[a, b]]`: trim the tail of a long silent action (only a span's tail) |
| `bo_doan` | word-time spans to remove (a repeated phrase, a wordless stretch between two lines); after a speed change multiply old times by old/new factor |
| `bo_cau` | lines the owner dropped |
| `thay_cau` | `{"old line": "new line"}`: the owner's rewritten lines, read in the fallback voice over full-frame pack cards |
| `duoi`, `duoi_cuoi` | breath kept after each line (default 0.24 s; 0.55 keeps a natural breath) and after the last line (0.6 s, end on the smile) |
| `nang_nghi` | music lift in pauses (1.6–2.0 when a pause lands on a quiet bar and the stem check fails "lift in pauses") |
| `thanh_phan` | ingredient badges that fly into the cup at `coc` `[x, y]` (`item_y` puts them in a row below the face); captions hide in that window |
| `xen` | per-run cutaways: `{file or anh, canh, tu, tai, dai or den_tu + den_tai, src}`; `anh` = a still held until the clip is clean; `den_canh: true` runs it to the end of the scene; `ca_canh: true` + `doan` covers a whole scene in parts; `luon: true` always on; timing helpers `het_canh`, `toi_thieu`, `toi_da_het_canh`; each may carry `sfx` with `tai_phan`/`dai_phan` |
| `kho_xen` | the product cutaway library to draw from |
| `sfx_them` | action sounds anchored on a word (`tu`) or a time (`tai`), files in `kol/<nv>/sfx-them/` (every Epidemic Sound id logged in its `LICENCE.md`); gains 0.3–0.5 |
| `dong_ho`, `bam_gio_moc` | the vlog clock time per scene; stopwatch marks for `bamgio` (defaults: hold 00:00 until "bấm", fast-forward after "nắp", stop on "xong" at about 05:30) |
| `nhan_giao`, `hook_id`, `goc`, `link`, `credit_flow` | delivery label, tracker fields (hook id, angle, link or `[LINK]`, Flow credits) |

## Scene level (`canh[i]`)
| Key | Meaning |
|---|---|
| `noi` | the spoken line: at most about 20 syllables (warning over 24), numbers as words, this scene only |
| `hien` | the on-screen words, digits allowed |
| `khung`, `khung_en` | start image file / description |
| `trang_thai` | the state table: room from the bible, day or night, outfit, camera (`truoc`, `nghieng`, `tay`, `pov`), face angle, product state at start and end (from the product's ordered states), what must and must not be in frame |
| `phat_am_en` | a pronunciation hint added to the Flow prompt |
| `ref_them` | extra start-image references |
| `dung_lai` | reuse this scene from the old video (fast mode) |

## Character (`kol/<nv>/nhan-vat.json`) keys the tools read
`ten`, `anchor_en` (look), `giong_en` (voice line in the Flow prompt), `san_pham_en`, `nha_en` (rooms), outfits and props, `flow` (character name, `model_video`, credits per clip), `giong_sua` (fallback voice for fixed lines; a clone when the owner allows), `du_phong` (library voice), `giong_that` (speech-to-speech target for a real person's consented clone), the niche, page, caption voice and approved music.
