# History: what was made and decided

Not needed for a new reel. Look here when the owner asks about older work, or for the tools and scripts of old reels.

## Clean-up of 1 January 2027
The owner: "now do some cleanup and optimization in this whole project make sure not to delete any useful that will be required for creating our future, also delete the working branches and then push the updated version on main branch".
- **Removed:** `viral/scripts-17-21.md` (only a copy, every script is in its `script.json`), the 5-second test shot of `look-test/` (`main.js`, `index.html`, `render.mjs`; its drawings `ink.js`, `man.js`, `room.js` are used in every reel and stay), and `webreel` with `tools/record.sh` and both package files in the main folder (screen recordings, which the owner does not want).
- **Joined:** `plan-20.md` and `topics.md` are one file now, `topics.md`. `CLAUDE.md`, `making.md` and `chaipter-study.md` lost old rules that were against the new ones.
- **Kept:** all reels with their code, all scripts that were never made, the voices of reels 14 to 19, all skills that are used.
- **Branches:** the four working branches (`lucid-goldberg`, `nice-planck`, `tender-bohr`, `zen-faraday`) have nothing that `main` does not have. Deleting them from a session was refused (403), so the owner deletes them on GitHub, after making `main` the default.
- **Checked:** pictures of reels 17 and 19 and the sound of reel 19 are exactly the same before and after.
- **Bring anything back:** `git show 0e693a8:<file>` shows the old text, `git checkout 0e693a8 -- <file>` brings it back. In a new container first: `git fetch origin 0e693a8884c0233066993bef0a1d11e3a74f0bad`.
- **Names in the old texts below** (`plan-20.md`, `scripts-17-21.md`, `webreel`) mean these removed files.

## Clean-up of 30 December 2026
The owner: "now do some cleanup and optimization in this whole project, i have all the videos till 13th reels".
- **Removed, because the owner has these videos:** the voice recordings and page pictures of reels 1 to 9 and 11 to 13. Their words, texts, scenes and sounds are still here. Reel 10 is not made yet, so it is complete, and so are reels 14 to 18.
- **Also removed:** the easy files `scripts-11-15.md`, `scripts-16-20.md` and `scripts-29-december.md` (only copies, every script is in its `script.json`), the page pictures of six older scripts that were never made, and 17 copies of the same start page (now `parts/index.html`).
- **Bring anything back, free:** `git fetch origin 16fdf7cfc1f619f4f4b11b3036a001b0c08854e4`, then `git checkout 16fdf7cfc1f619f4f4b11b3036a001b0c08854e4 -- viral/<reel>`. `parts/voice.py` stops by itself for these reels, so their voices are never paid again.
- `CLAUDE.md` was 57 KB and is read in every session. It was split into `CLAUDE.md` (rules), `making.md` (how to make a reel) and this file. Nothing was thrown away: the old texts below are word for word.

- Two old notes that are not in the rules any more: topics 8 and 9 were made for shops, so tell them with a service business. Reels 1 and 2 were made before the rule of the spoken ending and have none.

