LOUD=.2
# a crime show that keeps falling over: dread, silence under the punchlines, a sneaky night, a shop that opens, dread again
def music(s,b,e,X,E):
    tense(s,.02,b('n1')+1.55,(41,48,53),.75); s.n(PNO,.02,2.2,[29,41],96); s.n(TIM,b('n1')+2.0,1.2,29,80); s.n(STR,b('n1')+1.5,e('n1')-b('n1')-1.35,[41,48,53,56],50)
    # "a rupee?" plays in silence; the panic gets its own music
    hit(s,X('swish')[0],1,.55); chase(s,X('swish')[0]+.25,e('c1')+.05,152,45,.6)
    sneaky(s,e('c1')+.12,X('knock')[0]-.05,112,55,.7)
    # the hero steps out of the dark: one low string, then nothing under his line
    s.n(STR,X('step')[0]-.1,b('v1')-X('step')[0]+.05,[33,45],62); s.n(BAS,X('step')[0],.5,33,70); s.n(BAS,X('step')[1],.5,33,78)
    sneaky(s,X('static')[0]+.1,X('lampclick')[0]-.05,126,57,.95)
    tense(s,b('s1')-.1,e('s1')-.55,(43,50,56),.6); s.n(PZ,e('s1')-.1,.2,[43,55],90)
    # the glasses
    s.n(TRM,X('whoosh')[-1]+.25,X('poof')[0]-X('whoosh')[-1]-.3,[40,46,52],72); s.n(TBN,X('growl')[0],.5,34,84); s.n(TBN,X('growl')[0]+.45,.5,33,88)
    groove(s,X('poof')[0]+.02,b('v2')-.12,122,62,.55,'dhol')
    chai(s,b('v2')-.05,X('buzzer')[0]-.02,104,60,SIT,.8); s.n(TBN,X('buzzer')[0]+.02,.3,46,60); s.n(TBN,X('buzzer')[0]+.32,.6,45,62)
    # case closed, shop open
    shehnai(s,X('shutterup')[0]+.1,b('s2')-.12,138,62,.6)
    s.n(GLK,b('s2')+.1,.6,84,50); s.n(GLK,b('s2')+.35,.8,88,50)
    # 99 paise in silence; then the crime show starts again and leads back to the first second
    tense(s,b('c3')+.4,E+.6,(41,48,53),.6); s.n(PNO,X('dhoom')[-1],2.0,[29,41],90); hit(s,X('dhoom')[-1],0,.4)
