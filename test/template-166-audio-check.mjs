import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { planCues, mixPreset, PRESET } from '../templates/scenes/166/audio.mjs';
import { readWav, writeWav } from '../engine/audio/dsp.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const base=JSON.parse(fs.readFileSync(path.join(root,'templates/scenes/166/example.json'),'utf8'));
assert.deepEqual(planCues(base).map(e=>[e.t,e.type]),[[6,'card'],[9,'card'],[12,'question'],[19,'answer'],[23,'follow']]);
// Changing durations must move cues with the visuals, including the delayed CTA.
const slower=base.map(x=>({...x,a:x.a*2,b:x.b*2}));
assert.deepEqual(planCues(slower).map(e=>[e.t,e.type]),[[12,'card'],[18,'card'],[24,'question'],[38,'answer'],[45,'follow']]);
const noSections=base.map(x=>({...x}));noSections[0].cue='none';assert.ok(!planCues(noSections).some(e=>e.t===0));
assert.throws(()=>planCues(base.map((x,i)=>i?x:{...x,cue:'whoosh'})),/cue/);
const {cue: initialCue,...lesson}=base[0];
const roles=[{...lesson,a:0,b:2,group:'first',cue:'section'}, {...lesson,a:2,b:4,group:'staff',label:'NHÂN VIÊN'}, {...lesson,a:4,b:6,group:'next',label:'BẠN'}, {...lesson,a:6,b:8,group:'chapter',cue:'section'}];
assert.deepEqual(planCues(roles).map(e=>e.t),[6]); // opening and dialogue switches are silent
const implicitIntro=roles.map(x=>({...x}));delete implicitIntro[0].cue;
assert.deepEqual(planCues(implicitIntro).map(e=>e.t),[6]);
const shortFollow=[{...base.at(-1),a:0,b:.5}];assert.deepEqual(planCues(shortFollow),[]);
const exercise=base.map(x=>({...x}));exercise[6].label='CÂU TRẢ LỜI';delete exercise[6].cue;assert.ok(planCues(exercise).some(e=>e.t===19&&e.type==='answer'));
// Real PCM mixing: preserve voice outside cues, no clipping, no rerun stacking.
const work=fs.mkdtempSync(path.join(root,'jobs','.test166-audio-'));
try {
 const source=path.join(work,'clean.wav'),out=path.join(work,'mix.wav'),sr=48000;
 const speech=Float32Array.from({length:sr*26},(_,i)=>.18*Math.sin(2*Math.PI*220*i/sr));writeWav(source,[speech],sr);
 const result=await mixPreset(base,source,out);
 const clean=readWav(source).chans[0],mixed=readWav(out).chans[0];assert.equal(clean.length,mixed.length);
 assert.ok(result.maxPeak<1);assert.equal(result.events.length,5);
 for(const e of result.events){assert.ok(e.duration<=.25);assert.ok(e.effectRms<e.nearbyVoiceRms);}
 const mask=new Uint8Array(clean.length);for(const e of result.events)mask.fill(1,Math.round(e.t*sr),Math.round(e.t*sr)+Math.ceil(e.duration*sr));
 let delta=0;for(let i=0;i<clean.length;i++)if(!mask[i])delta=Math.max(delta,Math.abs(clean[i]-mixed[i]));assert.ok(delta<=1/32768);
 await assert.rejects(mixPreset(base,source,out),/ghi đè/);
 await assert.rejects(mixPreset(base,source,source),/ghi đè/);
 assert.equal(JSON.parse(fs.readFileSync(out+'.cues.json')).preset,PRESET.id);
 console.log('166 audio: cue timing, dialogue exclusions, CTA delay, levels, clean voice and overwrite protection passed.');
}finally{fs.rmSync(work,{recursive:true,force:true});}