## Status as it was written until 30 December 2026
- The owner was not happy with the videos (their words are at the end of this file) and said: "clean up everything we will start from fresh". All old scripts, videos, styles, story rules and tools were removed.
- **The huge step, in the owner's words:** "i want you to help me find trending topics for insta reel, then do viral type of script writing, then creating amazing visuals, i mean everything from topic research to reel creating". The owner wants to decide the steps one by one, and then which skill to search for at each step.
- Claude recommended this order: 1 topic research (find reels that already won), 2 script, 3 visuals, 4 make and check, 5 learn from the numbers. Step 1 is done: the topics were checked against real view counts, and the new list is in `topics.md`. **The owner approved the list.** Step 2, script: the skill `viral-script` is installed. Step 3, visuals: **the look is approved** (see "Rules for every video"). **Script 1 is approved** (`viral/khali-stool/`, opening 1). The owner said about the draft: **"I like the draft"** (story, look, voices, speed and sound as they are: do not change them without asking). Then they chose screenshots of real web pages in place of a screen recording. These are in, and the finished reel was sent with its YouTube title and description (`viral/khali-stool/caption.md`) and a drawn cover with Hindi words, chosen by the owner. **Open:** the owner's yes to the finished reel, then they post it by hand. Still useful: lines in their own way of talking (`voice.md`). **Reel 2:** the owner said "Create reel" (26 December 2026). **Script 2 is approved** ("Approve the script", `viral/ek-badlav/`, topic 3, tool `client-red-flags`, tested in `tool-test.md`), and the finished reel was sent with its Hindi cover, title and description (`viral/ek-badlav/caption.md`). The owner said about reel 2: **"I like it"**, and asked for fresh stories and characters in every reel (see the owner's rules). **Reel 3:** **script 3 is approved** ("Approve the script", `viral/sheesha/`, topic 7, रिया the bridal makeup artist and her mirror, tool `sales-objection-handling` from `mbfinotti/sales-skills`, tested in `tool-test.md`), and the finished reel (77 seconds, with the spoken ending) was sent with its Hindi cover, title and descriptions (`viral/sheesha/caption.md`). The owner said: **"I like reel 3"** (story, look, voices, spoken ending: do not change them without asking). **Reel 4:** **script 4 is approved** ("Approve the script", `viral/thand/`, topic 2, बबलू the AC repair person in December, told by his phone, the smiling customer as the loan caller, tool `review-mining` from `shawnpang/startup-founder-skills`, tested in `tool-test.md`), and the finished reel (78 seconds) was sent with its Hindi cover, title and descriptions (`viral/thand/caption.md`). The owner said: **"I like reel 4"** (story, look, voices, ending: do not change them without asking). **Open:** their look in the Google Maps app if a word can be searched in the reviews. `lead-research-assistant` was already the tool of reel 1: check the tools of all old reels before choosing one. **Reel 5:** **script 5 is approved** ("Approve the script", `viral/naqli/`, topic 6, नैना the freelance video editor without clients, told by her fake client, who is the smiling customer as a photo, with pause, undo, rewind and delete like in an editing program; रिया is the first real client; tool `upwork-proposal-writer` from `abullaisi/upwork-skills`, tested in `tool-test.md`), and the finished reel (78 seconds) was sent with its Hindi cover, title and descriptions (`viral/naqli/caption.md`). The owner said: **"I like reel 5"** (story, look, voices, ending: do not change them without asking). Tools used so far: `lead-research-assistant`, `client-red-flags`, `sales-objection-handling`, `review-mining`, `upwork-proposal-writer`, `reactivate` (6), `google-business-profile` (7), `speed-to-lead` (8), `proposal-builder` (9), `negotiation-concession-planner` (11), `review-response-writer` (12), `invoice-chase` (13), `pricing` (14), `canvas-design` (15), `pitch-the-fix` (16), planned: `sales-discovery-questions` (17), `deal-red-flags` (18), `marketing-psychology` (19), `never-split-difference` (20), `sales-enablement` (21), and for the kept scripts `contract-review`, the pack `small-business`, `linkedin-profile-optimizer`. Write the script first and show it. **No voice and no drawing before the owner's yes to the script and its characters.** Present one recommendation for each step, then wait.
- **20 new reels** (the owner, 26 December 2026: "i want you to create total 20new reels"): reels 6 to 25 are planned in `plan-20.md`, checked against real Shorts. **The owner approved the plan** ("Approve the plan", 27 December 2026). Five scripts at a time, each shown before voice and drawing. Scripts 6 to 10 are written, with tool tests and their people (`cast` in `script.json`): `viral/neeli-tick/` (ईशान, `reactivate`), `viral/naala/` (गुड्डू, `google-business-profile`), `viral/suitcase/` (कबीर, `speed-to-lead`), `viral/samosa/` (फ़रीदा, `proposal-builder`), `viral/bakri/` (सुमन madam, `landing-page-copywriter`). Their texts (`caption.md`) and page screenshots (`pages/`) are ready too. **The owner approved scripts 6 to 10 with their characters** ("Approve all five", 27 December 2026). **Reels 6, 7, 8 and 9 are made and sent** with cover, title and descriptions. **Open:** the owner's word on them. **Reel 10 waits:** the owner tests on a free Claude account that a shared page ("Anyone with the link") and its WhatsApp button open on another phone. Only then its voice is recorded.
- **Reels 11 to 15 are made and sent** with cover, title and descriptions (27 December 2026). The owner approved the five scripts with their characters ("Approve all five"): `viral/gulab/` (मधु आंटी the caterer, told by the last गुलाब जामुन, `negotiation-concession-planner`), `viral/cockroach/` (पिंटू from pest control, told by a cockroach father, `review-response-writer`), `viral/gullak/` (तारा the logo designer, told by her hungry clay money box, `invoice-chase`), `viral/deewar/` (लता दीदी the painter, told by a wall with ears, `pricing`), `viral/speaker/` (DJ जग्गी, told by his speaker, `canvas-design`, with a poster really made by its rules: `poster.png`). All five in one easy file: `viral/scripts-11-15.md`. **Open:** the owner's word on them.
- **Reel 16 is made and sent** with cover, title and descriptions (28 December 2026). The owner asked for this one only: "16th reel bna k dikhao dekhu zara kese bnti h". **Open:** the owner's word on it.
- **The topic is wider since 28 December 2026** (see "Topic"). Plan for reels 17 to 25: `plan-20.md`, approved ("Approve the plan", 30 December 2026). Read it and `chaipter-study.md` before every script. **Reel 18 is made and sent** (`viral/line/`, आलिया the wedding planner). The owner said about it: **"its good"** (story, look, voices, ending: do not change them without asking).
- **Reel 17 is made and sent** (`viral/ghanti/`, महेश जी the insurance agent, 30 December 2026), the first one with a person as storyteller and people who speak themselves. The owner said about this way of telling, before the reel was made: **"i really like this type of storytelling"**, and asked for one video by these rules. About the finished reel they said: **"i am really impressed with this 17th reel, its really good"** (story, look, voices, ending: do not change them without asking). So reel 17 is the example for the way of telling in the next reels: read its `script.json` before writing a new script. Always a new story, never a second version of this one.
- **Scripts 19, 20 and 21 are written new and wait for the owner's yes** (30 December 2026), all in one easy file: `viral/scripts-17-21.md`. `viral/truck/` (बंटी the mover), `viral/ghadi/` (रोशनी the watch repair person, told by the angry customer), `viral/mohar/` (पम्मी जी of the laundry). **No voice and no drawing before the yes.** The texts (`caption.md`) of 19 to 21 are made with the reels. **Also open:** the new topic of reel 23 (tiffin service, one customer who is too big) in place of the property dealer.
- **Older scripts of 28 and 29 December 2026, kept for later:** `viral/lift/` (property dealer राजन), `viral/lekin/` (gardener हरि, `never-split-difference` from `guia-matthieu/clawfu-skills`), `viral/fridge/` (solar installer नेहा, `sales-enablement`), `viral/moza/` (the older laundry, told by a sock). Easy file: `viral/scripts-29-december.md`. They are told by things and have AI in the story: write them again with the guidelines before use.
- **Older scripts of 28 December 2026** (the first ones with TRAP, see "Rules for every video"): `viral/gola/` (देव the web developer, told by the turning circle of a slow page, `pitch-the-fix`), `viral/ghanti/` (महेश जी the insurance agent, told by the eye in the door, `sales-discovery-questions`), `viral/line/` (आलिया the wedding planner, told by the line that is missing in the contract, `contract-review`), `viral/level/` (चिंतन the accountant, told by the voice of a game, the pack `small-business`), `viral/jaala/` (ज़ोया the social media manager, told by her own old profile, `linkedin-profile-optimizer`). All five in one easy file: `viral/scripts-16-20.md` (`viral/ghanti/` and `viral/line/` are written again since then and are reels 17 and 18). `level` and `jaala` are kept for later. The wedding planner is not told by an empty chair, because reel 1 is already about an empty stool.
- **No 3D people.** The owner tried them and decided on 30 December 2026: "muje 3d videos ni chahiye abi jese animation hai reels me me usse satisfied hu". So the animation stays as in reel 18. The trial is only in Git (commit `57a7c90`, folder `style-3d/`), do not suggest it again.
- **Instagram name and bio** are chosen ("Use Hindi bio", 26 December 2026) and saved in `profile.md`.
- Do not bring back old work or old ideas on your own. It is in Git, commit `76efc3b`, if the owner asks for something from it.

