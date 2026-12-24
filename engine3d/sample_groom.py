import sys,time; import kit; from kit import *; import people
from people import head
out=sys.argv[1]; kit.CLAY=len(sys.argv)>2 and sys.argv[2]=='clay'; smp=int(sys.argv[3]) if len(sys.argv)>3 else 48; pct=float(sys.argv[4]) if len(sys.argv)>4 else 1
reset(); S=kit.S; random.seed(4)
SK='#c68a5c'
def tr2(q):
    a,b,h=q
    if h<0: k=1/max(.001,math.hypot(a,b)) if h>-.999 else 0; a*=k; b*=k; h*=2.6
    return np.array([a,b,h])
def dulha():
    p=head((0,0,0),SK,jaw=1.25,wide=1.0,long=1.12,nose=1.25,eye=.245,lid=(.50,.36),look=(.42,-.06),browz=(-.05,.05),browt=-.5,browr=.07,mouth='worry')
    M=mat('#120c0b',.42,bump=.9,bscale=14,stretch=(1.2,9,9),coat=.15)
    # only his right half of the moustache is there
    p.append(tube([(.0,-.985,-.315),(-.16,-1.02,-.30),(-.36,-.93,-.40),(-.56,-.76,-.43),(-.76,-.66,-.28),(-.80,-.68,-.10),(-.68,-.74,-.05)],[.05,.125,.135,.10,.065,.04,.018],M,flat=.75))
    # shaved patch
    # safa: folded cloth, wound around the head
    PK='#d81e63'; PK2='#ef4b86'
    c1=mat(PK,.62,sheen=.5,bump=.25,bscale=90); c2=mat(PK2,.62,sheen=.5,bump=.25,bscale=90); gd=mat('#f0b429',.28,metal=.85)
    p.append(ball((0,.10,.92),(.99,.97,.66),c1))
    for i in range(9):
        k=i/8; z0=.68+.07*i; r=1.02+.10*math.sin(k*3.1)-.34*k*k; tilt=.34-.10*k
        pts=[]
        for j in range(25):
            a=2*math.pi*j/24; pts.append((r*math.cos(a),.10+r*.98*math.sin(a),z0+.10*i*.55+tilt*math.cos(a)*(.5 if i%2 else .85)*(1 if i%3 else -1)+.10*math.sin(a)*1.0+.04))
        p.append(tube(pts,.135-.03*k,c1 if i%2 else c2,res=4))
    p.append(tube([(.55,.55,1.35),(.95,.75,1.05),(1.12,.95,.2),(1.18,.95,-.8),(1.12,.85,-1.9)],[.10,.20,.27,.27,.22],c2,flat=.45))
    J=.16
    p.append(ball((0,-1.03,.98+J),(.15,.07,.19),gd,n=28)); p.append(ball((0,-1.08,.98+J),(.095,.06,.13),mat('#0b8f55',.05,coat=1),n=28))
    for i in range(9):
        a=(i-4)*.16; p.append(tube([(0,-1.0,1.28),(math.sin(a)*.34,-.98,1.28+.42*math.cos(a)),(math.sin(a)*.62,-.93,1.28+.62*math.cos(a)-.10*abs(i-4)*.3)],[.012,.035,.008],mat('#fffaf0',.7,sheen=.6),flat=.5))
    # sherwani
    cr=mat('#f6e6c3',.55,sheen=.4,bump=.22,bscale=120)
    def tr(q):
        a,b,h=q; 
        if h>0: a*=1-.12*h
        else:
            k=1/max(.001,math.hypot(a,b)) if h>-.999 else 0; a*=k*(1-.06*h); b*=k; h*=2.6
        return np.array([a,b,h])
    p.append(ball((0,.22,-2.95),(1.42,.80,1.42),cr,tr))
    p.append(tube([(0,.12,-1.20),(0,.12,-1.52)],[.52,.66],cr)); p.append(ball((0,.15,-1.62),(1.0,.62,.42),cr)); 
    p.append(tube([(.13,-.40,-1.20),(.0,-.44,-1.42),(0,-.55,-2.0),(0,-.60,-3.0),(0,-.60,-4.6)],[.03,.045,.05,.05,.05],gd,flat=1))
    ring=[(.52*math.cos(a),.12+.52*math.sin(a),-1.18) for a in [2*math.pi*j/24 for j in range(25)]]; p.append(tube(ring,.035,gd,res=3))
    for i in range(6): p.append(ball((.0,-.62-.03*math.sin(i*.6),-1.75-.34*i),.062,gd,n=20))
    for s in(-1,1):
        for i in range(6):
            for j in range(3):
                X=s*(.36+.30*j); Z=-1.95-.42*i-(.2 if j%2 else 0); Y=.22-.80*math.sqrt(max(.02,1-(X/1.42)**2-((Z+2.95)/1.42)**2))-.012
                if (X/1.42)**2+((Z+2.95)/1.42)**2<.92: p.append(ball((X,Y,Z),(.035,.018,.055),gd,n=12))
    # stole
    st=mat('#c2185b',.5,sheen=.5,bump=.25,bscale=80)
    p.append(tube([(-.62,.30,-1.45),(-.82,-.30,-1.85),(-.80,-.62,-2.6),(-.72,-.62,-3.6),(-.70,-.5,-4.4)],[.20,.27,.29,.29,.29],st,flat=1.0))
    p[-1].scale=(1,1,1)
    for i in range(16): p.append(ball((-.50+.02*math.sin(i),-.93+.012*i if i<4 else -.90+.004*i,-1.95-.15*i),.03,gd,n=12))
    # beads
    for i in range(26):
        t=(i-12.5)/12.5; X=.60*t*1.0; Z=-1.42-.72*(1-t*t); Y=-.50-.16*(1-abs(t))-.02
        p.append(ball((X,Y,Z),.05,mat('#fff6e6',.12,coat=1),n=16))
    # arms: sleeve and hand pointing at the missing half
    p.append(tube([(1.15,.25,-2.05),(1.55,.05,-2.75),(1.50,-.55,-2.95),(1.18,-1.02,-2.05),(1.02,-1.16,-1.45)],[.36,.34,.31,.25,.20],cr))
    p.append(tube([(1.05,-1.13,-1.55),(1.01,-1.17,-1.40)],[.225,.215],gd))
    sk=mat(SK,.48,sss=.22)
    h=[ball((.95,-1.20,-1.16),(.20,.15,.22),sk,n=24),tube([(.88,-1.24,-1.06),(.72,-1.27,-.82),(.52,-1.24,-.60)],[.080,.074,.058],sk),tube([(1.05,-1.14,-1.20),(.98,-1.33,-1.02),(.86,-1.40,-1.14)],[.08,.075,.06],sk),tube([(1.02,-1.14,-1.30),(.94,-1.34,-1.16),(.83,-1.38,-1.27)],[.076,.072,.058],sk),tube([(.90,-1.12,-1.28),(.76,-1.26,-1.18),(.74,-1.34,-1.06)],[.075,.07,.055],sk)]
    p.append(weld(h,sk,vox=.018,sm=4))
    p.append(tube([(-1.15,.25,-2.05),(-1.55,.15,-2.9),(-1.58,-.05,-4.2)],[.36,.34,.30],cr))
    return p
