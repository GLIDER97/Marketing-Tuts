# Test of the tool for reel 19, 28 December 2026

**Tool:** the pack `small-business` from `anthropics/knowledge-work-plugins`, Apache 2.0, made by Anthropic. 44 skills (counted in the folder: 44) and one of them, `smb-router`, only chooses the right one. Read in full: README, router, `outreach-composer`, `lead-triage` with its scoring file, `reactivate`, `call-list`. The other skills of the pack are not read. Nothing dangerous in the ones we read.

**Can it be used on the free plan?** Checked on Claude's help pages on 28 December 2026:
- "Plugins are available on all plans." and "Skills are available for users on Free, Pro, Max, Ultra, Team, and Enterprise plans. This feature requires code execution to be enabled."
- But the guide for exactly this pack names a Pro, Max or Team plan and the desktop app (seen only as a search result, the page itself did not open here).
- So: levels 1 to 3 on the free plan by pasting. Level 4 may need a paid plan. **Not tested by us.** The reel says on the screen "किस plan में चलेगा, नीचे लिखा है", and the text says it honestly. It never says that level 4 is free to run, only that the pack is free on GitHub.

**The four levels, tested as text on Claude**

| Level | What went in | What came out |
|---|---|---|
| 1 | "Customer के लिए message लिखो" | "नमस्ते, हम आपको बेहतरीन accounting services देते हैं…": fits every accountant in India |
| 2 | The same, plus three old messages of his own and one line about the customer | short, his "जी", his way to end, one real reason to write |
| 3 | `lead-triage` plus a rough list of six people | by its own points: bakery 60 (answered, "last date this week"), tailor 35 (answered 2 days ago), gym 22 (asked 10 days ago, no answer), clinic 20 (70 days old). Two who said no were left out |
| 4 | Router table plus "पुराने customer चुप हैं" | chose `reactivate`, as the table says ("Win back quiet customers") |

Level 4 was tested only as a choice from the router's table, not as an installed plugin.

**What the pages really say, and the line in the reel**
- "ask for three emails they were happy with": अपने तीन पुराने message दिखाए
- "a CSV export or even a rough list works": list पढ़कर बताया, पहला phone किसे
- "44 skills ... plus a router that understands plain English": चवालीस skills, और एक router
- "nothing sends, posts, or gets paid without your say-so": भेजने से पहले, हर बार पूछा

**What can go wrong, must be in the setup text**
- Plans and menus change, so name the help page.
- No phone numbers, tax numbers or bills of customers in the chat. For an accountant this is a duty.
- It does not give tax or legal advice, the README says so itself.
