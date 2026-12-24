LOUD=.2
# a wedding band that stops dead on every punchline, silence for the hero, a dream, then a warm folk tune for the lesson
def music(s,b,e,X,E):
    shehnai(s,.02,b('g1')+.82,124,62,.7); hit(s,b('g1')+.8,0,.45)
    sneaky(s,b('c1')-.12,b('g2')+.8,112,57,.85); hit(s,b('g2')+.84,1,.4); sneaky(s,b('c2')-.05,e('c2')+.02,112,55,.8)
    shehnai(s,b('g3')-2.18,b('g3')-.98,138,62,1.15)
    # the horse has stopped: only the trumpet sinks
    sneaky(s,b('c3')-.08,e('c3')+.02,104,55,.75)
    # the hero's question: silence and crickets
    sad(s,b('c4')-.05,e('c4')+.45,.85)
    love(s,b('g4')-.7,e('g4')+.2,62,.8)
    chai(s,b('g5')-.2,b('g6')-.14,104,60,SIT,.85); hit(s,b('g6')-.12,2,.4)
    groove(s,b('g6')+1.2,b('v2')-.3,116,62,.68,'dhol')
    groove(s,b('v2')-.2,b('g7')-.62,106,60,.58,'dhol'); final(s,b('g7')-.6)
    sad(s,b('g7')-.3,b('g7')+1.45,.75); hit(s,b('g7')+1.5,0,.4)
    final(s,e('c6')+.1,60); shehnai(s,e('c6')+.5,E+.45,124,62,.9)
