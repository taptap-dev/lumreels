from pathlib import Path
import json, re, ast, soundfile as sf, numpy as np
base=Path('/workspace/lumreels/jobs/bai-3-gap-nguoi-moi'); p=base/'ban-166-day-du'; orig=json.loads((base/'timeline.json').read_text())
tree=ast.parse((base/'visual.py').read_text()); trans={}
for node in tree.body:
 if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='translations' for t in node.targets):trans=ast.literal_eval(node.value)
trans.update({'My name is…':'Tên mình là…','I’m from…':'Mình đến từ…','I live in…':'Mình sống ở…','Nice to meet you':'Rất vui được gặp bạn.'})
def summary(x):
 text=re.sub(r'\s+',' ',x).strip(' :;.,!')
 if len(text)>82:
  text=text[:82].rsplit(' ',1)[0]+'…'
 return text or 'Cùng luyện tập nhé!'
intro={0:'Gặp người mới',1:'Hello xong rồi nói gì?',2:'Chào • Tên • Đến từ đâu • Hỏi lại',3:'Gặp Alex ở khách sạn'}
items=[]
for i,x in enumerate(orig[:69]):
 group=f'c{i:02d}'; label=('ALEX' if x['speaker']=='ALEX' else 'CRIS') if x['lang']=='en' else ('BẠN THỬ NÓI' if x['lang']=='pause' else ('MỞ ĐẦU' if i<3 else 'TÌNH HUỐNG' if i==3 else 'CÙNG TÌM HIỂU'))
 if i in (60,63,66):label='CÂU TRẢ LỜI MẪU'
 icon='question' if x['lang']=='pause' or i in (1,57,61,64) else 'hand' if x['lang']=='en' else 'checkin' if i==3 else 'check' if i>=68 else 'question'
 kind='practice' if x['lang']=='pause' else 'lesson';meaning=x.get('meaning','') if x['lang']=='pause' else ((x.get('meaning') or trans.get(x['text'],'')) if x['lang']=='en' else intro.get(i,summary(x['text'])))
 items.append(dict(a=x['a'],b=x['b'],group=group,label=label,icon=icon,kind=kind,lang=x['lang'],text=x['text'],meaning=meaning))
# Final summary: keep rows on screen and reveal each in time with the English line.
for x in orig[69:76]:
 items.append(dict(a=x['a'],b=x['b'],group='on',label='BA CÂU CẦN NHỚ',icon='check',kind='recap',lang=x['lang'],text=x['text'],meaning=''))
end=orig[75]['b']; items.append(dict(a=end,b=end+6,group='on',label='BA CÂU CẦN NHỚ',icon='check',kind='recap',lang='pause',text='',meaning=''))
cta,sr=sf.read(p/'follow.wav',dtype='float32');assert sr==48000
start=end+6; finish=start+max(3,len(cta)/sr+.4)
items.append(dict(a=start,b=round(finish,3),group='follow',label='HẸN GẶP LẠI',icon='hand',kind='follow',heading='Cùng Cris học tiếp nhé!',lang='vi',text='Nhấn theo dõi để cùng Cris học thêm những tình huống tiếng Anh dùng được ngay nhé! Hẹn gặp lại các con vợ!',meaning=''))
a,s=sf.read(base/'voice.wav',dtype='float32'); assert s==sr
out=np.zeros(round(finish*sr),dtype=np.float32);cut=round(end*sr);out[:cut]=a[:cut];j=round((start+.2)*sr);out[j:j+len(cta)]+=cta
sf.write(p/'audio.wav',out,sr);(p/'timeline.json').write_text(json.dumps(items,ensure_ascii=False,indent=2));print('duration',finish,'segments',len(items),'pauses',[(x['a'],x['b']) for x in items if x['kind']=='practice'])
