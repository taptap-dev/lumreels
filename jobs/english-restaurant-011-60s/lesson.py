from pathlib import Path
import json
p=Path(__file__).parent
scenes=[
(0,4,'BƯỚC VÀO NHÀ HÀNG','HỌC QUA TÌNH HUỐNG','Let’s order food!','Cùng luyện gọi món bằng tiếng Anh.','Nghe hội thoại, rồi đến lượt bạn.','exterior'),
(4,9,'01 · CHỌN CHỖ NGỒI','KHÁCH','A table for one, please.','Cho tôi bàn một người nhé.','a table for one = bàn cho một người','dining'),
(9,14,'02 · XIN THỰC ĐƠN','KHÁCH','Could I see the menu, please?','Cho tôi xem thực đơn được không?','Could I…? = Tôi có thể… không?','menu'),
(14,18,'03 · SẴN SÀNG CHƯA?','NHÂN VIÊN','Are you ready to order?','Bạn đã sẵn sàng gọi món chưa?','ready to order = sẵn sàng gọi món','dining'),
(18,25,'04 · GỌI MÓN CHÍNH','KHÁCH','I’d like the chicken pasta, please.','Cho tôi món mì Ý gà nhé.','I’d like = I would like · Tôi muốn gọi…','order'),
(25,30,'05 · CHỌN ĐỒ UỐNG','NHÂN VIÊN','Anything to drink?','Bạn có muốn uống gì không?','Nhìn hình và chọn đồ uống của bạn.','drinks'),
(30,35,'06 · XIN MỘT LY NƯỚC','KHÁCH','A glass of water, please.','Cho tôi một ly nước nhé.','a glass of water = một ly nước','pour'),
(35,40,'07 · MÓN ĂN ĐÃ ĐẾN','NHÂN VIÊN','Here you are. Enjoy your meal!','Món của bạn đây. Chúc ngon miệng!','Enjoy your meal! = Chúc ngon miệng!','serve'),
(40,45,'08 · CẢM ƠN','KHÁCH','Thank you!','Cảm ơn bạn!','Thêm please khi gọi món, thank you khi nhận món.','thanks'),
(45,51,'GHÉP CÂU CỦA BẠN','GHI NHỚ','I’d like + món ăn + please.','Tôi muốn gọi… / Cho tôi… nhé.','Đổi món ăn để tạo một câu mới.','formula'),
(51,60,'ĐẾN LƯỢT BẠN','LUYỆN NÓI','What would you like?','Bạn muốn gọi món gì?','Hãy gọi món súp bằng tiếng Anh.','practice')]
data=[dict(start=a,end=b,label=c,role=d,en=e,vi=f,tip=g,kind=h) for a,b,c,d,e,f,g,h in scenes]
cues=[(.35,'Let’s order food!','n'),(4.1,'Welcome!','w'),(6.0,'A table for one, please.','c'),(9.2,'Could I see the menu, please?','c'),(14.2,'Are you ready to order?','w'),(18.4,'I’d like the chicken pasta, please.','c'),(25.2,'Anything to drink?','w'),(30.3,'A glass of water, please.','c'),(35.2,'Here you are. Enjoy your meal!','w'),(40.2,'Thank you!','c'),(42.0,'Remember to say please.','n'),(45.5,'I’d like the soup, please.','c'),(51.2,'What would you like?','w'),(53.7,'Your turn.','n'),(57.0,'I’d like the soup, please.','c')]
voices={'c':'en-US-GuyNeural','w':'en-US-AriaNeural','n':'en-US-JennyNeural'}
(p/'lesson.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
(p/'cues.json').write_text(json.dumps([dict(t=t,text=text,role=role,voice=voices[role],enabled=(text!='Your turn.')) for t,text,role in cues],ensure_ascii=False,indent=2))
