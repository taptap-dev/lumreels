from pathlib import Path
import re,json,math,os,sys,subprocess,shutil,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from vieneu import Vieneu
from kokoro import KPipeline
base=Path('/workspace/lumreels');sr=48000
v=Vieneu(backend='onnx'); k=KPipeline(lang_code='a'); renderer=None
roles={'Bạn','Thu ngân','Nhân viên','Người chỉ đường','Tài xế','Hành khách','Lễ tân','Người qua đường'}
cache={}
for lesson in range(26,27):
 p=base/'jobs'/f'bai-{lesson}-mau-166'
 if (p/'scene/index.html').exists() or (p/f'bai-{lesson}-mau-166.mp4').exists(): raise RuntimeError(f'Đã có tệp trong {p}, dừng để tránh ghi đè')
 p.mkdir(exist_ok=True); src=next((base/'kich-ban').glob(f'bai-{lesson}-*.md'))
 lines=src.read_text().splitlines(); seq=[]; section='';first=False; intro=''
 for ix,line in enumerate(lines):
  if line.startswith('## Chào và mở tình huống'):
   intro=next((z.split('**Hình:**',1)[1].strip().rstrip('.') for z in lines[ix+1:] if z.startswith('**Hình:**')),f'BÀI {lesson}')
   break
 def add(lang,text,label,kind='lesson',meaning='',group=None,cue=None):
  global first
  x=dict(lang=lang,text=text,label=label,kind=kind,meaning=meaning,group=group)
  if first and section not in ('Chào và mở tình huống','Luyện tập','Ôn tập','Kết'):x['cue']='section'
  first=False
  if cue:x['cue']=cue
  seq.append(x)
 for line in lines:
  if line.startswith('## '):section=line[3:];first=True;continue
  m=re.match(r'^\*\*([^*]+):\*\*\s*(.*)',line)
  if not m:continue
  role,text=m.groups()
  if role=='Việt':
   if section=='Luyện tập':
    prompt=text if len(text)<120 else text[:117].rsplit(' ',1)[0]+'…'
    add('vi',text,'LUYỆN TẬP','practice',prompt,group='practice')
    add('pause','','LUYỆN TẬP','practice',prompt,group='practice')
   elif section=='Kết':add('vi',text,'HỌC TIẾP','follow',group='follow')
   else:
    for c in re.split(r'(“[^”]+”)',text):
     c=c.strip()
     if not c:continue
     is_en=c.startswith('“') and not re.search(r'[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]',c,re.I)
     c=c.strip('“” ,;:')
     if not c or not any(ch.isalnum() for ch in c):continue
     if is_en:add('en',c,section.upper())
     else:
      display=re.split(r'(?<=[.!?])\s+',c)[0]
      if len(display)>95:display=display[:92].rsplit(' ',1)[0]+'…'
      if section=='Chào và mở tình huống':display=intro
      add('vi',c,f'BÀI {lesson}' if section=='Chào và mở tình huống' else section.upper(),meaning=display)
  elif role=='Anh':
   for phrase in text.split(' / '):add('en',phrase,'ÔN TẬP','recap',group='recap')
  elif role=='Đáp án':add('en',text,'ĐÁP ÁN',cue='answer')
  elif role in roles:add('en',text,role.upper())
  elif role!='Hình':raise RuntimeError(f'{src}: vai chưa được hỗ trợ: {role}')
 print('LESSON',lesson,'segments',len(seq),flush=True)
 t=0;timeline=[];pieces=[]
 for i,x in enumerate(seq):
  print(lesson,i+1,'/',len(seq),x['lang'],x['text'][:55],flush=True)
  if x['lang']=='pause':duration=4
  else:
   f=p/f'{i:03}.wav'; voice='Adam bựa' if x['lang']=='vi' else 'am_adam' if x['label'] in ('BẠN','ĐÁP ÁN','ÔN TẬP') else 'am_michael'
   key=(x['lang'],voice,x['text'])
   if key in cache:shutil.copyfile(cache[key],f)
   elif x['lang']=='vi':v.save(v.infer(x['text'],voice=voice),str(f));cache[key]=f
   else:
    parts=[z.audio.numpy() for z in k(x['text'],voice=voice) if z.audio is not None]
    if not parts:raise RuntimeError('No audio '+x['text'])
    sf.write(f,np.concatenate(parts),24000);cache[key]=f
   y,r=sf.read(f,dtype='float32');y=resample_poly(y,sr//math.gcd(sr,r),r//math.gcd(sr,r));duration=max(1.6,len(y)/sr+.6);pieces.append((t+.28,y))
  item=dict(a=round(t,3),b=round(t+duration,3),group=x.get('group') or f's{i:03}',label=x['label'],icon='question' if x['kind']=='practice' else 'check' if x['kind']=='recap' else 'hand',kind=x['kind'],lang=x['lang'],text=x['text'],meaning=x['meaning'])
  if 'cue' in x:item['cue']=x['cue']
  timeline.append(item);t+=duration
 if t>=180:print('WARNING duration exceeds 3 minutes',lesson,t,flush=True)
 out=np.zeros(math.ceil(t*sr),dtype='float32')
 for a,y in pieces:
  j=round(a*sr);out[j:j+len(y)]+=y
 sf.write(p/'clean-voice.wav',out,sr);(p/'timeline.json').write_text(json.dumps(timeline,ensure_ascii=False,indent=2))
 subprocess.run(['node','templates/scenes/166/build.mjs',str(p/'timeline.json'),str(p/'scene/index.html'),'--audio',str(p/'clean-voice.wav')],cwd=base,check=True)
 if renderer:
  n,proc,log=renderer;rc=proc.wait();log.close();print('RENDER FINISHED',n,'code',rc,flush=True)
  if rc:raise RuntimeError(f'render {n} failed')
 env=os.environ.copy();env.update(VIDEOAI_FONTCHECK='0',HYPERFRAMES_BROWSER_PATH='/usr/bin/chromium',XDG_CONFIG_HOME=str(p/'config'),XDG_CACHE_HOME=str(p/'cache'))
 log=(p/'render.log').open('w');proc=subprocess.Popen(['node','engine/render.mjs',str(p/'scene'),'-o',str(p/f'bai-{lesson}-mau-166.mp4'),'--audio',str(p/'scene/audio-166.wav')],cwd=base,env=env,stdout=log,stderr=subprocess.STDOUT)
 renderer=(lesson,proc,log);print('RENDER START',lesson,'DURATION',round(t,2),flush=True)
if renderer:
 n,proc,log=renderer;rc=proc.wait();log.close();print('RENDER FINISHED',n,'code',rc,flush=True)
 if rc:raise RuntimeError(f'render {n} failed')
