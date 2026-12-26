# Test of the tool for reel 4, 26 December 2026

**Tool:** `review-mining` from `shawnpang/startup-founder-skills` (MIT). One text file, read in full: nothing dangerous in it. skills.sh shows about 329 installs, so it is not famous. Do not say "famous" in the reel.
**Why not `lead-research-assistant`:** reel 1 already used it. `find-local-clients` (`boringmarketer/boring-marketing-skills`) was read too: it is only for marketing agencies.
**How it was tested:** Claude followed its steps here, with real public reviews found by search. **Not tested on a free Claude account**, because Claude's site does not open here. The owner should try it once.

**The case:** AC repair in winter, which hotels need it? Real reviews, hotel names left out on purpose:

| Hotel | What the guest wrote | Date | Result with the skill's rules |
|---|---|---|---|
| A, Jaipur | "Full one day (almost 20 hours) A. C. was not working" | January 2026 | Write first: heavy problem, less than 12 months old |
| B, Jaipur | "Our AC stopped working at one point and they moved us into another room" | February 2026 | Second: recent, but the hotel solved it for the guest |
| C, Jaipur | "Nice stay but AC was not working" | January 2025 | Older than 12 months: only ask if it is repaired |
| D, Indore | the AC was not working | August 2024 | Older than 12 months: only ask |
| E, Indore | the AC was not working, broken fans too | no date | Look for the date first |

Read as search results, not on the pages themselves (these sites do not open here). Two of the five complaints were posted in January and February, so the winter idea is real.

**What the skill really says, and the line in the reel**
- "gather 1-3 star reviews (pain points)": एक से तीन star वाले reviews पढ़ो, दर्द वहीं लिखा है
- "Frequency (how many reviews mention it)": किसकी शिकायत बार-बार आई है
- "The pain point in the user's own words (verbatim quotes)": the message uses the guest's words

**The message (written by Claude in the same chat, the skill itself does not write messages):** "नमस्ते, मैं पास में AC ठीक करता हूँ। आपके तीन guests ने reviews में लिखा है कि AC बंद था। क्या ये ठीक हो गया, या मैं कल आकर देखूँ?"

**What can go wrong**
- The skill is made to study the reviews of competitors. Tell it what you want, or it writes a report about competitors.
- It does not open Google Maps. A person reads the reviews by hand and copies only the text, never the guest's name. No scraper: Google's terms do not allow it.
- A complaint can be old or already repaired, so the message must ask, never blame. Never write a number of guests that is not true.
- Google Maps menus change. Searching a word inside the reviews is described by 9to5google.com (2018) and vendasta.com (2026), not by Google's own help page. The owner should look once in the app.
- Most hotels will not answer. The reel says so on the screen.
- One message for one hotel, to its public business number or email. No bulk messages.

**For any other business:** the same trick works with other words, for example "website नहीं खुली", "photo जैसी नहीं", "phone नहीं उठाते". This goes into the setup text.
