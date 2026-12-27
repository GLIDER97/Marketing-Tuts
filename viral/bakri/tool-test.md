# Test of the tool for reel 10, 27 December 2026

**Tool:** `landing-page-copywriter` from `onewave-ai/claude-skills` (MIT). One text file of about 890 words, plus two help files, read in full: nothing dangerous. It writes only the words. The page itself is made by Claude after that, when asked.
**How it was tested:** Claude followed its steps for a made-up maths tutor and **really built the page** (`demo-page.html`). Looked at on a phone screen of 432x768: nothing cut off, one button, always visible.

| | Before | After |
|---|---|---|
| Headline | Best tuition | एक batch में सिर्फ़ 4 बच्चे, ताकि हर सवाल पूछा जा सके |
| Could another teacher use the same line? | yes | only if it is true for them |
| Buttons | a phone number | one: Free demo class, WhatsApp कीजिए |
| Made-up praise | none | none, no "No. 1", no invented parents |
| Empty fields for the owner | - | place, fees, phone number |

**What is sure**
- "Could a competitor paste your headline onto their page unchanged?", "One primary action", "No invented proof": the skill's own checks.
- Claude's free plan can share such a page with "Anyone with the link", and most open without an account (Claude's help page, read on 27 December 2026).

**Not tested:** sharing on a free Claude account, and the WhatsApp button inside a shared page. **The owner must try both before we record the voice,** because the reel promises it. If the button does not open there, the page shows the number in big letters.

**What can go wrong, must be in the setup text**
- The link is long and has no own name. A real address (like sumanmaths.in) costs money.
- Anyone with the link can see the page: no home address, no photos of children.
- After changing the page, share it again and open it on another phone.
- Ask the admin before posting in a group.
