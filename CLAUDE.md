# @vipulsingh_ai reels: rules for Claude

Hindi Instagram reels for **@vipulsingh_ai**. Write to the owner in simple English and keep it short.

## Status: fresh start (25 December 2026)
- The owner was not happy with the videos (their words are at the end of this file) and said: "clean up everything we will start from fresh". All old scripts, videos, styles, story rules and tools were removed.
- **The huge step, in the owner's words:** "i want you to help me find trending topics for insta reel, then do viral type of script writing, then creating amazing visuals, i mean everything from topic research to reel creating". The owner wants to decide the steps one by one, and then which skill to search for at each step.
- Claude recommended this order: 1 topic research (find reels that already won), 2 script, 3 visuals, 4 make and check, 5 learn from the numbers. Step 1 is done: the topics were checked against real view counts, and the new list is in `topics.md`. **The owner approved the list.** Step 2, script: the skill `viral-script` is installed. Step 3, visuals: **the look is approved** (see "Rules for every video"). **Script 1 is approved** (`viral/khali-stool/`, opening 1). The owner said about the draft: **"I like the draft"** (story, look, voices, speed and sound as they are: do not change them without asking). Then they chose screenshots of real web pages in place of a screen recording. These are in, and the finished reel was sent with its YouTube title and description (`viral/khali-stool/caption.md`) and a drawn cover with Hindi words, chosen by the owner. **Open:** the owner's yes to the finished reel, then they post it by hand. Still useful: lines in their own way of talking (`voice.md`). **Reel 2:** the owner said "Create reel" (26 December 2026). The script is written (`viral/ek-badlav/`, topic 3, tool `client-red-flags`, tested in `tool-test.md`) and was shown to the owner. **STOP: no voice and no drawing for reel 2 before their yes to the script.** Present one recommendation for each step, then wait.
- Do not bring back old work or old ideas on your own. It is in Git, commit `76efc3b`, if the owner asks for something from it.

## Topic (changed by the owner on 25 December 2026)
**Lead generation and sales: practical things people can really do.** In the owner's words: "my topic is not why people buy my topic is lead generation related practical things that users can actually do for lead generation, for example telling about famous tools, github repo, claude skills, scrappers, softwares", and "practical things that someone can actually perform and can get real benefit quick".
- **AI is the main angle:** "specially our content should be more around how AI can help in lead generation and sales".
- For young and budding entrepreneurs. The old topic (why people buy), its mix and its 10 topics are cancelled.
- **Who it is for, approved by the owner ("Service first"):** service businesses first (freelancers, small agencies, consultants, coaches, agents), about 7 of 10 reels; 2 for product sellers; 1 on a GitHub repo or Claude skill that needs no coding.
- First 10 topics are in `topics.md`, checked against real Shorts and approved by the owner. Say "customer" or "client" in titles, not "lead".
- Claude's proposed rules for this topic, not yet approved: one reel gives one result, not a list of tools; try every tool before showing it and show the real result; say when it is free, when it costs money and what can go wrong.
- Careful with scrapers: many sites forbid them and can block accounts, and India has privacy rules. Check the tool's rules and the law before each such reel. Never teach bulk spam or collecting private people's data.

## Rules for every video (approved by the owner on 25 December 2026)
The owner saw the test shot and said: "its a really good insight you can save it as rule for video generation, and the video that you created is really nice i like it". They also asked for it to be made faster.
1. **Story:** it starts in the middle of the worst moment, and the last line turns the story around.
2. **Speed:** a new picture every 2 to 3 seconds. The camera holds, makes one fast move, then holds again.
3. **Look:** people drawn with black ink lines, inside deep places with strong light and shadow, with yellow captions. This is the look of `look-test/`.

**How to make it fast.** The 5-second test shot took 9 minutes: about 2 for the idea, 3 to write the pen, the person and the room for the first time, 1.5 to find and fix faults, 2 to draw it (three full drawings, one was enough), and the rest to save and send. So:
- Take the pen, light, captions, camera and people from `look-test/`. Build new only what the story needs: at most 2 people and 2 places in a reel. Keep each finished person and place for the next reels.
- Finish the script and the picture for every line first. No new ideas while drawing.
- Write all scenes, then `node render.mjs check` (about 5 seconds, one sheet with 5 small pictures per second). Fix everything in one go, and look at 2 or 3 single pictures in full size.
- Draw the full video only once, at the end, in the background. About 4 seconds of drawing for 1 second of video.
- Do not spend more time on faster drawing: measured, 80% of it is the 3D light, and simple tricks did not help.
- The owner asked about C++ and about a rented graphics card (RunPod). Measured for a 60-second reel: drawing takes about 3.5 minutes here, and about 1.2 minutes with a perfect graphics card. So it saves about 2 minutes, and starting the rented computer takes about as long. Recommended: not now, only if many reels are drawn in one go.