## Real minutes of every reel
**Real minutes of reel 1:** 20 minutes from the owner's yes to the checked draft, 2 of them for one film drawing (it was drawn twice, because of one bounce). Voice about 9 cents. By feeling, not measured: the slowest part was drawing new people, places and hands for the first time. 

**Real minutes of reel 2** (measured, `date` at every step): about 13 minutes from the owner's yes to the checked reel with cover, title and description. Voice 0.6, new people and things and the page screenshots 4.2 (the slowest step), all scenes 2.8, fixing 1.6, film 2.5 (sound and cover were made in the same minutes), checks 1. Voice about 8.5 cents. The film was drawn only once.

**Real minutes of reel 3** (77 seconds long, measured): about 15 minutes from the owner's yes to the checked reel with cover, title and descriptions. Voice 0.6, new person, room and things and the page screenshots 4.7 (again the slowest step), all scenes 1.8, looking and fixing 3.1, film 2.9 (sound, texts and notes were made in the same minutes), joining, cover and checks 2. Voice about 11 cents. The film was drawn only once.

**Real minutes of reel 4** (78 seconds long, measured): about 16 minutes from the owner's yes to the checked reel with cover, title and descriptions. Voice 0.2, new people, places and things with the plan of all shots 7.6 (again the slowest step: 3 new people and 2 new places), all scenes 2.4, looking and fixing 2.9, film 2 (sound and texts were made in the same minutes), joining and checks 1.2. Voice about 12 cents. The film was drawn only once.

