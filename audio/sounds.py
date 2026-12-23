# Sound effects made with maths (no downloaded sounds, so nothing to license).
import numpy as np
R=48000;rng=np.random.default_rng(3)
T=lambda d:np.arange(int(d*R))/R
def lp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(X/np.sqrt(1+(f/fc)**4),len(x))
def hp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(X*(f/fc)**2/np.sqrt(1+(f/fc)**4),len(x))
nz=lambda d:rng.standard_normal(int(d*R))
def whoosh(d=.55):
    t=T(d); x=nz(d); o=np.zeros(len(x)); e=np.sin(np.pi*np.clip(t/d,0,1))**2
    for k in range(6): fc=400*(1.8**k); o+=hp(lp(x,fc*1.4),fc*.7)*np.exp(-((t/d*6-k)**2)/1.6)
    return o*e*.9
def popf(f=520): t=T(.11); return np.sin(2*np.pi*(f*t+f*3.4*t*t))*np.exp(-t*32)
def click(): t=T(.05); return (np.sin(2*np.pi*1500*t)*.7+hp(nz(.05),3000)*.3)*np.exp(-t*110)
def thud(): t=T(.5); return np.sin(2*np.pi*(42*t+60*(1-np.exp(-t*20))/20))*np.exp(-t*8)+.5*lp(nz(.5),900)*np.exp(-t*26)
def ding(f=1318): t=T(1.1); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for a,r,q in((1,1,4),(.5,2.01,6),(.28,3.02,9)))*.6
def success(): 
    o=np.zeros(int(1.5*R)); 
    for i,f in enumerate((784,988,1318)): d=ding(f); j=int(i*.085*R); o[j:j+len(d)]+=d*.7
    return o
def scrib(d=.24): t=T(d); return hp(lp(nz(d),5200),1500)*(.4+.6*np.abs(np.sin(2*np.pi*13*t)))*np.minimum(1,t*60)*np.minimum(1,(d-t)*40)*.5
def poof(): t=T(.35); return lp(nz(.35),2200)*np.exp(-t*13)*.9
def buzz(d=.4): t=T(d); return np.tanh(np.sin(2*np.pi*155*t)*3)*(.6+.4*np.sin(2*np.pi*31*t))*np.minimum(1,t*80)*np.minimum(1,(d-t)*50)*.35
def riser(d=.8): t=T(d); return hp(nz(d),2500)*(t/d)**3*.5
def tickroll(d=.9): 
    o=np.zeros(int(d*R)+4000)
    for i in range(int(d*26)): c=click()*.6; j=int(i/26*R); o[j:j+len(c)]+=c
    return o
