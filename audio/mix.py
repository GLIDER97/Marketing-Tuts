# Builds a reel's soundtrack: voices + music + effects -> work/<reel>.wav      python audio/mix.py 01-name
# The reel's own music plan is reels/<reel>/music.py: a function music(s,b,e,X,E) that places the blocks below.
#   s = the song, b('a1') / e('a1') = when that line begins / ends, X('dhoom') = times of an effect, E = end of the video
# Music is written here as notes and played through the FluidR3 GM instruments (MIT licence).
import numpy as np,subprocess,sys,json,wave,mido,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from sounds import R,T,lp,hp,nz,whoosh,popf,click,thud,ding,success,scrib,poof,buzz,riser,tickroll
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
def load(f,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,*(['-af',af] if af else []),'-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout,np.float32).astype(float)
def loadst(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(R),'-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,2)
# ---- effects ----
def env(t,a,d): return np.minimum(1,t/a)*np.exp(-t*d)
def boing(): t=T(.55); return np.sin(2*np.pi*(190*t+26*np.sin(2*np.pi*13*t)/6+90*t*t))*np.exp(-t*6)
def boom(): t=T(1.5); return np.sin(2*np.pi*(34*t+70*(1-np.exp(-t*14))/14))*np.exp(-t*3)+.35*lp(nz(1.5),500)*np.exp(-t*7)
def swish(): return whoosh(.28)
def crumple(): t=T(.45); g=(np.random.default_rng(4).random(len(t))>.994).astype(float); return hp(lp(np.convolve(g*nz(.45)*3,np.exp(-np.arange(300)/60),'same'),7000),900)*np.exp(-t*3)*1.2+hp(nz(.45),2500)*.12*np.exp(-t*7)
def heart(): t=T(.42); b=lambda s:np.where(t>s,np.sin(2*np.pi*52*(t-s))*np.exp(-(t-s)*20),0); return (b(0)+.75*b(.16))*1.5
def braam():
    t=T(2.4); o=0
    for f,a in((36.7,1),(73.4,.9),(110,.5),(146.8,.45),(174.6,.25)): o=o+a*np.tanh(3*np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*f*.5*t)))
    return lp(o,1500)*np.minimum(1,t*18)*np.exp(-t*1.5)*.42+boom()[:0].sum()
def thunder(): t=T(2.2); return (lp(nz(2.2),260)*2.6*np.exp(-t*1.6)*(1+.6*np.sin(2*np.pi*5*t))+hp(nz(2.2),1200)*.5*np.exp(-t*14))
def scratch():
    t=T(.5); f=700+900*np.sin(2*np.pi*3.4*t+1); ph=np.cumsum(f)/R; return (np.sin(2*np.pi*ph)*.45+hp(lp(nz(.5),4200),700)*.6)*np.abs(np.sin(2*np.pi*3.4*t+.4))*np.exp(-t*2.4)*1.1
def sniff(): t=T(.32); return hp(lp(nz(.32),5200),1300)*np.sin(np.pi*np.clip((t%.16)/.16,0,1))**2*.8
def rustle(d=.8): t=T(d); return hp(lp(nz(d),7000),1800)*(np.abs(np.sin(2*np.pi*5.3*t))**3*.7+.15)*np.sin(np.pi*t/d)*.55
def birds():
    d=7; o=np.zeros(int(d*R)); g=np.random.default_rng(12)
    for _ in range(16):
        s=g.uniform(0,d-.5); f=g.uniform(2300,4200); n=g.integers(2,5)
        for k in range(n): t=T(.09); x=np.sin(2*np.pi*(f*t+g.uniform(-6000,7000)*t*t))*np.sin(np.pi*t/.09)**2*g.uniform(.12,.35); j=int((s+k*.12)*R); o[j:j+len(x)]+=x
    return o
def crickets():
    d=2.6; t=T(d); return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>0)*((t%.62)<.3)*.22*np.minimum(1,t*5)*np.minimum(1,(d-t)*3)
