from pathlib import Path
import re,json
p=Path('/workspace/lumreels/jobs/bai-3-gap-nguoi-moi')
s=Path('/workspace/lumreels/docs/noi-tieng-anh-cung-cris/bai-3-gap-nguoi-moi.md').read_text()
s=s[s.index('## 1. Mở đầu'):s.index('## Ghi chú dựng')]
items=[]; speaker=None;section='MỞ ĐẦU';hint='';exercise=0
for line in s.splitlines():
 line=line.strip()
 if not line:continue
 if line.startswith('## '):
  section=re.sub(r'^## \d+\.\s*','',line).upper();speaker=None;continue
 if line.startswith('### '): speaker=None;continue
 if line.startswith('**CRIS') or line.startswith('**ALEX'):
  if re.match(r'^\*\*(CRIS|ALEX)[^*]*\*\*:?\s*$',line):
   speaker='ALEX' if line.startswith('**ALEX') else ('CRIS-EN' if ('hội thoại' in line or 'câu mẫu' in line) else 'CRIS');continue
 if line.startswith('*Nghĩa phụ đề:'):
  if items and items[-1]['lang']=='en':items[-1]['meaning']=line.replace('*Nghĩa phụ đề:','').rstrip('*').strip()
  continue
 if line.startswith('[Hiện gợi ý tiếng Việt:'):
  hint=re.sub(r'[\[\]*]','',line.replace('Hiện gợi ý tiếng Việt:','')).strip();continue
 if line.startswith('[DỪNG 5 GIÂY'):
  exercise+=1;items.append({'section':section,'speaker':'','lang':'pause','text':'','meaning':hint,'duration':5});continue
 if line.startswith('[') or line.startswith('|') or line.startswith('- '):continue
 if not speaker:continue
 line=line.strip('“”').strip()
 if not line:continue
 # Dialogue examples are English; bold phrases in narration switch to an English engine.
 if speaker in ('ALEX','CRIS-EN'):
  items.append({'section':section,'speaker':speaker.split('-')[0],'lang':'en','text':line,'meaning':''});continue
 parts=re.split(r'(\*\*[^*]+\*\*)',line)
 for part in parts:
  if not part.strip():continue
  isen=part.startswith('**') and all(ord(c)<128 or c in '’…' for c in part.strip('*')) and bool(re.search('[A-Za-z]',part))
  part=part.strip('*').strip('“” \t');part=re.sub(r'^[—–]\s*','',part).strip()
  if not part or re.fullmatch(r'[,.:;!?…]+',part):continue
  items.append({'section':section,'speaker':'CRIS','lang':'en' if isen else 'vi','text':part,'meaning':''})
# Final instruction in script: 6 seconds on final card.
items.append({'section':'TỔNG KẾT','speaker':'','lang':'end','text':'','meaning':'Hi, I’m…  •  I’m from…  •  How about you?','duration':6})
(p/'items.json').write_text(json.dumps(items,ensure_ascii=False,indent=2));print('Items',len(items),'pause',exercise)
for i,x in enumerate(items):print(i,x['lang'],x['speaker'],x['text'][:120])
