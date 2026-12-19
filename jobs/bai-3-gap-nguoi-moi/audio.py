from pathlib import Path
import json, math, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from vieneu import Vieneu
from kokoro import KPipeline
p=Path('/workspace/lumreels/jobs/bai-3-gap-nguoi-moi'); items=json.loads((p/'items.json').read_text());sr=48000
v=Vieneu(backend='onnx'); k=KPipeline(lang_code='a');t=0;pieces=[]
for i,x in enumerate(items):
 print(i+1,'/',len(items),x['lang'],x['text'][:60],flush=True)
 if x['lang'] in ('vi','en'):
  f=p/f'{i:03}.wav'
  if not f.exists():
   if x['lang']=='vi': v.save(v.infer(x['text'],voice='Adam bựa'),str(f))
   else:
    parts=[a.audio.numpy() for a in k(x['text'],voice='am_michael' if x['speaker']=='ALEX' else 'am_adam') if a.audio is not None]
    if not parts: raise ValueError(f'Empty audio {i}')
    sf.write(f,np.concatenate(parts),24000)
  y,r=sf.read(f,dtype='float32'); y=resample_poly(y,sr//math.gcd(sr,r),r//math.gcd(sr,r)); pieces.append((t+.2,y)); duration=max(1.6,len(y)/sr+.45)
 else: duration=x['duration']
 x['a']=round(t,3);x['b']=round(t+duration,3);t+=duration
out=np.zeros(math.ceil(t*sr),dtype=np.float32)
for a,y in pieces:
 j=round(a*sr);out[j:j+len(y)]+=y
sf.write(p/'voice.wav',out,sr);(p/'timeline.json').write_text(json.dumps(items,ensure_ascii=False,indent=2));print('duration',t,flush=True)
