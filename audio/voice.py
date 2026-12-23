# One AI voice request to OpenRouter. No key here on purpose: the session's environment adds it. Never put a key in this folder.
import json,urllib.request,subprocess,sys,os
def tts(model,voice,text,out,fmt='mp3',**kw):
    body={'model':model,'input':text,'voice':voice,'response_format':fmt,**kw}
    r=urllib.request.Request('https://openrouter.ai/api/v1/audio/speech',json.dumps(body).encode(),{'Content-Type':'application/json'})
    try: d=urllib.request.urlopen(r,timeout=90); b=d.read(); ct=d.headers.get('content-type')
    except urllib.error.HTTPError as e: print('ERR',model,voice,e.code,e.read()[:300]); return None
    raw=out+'.raw'; open(raw,'wb').write(b)
    if 'pcm' in (ct or '') or fmt=='pcm': cmd=['-f','s16le','-ar','24000','-ac','1','-i',raw]
    else: cmd=['-i',raw]
    subprocess.run(['ffmpeg','-y','-loglevel','error',*cmd,'-ar','48000','-ac','1',out],check=True); os.remove(raw)
    p=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip()
    print(out,ct,p); return float(p)
