// Shared timeline validation for the 166 scene and audio preset.
const icons=new Set(['plane','checkin','passport','hand','gate','clock','check','question']);
const kinds=new Set(['lesson','recap','practice','follow']);
const legacy={on:'recap',luyen:'practice',ket:'follow'};
export function timelineGroups(items) {
  if(!Array.isArray(items)||!items.length) throw new Error('Timeline phải là mảng không rỗng');
  const groups=[]; const completed=new Set(); let prev=0;
  items.forEach((x,i)=>{
    if(!x||typeof x!=='object'||!Number.isFinite(x.a)||!Number.isFinite(x.b)||x.b<=x.a||Math.abs(x.a-prev)>0.002) throw new Error(`Dòng ${i}: a/b phải liên tiếp, bắt đầu từ 0 và b > a`);
    if(typeof x.group!=='string'||!x.group.trim()||typeof x.label!=='string'||!x.label.trim()||!icons.has(x.icon)||!['vi','en','pause'].includes(x.lang)||typeof x.text!=='string'||typeof x.meaning!=='string') throw new Error(`Dòng ${i}: thiếu group, label, icon, lang, text hoặc meaning hợp lệ`);
    if(x.lang!=='pause'&&!x.text.trim()) throw new Error(`Dòng ${i}: thiếu text lời đọc`);
    let g=groups.at(-1);
    if(!g||g.id!==x.group){
      if(completed.has(x.group))throw new Error(`Dòng ${i}: group không được xuất hiện lại sau mục khác`);
      if(g)completed.add(g.id);
      const kind=x.kind||legacy[x.group]||'lesson';if(!kinds.has(kind))throw new Error(`Dòng ${i}: kind không hợp lệ`);
      g={id:x.group,label:x.label,icon:x.icon,kind,heading:x.heading||({recap:'Ba câu nên nhớ',follow:'Cùng mình học tiếp ở video sau nhé!'}[kind]||''),a:x.a,b:x.b,items:[]};groups.push(g);
    } else if(g.label!==x.label||g.icon!==x.icon||(x.kind&&x.kind!==g.kind)||(x.heading&&x.heading!==g.heading)) throw new Error(`Dòng ${i}: label/icon/kind/heading phải nhất quán trong group`);
    g.items.push({a:x.a,b:x.b,lang:x.lang,text:x.text,meaning:x.meaning});g.b=x.b;prev=x.b;
  });
  return groups;
}
