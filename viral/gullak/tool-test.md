# Test of the tool for reel 13, 27 December 2026

**Tool:** `invoice-chase` from `anthropics/knowledge-work-plugins` (`small-business/skills/invoice-chase`), Apache 2.0, made by Anthropic. One text file of about 1,770 words, plus four help files, read: nothing dangerous. Same pack as reels 6 and 9, another skill.
**Made for connected accounting programs,** but it says "No connectors at all: Still works" with a list as a file. Tested exactly this way: a small list as text. Not tested on a free Claude account.

| Customer | Amount | Days late | Old bills | Kind | Tone |
|---|---|---|---|---|---|
| Bakery | 15,000 | 60 | 4 of 4 on time | good-payer | gentle |
| Gym | 8,000 | 21 | 2 of 5 late | occasionally-late | only facts |
| Restaurant | 22,000 | 45 | 3 of 4 late | repeat-late | firm, with a date |
| New shop | 5,000 | 9 | first bill | occasionally-late (fewer than 3 bills) | only facts |
| Boutique | 6,000 | 12 | paid 3 days ago | left out | no message |

**Messages that came out**
- Bakery: नमस्ते sir, bill 14, 15,000 रुपये, 28 अक्टूबर तक का था और अभी तक दिखा नहीं। शायद नज़र से छूट गया। भेज दिया हो तो ये message भूल जाइए। UPI: [id]। तारा
- Restaurant: नमस्ते, bill 11, 22,000 रुपये, 45 दिन से बाक़ी है। शुक्रवार, 1 जनवरी तक भेज दीजिए। UPI: [id]। Bill में कुछ पूछना हो तो बताइए। तारा

**What the skill really says, and the line in the reel**
- "gentle for good customers, firm for repeat late payers"; good-payer, occasionally-late, repeat-late: तीन हिस्से
- firm: "States a deadline. No warmth, no accusation": तारीख़ के साथ
- "One call to action per email": पैसे भेजने का एक रास्ता
- "Never include a customer who paid in the last 14 days": list से बाहर

**What can go wrong, must be in the setup text**
- The list must be right. Look at the bank first: did the money come already?
- No phone number, address or bank details of customers in the chat, first name or shop name is enough.
- Claude writes, you send. Read every message.
- Emails in the original, so ask for "short WhatsApp messages in Hindi".
- It is no promise that they pay. For big amounts ask someone who knows the law.
