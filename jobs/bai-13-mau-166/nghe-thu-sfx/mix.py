from pathlib import Path
import json
import numpy as np
import soundfile as sf
p=Path(__file__).parent
src,sr=sf.read(p.parent/'audio.wav',dtype='float32')
y=np.column_stack([src,src]) if src.ndim==1 else src.copy()
events=[(0.03,'pop',-23,.14),(6.13,'paper',-26,.30),(23.10,'paper',-28,.20),(58.40,'click',-26,.06),(96.20,'page-flip',-24,.32),(99.25,'tick',-24,.06),(101.93,'tick',-24,.06),(104.53,'tick',-24,.06),(111.36,'tick',-26,.06),(112.36,'tick',-26,.06),(113.36,'tick',-26,.06),(114.36,'tick',-26,.06),(115.20,'ding',-25,.30),(119.085,'pop',-27,.14)]
for t,name,db,dur in events:
 x,s=sf.read(p/(name+'.wav'),dtype='float32',always_2d=True); assert s==sr
 x=x[:round(dur*sr)].copy(); x*=10**(db/20)/max(np.max(np.abs(x)),1e-8)
 fade=min(round(.015*sr),len(x)//3); x[-fade:]*=np.linspace(1,0,fade)[:,None]
 start=round(t*sr); y[start:start+len(x)]+=x
assert len(y)==len(src)
peak=float(abs(y).max())
if peak>.98:y*=.98/peak
sf.write(p/'bai-13-long-tieng-them-sfx.wav',y,sr,subtype='PCM_16')
(p/'vi-tri-sfx.json').write_text(json.dumps([dict(time=t,effect=n,peak_dbfs=db,duration=d) for t,n,db,d in events],ensure_ascii=False,indent=2))
print('Duration',len(y)/sr,'peak',float(abs(y).max()),'effects',len(events))
