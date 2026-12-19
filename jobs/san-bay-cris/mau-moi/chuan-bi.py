from pathlib import Path
import json, math, re
import numpy as np,soundfile as sf
p=Path('/workspace/lumreels/jobs/san-bay-cris'); d=p/'mau-moi'; meta=json.loads((p/'audio.json').read_text()); timeline=json.loads((p/'timeline.json').read_text()); times=timeline['scenes']; follow,s=sf.read(d/'follow.wav',dtype='float32'); orig,sr=sf.read(p/'loi-doc.wav',dtype='float32'); assert s==sr==48000
start=times[-1][0]; duration=math.ceil((start+max(5.0,len(follow)/sr+1.7))*30)/30; times[-1][1]=duration
out=np.zeros(math.ceil(duration*sr),np.float32); n=round(start*sr);out[:n]=orig[:n]; begin=round((start+.65)*sr);out[begin:begin+len(follow)]+=follow;sf.write(d/'loi-doc.wav',out,sr)
html=(p/'scene.html').read_text()
html=html.replace('<head><meta charset="utf-8">','<head><meta charset="utf-8"><link rel="stylesheet" href="./lib/fonts/fonts.css"><script src="./lib/vendor/gsap.min.js"></script><script src="./lib/runtime/scene.js"></script>')
html=html.replace('font-family:Arial,sans-serif','font-family:"Nunito",sans-serif')
html=html.replace('<body><img id="cover"',f'<body><div id="root" data-composition-id="main" data-start="0" data-duration="{duration}" data-fps="30" data-width="1080" data-height="1920"><img id="cover"')
html=html.replace('</div></div><script>','</div></div></div><script>',1)
html=html.replace('Hẹn gặp lại<br>cùng Cris!', 'Cùng mình học tiếp<br>ở video sau nhé!')
html=re.sub(r'scenes\.forEach\(\(s,i\)=>\{ \[s\.a,s\.b\]=\[.*?\]\[i\] \}\);', 'scenes.forEach((s,i)=>{ [s.a,s.b]='+json.dumps(times)+'[i] });',html)
html=html.replace('if(s.count)html+=',"if(s.layout==='ending')html+=`<div class=\"follow anim\" data-delay=\"1.5\" data-motion=\"bounce\"><span>＋</span> Theo dõi</div><div class=\"follow-note anim\" data-delay=\"2.2\" data-motion=\"fade\">Học cùng Cris mỗi ngày ✨</div>`;if(s.count)html+=")
html=html.replace("html+=`<div class=\"recap\">${s.rows.map((r,i)=>`<div class=\"row anim\" data-delay=\"${.5+i*.55}\" data-motion=\"slide\">${r}</div>`).join('')}</div>`;", "html+=`<div class=\"recap\">${s.rows.map((r,i)=>`<div class=\"row anim\" data-delay=\"${(s.rowDelays||[])[i]??(1+i*1.4)}\" data-motion=\"${i%2?'slideLeft':'slideRight'}\"><span class=\"row-num\">${String(i+1).padStart(2,'0')}</span><span>${r}</span><span class=\"row-arrow\">↗</span></div>`).join('')}</div>`;")
# Timings reflect the previously generated English and Vietnamese speech.
html=html.replace("function build(s){stage.className", "function build(s){const idx=scenes.indexOf(s);const timing="+json.dumps([{'bubble':.9,'vi':1.3,'tip':2.2},{'bubble':.65,'vi':3.35,'tip':5.15},{'bubble':1.85,'vi':4.33,'tip':5.45},{'bubble':2.25,'vi':4.15,'tip':5},{'bubble':2.65,'vi':4.7,'tip':5.65},{'bubble':3.05,'vi':5.75,'tip':6.5},{'rows':[2.8,5.5,7.9]},{'rows':[.8,3.2]},{'bubble':.6,'vi':1.3,'tip':2.2},{'bubble':1.75,'vi':4,'tip':4.5},{'bubble':.6,'vi':1.3,'tip':2.2}],ensure_ascii=False)+"[idx];s.rowDelays=timing.rows;stage.className")
html=html.replace('data-delay=".58" data-motion="bubble"','data-delay="${timing.bubble}" data-motion="${idx%2 ? \'slideLeft\' : \'slideRight\'}"')
html=html.replace('data-delay="1.3" data-motion="up"','data-delay="${timing.vi}" data-motion="up"')
html=html.replace('data-delay="2.2" data-motion="up"','data-delay="${timing.tip}" data-motion="bounce"')
html=html.replace("if(motion==='pop')", "if(motion==='slideLeft')el.style.transform=`translateX(${(1-e)*-90}px) rotate(${(1-e)*-3}deg)`;else if(motion==='slideRight')el.style.transform=`translateX(${(1-e)*90}px) rotate(${(1-e)*3}deg)`;else if(motion==='bounce')el.style.transform=`translateY(${(1-e)*24}px) scale(${.85+.15*e}) rotate(${Math.sin(p*Math.PI*3)*(1-p)*5}deg)`;else if(motion==='pop')")
html=html.replace('render(0);', f'VideoScene.define({{duration:{duration},fps:30,width:1080,height:1920,render(t){{render(t)}}}});')
html=html.replace('(100*t/80.43333333333334)',f'(100*t/{duration})')
extra='''.row{display:flex;align-items:center;gap:22px;text-align:left;background:#fff8e7;border:3px solid #277152;box-shadow:0 8px 0 #bdcfb2,0 14px 18px #174b3820;font-size:38px}.row span:nth-child(2){flex:1}.row-num{font-size:25px;color:#174b38;background:#f2c65e;border-radius:16px;padding:10px}.row-arrow{font-size:34px;color:#c86a32}.follow{display:table;margin:38px auto 0;padding:25px 60px;border-radius:999px;background:#c85c30;color:white;font-size:52px;font-weight:900;box-shadow:0 12px 0 #8d3d20}.follow span{margin-right:13px}.follow-note{font-size:30px;color:#37614b;font-weight:700;margin-top:30px}'''
html=html.replace('</style>',extra+'</style>')
(d/'scene'/'index.html').write_text(html)
(d/'timeline.json').write_text(json.dumps({'duration':duration,'scenes':times},indent=2))
print('duration',duration,'ending voice',len(follow)/sr)
