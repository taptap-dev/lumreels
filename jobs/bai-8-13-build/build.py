from pathlib import Path
import re,json,math,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from vieneu import Vieneu
from kokoro import KPipeline
base=Path('/workspace/lumreels'); v=Vieneu(backend='onnx');k=KPipeline(lang_code='a');sr=48000
for lesson in (8,9,10,11,12,13):
 src=next((base/'kich-ban').glob(f'bai-{lesson}-*.md')); p=base/'jobs'/f'bai-{lesson}-mau-166';p.mkdir(exist_ok=True)
 lines=src.read_text().splitlines();section='MỞ TÌNH HUỐNG';seq=[]; title=next(re.sub(r'^\*\*Hình:\*\*\s*', '', line).strip().rstrip('.') for line in lines if line.startswith('**Hình:**'))
 def add(lang,text,label,kind='lesson',meaning=''):
  if text.strip() or lang=='pause':seq.append(dict(lang=lang,text=text.strip(),label=label,kind=kind,meaning=meaning))
 for idx,line in enumerate(lines):
  if line.startswith('## '):section=line[3:].upper();continue
  m=re.match(r'^\*\*(Việt|Bạn|Bạn đi cùng|Bạn bè|Đồng nghiệp|Nhân viên|Anh|Đáp án):\*\*\s*(.*)',line)
  if not m:continue
  role,text=m.groups()
  if role=='Việt':
   chunks=re.split(r'(“[^”]+”)',text)
   for c in chunks:
    if not c.strip():continue
    if c.startswith('“') and re.search('[a-zA-Z]',c) and not re.search('[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]',c,re.I):
     add('en',c[1:-1],section)
    else:
     c=c.strip(' ,;:.!?—');
     if c:add('vi',c,section,kind='follow' if section=='KẾT' else 'lesson',meaning=c if len(c)<95 else '')
  elif role=='Anh':
   for phrase in text.split(' / '):add('en',phrase,'BA CÂU CẦN NHỚ',kind='recap')
  else:
   if role=='Đáp án':add('pause','', 'BẠN THỬ NÓI','practice','Hãy thử trả lời');label='ĐÁP ÁN'
   else:label=role.upper()
   nxt=lines[idx+1] if idx+1<len(lines) else ''
   tr=re.match(r'^\*\*Việt:\*\*\s*([^.!?]+[.!?])',nxt)
   add('en',text,label,meaning=tr.group(1) if tr and len(tr.group(1))<115 else '')
 seq[0]['meaning']=title;seq[0]['label']=f'BÀI {lesson}'
 for x in seq[1:]:
  if x['kind']=='lesson' and x['lang']=='vi' and not x['meaning']:
   caption=re.split(r'(?<=[.!?])\s+',x['text'])[0]
   x['meaning']=caption if len(caption)<=100 else caption[:97].rsplit(' ',1)[0]+'…'
 t=0; timeline=[]; pieces=[]
 for i,x in enumerate(seq):
  print(lesson,i+1,'/',len(seq),x['lang'],x['text'][:40],flush=True)
  if x['lang']=='pause':duration=4
  else:
   f=p/f'{i:03}.wav'
   if not f.exists():
    if x['lang']=='vi':v.save(v.infer(x['text'],voice='Adam bựa'),str(f))
    else:
     parts=[z.audio.numpy() for z in k(x['text'],voice='am_michael' if x['label'] in ('BẠN BÈ','ĐỒNG NGHIỆP','NHÂN VIÊN') else 'am_adam') if z.audio is not None]
     if not parts:raise RuntimeError('No audio '+x['text'])
     sf.write(f,np.concatenate(parts),24000)
   y,r=sf.read(f,dtype='float32');y=resample_poly(y,sr//math.gcd(sr,r),r//math.gcd(sr,r));duration=max(1.6,len(y)/sr+.45);pieces.append((t+.2,y))
  group='recap' if x['kind']=='recap' else f's{i:03}'
  timeline.append(dict(a=round(t,3),b=round(t+duration,3),group=group,label=x['label'],icon='question' if x['kind']=='practice' else 'check' if x['kind']=='recap' else 'hand',kind=x['kind'],lang=x['lang'],text=x['text'],meaning=x['meaning']))
  t+=duration
 out=np.zeros(math.ceil(t*sr),dtype='float32')
 for a,y in pieces:
  j=round(a*sr);out[j:j+len(y)]+=y
 sf.write(p/'audio.wav',out,sr);(p/'timeline.json').write_text(json.dumps(timeline,ensure_ascii=False,indent=2));print('DONE',lesson,round(t,2),flush=True)