**How to make a reel now** (`viral/khali-stool/` is the example):
- `script.json` (words), `voice.json` (who says what, captions, pauses), then `python3 parts/voice.py viral/<reel>` (paid, tell the cost first), `python3 parts/timing.py viral/<reel>`, `main.js` (one line for every shot, on the times of the voice), `node parts/render.mjs viral/<reel> check`, `python3 viral/<reel>/mix.py`, and once at the end `node parts/render.mjs viral/<reel>`, then `mix.py` again, it joins picture and sound. To change only some seconds: `node parts/render.mjs viral/<reel> part 30-48`.
- **Screenshots of real pages:** write `pages.json` (link, first and last text, names to cover, words to mark), then `node parts/pages.mjs viral/<reel>`. It closes pop-ups, covers the names and gives the places for the yellow marker. Draw them with `page()` in `main.js`. A page must be opened and read first: is it still there, how old is it, does it prove the line? One of three pages was 2 years old and one was blocked. New sites need the owner's click to be allowed (`update_environment`), so ask for all of them in one go.
- **Voices the owner liked in reel 1:** storyteller `brian`, काका `bill`, girl `jessica` (`voice.json`).
- **Parts ready to use again:** photographer (`look-test/man.js`: camera, sad, talk, hair, from behind), student (`parts/girl.js`: close, from behind, in a door, pointing hand, holding hand), studio with a door that opens, afternoon and evening (`look-test/room.js`), pink city street at night with hotel, exhibition, jewellery shop and lights that go on (`parts/city.js`), sounds and music (`parts/sound.py`). In `main.js`: wall of photos, price tag, note paper, page with a cover over the name, two people in laptop light, light from a door.
- **Check list from mistakes:** a missing `smile` broke the moustache (now it has a default); bodies must go below the picture edge; captions sit at 1505, so nothing important between 1440 and 1570; signs and papers between 220 and 1400; no bounce on big things that slide in; `back()` jumps past its end; the voice must be 11 dB above music and effects (`mix.py` prints it).
- OpenRouter error 402 means the credit is used up. A new key was saved by the owner on 25 December 2026.

**Real minutes of reel 1:** 20 minutes from the owner's yes to the checked draft, 2 of them for one film drawing (it was drawn twice, because of one bounce). Voice about 9 cents. By feeling, not measured: the slowest part was drawing new people, places and hands for the first time. Next time, write down the clock at each step.

**After every reel, so the next one is faster** (the owner asked if the time will improve; Claude does not train itself, only what is saved here carries over):
1. Keep every finished person, place, movement, camera move and sound as a part that can be used again.
2. Every mistake found becomes one line in a check list, and an automatic check where possible.
3. Write down the real minutes of each step: plan, new drawings, scenes, voice, tool page, sound, fixing, drawing. Tell the owner the slowest step.
4. Write down what the owner liked and did not like, in their own words, and later the Instagram numbers.