**Real minutes of reel 5** (78 seconds long, measured): about 20 minutes from the owner's yes to the checked reel with cover, title and descriptions. Voice 0.5, new people, places and things 6.8 (again the slowest step: 2 new people, 2 new places and about 25 small things), all scenes 3.5, looking and fixing 3.7, film 2.3 (sound and texts were made in the same minutes), last checks and 24 seconds drawn again 2.6. Voice about 12 cents. Small faults were seen before the film and not fixed, so parts were drawn twice: **fix every fault on the list before the film starts.**

**Real minutes of reels 6 to 9** (measured, from the first voice line to the sent reel): reel 6 (79 seconds long) 19, reel 7 (78 seconds) 22, reel 8 (74 seconds) 20, reel 9 (75 seconds) 19. Voice about 11 to 13 cents each. The next reel was started while the film of the last one was drawn, so all four together took about 66 minutes. The slowest step is still new people and places, then looking and fixing. Reel 6 was drawn once, reel 7 once and 6 seconds again, reel 8 once, reel 9 twice (shadow lines on the chin looked like a beard, seen only on the finished cover).

**Real minutes of reels 11 to 15** (measured): all five in about 41 minutes, 70 to 75 seconds long each, voices about 60 cents together. One reel takes 7 to 9 minutes of new work now, because the next one is written while the film of the last one is drawn (2.1 to 2.7 minutes). All voices were recorded at the start in one go. Every film was drawn once, only reel 12 stopped once because of a missing hand colour.

**Real minutes of reel 16** (75 seconds long, measured): about 14 minutes from the first voice line to the checked reel. Voice (about 11 cents), new people, 3 places and all things 4.7 (the slowest step), all scenes 3.1, looking and fixing with sound and cover 3.5, film 2.2, joining and checks 0.5. The film was drawn once.

**Real minutes of reel 19** (110 seconds long, by the file times): about 24 minutes from the first voice line to the checked reel. Voice 2288 letters, $0.183. New street, 7 new people and about 25 things with all 60 shots 11 (the slowest step), looking and fixing 6 (about 25 small faults in one go, then new hair for the main person, so the film was started twice), cover, sound and texts in the same minutes, film about 5. Three fact pages could not be opened from here, so the facts for the text come from the search results of the official pages.

**Real minutes of reel 18** (80 seconds long, measured): about 15 minutes from the first voice line to the checked reel. Voice 1.2 (about 12 cents), new people, 3 places, things and all scenes 7.1 (the slowest step), looking and fixing about 3, film 2.7 (texts and notes were made in the same minutes), joining and checks 0.5. The film was drawn once. In a new container `mix.py` needs `pip install scipy`, and `voice.py` or `timing.py` must never be piped into `head`, or lines are lost.

**Real minutes of reel 17** (73 seconds long, measured): about 14 minutes from the first voice line to the checked reel. Voice (about 11 cents), new people, 3 places and things 4, all scenes 3 (the check sheet showed about 20 small faults, fixed in one go), looking and fixing with sound and cover 3, film 2.8, joining and checks 0.5. The film was drawn once.

## The style the owner wants (25 December 2026)
(Since 28 December 2026 the topic is wider: the "hero product" below can also be a selling skill, see "Topic".)
In their words: "i want my reel to be a ZelvaStudio/shorts style(the animation, scripting, the fast visuals and video direction everything). whole story around a pain point that our hero product(github repo, software or any tool) is solving. The story starts (a very interesting and engaging story) then our hero product entry (explaining and showing our hero product) then name of our product. This is just a rough ideas what i want."
- **The look** (YouTube channel `@ZelvaStudio`, seen in still pictures only, because `youtube.com` is blocked here): people drawn in 2D with black ink lines, flat colours and strong faces, inside deep painted places with real light, shadow and blur. One strong light, warm against blue. Yellow captions of 1 to 4 words at about 78% of the height.
- **The pace,** measured by others: a new picture every 2 to 3 seconds. The camera holds, makes one fast move, holds again. It starts in the middle of the worst moment, and one last line turns the story around.
- **What clashes with the owner's rules:** the free kits that copy this look use paid AI video (one says about $6.30 for 80 seconds). The owner's rule is no AI video, so do not suggest it. How Zelva itself makes the videos is not known. Zelva runs 77 to 119 seconds, ours are 80 at most.
- **Claude's recommendation:** draw it with code (Three.js, free): 2D ink people in a 3D world. Faces, hands and body movement will be simpler than Zelva's, say so. First only one test shot of about 5 seconds, without voice, to judge the look. **The owner said "Make the test shot", and it is made** (code in `look-test/`): a photographer says "थोड़ा मुस्कुराइए…", the flash goes off, and the stool is empty. **The owner likes it.** Keep the tool's name covered on screen until the end. People in the story are made up, so never call it a true story, but the pain and the tool's result are real.
- `look-test/`: `npm install`, then `node render.mjs check` (one sheet of small pictures), `node render.mjs 12,44` (single pictures) or `node render.mjs` (the video). All of it goes to `work/look-test/`. `ink.js` the pen lines, `man.js` the person, `room.js` the 3D place and light, `main.js` camera, cuts and captions.
- Take only the pace and the way of telling. Never copy Zelva's characters, stories, pictures or name.
- Skills read, not installed: `hieudvu/beomap-lab@zelva-animated` (MIT, text only: pace, camera, story) and `mromidev/claude-animated-shorts@cartoon-3d-short` (MIT, code for ink lines, light and blur, no AI video; made for Windows, some of its files are missing, and it holds pictures from another channel that must never go into this public repository).

