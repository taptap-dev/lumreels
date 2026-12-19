// Preset riêng 166; không được import vào mixer chung của các template khác.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import { timelineGroups } from './timeline.mjs';
import { readWav, writeWav } from '../../../engine/audio/dsp.mjs';
import { run } from '../../../engine/lib.mjs';
const here=path.dirname(fileURLToPath(import.meta.url));
export const PRESET=JSON.parse(fs.readFileSync(path.join(here,'audio-preset.json'),'utf8'));
const SR=48000;
const cueTypes={section:'section',question:'question',answer:'answer',none:null};
const labelKey=s=>s.normalize('NFC').trim().toLocaleUpperCase('vi');

export function planCues(items) {
  const groups=timelineGroups(items), events=[];
  for(const x of items) if(x.cue!==undefined&&!Object.hasOwn(cueTypes,x.cue)) throw new Error(`cue không hợp lệ: ${x.cue}`);
  // Opening the video is not a section change, even with a legacy section cue.
  const add=(t,type,group)=>{if(t===0&&type==='section')return;events.push({t,type,group});};
  groups.forEach((g,i)=>{
    const raw=items.find(x=>x.group===g.id), explicit=raw.cue;
    // A section cue belongs to a visual group boundary, never to a new speaker alone.
    for(const x of items.filter(x=>x.group===g.id).slice(1)) if(x.cue!==undefined)throw new Error('Đặt cue ở dòng đầu group');
    if(explicit==='none')return;
    if(g.kind==='follow') {
      if(g.a+PRESET.followDelay<g.b)add(g.a+PRESET.followDelay,'follow',g.id);
    } else if(g.kind==='recap') {
      for(const x of g.items) if(x.lang==='en')add(x.a,'card',g.id);
    } else if(g.kind==='practice') {
      // One cue when the question/prompt appears, not on every countdown tick.
      add(g.a,'question',g.id);
    } else if(explicit!==undefined) add(g.a,cueTypes[explicit],g.id);
    else if(labelKey(g.label)==='ĐÁP ÁN'||(groups[i-1]?.kind==='practice'&&groups[i-1].items.at(-1).lang==='pause'))add(g.a,'answer',g.id);
    else if(labelKey(g.label)==='LUYỆN TẬP')add(g.a,'question',g.id);
    else if(labelKey(g.label)==='ÔN TẬP')add(g.a,'section',g.id);
  });
  return events.sort((a,b)=>a.t-b.t);
}

function tone(freq,dur) {
  const n=Math.round(SR*dur),x=new Float32Array(n),fade=Math.round(.015*SR);
  for(let i=0;i<n;i++){const t=i/SR;x[i]=Math.sin(2*Math.PI*freq*t)*(1-Math.exp(-t/.002))*Math.exp(-t/(dur/3))*(i>=n-fade?(n-1-i)/(fade-1):1);}
  return x;
}
function effect(type,button) {
  if(type==='section')return Float32Array.from(button);
  if(type==='card')return tone(740,.075);
  if(type==='question')return Float32Array.from({length:Math.round(.16*SR)},(_,i)=>{const t=i/SR;return Math.sin(2*Math.PI*(520*t+900*t*t))*Math.sin(Math.PI*t/.16)**2*Math.exp(-t/.09);});
  if(type==='answer'){const a=tone(1046.5,.22),b=tone(1568,.22);return a.map((v,i)=>v+.24*b[i]);}
  const a=tone(1174.7,.24),b=tone(1568,.15),off=Math.round(.075*SR);for(let i=0;i<b.length;i++)a[i+off]+=.75*b[i];return a;
}
const peak=x=>x.reduce((v,n)=>Math.max(v,Math.abs(n)),0);
const rms=x=>Math.sqrt(x.reduce((v,n)=>v+n*n,0)/Math.max(1,x.length));
async function ff(args){const r=await run('ffmpeg',['-nostdin','-v','error',...args]);if(r.code)throw new Error(r.out.slice(-1000));}
async function loadButton(work) {
  const cache=path.join(here,'.audio-cache');fs.mkdirSync(cache,{recursive:true});
  const mp3=path.join(cache,'button-3.mp3');
  if(!fs.existsSync(mp3)) {
    const download=path.join(work,'button.mp3');
    const r=await run('curl',['--fail','--location','--max-time','30',PRESET.buttonSource,'-o',download]);
    if(r.code)throw new Error('Không tải được Button 3: '+r.out.slice(-500));
    if(createHash('sha256').update(fs.readFileSync(download)).digest('hex')!==PRESET.buttonSha256)throw new Error('Button 3 khác mẫu đã duyệt');
    fs.copyFileSync(download,mp3,fs.constants.COPYFILE_EXCL);
  }
  if(createHash('sha256').update(fs.readFileSync(mp3)).digest('hex')!==PRESET.buttonSha256)throw new Error('Cache Button 3 khác mẫu đã duyệt');
  const wav=path.join(work,'button.wav');await ff(['-i',mp3,'-ar',String(SR),'-ac','1','-c:a','pcm_s16le',wav]);
  let x=readWav(wav).chans[0];const threshold=peak(x)*.01;
  let a=0,b=x.length-1;while(a<b&&Math.abs(x[a])<=threshold)a++;while(b>a&&Math.abs(x[b])<=threshold)b--;
  x=x.slice(Math.max(0,a-Math.round(.003*SR)),Math.min(x.length,b+Math.round(.025*SR)));
  const fade=Math.round(.004*SR);for(let i=0;i<fade;i++){x[i]*=i/(fade-1);x[x.length-1-i]*=i/(fade-1);}return x;
}

