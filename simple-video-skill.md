---
name: simple-car-reel
description: Build a fast, plain, high-energy vertical car reel from close-up AI stills and a continuous one-shot Zonos3 Adam voiceover. Use when the user wants a simple image-to-video car reel with b-roll motion, quick cuts/crossfades, camera zooms and drifts, natural car sound bed, engine start/roar/SFX, and a continuous story (no line-by-line pauses, no on-screen captions/templates/thumbnails unless explicitly requested; viral-short Facebook post captions are written only when asked).
---

# Simple Car Reel — fast, live, continuous

Make a 1080×1920/60fps car reel that feels like shot footage, not a slideshow. Every frame moves, every cut lands on the story, and the sound keeps the car alive under the voice.

## Defaults (unless user overrides)

- **Format**: 1080×1920, 60 fps, HyperFrames HTML composition in film root `index.html`.
- **Visual style**: plain image-to-video montage. No template, title card, on-screen captions/text, logo, thumbnail, or graphic overlays. Facebook post caption text is separate and written only when requested (see "Viral Short Post Captions").
- **Images**: 15–24 unique high-quality close-up stills of the same car, natural/background believable, many different parts (front fascia, badge, grille, headlamp, hood line, wheel, brake, interior gauge/seat/stitch, engine/detail, rear/tail, three-quarter hero). No people, no text/logos/watermarks.
- **Motion**: always moving. Every plate gets camera drift + zoom (fast push-in, slow push-in, pull-out, lateral drift, diagonal drift, micro-rotation). Vary pattern per shot; never repeat identical move on adjacent shots.
- **Transitions**: 0.20–0.30s crossfades on inner fade wrappers; mix in occasional faster/harder cuts by shortening overlap (never below readability). No flashy template wipes. Keep it clean, fast, cinematic.
- **Pacing**: fast. Target 1.8–3.2s visible plate time; hard cap 3.25s per still (`ceil(duration/3)` rule). Cut on story beats, ~65ms before next phrase lands.
- **Voice**: Zonos3 Adam, one continuous paragraph, one single request for the whole short, no sentence-by-sentence or line-by-line generation. Reduce dead pauses (trim/cap internal silence). Story must flow with connecting words; no isolated fact bullets.
- **Sound**: voice-first mix with car bed under VO, engine start at 0, light rev/roar accents, closing roar after last word, optional subtle impact/whoosh SFX at key transitions only (sparse, never cheesy). No music unless requested.

## Story Rule — continuous, not a list

Write one paragraph that reads like a single breathless story. Use connectors: `when`, `so`, `by then`, `which means`, `but`, `and that’s why`, `right after`, `until`, `because`. Avoid period-per-fact cadence. One turn, one payoff. Facts must be checked; no invented numbers/specs/claims.

Script shape:
1. **Hook** - what makes this exact car/moment grab attention.
2. **Build** - connected details (design, engine, rarity, context) flowing into each other.
3. **Turn/payoff** - why it matters / what it became / the line in the sand.

## Workflow

1. **Brief & facts**
   - Pick car/angle. Verify facts with sources; write `plan/FACTCHECK.md` (0 invented facts).
   - Write continuous script in `plan/SCRIPT.md` under `## The read`. Keep it tight for fast pacing.

2. **Stills**
   - Generate/download close-up natural-background plates to `stills/shot-01.webp ...`.
   - QA: unique files, no obvious dupes/artifacts/text/watermarks, all close-up/usable. Make `qa/contact-sheet.jpg`.

