from pathlib import Path
import json,math
p=Path('/workspace/lumreels/jobs/bai-2-khach-san'); tl=json.loads((p/'timeline.json').read_text()); duration=math.ceil(tl[-1]['b']*30)/30
groups=[]
for x in tl:
 if not groups or groups[-1]['id']!=x['group']:groups.append({'id':x['group'],'label':x['label'],'icon':x['icon'],'a':x['a'],'b':x['b'],'items':[]})
 groups[-1]['items'].append(x);groups[-1]['b']=x['b']
source=Path('/workspace/lumreels/jobs/san-bay-cris/mau-chu-lon/scene/index.html').read_text();source=source[:source.index('const scenes=[')].replace('data-duration="80.43333333333334"',f'data-duration="{duration}"')
source=source.replace('</style>','''.lesson-group{position:absolute;top:310px;left:65px;width:950px;text-align:center}.lesson-group .bubble{font-size:72px}.note{font-size:42px;color:#aa5425;background:#f7e5c4;border-radius:18px;display:table;margin:28px auto 0;padding:16px 22px;max-width:850px;font-weight:800}.cards .row{margin-bottom:24px}.blank{visibility:hidden} </style>''')
script=r'''
const groups=DATA,stage=document.getElementById('stage');stage.style.display='none';const root=document.getElementById('root');
function esc(s){return s.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function clamp(x){return Math.max(0,Math.min(1,x))} function ease(x){return 1-Math.pow(1-clamp(x),3)}
const nodes=groups.map((g)=>{const el=document.createElement('section');el.className='lesson-group';el.innerHTML=`<div class="icon"><svg viewBox="0 0 104 104">${icons[g.icon]}</svg></div><div class="step">${esc(g.label)}</div><div class="content"></div>`;root.appendChild(el);return {el,content:el.querySelector('.content')};});
function render(t){document.querySelector('#progress div').style.width=(100*t/DURATION)+'%';groups.forEach((g,i)=>{let node=nodes[i],active=t>=g.a&&t<g.b;node.el.style.display=active?'block':'none';if(!active)return;let local=t-g.a,p=ease(local/.5);node.el.style.opacity=p;node.el.querySelector('.icon').style.transform=`scale(${.85+.15*p})`;let item=g.items.filter(x=>x.a<=t).at(-1)||g.items[0];let english=g.items.filter(x=>x.lang==='en'&&x.a<=t);let last=english.at(-1);let h='';
if(g.id==='on'){h='<div class="context">Ba câu nên nhớ</div><div class="cards">'+english.map((e,j)=>`<div class="row" style="opacity:${ease((t-e.a)/.4)};transform:translateX(${(1-ease((t-e.a)/.4))*(j%2?45:-45)}px)"><span class="row-num">0${j+1}</span><span>${esc(e.text)}</span><span class="row-arrow">›</span></div>`).join('')+'</div>';}
else if(g.id==='ket')h='<div class="prompt">Cùng mình học tiếp<br>ở video sau nhé!</div><div class="follow" style="opacity:'+ease((local-1)/.5)+'">＋ Theo dõi</div>';
else if(g.id==='luyen')h=`<div class="prompt">${esc(item.meaning)}</div>${item.lang==='pause'?`<div class="count">${Math.max(1,4-Math.floor(t-item.a))}</div>`:''}`;
else if(last){let q=ease((t-last.a)/.45);h=`<div class="bubble" style="opacity:${q};transform:translateX(${(1-q)*45}px)">${esc(last.text)}</div><div class="vi" style="opacity:${ease((t-last.a-1)/.4)}">${esc(last.meaning)}</div>`;if(item.lang==='vi')h+=`<div class="note" style="opacity:${ease((t-item.a)/.45)}">${esc(item.meaning)}</div>`;}
else h=`<div class="prompt">${esc(item.meaning)}</div>`;
node.content.innerHTML=h;});}
VideoScene.define({duration:DURATION,fps:30,width:1080,height:1920,render(t){render(t)}});
</script></body></html>
'''.replace('DATA',json.dumps(groups,ensure_ascii=False)).replace('DURATION',str(duration))
(p/'scene').mkdir(exist_ok=True);(p/'scene'/'index.html').write_text(source+script);print('Duration',duration)
