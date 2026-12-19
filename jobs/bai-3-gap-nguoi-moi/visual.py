from pathlib import Path
import json, textwrap, re
from PIL import Image,ImageDraw,ImageFont
p=Path('/workspace/lumreels/jobs/bai-3-gap-nguoi-moi');items=json.loads((p/'timeline.json').read_text()); (p/'frames').mkdir(exist_ok=True)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; regular='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f=lambda n:ImageFont.truetype(font,n)
translations={'Hi, I’m Cris.':'Chào bạn, mình là Cris.','Where are you from?':'Bạn đến từ đâu?','I’m from Vietnam.':'Mình đến từ Việt Nam.','How about you?':'Còn bạn thì sao?','I’m from Vietnam. How about you?':'Mình đến từ Việt Nam. Còn bạn thì sao?','I’m from Hanoi.':'Mình đến từ Hà Nội.','It’s in Vietnam.':'Thành phố đó ở Việt Nam.','Nice to meet you.':'Rất vui được gặp bạn.','Nice to meet you too.':'Mình cũng rất vui được gặp bạn.','Where’s that?':'Chỗ đó ở đâu vậy?','It’s in England.':'Thành phố đó ở Anh.','I’m from Bristol.':'Mình đến từ Bristol.','I live in Da Nang. How about you?':'Mình sống ở Đà Nẵng. Còn bạn thì sao?','I live in Toronto.':'Mình sống ở Toronto.','Hi, I’m Alex. What’s your name?':'Chào bạn, mình là Alex. Bạn tên gì?','Hi, I’m Cris. Nice to meet you.':'Chào bạn, mình là Cris. Rất vui được gặp bạn.','Nice to meet you too. Where are you from?':'Mình cũng rất vui được gặp bạn. Bạn đến từ đâu?','Where do you live now?':'Hiện tại bạn sống ở đâu?','I’m from Canada.':'Mình đến từ Canada.'}
def lines(draw,text,font,width):
 out=[]; line=''
 for word in text.split():
  test=(line+' '+word).strip()
  if draw.textlength(test,font=font)>width and line:out.append(line);line=word
  else:line=test
 if line:out.append(line)
 return out
def center(d,y,text,font,fill,width=890,spacing=18):
 for line in lines(d,text,font,width):
  w=d.textlength(line,font=font);d.text(((1080-w)/2,y),line,font=font,fill=fill,stroke_width=0);y+=font.size+spacing
 return y
manifest=[];n=0
for i,x in enumerate(items):
 segments=5 if x['lang']=='pause' else 1
 for step in range(segments):
  im=Image.new('RGB',(1080,1920),'#fbf5e7');d=ImageDraw.Draw(im)
  for y in range(24,1920,85):d.line((0,y,1080,y),fill='#e4e9de',width=2)
  d.text((70,95),'NÓI TIẾNG ANH CÙNG CRIS',font=f(30),fill='#577268')
  d.rounded_rectangle((400,220,680,340),radius=35,fill='#f2c45e',outline='#174b38',width=5)
  center(d,250,'03',f(60),'#174b38')
  label=x['section'].upper(); fs=f(36)
  center(d,410,label,fs,'#174b38',950,10)
  if x['lang']=='end':
   center(d,620,'BA CÂU CẦN NHỚ',f(52),'#174b38')
   for j,t in enumerate(['Hi, I’m [tên].','I’m from [địa điểm].','How about you?']):
    y=760+j*145;d.rounded_rectangle((100,y,980,y+110),25,fill='#fffaf0',outline='#174b38',width=4);center(d,y+28,t,f(44),'#174b38')
  elif x['lang']=='pause':
   center(d,610,x['meaning'],f(48),'#174b38',860,20);center(d,1020,str(5-step),f(150),'#c86a32')
  elif x['lang']=='en':
   speaker='CÂU TRẢ LỜI MẪU' if i in (60,63,66) else ('ALEX' if x['speaker']=='ALEX' else 'CRIS'); color='#c86a32' if speaker=='ALEX' else '#174b38'
   d.rounded_rectangle((105,570,975,690),radius=35,fill='#f2c45e');center(d,602,speaker,f(47),'#174b38')
   sentence=x['text'];sizes=[72,62,54];sz=next((z for z in sizes if len(lines(d,sentence,f(z),760))<=4),54);rows=lines(d,sentence,f(sz),760);height=len(rows)*(sz+22)+100
   d.rounded_rectangle((70,740,1010,740+height),radius=42,fill=color);end=center(d,790,sentence,f(sz),'#fffaf0',760,22)
   trans=x.get('meaning') or translations.get(sentence,'')
   if trans:center(d,740+height+65,trans,f(47),'#174b38',860,18)
  else:
   text=x['text']; sz=54 if len(text)<160 else 45;rows=lines(d,text,f(sz),870)
   d.rounded_rectangle((65,580,1015,650+len(rows)*(sz+24)+70),radius=42,fill='#fffaf0',outline='#174b38',width=4)
   center(d,640,text,f(sz),'#174b38',870,24)
  d.rounded_rectangle((90,1770,990,1782),6,fill='#dbe4d9');d.rounded_rectangle((90,1770,90+900*float(x['a'])/items[-1]['b'],1782),6,fill='#c86a32')
  name=f'frames/{n:04d}.png';im.save(p/name,optimize=True);dur=(x['b']-x['a'])/segments;manifest.append((name,dur));n+=1
with (p/'frames.ffconcat').open('w') as f0:
 f0.write('ffconcat version 1.0\n')
 for name,dur in manifest:f0.write(f"file '{name}'\nduration {dur:.6f}\n")
 f0.write(f"file '{manifest[-1][0]}'\n")
print('frames',len(manifest),'duration',items[-1]['b'])
