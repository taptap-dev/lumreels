from pathlib import Path
import json, math, re
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
from vieneu import Vieneu
from kokoro import KPipeline
p=Path('/workspace/lumreels/jobs/bai-1-goi-ca-phe'); p.mkdir(exist_ok=True)
# Each item is one independently timed visual and narration segment.
items=[
('vi','Vào quán cà phê, nhìn menu thì hiểu mà tới lượt gọi món lại đứng hình? Bình tĩnh! Hôm nay mình gọi một ly mang đi, rồi xử lý luôn tình huống nhận nhầm đồ nhé.','GỌI CÀ PHÊ KHÔNG ĐỨNG HÌNH','Bạn sẽ gọi món thế nào?','question'),
('en','Hi! What can I get for you?','NHÂN VIÊN','Bạn muốn dùng gì?','checkin'),
('vi','Nhân viên đang hỏi: Bạn muốn dùng gì? Mình gọi một ly latte lạnh.','GỌI MÓN','Gọi một ly latte lạnh','checkin'),
('en','Can I get an iced latte, please?','BẠN','Cho tôi một ly latte lạnh nhé.','checkin'),
('vi','Cho tôi một ly latte lạnh nhé. Can I get là cách gọi món rất thông dụng. Nhớ please để câu nghe lịch sự hơn.','MẸO GỌI MÓN','Can I get…? = Cho tôi gọi…','checkin'),
('en','What size would you like?','NHÂN VIÊN','Bạn muốn cỡ nào?','question'),
('vi','Họ hỏi mình muốn cỡ nào. Nếu không quen tên cỡ ly trên menu, cứ hỏi hoặc chỉ vào cỡ bạn muốn.','CHỌN CỠ LY','small · medium · large','question'),
('en','A medium, please.','BẠN','Một ly cỡ vừa nhé.','checkin'),
('vi','Một ly cỡ vừa nhé. Trong tình huống này, trả lời ngắn như vậy là đủ tự nhiên rồi.','CHỌN CỠ LY','medium = cỡ vừa','checkin'),
('en','For here or to go?','NHÂN VIÊN','Dùng tại quán hay mang đi?','question'),
('vi','Uống ở đây hay mang đi? Mình còn phải đi chơi nên trả lời:','MANG ĐI','Bạn chọn thế nào?','plane'),
('en','To go, please.','BẠN','Mang đi nhé.','plane'),
('vi','Mang đi nhé. Nếu ở Anh, bạn cũng có thể nghe từ takeaway. Còn muốn ngồi tại quán thì nói for here.','GHI NHỚ','to go = mang đi · for here = tại quán','plane'),
('en',"That'll be five dollars.",'NHÂN VIÊN','Tổng cộng năm đô.','checkin'),
('vi','Tổng cộng năm đô. Nếu muốn trả bằng thẻ, bạn hỏi:','THANH TOÁN','Trả bằng thẻ được không?','checkin'),
('en','Can I pay by card?','BẠN','Tôi trả bằng thẻ được không?','checkin'),
('vi','Tôi trả bằng thẻ được không? Và nếu quầy chưa báo giá, bạn có thể hỏi:','HỎI GIÁ','Hết bao nhiêu vậy?','question'),
('en','How much is that?','BẠN','Hết bao nhiêu vậy?','question'),
('vi','Nhận ly xong mới phát hiện: Ủa, mình gọi cà phê lạnh mà? Đừng chỉ nói mỗi Wrong! Nghe hơi căng. Mình nhẹ nhàng nhắc lại món đã gọi.','NHẬN NHẦM ĐỒ','Nhắc lại món đã gọi','question'),
('en','Excuse me, I ordered an iced latte, but this one is hot.','BẠN','Xin lỗi, tôi gọi latte lạnh, nhưng ly này lại nóng.','checkin'),
('vi','Xin lỗi, tôi gọi latte lạnh, nhưng ly này lại nóng.','GHI NHỚ','I ordered… = Tôi đã gọi…','checkin'),
('en',"Sorry about that. I'll make you a new one.",'NHÂN VIÊN','Xin lỗi, tôi sẽ làm lại cho bạn.','checkin'),
('vi','Họ xin lỗi và sẽ làm lại. Mình chỉ cần đáp:','TRẢ LỜI','Đừng quên cảm ơn nhé!','check'),
('en','Thank you!','BẠN','Cảm ơn bạn!','check'),
('vi','Nhớ ba câu cứu nguy này nhé.','ÔN TẬP','Ba câu cần nhớ','check'),
('en','Can I get an iced latte, please?','ÔN TẬP','Cho tôi một ly latte lạnh.','check'),
('en','To go, please.','ÔN TẬP','Mang đi nhé.','check'),
('en','Can I pay by card?','ÔN TẬP','Tôi trả bằng thẻ được không?','check'),
('vi','Đến lượt bạn! Muốn gọi một ly latte lạnh, bạn nói thế nào?','ĐẾN LƯỢT BẠN','Muốn gọi latte lạnh, bạn nói gì?','question'),
('pause','','LUYỆN TẬP','Bạn thử nói trước nhé!','question'),
('en','Can I get an iced latte, please?','ĐÁP ÁN','Cho tôi một ly latte lạnh nhé.','check'),
('vi','Nhấn theo dõi để cùng mình học thêm những tình huống dùng được ngay ở video tiếp theo nhé!','THEO DÕI','Cùng mình học tiếp ở video sau nhé!','plane')]
(p/'noi-dung.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
v=Vieneu(backend='onnx'); k=KPipeline(lang_code='a'); timeline=[]; pieces=[];t=0.;sr=48000
for i,(lang,text,label,meaning,icon) in enumerate(items):
 print(f'{i+1}/{len(items)} {lang} {label}',flush=True)
 if lang=='pause': audio=np.zeros(sr*4,dtype=np.float32); dur=4.0
 else:
  fn=p/f'{i:02d}.wav'
  if not fn.exists():
   if lang=='vi': v.save(v.infer(text,voice='Adam bựa'),str(fn))
   else:
    res=[x.audio.numpy() for x in k(text,voice='am_adam') if x.audio is not None];sf.write(fn,np.concatenate(res),24000)
  a,rate=sf.read(fn,dtype='float32'); audio=resample_poly(a,sr//math.gcd(sr,rate),rate//math.gcd(sr,rate));dur=len(audio)/sr
  pieces.append((t+.5,audio))
 length=max(3.2,dur+1.1) if lang!='pause' else 4.;timeline.append({'a':round(t,4),'b':round(t+length,4),'lang':lang,'text':text,'label':label,'meaning':meaning,'icon':icon}); t+=length
out=np.zeros(math.ceil(t*sr),dtype=np.float32)
for x,a in pieces: j=round(x*sr);out[j:j+len(a)]+=a
peak=np.max(abs(out));sf.write(p/'long-tieng.wav',out*(min(1,.99/peak)),sr);(p/'timeline.json').write_text(json.dumps(timeline,ensure_ascii=False,indent=2));print('TOTAL',round(t,2),flush=True)