## The style the owner wants (25 December 2026)
In their words: "i want my reel to be a ZelvaStudio/shorts style(the animation, scripting, the fast visuals and video direction everything). whole story around a pain point that our hero product(github repo, software or any tool) is solving. The story starts (a very interesting and engaging story) then our hero product entry (explaining and showing our hero product) then name of our product. This is just a rough ideas what i want."
- **The look** (YouTube channel `@ZelvaStudio`, seen in still pictures only, because `youtube.com` is blocked here): people drawn in 2D with black ink lines, flat colours and strong faces, inside deep painted places with real light, shadow and blur. One strong light, warm against blue. Yellow captions of 1 to 4 words at about 78% of the height.
- **The pace,** measured by others: a new picture every 2 to 3 seconds. The camera holds, makes one fast move, holds again. It starts in the middle of the worst moment, and one last line turns the story around.
- **What clashes with the owner's rules:** the free kits that copy this look use paid AI video (one says about $6.30 for 80 seconds). The owner's rule is no AI video, so do not suggest it. How Zelva itself makes the videos is not known. Zelva runs 77 to 119 seconds, ours stay under 60.
- **Claude's recommendation:** draw it with code (Three.js, free): 2D ink people in a 3D world. Faces, hands and body movement will be simpler than Zelva's, say so. First only one test shot of about 5 seconds, without voice, to judge the look. **The owner said "Make the test shot", and it is made** (code in `look-test/`): a photographer says "थोड़ा मुस्कुराइए…", the flash goes off, and the stool is empty. **The owner likes it.** Keep the tool's name covered on screen until the end. People in the story are made up, so never call it a true story, but the pain and the tool's result are real.
- `look-test/`: `npm install`, then `node render.mjs check` (one sheet of small pictures), `node render.mjs 12,44` (single pictures) or `node render.mjs` (the video). All of it goes to `work/look-test/`. `ink.js` the pen lines, `man.js` the person, `room.js` the 3D place and light, `main.js` camera, cuts and captions.
- Take only the pace and the way of telling. Never copy Zelva's characters, stories, pictures or name.
- Skills read, not installed: `hieudvu/beomap-lab@zelva-animated` (MIT, text only: pace, camera, story) and `mromidev/claude-animated-shorts@cartoon-3d-short` (MIT, code for ink lines, light and blur, no AI video; made for Windows, some of its files are missing, and it holds pictures from another channel that must never go into this public repository).

## The owner's rules
- **No screen recordings. Use screenshots of the real web page we want to show** (the owner, 25 December 2026: "we will not use screenrecordings i think screenshot is fine"). Claude takes them. Do not ask the owner to record. Zoom, highlight and covers over names are added in the reel.
- **For every new video, write a title with 2 hashtags and a description with 3 hashtags, for YouTube** (the owner, 25 December 2026). Save them in the reel's `caption.md` and send them with the video. **Never use the signs < or > in a title, description or caption, YouTube does not accept them** (the owner, 25 December 2026). Write menu steps in words. Check before sending: `grep -n '[<>]' viral/<reel>/caption.md` must find nothing.
- **The words on the cover and the title are in Hindi, for every video** (the owner chose "Use Hindi", 25 December 2026; names and usual words like photo or customer stay in English letters). Chosen for reel 1: cover "90 दिन तक / कोई नहीं आया", title "वो ख़ाली कुर्सी की photo क्यों लेता रहा? 😨 #ClaudeAI #SmallBusiness".
- **Titles like ZelvaStudio, but in Hindi** (the owner sent a screenshot of 12 Shorts: "notice the title of each short i want our titles to be like this"): 5 to 8 simple words about the person in the story, not about the tool. It opens a question and does not answer it. Forms: "वो ... क्यों ...?", "उसने ... कैसे ...?", "उसने 90 दिन तक ...". Then one emoji that shows the feeling, then the 2 hashtags at the end. The words that matter come in the first 40 letters, the rest is cut off in the list. Their real examples: "She Ate Toothpaste for 39 Days 😨", "Why She Risked Her Son's Life 😨", "He Scammed The Wrong Cowboy 🤠".
- **For every new video, also make a cover like the covers in that screenshot** ("all are of same style pattern i want this type of cover for all of my video"). Send it with the video, the title and the description.
  - **First try, rejected ("no i dont like this created cover"):** flat blue background, yellow caption low in the picture, a cartoon tear. The mistake: it was copied from automatic stills (`oar2.jpg`), not from the real covers.
  1. **Words at the top:** 2 to 5 words in Hindi (font Poppins 800), a small first line and a huge second line, cream (or dark red, gold, navy), a little worn like print. The words say the drama, never the tool. **The head stands in front of the lower edge of the letters.** No yellow caption.
  2. **One person, big, in the middle,** with one strong feeling, drawn with black ink, and one object that tells the story.
  3. **Film light:** low golden sun from one side, blue and purple shadow on the other, a glowing edge around the person, dust in the air, paper grain.
  4. **A real place from the story behind, blurred,** that adds to the story (here the wall with 90 photos of the empty stool).
  5. Take only the style, never their characters, stories, pictures or words.
  - How to make it: `parts/cover.js` does the words, the light and the grain. The reel's `main.js` gives only the place, the person and the words in `window.cover()` (example: `viral/khali-stool/main.js`). Then `node parts/render.mjs viral/<reel> cover`, a few seconds, no cost. `manClose` has `eye`, `iris`, `tear` and `rough` for this.
  - To see their real covers: `https://i.ytimg.com/vi/<video id>/maxresdefault.jpg` (the cover is in the middle).
  - Check: 1080x1920, under 2 MB, and three looks: full, the Instagram grid (only y 240 to 1680 stays, no cut-off hair or text), and 209x313 next to the owner's examples. Every word must be readable, also the ones behind the head.
  - Guides from late 2026 say every verified channel can upload its own cover for a Short in YouTube Studio (Content, the Short, Edit, Thumbnail). YouTube's own help page was not seen.
