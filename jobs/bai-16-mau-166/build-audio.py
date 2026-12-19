from pathlib import Path
import re,json,math,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from vieneu import Vieneu
from kokoro import KPipeline
base=Path('/workspace/lumreels');p=base/'jobs/bai-16-mau-166'
lines=(base/'kich-ban/bai-16-kiem-tra-gia-khuyen-mai.md').read_text().splitlines()
seq=[]; section=''; first=False

def add(lang,text,label,kind='lesson',meaning='',group=None,cue=None):
 global first
 x=dict(lang=lang,text=text,label=label,kind=kind,meaning=meaning,group=group)
 if first and section not in ('Mở tình huống','Luyện tập','Ôn tập','Kết'): x['cue']='section'
 first=False
 if cue:x['cue']=cue
 seq.append(x)
for line in lines:
 if line.startswith('## '):section=line[3:];first=True;continue
 m=re.match(r'^\*\*(Việt|Bạn|Thu ngân|Anh|Đáp án):\*\*\s*(.*)',line)
 if not m:continue
 role,text=m.groups()
 if role=='Việt':
  if section=='Luyện tập':
   add('vi',text,'LUYỆN TẬP','practice','Giá trên kệ thấp hơn tại quầy. Bạn hỏi thế nào?',group='practice')
   add('pause','','LUYỆN TẬP','practice','Giá trên kệ thấp hơn tại quầy. Bạn hỏi thế nào?',group='practice')
  elif section=='Kết':add('vi',text,'HỌC TIẾP','follow',group='follow')
  else:
   chunks=re.split(r'(“[^”]+”)',text)
   for c in chunks:
    c=c.strip()
    if not c:continue
    is_en=c.startswith('“') and not re.search(r'[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]',c,re.I)
    c=c.strip('“” ,;:')
    if not c:continue
    if is_en:add('en',c,section.upper())
    else:
     display=re.split(r'(?<=[.!?])\s+',c)[0]
     if len(display)>95:display=display[:92].rsplit(' ',1)[0]+'…'
     if section=='Mở tình huống':display='GIÁ TRÊN KỆ VÀ HÓA ĐƠN KHÁC NHAU?'
     add('vi',c,'BÀI 16' if section=='Mở tình huống' else section.upper(),meaning=display)
 elif role=='Anh':
  for phrase in text.split(' / '):add('en',phrase,'ÔN TẬP','recap',group='recap')
 elif role=='Đáp án':add('en',text,'ĐÁP ÁN',cue='answer')
 else:add('en',text,'BẠN' if role=='Bạn' else 'THU NGÂN')
print('segments',len(seq),flush=True)
v=Vieneu(backend='onnx');k=KPipeline(lang_code='a');sr=48000;t=0;timeline=[];pieces=[]
for i,x in enumerate(seq):
 print(i,x['lang'],x['text'],flush=True)
 if x['lang']=='pause':duration=4
 else:
  f=p/f'{i:03}.wav'
  if x['lang']=='vi':v.save(v.infer(x['text'],voice='Adam bựa'),str(f))
  else:
   parts=[z.audio.numpy() for z in k(x['text'],voice='am_michael' if x['label']=='THU NGÂN' else 'am_adam') if z.audio is not None]
   if not parts:raise RuntimeError('No audio '+x['text'])
   sf.write(f,np.concatenate(parts),24000)
  y,r=sf.read(f,dtype='float32');y=resample_poly(y,sr//math.gcd(sr,r),r//math.gcd(sr,r));duration=max(1.6,len(y)/sr+.6);pieces.append((t+.28,y))
 group=x.get('group') or f's{i:03}'
 item=dict(a=round(t,3),b=round(t+duration,3),group=group,label=x['label'],icon='question' if x['kind']=='practice' else 'check' if x['kind']=='recap' else 'hand',kind=x['kind'],lang=x['lang'],text=x['text'],meaning=x['meaning'])
 if 'cue' in x:item['cue']=x['cue']
 timeline.append(item);t+=duration
out=np.zeros(math.ceil(t*sr),dtype='float32')
for a,y in pieces:
 j=round(a*sr);out[j:j+len(y)]+=y
sf.write(p/'clean-voice.wav',out,sr);(p/'timeline.json').write_text(json.dumps(timeline,ensure_ascii=False,indent=2));print('DURATION',round(t,2),flush=True)