def chintu():
    CS='#d39a6b'
    p=head((0,0,0),CS,jaw=.9,wide=.98,long=.98,nose=.85,eye=.285,lid=(.12,.12),look=(-.30,.05),browz=(.12,.12),browt=.2,browr=.05,mouth='grin',brow='#1b110e')
    H=mat('#1d1210',.5,bump=.8,bscale=20,stretch=(5,5,1.5),coat=.1); hs=[ball((0,.14,.40),(.97,.93,.72),H,lambda q:np.array([q[0],q[1],q[2] if q[2]>(.12 if q[1]<-.2 else -.45) else (.12 if q[1]<-.2 else -.45)]))]
    random.seed(9)
    for i in range(46):
        a=random.uniform(0,2*math.pi); e=random.uniform(.12,1.0); r=math.sqrt(1-e*e*.92)
        d=Vector((r*math.cos(a),r*math.sin(a)+.05,e)); 
        if d.y<-.55 and d.z<.45: d.z=.55
        b=Vector((d.x*.84,.12+d.y*.82,.36+d.z*.62)); t=b+Vector((d.x*.30,d.y*.26-.05,.26+.30*d.z)); mid=(b+t)/2+Vector((0,0,.05))
        hs.append(tube([b,mid,t],[.19,.12,.012],H))
    p.append(weld(hs,H,vox=.026,sm=2))
    hd=mat('#19a7b8',.75,sheen=.7,bump=.35,bscale=70); dk=mat('#0f7f8d',.75,sheen=.7,bump=.35,bscale=70)
    p.append(ball((0,.22,-2.75),(1.12,.72,1.32),hd,tr2)); p.append(tube([(.62*math.cos(a),.10+.56*math.sin(a),-1.36-.10*math.sin(a+math.pi)) for a in [2*math.pi*j/16 for j in range(17)]],.23,dk,res=4))
    w=mat('#fffaf0',.7)
    for s in(-1,1): p.append(tube([(s*.17,-.50,-1.55),(s*.19,-.60,-1.95),(s*.18,-.60,-2.30)],[.028]*3,w))
    rd=mat('#de3526',.5); 
    for s in(-1,1): p.append(tube([(s*.45,-.40,-1.45),(s*.28,-.62,-2.0),(0,-.66,-2.62)],[.022]*3,rd))
    # arm up with the trimmer
    p.append(tube([(-.92,.15,-2.0),(-1.42,-.15,-2.45),(-1.52,-.55,-2.05),(-1.42,-.72,-1.45)],[.30,.29,.25,.21],hd)); p.append(tube([(-1.43,-.71,-1.50),(-1.41,-.73,-1.36)],[.235,.225],dk))
    sk=mat(CS,.48,sss=.22); hx,hy,hz=-1.40,-.76,-1.12
    h=[ball((hx,hy,hz),(.19,.15,.21),sk,n=24)]+[tube([(hx+.13,hy-.02,hz+.13-.10*i),(hx+.10,hy-.20,hz+.15-.10*i),(hx-.07,hy-.235,hz+.14-.10*i)],[.066,.066,.052],sk) for i in range(4)]
    p.append(weld(h,sk,vox=.018,sm=4))
    p.append(tube([(hx+.02,hy-.13,hz-.42),(hx,hy-.13,hz),(hx-.03,hy-.13,hz+.48)],[.085,.105,.10],mat('#23232b',.25,coat=.8)))
    p.append(tube([(hx-.03,hy-.13,hz+.48),(hx-.035,hy-.13,hz+.60)],[.115,.12],mat('#c9ccd4',.2,metal=1)));
    p.append(ball((hx,hy-.235,hz+.27),.03,mat('#ff3b2f',.3,emit=6),n=14))
    p.append(tube([(.92,.15,-2.0),(1.22,.05,-2.8),(1.20,-.1,-4.0)],[.30,.29,.26],hd))
    return p