def zoom(): t=T(.6); return np.sin(2*np.pi*(900*t-640*t*t))*np.exp(-t*4)*.3+whoosh(.6)
def crowd(d=6.5,b=0):
    t=T(d); x=lp(hp(nz(d),320),1900)+.5*lp(hp(nz(d),900),3200); m=1+.25*np.sin(2*np.pi*.7*t)+.18*np.sin(2*np.pi*1.9*t+1); return x*m*np.minimum(1,t*2.5)*np.minimum(1,(d-t)*.8)*.55
def roar():
    d=4.6; t=T(d); x=crowd(d)*1.7*(1+1.1*np.exp(-t*1.1)); w=0
    for f,s in((1900,.1),(2300,.55),(2100,1.2),(2600,1.7)): w=w+np.where((t>s)&(t<s+.4),np.sin(2*np.pi*(f*t+40*np.sin(2*np.pi*9*t)/9)),0)*.10
    return x+w
def bat(): t=T(.22); return (np.sin(2*np.pi*430*t)*.8+np.sin(2*np.pi*910*t)*.4+hp(nz(.22),1800)*.7*np.exp(-t*90))*np.exp(-t*34)*1.3
def umb(): t=T(.3); return whoosh(.3)*.6+np.concatenate([np.zeros(int(.12*R)),thud()])[:len(t)]*.6
def tick(): t=T(.12); return np.sin(2*np.pi*1200*t)*np.exp(-t*60)+.5*np.sin(2*np.pi*300*t)*np.exp(-t*40)
def buzzer(): t=T(.75); return lp(np.sign(np.sin(2*np.pi*116*t))+np.sign(np.sin(2*np.pi*123*t)),1800)*np.minimum(1,t*60)*np.minimum(1,(.75-t)*20)*.3
def quack(): t=T(.24); f=330-300*t; ph=np.cumsum(f)/R; x=np.tanh(4*np.sin(2*np.pi*ph)); return (hp(lp(x,2600),650))*np.sin(np.pi*np.clip(t/.24,0,1))**.6*.8
def fire(): t=T(.7); return lp(nz(.7),1500)*np.exp(-t*9)*.9+hp(nz(.7),3500)*np.exp(-t*5)*(np.random.default_rng(3).random(len(t))>.9)*.8
def kaching():
    o=np.zeros(int(1.3*R))
    for i,(f,s) in enumerate(((1568,0),(2093,.09),(2637,.18))): d=ding(f); j=int(s*R); o[j:j+len(d)]+=d*.8
    c=hp(nz(.09),2600)*np.exp(-T(.09)*40)*.5; o[:len(c)]+=c; return o
def tickt():
    o=np.zeros(int(3.4*R)); c=tick()
    for i in range(6): j=int(i*.55*R); o[j:j+len(c)]+=hp(c,700)*(.6 if i%2 else .85)
    return o
def callend():
    o=np.zeros(int(.8*R))
    for i in range(3): t=T(.13); x=np.sin(2*np.pi*425*t)*np.minimum(1,t*200)*np.minimum(1,(.13-t)*200)*.5; j=int(i*.22*R); o[j:j+len(x)]+=x
    return o
def shutter():
    d=.75; t=T(d); r=hp(lp(nz(d),5200),500)*(.5+.5*np.sign(np.sin(2*np.pi*38*t)))*np.where(t<.4,1,0)*.55; k=thud(); j=int(.17*R); o=r.copy(); m=min(len(k),len(o)-j); o[j:j+m]+=k[:m]*1.1; return o
def chime():
    o=np.zeros(int(1.9*R))
    for i,f in enumerate((1047,1319,1568,2093,2637)): d=ding(f); j=int(i*.09*R); o[j:j+len(d)]+=d*.55
    return o
def busy():
    o=np.zeros(int(2.2*R))
    for i in range(4): t=T(.27); x=np.sin(2*np.pi*425*t)*np.minimum(1,t*200)*np.minimum(1,(.27-t)*200)*.5; j=int(i*.5*R); o[j:j+len(x)]+=x
    return o
