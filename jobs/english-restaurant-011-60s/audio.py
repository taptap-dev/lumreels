import wave,array,math,random,json
from pathlib import Path
p=Path(__file__).parent
with wave.open(str(p/'narration.wav'),'rb') as f:
 assert f.getnchannels()==1 and f.getframerate()==48000
 pcm=array.array('h');pcm.frombytes(f.readframes(f.getnframes()))
sr=48000
assert len(pcm)==60*sr,len(pcm)
mix=array.array('f',pcm)
# Original soft plucked accompaniment, reduced during the final speaking exercise.
chords=[[261.626,329.628,391.995,493.883],[220,261.626,329.628,440],[174.614,220,261.626,349.228],[195.998,246.942,293.665,391.995]]
for beat in range(76):
 t=.3+beat*.667
 if t>50:break
 freq=chords[(beat//8)%4][beat%4]
 offset=int(t*sr)
 for j in range(int(.65*sr)):
  u=j/sr
  envelope=(1-math.exp(-u*70))*math.exp(-u*8)
  sound=(math.sin(2*math.pi*freq*u)+.23*math.sin(2*math.pi*freq*2*u)+.1*math.sin(2*math.pi*freq*3*u))
  mix[offset+j]+=85*envelope*sound
rng=random.Random(1160)
for start in [0,4,9,14,18,25,30,35,40,45,51]:
 offset=int((start+.015)*sr);prev=0
 for j in range(int(.18*sr)):
  u=j/sr;n=rng.uniform(-1,1);high=n-prev;prev=n
  mix[offset+j]+=150*high*math.sin(math.pi*u/.18)**2
for start,freq,amp in [(2.5,1300,220),(35.9,1450,190),(54,880,110),(55,880,110),(56,880,110),(57,1320,180)]:
 offset=int(start*sr)
 for j in range(int(.4*sr)):
  u=j/sr;mix[offset+j]+=amp*math.sin(2*math.pi*freq*u)*math.exp(-u*14)
# A faint stream sound accompanies the water entering the glass.
for j in range(int(2.2*sr)):
 u=j/sr;mix[int(30.7*sr)+j]+=65*rng.uniform(-1,1)*math.sin(math.pi*u/2.2)
with wave.open(str(p/'audio.wav'),'wb') as f:
 f.setparams((1,2,sr,0,'NONE','not compressed'))
 f.writeframes(array.array('h',(int(max(-32767,min(32767,x))) for x in mix)).tobytes())
# Check each scheduled voice is represented by audible PCM samples.
for cue in json.loads((p/'cues.json').read_text()):
 if not cue.get('enabled',True):continue
 a=int(cue['t']*sr);b=min(len(pcm),int((cue['t']+cue['duration'])*sr))
 peak=max(abs(x) for x in pcm[a:b])
 assert peak>100, (cue['text'],peak)
print('60 seconds of audio verified. All enabled voice cues contain sound.')