g=group(dulha(),(-.62,0,0),(0,0,.10)); c=group(chintu(),(1.42,.75,-.52),(0,0,-.16),.86)
# backdrop: velvet curtain, marigold strings, bulbs
cv=mat('#8d1450',.7,sheen=.9,bump=.2,bscale=60); v=[];f=[];NX=260;NZ=6
for j in range(NZ+1):
    for i in range(NX+1):
        X=-6+12*i/NX; v.append((X,3.6+.17*math.sin(X*7.5)+.07*math.sin(X*17+1),-7+13*j/NZ))
for j in range(NZ):
    for i in range(NX): f.append((j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i))
obj('curtain',v,f,cv)
def flower(c,r,col):
    m=mat(col,.75,sheen=.3)
    def pet(q):
        a=math.atan2(q[1],q[0]); k=1+.16*math.sin(a*9+q[2]*7)+.08*math.sin(a*17-q[2]*13); return q*k
    return ball(c,(r,r,r*.8),m,pet,n=36)
for X in(-2.35,-1.55,1.75,2.55):
    for i in range(random.choice([9,12,14])): flower((X+.03*math.sin(i),2.7,4.2-.36*i),.20,'#ff9a14' if i%2 else '#ffc21f')
for k in range(4):
    for i in range(11):
        t=i/10; X=-3.2+k*1.6+1.6*t; flower((X,2.6,3.95-.95*(1-(2*t-1)**2)),.17,'#ff9a14' if i%3 else '#ffd84a')
for k in range(2):
    for i in range(22):
        t=i/21; X=-3.4+6.8*t; Z=2.35-1.3*k-.55*math.sin(math.pi*((t*2+.3*k)%1)); ball((X,3.0,Z),.055,mat('#ffcf7a',.3,emit=14),n=12)
area((-3.4,-5.2,3.8),(-.2,0,-.4),2.6,800,'#fffaf2'); area((4.0,-5.0,1.4),(.4,0,-.4),3.4,330,'#fff0e6'); area((-2.6,2.4,2.8),(-.5,0,.2),1.6,330,'#ff9fd0'); area((3.2,2.3,2.6),(1.2,.6,0),1.5,300,'#ffc37a'); area((0,-1.5,-3.6),(0,0,-1),3,45,'#ffe2d4')
camera((.10,-13.4,.10),(.10,0,-.60),66,focus=12.2,f=1.4)
t=time.time(); S.render.use_persistent_data=True; render(out,int(1080*pct),int(1920*pct),smp); print('SECONDS',round(time.time()-t,1))
