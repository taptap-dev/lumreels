import wave,random,math,array,pathlib,subprocess
p=pathlib.Path(__file__).parent
sr=48000
samples=array.array('f',[0])*(sr*30)
r=random.Random(11011)
for t in [0,3,7,13,17,22,26]:
 start=int((t+.02)*sr)
 prev=0
 for j in range(int(.22*sr)):
  u=j/sr
  noise=r.uniform(-1,1)
  high=noise-prev;prev=noise
  env=math.sin(math.pi*u/.22)**2
  samples[start+j]+=.006*high*env*(.65+.35*math.sin(u*83))
for j in range(int(.25*sr)):
 u=j/sr
 samples[int(22.02*sr)+j]+=.045*math.sin(2*math.pi*(95*u-65*u*u))*math.exp(-u*22)
for j in range(int(.12*sr)):
 u=j/sr
 samples[int(26.3*sr)+j]+=.009*math.sin(2*math.pi*1300*u)*math.exp(-u*55)
with wave.open(str(p/'paper-effects.wav'),'wb') as f:
 f.setparams((1,2,sr,0,'NONE','not compressed'))
 f.writeframes(array.array('h',(int(max(-1,min(1,v))*32767) for v in samples)).tobytes())
subprocess.run(['ffmpeg','-y','-v','error','-i',str(p.parent/'english-restaurant-30s/narration.wav'),'-i',str(p/'paper-effects.wav'),'-filter_complex','[0:a][1:a]amix=inputs=2:normalize=0,alimiter=limit=0.95:level=false,apad,atrim=duration=30','-ar',str(sr),str(p/'audio.wav')],check=True)
