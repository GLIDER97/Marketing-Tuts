# Trims and levels a reel's recorded lines -> work/voices/<reel>/, and writes mouth and caption timing -> work/timing-<reel>.js
import numpy as np,subprocess,json,wave,os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
reel=sys.argv[1]; L=json.load(open(f'reels/{reel}/lines.json')); IN=f'reels/{reel}/voices'; OUT=f'work/voices/{reel}'; os.makedirs(OUT,exist_ok=True)
R=48000; MAXPAUSE=.35  # longest pause kept inside a line, unless the line says otherwise
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout,np.float32).astype(float)
def save(f,x):
    w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
def squeeze(x,g):
    e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same')); q=np.flatnonzero(np.diff(np.r_[0,(e<np.percentile(e,97)*.06).astype(int),0])).reshape(-1,2); out=[]; p=0; f=int(.01*R)
    for a,b in q:
        n=int(b-a-g*R)
        if n<f*2 or a<f or b>len(x)-f: continue
        m=(a+b-n)//2; l,r=x[p:m].copy(),x[m+n:]; l[-f:]=l[-f:]*np.linspace(1,0,f)+x[m+n-f:m+n]*np.linspace(0,1,f); out.append(l); p=m+n
    return np.concatenate(out+[x[p:]])
E={}
for k,o in L.items():
    f=f'{IN}/{k}.flac'; af=[]
    if 'pitch' in o: af.append(f'rubberband=pitch={o["pitch"]}:formant=shifted')
    if 'speed' in o: af.append(f'atempo={o["speed"]}')
    if af: subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',f,'-af',','.join(af),f'{OUT}/{k}.fx.wav'],check=True); f=f'{OUT}/{k}.fx.wav'
    x=load(f); h=480; e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))[::h]; pk=np.percentile(e,97); on=np.where(e>pk*.045)[0]
    a=max(0,on[0]*h-int(.03*R)); b=min(len(x),on[-1]*h+int(.1*R)); x=x[a:b].copy(); n=int(.008*R); x[:n]*=np.linspace(0,1,n); m=int(.05*R); x[-m:]*=np.linspace(1,0,m)
    x=squeeze(x,o.get('pause',MAXPAUSE))
    if 'cut' in o: x=x[int(o['cut']*R):].copy(); x[:n]*=np.linspace(0,1,n)
    v=np.sqrt(np.mean(x[np.abs(x)>.03*np.abs(x).max()]**2)); x*=.17/v; save(f'{OUT}/{k}.wav',x)
    fr=int(R/30); N=len(x)//fr+1; en=[float(np.sqrt(np.mean(x[i*fr:(i+1)*fr]**2))) if len(x[i*fr:(i+1)*fr]) else 0 for i in range(N)]; mx=np.percentile(en,95)
    E[k]={'d':round(len(x)/R,3),'e':[round(min(1,q/mx),2) for q in en],**({'skip':o['skip']} if 'skip' in o else {})}
open(f'work/timing-{reel}.js','w').write('window.ENV='+json.dumps(E)+';'); print({k:v['d'] for k,v in E.items()})
