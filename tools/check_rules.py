#!/usr/bin/env python3
"""python3 tools/check_rules.py <reel> [<reel> ...]     for example: python3 tools/check_rules.py truck ghadi
Checks a script and its texts against "The guidelines for every reel" in CLAUDE.md. Run it before a script is shown, and again before a reel is sent.
It cannot see if a story is good, only if a rule is broken. FIX = must be changed (exit code 1). LOOK = read it yourself."""
import json, os, re, sys
CTA = 'और AI से sales और business बढ़ाने के लिए follow कीजिए।'; SEC = .43  # seconds for one Hindi word with its pauses, measured on reel 18 (185 words, 79.8 s)
AI = r'Claude|\bAI\b|Helper|GitHub|\bskill|\bprompt'
bad = 0
for r in sys.argv[1:]:
    J = json.load(open(f'viral/{r}/script.json', encoding='utf-8')); L = [(b['say'].replace('*', ''), b['scene']) for b in J['beats']]; E = []; K = []
    n = [len(s.split()) for s, _ in L]; T = sum(n) * SEC; at = lambda i: sum(n[:i]) * SEC
    find = lambda k: next((i for i, (_, p) in enumerate(L) if p.startswith(k + '.')), None)
    # the story
    K.append(f'the first line must be the cheap customer speaking or a result that sounds impossible: {L[0][0]}')
    for k, a, b in (('TEASE', 5, 14), ('REHOOK', 25, 40), ('ANSWER', .58 * T, .82 * T)):
        i = find(k)
        if i is None: E.append(f'{k} is missing')
        elif not a <= at(i) <= b: E.append(f'{k} at {at(i):.0f} s, it should be between {a:.0f} and {b:.0f} s')
    if find('PUSH') != len(L) - 2 or 'अगली reel में' not in L[-2][0]: E.append('PUSH must be the line before the last one')
    if L[-1][0] != CTA: E.append('the last line is not the fixed one')
    if not any('पूरा setup नीचे लिखा है' in s and 'भेजिए' in s for s, _ in L): E.append('the setup and share line is missing')
    if sum(n) > 187: E.append(f'too long: {sum(n)} words. 185 words of reel 18 ran 79.8 s, the limit is 80')
    # told like the strong stories: by a person, and the people speak themselves
    talk = [i + 1 for i, (s, _) in enumerate(L) if '“' in s]
    if len(talk) < 4: E.append(f'people speak only in lines {talk}, at least 4 lines with their own words')
    who = [b.get('who', '') for b in J['beats']]; main = max(set(who), key=who.count); K.append(f'is this a person, never a thing: {main}')
    # AI is only a tool
    ai = [i for i, (s, p) in enumerate(L[:-1]) if re.search(AI, s) or re.search(r'real GitHub page|^One page', p)]; i = find('ANSWER')
    if len(ai) > 1: E.append(f'AI is in {len(ai)} lines {[x + 1 for x in ai]}, only 1 is allowed (the last line does not count)')
    if i is not None:
        early = [x + 1 for x in ai if x < i]
        if early: E.append(f'AI is in line {early} before the lesson: the hero must find the answer in the story, not from AI')
        if i in ai: E.append('the ANSWER line must name the selling skill, not the tool')
        if L[i][0].startswith('नाम है'): E.append('simple Hindi must come before the English name')
    if ai: K.append(f'does line {ai[0] + 1} save the viewer real work? If the step works without AI, leave it out: {L[ai[0]][0]}')
    # the texts
    p = f'viral/{r}/caption.md'
    if not os.path.exists(p): K.append('the texts are not written yet')
    else:
        c = open(p, encoding='utf-8').read()
        if re.search('[<>]', c): E.append('forbidden sign in caption.md')
        if re.search(r'\bDM\b|comment', c, re.I): E.append('the texts ask for a message or comment')
        part = lambda a: (re.search(rf'## {a}[^\n]*\n(.*?)(?=\n## |\Z)', c, re.S) or [0, ''])[1].strip()
        for name, want in (('YouTube title', 2), ('YouTube description', 3)):
            if len(re.findall(r'#\w+', part(name))) != want: E.append(f'{name}: {want} hashtags')
        if len(part('YouTube title')) > 100: E.append('the title is longer than 100 letters')
        if len(part('Instagram text')) > 2200: E.append('the Instagram text is longer than 2,200 letters')
        for name in ('YouTube description', 'Instagram text'):
            x = part(name); a, b = x.find('आज का अभ्यास'), x.find('पूरा setup')
            if a < 0: E.append(f'{name}: "आज का अभ्यास" is missing')
            elif 0 <= b < a: E.append(f'{name}: the practice must stand before the AI setup')
    bad += len(E); print(f'\n{r}: {sum(n)} words, {T:.0f} s, AI lines {[x + 1 for x in ai]}', *(['  FIX  ' + e for e in E] or ['  no rule broken']), *('  LOOK ' + k for k in K), sep='\n')
sys.exit(bad > 0)