## What the owner said about the old work
- आधा दूल्हा (2D cartoon, 51 seconds): "it is a boring video", and "i dont like this 2d style video".
- लटका हुआ कुर्ता (script only): "i dont like the script".
- ₹1 ग़ायब (3D crime show): "it took to much time to create one video". No word on the video itself.
- दाम किडनैप (tiny 3D figures seen from above): no feedback given.
- डिब्बे में कोई और था (same style, story rules built on research): "i still dont like the video".
- The exact reasons are not known. Ask, do not guess. Claude gave high scores to scripts the owner did not like, so never use Claude's own scores as proof.

## Plan for reels 6 to 16, and the first plan for 17 to 25
**How it was made:** 47 free YouTube searches on this day, 3,580 Shorts from the last 180 days (India, Hindi search). "x" is the views against that channel's own normal Short. It is a clue for Instagram, not proof. It proves the topic, not our story. Claude read titles and numbers, and could not watch the videos.
**Tools:** Claude read what each tool says it does. **No tool of this plan is tested yet.** Each one is read in full and tested before its script. If it fails, it is changed and the owner is told. No tool is used twice, and none of the five old ones is used again.
**Titles are working titles.** Every business, main person and storyteller is new.

### Older version of the plan
Groups 1 and 2 and reel 16 are made or in work as written here. From reel 17 on the table above is the new proposal.

### Group 1
| Reel | Business, person | Who tells the story | Working title | What people learn | Free tool | Proof |
|---|---|---|---|---|---|---|
| 6 | Interior designer, ईशान | the two blue ticks in his chats | उसके 40 customers कहाँ ग़ायब हो गए? 😱 | Old chats become a list: who to write to today, and what (topic 8) | `reactivate`, anthropics/knowledge-work-plugins | 205,876 (6x) https://youtube.com/shorts/ZeuDotfdkbM, but follow-up alone 0.7x |
| 7 | Barber, गुड्डू | the voice of the map: "आप पहुँच गए हैं" | Map उसकी दुकान नाले में क्यों दिखाता था? 😳 | Make the Google Maps profile right, compared with the 3 shops at the top | `google-business-profile`, boringmarketer/boring-marketing-skills | 301,424 (20x) https://youtube.com/shorts/2Mrxc8uLJZk, 95,935 (334x) https://youtube.com/shorts/v_GJMFcyhNc |
| 8 | Travel agent, कबीर | a suitcase that never travelled | रात 2 बजे किसका message आया? 😨 | Never lose a customer who writes at night: ready replies and who calls back when | `speed-to-lead`, boringmarketer/boring-marketing-skills | 185,821 (374x) https://youtube.com/shorts/cNAZ7Ou0DAg |
| 9 | Carpenter, फ़रीदा | her own quotation, now the paper around a samosa | उसका quotation समोसे में क्यों लिपटा था? 😳 | Phone notes and photos become a clean quotation the same evening | `proposal-builder`, anthropics/knowledge-work-plugins | 140,654 (243x) https://youtube.com/shorts/iIe2tl6e4sw |
| 10 | Home tutor, सुमन madam | her poster on a pole, a goat eats the number | उसका number बकरी क्यों खा गई? 😂 | A simple web page without coding | `landing-page-copywriter`, onewave-ai/claude-skills | 186,285 (208x) https://youtube.com/shorts/kEAH0iCzKcI, 107,273 (162x) https://youtube.com/shorts/iCgIsP0DcAo |

