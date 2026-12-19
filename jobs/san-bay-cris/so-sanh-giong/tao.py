from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from vieneu import Vieneu
p=Path('/workspace/lumreels/jobs/san-bay-cris'); out=p/'so-sanh-giong'
v=Vieneu(backend='onnx')
voices=[('adam-bua','Adam bựa'),('hai-dang','Hải Đăng'),('thien-minh','Thiện Minh')]
lines=['Hello các con vợ! Tới sân bay rồi mà tìm hoài không thấy quầy check-in. Giờ hỏi sao đây?', 'Quầy làm thủ tục ở đâu? Check-in counter là quầy làm thủ tục nha.', 'Nhân viên hỏi:', 'Tức là cho tôi xem hộ chiếu được không?']
def english(name):
 x,s=sf.read(p/name,dtype='float32'); return resample_poly(x,48000//np.gcd(s,48000),s//np.gcd(s,48000))
sil=np.zeros(int(.45*48000),dtype=np.float32)
for slug,name in voices:
 print('Đang tạo',name,flush=True)
 clips=[np.asarray(v.infer(s,voice=name),dtype=np.float32).reshape(-1) for s in lines]
 audio=np.concatenate([sil,clips[0],sil,english('01-00.wav'),sil,clips[1],sil,clips[2],sil,english('02-01.wav'),sil,clips[3]])
 sf.write(out/(slug+'.wav'),audio,48000)
 print(name,round(len(audio)/48000,1),'giây',flush=True)
