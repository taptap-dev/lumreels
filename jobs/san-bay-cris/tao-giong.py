import os, json
from pathlib import Path
import numpy as np, soundfile as sf
from vieneu import Vieneu
from kokoro import KPipeline
p=Path('/workspace/lumreels/jobs/san-bay-cris'); os.chdir(p)
scenes=[ [('vi','Hello các con vợ! Tới sân bay rồi mà tìm hoài không thấy quầy check-in. Giờ hỏi sao đây?')], [('en','Where is the check-in counter?'),('vi','Quầy làm thủ tục ở đâu? Check-in counter là quầy làm thủ tục nha.')], [('vi','Nhân viên hỏi:'),('en','Can I see your passport?'),('vi','Tức là cho tôi xem hộ chiếu được không?')], [('vi','Mình đưa hộ chiếu và nói:'),('en','Here you go.'),('vi','Của bạn đây.')], [('vi','Tìm cửa số mười hai thì hỏi:'),('en','Where is gate twelve?'),('vi','Gate là cửa ra máy bay.')], [('vi','Muốn hỏi giờ lên máy bay, nói:'),('en','What time does boarding start?'),('vi','Mấy giờ bắt đầu lên máy bay?')], [('vi','Ôn lại các câu vừa học.'),('en','Where is the check-in counter?'),('en','Can I see your passport?'),('en','Here you go.')], [('en','Where is gate twelve?'),('en','What time does boarding start?')], [('vi','Tới lượt bạn! Muốn tìm cửa số mười hai, bạn hỏi thế nào?')], [('vi','Bạn có thể nói:'),('en','Where is gate twelve?')], [('vi','Hẹn gặp lại cùng Cris!')]]
v=Vieneu(backend='onnx'); k=KPipeline(lang_code='a'); meta=[]
for i,scene in enumerate(scenes):
 row=[]
 for j,(lang,text) in enumerate(scene):
  dest=p/f'{i:02}-{j:02}.wav'; print(i,j,lang,text,flush=True)
  if lang=='vi': v.save(v.infer(text,voice='Quốc Tuấn'),str(dest))
  else:
   audio=[x.audio.numpy() for x in k(text,voice='am_adam') if x.audio is not None]; sf.write(dest,np.concatenate(audio),24000)
  inf=sf.info(dest);row.append({'file':str(dest),'duration':inf.duration,'text':text,'lang':lang})
 meta.append(row)
(p/'audio.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
