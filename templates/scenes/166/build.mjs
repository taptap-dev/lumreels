#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
import { timelineGroups } from './timeline.mjs';
export { timelineGroups } from './timeline.mjs';
export function buildScene(items) {
  const groups=timelineGroups(items);
  const duration=Math.ceil(groups.at(-1).b*30)/30;
  // Escape '<' so a text field cannot terminate the inline script element.
  const data=JSON.stringify(groups).replace(/</g,'\\u003c').replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029');
  const shell=fs.readFileSync(path.join(here,'shell.html'),'utf8').replace('__DURATION__',String(duration));
  const timing=JSON.parse(fs.readFileSync(path.join(here,'audio-preset.json'),'utf8'));
  const script=fs.readFileSync(path.join(here,'scene.js'),'utf8').replace('__GROUPS__',()=>data).replace('__DURATION__',String(duration)).replace('__FOLLOW_DELAY__',String(timing.followDelay));
  return shell+script;
}
async function main() {
  const [input,output,...extra]=process.argv.slice(2);
  if(!input||!output||(extra.length && (extra.length!==2||extra[0]!=='--audio'))){console.error('Dùng: node templates/scenes/166/build.mjs <timeline.json> <scene/index.html> [--audio clean-voice.wav]');process.exitCode=2;return;}
  const items=JSON.parse(fs.readFileSync(input,'utf8'));
  const html=buildScene(items);
  if(fs.existsSync(output))throw new Error(`Tệp đầu ra đã tồn tại: ${output}`);
  if(extra.length) {
    const { mixPreset }=await import('./audio.mjs');
    const audioOut=path.join(path.dirname(output),'audio-166.wav');
    await mixPreset(items,extra[1],audioOut);
    console.log(`Âm thanh preset 166: ${audioOut}. Render với --audio đường-dẫn-này.`);
  }
  fs.mkdirSync(path.dirname(output),{recursive:true});fs.writeFileSync(output,html,{flag:'wx'});console.log(`Đã tạo ${output}`);
}
if(process.argv[1] && path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  try { await main(); } catch(e) { console.error(e.message);process.exitCode=1; }
}
