# Test of the tool for reel 6, 27 December 2026

**Tool:** `reactivate` from `anthropics/knowledge-work-plugins` (`small-business/skills/reactivate`), Apache 2.0, made by Anthropic, the company of Claude. One text file of about 1,860 words, read in full: nothing dangerous.
**How it was tested:** Claude followed its steps here with a made-up list of 8 chats (`test-list.csv`). **Not tested on a free Claude account.** The owner should try it once.

**What came out**
- Order by worth: A (3 BHK), E (2 BHK), B (kitchen), D, C, F, H. The oldest chat (C, March) is fifth, not first.
- 6 of 8 chats end with a message of the customer. In 4 of them it is an open question or a wish (A, B, D, E). One said no (G), one only said "ठीक है" (H).
- **G is taken off the list:** "रहने दीजिए, दूसरे से करा लिया". The skill says the owner strikes names before a word is written.
- Message for A: "माफ़ कीजिए, आपने पूछा था, कितने दिन। मैंने जवाब नहीं दिया। एक महीना लगेगा। काम अभी बाक़ी है?" No offer, no selling, the open question is answered, one easy question at the end.

**What the skill really says, and the line in the reel**
- "A customer who went quiet usually did so for a reason": हर चुप्पी की वजह होती है
- "the first message does not pitch. It acknowledges the gap honestly": पहले message में कुछ मत बेचो, बस देर मान लो
- "Rank by past value, not by length of silence": सबसे बड़े काम वाले को पहले

**What can go wrong, must be in the setup text**
- It is made for old customers who stopped buying. Say in the chat: "इसमें पुराने customers और पुरानी enquiries, दोनों हैं".
- It names other skills and programs. Say: "मेरे पास सिर्फ़ ये list है, सब यहीं करो".
- **Privacy:** no phone numbers and no full names in the list. A, B, C is enough.
- One person, one message, written by hand. No bulk messages. If somebody says no, stop.
- Most people will not answer. The number of days in the message must be the owner's real number.
- The people and the 40 chats are made up.
