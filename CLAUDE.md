# @vipulsingh_ai reels: rules for Claude

Hindi Instagram reels for **@vipulsingh_ai**. Write to the owner in simple English and keep it short.

## Status: fresh start (25 December 2026)
- The owner was not happy with the videos (their words are at the end of this file) and said: "clean up everything we will start from fresh". All old scripts, videos, styles, story rules and tools were removed.
- **The huge step, in the owner's words:** "i want you to help me find trending topics for insta reel, then do viral type of script writing, then creating amazing visuals, i mean everything from topic research to reel creating". The owner wants to decide the steps one by one, and then which skill to search for at each step.
- Claude recommended this order: 1 topic research (find reels that already won), 2 script, 3 visuals, 4 make and check, 5 learn from the numbers. The owner said yes to searching for a step 1 skill. **STOP: make no script, sample, style or video yet.** Present one recommendation for each step, then wait for their yes.
- Do not bring back old work or old ideas on your own. It is in Git, commit `76efc3b`, if the owner asks for something from it.

## Topic (the owner asked to remember this)
**ग्राहक का दिमाग़: why people buy, and why they don't.** It also covers marketing, lead generation and go-to-market.
- For solo and budding entrepreneurs and small brands in India: shops, home businesses, salons, tiffin services, coaching classes, food brands, freelancers. Not mainly app or SaaS founders.
- Goals: many followers, and trust.
- Mix approved by the owner, per 10 reels: 4 why people buy, 3 marketing, 2 lead generation, 1 go-to-market. Every reel opens with why people buy and ends with one thing to do.

First 10 topics (proposed by Claude, not yet confirmed one by one; 1 to 3 were already made once as reels, now removed):

| No. | Topic | Group | What the viewer can do |
|---|---|---|---|
| 1 | ₹499 or ₹500 | Why people buy | Take ₹1 off only where the first digit changes |
| 2 | "DM for price" loses customers | Leads | Write "शुरू ₹___ से" |
| 3 | A photo from the internet makes the real product look bad | Marketing | One honest photo near a window |
| 4 | Following the customer around the shop | Why people buy | Be near, don't follow |
| 5 | A जलेबी stall outside a gym | Go-to-market | Choose whom and where before what |
| 6 | Two chai stalls, one crowd | Why people buy | Show what sells most |
| 7 | A board with 40 things on it | Marketing | One thing in big letters |
| 8 | 300 asked the price, 0 bought | Leads | Three questions that find the serious buyer |
| 9 | "सोच के बताता हूँ" | Why people buy | Ask what they are thinking about: price, time or trust |
| 10 | "नमस्ते दोस्तों" | Marketing | Start with the customer's problem |

Facts found so far (read again before using):
- 1: https://www.kellogg.northwestern.edu/academics-research/research/detail/2003/effects-of-9-price-endings-on-retail-sales-evidence/
- 2, mixed results: https://www.news.iastate.edu/news/researchers-find-when-retailers-wait-reveal-prices-shoppers-fill-blanks
- 4, mixed results: https://phys.org/news/2021-08-proximity-salespeople-consumers-behavior.html and https://www.emerald.com/insight/content/doi/10.1108/EJM-04-2022-0250
- 6: https://www.nber.org/papers/w13516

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

Step 1 search, 25 December 2026. Nothing installed yet, waiting for the owner's yes:
- **Recommended: `outlier-pulse` from `mohcen56/ytb-research-skills`** (free, MIT, about 840 installs) with its tool `tools/yt.py`, which `skills add` does not copy. It finds YouTube Shorts that beat their own channel's normal views. It needs a free YouTube Data API key: ask for it with the secure form, never in the chat (the skill's own `.env` file is not needed). The host `www.googleapis.com` works from here. Watching the videos (`youtube.com`) is blocked here.
- Every skill found that reads Instagram itself needs a paid service (Apify, ScrapeCreators, Treg and others), so do not suggest them.

## What the owner said about the old work
- आधा दूल्हा (2D cartoon, 51 seconds): "it is a boring video", and "i dont like this 2d style video".
- लटका हुआ कुर्ता (script only): "i dont like the script".
- ₹1 ग़ायब (3D crime show): "it took to much time to create one video". No word on the video itself.
- दाम किडनैप (tiny 3D figures seen from above): no feedback given.
- डिब्बे में कोई और था (same style, story rules built on research): "i still dont like the video".
- The exact reasons are not known. Ask, do not guess. Claude gave high scores to scripts the owner did not like, so never use Claude's own scores as proof.