### Group 2
| Reel | Business, person | Who tells the story | Working title | What people learn | Free tool | Proof |
|---|---|---|---|---|---|---|
| 11 | Caterer, मधु आंटी | the last गुलाब जामुन on the plate | उसने हर बार एक गुलाब जामुन क्यों हटाया? 😮 | Never give a discount without getting something back | `negotiation-concession-planner`, mbfinotti/sales-skills | 315,320 (9x) https://youtube.com/shorts/e0A6L4wDp7k |
| 12 | Pest control, पिंटू | the cockroach father who reads the bad reviews as a bedtime story | कॉकरोच उससे क्यों नहीं डरते थे? 😳 | A calm answer to a bad review that wins the next reader | `review-response-writer`, onewave-ai/claude-skills | 67,132 (23x) https://youtube.com/shorts/Vd8Np3yl9_A (on deleting reviews: we teach answering) |
| 13 | Logo designer, तारा | her hungry clay money box (changed on 27 December 2026: a bill would be the third paper in a row that tells a story) | उसने एक message 60 बार क्यों मिटाया? 😳 | Who owes money, and a polite message for each | `invoice-chase`, anthropics/knowledge-work-plugins | 247,997 (104x) https://youtube.com/shorts/dAlcoapbnb8 (on lent money, a religious talk), 55,095 (6.5x) https://youtube.com/shorts/Xz8oA6L8R7o |
| 14 | House painter, लता दीदी | the wall she paints | उसने 5 घर रंगे, फिर जेब ख़ाली क्यों? 😳 | Set the price by the worth of the work, with 3 choices | `pricing`, coreyhaines31/marketingskills | 1,846,515 (610x, only 9 Shorts to compare) https://youtube.com/shorts/J1kuRHiSsd4 |
| 15 | DJ, जग्गी | his big speaker | उसकी party में कोई क्यों नहीं आया? 😶 | A clean poster with AI, without a designer | `canvas-design`, anthropics/skills | 67,610 (439x) https://youtube.com/shorts/8lDXyglol10, 387,951 https://youtube.com/shorts/Uhs6Bj52M24 |

### Group 3
| Reel | Business, person | Who tells the story | Working title | What people learn | Free tool | Proof |
|---|---|---|---|---|---|---|
| 16 | Web developer, देव | the turning circle of a page that does not load | दुकानदार ने सिर्फ़ उसका message क्यों पढ़ा? 👀 | First message about one broken thing, with a picture as proof (topic 5) | `pitch-the-fix`, boringmarketer/boring-marketing-skills | 203,675 (6x) https://youtube.com/shorts/aMNflnmlg6U, 466,153 (99x) https://youtube.com/shorts/nPdlnmIHvVY |
| 17 | Insurance agent, महेश जी | the peephole in the door | उसे देखकर सब दरवाज़ा क्यों बंद करते थे? 🚪 | Ask the right questions, do not talk about the product first | `sales-discovery-questions`, mbfinotti/sales-skills | 110,828 (894x, small channel) https://youtube.com/shorts/VcCwRGoF1UE |
| 18 | Wedding planner, आलिया | the line that is missing in the contract, and the story goes back in time | शादी से 2 दिन पहले phone क्यों बंद हुआ? 📵 | Find the missing advance in the contract before you start (not legal advice) | `contract-review`, anthropics/knowledge-work-plugins | 114,764 (13x) https://youtube.com/shorts/zBmwrkZxAA4 |
| 19 | Accountant, चिंतन | the voice of a video game | वो level 4 तक कैसे पहुँचा? 🎮 | 4 levels of using Claude for sales (topic 10) | the whole `small-business` pack, anthropics/knowledge-work-plugins | 345,005 (595x) https://youtube.com/shorts/D43pOTW_JAI |
| 20 | Social media manager, ज़ोया | her own forgotten page, full of cobwebs | सबका page चला, उसका क्यों नहीं? 🕸️ | Her own profile says in one line who she helps | `linkedin-profile-optimizer`, brianrwagner/ai-marketing-skills | 73,855 (7x) https://youtube.com/shorts/oDaixpTfUHk |

### Group 4
| Reel | Business, person | Who tells the story | Working title | What people learn | Free tool | Proof |
|---|---|---|---|---|---|---|
| 21 | Yoga teacher, अमन | the empty mat | Free में 60 लोग, फिर ज़ीरो क्यों? 😳 | An offer people pay for, not a free class | `offers`, coreyhaines31/marketingskills | 114,284 (12x) https://youtube.com/shorts/gYj9tpzpH8M |
| 22 | Translator, मीरा | the subtitles, they show what the customer really thinks | उसने customer का सच कैसे पढ़ा? 😲 | AI reads your sales call and shows where the customer was lost (ask before recording) | `sales-call-review`, mbfinotti/sales-skills | 98,490 (11x) https://youtube.com/shorts/0rv6-_2sj94 |
| 23 | Mehendi artist, शबनम | the mehendi on a hand, it has 10 days | मेहंदी ने 10 दिन में क्या कर दिया? 😮 | One happy customer brings the next one | `referrals`, coreyhaines31/marketingskills | weak: 53,895 (1.2x) https://youtube.com/shorts/iljprs-9K38 |
| 24 | Voice artist, विक्रम | the waiting music of the phone | सबसे अच्छी आवाज़, phone पर चुप क्यों? 🤐 | The first 30 seconds of a call | `cold-call-opener`, mbfinotti/sales-skills | weak: 90,148 (0.5x) https://youtube.com/shorts/T1uzTuVMV1s |
| 25 | Packers and movers, बंटी | the old truck. The people of the other reels come back for a moment | उस truck में सबका सामान क्यों था? 🚚 | One free GitHub pack, and which skill for which problem (topic 4) | the pack coreyhaines31/marketingskills | 73,338 (98x) https://youtube.com/shorts/bvaJrjJJYjU, 490,320 https://youtube.com/shorts/U8cesiiA3RU |

