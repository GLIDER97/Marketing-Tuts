# Test of the tool for reel 3, 26 December 2026

**Tool:** `sales-objection-handling` from `mbfinotti/sales-skills` (MIT). Text files only: one main file and two with examples. The main file and the example file were read in full: nothing dangerous in them. skills.sh shows about 34,200 installs, but the other skills of this pack that we saw show almost the same number (33,400 to 34,400), so it says little. Do not use it in the reel.
**How it was tested:** Claude followed its steps here with the case from the story. **Not tested on a free Claude account**, because Claude's site does not open here. The owner should try it once.
**The case is made up:** bridal makeup, ₹15,000, the customer books for his sister and says "महंगा है".

| Step of the skill | Result for this case |
|---|---|
| Ask first, never lower the price first | A discount comes last: it "signals the original number was padded" (the skill's words) |
| Two meanings | Budget is really too small, or not sure the work is worth it. They "need opposite responses" |
| The one question | "Budget की बात है, या काम पर कोई doubt है?" (their English question in everyday Hindi) |
| If it is the budget | Smaller work, smaller price: only the wedding day, not all three days |
| If it is doubt | Exactly one proof that fits the worry: one earlier photo in the same kind of light. "Three weak proofs read as desperation" |
| If he says it again | Stop convincing. Offer the smaller work, or ask who else decides |

**Practice:** the skill does not play the customer. Claude does that when you ask: "अब तुम customer बनो, और मुझसे मोल-भाव करो।" So the reel says that Riya wrote it to Claude, never that the skill does it.

**What can go wrong**
- The skill asks up to 10 questions first, in English, one at a time. Tell it: "हिंदी में बात करो।" This must be in the setup text.
- It is written for sales teams, so some of it is too much for one person.
- It does not win every customer. The reel must say so on the screen.
- Never invent a proof or a false deadline: the skill forbids it too.
