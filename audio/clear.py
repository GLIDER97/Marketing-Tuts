# Is every word clear? Voice against music and effects, line by line. Free, runs here. Use: .venv/bin/python audio/clear.py <reel>
# 'close' lists moments under 8 dB. Under about 3 dB a word is hard to hear: turn that effect or music down.
import sys,os,json; sys.path.insert(0,'audio'); import numpy as np
src=open('audio/mix.py').read().replace("os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))","")
src=src.replace("; fo=int(.35*R); mix[-fo:]","; np.savez('work/clear-parts.npz',vo=vo[:,0],fx=(fx*.42*(1-.3*du)[:,None])[:,0],mu=(mu*loud*3.0*(1-.58*du)[:,None])[:,0]); fo=int(.35*R); mix[-fo:]",1).replace("wave.open(f'work/{a}.wav'","wave.open(f'work/clear-mix.wav'").replace("f'work/{name}.mid'","f'work/clear-{name}.mid'").replace("work/{name}.music.wav","work/clear-{name}.music.wav")
src=src.split("if __name__=='__main__'")[0]; g={'__name__':'m','__file__':'audio/mix.py'}; exec(src,g); a=sys.argv[1]; g['build'](a)
d=np.load('work/clear-parts.npz'); R=48000; q=json.load(open(f'work/cues-{a}.json')); E=json.loads(open(f'work/timing-{a}.js').read()[11:-1]); db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-6)
for id,t,_ in q['cues']:
    i,j=int(t*R),int((t+E[id]['d'])*R); w=int(.25*R); low=[]
    for k in range(i,j-w,w//2):
        v=db(d['vo'][k:k+w]); o=db(d['fx'][k:k+w]+d['mu'][k:k+w])
        if v>-26 and v-o<8: low.append((round(k/R,2),float(round(v-o,1)),'fx' if db(d['fx'][k:k+w])>db(d['mu'][k:k+w]) else 'music'))
    print(id,'voice over the rest: %.0f dB'%(db(d['vo'][i:j])-db(d['fx'][i:j]+d['mu'][i:j])),'close:',low)
