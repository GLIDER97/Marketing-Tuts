# Test of the tool for reel 9, 27 December 2026

**Tool:** `proposal-builder` from `anthropics/knowledge-work-plugins` (`small-business/skills/proposal-builder`), Apache 2.0, made by Anthropic. One text file of about 2,510 words, plus help files, read: nothing dangerous. Same pack as reel 6, another skill.
**How it was tested:** Claude followed its steps with made-up notes, as spoken into a phone: "तीन दरवाज़ों वाली अलमारी, सात फ़ुट, साड़ियाँ मुड़ें नहीं, अंदर light चाहिए, दीवार में सीलन है, शादी से पहले चाहिए". Rates of the carpenter: wood 46,000, work 24,000, fitting 10,000. Not tested on a free Claude account.

**What came out**
- आपने कहा: साड़ियाँ मुड़ें नहीं, अंदर light हो, शादी से पहले तैयार हो
- हम करेंगे: 7 फ़ुट की अलमारी, 3 दरवाज़े, साड़ियों के लिए लंबा हिस्सा
- दाम: लकड़ी 46,000, काम 24,000, fitting 10,000, कुल 80,000. Light: ₹______ (no rate given, so the skill leaves it empty)
- शामिल नहीं: दीवार की सीलन, बिजली का नया point, पुरानी अलमारी हटाना
- ये दाम 15 दिन तक. Advance: ₹______
- अगला क़दम: "हाँ लिख दीजिए, मैं लकड़ी order कर दूँगी"
- For the carpenter only: the date of the wedding is missing, and the damp wall must be dried first.

**What the skill really says, and the line in the reel**
- "restating the customer's need in their own words": customer की बात, उसी के शब्दों में
- "Pricing, broken into lines the customer can understand": दाम टुकड़ों में
- "The 'not included' section is the most valuable part of the document": क्या शामिल नहीं है
- "Never invent a rate ... leave the line at a placeholder": ख़ाली जगह छोड़ी

**What can go wrong, must be in the setup text**
- Sizes from a photo are a guess, measure by hand. Check every price before sending.
- Speaking works in the Claude app on the phone, also in Hindi and on the free plan, "beta" for languages other than English (Claude's help page). Without it: type.
- No address or phone number of the customer in the chat.
- It is no promise that the customer says yes.