3. **Voice (Zonos3 Adam, one whole-short take)**
   - Zonos3 runs in Docker on `localhost:1919`; `tools/voice.py` sends the entire `## The read` paragraph in one request to `http://localhost:1919/v2/generate` with Adam's speaker embedding. Never generate audio line by line, sentence by sentence, beat by beat, or stitch several TTS takes together.
   - Generate the whole paragraph in one call:
     ```bash
     python3 tools/voice.py video-projects/<page>/<film> --voice adam --force
     ```
   - The single request uses the full paragraph with `speaker_embedding_id: default_23648cbefc2ec957`, `speaker_mode: embedding`, `stream: false`, `format: wav`.
   - Trim dead pauses before measuring:
     ```bash
     python3 tools/voice_trim.py video-projects/<page>/<film>
     ```
   - Use `audio/paragraph/transcript.json` as clock. Do not re-split VO into sentences or re-generate individual lines to fix pacing.
   - If the single take fails or the script is too long for one request, shorten the script or ask; never fall back to line-by-line audio.

4. **Sound design**
   - Slots (default): `start` (0–~2s), `bed` (looped, ducked under VO), optional accent revs/SFX, `roar` (last 1.5–2.5s after last word), optional `hit` only if it fits.
   - Pick from `sound/kit.json` via `python3 tools/sound.py list/probe/cut/snippet`.
   - Keep voice intelligible; duck bed under speech; no sound fighting narration.
   - Build final mix to `audio/final.wav` + `audio/final.json`; measure with ffprobe.

5. **Build composition (`index.html`)**
   - Root: `data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-fps="60"`.
   - Each plate: `.clip` with unique `data-track-index`, `data-start`, `data-duration`, `z-index`; inner `#shot-XX-fade` wrapper carries crossfade opacity. **Never animate opacity/visibility on `.clip`.**
   - Image motion per shot (GSAP, paused timeline, registered as `window.__timelines["main"]`): alternate fast zoom-in, slow zoom-in, zoom-out, pan L/R/up/down, slight rotation. Keep motion alive end-to-end.
   - VFX/FX feel: speed ramps via easing, occasional scale punch, subtle motion contrast between adjacent shots, crossfade overlaps. No CSS transitions on animated elements, no `tl.play()`, no relative `+=`.
   - Audio: `<audio id="voiceover" src="audio/final.wav" data-start="0" ... data-track-index="30">`.

6. **Timing**
   - `LEAD` default 0 unless user wants intro breath; place VO at `LEAD`.
   - Cut ~0.065s before next phrase/beat. No plate >3.25s. 
   - Crossfade 0.25s default: next clip starts at `boundary - 0.25`.
   - Duration = max(visual end, voice end + tail). Keep tail tight.

7. **QA gates**
   - `npx hyperframes lint` after first HTML pass; final `npx hyperframes check --snapshots`.
   - Verify no over-3.25s plates, no missing assets, no console errors.
   - Preview for approval before high-quality render.
   - Render only after approval: `npx hyperframes render <film> -o renders/<name>.mp4 --quality high`.
   - Verify: `test -s renders/<name>.mp4 && ffprobe -hide_banner renders/<name>.mp4`.
   - Report objective QA only if images cannot be visually inspected in-session.

## Voiceover Engine (Zonos3 Adam)

- Use Zonos3 Adam for every reel/viral short made with this skill. The engine is the Docker service at `http://localhost:1919/v2/generate`; Adam is `default_23648cbefc2ec957`.
- Write the narration as one paragraph under `## The read` in `plan/SCRIPT.md`, then let `tools/voice.py` send that entire paragraph in ONE TTS request. No line-by-line, sentence-by-sentence, or beat-by-beat generation; no concatenating multiple takes.
- One short = one continuous speech take. If pacing is wrong, edit the script and take the whole paragraph again, or trim/cap silences with `tools/voice_trim.py` after the single take.
- The word clock is the measured transcript from that exact whole-short WAV (`audio/paragraph/transcript.json`). Do not split the VO into sentences to place cuts.
- If Zonos3 refuses the take or the full script exceeds the service limit, shorten the script or ask; never split the audio generation into several lines.

## Camera Motion Recipes (mix aggressively)