### Left out
- Topic 9 (AI advertisement video): to show it we would need AI video, and the owner's rule is no AI video. Reel 15 (poster) takes its place.
- Competitors' customers and customer testimonials: no good proof found.
- A tailor, and a story told by a box: both are close to old work the owner did not like.

### How the 20 reels are made
1. Five scripts at a time, each with its tool test and characters. The owner says yes or what to change.
2. After the yes, all five are made one after the other, checked, and sent with cover, title and descriptions.
3. One new person and one new place in each reel where the story allows it, because new drawings are the slowest step.
4. After group 1 is posted, the numbers may change groups 3 and 4.

**Cost:** voice about 12 cents a reel (measured on reels 4 and 5), so about 60 cents a group and about $2.40 for all 20. Nothing else is paid.
**Time:** 13 to 20 minutes a reel after the script is approved (measured on reels 2 to 5), so about 5 to 7 hours of Claude's work for all 20, scripts and tool tests not counted.

### To check before the script
- Reels 11 to 15: all five tools are read in full and tested (`tool-test.md` in each folder). `pricing` is written mostly for software, `canvas-design` has no Hindi letters: both are said in the texts.
- Reels 16 to 20: all five tools are read and tested (`tool-test.md` in each folder). Reel 18 is told by the missing line of the contract, not by an empty chair (too near to reel 1).
- Reel 19, the free plan: Claude's help pages say plugins and skills are on every plan, but the guide of this pack names Pro, Max or Team. Not tested on a free account. The reel shows "किस plan में चलेगा, नीचे लिखा है", and the text gives a free way by pasting.
- Reels 6, 9, 13, 18: made for connected programs, but the texts say an uploaded file or pasted text is enough. Test exactly this way.
- Reels 7 and 8: written for the USA. Test with an Indian shop and WhatsApp.
- Reel 24: India's rules for unwanted sales calls.

## The story rules until 1 January 2027 (dropped by the owner)
The owner dropped them for the patterns in `growth-study.md`. Kept here word for word. Do not use them for new reels.

### The guidelines for every reel (the owner made them binding on 30 December 2026)
The owner asked about reel 18: "you told me that we should present AI as a tool only but you created this reel based on AI why?" Then: "make sure from now onwards you have to follow your own instructions and guidelines that we discussed in this conversation for all our reel". So these are rules, not ideas. On the same day, about the animation and the stories: "jo topics selection, hook, storytelling,...etc baaki ye saari chize hai wo Story channel Chaipter ke top performing videos ke jese chahiye taaki hum bhi unke jese jaldi jaldi grow kare. or abse jitne bhi videos bne wese hi". So the pattern of Chaipter's best videos is the model for every reel, the animation is ours. Take the pattern only, never their stories, people, words or pictures. Go through all of them before a script is shown, and again before a reel is sent.

**The topic**
0. Choose it by proof: price of service work first (2.3x at Chaipter), then why customers come, leave and come back (1.5x), then a clever move. The title is a strange act or number of a person, with "क्यों" or "कैसे". No AI in the title.

**The story** (from `chaipter-study.md`)
1. The first 3 seconds are the cheap customer speaking, or a result that sounds impossible. Nobody is introduced before that.
2. The hero is the skilled worker whom nobody respects. One person stands against them, speaks early, comes back at the end and accepts the new rule.
3. It gets worse step by step, the lowest point is in the middle.
4. **The hero finds the answer in the story,** from something seen or from a sentence of a customer. Never from AI and never from a teacher.
5. A small thing from the start solves the end. The last line turns the story around.
6. **A person tells the story, never a thing** (no truck, sock, door or line any more). The people in it speak themselves, in at least 4 lines: the cheap customer, the hero, the one who gives the answer without knowing it.
6a. **Clear before clever.** Every line follows from the line before ("फिर", "तभी", "उस रात", "अगले महीने"). Somebody who hears it once, without the picture, must understand it.
6b. One short sentence that people want to repeat, in simple words. The insult of the start comes back at the end, turned around.
6c. TRAP, the spoken ending, 80 seconds at most, a fresh person, work and place. The teaser is worded differently in every reel. No festival stories, no stories in parts, no office stories.

