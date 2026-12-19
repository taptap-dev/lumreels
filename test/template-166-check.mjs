import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import puppeteer from 'puppeteer-core';
import { buildScene } from '../templates/scenes/166/build.mjs';
const timeline=JSON.parse(fs.readFileSync('templates/scenes/166/example.json','utf8'));
const html=buildScene(timeline);
assert.match(html,/data-duration="26"/);
assert.throws(()=>buildScene([{...timeline[0],a:1}]),/liên tiếp/);
assert.throws(()=>buildScene([{...timeline[0],icon:'bad'}]),/hợp lệ/);
const inj=buildScene([{...timeline[0],text:'</script><script>alert(1)</script>'}]);
assert.ok(!inj.includes('</script><script>alert(1)'));
const inline=html.replace('<link rel="stylesheet" href="./lib/fonts/fonts.css">','').replace('<script src="./lib/vendor/gsap.min.js"></script>',()=>`<script>${fs.readFileSync('engine/vendor/gsap.min.js','utf8')}</script>`).replace('<script src="./lib/runtime/scene.js"></script>',()=>`<script>${fs.readFileSync('engine/runtime/scene.js','utf8').replaceAll('</script','<\\/script')}</script>`);
const browser=await puppeteer.launch({executablePath:process.env.HYPERFRAMES_BROWSER_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try {
 const page=await browser.newPage(); page.on('pageerror',e=>console.error('PAGE:',e.message)); await page.setContent(inline); await page.evaluate(()=>window.__scene.ready);
 const inspect=async(t)=>page.evaluate(async(t)=>{await window.__scene.seek(t);const g=[...document.querySelectorAll('.lesson-group')].find(e=>e.style.display==='block');return {title:g.querySelector('.step').textContent,icon:g.querySelector('.icon').style.transform,bubble:g.querySelector('.bubble')?.textContent,bubbleTransform:g.querySelector('.bubble')?.style.transform,note:g.querySelector('.note')?.textContent,rows:[...g.querySelectorAll('.row')].map(x=>({text:x.textContent,transform:x.style.transform,opacity:x.style.opacity})),count:g.querySelector('.count')?.textContent}},t);
 const before=await inspect(2.9), after=await inspect(3.6);
 assert.equal(before.title,after.title);assert.equal(before.icon,after.icon);assert.equal(before.bubble,after.bubble);assert.equal(before.bubbleTransform,after.bubbleTransform);assert.equal(after.note,'station = nhà ga');
 const first=await inspect(8.9),second=await inspect(9.6);assert.equal(first.rows.length,1);assert.equal(second.rows.length,2);assert.deepEqual(first.rows[0],second.rows[0]);
 const countdown=await inspect(15.1);assert.equal(countdown.count,'4');const end=await inspect(18.1);assert.equal(end.count,'1');
 assert.deepEqual(await inspect(3.6),after); // seeking backwards must reproduce the same state
 console.log('Template 166: thời gian, seek, thành phần ổn định và kiểm tra đầu vào đều đạt.');
} finally {await browser.close();}
