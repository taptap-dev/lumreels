from pathlib import Path
import json, math, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from vieneu import Vieneu
from kokoro import KPipeline
p=Path('/workspace/lumreels/jobs/bai-4-chua-hieu')
# kind, label, language, spoken text, displayed Vietnamese meaning
items=[
('lesson','MỞ TÌNH HUỐNG','vi','Người ta hỏi một câu tiếng Anh, mình chỉ kịp nghe chữ cuối. Đừng vội gật đầu như đã hiểu hết!','Không hiểu thì hỏi lại.'),
('lesson','MỞ TÌNH HUỐNG','vi','Mình có thể nhờ họ nói lại, nói chậm hơn, rồi hỏi nghĩa từ chưa biết.','Nói lại • Nói chậm • Hỏi nghĩa'),
('lesson','NGƯỜI QUEN','en','What do you usually do on weekends?','Bạn thường làm gì vào cuối tuần?'),
('lesson','NHỜ NHẮC LẠI','vi','Họ hỏi bạn thường làm gì vào cuối tuần. Nhưng nếu chưa nghe rõ, bạn nói:','Chưa nghe rõ? Hãy hỏi lại.'),
('lesson','BẠN','en','Sorry, could you say that again?','Xin lỗi, bạn có thể nói lại không?'),
('lesson','GIẢI THÍCH','vi','Xin lỗi, bạn có thể nói lại không? Cụm từ này là nói lại điều vừa nói. Câu này lịch sự và dùng được trong nhiều tình huống.','Say that again = nói lại'),
('lesson','NGƯỜI QUEN','en','What do you usually do on weekends?','Bạn thường làm gì vào cuối tuần?'),
('lesson','NÓI CHẬM HƠN','vi','Nghe lần nữa vẫn nhanh quá? Cứ nói thẳng, không cần ngại.','Đừng ngại nhờ nói chậm hơn.'),
('lesson','BẠN','en','Could you speak a little more slowly, please?','Bạn có thể nói chậm hơn một chút không?'),
('lesson','GIẢI THÍCH','vi','Bạn có thể nói chậm hơn một chút không? A little làm lời nhờ nhẹ nhàng hơn. Speak more slowly là nói chậm hơn, chứ không phải nói to hơn nhé.','A little = một chút'),
('lesson','NGƯỜI QUEN','en','What do you usually do on weekends?','Bạn thường làm gì vào cuối tuần?'),
('lesson','HỎI NGHĨA','vi','Lần này nghe ra từ usually, nhưng từ đó nghĩa là gì?','Usually nghĩa là gì?'),
('lesson','BẠN','en','What does usually mean?','Usually nghĩa là gì?'),
('lesson','NGƯỜI QUEN','en','It means most of the time.','Nó có nghĩa là phần lớn thời gian.'),
('lesson','GIẢI THÍCH','vi','Usually nghĩa là thường xuyên hoặc thường làm. Hỏi What does ... mean? khi bạn muốn biết nghĩa của một từ hay cụm từ.','What does … mean? = … nghĩa là gì?'),
('lesson','BẠN','en','Oh, do you mean what I do on Saturdays and Sundays?','Ý bạn là tôi làm gì vào thứ Bảy và Chủ nhật?'),
('lesson','NGƯỜI QUEN','en','Yes, exactly!','Đúng rồi!'),
('lesson','XÁC NHẬN','vi','Mình vừa xác nhận: Ý bạn là tôi làm gì vào thứ Bảy và Chủ nhật phải không? Hiểu rồi thì trả lời tự nhiên:','Xác nhận rồi trả lời.'),
('lesson','BẠN','en','I usually meet friends or stay home. How about you?','Mình thường gặp bạn bè hoặc ở nhà. Còn bạn?'),
('lesson','GIẢI THÍCH','vi','Mình thường gặp bạn bè hoặc ở nhà. Còn bạn thì sao? Nếu chỉ muốn kiểm tra một chi tiết, bắt đầu bằng Do you mean nhé.','Do you mean…? = Ý bạn là…?'),
('lesson','ÔN TẬP','vi','Ba câu cứu nguy khi nghe chưa kịp.','Ba câu cần nhớ'),
('recap','BA CÂU CẦN NHỚ','en','Could you say that again?',''),
('recap','BA CÂU CẦN NHỚ','en','Could you speak more slowly, please?',''),
('recap','BA CÂU CẦN NHỚ','en','What does usually mean?',''),
('lesson','LUYỆN TẬP','vi','Đến lượt bạn! Muốn nhờ đối phương nói chậm hơn, bạn nói thế nào?','Bạn sẽ nói thế nào?'),
('practice','BẠN THỬ NÓI','pause','','Nhờ nói chậm hơn'),
('lesson','ĐÁP ÁN','en','Could you speak a little more slowly, please?','Bạn có thể nói chậm hơn một chút không?'),
('follow','HẸN GẶP LẠI','vi','Nhấn theo dõi để cùng mình học thêm những tình huống dùng được ngay ở video tiếp theo nhé!',''),
]
v=Vieneu(backend='onnx'); k=KPipeline(lang_code='a'); sr=48000; parts=[]; timeline=[]; t=0
for i,(kind,label,lang,text,meaning) in enumerate(items):
 print(i,lang,text[:70],flush=True)
 if lang=='pause': y=None;duration=4.0
 else:
  f=p/f'{i:02}.wav'
  if not f.exists():
   if lang=='vi': v.save(v.infer(text,voice='Adam bựa'),str(f))
   else:
    chunks=[z.audio.numpy() for z in k(text,voice='am_michael' if label=='NGƯỜI QUEN' else 'am_adam') if z.audio is not None]; sf.write(f,np.concatenate(chunks),24000)
  y,r=sf.read(f,dtype='float32');y=resample_poly(y,sr//math.gcd(sr,r),r//math.gcd(sr,r));duration=max(1.6,len(y)/sr+.45);parts.append((t+.2,y))
 group='recap-four' if kind=='recap' else f'c{i:02}'
 timeline.append(dict(a=round(t,3),b=round(t+duration,3),group=group,label=label,icon='question' if kind=='practice' else 'check' if kind=='recap' else 'hand',kind=kind,lang=lang,text=text,meaning=meaning));t+=duration
out=np.zeros(math.ceil(t*sr),dtype='float32')
for a,y in parts:
 j=round(a*sr);out[j:j+len(y)]+=y
sf.write(p/'audio.wav',out,sr);(p/'timeline.json').write_text(json.dumps(timeline,ensure_ascii=False,indent=2));print('DURATION',t,flush=True)
