import asyncio,json,pathlib,os
import edge_tts
from edge_tts.communicate import SSL_CTX
p=pathlib.Path(__file__).parent
if os.environ.get('CODEX_PROXY_CERT'): SSL_CTX.load_verify_locations(cafile=os.environ['CODEX_PROXY_CERT'])
scenes=json.loads((p/'lesson.json').read_text())
async def one(i,lang,text):
 out=p/f'{i:02d}-{lang}.mp3'
 if out.exists() and out.stat().st_size>100:return
 voice='vi-VN-HoaiMyNeural' if lang=='vi' else 'en-US-AriaNeural'
 async with sem:
  for attempt in range(3):
   try:
    await asyncio.wait_for(edge_tts.Communicate(text,voice,rate='-5%',proxy=os.environ.get('HTTPS_PROXY')).save(str(out)),45)
    print(out.name,flush=True); return
   except Exception:
    if attempt==2:raise
    await asyncio.sleep(1)
async def main():
 global sem
 sem=asyncio.Semaphore(4)
 await asyncio.gather(*(one(i,lang,s[lang]) for i,s in enumerate(scenes) for lang in ('vi','english') if s.get(lang)))
asyncio.run(main())