def dhoom():
    t=T(1.3); o=boom()[:len(t)]*1.1
    for f,a in((98,.5),(196,.5),(233,.4),(294,.35),(392,.3)): o=o+a*np.tanh(2.2*np.sin(2*np.pi*f*t+.8*np.sin(2*np.pi*5.5*t)*t))*np.exp(-t*4.2)
    return o*.75+hp(nz(1.3),3000)*np.exp(-t*16)*.4
def tear():
    d=.42; t=T(d); g=(np.random.default_rng(8).random(len(t))>.985).astype(float); c=np.convolve(g*nz(d)*2.4,np.exp(-np.arange(160)/34),'same'); return (hp(lp(nz(d),6500),1100)*(.45+.55*np.abs(np.sin(2*np.pi*(34*t+30*t*t))))+hp(c,1400))*np.minimum(1,t*70)*np.minimum(1,(d-t)*14)
def wah():
    o=np.zeros(int(1.25*R))
    for i,(f,d) in enumerate(((233,.26),(220,.26),(196,.62))):
        t=T(d); v=f*(1+(.018*np.sin(2*np.pi*6*t) if i==2 else 0)-(.05*t if i==2 else 0)); ph=np.cumsum(v*np.ones(len(t)))/R; x=sum(np.sin(2*np.pi*ph*k)/k*np.exp(-((k*f-(500+900*np.sin(np.pi*np.clip(t/d,0,1))))/620)**2) for k in range(1,12)); x=x*np.minimum(1,t*40)*np.minimum(1,(d-t)*18); j=int(i*.29*R); o[j:j+len(x)]+=x*1.6
    return o
def glass():
    d=.7; t=T(d); o=hp(nz(d),3200)*np.exp(-t*34)*.9; g=np.random.default_rng(21)
    for _ in range(26): f=g.uniform(2200,7200); j=int(g.uniform(0,.22)*R); u=T(d)[:len(t)-j]; o[j:]+=np.sin(2*np.pi*f*u)*np.exp(-u*g.uniform(14,40))*g.uniform(.05,.2)
    return o
def knock(): t=T(.16); return (np.sin(2*np.pi*(150*t-120*t*t))*1.1+np.sin(2*np.pi*410*t)*.4+lp(nz(.16),1400)*.8*np.exp(-t*80))*np.exp(-t*32)
def steam(): t=T(1.0); return hp(lp(nz(1.0),8000),2600)*np.minimum(1,t*30)*np.exp(-t*2.6)*.6+np.sin(2*np.pi*(1900*t+260*t*t))*np.exp(-t*3)*.16*np.minimum(1,t*12)
def flap():
    o=np.zeros(int(.6*R)); g=lp(hp(nz(.07),500),3600)*np.sin(np.pi*T(.07)/.07)
    for i in range(6): j=int(i*.09*R); o[j:j+len(g)]+=g*(1-i*.13)
    return o
