// Generated into index.html; every visual state is calculated from the requested time.
const groups = __GROUPS__;
const duration = __DURATION__;
const stage = document.getElementById('stage');
stage.style.display = 'none';
const root = document.getElementById('root');
function esc(s) { return String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
function ease(x) { x = Math.max(0, Math.min(1, x)); return 1 - Math.pow(1-x, 3); }
const nodes = groups.map(g => {
  const el = document.createElement('section'); el.className = 'lesson-group';
  el.innerHTML = `<div class="icon"><svg viewBox="0 0 104 104">${icons[g.icon]}</svg></div><div class="step">${esc(g.label)}</div><div class="content"></div>`;
  root.appendChild(el); return {el, content: el.querySelector('.content')};
});
function render(t) {
  document.querySelector('#progress div').style.width = (100*t/duration)+'%';
  groups.forEach((g,i) => {
    const node=nodes[i], active=t>=g.a && t<g.b;
    node.el.style.display=active?'block':'none'; if(!active)return;
    const local=t-g.a, p=ease(local/.5); node.el.style.opacity=p;
    node.el.querySelector('.icon').style.transform=`scale(${.85+.15*p})`;
    const item=g.items.filter(x=>x.a<=t).at(-1)||g.items[0];
    const english=g.items.filter(x=>x.lang==='en'&&x.a<=t), last=english.at(-1);
    let h='';
    if(g.kind==='recap') {
      h=`<div class="context">${esc(g.heading)}</div><div class="cards">`+english.map((e,j)=>`<div class="row" style="opacity:${ease((t-e.a)/.4)};transform:translateX(${(1-ease((t-e.a)/.4))*(j%2?45:-45)}px)"><span class="row-num">${String(j+1).padStart(2,'0')}</span><span>${esc(e.text)}</span><span class="row-arrow">›</span></div>`).join('')+'</div>';
    } else if(g.kind==='follow') {
      h=`<div class="prompt">${esc(g.heading)}</div><div class="follow" style="opacity:${ease((local-__FOLLOW_DELAY__)/.5)}">＋ Theo dõi</div>`;
    } else if(g.kind==='practice') {
      const left=Math.max(1,Math.ceil(item.b-t));
      h=`<div class="prompt">${esc(item.meaning)}</div>${item.lang==='pause'?`<div class="count">${left}</div>`:''}`;
    } else if(last) {
      const q=ease((t-last.a)/.45);
      h=`<div class="bubble" style="opacity:${q};transform:translateX(${(1-q)*45}px)">${esc(last.text)}</div><div class="vi" style="opacity:${ease((t-last.a-1)/.4)}">${esc(last.meaning)}</div>`;
      if(item.lang==='vi' && item.meaning) h+=`<div class="note" style="opacity:${ease((t-item.a)/.45)}">${esc(item.meaning)}</div>`;
    } else h=`<div class="prompt">${esc(item.meaning)}</div>`;
    // Updating content does not replay the animation: transforms/opacity depend only on timestamps.
    node.content.innerHTML=h;
  });
}
VideoScene.define({duration, fps:30, width:1080, height:1920, render(t){render(t)}});
</script></body></html>
