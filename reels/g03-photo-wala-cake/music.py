LOUD=.2
# a mystery that ends warm: dread, one sad violin, a ticking clock, silence for the fall, then sun and chai
def music(s,b,e,X,E):
    S=lambda n:sorted(X(n)); flap=S('flap')
    def stranger(a,q,f,z): tense(s,a,f-.06,(41,48,53),.6); s.n(PNO,a,2.0,[29,41],90); hit(s,f-.02,0,.26); s.n(STR,f+.1,z-f-.15,[41,48,53,56],50)
    stranger(.02,0,flap[0],b('n2')-.25)
    # what came is not what was ordered
    sad(s,b('n2')-.12,S('wah')[0]-.05,.75)
    # the line-up: low strings, then only the clock and a heartbeat while the viewer guesses
    l=S('lampclick')[0]; k=S('tick')[0]; tense(s,l+.1,S('swish')[1]-.05,(38,45,50),.6); s.n(TBN,S('swish')[1]+.02,.4,[38,44],70)
    a=[t for t in S('step') if t<b('v1')]; s.n(STR,a[0]-.1,b('v1')-a[0]+.05,[33,45],62); s.n(BAS,a[0],.5,33,70); s.n(BAS,a[1],.5,33,78)
    # silence, a little wind, the fall
    th=[t for t in S('thud') if t>e('v1')][0]; s.n(TRM,th-1.45,1.35,[57,63],44); s.n(TIM,th,1,29,96); s.n(PZ,th+.55,.3,[60,63],66); s.n(PZ,th+.8,.3,[59,65],66)
    # through the glasses: sweet, then smaller and smaller
    w=[t for t in S('swish') if t>b('v2')][0]; p=S('pop')[0]
    lullaby(s,b('v2')-.4,w-.35,60,.7); z=S('zip')
    for i,(t,n) in enumerate(zip([w]+z,[z[0],z[1],p-.25])): s.n(TRM,t,n-t-.03,[56-i*3,62-i*3],24); s.n(PZ,t,.3,[44-i*3],56)
    s.n(GLK,p,.9,[84,88,91],58); s.n(STR,p,1.0,[60,64,67,72],56)
    # sun through the window
    pops=[t for t in S('pop') if t!=[u for u in S('pop') if u>e('v3')][0]]; chai(s,b('v3')-.15,pops[1]-.1,104,60,FLU,.56)
    groove(s,pops[1],S('whoosh')[-1]-.1,132,62,.55,'dhol')
    stranger(S('whoosh')[-1],0,flap[-1]+.02,E+.55)