def ghost(d=1.7): t=T(d); f=520+190*np.sin(2*np.pi*.55*t-.6)+16*np.sin(2*np.pi*6*t); ph=2*np.pi*np.cumsum(f)/R; return (np.sin(ph)+.25*np.sin(2*ph)+lp(nz(d),900)*.25)*np.sin(np.pi*t/d)**1.2*.5
def growl(d=.95): t=T(d); f=62+22*np.sin(2*np.pi*2.6*t)+9*np.sin(2*np.pi*9*t); x=np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/R))*(.55+.45*np.sin(2*np.pi*17*t)); return lp(x,700)*np.sin(np.pi*t/d)**.7*1.1
# ---- effects for the crime series ----
def at(o,x,s,g=1): j=int(s*R); x=x[:max(0,len(o)-j)]; o[j:j+len(x)]+=x*g; return o
def camera(): o=np.zeros(int(.75*R)); at(o,hp(nz(.03),2200)*np.exp(-T(.03)*90),0,1.1); at(o,click(),.0,1); at(o,hp(nz(.04),1500)*np.exp(-T(.04)*70),.07,.8); t=T(.62); return at(o,np.sin(2*np.pi*(5200*t+3600*t*t))*np.exp(-t*7)*.07,.1)
def siren(d=2.6): t=T(d); f=760+230*np.sin(2*np.pi*.95*t-1.2); ph=2*np.pi*np.cumsum(f)/R; x=lp(np.sin(ph)+.35*np.sin(2*ph)+.2*np.sin(3*ph),1500); return x*np.minimum(1,t*6)*np.clip((d-t)/1.2,0,1)*.45
def tubelight():
    o=np.zeros(int(.95*R))
    for s,d in((0,.05),(.13,.04),(.3,.07),(.5,.42)): t=T(d); at(o,(np.tanh(3*np.sin(2*np.pi*100*t))*.35+hp(nz(d),4000)*.12)*np.minimum(1,t*300)*np.minimum(1,(d-t)*30),s); at(o,click(),s,.6)
    return o
