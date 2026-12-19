from pathlib import Path
import json,math
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
from vieneu import Vieneu
from kokoro import KPipeline
p=Path('/workspace/lumreels/jobs/bai-2-khach-san');sr=48000
# group, label, icon, language, speech, translation/summary
data=[
('intro','TẠI KHÁCH SẠN','question','vi','Kéo vali tới khách sạn lúc mười một giờ trưa, mà hai giờ mới được nhận phòng? Chưa cần ngồi ôm vali đâu! Mình thử hỏi nhận phòng sớm, không được thì gửi đồ rồi đi ăn.','Tới sớm, nhận phòng thế nào?'),
('dat','ĐÃ ĐẶT PHÒNG','checkin','en','Hi! How can I help you?','Xin chào! Tôi có thể giúp gì?'),
('dat','ĐÃ ĐẶT PHÒNG','checkin','en',"Hi, I’d like to check in. I have a reservation under the name Minh Nguyen.",'Tôi muốn nhận phòng. Tôi đặt phòng dưới tên Minh Nguyen.'),
('dat','ĐÃ ĐẶT PHÒNG','checkin','vi','Chào bạn, tôi muốn nhận phòng. Tôi đã đặt phòng dưới tên Minh Nguyen. Cụm under the name dùng để nói tên trên đặt chỗ. Nhớ dùng đúng tên trong xác nhận đặt phòng của bạn nhé.','reservation = đặt chỗ'),
('giayto','ĐƯA GIẤY TỜ','passport','en','May I see your passport, please?','Cho tôi xem hộ chiếu được không?'),
('giayto','ĐƯA GIẤY TỜ','passport','vi','Họ xin xem hộ chiếu. Bạn đưa hộ chiếu và nói:','Đưa hộ chiếu cho lễ tân'),
('giayto','ĐƯA GIẤY TỜ','passport','en','Here you go.','Đây nhé.'),
('giayto','ĐƯA GIẤY TỜ','passport','vi','Đây nhé. Câu này dùng khi đưa một món đồ cho người khác, không chỉ riêng hộ chiếu.','Dùng khi đưa một món đồ'),
('som','NHẬN PHÒNG SỚM','clock','en','Is early check-in available?','Có thể nhận phòng sớm không?'),
('som','NHẬN PHÒNG SỚM','clock','vi','Khách sạn có cho nhận phòng sớm không? Có nơi hỗ trợ khi đã có phòng trống, có nơi tính thêm phí. Nếu họ nói được, bạn hỏi tiếp cho rõ:','early check-in = nhận phòng sớm'),
('som','NHẬN PHÒNG SỚM','clock','en','Is there an extra charge?','Có phụ phí không?'),
('som','NHẬN PHÒNG SỚM','clock','vi','Có phụ phí không? Hỏi trước để nhận phòng vui vẻ, khỏi bất ngờ lúc thanh toán.','extra charge = phụ phí'),
('hanhly','GỬI HÀNH LÝ','hand','en',"I'm sorry, your room isn't ready yet.",'Xin lỗi, phòng của bạn chưa sẵn sàng.'),
('hanhly','GỬI HÀNH LÝ','hand','vi','Phòng của bạn chưa sẵn sàng. Mình có thể hỏi gửi hành lý:','Có thể gửi hành lý không?'),
('hanhly','GỬI HÀNH LÝ','hand','en','Could you store my luggage until check-in?','Bạn giữ giúp hành lý tới lúc nhận phòng được không?'),
('hanhly','GỬI HÀNH LÝ','hand','vi','Bạn giữ giúp hành lý của tôi tới lúc nhận phòng được không? Luggage là hành lý nói chung; khi dùng theo nghĩa này, mình không thêm s.','luggage: không thêm s'),
('sang','HỎI VỀ BỮA SÁNG','clock','vi','Đến giờ quay lại, nhận chìa khóa xong nhớ hỏi bữa sáng có nằm trong giá phòng không.','Bữa sáng có trong giá phòng?'),
('sang','HỎI VỀ BỮA SÁNG','clock','en','Is breakfast included?','Bữa sáng có bao gồm không?'),
('sang','HỎI VỀ BỮA SÁNG','clock','vi','Nếu có, hỏi tiếp:','Hỏi giờ phục vụ'),
('sang','HỎI VỀ BỮA SÁNG','clock','en','What time is breakfast served?','Bữa sáng phục vụ lúc mấy giờ?'),
('sang','HỎI VỀ BỮA SÁNG','clock','vi','Bữa sáng phục vụ lúc mấy giờ? Đỡ cảnh ngủ dậy thong thả rồi xuống nhìn người ta dọn bàn!','Hỏi trước để khỏi lỡ bữa sáng'),
('on','ÔN TẬP','check','vi','Ba câu nên nhớ khi đến sớm.','Ba câu cần nhớ'),
('on','ÔN TẬP','check','en','Is early check-in available?','Có thể nhận phòng sớm không?'),
('on','ÔN TẬP','check','en','Is there an extra charge?','Có phụ phí không?'),
('on','ÔN TẬP','check','en','Could you store my luggage until check-in?','Giữ giúp hành lý được không?'),
('luyen','ĐẾN LƯỢT BẠN','question','vi','Đến lượt bạn! Muốn hỏi bữa sáng có bao gồm trong giá phòng không, bạn nói gì?','Bữa sáng có bao gồm không?'),
('luyen','ĐẾN LƯỢT BẠN','question','pause','','Bạn thử nói trước nhé!'),
('dap','ĐÁP ÁN','check','en','Is breakfast included?','Bữa sáng có bao gồm không?'),
('ket','THEO DÕI','plane','vi','Nhấn theo dõi để cùng mình học thêm những tình huống dùng được ngay ở video tiếp theo nhé!','Cùng mình học tiếp ở video sau nhé!')]
(p/'noi-dung.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
v=Vieneu(backend='onnx'); k=KPipeline(lang_code='a');timeline=[];pieces=[];starts=[]; t=0.; old=None
for i,(group,label,icon,lang,text,meaning) in enumerate(data):
 print(f'{i+1}/{len(data)} {label}',flush=True)
 if group!=old: starts.append(t);old=group
 if lang=='pause':audio=np.zeros(sr*4,np.float32);length=4.
 else:
  f=p/f'{i:02}.wav'
  if not f.exists():
   if lang=='vi':v.save(v.infer(text,voice='Adam bựa'),str(f))
   else:sf.write(f,np.concatenate([x.audio.numpy() for x in k(text,voice='am_adam') if x.audio is not None]),24000)
  a,rate=sf.read(f,dtype='float32');audio=resample_poly(a,sr//math.gcd(sr,rate),rate//math.gcd(sr,rate));pieces.append((t+.45,audio));length=max(3.,len(audio)/sr+.85)
 timeline.append({'a':round(t,4),'b':round(t+length,4),'group':group,'label':label,'icon':icon,'lang':lang,'text':text,'meaning':meaning});t+=length
out=np.zeros(math.ceil(t*sr),np.float32)
for x,a in pieces:
 j=round(x*sr);out[j:j+len(a)]+=a
# Soft two-note chimes mark changes of topic, placed before each speech entry.
for x in starts[1:]:
 n=int(.18*sr);u=np.arange(n)/sr;fx=(np.sin(2*np.pi*740*u)+.3*np.sin(2*np.pi*1110*u))*np.exp(-u*25)*.035;j=round((x+.04)*sr);out[j:j+n]+=fx
peak=np.max(abs(out));sf.write(p/'loi-doc-va-hieu-ung.wav',out*min(1,.98/peak),sr);(p/'timeline.json').write_text(json.dumps(timeline,ensure_ascii=False,indent=2));print('TOTAL',round(t,2),flush=True)
