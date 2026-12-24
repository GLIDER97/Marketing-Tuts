LOUD=.2
# a crime show about a price tag: dread, silence under the punchlines, a sneaky night, a silly maze, a wedding band, dread again
def music(s,b,e,X,E):
    S=lambda n:sorted(X(n)); dread=lambda a,z:(tense(s,a,z,(41,48,53),.75),s.n(PNO,a,2.2,[29,41],94))
    dread(.02,b('n1')+1.15); hit(s,b('n1')+1.2,0,.4); s.n(STR,b('n1')+1.3,e('n1')-b('n1')-1.1,[41,48,53,56],50)
    # the note, then silence until the thud
    s.n(TIM,S('stamp')[0],1,29,80); s.n(STR,S('stamp')[0]+.1,S('gulp')[0]-S('stamp')[0]-.2,[43,50],46); s.n(GLK,S('thud')[0]+.35,.7,84,46); s.n(GLK,S('thud')[0]+.6,.8,77,46)
    # ten seconds earlier: sneaking, a trip, a frozen moment under the light
    k=min(t for t in X('boing')); l=S('lampclick')[0]
    sneaky(s,S('static')[0]+.32,k-.08,122,57,.95); sneaky(s,k+.72,l-.04,134,57,.8); s.n(TBN,l+.5,.5,41,86); s.n(TBN,l+.95,.9,36,90)
    a=[t for t in S('step') if t<b('v1')]; s.n(STR,a[0]-.1,b('v1')-a[0]+.05,[33,45],62); s.n(BAS,a[0],.5,33,70); s.n(BAS,a[1],.5,33,78)
    # the maze, then everybody jumps out of it
    w=S('whoosh')[0]; j=min(t for t in X('swish') if t>w); sneaky(s,w+.3,b('v2')-.12,138,62,.85); sneaky(s,b('v2')+.3,b('v2')+1.8,138,62,.4); groove(s,j-.05,S('squeak')[0]-.12,128,62,.5,'dhol')
    r=S('tear')[0]; s.n(TRM,S('squeak')[0],r-S('squeak')[0],[45,51,57],80); s.n(GLK,r+.15,.8,[84,88,91],54)
    d=S('dhoom')[0]; [s.n(MAR,d-.7+i*.1,.2,74-i*3,84) for i in range(6)]
    chai(s,d+.3,b('v4')-.45,106,60,SIT,.75)
    shehnai(s,b('v4')-.33,b('v4')+2.1,140,62,.55)
    # an empty plot, one question, and the lamp again
    q=max(S('step')); s.n(PZ,q+.45,.3,[55,60],70); s.n(PZ,q+.85,.3,[57,63],72); s.n(CLR,q+1.0,.45,64,60)
    dread(S('lampclick')[-1],E+.6)