def squeak(): t=T(.3); f=950+700*np.sin(np.pi*t/.3)+60*np.sin(2*np.pi*38*t); return np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*t/.3)*.4
def step(): t=T(.2); return (np.sin(2*np.pi*(95*t-90*t*t))*np.exp(-t*30)+lp(nz(.2),1100)*.7*np.exp(-t*60)+hp(nz(.2),2500)*.12*np.exp(-t*90))
def slurp(): d=.62; t=T(d); return hp(lp(nz(d),3600),700)*(.35+.65*np.abs(np.sin(2*np.pi*(17*t+16*t*t))))*np.sin(np.pi*np.clip(t/d,0,1))**.7*(1+.6*t/d)*.9
def static(): d=.4; t=T(d); return hp(nz(d),1800)*(np.random.default_rng(6).random(len(t)//960+1).repeat(960)[:len(t)]*.8+.2)*np.exp(-t*6)*.6
def snore():
    o=np.zeros(int(2.9*R)); d=1.0; t=T(d); f=70+26*t; ph=np.cumsum(f)/R; x=np.tanh(4*np.sin(2*np.pi*ph))*(.5+.5*np.sin(2*np.pi*23*t)); x=lp(x,620)*np.sin(np.pi*t/d)**1.2*.75+hp(lp(nz(d),2400),500)*np.sin(np.pi*t/d)**2*.22; w=.55; q=T(w); v=np.sin(2*np.pi*(980*q-430*q*q))*np.sin(np.pi*q/w)**1.5*.16
    for s in(0,1.6): at(o,x,s); at(o,v,s+1.02)
    return o
def tiptoe():
    o=np.zeros(int(1.0*R))
    for i in range(9): t=T(.05); at(o,(np.sin(2*np.pi*(1700+230*(i%2))*t)+.5*np.sin(2*np.pi*3100*t))*np.exp(-t*90)*.6,i*.095)
    return o
def zipp(): d=.2; t=T(d); return hp(lp(nz(d),7500),1300)*(.4+.6*np.abs(np.sin(2*np.pi*(60*t+260*t*t))))*np.minimum(1,t*50)*np.exp(-t*7)
def lampclick(): o=np.zeros(int(.7*R)); at(o,click(),0,1.4); at(o,thud(),.0,.55); t=T(.6); return at(o,np.tanh(2*np.sin(2*np.pi*100*t))*np.exp(-t*5)*.12,.03)
def gulp(): t=T(.24); f=210+330*np.clip((t-.07)/.1,0,1)**2; return np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*t/.24)**1.4*.9
def giggle():
    o=np.zeros(int(.8*R))
    for i in range(5): t=T(.1); f=(1150+90*(i%2)-45*i)*(1+.12*np.sin(np.pi*t/.1)); at(o,(np.sin(2*np.pi*np.cumsum(f)/R)+.3*np.sin(4*np.pi*np.cumsum(f)/R))*np.sin(np.pi*t/.1)**1.3*.34,i*.13)
    return o
def stamp(): o=np.zeros(int(.8*R)); at(o,thud(),0,1.5); at(o,knock(),0,1.0); return at(o,lp(nz(.12),2600)*np.exp(-T(.12)*45),0,.9)
def shutterup(): d=1.15; t=T(d); r=hp(lp(nz(d),5200),420)*(.45+.55*np.sign(np.sin(2*np.pi*(20*t+14*t*t))))*np.sin(np.pi*np.clip(t/d,0,1))**.5*.6; o=np.concatenate([r,np.zeros(int(.4*R))]); return at(o,thud(),d-.1,.9)
def mmf(): d=.62; t=T(d); f=205+60*np.sin(2*np.pi*3.4*t)+35*np.sin(2*np.pi*11*t); x=np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/R)); return lp(hp(x,170),820)*(.25+.75*np.abs(np.sin(2*np.pi*2.5*t))**.6)*np.sin(np.pi*t/d)**.5*.9   # a shout through tape
def coin(): d=.55; t=T(d); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in((3150,.5,13),(4720,.4,17),(6900,.25,24),(2210,.25,12)))*.8+click()[:1].sum()*0
FX=dict(mmf=(mmf,.55),ghost=(ghost,.4),growl=(growl,.8),glass=(glass,.6),knock=(knock,.8),steam=(steam,.4),flap=(flap,.5),thud=(thud,.6),poof=(poof,.4),busy=(busy,.3),dhoom=(dhoom,.8),tear=(tear,.75),wah=(wah,.55),boing=(boing,.4),pop=(popf,.33),scrib=(scrib,.42),swish=(swish,.42),boom=(boom,.85),ding=(ding,.2),crumple=(crumple,.6),click=(click,.5),success=(success,.28),whoosh=(whoosh,.48),heart=(heart,.8),braam=(braam,.75),thunder=(thunder,.7),scratch=(scratch,.45),buzz=(buzz,.4),sniff=(sniff,.4),rustle=(rustle,.4),leaves=(rustle,.45),birds=(birds,.4),zoom=(zoom,.5),crickets=(crickets,.6),crowd=(crowd,.17),roar=(roar,.36),bat=(bat,.6),umb=(umb,.5),tick=(tick,.4),buzzer=(buzzer,.4),quack=(quack,.45),riser=(riser,.35),fire=(fire,.25),kaching=(kaching,.32),tickt=(tickt,.25),callend=(callend,.32),ticks=(tickroll,.22),shutter=(shutter,.8),chime=(chime,.13),camera=(camera,.55),siren=(siren,.3),tubelight=(tubelight,.5),squeak=(squeak,.32),step=(step,.55),slurp=(slurp,.5),static=(static,.4),snore=(snore,.7),tiptoe=(tiptoe,.35),zip=(zipp,.35),lampclick=(lampclick,.7),gulp=(gulp,.6),giggle=(giggle,.35),stamp=(stamp,.9),shutterup=(shutterup,.6),coin=(coin,.25))
# ---- music through real instrument samples ----
class Song:
    def __init__(s): s.ev=[];s.ch={};s.pc=[];s.end={}
    def n(s,prog,t,d,p,v=80):
        if prog=='dr': c=9
        else:
            if prog not in s.ch:
                if len(s.pc)<15: c=[i for i in range(16) if i!=9][len(s.pc)]; s.pc.append((0,c,prog))
                else:  # only 15 instruments fit at once: take over the one that has been silent longest
                    old=min(s.ch,key=s.end.get); assert s.end[old]<t-.3,'too many instruments at once'; c=s.ch.pop(old); s.pc.append((t-.05,c,prog))
                s.ch[prog]=c
            c=s.ch[prog]; s.end[prog]=max(s.end.get(prog,0),t+d)
        for q in (p if isinstance(p,(list,tuple)) else [p]): s.ev.append((t,1,c,q,int(max(1,min(127,v))))); s.ev.append((t+d,0,c,q,0))
    def render(s,name,dur):
        m=mido.MidiFile(ticks_per_beat=960); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=1000000))
        last=0
        for t,on,c,q,v in [(-1,-1,c,p,0) for t,c,p in s.pc if t==0]+sorted(s.ev+[(t,-1,c,p,0) for t,c,p in s.pc if t>0],key=lambda e:(round(e[0]*960),e[1])):
            k=round(max(0,t)*960)
            if on<0: tr.append(mido.Message('program_change',channel=c,program=q,time=k-last)); last=k; continue
            tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=q,velocity=v,time=k-last)); last=k
        m.save(f'work/{name}.mid'); subprocess.run(['fluidsynth','-ni','-q','-g','0.7','-r',str(R),'-F',f'work/{name}.music.wav',SF,f'work/{name}.mid'],check=True,capture_output=True)
        x=loadst(f'work/{name}.music.wav'); L=int(dur*R); y=np.zeros((L,2)); y[:min(L,len(x))]=x[:L]; return y
