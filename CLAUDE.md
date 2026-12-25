# @vipulsingh_ai reels: rules for Claude

Hindi Instagram reels for **@vipulsingh_ai**. Write to the owner in simple English and keep it short.

## Status: fresh start (25 December 2026)
- The owner was not happy with the videos (their words are at the end of this file) and said: "clean up everything we will start from fresh". All old scripts, videos, styles, story rules and tools were removed.
- **The huge step, in the owner's words:** "i want you to help me find trending topics for insta reel, then do viral type of script writing, then creating amazing visuals, i mean everything from topic research to reel creating". The owner wants to decide the steps one by one, and then which skill to search for at each step.
- Claude recommended this order: 1 topic research (find reels that already won), 2 script, 3 visuals, 4 make and check, 5 learn from the numbers. Step 1 is done: the topics were checked against real view counts, and the new list is in `topics.md`. **The owner approved the list.** Step 2, script: the skill `viral-script` is installed. Now waiting for the Shorts they like most and why, and for lines in their own way of talking (`voice.md`). **STOP: make no script, sample, style or video yet.** Present one recommendation for each step, then wait for their yes.
- Do not bring back old work or old ideas on your own. It is in Git, commit `76efc3b`, if the owner asks for something from it.

## Topic (changed by the owner on 25 December 2026)
**Lead generation and sales: practical things people can really do.** In the owner's words: "my topic is not why people buy my topic is lead generation related practical things that users can actually do for lead generation, for example telling about famous tools, github repo, claude skills, scrappers, softwares", and "practical things that someone can actually perform and can get real benefit quick".
- **AI is the main angle:** "specially our content should be more around how AI can help in lead generation and sales".
- For young and budding entrepreneurs. The old topic (why people buy), its mix and its 10 topics are cancelled.
- **Who it is for, approved by the owner ("Service first"):** service businesses first (freelancers, small agencies, consultants, coaches, agents), about 7 of 10 reels; 2 for product sellers; 1 on a GitHub repo or Claude skill that needs no coding.
- First 10 topics are in `topics.md`, checked against real Shorts and approved by the owner. Say "customer" or "client" in titles, not "lead".
- Claude's proposed rules for this topic, not yet approved: one reel gives one result, not a list of tools; try every tool before showing it and show the real result; say when it is free, when it costs money and what can go wrong.
- Careful with scrapers: many sites forbid them and can block accounts, and India has privacy rules. Check the tool's rules and the law before each such reel. Never teach bulk spam or collecting private people's data.

## The owner's rules
- **Every reel must be entertaining. It does not have to be funny.** World-class content that really helps, with a unique POV and a whole story.
- **Present a recommendation first. Do not just start creating.** Show each script before recording.
- **OpenRouter is for the voiceover only.** No AI video, no AI pictures, no other paid service, and do not suggest them. Tell the owner the voice cost before each batch.
- **Time and tokens matter.** One reel must not take long to make.
- **No 2D cartoon style.**
- The hero's face is final: `hero.png`. Do not ask for photos. Never commit photos of the owner.
- Never ask for the Instagram login. The owner posts by hand.
- Never write the key in a file, a command or the chat. On error 401 or 403, ask with the secure form.
- No jokes on religion, caste, politics, body, disability, or wives and women as a type. No copied memes, clips, songs or dialogues. No mocking real brands or people.
- Never invent statistics, results or case studies. Check facts and keep the links.
- BillBanao is a separate brand: never use its logo, screens, voices, parts or stories, and never change its repository.
- Reels: under 60 seconds, 1080x1920, about -14 LUFS, no black gaps, no shaking, no cut-off heads, every word clear. Check before sending. Do not commit MP4s.
- The GitHub repository is public for now, so no private details in it.

## Installed skills
- `find-skills` (`.claude/skills/`, from `vercel-labs/skills`, the owner asked for it): searches https://skills.sh for other skills. The owner allowed the site in this environment. In this container it only works like this: `NODE_USE_ENV_PROXY=1 DO_NOT_TRACK=1 npx --yes skills find <words>`. Show the owner what was found, and install a skill only after they say yes.