**What it teaches**
7. The hero of the reel is one selling skill, not a tool. It is named only after the story has shown it (about 70%), in simple Hindi first.
8. One thing to practise: one sentence or one step to use today, shown wrong first, then right.
9. No difficult words in titles. Of 27 Shorts with "loss aversion" in the title none reached 5,000 views, of 49 with "peak-end" one, of 45 with "anchoring" one. The winners begin with a strange act or number ("7 इंच की छोटी प्लेट क्यों चुनी?", 8 lakh views).
10. Check the science before each script: was the study repeated? Famous but weak ones are not taught. Example: "you are free to say no" showed no clear effect in the careful studies (https://open.lnu.se/index.php/metapsychology/article/view/2640).
11. Only honest persuasion: no fake hurry, no fake reviews, no fear, no tricks that the customer would hate if they knew. Prices on the screen must be believable, and the text says when they are made up.

**AI is only a tool**
12. Ask first: does the viewer's step work without AI? **Then leave AI out of the story and out of the shots.** Do not keep a tool because an older script had it: that was the mistake in reel 18.
13. If AI saves real work: one line and one short shot, after the lesson. The storyteller, the title, its hashtags, the cover and the turning point never come from the tool. In reels 17, 19, 20 and 21 AI is only in the text.
14. In both texts "आज का अभ्यास" stands first, the AI setup after it as extra help.
15. The last spoken line stays "और AI से sales और business बढ़ाने के लिए follow कीजिए।" Claude offered to take AI out of it, and the owner said "no its good".

**The check:** run `python3 tools/check_rules.py <reel>` before showing a script and before sending a reel. Fix every FIX, read every LOOK, and tell the owner honestly if a rule is not kept. Never say a rule is kept without this check.

### Rules for every video (approved by the owner on 25 December 2026)
The owner saw the test shot and said: "its a really good insight you can save it as rule for video generation, and the video that you created is really nice i like it". They also asked for it to be made faster.
1. **Story:** it starts in the middle of the worst moment, and the last line turns the story around.
2. **Speed:** a new picture every 2 to 3 seconds. The camera holds, makes one fast move, then holds again.
3. **TRAP, added to our story from reel 16 on** (the owner named the formula on 27 December 2026: "T= tease the payoff R= Rehook A= Answer Late P= Push to next". To the recommendation "our story plus TRAP" they said: "Yes I really like your recommendation").
   - **T,** at about 10 seconds: one line that says which good thing will come ("पर आख़िर में यही घर उन्हें ख़ुद चाय पर बुलाएगा।"). It never says how.
   - **R,** at 25 to 40 seconds: a new question or a surprise in the middle of the rules of the tool ("पर skill बोली, अभी मत भेजो। क्यों?").
   - **A,** at about 70%: the name of the tool, as in all reels before.
   - **P,** between the setup line and the follow line: "अगली reel में, ...?" with the question of the next reel and a short look at its story. So the reels must be posted in this order.
   - In `script.json` the pictures of these lines start with TEASE, REHOOK and PUSH. The whole reel stays inside 80 seconds.
   - It is a test, not proof: compare how long people watch reels 16 to 20 with reels 11 to 15.
4. **Look:** people drawn with black ink lines, inside deep places with strong light and shadow, with yellow captions. This is the look of `look-test/`.

**The style** (the owner, 25 December 2026: "ZelvaStudio/shorts style"): people in 2D with black ink lines, flat colours and strong faces, in deep places with real light, shadow and blur. One strong light, warm against blue. Yellow captions of 1 to 4 words. The speed and the way of telling only, everything else is ours.

**After every reel:** save new parts, one line for every mistake, the real minutes, and the owner's words (`making.md`, last section).

**Also dropped:** the limit of 80 seconds, the ending with the line "पूरा setup नीचे लिखा है", titles of 5 to 8 words, and service businesses only.

## First version of the winning pattern, for some hours on 1 January 2027
Changed the same evening, after six videos were watched and heard (`growth-study.md`, third round):
- The reel began with the insult of the rival. Now the storyteller says the act first.
- The video ended with a question to the viewer, then the follow line. Now the question is in the first comment.
- People had to speak in at least 4 lines. Now the insult and the turn are enough.
- The secret came at about 70%, before the turn. Now the rival comes back and asks, then the secret comes.
- New: the score board twice, the hidden clue, 1 to 2 seconds without words at the proof, 0.39 instead of 0.43 seconds a word.
- The first helmet script was written by that version: commit `6455478`.
