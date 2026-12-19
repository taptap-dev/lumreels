#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
const icons=new Set(['plane','checkin','passport','hand','gate','clock','check','question']);
const kinds=new Set(['lesson','recap','practice','follow']);
const legacy={on:'recap',luyen:'practice',ket:'follow'};
export function buildScene(items) {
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
  const duration=Math.ceil(prev*30)/30;
  // Escape '<' so a text field cannot terminate the inline script element.
  const data=JSON.stringify(groups).replace(/</g,'\\u003c').replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029');
  const shell=fs.readFileSync(path.join(here,'shell.html'),'utf8').replace('__DURATION__',String(duration));
  const script=fs.readFileSync(path.join(here,'scene.js'),'utf8').replace('__GROUPS__',()=>data).replace('__DURATION__',String(duration));
  return shell+script;
}
function main() {
  const [input,output,...extra]=process.argv.slice(2);
  if(!input||!output||extra.length){console.error('Dùng: node templates/scenes/166/build.mjs <timeline.json> <scene/index.html>');process.exitCode=2;return;}
  const html=buildScene(JSON.parse(fs.readFileSync(input,'utf8')));
  if(fs.existsSync(output))throw new Error(`Tệp đầu ra đã tồn tại: ${output}`);
  fs.mkdirSync(path.dirname(output),{recursive:true});fs.writeFileSync(output,html,{flag:'wx'});console.log(`Đã tạo ${output}`);
}
if(process.argv[1] && path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  try { main(); } catch(e) { console.error(e.message);process.exitCode=1; }
}