- `outlier-pulse` (from `mohcen56/ytb-research-skills`, MIT, installed after the owner said yes): finds YouTube Shorts that beat their own channel's normal views. Its data tool is `tools/yt.py`, changed here: `python3 tools/yt.py search "<words>" --shorts --region IN --hl hi --days 90` and `python3 tools/yt.py channel @name --shorts --days 90`.
  - The free YouTube key is a network secret of the cloud environment for the host `youtube.googleapis.com`, header `X-Goog-Api-Key`. The skill text talks about `tools/.env`: never use that. The secure form cannot save this header, so the owner adds the key on claude.ai, in this environment's settings under Network secrets. On error 400 or 403, ask them to check it there.
  - Free limit per day: 100 searches, and 10,000 units for everything else. `tools/yt.py` stops by itself at 80 searches a day, because the owner wants to stay inside the free limit. Never ask them for more quota or a card.
  - `tools/topics.py collect|list|normal` saves many searches, lists titles and compares with the channel's normal. YouTube mixes in many unrelated videos, so always read the titles before trusting a number.
  - Watching the videos (`youtube.com`) is blocked here, so the owner watches them. YouTube Shorts are a clue for Instagram, not proof.
- `viral-script` (from `hadi-a-azeez/viral-agent`, MIT, installed after the owner said yes): writes the script, with 3 openings and a picture for every line. **Use this one for every reel script.** Only this skill of its pack is installed, not the other four (their free voice is not for us: the voice is ElevenLabs through OpenRouter).
  - Changed here: it reads `voice.md` in this project, uses lakh and crore, and `lint_script.py` also checks Hindi and Hinglish. So never run `skills update` on it, that would remove the changes.
  - `voice.md` does not exist yet. It needs 3 or 4 lines typed by the owner the way they talk to a friend. The repository is public, so no private details in it.
  - Its length in seconds is only a guess for Hindi: measure the real voice.
- The owner's plugin `social-media-skills` (106 skills) is turned off in this project only, because the owner said "Turn off the plugin" (`.claude/settings.json`). It is still on their account for other projects. To bring it back: `claude plugin enable social-media-skills@synced --scope project`, only if the owner says yes.
- Showing web pages in the reels (the owner's idea: screen recordings or screenshots of the tool or GitHub page). **The owner approved this plan ("Agree with the plan"):** real pages as short proof shots of 2 to 4 seconds, about one third of the reel, one thing per shot with zoom and highlight. Only real results, and names, phone numbers and emails are hidden. No separate recording skill now: one skill for the whole look is chosen in step 3. Checked on 25 December 2026:
  - The browser here (Playwright) can take sharp phone-size screenshots. GitHub pages look right (the owner allowed the host `github.githubassets.com`): use a 432x768 mobile view at scale 2.5, which gives 1080x1920. Pictures inside a README may still be missing (host `camo.githubusercontent.com` is not allowed). Google Maps, LinkedIn, Canva and Claude do not open here, so the owner would record those.
  - `webreel` (`vercel-labs/webreel`, npm `webreel` 0.1.4, Apache-2.0) **works here**: real GitHub page, 1080x1920, 30 fps, sharp, about 9 seconds for a 5 second shot. The first test failed mostly because of Claude's own setup. The owner likes it ("these are really good can we use any of them"). Not installed yet, waiting for a yes. What it needs here:
    - Its own browser download is blocked: put a small script at `~/.webreel/bin/chrome-headless-shell/chrome-headless-shell-linux64/chrome-headless-shell` that runs `/opt/pw-browsers/chromium --headless --no-sandbox "$@"`, and set `FFMPEG_PATH`.
    - Its `type` step with a `selector` has a bug: in `webreel/dist/lib/runner.js` call `resolveTarget` there with only `selector` and `within`. Then typing worked 3 times out of 3. Typing without a `selector` did not work.
    - Use viewport 1080x1920 with `zoom` 2.5, and end every recording with a `pause` of about 1200 ms, or the last result can be missing.
    - It does not zoom in by itself: we add zoom and highlight when making the video.
  - `browser-video-recording` (`mengto/skills`) was only read, not tested: it is made for Mac and 4:3 video, and `webreel` already does the job.
- The skills we read that search Instagram itself all need a paid service (Apify, ScrapeCreators, Treg), so do not suggest them.

## What the owner said about the old work
- आधा दूल्हा (2D cartoon, 51 seconds): "it is a boring video", and "i dont like this 2d style video".
- लटका हुआ कुर्ता (script only): "i dont like the script".
- ₹1 ग़ायब (3D crime show): "it took to much time to create one video". No word on the video itself.
- दाम किडनैप (tiny 3D figures seen from above): no feedback given.
- डिब्बे में कोई और था (same style, story rules built on research): "i still dont like the video".
- The exact reasons are not known. Ask, do not guess. Claude gave high scores to scripts the owner did not like, so never use Claude's own scores as proof.