| Move | Use | GSAP feel |
|---|---:|---|
| Fast push-in | impact/detail reveal | scale 1.03→1.16 in 1.8–2.4s, power2.out |
| Slow push-in | hero/ending | scale 1.05→1.11 in 2.8–3.2s, sine.inOut |
| Pull-out | context/reveal | scale 1.14→1.04, sine.inOut |
| Drift pan | b-roll life | x/y 8–24px across shot |
| Diagonal drift | energy | x and y opposite directions + slight rotation |
| Micro-rotate | organic feel | rotation -0.25° to 0.25°, never static |

Do not leave any shot at static scale/position. Adjacent shots should change direction/speed.

## Sound Mix Guardrails

- Voice is primary. Bed sits under it, ducked during speech.
- Engine start can open before/at first word only if it does not mask hook.
- Roar/accents go in gaps, transitions, or after last word; never talk over punchlines.
- SFX sparse: 1–3 tasteful hits/whooshes max in a short reel, only when motivated.
- No copyrighted/game/UI/notification/meme sounds. Use `sound/kit.json` approved slots/licences.

## Do Not

- Do not make sentence-by-sentence VO takes for this format.
- Do not use oversized two-line karaoke captions on viral shorts; use the default yellow/white one-line style.
- Do not add captions/text/templates unless explicitly requested. A Facebook post caption is not an on-screen caption; it can be written when the user asks for the post text. The sole exception is the mandatory burned caption track on viral shorts — see "Viral Short On-Screen Captions (default yellow/white style)".
- Do not create static slides or same-motion-every-shot montages.
- Do not use long pauses, dead air, or list-like narration.
- Do not publish/schedule unless explicitly requested.
- Do not change a scheduled or published BrightBean post just because the caption can be improved; ask first, or output the text for manual update when the user asks for that.
- Do not spend credits/use paid media/services without explicit approval.

## Final Working Workflow (this session's delivery state)

- Reel render delivered: `video-projects/vintage-motor-house/1959-cadillac-eldorado-biarritz/renders/1959 Cadillac Eldorado Biarritz - The Year the Tailfin Peaked.mp4` (1080x1920/60fps, ~120s, H.264+AAC, -14.3 LUFS).
- Viral clip set delivered (OpenShorts job `509d4a53-105e-4c49-a5bc-5546ed5219be`, local server on 127.0.0.1:47821, Gemini LLM via `/mnt/data/image2videoEngine/.env`): `…/1959-cadillac-eldorado-biarritz/viral/`
  - `The Insane Tail Fins.mp4` (32.2s, score 88, hook + captions + fast)
  - `The 18 Month Car.mp4` (30.7s, score 82, hook + captions + fast)
  - `The End of Chrome.mp4` (37.9s, score 75, hook + captions + fast)
- Re-style step: `POST /api/subtitle` with `preset: "default"`, `max_chars: 12`, and `input_filename` of the clean hooked clip so the hook survives and captions do not stack, then re-burn via ffmpeg (`setpts=0.87*PTS` + `atempo=0.87`) for fast pace. This is now a binding rule, not just a past delivery detail — see "Viral Short On-Screen Captions (default yellow/white style)".
- Viral clips were scheduled on `Vintage Motor House`; the user then asked for better captions and chose to update the two scheduled posts manually. Exact captions were supplied in chat; no BrightBean scheduled-post mutation was made.
- Current rules: viral-short Facebook post captions use the detailed 2–3 paragraph format below; on-screen captions use the OpenShorts `default` yellow/white one-line preset; Zonos3 Adam reads the whole short in one take.

## Viral Short On-Screen Captions (default yellow/white style)

