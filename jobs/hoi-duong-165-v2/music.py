import math,array,wave,pathlib
p=pathlib.Path(__file__).parent;sr=24000;n=90*sr;a=array.array('h'); chords=[[261.63,329.63,392],[220,261.63,329.63],[174.61,220,261.63],[196,246.94,293.66]]
for i in range(n):
 t=i/sr;ch=chords[int(t/4)%4];beat=t%0.5; freq=ch[int(t/.5)%3];env=(1-math.exp(-beat*45))*math.exp(-beat*4.8);fade=min(1,t/1.5,(90-t)/2);v=.012*env*(math.sin(2*math.pi*freq*t)+.35*math.sin(2*math.pi*freq*2*t))+.003*sum(math.sin(2*math.pi*f*t) for f in ch);a.append(int(32767*fade*v))
with wave.open(str(p/'music.wav'),'wb') as w:w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes(a.tobytes())
