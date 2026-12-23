# Voice options for a character: the same line in several voices -> brand/voices/<name>-<voice>.flac
#   python audio/audition.py vipul adam,callum "[dry, amused] ..."
import sys,os
from voice import tts
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); os.makedirs('brand/voices',exist_ok=True)
who,voices,text=sys.argv[1:4]
print(f'cost about ${len(text)*len(voices.split(","))*.00008:.3f}')
for v in voices.split(','): tts('elevenlabs/eleven-v4',v,text,f'brand/voices/{who}-{v}.flac')
