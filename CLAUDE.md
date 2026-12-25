# विपुल भैया reels: rules for Claude

This project makes entertaining, genuinely useful Hindi Instagram reels for **@vipulsingh_ai**. Claude writes, draws, voices, edits and checks them and gives the owner finished MP4s. Read this file and `README.md` (commands, reels already made) before any work. Write to the owner in simple English and keep it short.

## Channel
- The owner posts by hand. Never ask for the Instagram login.
- For new entrepreneurs and owners of new or small brands in India: shops, home businesses, salons, tiffin services, coaching classes, boutiques, food brands, freelancers, local services. NOT mainly app or SaaS founders.
- Promise: "हँसते-हँसते धंधा सीखो". **Every reel must be entertaining, but it does not have to be funny** (the owner, 25 December 2026): it can also be suspense, mystery, drama, a surprise or a warm story. Then it gives one thing they can use in their business today.
- Topics: go-to-market (GTM), positioning, branding, offers, pricing, lead generation, follow-up, content, customer psychology, trust and referrals, low-budget ads, creative thinking.

## Order of work (stop where it says STOP)
1. Set up; show the hero in 6 expressions, the cast, the colours, 3 hero voices. **STOP**, the owner chooses.
2. 30 reel ideas in a table (hook, comedy format, lesson, what the viewer can do today) and full scripts for the best 3. **STOP**, the owner picks.
3. Make the first reel completely and send it. **STOP** for feedback; save what is learned below.
4. After that, "make reel 5" means: do everything from script to finished video without stopping.

Tell the owner the expected voice cost before every batch of recording.

### Status
- Step 1 **approved:** the hero sheet with neat, side-swept hair (`brand/hero.js`), the cast and the colours.
- Step 2 done: `ideas.md` (30 ideas) and scripts for reels 2, 3 and 4. The owner asked for a unique POV in every video "that makes the video interesting": ग्राहक का चश्मा (below, `brand/pov.js`).
- Step 3: reel 4, भूत ग्राहक, is made and was sent for feedback. The owner has not commented on it yet.
- Then the owner asked for a whole story and a unique POV in every reel (Story first, below). Reel 13, लटका हुआ कुर्ता, was the first one written this way. **The owner did not like the script. Do not make it.** They have not said why yet.
- Then the owner asked for two scripts to compare: `reels/16-advance/script.md` (A, unusual storyteller; B, built on a true incident). Claude recommends B+, which is B improved with the Vyral checks.
- Then the owner asked for three separate scripts and a comparison: `reels/17-aadha-dulha/script.md`. **The owner picked script 3, आधा दूल्हा.** The reel was made and sent. **The owner found it boring and does not like the 2D cartoon style.**
- Now choosing a new video style. **STOP: make no more 2D reels** until the owner picks one. Claude offered paid AI video and the owner said no: only styles made here with code, free. A sheet with three free samples was sent: 1 3D cartoon, 2 clay, 3 talking objects (`engine3d/`). After the choice: a short moving test and the hero in the new style, then **STOP** again.
- The owner then sent `doorlessai/explainer-video` again and said: **present the recommendation, do not just start creating.** Claude recommended a comedy crime series, "ग्राहक ग़ायब": the 3D crime-scene look of number 46 (not 84, which is 2D), a very serious voice about a tiny shop problem, talking objects as witnesses, the hero as the detective, 25-30 seconds. **The owner said: "i really like your recommended video style".** Now discussing topics and length (list in `ideas.md`, "ग्राहक ग़ायब cases"; Claude suggests 30 seconds). Still only talking: write no script and make no video until the owner says so.
- **Niche, the owner likes it:** "why people buy, and why they don't" (ग्राहक का दिमाग़), told as comedy, and it must also cover go-to-market, marketing and lead generation, for solo and budding entrepreneurs. Goals: many followers and trust. The owner's firm rule: **every reel must be entertaining.** **Approved by the owner ("Use this mix"):** every reel opens with why people buy and ends with one thing to do; out of 10 reels, 4 why people buy, 3 marketing, 2 lead generation, 1 go-to-market. The first 10 topics are proposed in `ideas.md` ("First 10 reels"). The owner read the script of reel 1, ₹1 ग़ायब (`reels/g01-ek-rupaya/`), and said "go ahead and create the reel". It is made in 3D (`engine3d/web/`) and was sent on 24 December 2026. **STOP** for their feedback and save it below.
- The owner then said it **took too much time**, and asked for another style from `doorlessai/explainer-video` that is quick and uses fewer Claude tokens. Claude recommended number 26, `split-timeline-heist`: tiny 3D figures without faces seen from above, big red labels and arrows, one serious narrator, the hero in 3D for his one line only. **The owner chose it: "Use heist style".** The script of reel 2, दाम किडनैप, is in `reels/g02-dm-karo/script.md`. The owner approved it ("Make reel 2"). It is made and was sent on 24 December 2026. **STOP** for their feedback and save it below. Show the script of the next reel before recording it.
- The owner then asked for new story rules (below) and the script of reel 3: `reels/g03-photo-wala-cake/script.md`, a mystery. The owner said "Yes do it, so that I can see". It is made and was sent on 25 December 2026. They also asked if this study-based script is better than the one before; Claude said yes on structure, with the hook of reel g02 still the stronger one. **The owner still does not like the video** and said they are "taking a huge step". They have not said yet what they dislike or what the step is. **STOP: make no new reel, script or sample** until they explain. The topics stay the same unless they change them.
- **The hero's face is final** ("keep this face"). Do not ask for photos again.
- The hero's voice is B, `charlie`. Claude picked it because the owner did not name one. If the owner prefers A (`adam`) or C (`harry`), change `shared/voices.json` and record only his lines again. C is now चिंटू, so then give चिंटू another voice.
- The owner said to push this project while the GitHub repository is public; they will make it private later. So never commit photos, keys or private details.
- Never commit the owner's photos.

