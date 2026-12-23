# AI listening check: writes out what it hears and flags unclear words or loud effects. Costs a little on the OpenRouter key.
#   python audio/listen.py 01-name
import sys,json,base64,urllib.request,urllib.error,subprocess,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
Q="This is the full soundtrack (voices + music + sound effects) of a 40 to 60-second Hindi comedy reel about small business. Listen like a strict sound engineer. Reply in under 130 words: 1) transcribe all the speech in Devanagari, 2) list any word that is hard to hear or masked by music/effects, with time, 3) any effect or music that is too loud, harsh, ugly or badly timed, with time, 4) does the music fit the story and change mood, 5) last line: CLARITY x/10 MUSIC x/10 REEL x/10."
def ask(f,q,model='google/gemini-3.8-flash'):
    os.makedirs('work',exist_ok=True); m='work/listen-'+os.path.basename(f).rsplit('.',1)[0]+'.mp3'; subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-b:a','64k',m],check=True); b=base64.b64encode(open(m,'rb').read()).decode()
    r=urllib.request.Request('https://openrouter.ai/api/v1/chat/completions',json.dumps({'model':model,'max_tokens':900,'reasoning':{'effort':'low'},'messages':[{'role':'user','content':[{'type':'text','text':q},{'type':'input_audio','input_audio':{'data':b,'format':'mp3'}}]}]}).encode(),{'Content-Type':'application/json'})
    try: return json.load(urllib.request.urlopen(r,timeout=60))['choices'][0]['message']['content']
    except urllib.error.HTTPError as e: return f'ERROR {e.code} {e.read()[:200]}'
if __name__=='__main__':
    for a in sys.argv[1:]: print('##',a,'\n',ask(f'work/{a}.wav',Q),flush=True)