PZ,BSN,CLR,STR,TRM,CHO,HIT,TBN,TUB,TRP,MTR,BRS,MAR,XYL,NYL,BAS,KAL,FLU,PAD,PNO,TIM,TAI,GLK,SIT,VIO,ACC,HRN=45,70,71,48,44,52,55,57,58,56,59,61,12,13,24,33,108,73,89,0,47,116,9,104,40,21,60
def groove(s,a,b,bpm,key=60,v=1.0,style='pop',prog=((0,4,7),(9,12,16),(5,9,12),(7,11,14))):
    q=60/bpm; i=0; mel=[7,9,12,9,16,14,12,9, 7,9,12,14,16,19,16,14]
    while a+i*q/2<b-.03:
        t=a+i*q/2; bar=i//8; c=prog[bar%4]
        if i%4==0: s.n('dr',t,.1,36,105*v)
        if i%4==2: s.n('dr',t,.1,39,92*v); s.n('dr',t,.1,38,60*v)
        s.n('dr',t,.05,42 if i%4!=3 else 46,(58 if i%2 else 44)*v)
        if style=='dhol':
            if i%8 in(0,3,6): s.n(TAI,t,.3,48,100*v)
            if i%8 in(2,5,7): s.n('dr',t,.1,64,96*v); s.n('dr',t+q/4,.1,63,80*v)
        if i%8 in(0,3,6): s.n(BAS,t,q*.45,key-24+c[0]%12,96*v)
        if i%2==1: s.n(NYL,t,q*.3,[key+x for x in c],58*v)
        s.n(MAR,t,q*.4,key+12+mel[(i+bar*3)%16]%24,74*v if i%2==0 else 58*v)
        if i%8==0: s.n(STR,t,min(4*q,b-t),[key+x for x in c],42*v)
        i+=1
