# Higgsfield through the API client

Owner rule (01/12/2026, "lần sau dùng higgs, hãy dùng api"): every Higgsfield generation goes through the official Python client `higgsfield_client` against `https://api.higgsfield.ai`, not the claude.ai Higgsfield connector. The connector is used only for what the API lacks (today: the Epidemic Sound SFX search and download, which cost no credits), and the report says so.

## Setup (done by `/phong-setup`, never by an agent)
- The client is installed from its git repo (`setup/requirements.txt`); `python -c "import higgsfield_client"` must work. Its calls: `subscribe`, `submit`, `status`, `result`, `cancel`, `upload`.
- Key: the file named in `.phong/config.json` (`keys.higgsfield_file`, default `~/.higgsfield-key`), in `HF_KEY` form (`id:secret`). Load it into the `HF_KEY` environment variable for the call only. Never print it, never write it anywhere, never pass it on a command line that gets logged. A status call on an unknown id returning "Not found" proves the key is accepted.

## Every paid job
1. **Quote first.** Get the price of the exact call (same model, settings, length, count) without generating; the old MCP route did this with `get_cost: true`. Quote one call at a time.
2. **Balance.** Read the balance at the start of the stage and before the first paid call. If it is below what the cap still allows (the cap minus what the take log shows spent), make no paid call: another session may have spent the credits. Stop with a pending quote.
3. **Cap.** Keep a running total in the take log; stop before any call that would pass the owner's approved amount (hard cap). Never buy a top-up.
4. **Write a small script** in the scratchpad that loads the key, submits, polls (`status`) and downloads (`result`) into the stage folder; run it; log job id, model, prompt, credits, keep/reject and why.
5. Order of spend: images before video, shared shots first, a few strong shots before many; regenerate a single shot rather than a whole video.

## Limits and prices seen (11/2026)
- 6–8 concurrent jobs.
- Kling std 720p about 1.7 credits/s; Kling 3.0 Motion Control about 51 credits per 20 s ("pro" mode, more than its quote of about 32); Seedream 5.5 edit 1.5 per image; bytedance aigc upscale about 7.5 for two short segments; sync_so (Sync Lipsync 3) about 3.6 credits/s and keeps the given audio exactly; Genjutsu Lite object swap 54 for a 27 s clip; Nano Banana 2 Lite stills 1 credit each.
- The only Higgsfield music model found (`sonilo_music`) was labelled "Game pipeline only": confirm it may be used for an ad before quoting it. ElevenLabs music with the owner's key is the usual route for a new track.
- Seedance 2.x for image-to-video with start/end frames; lighter models (Seedance Mini, Kling Turbo) fit smaller budgets; Marketing Studio modes (`product_review`, `ugc_how_to`, `ugc_unboxing`, `ugc`, `tv_spot`) for fast ad variants and the UGC-preset trial.
- Native-audio talking models (Intone, Seedance, Kling with audio) re-perform the voice instead of using ours: never use them for a real person's voice.
