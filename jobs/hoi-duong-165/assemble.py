import json,pathlib,subprocess,array,wave
p=pathlib.Path(__file__).parent
scenes=json.loads((p/'lesson.json').read_text()); sr=48000
pcm=array.array('f',[0.0])*(90*sr)
for i,s in enumerate(scenes):
 parts=[]
 for lang in ('vi','english'):
  if not s.get(lang):continue
  f=p/f'{i:02d}-{lang}.mp3'
  raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-f','f32le','-ar',str(sr),'-ac','1','-'])
  a=array.array('f');a.frombytes(raw);parts.append((lang,f,a))
 available=s['end']-s['start']-.8-.25*max(0,len(parts)-1)
 speed=max(1,sum(len(a)/sr for _,_,a in parts)/available)
 if speed>1.25:raise ValueError(f'scene {i}: excessive speed {speed}')
 t=s['start']+.35
 for lang,f,a in parts:
  if speed>1.001:
   raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-af',f'atempo={speed+0.01:.3f}','-f','f32le','-ar',str(sr),'-ac','1','-']);a=array.array('f');a.frombytes(raw)
  print(i,lang,round(t,2),round(len(a)/sr,2),'speed',round(speed,2),flush=True)
  if t+len(a)/sr>s['end']-.12:raise ValueError(f'voice does not fit scene {i}')
  offset=round(t*sr)
  for j,v in enumerate(a):pcm[offset+j]+=v*.85
  t+=len(a)/sr+.25
with wave.open(str(p/'narration.wav'),'wb') as out:
 out.setparams((1,2,sr,0,'NONE','not compressed'));out.writeframes(array.array('h',(int(max(-1,min(1,x))*32767) for x in pcm)).tobytes())