def final(s,t,key=60): s.n(MAR,t,.8,[key+12,key+16,key+19],80);s.n(NYL,t,.9,[key,key+4,key+7],70);s.n(BAS,t,.8,key-24,95);s.n('dr',t,.2,36,110);s.n('dr',t,.8,49,60);s.n(GLK,t,.8,key+36,50)
def sneaky(s,a,b,bpm,key=57,v=1.0,lead=CLR):
    q=60/bpm; i=0; m=[0,None,3,None,7,None,6,None,5,None,3,None,2,3,None,None]; B=[0,7,0,7,-2,5,-4,3]
    while a+i*q/2<b-.03:
        t=a+i*q/2
        if i%2==0: s.n(PZ,t,.2,key-12+B[(i//2)%8],92*v); s.n(BSN,t,.12,key-24+B[(i//2)%8],62*v)
        else: s.n(PZ,t,.15,[key+3,key+7],56*v)
        x=m[i%16]
        if x is not None: s.n(lead,t,q*.36,key+12+x,64*v); s.n(XYL,t,.1,key+24+x,34*v)
        if i%8==6: s.n('dr',t,.1,76,60*v)
        i+=1
# building blocks for the short comedies: each one plays from a to b
def chai(s,a,b,bpm=100,key=60,lead=SIT,v=1.0):      # light folk tune with tabla
    q=60/bpm; i=0; mel=[16,None,14,16,19,None,16,14, 12,None,9,12,14,None,16,None, 19,None,21,19,16,None,14,12, 14,None,16,14,12,None,None,None]
    while a+i*q/2<b-.04:
        t=a+i*q/2; c=[(0,4,7),(9,12,16),(5,9,12),(7,11,14)][(i//8)%4]; m=mel[i%32]
        if m is not None: s.n(lead,t,min(q*.55,b-t),key+m,76*v)
        if i%2: s.n(NYL,t,q*.3,[key+x for x in c],50*v)
        if i%4==0: s.n(BAS,t,q*.9,key-24+c[0]%12,84*v); s.n(TAI,t,.2,48,62*v)
        if i%8 in(3,6): s.n('dr',t,.1,64,72*v); s.n('dr',t+q/4,.1,63,58*v)
        i+=1
def sad(s,a,b,v=1.0):                             # one lonely violin
    s.n(STR,a,b-a,[45,52,57,60],54*v); s.n(PNO,a,min(1.6,b-a),33+12,62*v); k=0
    for d,p in((.05,76),(.55,75),(.8,76),(1.3,72),(1.75,71),(2.1,69),(2.7,68)):
        if a+d<b-.15: s.n(VIO,a+d,min(.55,b-a-d),p,72*v)
def tense(s,a,b,p=(45,52,57),v=1.0):
    s.n(TRM,a,b-a,list(p),62*v); n=int((b-a)/.26)
    for i in range(n): s.n(PZ,a+i*.26,.15,p[0]+(0 if i%2 else 12),(46+i*4)*v if i<14 else 100*v)
def chase(s,a,b,bpm=150,key=45,v=1.0):             # the hero walks in
    q=60/bpm; i=0
    while a+i*q/2<b-.04:
        t=a+i*q/2; r=[0,0,3,0,5,0,6,5][i%8]; s.n(STR,t,q*.4,[key+r,key+12+r],(84 if i%2==0 else 66)*v)
        if i%4==0: s.n('dr',t,.1,36,110*v); s.n(TAI,t,.3,43,100*v)
        if i%4==2: s.n('dr',t,.1,39,86*v)
        if i%8 in(0,3): s.n(BRS,t,q*.5,[key+12,key+19,key+24],88*v)
        i+=1
def hit(s,t,k=0,v=.86):
    c=((45,57,60,64),(46,58,62,65),(47,59,62,68))[k%3]; s.n(HIT,t,.22,c[1:],100*v); s.n(BRS,t,.22,c,96*v); s.n(TAI,t,.3,43,118*v); s.n('dr',t,.5,49,84*v)
def shehnai(s,a,b,bpm=112,key=62,v=1.0):           # wedding band
    q=60/bpm; i=0; mel=[7,None,9,10,12,None,10,9, 7,9,7,5,4,None,5,7, 12,None,14,12,10,None,9,7, 9,10,9,7,5,4,2,None]
    while a+i*q/2<b-.04:
        t=a+i*q/2; m=mel[i%32]
        if m is not None: s.n(111,t,min(q*.6,b-t),key+7+m-7,86*v)
        if i%4==0: s.n(BAS,t,q*.9,key-24,86*v); s.n(STR,t,min(q*2,b-t),[key-12,key-5,key],44*v)
        if i%8 in(0,3,6): s.n(TAI,t,.3,48,96*v)
        if i%8 in(2,5,7): s.n('dr',t,.1,64,92*v); s.n('dr',t+q/4,.1,63,76*v)
        s.n('dr',t,.05,54,(52 if i%2 else 70)*v); i+=1
def lullaby(s,a,b,key=60,v=1.0):
    q=.42; i=0; mel=[16,19,24,19,17,21,24,21,14,19,23,19,16,19,24,28]
    while a+i*q/1<b-.05: t=a+i*q; s.n(GLK,t,.8,key+12+mel[i%16],56*v); s.n(NYL,t,.6,key+mel[i%16]-12,50*v); i+=1
    s.n(PAD,a,b-a,[key-12,key-5,key+4],44*v)
def love(s,a,b,key=60,v=1.0):
    s.n(STR,a,b-a,[key,key+4,key+7,key+12],78*v); s.n(GLK,a+.1,.8,key+24,56*v); s.n(PNO,a,1.4,[key-12,key,key+4,key+7],70*v)
    for d,p,l in((.08,19,.42),(.5,21,.3),(.8,24,.7),(1.5,23,.35),(1.85,21,.35),(2.2,19,.8)):
        if a+d<b-.12: s.n(VIO,a+d,min(l,b-a-d),key+p,68*v)
AF={'trailer':'bass=g=5:f=110,aecho=0.85:0.75:70|130:0.16|0.10','stadium':'aecho=0.9:0.7:85:0.12','phone':'highpass=f=300,lowpass=f=3400,volume=1.3','big':'aecho=0.85:0.8:120|260:0.35|0.22','crime':'acompressor=threshold=0.05:ratio=5:attack=4:release=90:makeup=3,bass=g=4:f=110,aecho=0.85:0.7:60|120:0.13|0.08'}  # voice effects: "fx" in lines.json
def build(a):
    q=json.load(open(f'work/cues-{a}.json')); LN=json.load(open(f'reels/{a}/lines.json')); L=int(q['dur']*R); vo=np.zeros((L,2)); fx=np.zeros((L,2)); last=[]
    def put(m,x,t,g=1,pan=0):
        i=int(t*R)
        if i<0: x=x[-i:]; i=0
        x=x[:max(0,L-i)]; m[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.414; m[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.414
    for id,t,g in q['cues']: x=load(f'work/voices/{a}/{id}.wav',AF.get(LN[id].get('fx'))); v=np.sqrt(np.mean(x[np.abs(x)>.02]**2)); put(vo,x*(.17/v),t,g); last.append((round(t,2),round(t+len(x)/R,2),id))
    last.sort()
    for p,n in zip(last,last[1:]):
        if n[0]<p[1]-.12: print('  overlap',a,p,n)
    for i,(n,t,g,pan) in enumerate(q['sfx']): f,b=FX[n]; put(fx,f(),t,b*g,[-.25,.25,0][i%3])
    V={n:(t,t+len(load(f'work/voices/{a}/{n}.wav'))/R-.1) for n,t,_ in q['cues']}; X=lambda n:[t for m,t,_,_ in q['sfx'] if m==n]
    G=dict(globals()); exec(open(f'reels/{a}/music.py').read(),G); s=Song(); G['music'](s,lambda n:V[n][0],lambda n:V[n][1],X,q['dur']-.62); loud=G.get('LOUD',.31)
    mu=s.render(a,q['dur']); r=np.sqrt(np.mean(mu[np.abs(mu)>.003]**2)) if np.any(np.abs(mu)>.003) else 1; mu*=.1/r
    e=np.abs(vo).max(1)[::480]; e=np.convolve(e,np.ones(7)/7,'same'); g=0;o=[]
    for v in e: tg=1 if v>.012 else 0; g+=(tg-g)*(.35 if tg>g else .06); o.append(g)
    du=np.interp(np.arange(L),np.arange(len(o))*480,o)
    mix=vo+fx*.42*(1-.3*du)[:,None]+mu*loud*3.0*(1-.58*du)[:,None]; fo=int(.35*R); mix[-fo:]*=np.linspace(1,0,fo)[:,None]; mix=np.tanh(mix*1.05)/1.05
    w=wave.open(f'work/{a}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes()); w.close()
    print(a,'dur',q['dur'],'last voice ends',last[-1][1])
if __name__=='__main__':
    for a in sys.argv[1:]: build(a)