- Applies to every viral short cut from a reel, on every platform. "Viral short" implies this burned caption track — never wait to be asked again, and never ship a clip with captions only on the hook.
- Burn word-level captions through the WHOLE clip, from the first spoken word to the last. No static subtitle track, no caption that stops after the hook, and never the Facebook post text laid over the frames.
- Style: OpenShorts `default` preset — Anton, white inactive words, yellow active word (`#FFE500`), black outline, `effect: "pop"`, bottom-centre, one short line of about 1–2 words at a time (`max_chars: 12`). No oversized two-line karaoke. One font and one accent colour across all clips of a set.
- On OpenShorts: generate with `captions: true`, then restyle each clip with `POST /api/subtitle` using `preset: "default"`, `max_chars: 12`, and `input_filename` of the clean `hooked_<ts>_…mp4` source so the hook survives and captions never stack. Use the local HTTP API at `127.0.0.1:47821`: the stdio MCP bridge is a separate in-process app, so uploads and jobs made through it are invisible to the HTTP server and chaining edits fails.
- Keep the 5 s pill hook over the caption track. If an AI hook states a fact that `plan/FACTCHECK.md` does not support, correct it with `POST /api/hook` (`text` + `input_filename`) before the caption burn, never after.
- Gate: extract a frame at ~1 s, at the midpoint, and ~1 s before the end of every clip. Captions must be visible in all three and stay on one short line. A hook-only caption or an oversized two-line caption fails the gate; reburn before delivery.
- Optional fast pace, as in the delivered set: after the caption burn, apply `setpts=0.87*PTS` with `atempo=0.87` in ffmpeg, keeping sound in sync and the clip inside the 12–30 s runtime.
- This does not change the full film reel: it still carries no on-screen text unless explicitly requested, and the Facebook post text stays in "Viral Short Post Captions (viral shorts only)".

## Viral Clip Scheduling

- Schedule each viral clip every 2 hours.
- Before scheduling, always check whether that clip is already scheduled or published (anti-duplicate gates; `tools/scheduler.py` is the one scheduling door).
- If a clip is already published, do not schedule it again; just wait 30 minutes, calculate the time after that 30-minute mark, and re-check before scheduling again.
- Preserve the original scheduled time when only the caption changes; never move a post earlier or later without an explicit new time.
- Leave published posts untouched.
- Once all rows are booked and verified, remove the OpenShorts working files and scratch — see "Viral Short Cleanup After Scheduling".

## Viral Short Cleanup After Scheduling

- Run this only after `tools/scheduler.py` reports every queued viral row booked **and** each post is verified live (`status`, `caption`, `scheduledAt`, `mediaAssetIds`, channel). Never delete working files while a clip is still queued, failed or unscheduled, and never touch a published post.
- Keep the deliverables the page points at: `<film>/viral/*.mp4` (the `uploaded.csv` row names these exact files), `viral/clips.json`, the caption text files, `plan/FACTCHECK.md` and the full reel render. Removing any of them breaks the ledger or the re-burn trail.
- Delete the OpenShorts working set of every viral-short job whose clips are all booked and verified, including earlier jobs: each `/home/openclaw/Documents/openshorts/output/<job_id>/` (original cut, `hooked_*`, `subtitled_*`, splice/swap copies, `*_metadata.json`, `*.layout.json`) and its copied source in `/home/openclaw/Documents/openshorts/uploads/` (`<job_id>_…mp4`, `pending_<upload_id>_…mp4`). Keep the app's `output/batches/` and any job with a still-queued clip. Check `data.csv` and `uploaded.csv` first: no row may point into these trees.
- Delete the scratch left by these runs in `/tmp/opencode`: test frames, contact sheets, short splices, curl logs and one-off helper scripts. Nothing there may be referenced by the page or the film folder.
- Finish every hook/caption correction and re-burn before cleanup: once the job's intermediate variants are gone, that job can no longer be restyled.
- A full OpenShorts reset empties `output/` and `uploads/` and may clear stale `__pycache__`, but NEVER delete `.cache/huggingface`, `.cache/yt-dlp` or any other model/download cache: those are reusable dependencies, not job junk. Removing them costs a large re-download and breaks offline processing; ask first and warn about the consequence before touching them. Keep the app source, `.venv/`, `fonts/`, `skills/`, `dashboard/`, `yolov8n.pt` and tracked demo media.
- Measure before and after (`du -sh`) and report what was kept and what was removed. Never delete the film's generated stills, voice, mix, snapshots or the 2-minute render.

