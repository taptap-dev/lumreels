from pathlib import Path
import numpy as np
import soundfile as sf
p=Path('/workspace/lumreels/jobs/hoi-duong-165-v2/vieneu-quoc-tuan')
y,s=sf.read(p/'original-48k.wav',dtype='float32')
# Each interval ends before the existing English voice begins.
slots=[(.53,5.35),(7.48,11.40),(15.48,18.40),(23.48,25.43),(31.48,34.85),(39.48,41.60),(47.48,49.85),(55.48,57.75),(63.48,66.45),(71.48,73.40),(77.48,80.85)]
# Reuse one second of the quiet instrumental bed, preserving its 0.5s rhythm.
bed=y[int(6*s):int(7*s)].copy()
for i,(start,end) in enumerate(slots):
 a,b=round(start*s),round(end*s); n=b-a
 clip,sr=sf.read(p/f'{i:02}.wav',dtype='float32'); assert sr==s and len(clip)<n,(i,len(clip)/s,n/s)
 # Quiet bed replaces the old speech. A short crossfade preserves transitions.
 bg=bed[np.arange(a,b)%len(bed)].copy(); f=min(round(.04*s),n//2); ramp=np.ones(n,dtype=np.float32); ramp[:f]=np.linspace(0,1,f); ramp[-f:]=np.linspace(1,0,f)
 y[a:b]=y[a:b]*(1-ramp)+bg*ramp
 # Insert a little after the replacement boundary; gently fade clip edges.
 off=a+round(.06*s); length=len(clip); fade=min(round(.025*s),length//2)
 clip[:fade]*=np.linspace(0,1,fade);clip[-fade:]*=np.linspace(1,0,fade)
 y[off:off+length]+=clip
 print(i,round(start,2),round(end,2),'voice_end',round((off+length)/s,2))
assert max(abs(y))<1
sf.write(p/'audio-quoc-tuan.wav',y,s,subtype='PCM_16')
