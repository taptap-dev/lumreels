
const slides=[{"start": 0, "end": 3, "label": "TIẾNG ANH THỰC TẾ", "role": "BÀI HỌC 01", "en": "Let’s order food!", "vi": "Tự tin gọi món bằng tiếng Anh", "tip": "Nghe mẫu, rồi thử nói theo nhé!", "say": "Let's order food.", "voice": "en-US-AriaNeural"}, {"start": 3, "end": 7, "label": "01 / BẮT ĐẦU GỌI MÓN", "role": "NHÂN VIÊN", "en": "Are you ready\nto order?", "vi": "Bạn đã sẵn sàng gọi món chưa?", "tip": "ready to order = sẵn sàng gọi món", "say": "Are you ready to order?", "voice": "en-US-AriaNeural"}, {"start": 7, "end": 13, "label": "02 / GỌI MÓN CHÍNH", "role": "BẠN", "en": "I’d like the\nchicken pasta,\nplease.", "vi": "Cho tôi món mì Ý gà nhé.", "tip": "I’d like = I would like · Tôi muốn gọi…", "say": "I'd like the chicken pasta, please.", "voice": "en-US-GuyNeural"}, {"start": 13, "end": 17, "label": "03 / GỌI ĐỒ UỐNG", "role": "NHÂN VIÊN", "en": "Anything\nto drink?", "vi": "Bạn có muốn uống gì không?", "tip": "to drink = để uống", "say": "Anything to drink?", "voice": "en-US-AriaNeural"}, {"start": 17, "end": 22, "label": "04 / TRẢ LỜI LỊCH SỰ", "role": "BẠN", "en": "A glass of water,\nplease.", "vi": "Cho tôi một ly nước nhé.", "tip": "Thêm please để lời đề nghị lịch sự hơn.", "say": "A glass of water, please.", "voice": "en-US-GuyNeural"}, {"start": 22, "end": 26, "label": "GHI NHỚ MẪU CÂU", "role": "CÔNG THỨC GỌI MÓN", "en": "I’d like + món ăn\n+ please.", "vi": "Tôi muốn gọi… / Cho tôi… nhé.", "tip": "Ví dụ · I’d like the soup, please.", "say": "I'd like the soup, please.", "voice": "en-US-GuyNeural"}, {"start": 26, "end": 30, "label": "ĐẾN LƯỢT BẠN", "role": "THỬ GỌI MÓN SÚP", "en": "I’d like\n________,\nplease.", "vi": "Bạn sẽ nói thế nào?", "tip": "Gợi ý · the soup = món súp", "say": "Your turn. Order the soup.", "voice": "en-US-AriaNeural"}];
const $=s=>document.querySelector(s), card=$('.card');
const segment=['BÀI HỌC 01','01 · BẮT ĐẦU','02 · GỌI MÓN','03 · ĐỒ UỐNG','04 · LỊCH SỰ','GHI NHỚ','ĐẾN LƯỢT BẠN'];
const cta=['Một tình huống. Dùng được ngay.','Nghe câu hỏi, rồi chuẩn bị trả lời.','Nghe xong, thử đọc lại câu này nhé!','Bạn muốn uống gì?','Thêm “please” để lịch sự hơn.','Đổi món ăn, giữ nguyên mẫu câu.','Thử nói: I’d like the soup, please.'];
let last=-1;
function sat(x){return Math.min(1,Math.max(0,x))}function ease(x){return 1-Math.pow(1-sat(x),3)}
VideoScene.define({duration:30,fps:30,width:1080,height:1920,
setup(){const c=document.createElement('canvas');c.width=512;c.height=512;const ctx=c.getContext('2d'),r=VideoScene.rng(1103);for(let j=0;j<19000;j++){ctx.fillStyle=j%3?'rgba(82,55,23,.07)':'rgba(255,255,255,.2)';ctx.fillRect(r()*512,r()*512,.7+r(),.7+r())}$('#grain').style.backgroundImage='url('+c.toDataURL()+')'},
render(t){
 const i=t>=30?6:Math.max(0,slides.findIndex(s=>t<s.end)),s=slides[i],local=t-s.start;
 if(i!==last){$('#section').textContent=segment[i];$('#role').textContent=s.role;$('#role').style.background=[1,3].includes(i)?'#2e8b7a':'#d9483b';$('#vi').textContent=s.vi;$('#count').textContent=String(i+1).padStart(2,'0')+' / 07';
 let text=s.en.replace(/
/g,'<br>');if([2,5,6].includes(i))text=text.replace('I’d like','<mark>I’d like</mark>').replace('please.','<mark>please.</mark>');$('#en').innerHTML=text;
 $('#tip').innerHTML=s.tip.replace('please','<strong>please</strong>').replace('I’d like','<strong>I’d like</strong>');$('#cta').textContent=cta[i];last=i;}
 const u=ease(local/.38);card.style.transform='translateY('+(-26*(1-u))+'px) rotate('+(-.8+3*(1-u))+'deg)';card.style.opacity=.15+.85*u;
 const mark=$('.check path');mark.style.strokeDashoffset=80*(1-ease((local-.3)/.3));
 $('#head').setAttribute('transform','rotate('+(Math.sin(t*1.2)*1.3)+' 520 200)');
 const talk=([0,1,3,6].includes(i)&&local>.15&&local<2.4);const customerTalk=[2,4,5].includes(i)&&local>.15&&local<3.1;
 $('#waiterHead').setAttribute('transform','rotate('+(talk?Math.sin(t*10)*1.1:0)+' 56 101)');
 $('#customerMouth').setAttribute('d',customerTalk&&Math.sin(t*17)>.2?'M507 181 Q522 205 537 181 Q522 191 507 181':'M506 184 Q520 196 535 182');
 const blink=Math.sin(t*1.73)>.994;$('#customerEyes').style.transformOrigin='520px 150px';$('#customerEyes').style.transform='scaleY('+(blink?.1:1)+')';
 const enter=ease(t/.55);$('.illustration').style.transform='translateY('+(65*(1-enter))+'px) scale('+(.92+.08*enter)+')';
 const pp=ease((t-7.2)/.45);$('#pasta').style.opacity=pp;$('#pasta').setAttribute('transform','translate(574 '+(405-34*(1-pp))+') scale('+(.6+.4*pp)+')');
 $('#handmenu').style.opacity=1-ease((t-7)/.3);
 const gp=ease((t-17.2)/.45);$('#glass').style.opacity=gp;$('#glass').setAttribute('transform','translate(741 '+(339-44*(1-gp))+') rotate('+(8*(1-gp))+')');
 const st=ease((t-22)/.19);$('#stamp').style.opacity=t>=22&&t<26?1:0;$('#stamp').style.transform='rotate(-9deg) scale('+(1.45-.45*st)+')';
 $('.cta').style.transform='translateX('+(-40*(1-ease(local/.4)))+'px) rotate(-1deg)';$('.progress div').style.transform='scaleX('+sat(t/30)+')';
}});
