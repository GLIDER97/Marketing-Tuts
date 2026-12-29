# Our own numbers

`python3 tools/mynumbers.py` reads the posted reels from YouTube and adds one line for today to `youtube.json` (views, likes, comments). Free, about 3 of the 10,000 units a day.

Watch time is not public, a key cannot read it (Google asks for the owner's login). The owner exports it: YouTube Studio on a computer, Analytics, Advanced mode, Export current view, CSV. Then `python3 tools/mynumbers.py --studio <file>`. That file is private and stays in `research/`, never in Git.

**No rule before 10 reels have watch time.** Until then only look. Never make a score out of guesses: the tool `ai-virality-predictor` did that and gave TV noise 95 of 100 (tested 29 December 2026, not used).

## First look, 29 December 2026 (5 reels posted, too few to conclude)
- Normal other Shorts of the channel: 1,264 views. 14 of 19 stopped between 1,050 and 1,450, so the first group of viewers seems to be about that big.
- Reel 1: 1,508. Reel 3: 1,327. Reel 4: 556. Reel 5: 492. Reel 6: 7 after 25 hours (public, no restriction, reason unknown).
- Reels 3, 4 and 5 were posted within 4 minutes. Perhaps they took viewers from each other, not proven: shorter videos did fine in such a row.
- Likes for 1,000 views: our reels 19, the other Shorts 8. No comments yet.

## Second look, with the owner's export (29 December 2026, 4 reels, the figures stay private)
- Our reels hold more people in the first seconds and are watched much longer than the other Shorts of the channel.
- The number of views does not follow these values yet, so few views alone do not mean a weak reel.
- The two openings that show something strange without words (reels 1 and 3) held more people than the two that need the words (reels 4 and 5). Only 4 reels, not a rule.
- Next: the retention graph of reel 3, to see where people leave.
