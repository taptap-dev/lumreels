import asyncio,json,os,pathlib,subprocess
import edge_tts
from edge_tts.communicate import SSL_CTX
SSL_CTX.load_verify_locations(cafile=os.environ['CODEX_PROXY_CERT'])
p=pathlib.Path(__file__).parent
async def main():
 cues=json.loads((p/'cues.json').read_text())
 for i,s in enumerate(cues):
  f=p/f'voice-{i:02d}.mp3'
  if f.exists() and f.stat().st_size>100:continue
  await asyncio.wait_for(edge_tts.Communicate(s['text'],s['voice'],rate='-2%',proxy=os.environ.get('HTTPS_PROXY')).save(str(f)),40)
  print(f.name,flush=True)
 import array,wave,math
 sr=48000
 mixed=array.array('f',[0])*(sr*60)
 for i,s in enumerate(cues):
  if not s.get('enabled',True):continue
  raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(p/f'voice-{i:02d}.mp3'),'-f','s16le','-ac','1','-ar',str(sr),'-'])
  pcm=array.array('h');pcm.frombytes(raw)
  available=int(((cues[i+1]['t'] if i+1<len(cues) else 60)-s['t']-.06)*sr)
  n=min(len(pcm),available)
  ratio=len(pcm)/n
  assert ratio<1.3,(i,ratio)
  offset=round(s['t']*sr)
  for k in range(n):
   pos=k*ratio;j=int(pos);a=pos-j
   value=pcm[j]*(1-a)+pcm[min(j+1,len(pcm)-1)]*a
   mixed[offset+k]+=value
  s['duration']=n/sr
 (p/'cues.json').write_text(json.dumps(cues,ensure_ascii=False,indent=2))
 with wave.open(str(p/'narration.wav'),'wb') as f:
  f.setparams((1,2,sr,0,'NONE','not compressed'))
  f.writeframes(array.array('h',(int(max(-32767,min(32767,v))) for v in mixed)).tobytes())
 print('Narration assembled, 60 seconds.',flush=True)
asyncio.run(main())
