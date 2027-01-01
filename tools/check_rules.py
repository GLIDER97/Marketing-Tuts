#!/usr/bin/env python3
"""python3 tools/check_rules.py <reel> [<reel> ...]     for example: python3 tools/check_rules.py helmet
Checks a script and its texts against "The winning pattern" in CLAUDE.md. Run it before a script is shown, and again before a reel is sent.
It cannot see if a story is good, only if a rule is broken. FIX = must be changed (exit code 1). LOOK = read it yourself.
Only for scripts since 1 January 2027. Reels 1 to 21 follow older rules (the old version of this file is in Git, commit 5c7a3f5)."""
import json, os, re, sys
CTA = 'और AI से sales और business बढ़ाने के लिए follow कीजिए।'; SEC = .43  # seconds for one Hindi word with its pauses, measured on reel 18 (185 words, 79.8 s)
AI = r'Claude|\bAI\b|Helper|GitHub|\bskill|\bprompt'
PAPER = r'loan|\bEMI\b|insurance|contract|cheque|policy|registry|\bGST\b|\btax\b|लोन|चेक|टैक्स|रजिस्ट्री|बीमा|काग़ज़'
bad = 0
for r in sys.argv[1:]:
    J = json.load(open(f'viral/{r}/script.json', encoding='utf-8')); L = [(b['say'].replace('*', ''), b['scene']) for b in J['beats']]; E = []; K = []
    if any(p.startswith(('TEASE.', 'PUSH.')) for _, p in L): print(f'\n{r}: written by the old rules (TRAP). Write it again by the winning pattern in CLAUDE.md'); bad += 1; continue
    n = [len(s.split()) for s, _ in L]; T = sum(n) * SEC; at = lambda i: sum(n[:i]) * SEC
    find = lambda k: next((i for i, (_, p) in enumerate(L) if p.startswith(k + '.')), None)
    # the steps of the story, in their order
    if find('ACT') != 0: E.append('the first picture must be the ACT')
    last = -1
    for k, a, b in (('STAKE', 8, 35), ('LOW', .33 * T, .6 * T), ('PROOF', .45 * T, .8 * T), ('SECRET', .55 * T, .85 * T), ('TURN', .75 * T, T), ('QUESTION', .85 * T, T)):
        i = find(k)
        if i is None: E.append(f'{k} is missing'); continue
        if not a <= at(i) <= b: E.append(f'{k} at {at(i):.0f} s, it should be between {a:.0f} and {b:.0f} s')
        if i < last: E.append(f'{k} comes too early in the order')
        last = max(last, i)
    if find('QUESTION') != len(L) - 2 or '?' not in L[-2][0]: E.append('QUESTION must be the line before the last one')
    if L[-1][0] != CTA: E.append('the last line is not the fixed one')
    if not 95 <= T <= 120: E.append(f'{sum(n)} words, about {T:.0f} s. It should be 95 to 120 s (221 to 279 words)')
    if not any(p.startswith('Rival.') or 'rival' in p.lower() for _, p in L): K.append('no rival in the pictures. Is there really none who does it the normal way?')
    K += [f'is this act strange without any words? {L[0][1][:110]}', f'does everybody know the place in one second, and can they touch the thing?', 'count every sum again: ' + ', '.join(dict.fromkeys(re.findall(r'₹\d[\d,]*\d', ' '.join(p for _, p in L))))]
    text = ' '.join(s for s, _ in L[:-1])
    if re.search(PAPER, J['title'] + ' ' + text, re.I): K.append('papers, loans or contracts are in it. No such story reached 1 million in the study')
    # told by a person, and the people speak themselves
    talk = [i + 1 for i, (s, _) in enumerate(L) if '“' in s]
    if len(talk) < 4: E.append(f'people speak only in lines {talk}, at least 4 lines with their own words')
    who = [b.get('who', '') for b in J['beats']]; K.append(f'is this a person, never a thing: {max(set(who), key=who.count)}')
    if re.search(r'अगली reel|पर आख़िर में|पूरा setup', text): E.append('the teaser, the look at the next reel and the setup line are dropped')
    ai = [i + 1 for i, (s, p) in enumerate(L[:-1]) if re.search(AI, s) or re.search(r'real GitHub page|^One page', p)]
    if ai: E.append(f'AI is in line {ai}. It belongs only in the texts')
    # the title: a sentence with the act
    t = J['title']
    if not re.search('क्यों|कैसे', t): E.append('the title needs क्यों or कैसे')
    if len(t.split()) < 6: E.append('the title is only a topic, it must be a sentence with the person and the act')
    if re.search(AI, t): E.append('AI is in the title')
    # the texts
    p = f'viral/{r}/caption.md'
    if not os.path.exists(p): K.append('the texts are not written yet')
    else:
        c = open(p, encoding='utf-8').read()
        if re.search('[<>]', c): E.append('forbidden sign in caption.md')
        if re.search(r'\bDM\b|direct message', c, re.I): E.append('the texts ask for a direct message')
        part = lambda a: (re.search(rf'## {a}[^\n]*\n(.*?)(?=\n## |\Z)', c, re.S) or [0, ''])[1].strip()
        for name, want in (('YouTube title', 2), ('YouTube description', 3)):
            if len(re.findall(r'#\w+', part(name))) != want: E.append(f'{name}: {want} hashtags')
        if len(part('YouTube title')) > 100: E.append('the title is longer than 100 letters')
        if len(part('Instagram text')) > 2200: E.append('the Instagram text is longer than 2,200 letters')
        for name in ('YouTube description', 'Instagram text'):
            x = part(name); a, b = x.find('आज का अभ्यास'), x.find('पूरा setup')
            if a < 0: E.append(f'{name}: "आज का अभ्यास" is missing')
            elif 0 <= b < a: E.append(f'{name}: the practice must stand before the AI setup')
    bad += len(E); print(f'\n{r}: {sum(n)} words, {T:.0f} s', *(['  FIX  ' + e for e in E] or ['  no rule broken']), *('  LOOK ' + k for k in K), sep='\n')
sys.exit(bad > 0)