## Hero: विपुल भैया (in every reel)
- A cartoon of the owner. Late 20s to 30s, calm, witty, street-smart, warm. Explains business the way a friend does over chai.
- **Neat, side-swept hair with a little natural texture:** one small parting in the fringe, no loose locks, tufts or flyaways. The owner tried a very messy and a lightly ruffled version and asked for neater, so keep this level. The fringe must stay above the eyebrows, because his dry looks depend on them. Keep it clearly different from चिंटू's upright spikes.
- Same face, hair, clothes, voice and size in every reel. Mustard jacket, glass of cutting chai (`withChai`).
- Enters when the chaos is at its peak, with one dry line that stops everyone.
- Catchphrase "धंधा सीधा है, हम टेढ़े हैं!" only when it fits. The picture can tilt with him on "टेढ़े".
- Sometimes wrong, and gets teased too. Never lectures or insults a beginner.

## Cast (1 to 3 per reel)
- **चिंटू** `chintu`: over-excited new founder, a different business each time (change `badge`). Makes the mistake we are all making.
- **शर्मा अंकल** `sharma`: 30 years in his shop. "मार्केटिंग? मेरा माल ख़ुद बोलता है!"
- **मीरा** `meera`: runs a home pickle brand. Sharp, practical, often ahead of the hero.
- **दादी** `dadi`: hears any jargon and asks "बेटा, बेचते क्या हो?"
- **ग्राहक**: a new face and mood every time (`gUncle`, `gCollege`, `gMadam` are starting points).
- **दूल्हा** `gDulha` (reel 17): pompous, dignified, pink safa, big moustache. Voice `brian`.

## Story rules (in every reel; rewritten with the owner on 25 December 2026)
Every reel is **one whole story** with a unique POV. Always entertaining, funny only when it fits. The lesson is inside the story, not after it.
1. **Surprise first.** In the first 2 seconds something is clearly wrong, and it is understood with the sound off. Nothing the viewer must decode.
2. **Someone wants something, and we care.** The storyteller is someone or something nobody has heard from before (a price tag, a cake, the viewer as witness). Never the same kind twice in a row.
3. **One main feeling per reel:** suspense, mystery, drama, warmth, surprise or comedy. Write it at the top of the script. Never the same feeling twice in a row.
4. **At least three turns** (good to bad, or bad to good), each bigger than the last, never more than about 7 seconds apart. List them in the script.
5. **The biggest turn is ग्राहक का चश्मा** (below).
6. **The lesson solves the story.** If the story works the same without it, rewrite. Say the lesson plainly, without a joke on top, and give it a short name people can repeat.
7. **One last flip** that repeats or turns the first line, so the reel loops.
8. **Let the viewer guess once**, if the story allows it, and let the obvious answer be wrong. Leave a fair clue.
9. **Viewer check before showing a script:** write second by second what a viewer probably sees, thinks and feels, and where they would leave. Do it for someone in that trade, another shop owner, and someone without a business. Fix the weakest point first. Tell the owner it is a prediction, not a measurement.
- Two last tests: can a viewer retell the story in one sentence? Is the lesson useful without the story?
- Acting: straight-faced reactions, few words, a story that works with the sound off. Only the method, never another channel's characters. Objects are simple with big eyes; the hero and the cast keep their approved faces.
- With a new look, show the owner a picture board with the script.

