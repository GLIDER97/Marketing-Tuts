LOUD=.2
# horror until the light comes on, silence for the hero, then a warm folk tune; quiet again for the last joke
def eerie(s,a,b,v=1.0):
    s.n(PAD,a,b-a,[45,51,57],52*v); i=0
    for d,p in((0,81),(.45,84),(.9,87),(1.35,86),(1.8,81),(2.25,80)):
        if a+d<b-.2: s.n(GLK,a+d,.7,p,54*v); s.n(24,a+d,.4,p-12,34*v)
def music(s,b,e,X,E):
    eerie(s,.05,b('c1')-.25); tense(s,b('c1')-.2,b('c2')-.15,(41,47,53),.8)
    chase(s,b('c2')-.05,e('c2')-.05,168,42,.75); eerie(s,b('g2')-.15,b('v1')-.65,1.1); tense(s,b('g2')+.4,b('v1')-.65,(38,44,50),.9)
    # v1: silence and crickets
    tense(s,b('c3')-.7,e('c3')-.5,(40,46,52),.9); hit(s,b('c3')+.95,1,.8)
    chai(s,b('v2')-.15,b('g3')-.1,104,60); hit(s,b('g3')-.05,0,.55)
    chai(s,b('v4')-.2,b('g4')-.1,108,62); groove(s,b('g4'),b('v5')-.25,116,62,.85,'dhol')
    sneaky(s,b('v5')-.1,b('v5')+1.75,104,57,.8)
    groove(s,b('v6')-.25,b('v7')-.45,104,60,.7,'dhol'); final(s,b('v7')-.42)
    eerie(s,b('c7')-.05,e('c7')+.35,1.1); final(s,E-.55,60)
