from pathlib import Path
import numpy as np
import soundfile as sf
import json
p=Path(__file__).parent
voice,sr=sf.read(p.parent/'audio.wav',dtype='float32',always_2d=True)
mono=voice.mean(axis=1)
y=np.repeat(voice,2,axis=1) if voice.shape[1]==1 else voice.copy()
rng=np.random.default_rng(13)
def tone(freq,dur):
 t=np.arange(round(sr*dur))/sr
 env=(1-np.exp(-t/.002))*np.exp(-t/(dur/3))
 env[-round(.015*sr):]*=np.linspace(1,0,round(.015*sr))
 return np.sin(2*np.pi*freq*t)*env

def make(kind):
 if kind=='chuyen-phan':
  x,s=sf.read(p/'button-3.wav',dtype='float32'); assert s==sr
  active=np.flatnonzero(abs(x)>.01*max(abs(x)))
  x=x[max(0,active[0]-round(.003*sr)):min(len(x),active[-1]+round(.025*sr))].copy()
  fade=round(.004*sr);x[:fade]*=np.linspace(0,1,fade);x[-fade:]*=np.linspace(1,0,fade)
  return x
 if kind=='cau-hoi':
  d=.16;t=np.arange(round(sr*d))/sr
  return np.sin(2*np.pi*(520*t+900*t*t))*np.sin(np.pi*t/d)**2*np.exp(-t/.09)
 if kind=='dap-an':return tone(1046.5,.22)+.24*tone(1568,.22)
 if kind=='theo-doi':
  a=tone(1174.7,.24);b=tone(1568,.15);o=round(.075*sr);a[o:o+len(b)]+=b*.75;return a
 return tone(740,.075)
events=[(0,'chuyen-phan'),(6.45,'chuyen-phan'),(23.3,'chuyen-phan'),(44.365,'chuyen-phan'),(74.355,'chuyen-phan'),(96.565,'chuyen-phan'),(99.415,'the-on-tap'),(102.09,'the-on-tap'),(104.69,'the-on-tap'),(107.79,'cau-hoi'),(111.36,'cau-hoi'),(115.36,'dap-an'),(119.085,'theo-doi')]
records=[]
for t,kind in events:
 x=make(kind); a=round(t*sr)
 region=mono[max(0,a-sr):min(len(mono),a+3*sr)]
 frames=region[:len(region)//960*960].reshape(-1,960)
 rms=np.sqrt(np.mean(frames**2,axis=1));active=rms[rms>.025]
 ref=float(np.median(active)) if len(active) else .1
 target=min(.085,ref*.63)
 x*=target/max(np.sqrt(np.mean(x*x)),1e-9)
 if max(abs(x))>.25:x*=.25/max(abs(x))
 y[a:a+len(x)]+=x[:,None]
 records.append(dict(time=t,type=kind,duration=round(len(x)/sr,3),effect_rms=float(np.sqrt(np.mean(x*x))),nearby_voice_rms=ref))
assert y.shape[0]==len(voice) and np.max(abs(y))<1
sf.write(p/'bai-13-button-3.wav',y,sr,subtype='PCM_16')
(p/'vi-tri-hieu-ung.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
print('Duration:',len(y)/sr,'Peak:',float(np.max(abs(y))),'Effects:',len(events))