## Viral Short Post Captions (viral shorts only)

- Apply this format only to Facebook post captions for the viral shorts. Do not apply it to the full film reel, the stills, or any other post unless the user explicitly asks.
- This is the Facebook post text, not an on-screen caption. Do not burn it into the video or place it over frames. The burned on-screen captions of a viral short are the separate caption track required by "Viral Short On-Screen Captions (default yellow/white style)".
- `Vintage Motor House` does not support a separate Facebook title; the first line of `caption` is the hook/title.
- Line 1 must be the exact viral title / first caption hook of that short. If the short has an on-screen hook title, use the same wording; do not invent a new title.
- Use exactly this shape, with two blank lines between the three sections:
  - `<viral title, same as the video's first caption hook>`
  - two blank lines
  - `<detailed description: 2-3 short paragraphs, separated by one blank line each>`
  - two blank lines
  - `<3-4 related hashtags>`
- "Two blank lines" means two empty lines (three newline characters), so the next section starts after a visible gap.
- `tools/publish.py queue --caption-file` splits on a SINGLE blank line, so the two-blank-line viral shape lands in the wrong columns. After `queue`, rewrite `title`, `description`, `hashtags` and `caption` in `data.csv` from the caption text file (and clear `error`) before `scheduler.py` runs.
- The description must be detailed: 2–3 paragraphs, roughly 50–100+ words total. Connect the facts into one short story, state exact numbers where they matter, and make the reader feel the stakes. A one-line tagline is not enough.
- Ground every number, name and claim in `plan/FACTCHECK.md`; do not invent facts or stretch a fact beyond the source.
- Use 3–4 related hashtags. Emojis are allowed if the user wants them.
- Never put labels like `title:`, `description:` or `hashtags:` inside the post text.
- When the user asks for a "big caption" or a "more detailed description", rewrite line 1 to the exact viral hook and expand the body into 2–3 paragraphs.
- The published clip keeps its caption; revise only the viral shorts the user names.

## Scheduled Post Caption Changes

- Treat any BrightBean caption edit on a scheduled post as a public change: get explicit current authorization and the exact caption text before mutating.
- For viral shorts, caption text must follow "Viral Short Post Captions (viral shorts only)" before it is output manually or patched live.
- If the user says "give me the captions", "I will update manually", or similar, output the exact captions in chat only. Do not call BrightBean cancel/PATCH/schedule, and do not write `uploaded.csv` as if the live post changed.
- If the user explicitly authorizes a live edit: re-check live state first; leave published posts untouched; for a scheduled post use cancel → `PATCH /posts/{id}` with only `caption` → schedule again at the original UTC time.
- `PATCH /posts/{id}` takes no idempotency key. `POST /posts/{id}/cancel` and `POST /posts/{id}/schedule` take fresh idempotency keys per intent; reuse the same key only when retrying that same write.
- Schedule with an explicit offset such as `2026-11-28T17:18:52+00:00` and `timezone: "UTC"`; never use a naive datetime.
- Verify status, caption, scheduledAt, mediaAssetIds and channel after every write; then sync `uploaded.csv` only after the live post is confirmed.
- Current tool lists may not include `social_*` MCP tools; if they are absent, use the REST helpers in `tools/brightbean.py` (`get_key()`, `api()`, `post()`) with the key from `/home/openclaw/.env_brightbean`.

## Viral Clip Runtime

- Viral clips: minimum 12 s, maximum 30 s.
- The clip must complete the statement or the topic - no unfinished statement.
- If the statement needs 15 s to finish, the clip should take that 15 s.
- If an already delivered clip is longer than 30 s, flag it; do not silently re-cut it unless the user asks.
- No hard limit beyond the 12 s / 30 s bounds.
- Every short ships with burned captions from first word to last in the default yellow/white one-line style; see "Viral Short On-Screen Captions (default yellow/white style)".
