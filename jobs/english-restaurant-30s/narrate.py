import asyncio,json,os,pathlib,subprocess
import edge_tts
from edge_tts.communicate import SSL_CTX
SSL_CTX.load_verify_locations(cafile=os.environ['CODEX_PROXY_CERT'])
p=pathlib.Path(__file__).parent
async def main():
 for i,s in enumerate(json.loads((p/'lesson.json').read_text())):
  out=p/f'voice-{i}.mp3'
  if out.exists() and out.stat().st_size>100:continue
  await asyncio.wait_for(edge_tts.Communicate(s['say'],s['voice'],rate='-5%',proxy=os.environ.get('HTTPS_PROXY')).save(str(out)),40)
  print('created',out.name,flush=True)
asyncio.run(main())
