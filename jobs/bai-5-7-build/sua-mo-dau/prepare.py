import json
from pathlib import Path
base=Path('/workspace/lumreels/jobs')
names={5:'NHỜ GIÚP MỘT TAY',6:'SẮP TRỄ HẸN, NHẮN SAO ĐÂY?',7:'TỪ CHỐI LỜI MỜI LỊCH SỰ'}
for i,title in names.items():
 p=base/f'bai-{i}-mau-166'; x=json.loads((p/'timeline.json').read_text())[0];x['meaning']=title;x['label']=f'BÀI {i}';x['b']=round(round(x['b']*30)/30,6)
 (p/'intro-timeline.json').write_text(json.dumps([x],ensure_ascii=False,indent=2));print(i,x['b'],title)