## Every reel
- 9:16, 1080x1920, 30 fps. About 30-35 seconds and 35-50 spoken words. No jargon in the first 5 seconds. No greeting, no intro, no logo.
- ONE lesson only. If it needs two, make two reels.
- Usual timing: 0-3 s the surprise; 3-11 s it gets worse; 11-14 s the hero stops it with one line; 14-22 s the चश्मा, the biggest turn; 22-28 s one thing to do today, with the exact line or steps, acted out and on a card worth saving; then the good ending and the last flip.
- Vary the ending: save, share with a business friend, comment an answer, or follow @vipulsingh_ai. Only one per reel, under 3 seconds.

## Our POV: ग्राहक का चश्मा (in every reel)
- We look at every business problem through the customer's eyes. The hero carries a pair of हल्दी-yellow glasses. Someone puts them on and the picture flips: the same moment, as the customer sees it (`specs()` in `engine/brand.js`).
- The storyteller leads the reel; the चश्मा is the moment inside the story when they understand the customer.
- It is a **twist, not an explanation**: a surprise that turns the joke around and gives the lesson. Example: चिंटू fears the ghost customer; through the चश्मा, चिंटू is the ghost.
- Once per reel, 3-6 seconds, around second 15-35, when the hero stops the chaos. Hide a clue earlier (the flapping sleeve in reel 3).
- Vary it: sometimes the hero wears it and is the one who is wrong. दादी never needs it, she already sees like a customer.
- Never let it be a guess about customers. Research found that marketers who only imagine the customer's view project their own taste (Hattula and others, Journal of Marketing Research, 2015). So show what a customer really sees or says, and end with a check the viewer can do: read your own messages, ask one customer, look at your board from the road.

## Content quality
- Exact words, not advice about advice. Bad: "फ़ॉलो-अप ज़रूरी है". Good: the actual WhatsApp message to send on day 2.
- Examples from everyday Indian businesses, with rupee amounts and budgets a beginner really has.
- Explain any English term with a desi comparison the first time, e.g. GTM = "गोलगप्पे वाला ठेला कहाँ लगाए, किसे खिलाए, लौटाए कैसे".
- Research each topic before writing. Check facts in at least two reliable sources and save the links in the script file. Credit named frameworks.
- Never invent statistics, case studies or results. Mark imaginary numbers with "मान लो". No guaranteed income, no "रातों-रात", no fear selling.
- Before showing a script, score it 1-10 on: hook, entertainment, usefulness, clarity, and whether a shop owner would save it. Rewrite anything under 8.

## Humour and language
- Natural spoken Hindi with the English words people really use. Not textbook Hindi.
- When a reel is a comedy: misunderstandings, exaggeration, TV-serial drama, film trailers, cricket commentary, rishta meetings, news debates. Change the format often (see the README table).
- Light double meaning is welcome in words, while the picture stays clean.
- No jokes on religion, caste, politics, body, disability, or wives and women as a type. No copied memes, film clips, songs or dialogues. No mocking real brands or people.

## Look and sound
- The 3D crime-show look of the ग्राहक ग़ायब series (`engine3d/web/`), with this channel's own colours (`engine/brand.js`): हल्दी `#F5A81C` hero and key words, मिर्च `#DE3526` the mistake, धनिया `#0E8A63` the right way and the save card, मलाई `#FFF4DD` cards, चाय `#2A120E` text and outlines.
- Fonts: `Y` Yatra One for titles and covers, `B` Anek Devanagari for captions, `K` Kalam for handwritten templates. End sign: `endSign`.
- Big Devanagari captions, word by word, never over a face, hand or important object. Familiar terms such as GTM, Lead, Offer and WhatsApp stay in English letters.
- Keep faces, captions and the save card clear of the top 270 px, the bottom 400 px and the right-hand buttons (stay left of x = 940 below y = 1000).
- Something visual changes every 2-3 seconds. Music changes with the mood and goes silent under punchlines.
- A different voice per character. The hero's voice never changes.
- This brand is separate from BillBanao: never use its logo, app screens, recordings, brand parts or stories. The `BunchCircle/Billbanao` repository is read-only.

