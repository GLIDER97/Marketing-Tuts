# Test of the tool for reel 15, 27 December 2026

**Tool:** `canvas-design` from `anthropics/skills` (`skills/canvas-design`), Apache 2.0, made by Anthropic. One text file of about 1,750 words and 54 font files, read: nothing dangerous.
**How it was tested:** Claude followed its two steps for a made-up DJ and **really made the poster** (`poster.png`, 1080x1350, drawn with code from `poster.html`, no AI picture). First step: a page of ideas ("Bass Bloom": sound that can be seen). Second step: the picture, then a second pass, as the skill asks.

- First try: the orange dots touched the big letters, and the date was too small to read on a phone. Second try: both repaired. So always ask for a second pass.
- Four facts went in: DJ JAGGI, SAT 9 JAN 9 PM, TOWN HALL, WhatsApp. The number on it is zeros, not a real one.
- **None of the 54 fonts has Hindi letters** (checked file by file). Hindi words become empty boxes with these fonts.

**What is sure**
- "90% visual design, 10% essential text", "a limited color palette", "nothing falls off the page and nothing overlaps": the skill's own words.
- Skills and making files like PNG work on Claude's free plan when "Code execution and file creation" is on (Claude's help pages, read on 27 December 2026). Files use more of the free limit than normal chat.

**Not tested:** on a free Claude account.

**What can go wrong, must be in the setup text**
- The skill makes art first. Ask for big date and big number, or they come out tiny.
- Words in English letters, or give a Hindi font file yourself.
- Check date, time and number three times before sharing.
- No names or faces of singers and film stars, no logos of others.
