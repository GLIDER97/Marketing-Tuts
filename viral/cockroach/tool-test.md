# Test of the tool for reel 12, 27 December 2026

**Tool:** `review-response-writer` from `onewave-ai/claude-skills`, MIT. One text file of about 570 words, read in full: nothing dangerous. Same pack as reel 10, another skill.
**How it was tested:** Claude followed its steps with three made-up reviews of a made-up pest control service, as pasted text. Not tested on a free Claude account, and nothing was posted on Google.

| Review | Kind | Answer that came out |
|---|---|---|
| 1 star: दो दिन में कॉकरोच वापस आ गए | true complaint | आपने सही कहा, रसोई की नाली मुझसे छूट गई थी। दोबारा आकर वो हिस्सा कर दूँगा, और अब हर काम के सातवें दिन मैं ख़ुद देखने आता हूँ। मुझे phone कीजिए: [number]। पिंटू |
| 1 star: दाम ज़्यादा लिया | mistaken | नमस्ते। हमारे record में वही रक़म है जो पहले message में तय हुई थी। Bill साथ बैठकर देख लेते हैं: [number]। पिंटू |
| 5 star: time पर आए, सफ़ाई भी की | happy | शुक्रिया! Time पर आना और जाते समय रसोई साफ़ छोड़ना, यही हमारी आदत है। मिलते हैं। पिंटू |

**What the skill really says, and the line in the reel**
- "The response to a bad review is not for the reviewer -- it is for every prospect who reads it": ये जवाब वो customer पढ़ेगा, जो कल आएगा
- "acknowledge the specific failure without excuses, state the fix made": ग़लती मानो, उसी की बात दोहराकर, फिर बताओ क्या बदला
- "No coupons in public"; Google does not allow a discount for changing or removing a bad review (Maps policy, seen as a search result): discount मत दो

**What can go wrong, must be in the setup text**
- Write only a fix you really do. A nice answer without the visit on day seven makes it worse.
- If the review speaks of an injury, an illness or a police case: do not answer alone, ask someone who knows the law.
- An answer needs a verified Business Profile (Google help, seen as a search result). It is public.
- Do not write who the customer is or where they live.
- A fake review: one calm answer, then report it to Google. You cannot delete it yourself.
