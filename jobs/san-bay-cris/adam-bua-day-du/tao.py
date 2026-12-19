from pathlib import Path
import json, math
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from vieneu import Vieneu
p=Path('/workspace/lumreels/jobs/san-bay-cris'); d=p/'adam-bua-day-du'; meta=json.loads((p/'audio.json').read_text()); old=json.loads((p/'timeline.json').read_text())['scenes']; meta[-1][0]['text']='Nhấn theo dõi để cùng mình học thêm ở video tiếp theo nhé!'
v=Vieneu(backend='onnx'); all_scenes=[]; positions=[]; pos=0.; sr=48000
for i,scene in enumerate(meta):
 print('Cảnh',i+1,'/',len(meta),flush=True); cur=.65; entries=[]
 for j,x in enumerate(scene):
  if x['lang']=='vi':
   f=d/f'{i:02}-{j:02}.wav'; v.save(v.infer(x['text'],voice='Adam bựa'),str(f))
  else:f=Path(x['file'])
  a,rate=sf.read(f,dtype='float32'); a=resample_poly(a,sr//math.gcd(sr,rate),rate//math.gcd(sr,rate));entries.append((cur,a));cur+=len(a)/sr+.4
 duration=max(old[i][1]-old[i][0],cur+(5.1 if i==8 else .6)); positions.append({'start':round(pos,3),'duration':round(duration,3),'scene':i});all_scenes.extend([(pos+t,a) for t,a in entries]);pos+=duration
out=np.zeros(math.ceil(pos*sr),dtype='float32')
for t,a in all_scenes:
 start=round(t*sr);out[start:start+len(a)]+=a
if np.max(np.abs(out))>0.99:out*=0.99/np.max(np.abs(out))
sf.write(d/'long-tieng-adam-bua.wav',out,sr,subtype='PCM_16');(d/'moc-thoi-gian.json').write_text(json.dumps(positions,ensure_ascii=False,indent=2))
print('Hoàn tất:',round(pos,2),'giây',flush=True)
