#!/usr/bin/env python3
"""python3 tools/check_rules.py <reel> [<reel> ...]     for example: python3 tools/check_rules.py lift moza
Checks a script and its texts against the owner's rules (CLAUDE.md), before the script is shown. For reels from 17 on.
It cannot see if a story is good, only if a rule is broken. Exit code 1 if something must be changed."""
import json, re, sys
CTA = 'और AI से sales और business बढ़ाने के लिए follow कीजिए।'; SEC = .41  # seconds for one Hindi word, measured
bad = 0
for r in sys.argv[1:]:
    J = json.load(open(f'viral/{r}/script.json', encoding='utf-8')); L = [(b['say'].replace('*', ''), b['scene']) for b in J['beats']]; E = []
    n = [len(s.split()) for s, _ in L]; T = sum(n) * SEC; at = lambda i: sum(n[:i]) * SEC
    find = lambda k: next((i for i, (_, p) in enumerate(L) if p.startswith(k + '.')), None)
    for k, a, b in (('TEASE', 5, 14), ('REHOOK', 25, 40), ('ANSWER', .6 * T, .8 * T)):
        i = find(k)
        if i is None: E.append(f'{k} is missing')
        elif not a <= at(i) <= b: E.append(f'{k} at {at(i):.0f} s, it should be between {a:.0f} and {b:.0f} s')
    if find('PUSH') != len(L) - 2 or 'अगली reel में' not in L[-2][0]: E.append('PUSH must be the line before the last one')
    if L[-1][0] != CTA: E.append('the last line is not the fixed one')
    if not any('पूरा setup नीचे लिखा है' in s and 'भेजिए' in s for s, _ in L): E.append('the setup and share line is missing')
    ai = [i + 1 for i, (s, p) in enumerate(L) if re.search(r'Claude|Helper|GitHub|skill|वो बोली', s) or 'page, ' in p.lower()]
    if len(ai) > 2: E.append(f'AI is in {len(ai)} lines {ai}, only 2 are allowed (one advice, one name)')
    i = find('ANSWER')
    if i is not None:
        s = L[i][0]
        if re.search(r'Helper|GitHub|Claude', s): E.append('the ANSWER line must name the selling skill, not the tool')
        if s.startswith('नाम है'): E.append('simple Hindi must come before the English name')
        if not any('Helper' in x or 'GitHub' in x for x, _ in L[i + 1:]): E.append('the helper is not named after the selling skill')
        name = re.search(r'नाम है, (.+?)।', s); name = name and name.group(1)
    if sum(n) > 188: E.append(f'too long: {sum(n)} words. The longest reels so far had 187 words and ran 75 to 78 s, the limit is 80')
    c = open(f'viral/{r}/caption.md', encoding='utf-8').read()
    if re.search('[<>]', c): E.append('forbidden sign in caption.md')
    if c.count('आज का अभ्यास') < 2: E.append('"आज का अभ्यास" must be in both texts')
    if re.search(r'\bDM\b|comment', c, re.I): E.append('the texts ask for a message or comment')
    if i is not None and name and c.count(name) < 2: E.append(f'the texts do not name the skill: {name}')
    bad += len(E); print(f'{r}: {sum(n)} words, {T:.0f} s, AI lines {ai}, name: {name if i is not None else "-"}', *(['  FIX ' + e for e in E] or ['  all rules kept']), sep='\n')
sys.exit(bad > 0)
