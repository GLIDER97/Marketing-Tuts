---
name: video-breakdown
description: Analyze a reference YouTube video or Short (why it went viral, its hook, pacing, b-roll, sound effects) by watching it fully, not just the transcript, then turn the lessons into the creator's own rules. Use when the creator pastes YouTube/TikTok/Instagram links and asks why they worked, what to learn, or how a video was edited.
---

# Reference video breakdown

**In this project (changed here, do not run `skills update` on it):**
- The YouTube key comes from the cloud environment, never from `tools/.env`.
- YouTube asks for a sign-in here ("confirm you're not a bot"), so `watch` with a link does not work, and `transcript` only for a few Shorts until it asks (22 on 30 December 2026, none on 1 January 2027). Never try to get around it. Ask the owner for the video file, then: `python3 tools/yt.py watch <file.mp4> --every 1 --lang hi`. It gives pictures of every second, the times of all picture changes and the spoken words. For the exact Hindi words, the speed and the shots: `python3 tools/listen.py <file.mp4>` (about $0.07 on OpenRouter, tell the owner first; its head says what the model gets wrong). Free but rough and slow: `pip install faster-whisper`, then `watch`.
- Instagram profiles open without login only for one or two pages, then it asks for a login. Stop there.
- Without the file: numbers, text and comments (`video`, `comments`, `tools/rise.py study`), and stills from `https://i.ytimg.com/vi/<id>/oar1.jpg`, `oar2.jpg`, `oar3.jpg` (three moments of a Short).
- There is no `brand/` folder. Findings go to `growth-study.md`, lasting rules to `CLAUDE.md` after the owner's yes.

## 1. Gather with `tools/yt.py` (free)
- `python tools/yt.py video <url>`: views, likes, comments, duration, publish date. *(needs the API key in `tools/.env`)*
- `python tools/yt.py channel <channelId|@handle> --days 120`: the channel's other uploads and each one's **outlier ×** (views ÷ channel median), to see how far above normal the video is. *(key)*
- `python tools/yt.py watch <url> [--lang xx]`: **watch the whole video**. Downloads ≤480p into `research/<id>/`, saves a frame every 2 s plus contact sheets (12 frames per image) and the transcript. **Read every sheet** in order and line it up with the transcript to log the hook (exact words + what's on screen), every visual change, cut rhythm, on-screen text style, b-roll, structure and CTA. For one moment, read the single frames (frame k = (k-1)×2 s). No key needed.
- Sound: the agent can't hear by default. Infer sound effects and music from transcript tags ([music]) and cut moments, and say it's inferred. With earshot installed (see README), run its `timeline` on the downloaded video to actually check the sound.
- `python tools/yt.py transcript <url> [--lang xx]`: exact wording (captions, falls back to Whisper). No key.
- `python tools/yt.py comments <url> --max 60`: top comments show what people felt and quoted. *(key)*
- TikTok and Reels: `watch` works on any URL yt-dlp supports; otherwise use `tools/reel_fetch.py`, or ask for the file.

## 2. Report
- Table: views vs channel average, length, comments.
- What the videos share (topic timing, hook, structure, pacing, proof, humour, comment debate, CTA).
- **What to take and what to skip**, checked against the creator's goals and audience in `brand/about_me/`, and their style notes in `brand/style.md` if they keep one.

## 3. Turn lessons into something reusable
- Editing and visual lessons → `brand/style.md`; script patterns → `brand/hook_rubric.md` or the `script` skill. Only when the creator says "lock it", with the date.

## Rules
- Never cut clips out of another creator's video. Recreate memes from clean templates, use free stock, and capture your own screenshots.
- Ideas and structure can be borrowed. Wording can't: rewrite it in the creator's voice (`brand/about_me/voice.md`).
- Videos are downloaded only for private analysis.
