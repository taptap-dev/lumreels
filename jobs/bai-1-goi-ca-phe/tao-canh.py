from pathlib import Path
import json, math
p=Path('/workspace/lumreels/jobs/bai-1-goi-ca-phe'); ts=json.loads((p/'timeline.json').read_text());duration=math.ceil(ts[-1]['b']*30)/30
source=Path('/workspace/lumreels/jobs/san-bay-cris/mau-chu-lon/scene/index.html').read_text(); source=source[:source.index('const scenes=[')]
source=source.replace('data-duration="80.43333333333334"',f'data-duration="{duration}"')
script='''
const scenes=DATA;
const stage=document.getElementById('stage');let current=-1;
function esc(s){return s.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function build(s){
 const english=s.lang==='en';let main=english?`<div class="bubble anim" data-delay=".28" data-motion="slide"><span class="speaker">${esc(s.label)}</span>${esc(s.text)}</div><div class="vi anim" data-delay="1.55" data-motion="up">${esc(s.meaning)}</div>`:`<div class="prompt anim" data-delay=".45" data-motion="slide">${esc(s.meaning)}</div>`;
 if(s.lang==='pause')main+='<div class="count anim" data-delay=".1" data-motion="pop">4</div>';
 if(s.label==='THEO DÕI')main+='<div class="follow anim" data-delay="1.2" data-motion="pop">＋ Theo dõi</div>';
 stage.innerHTML=`<div class="icon anim" data-delay="0" data-motion="pop"><svg viewBox="0 0 104 104">${icons[s.icon]}</svg></div><div class="step anim" data-delay=".15" data-motion="up">${esc(s.label)}</div>${main}`;
}
function render(t){let idx=scenes.findIndex(s=>t>=s.a&&t<s.b);if(idx<0)idx=scenes.length-1;let s=scenes[idx];if(idx!==current){build(s);current=idx}let local=t-s.a;stage.style.opacity=Math.max(0,Math.min(1,(s.b-t)/.2));document.querySelector('#progress div').style.width=(100*t/DURATION)+'%';document.querySelectorAll('.anim').forEach(el=>{let p=Math.max(0,Math.min(1,(local-Number(el.dataset.delay))/.5)),e=1-Math.pow(1-p,3);el.style.opacity=e;let motion=el.dataset.motion;if(motion==='pop')el.style.transform=`scale(${.8+.2*e}) rotate(${Math.sin(p*Math.PI*2)*(1-p)*7}deg)`;else if(motion==='slide')el.style.transform=`translateX(${(idx%2?1:-1)*(1-e)*75}px)`;else el.style.transform=`translateY(${(1-e)*24}px)`});let count=stage.querySelector('.count');if(count)count.textContent=Math.max(1,4-Math.floor(local));}
VideoScene.define({duration:DURATION,fps:30,width:1080,height:1920,render(t){render(t)}});
</script></body></html>
'''.replace('DATA',json.dumps(ts,ensure_ascii=False)).replace('DURATION',str(duration))
p.joinpath('scene').mkdir(exist_ok=True);(p/'scene'/'index.html').write_text(source+script)
print('duration',duration)
