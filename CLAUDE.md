# @vipulsingh_ai reels: rules for Claude

Hindi Instagram reels for **@vipulsingh_ai**. Write to the owner in simple English and keep it short.

## Status: fresh start (25 December 2026)
- The owner was not happy with the videos (their words are at the end of this file) and said: "clean up everything we will start from fresh". All old scripts, videos, styles, story rules and tools were removed.
- **The huge step, in the owner's words:** "i want you to help me find trending topics for insta reel, then do viral type of script writing, then creating amazing visuals, i mean everything from topic research to reel creating". The owner wants to decide the steps one by one, and then which skill to search for at each step.
- Claude recommended this order: 1 topic research (find reels that already won), 2 script, 3 visuals, 4 make and check, 5 learn from the numbers. The owner said yes to searching for a step 1 skill. **STOP: make no script, sample, style or video yet.** Present one recommendation for each step, then wait for their yes.
- Do not bring back old work or old ideas on your own. It is in Git, commit `76efc3b`, if the owner asks for something from it.

## Topic (changed by the owner on 25 December 2026)
**Lead generation and sales: practical things people can really do.** In the owner's words: "my topic is not why people buy my topic is lead generation related practical things that users can actually do for lead generation, for example telling about famous tools, github repo, claude skills, scrappers, softwares", and "practical things that someone can actually perform and can get real benefit quick".
- **AI is the main angle:** "specially our content should be more around how AI can help in lead generation and sales".
- For young and budding entrepreneurs. The old topic (why people buy), its mix and its 10 topics are cancelled.
- **Still being discussed: who exactly it is for** (software and app developers, product businesses or service businesses). Claude's opinion, not yet approved: service businesses first (freelancers, small agencies, consultants, coaches, agents), about 7 of 10 reels; 2 for product sellers; 1 on a GitHub repo or Claude skill that needs no coding.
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

Step 1 search, 25 December 2026. Nothing installed yet. The owner did not answer about it and changed the topic, so ask again once the audience is decided:
- **Recommended: `outlier-pulse` from `mohcen56/ytb-research-skills`** (free, MIT, about 840 installs) with its tool `tools/yt.py`, which `skills add` does not copy. It finds YouTube Shorts that beat their own channel's normal views. It needs a free YouTube Data API key: ask for it with the secure form, never in the chat (the skill's own `.env` file is not needed). The host `www.googleapis.com` works from here. Watching the videos (`youtube.com`) is blocked here.
- The skills we read that search Instagram itself all need a paid service (Apify, ScrapeCreators, Treg), so do not suggest them.

## What the owner said about the old work
- आधा दूल्हा (2D cartoon, 51 seconds): "it is a boring video", and "i dont like this 2d style video".
- लटका हुआ कुर्ता (script only): "i dont like the script".
- ₹1 ग़ायब (3D crime show): "it took to much time to create one video". No word on the video itself.
- दाम किडनैप (tiny 3D figures seen from above): no feedback given.
- डिब्बे में कोई और था (same style, story rules built on research): "i still dont like the video".
- The exact reasons are not known. Ask, do not guess. Claude gave high scores to scripts the owner did not like, so never use Claude's own scores as proof.
