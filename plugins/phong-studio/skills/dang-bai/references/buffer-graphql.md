# Buffer by GraphQL: the fallback when the Buffer MCP won't load

Use this only when the Buffer MCP has no tools in this session (a background or scheduled session often starts without the OAuth connector) and the owner has put a Buffer API token in the environment. Everything else follows `lich-buffer.md` and dang-bai Job 4: only what passed Cổng 4, at the approved time, never "post now". Adapted from Damian Galarza's `buffer` skill (https://github.com/dgalarza/agent-skills, `skills/buffer`, commit `ce07994`, MIT), read 02/12/2026; its `allowed-tools` line was not taken.

## Before the first call
- **Token:** read from env `BUFFER_API_TOKEN` only. Never write it to a file, a log, the brief, a payload file or a message, and never echo it. Unset → don't ask for it in chat: tell the conductor "Buffer MCP chưa nạp, BUFFER_API_TOKEN chưa có" and use the manual pack (`lich-buffer.md` §6). The owner makes the token in Buffer (Settings → API) and sets it himself.
- **No video upload.** The API's media field takes images by public URL only (`assets.images[].url`). For our videos the API can create the post text and time; the owner attaches the video in the Buffer app, or uses the manual pack. Never put a video at a public link without the owner's explicit OK (`lich-buffer.md` §4).
- **Endpoint:** `POST https://api.buffer.com`, all GraphQL, headers `Content-Type: application/json`, `Authorization: Bearer $BUFFER_API_TOKEN`, `User-Agent: Mozilla/5.0`. The source reports Cloudflare 403 (code 1010) without that User-Agent; it is a browser-like header, so if Buffer's terms or the owner object, drop it and use the manual pack.
- **Payload in a temp file** (GraphQL `$input` must not be expanded by the shell): write it with a quoted heredoc to `${TMPDIR:-/tmp}`, send with `-d @file`, delete it after. The file holds the query and variables, never the token.

```bash
P="${TMPDIR:-/tmp}/buffer-$$.json"
cat > "$P" <<'EOF'
{"query": "<QUERY>", "variables": <VARIABLES>}
EOF
curl -s -X POST https://api.buffer.com -H "Content-Type: application/json" \
  -H "Authorization: Bearer $BUFFER_API_TOKEN" -H "User-Agent: Mozilla/5.0" -d @"$P"; rm -f "$P"
```

## The calls
1. **Organization:** `{ account { organizations { id name } } }` → the `organizationId` (one org: use it). The full `account { email timezone }` query fails with a normal token.
2. **Channels:** `query GetChannels($input: ChannelsInput!) { channels(input: $input) { id name displayName service isQueuePaused } }`, variables `{"input": {"organizationId": "<ORG>"}}`. Match `service` (`tiktok`, `facebook`, `instagram`, `threads`, `youtube`) to the approved platforms; write the match into the week's brief as `lich-buffer.md` §2 says. A paused queue (`isQueuePaused: true`): don't schedule there, tell the conductor.
3. **The queue:** `query GetPosts($input: PostsInput!) { posts(input: $input) { edges { node { id text status dueAt channelService } } pageInfo { hasNextPage endCursor } } }`, variables `{"input": {"organizationId": "<ORG>", "filter": {"status": "scheduled", "channelIds": ["<CH>"]}, "sort": {"field": "dueAt", "direction": "asc"}}}`. Filters also take `startDate` / `endDate` (ISO 8601); page with `first` / `after`. Use it to count what waits in each channel (free-plan limit, `lich-buffer.md` §5) and to read a post back.
4. **Schedule one post:** `mutation CreatePost($input: CreatePostInput!) { createPost(input: $input) { ... on PostActionSuccess { post { id status dueAt } } ... on MutationError { message } } }`, variables `{"input": {"channelId": "<CH>", "text": "<caption, word for word>", "mode": "customScheduled", "dueAt": "<ISO 8601>", "schedulingType": "automatic"}}`.
   - `mode` is the enum `ShareMode`: `addToQueue`, `shareNow`, `shareNext`, `customScheduled` (with the final d). Use only `customScheduled`; the others let Buffer pick the time or post now.
   - `dueAt` is required with `customScheduled` and must be in the future. Write it in UTC as the source's example does (slot 19:00 Vietnam = `…T12:00:00Z`), then read the post back and compare its `dueAt` with the slot (`lich-buffer.md` §3).
   - `schedulingType`: `automatic` (Buffer publishes) or `notification` (Buffer reminds the owner to post by hand). With no video upload, `notification` is the honest choice for a video post the owner finishes in the app; say which one you used.
   - Record the returned `id`: `lich_tuan.py len-lich <slot> --buffer-id <id> --nen-tang <platform>`.
5. **Edit a post:** `mutation EditPost($input: EditPostInput!) { editPost(input: $input) { ... on PostActionSuccess { post { id status dueAt } } ... on MutationError { message } } }`. **Pitfall:** send the full existing `text` with every edit, even when changing something else; without it Buffer answers "Invalid post: Post must have either text or media." Whether `EditPostInput` takes a new `dueAt`, and whether a delete mutation exists, is not in the source: introspect before relying on either.

## Checking the response
- A top-level `errors` array: a GraphQL error; report its `message`.
- `createPost` / `editPost` return a union: a `message` field instead of `post` is a `MutationError` (for example a past `dueAt`, a bad `channelId`). Never retry in a loop.
- 401: the token is wrong or expired (tell the owner to make a new one). 403 with code 1010: Cloudflare blocked the request (see the User-Agent note). Both → manual pack for this slot.
- Unsure of a field: introspect instead of guessing: `{ __schema { mutationType { fields { name } } } }`, `{ __type(name: "CreatePostInput") { inputFields { name type { name kind } } } }`.
