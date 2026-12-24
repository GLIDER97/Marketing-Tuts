import kit; from kit import *
def head(c,skin,jaw=1.0,wide=1.0,long=1.0,nose=1.0,eye=.25,iris='#3a1d10',lid=.25,look=(0,0),brow='#20130f',browz=0,browt=0,browr=.052,mouth='flat',blush='#d9785a'):
    """head of radius 1 around c, looking to -y"""
    x,y,z=c; parts=[]
    def sh(q):
        a,b,h=q; w=1.0
        if h<0: w=1-.20*(1-jaw*.6)*(-h)**1.6*1.6
        a*=w*wide; 
        if b<0: b*=.93
        if h<0: h*=1.08*long
        if h<-.55 and b<0: b*=1.04
        return np.array([a,b,h])
    sk=mat(skin,.48,sss=.22)
    skull=ball(c,(.90,.90,1.02),sk,sh)
    nz=[ball((x,y-.90,z-.10),(.155*nose,.20*nose,.145*nose),sk,n=24),ball((x-.10*nose,y-.86,z-.13),(.09*nose,.11*nose,.085*nose),sk,n=20),ball((x+.10*nose,y-.86,z-.13),(.09*nose,.11*nose,.085*nose),sk,n=20),ball((x,y-.84,z+.06),(.07*nose,.10*nose,.20),sk,n=20)]
    ears=[ball((x+s*.92*wide,y+.02,z-.02),(.11,.17,.23),sk,n=24) for s in(-1,1)]
    neck=tube([(x,y+.10,z-.75),(x,y+.12,z-1.25),(x,y+.14,z-1.75)],[.42,.38,.46],sk)
    lids=[]
    body=weld([skull]+nz+ears+[neck],sk,vox=.022,sm=10); parts.append(body)
    ew=mat('#fbf8f2',.12,coat=.6,clay=False if not kit.CLAY else None)
    for s in(-1,1):
        ex,ey,ez=x+s*.335*wide,y-.70,z+.17
        parts.append(ball((ex,ey,ez),(eye,eye*.82,eye*1.12),ew,n=40))
        # iris and pupil sit on the front of the eye, turned towards the look direction
        lx,lz=look; d=Vector((lx,-1,lz)).normalized(); R=Vector((eye,eye*.82,eye*1.12))
        def at(k): return (ex+d.x*R.x*k,ey+d.y*R.y*k,ez+d.z*R.z*k)
        parts.append(ball(at(.80),(eye*.60,eye*.26,eye*.62),mat(iris,.15,coat=1),n=32))
        parts.append(ball(at(.93),(eye*.36,eye*.17,eye*.38),mat('#0b0605',.08,coat=1),n=28))
        parts.append(ball((at(1.0)[0]-.055,at(1.0)[1]-.040,at(1.0)[2]+.075),.032,mat('#ffffff',.1,emit=2.2),n=16))
        # eyelid: a slightly bigger shell, only its top part
        L=lid if not isinstance(lid,(tuple,list)) else lid[0 if s<0 else 1]
        cut=math.pi*.5; v=[];f=[];a=36;b=12;K=1.07
        for j in range(b+1):
            t=cut*j/b
            for i in range(a):
                p=2*math.pi*i/a; h=Vector((math.sin(t)*math.cos(p),math.sin(t)*math.sin(p),math.cos(t)))
                ang=-(.5-L)*2.1; h=Vector((h.x,h.y*math.cos(ang)-h.z*math.sin(ang),h.y*math.sin(ang)+h.z*math.cos(ang)))
                v.append((ex+h.x*R.x*K,ey+h.y*R.y*K,ez+h.z*R.z*K))
        for j in range(b):
            for i in range(a): f.append((j*a+i,(j+1)*a+i,(j+1)*a+(i+1)%a,j*a+(i+1)%a))
        o=obj('lid',v,f,sk); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.03; parts.append(o)
        bz=browz if not isinstance(browz,(tuple,list)) else browz[0 if s<0 else 1]
        hair=mat(brow,.6,bump=.5,bscale=60)
        parts.append(tube([(x+s*.13,y-.90,z+.50+bz-browt*.12),(x+s*.34,y-.885,z+.585+bz),(x+s*.60,y-.72,z+.50+bz+browt*.10)],[browr*.8,browr*1.15,browr*.35],hair,flat=.8))
        parts.append(ball((x+s*.55*wide,y-.60,z-.23),(.17,.10,.12),mat(blush,.6,sss=.3),n=24)) if False else None
    lip=mat('#8d4231',.45,sss=.2); dark=mat('#3a0f0f',.5)
    mz=z-.50*long
    if mouth=='flat': parts.append(tube([(x-.24,y-.80,mz+.015),(x,y-.865,mz),(x+.24,y-.80,mz+.015)],[.012,.026,.012],lip))
    if mouth=='worry': parts.append(tube([(x-.21,y-.79,mz-.05),(x-.02,y-.86,mz+.03),(x+.22,y-.785,mz-.06)],[.014,.028,.014],lip))
    if mouth=='grin':
        def g(q): 
            a,b,h=q; h=h*.55-.0
            h+= .42*a*a
            return np.array([a,b,h])
        parts.append(ball((x,y-.775,mz-.02),(.30,.10,.17),dark,g,n=36))
        parts.append(ball((x,y-.815,mz+.035),(.24,.075,.085),mat('#fffdf6',.2,coat=.5),lambda q:np.array([q[0],q[1],q[2]*.6+.45*q[0]*q[0]]),n=32))
    if mouth=='o': parts.append(ball((x,y-.80,mz-.04),(.13,.09,.16),dark,n=30))
    return [p for p in parts if p]
