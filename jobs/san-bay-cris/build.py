import json, math
from pathlib import Path
import soundfile as sf, numpy as np
from scipy.signal import resample_poly
p=Path('/workspace/lumreels/jobs/san-bay-cris')
meta=json.loads((p/'audio.json').read_text())
times=[]; starts=[]; position=0
for i,row in enumerate(meta):
 cur=.65
 for x in row:
  starts.append((position+cur,x));cur+=x['duration']+.4
 duration=max(5,cur+(.6 if i!=8 else 5.1)); duration=math.ceil(duration*30)/30
 times.append([position,position+duration]);position+=duration
out=np.zeros(math.ceil(position*48000),dtype=np.float32)
for t,x in starts:
 a,s=sf.read(x['file'],dtype='float32');a=resample_poly(a,48000//math.gcd(s,48000),s//math.gcd(s,48000));b=round(t*48000);out[b:b+len(a)]+=a
sf.write(p/'loi-doc.wav',out,48000)
html=Path('/workspace/attachments/bb9af537-62f8-4ef0-be83-22b239aa4e2f/thiet-ke.html').read_text()
html=html.replace("cover.style.display=t<2?'block':'none';if(t<2)return;", "cover.style.display='none';")
html=html.replace("(100*(t-2)/66)",f"(100*t/{position})")
html=html.replace("let current=-1;", "let current=-1;")
html=html.replace("const stage=document.getElementById('stage')", "scenes.forEach((s,i)=>{ [s.a,s.b]="+json.dumps(times)+"[i] });const stage=document.getElementById('stage')")
# The countdown starts after the exercise narration finishes.
wait=0.65+meta[8][0]['duration']+.4
html=html.replace("if(count)count.textContent=Math.max(1,5-Math.floor(Math.max(0,t-s.a-1.4)));",f"if(count){{count.style.opacity=(t-s.a>{wait:.3f})?1:0;count.textContent=Math.max(1,5-Math.floor(Math.max(0,t-s.a-{wait:.3f})));}}")
(p/'scene.html').write_text(html)
(p/'timeline.json').write_text(json.dumps({'duration':position,'scenes':times},indent=2))
print('duration',position)