export async function mixPreset(items,voiceFile,outFile) {
  const events=planCues(items),duration=Math.ceil(items.at(-1).b*30)/30;
  voiceFile=path.resolve(voiceFile);outFile=path.resolve(outFile);
  const manifest=outFile+'.cues.json';
  if(voiceFile===outFile||fs.existsSync(outFile)||fs.existsSync(manifest))throw new Error('Không ghi đè file audio/manifest đã có; chọn đầu ra mới');
  fs.mkdirSync(path.dirname(outFile),{recursive:true});const work=fs.mkdtempSync(path.join(path.dirname(outFile),'.audio166-'));
  try {
    const info=await run('ffprobe',['-v','error','-select_streams','a:0','-show_entries','stream=channels','-of','json',voiceFile]);
    if(info.code)throw new Error('Không đọc được audio sạch: '+info.out.slice(-300));
    const channels=JSON.parse(info.out).streams?.[0]?.channels;
    if(![1,2].includes(channels))throw new Error('Audio sạch phải mono hoặc stereo');
    // ffmpeg's default mono->stereo matrix attenuates by 3 dB; duplicate explicitly.
    const clean=path.join(work,'clean.wav');await ff(['-i',voiceFile,...(channels===1?['-af','pan=stereo|c0=c0|c1=c0']:[]),'-ar',String(SR),'-ac','2','-c:a','pcm_s16le',clean]);
    const voice=readWav(clean).chans, n=Math.round(duration*SR);
    if(voice[0].length/SR<items.at(-1).b-.05)throw new Error('Lời đọc ngắn hơn timeline; cần căn lại timeline/audio sạch');
    const mono=voice[0].map((v,i)=>(v+voice[1][i])/2),out=voice.map(x=>{const y=new Float32Array(n);y.set(x.subarray(0,n));return y;});
    const button=events.some(e=>e.type==='section')?await loadButton(work):null;
    for(const e of events) {
      const x=effect(e.type,button),a=Math.round(e.t*SR),levels=[];
      for(let i=Math.max(0,a-SR);i<Math.min(mono.length,a+3*SR)-960;i+=960){const r=rms(mono.subarray(i,i+960));if(r>.025)levels.push(r);}
      levels.sort((a,b)=>a-b);const ref=levels.length?levels[Math.floor(levels.length/2)]:.1;
      const gain=Math.min(Math.min(PRESET.maxEffectRms,ref*PRESET.voiceRmsRatio)/Math.max(rms(x),1e-9),PRESET.maxEffectPeak/Math.max(peak(x),1e-9));
      for(let i=0;i<x.length&&a+i<n;i++)for(const c of out)c[a+i]+=x[i]*gain;
      Object.assign(e,{duration:x.length/SR,gain,nearbyVoiceRms:ref,effectRms:rms(x)*gain});
    }
    const maxPeak=Math.max(...out.map(peak));if(maxPeak>=.99)throw new Error('Mix có nguy cơ clipping; kiểm tra âm lượng lời sạch');
    const mixed=path.join(work,'mixed.wav');writeWav(mixed,out,SR);
    fs.copyFileSync(mixed,outFile,fs.constants.COPYFILE_EXCL);
    fs.writeFileSync(manifest,JSON.stringify({preset:PRESET.id,source:voiceFile,duration,maxPeak,events},null,2)+'\n',{flag:'wx'});
    return {file:outFile,events,duration,maxPeak};
  } finally {fs.rmSync(work,{recursive:true,force:true});}
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  try {const [timeline,voice,out,...extra]=process.argv.slice(2);if(!timeline||!voice||!out||extra.length)throw new Error('Dùng: node templates/scenes/166/audio.mjs timeline.json clean-voice.wav output.wav');
    const result=await mixPreset(JSON.parse(fs.readFileSync(timeline,'utf8')),voice,out);console.log(`Preset ${PRESET.id}: ${result.events.length} hiệu ứng, ${result.file}`);
  }catch(e){console.error(e.message);process.exitCode=1;}
}
