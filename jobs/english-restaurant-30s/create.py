import json,pathlib
p=pathlib.Path(__file__).parent
slides=[
 dict(start=0,end=3,label='TIẾNG ANH THỰC TẾ',role='BÀI HỌC 01',en='Order food.\nWith confidence.',vi='Tự tin gọi món tại nhà hàng',tip='Nghe câu mẫu • Hiểu nghĩa • Nói theo',say="Let's order food.",voice='en-US-AriaNeural'),
 dict(start=3,end=7,label='01 / BẮT ĐẦU GỌI MÓN',role='NHÂN VIÊN',en='Are you ready\nto order?',vi='Bạn đã sẵn sàng gọi món chưa?',tip='ready to order = sẵn sàng gọi món',say='Are you ready to order?',voice='en-US-AriaNeural'),
 dict(start=7,end=13,label='02 / GỌI MÓN CHÍNH',role='BẠN',en="I’d like the\nchicken pasta,\nplease.",vi='Cho tôi món mì Ý gà nhé.',tip='I’d like = I would like · Tôi muốn gọi…',say="I'd like the chicken pasta, please.",voice='en-US-GuyNeural'),
 dict(start=13,end=17,label='03 / GỌI ĐỒ UỐNG',role='NHÂN VIÊN',en='Anything\nto drink?',vi='Bạn có muốn uống gì không?',tip='to drink = để uống',say='Anything to drink?',voice='en-US-AriaNeural'),
 dict(start=17,end=22,label='04 / TRẢ LỜI LỊCH SỰ',role='BẠN',en='A glass of water,\nplease.',vi='Cho tôi một ly nước nhé.',tip='Thêm please để lời đề nghị lịch sự hơn.',say='A glass of water, please.',voice='en-US-GuyNeural'),
 dict(start=22,end=26,label='GHI NHỚ MẪU CÂU',role='CÔNG THỨC GỌI MÓN',en='I’d like\n+ món ăn\n+ please.',vi='Tôi muốn gọi… / Cho tôi… nhé.',tip='Ví dụ · I’d like the soup, please.',say="I'd like the soup, please.",voice='en-US-GuyNeural'),
 dict(start=26,end=30,label='ĐẾN LƯỢT BẠN',role='THỬ GỌI MÓN SÚP',en='I’d like\n________,\nplease.',vi='Bạn sẽ nói thế nào?',tip='Gợi ý · the soup = món súp',say='Your turn. Order the soup.',voice='en-US-AriaNeural')]
(p/'lesson.json').write_text(json.dumps(slides,ensure_ascii=False,indent=2))
html='''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<link rel="stylesheet" href="./lib/fonts/fonts.css"><script src="./lib/vendor/gsap.min.js"></script><script src="./lib/runtime/scene.js"></script>
<style>
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;background:#f5f1e8;color:#152e2b;font-family:'Be Vietnam Pro',sans-serif}#root{width:1080px;height:1920px;position:relative;overflow:hidden}
header{position:absolute;top:136px;left:88px;right:100px;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:600;letter-spacing:3px}.brand{display:flex;align-items:center;gap:14px}.dot{width:16px;height:16px;background:#2d705a;border-radius:50%}.time{letter-spacing:0;font-size:29px;color:#53665c}.heading{position:absolute;top:245px;left:88px;right:100px}h1{font-size:76px;line-height:1.18;letter-spacing:-3px;margin:0 0 20px;font-weight:800}.sub{font-size:35px;line-height:1.5;color:#53665c}.rule{height:2px;background:#d7d8cb;margin-top:44px;width:100%}.card{position:absolute;top:560px;left:80px;width:900px;min-height:700px;border-radius:32px;padding:52px 52px 58px;background:#fffefa;border:2px solid #e5e4d8}.label{font-size:28px;font-weight:600;letter-spacing:2px;color:#587065}.role{margin-top:32px;display:inline-block;background:#e3ece3;color:#20533f;border-radius:10px;padding:12px 20px;font-size:28px;font-weight:700;letter-spacing:1px}.en{font-size:72px;line-height:1.28;letter-spacing:-1.8px;font-weight:700;margin-top:36px;white-space:pre-line}.vi{font-size:35px;line-height:1.55;color:#5b6861;margin-top:35px;padding-top:26px;border-top:2px solid #e4e7dc}.note{position:absolute;top:1400px;left:88px;right:112px}.note-label{font-size:28px;letter-spacing:2px;font-weight:700;color:#367157;margin-bottom:18px}.tip{font-size:34px;line-height:1.6}.footer{position:absolute;left:88px;right:112px;top:1670px}.track{height:6px;background:#dce0d3;border-radius:4px;overflow:hidden}.fill{height:6px;width:100%;transform-origin:left;background:#347159}.bottom{display:flex;justify-content:space-between;margin-top:22px;font-size:28px;color:#5a6d60}.steps{display:flex;gap:10px;position:absolute;right:0;top:-35px}.step{width:24px;height:5px;background:#dce0d3}.step.on{background:#347159}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="30" data-fps="30" data-width="1080" data-height="1920">
<header><div class="brand"><i class="dot"></i> EVERYDAY ENGLISH</div><div class="time">30 GIÂY</div></header>
<div class="heading"><h1>Gọi món<br>tại nhà hàng.</h1><div class="sub">Một tình huống. Dùng được ngay.</div><div class="rule"></div></div>
<div class="card"><div class="label" id="label"></div><div class="role" id="role"></div><div class="en" id="en"></div><div class="vi" id="vi"></div></div>
<div class="note"><div class="note-label" id="note-label">NHỚ NHANH</div><div class="tip" id="tip"></div></div>
<div class="footer"><div class="steps">'''+''.join('<div class="step"></div>' for _ in slides)+'''</div><div class="track"><div class="fill"></div></div><div class="bottom"><span>NGHE · HIỂU · NÓI THEO</span><span id="counter"></span></div></div>
</div><script>
const slides=SLIDES;
const el={};['label','role','en','vi','tip','counter','note-label'].forEach(k=>el[k]=document.getElementById(k));const card=document.querySelector('.card');
VideoScene.define({duration:30,fps:30,width:1080,height:1920,render(t){
 const i=Math.max(0,slides.findIndex(s=>t<s.end));const s=slides[i];
 ['label','role','en','vi','tip'].forEach(k=>el[k].textContent=s[k]);el.counter.textContent=String(i+1).padStart(2,'0')+' / 07';
 el['note-label'].textContent=i===6?'NÓI THÀNH TIẾNG':i===0?'CÁCH HỌC':'NHỚ NHANH';
 document.querySelectorAll('.step').forEach((e,k)=>e.classList.toggle('on',k<=i));
 const u=Math.min(1,Math.max(0,(t-s.start)/.28));card.style.opacity=.3+.7*u;card.style.transform='translateY('+((1-u)*18)+'px)';
 document.querySelector('.fill').style.transform='scaleX('+Math.min(1,t/30)+')';
}});
</script></body></html>'''.replace('SLIDES',json.dumps(slides,ensure_ascii=False))
(p/'scene/index.html').write_text(html)