- **Every reel must be entertaining. It does not have to be funny.** World-class content that really helps, with a unique POV and a whole story.
- **Present a recommendation first. Do not just start creating.** Show each script before recording.
- **OpenRouter is for the voiceover only.** No AI video, no AI pictures, no other paid service, and do not suggest them. Tell the owner the voice cost before each batch.
- **Time and tokens matter.** One reel must not take long to make.
- **No flat 2D cartoon style.** Ink people in a deep 3D place with real light are fine: the owner saw the test shot and likes it.
- The hero's face is final: `hero.png`. Do not ask for photos. Never commit photos of the owner.
- Never ask for the Instagram login. The owner posts by hand.
- Never write the key in a file, a command or the chat. On error 401 or 403, ask with the secure form.
- No jokes on religion, caste, politics, body, disability, or wives and women as a type. No copied memes, clips, songs or dialogues. No mocking real brands or people.
- Never invent statistics, results or case studies. Check facts and keep the links.
- BillBanao is a separate brand: never use its logo, screens, voices, parts or stories, and never change its repository.
- Reels: under 60 seconds, 1080x1920, about -14 LUFS, no black gaps, no shaking, no cut-off heads, every word clear. Check before sending. Do not commit MP4s.
- The GitHub repository is public for now, so no private details in it.
- **All work goes to the `main` branch** (the owner, 25 December 2026: "put everything to main branch", "Make main default"). After every commit, push the working branch and also `git push origin HEAD:main`. Never force it: if `main` has something newer, fetch and merge first. Changing the default branch is not possible from a session (GitHub answers 403), the owner does it in the GitHub settings.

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
- Showing web pages in the reels (the owner's idea: screen recordings or screenshots of the tool or GitHub page). **The owner approved this plan ("Agree with the plan"):** real pages as short proof shots of 2 to 4 seconds, about one third of the reel, one thing per shot with zoom and highlight. Only real results, and names, phone numbers and emails are hidden. One skill for the whole look of the reel is chosen in step 3, and it adds the zoom and highlight. Checked on 25 December 2026:
  - The browser here (Playwright) can take sharp phone-size screenshots. GitHub pages look right (the owner allowed the host `github.githubassets.com`): use a 432x768 mobile view at scale 2.5, which gives 1080x1920. Pictures inside a README may still be missing (host `camo.githubusercontent.com` is not allowed). Google Maps, LinkedIn, Canva and Claude do not open here, so choose another page that proves the line. Never draw a fake screen.
  - **Not used now, because of the rule "no screen recordings":** `webreel` (from `vercel-labs/webreel`, Apache-2.0, installed after the owner said "Install webreel"): records real public pages, 1080x1920, sharp, with a moving cursor, scrolling, typing (Hindi too) and clicks. **Run it only with `tools/record.sh <config.json> [name]`**: it sets everything up by itself in a new container, with the typing fix. The rules for it are at the top of its `SKILL.md`. Do not update it. `sharp` in `package.json` is moved to a safe version on purpose.
  - `browser-video-recording` (`mengto/skills`) was only read, not tested: it is made for Mac and 4:3 video, and `webreel` already does the job.
- The skills we read that search Instagram itself all need a paid service (Apify, ScrapeCreators, Treg), so do not suggest them.

## What the owner said about the old work
- आधा दूल्हा (2D cartoon, 51 seconds): "it is a boring video", and "i dont like this 2d style video".
- लटका हुआ कुर्ता (script only): "i dont like the script".
- ₹1 ग़ायब (3D crime show): "it took to much time to create one video". No word on the video itself.
- दाम किडनैप (tiny 3D figures seen from above): no feedback given.
- डिब्बे में कोई और था (same style, story rules built on research): "i still dont like the video".
- The exact reasons are not known. Ask, do not guess. Claude gave high scores to scripts the owner did not like, so never use Claude's own scores as proof.