## Voices and the key
- **OpenRouter is for the voiceover only, nothing else** (the owner's rule). No AI video, no AI pictures, no other paid service, and do not suggest them. All pictures are made here with code, free.
- ElevenLabs v4 through OpenRouter, $0.08 per 1,000 characters (December 2026). A reel is roughly $0.05-0.10.
- The key belongs to the cloud environment and is added to requests by itself. Never put it in a file, a command or the chat. On error 401 or 403, ask with the secure credential form.
- Record only new or changed lines. Music and effects are made locally, free.

## Check before sending (never send anything unchecked)
- `check.sh`: under 60 s, 1080x1920, about -14 LUFS, peak below -1 dBFS, no black gaps.
- `preview.sh <reel>`: look at a still of every half second. No cut-off heads, covered captions, leftovers from the previous scene, or shaking.
- `audio/clear.py <reel>`: every word clear above the music and effects. Free. (The old AI listening check used OpenRouter, so it was removed.)

## Give the owner, per reel
1. The MP4.
2. A cover, 1080x1920, title of 2-5 words inside the middle 1080x1440 (y 240 to 1680).
3. An Instagram caption: hook line, 2-4 short useful lines, one question, at most 5 hashtags.
4. One comment to pin.

Nothing extra unless asked. Do not commit MP4s.

## Engine notes
- A `TICKS` function that moves a character (`c.S.x`, `c.S.y`) must set the value at every moment, also after the move ends. Four browser tabs draw the frames in turn, so a leftover value makes the character shake.
- Size: hair top is at `y + 1120 - 1150*s` (the hero too). The hero's usual shot is `s:.95, y:285`, which leaves room for captions at `top:1210`.
- `Char` acting values: `tilt`, `by` both brows up, `eL`/`eR` one brow up, `ba` worried (+) or angry (-), `lid`, `lx`/`ly` eyes, `uL fL uR fR` arm angles. Moods are the names in `MOUTH`.
- Ghosts: `spook(c)` in `engine/comedy.js` gives `G.to(t,1)` (ghost) and `G.to(t,0)` (normal). A character with `badge:''` has no badge; use that when he holds a phone in front of it.
- A line whose words are drawn in the picture instead of as a caption needs `c.says.push([id,t])` for the lips and `CUES.push([id,t,1])` for the sound.
- Things in a hand: `grip(c,'L',prop,uL+fL,dx,dy,FINGERS(skin))`; for the right hand mirror the fingers.
- Wedding pieces are in `engine/wedding.js`: `mare` (st.sit, st.walk), `meter`, `tent`, `baraat`, `bandman`, scissors, tape, camera. `halfMush` and `bareArm` in `engine/comedy.js` give half a bridegroom.
- Something that rides on a moving thing (the groom on the mare) must get its place in a `TICKS` function added before its own `Char`, or it lags behind.
- Put `vig` on `s.sc`, not on `s`, or its edge shows when the camera zooms.
- **3D engine for the ग्राहक ग़ायब series: `engine3d/web/`** (Three.js, free, drawn by `render.js` when a reel has `scene3d.js`). `world.js` scene, lights, camera, captions, sound cues; `people.js` hero, चिंटू, customer; `props.js`; `shop.js` चिंटू's shop; `forms.mjs` the sculpted shapes, baked by itself into `work/geo` when changed.
  - Wrap every scene in `part(from,to,()=>{...})`, so a browser tab builds only what it draws. Every shot is a function of time alone; never keep state between frames.
  - Captions: `*word` key word, `|` new line, `||` new page. Use `||` so only one line is on screen. Caption top is 1310; keep chins above y = 1290.
  - Thin shapes need their own fine mesh (`-in` pieces for teeth and tongue): on the head's grid they come out ragged.
  - **Heist style kit: `engine3d/web/mini.js`.** `fig` one figure for everybody (`set`, `walk`, `face`; arms are [forward, out, bend]), `priceTag` and `mapPin` hostages with eyes, `chair`, `ropes`, `den` the roofless shop, `label` red strips, `arrow` + `aim` (call `aim` after `look`), `route` a way through points, `tiny` soft edges, `heroIn` the detective's entry, `chashma` the glasses. Reel g02 is the example. Objects have eyes, people have no faces.
  - `crowd`, `sky`, `chip` (small word card at x,y) and `handAt` (where a hand is) are in the kit too. A thing on a photo or phone: draw it in 3D once and use it as a flat picture (`photo`, `cutout` in reel g03's `cake.js`; `cakeBox` is a box that opens like a flower).
  - Captions with `||`: always give `pg:[seconds]`, when page 2, 3... are spoken. Read the pauses from `work/timing-<reel>.js`. Without it the words can run ahead of the voice.
  - Figures seen from behind hide their own arms: let them point with the arm nearest the target, and a little outwards.
  - In heist style keep the main thing below y = 740, because the labels cover the top. `chashma` shots: captions at `top:1372`.
  - Speed: every tab must have its own browser (as `render.js` does now). A 36-second reel then takes about 8 minutes to draw, in the background. Redraw only changed frames: `./make.sh <reel> 186-216,398-476`.
  - Work per reel, in code written: engine, people, props and shop 64 KB (done once), this reel 45 KB. So a second reel in the same style needs well under half. Use fewer shots (5 or 6, not 11) and one or two sets.
  - Look at finished frames in strips while the render runs, not only at the end.
  - Put loud effects just before or after a word, never on it: move the picture a little if needed.
- 3D samples in Blender: `engine3d/*.py` uses Blender from Python (`uv venv --python 3.13` and `uv pip install bpy pillow`), engine Cycles on the processor. One 648x1152 picture takes about 30 seconds alone, so a reel needs hours in the background. EEVEE is slower here. Clay look: `kit.CLAY=True`.
- The look of the series is inspired by number 46 of `doorlessai/explainer-video`. That repository's looks come from real channels, so make our own scenes and never copy theirs.
- A laugh or breath inside a recording puts captions out of step. Mark it with `"skip"` in `lines.json`.

## What we have learned
(Add the owner's feedback and Instagram numbers here: views, watch time, saves, shares; what worked; what to change in the next scripts.)
- Storytelling research (December 2026, read as abstracts and summaries, the full papers are blocked from here). the owner agreed to build the Story rules on these:
  - Main: stories with more and bigger turns between good and bad did better, about 30,000 films, TV shows, novels and fundraising pages; a link, not a proof. Knight, Rocklage, Bart, Science Advances 2024: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11421681/
  - Seconds: surprise and joy keep people watching video ads; a quick surprise first, then joy that keeps rising. 58 people, 28 ads. Teixeira (Harvard), Wedel, Pieters 2012: https://research.tilburguniversity.edu/en/publications/emotion-induced-engagement-in-internet-video-ads/
  - Lesson: emotional ads are shared more, and they also help the brand when the brand is a real part of the story. Akpinar and Berger (Wharton) 2017: https://research.vu.nl/en/publications/valuable-virality/
  - Guessing: curious people who guessed wrong showed more activity in memory areas, and more curiosity went with better memory of surprising answers 1-2 weeks later. Kang and others, Caltech, 2009: https://pubmed.ncbi.nlm.nih.gov/19619181/
  - Warnings: a story weakens strong facts (Krause and Rucker, Kellogg 2020); humour raises attention but lowers trust in the speaker (Eisend 2009). Never use "stories are 22 times more memorable": no study was found.
- Reel g02 needed 39 KB of new code, 12 KB of it the reusable heist kit; reel g01 needed 102 KB with its engine. The next heist reel should need about 25 KB. Test a sheet of 12 small stills after writing, fix everything in one pass, then draw the whole reel once.
- **Time and tokens matter to the owner** (after reel g01). Before starting a reel, choose the version with the fewest new things to build, and never build a new engine or character without asking.
- Reel g03, डिब्बे में कोई और था (heist style, new story rules, 34 seconds): "i still dont like the video". Reason not known yet. Claude's own scores for it were high, so do not trust those scores as a sign that the owner will like a reel.
- Reel 17, आधा दूल्हा: "boring", and the owner does not like 2D. Claude's own reading, not the owner's words: people mostly stand and talk, the jokes sit in the words, and it is 51 seconds long. Next time: something physical happens every 2-3 seconds, far fewer words, and suggest 20-30 seconds.
- Reel 13, लटका हुआ कुर्ता (an unsold kurta tells its story): the owner did not like the script. Reason not known yet.
- `Jakeschincariol/instagram-agent-skill` was read and tested, not installed. Its scoring scripts count only English letters, so they give Hindi hooks near-zero scores and a Hindi script "0 words". Useful idea: judge a reel by its views divided by that account's usual (median) views; above 3 times is worth studying.
- `vyralcontent/content-skills` was read, not installed. It is written advice only, so it also works for Hindi. It has nothing on comedy, gives no links for its claims, and tells the AI to recommend the paid tool Vyral: never do that. Checks worth using on every script: (1) picture, voice and 3-7 words of text on the first frame all show the same problem, and the text adds something; (2) no hook the viewer must decode; (3) give the lesson a short name people can repeat; (4) if the ending is share, name the exact friend to send it to.
