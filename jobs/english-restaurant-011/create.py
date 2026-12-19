from pathlib import Path
import json
p=Path(__file__).parent
slides=json.loads((p.parent/'english-restaurant-30s/lesson.json').read_text())
slides[0]['en']='Let’s order food!'
slides[0]['vi']='Tự tin gọi món bằng tiếng Anh'
slides[0]['tip']='Nghe mẫu, rồi thử nói theo nhé!'
slides[5]['en']='I’d like + món ăn\n+ please.'
html=r'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=1080,height=1920">
<link rel="stylesheet" href="./lib/fonts/fonts.css"><script src="./lib/vendor/gsap.min.js"></script><script src="./lib/runtime/scene.js"></script>
<style>
*{box-sizing:border-box}body,html{margin:0;width:1080px;height:1920px;font-family:'Be Vietnam Pro',sans-serif;color:#26315c;background:#f3ecdd}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:repeating-linear-gradient(0deg,transparent 0px,transparent 55px,#cdd5dc 56px,transparent 58px)}
.margin{position:absolute;left:107px;top:0;bottom:0;width:3px;background:#e59a9a}.holes{position:absolute;left:32px;top:35px;height:1830px;display:flex;flex-direction:column;justify-content:space-around}.holes i{display:block;width:24px;height:24px;border-radius:50%;background:#d9ceba;box-shadow:inset 2px 3px 3px #b8ad9a}
.papergrain{position:absolute;inset:0;pointer-events:none;z-index:30;opacity:.55}.header{position:absolute;left:140px;top:122px;width:810px;height:255px;transform:rotate(-1.5deg);background:#26315c;box-shadow:5px 8px 0 #c8bea9;text-align:center;padding-top:30px;clip-path:polygon(0 1%,16% 0,33% 1%,50% 0,66% 1%,82% 0,99% 1%,100% 22%,99.5% 43%,100% 67%,99.5% 98%,75% 100%,52% 99%,30% 100%,0 99%)}.eyebrow{font-size:28px;color:#e8b83a;font-weight:700;letter-spacing:3px;margin-bottom:12px}.header h1{font-family:'Playfair Display',serif;font-weight:900;font-size:75px;line-height:1.14;color:#f3ecdd;margin:0}.header h1 span{font-size:51px;display:block;margin-top:5px;letter-spacing:1px}.tape{position:absolute;width:145px;height:47px;opacity:.83;background:#e8a3c0;clip-path:polygon(0 6%,7% 0,13% 8%,20% 1%,28% 7%,36% 0,44% 6%,51% 0,60% 6%,69% 0,79% 7%,90% 0,100% 5%,98% 97%,89% 92%,81% 100%,72% 94%,61% 100%,51% 92%,42% 100%,31% 95%,20% 100%,9% 93%,0 100%)}.tape.h1{left:95px;top:120px;transform:rotate(-32deg)}.tape.h2{left:868px;top:133px;background:#e3b94a;transform:rotate(31deg)}
.pill{position:absolute;top:407px;left:157px;font-size:28px;letter-spacing:1px;font-weight:700}.count{position:absolute;right:132px;top:403px;font-family:'Be Vietnam Pro',sans-serif;font-size:30px;font-weight:600;transform:rotate(5deg);border-bottom:3px solid #d9483b}
.card{position:absolute;left:150px;top:470px;width:800px;height:493px;background:#fcf8ed;box-shadow:6px 8px 0 #cec3ae;transform-origin:50% 15%;padding:30px 38px;border:1px solid #e2d9c5}.card:before{content:'';position:absolute;right:30px;top:-16px;width:110px;height:33px;background:#83b3a2;opacity:.8;transform:rotate(9deg);clip-path:polygon(0 8%,18% 0,28% 10%,45% 0,60% 9%,74% 0,100% 5%,100% 100%,0 95%)}.role{display:inline-block;background:#2e8b7a;color:#fff7e6;padding:9px 16px;font-size:28px;letter-spacing:1px;font-weight:700;transform:rotate(-1deg)}.english{font-size:65px;font-weight:700;line-height:1.22;white-space:pre-line;letter-spacing:-1.4px;margin-top:27px;position:relative;z-index:1}.english mark{background:linear-gradient(transparent 56%,#f2d667 56%,#f2d667 91%,transparent 91%);color:inherit;padding:0 3px}.translation{font-size:34px;line-height:1.5;margin-top:22px;color:#5f5d61}.check{position:absolute;left:-24px;top:38px;width:36px;height:36px;background:#fcf8ed;border:3px solid #26315c;transform:rotate(-7deg)}.check svg{position:absolute;inset:-8px;width:50px;height:50px;stroke:#d9483b;stroke-width:5;fill:none;stroke-dasharray:80;stroke-dashoffset:80}
.tip{position:absolute;left:160px;top:1004px;width:780px;font-family:'Patrick Hand',sans-serif;font-size:39px;line-height:1.3;transform:rotate(-1.5deg);text-align:center}.tip strong{color:#d9483b;font-weight:400}.scribble{position:absolute;left:865px;top:1102px;width:70px;height:70px;transform:rotate(10deg)}
.illustration{position:absolute;left:0;top:1110px;width:1080px;height:600px;transform-origin:50% 100%}.illustration svg{width:100%;height:100%;overflow:visible}.cut{stroke:#f9f2e2;stroke-width:10;stroke-linejoin:round;paint-order:stroke fill}.line{fill:none;stroke:#26315c;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}.sticker-label{font-family:'Patrick Hand',sans-serif;font-size:31px;fill:#26315c}.ink{stroke:#26315c;stroke-width:3;stroke-linecap:round;fill:none}.stamp{position:absolute;left:590px;top:1540px;border:5px solid #d9483b;padding:10px 18px;color:#d9483b;font-family:'Playfair Display',serif;font-size:38px;font-weight:900;transform:rotate(-9deg);outline:2px solid #d9483b;outline-offset:5px;background:#f3ecdd}
.cta{position:absolute;left:160px;top:1736px;width:780px;min-height:91px;background:#e3b94a;text-align:center;font-family:'Patrick Hand',sans-serif;font-size:40px;line-height:1.2;padding:20px 15px;transform:rotate(-1deg);box-shadow:4px 5px 0 #cbbd9a}.pin{position:absolute;right:35px;top:-11px;width:22px;height:22px;background:#d9483b;border-radius:50%;box-shadow:2px 3px 0 #ac3b33}.progress{position:absolute;left:155px;right:133px;top:1860px;height:5px;background:#ded4be}.progress div{height:5px;background:#2e8b7a;transform-origin:left}.decor{position:absolute;color:#d9483b;font-family:'Patrick Hand',sans-serif;font-size:51px}.tiny-star{position:absolute;width:22px;height:22px;background:#e3b94a;clip-path:polygon(50% 0,62% 35%,100% 38%,70% 62%,80% 100%,50% 77%,17% 100%,28% 62%,0 38%,37% 35%)}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="30" data-fps="30" data-width="1080" data-height="1920">
<div class="margin"></div><div class="holes">HOLES</div>
<div class="header"><div class="eyebrow">TIẾNG ANH THỰC TẾ</div><h1>GỌI MÓN<span>TẠI NHÀ HÀNG</span></h1></div><div class="tape h1"></div><div class="tape h2"></div>
<div class="pill" id="section"></div><div class="count" id="count"></div>
<div class="card"><div class="check"><svg viewBox="0 0 50 50"><path d="M9 27 L21 39 L44 9"/></svg></div><div class="role" id="role"></div><div class="english" id="en"></div><div class="translation" id="vi"></div></div>
<div class="tip" id="tip"></div><svg class="scribble" viewBox="0 0 100 100"><path d="M15 3 Q90 10 50 75 M32 55 L50 78 L73 57" fill="none" stroke="#d9483b" stroke-width="4" stroke-linecap="round"/></svg>
<div class="illustration"><svg viewBox="0 0 1080 650">
<!-- a quiet restaurant, built from cut paper -->
<path d="M158 200 L157 38 L321 32 L326 208 Z" fill="#d5b884" class="cut"/><path d="M175 184 L173 52 L308 49 L310 183Z" fill="#b4ccbb"/><path d="M241 49 V183 M173 112 H309" stroke="#f9f2e2" stroke-width="9"/>
<path d="M149 211 H337" stroke="#d79b47" stroke-width="16"/>
<!-- menu pinned to the wall -->
<g id="wallmenu" transform="translate(755 20) rotate(5)"><path d="M0 0 L173 3 L168 205 L4 202Z" fill="#fff7e5" class="cut"/><path d="M-7 205 H177" stroke="#ccbd9e" stroke-width="5"/><rect x="48" y="-10" width="80" height="25" fill="#e8a3c0" opacity=".8"/><text x="86" y="50" text-anchor="middle" font-family="Playfair Display" font-weight="700" font-size="32" fill="#26315c">MENU</text><path d="M30 74 H145 M30 147 H143 M30 170 H122" class="ink"/><text x="85" y="119" text-anchor="middle" class="sticker-label" font-size="28">pasta · soup</text></g>
<!-- chair -->
<path d="M446 247 Q511 226 575 252 L584 492 L436 493Z" fill="#2e8b7a" class="cut"/><path d="M458 477 L450 607 M568 478 L581 607" stroke="#2e8b7a" stroke-width="20"/>
<!-- customer -->
<g id="customer">
 <path d="M477 448 L481 581 L519 584 L532 447Z" fill="#2b3566" class="cut"/><path d="M530 453 L551 581 L587 577 L578 441Z" fill="#2b3566" class="cut"/>
 <path d="M477 573 Q495 568 522 580 L525 602 L464 603 Q459 583 477 573Z" fill="#f29bb0" class="cut"/><path d="M551 574 Q575 563 592 577 L604 598 L544 602Z" fill="#f29bb0" class="cut"/>
 <path d="M463 243 Q514 225 566 244 L588 430 Q529 450 451 430Z" fill="#d9483b" class="cut"/><path d="M484 255 L490 426 M550 254 L557 424" stroke="#b63836" stroke-width="3" opacity=".4"/>
 <path d="M470 258 Q441 273 411 324 L447 347 L486 295" fill="#d9483b" class="cut"/>
 <path d="M560 258 Q592 270 619 326 L584 343 L545 299" fill="#d9483b" class="cut"/>
 <path d="M411 324 Q435 324 468 345 L483 324 Q496 317 501 330 L499 352 Q492 374 468 367 L414 347Z" fill="#eab78f" class="cut"/>
 <path d="M616 325 Q595 325 568 347 L552 325 Q537 318 534 334 L539 356 Q548 373 573 365 L619 348Z" fill="#eab78f" class="cut"/>
 <g id="head">
 <path d="M461 117 Q432 48 486 48 Q518 -3 555 48 Q601 58 577 132 L579 207 Q525 240 457 210Z" fill="#1e2238" class="cut"/>
 <ellipse cx="520" cy="36" rx="36" ry="30" fill="#1e2238" class="cut"/>
 <path d="M473 103 Q524 77 567 104 L562 180 Q546 219 517 215 Q480 210 474 170Z" fill="#edbc95" class="cut"/>
 <path d="M466 120 Q471 62 527 68 Q571 72 575 120 Q553 113 541 89 Q507 120 466 120Z" fill="#1e2238"/>
 <ellipse cx="484" cy="165" rx="13" ry="7" fill="#e99486" opacity=".8"/><ellipse cx="552" cy="165" rx="13" ry="7" fill="#e99486" opacity=".8"/>
 <g id="customerEyes"><path d="M491 144 L491 153 M545 144 L545 153" stroke="#26315c" stroke-width="6" stroke-linecap="round"/></g>
 <path d="M513 157 L509 169 L519 169" fill="none" stroke="#cf9270" stroke-width="3"/>
 <path id="customerMouth" d="M506 184 Q520 196 535 182" class="ink"/>
 </g>
</g>
<!-- friendly waiter, no distracting walking loops -->
<g id="waiter" transform="translate(140 244)">
 <path d="M8 238 L14 336 L40 336 L52 233 M66 234 L75 337 L101 337 L107 235" fill="#26315c" class="cut"/>
 <path d="M7 327 L42 327 L45 352 L-3 352Z M75 327 L104 327 L115 352 L73 352Z" fill="#26315c"/>
 <path d="M8 100 Q49 84 96 105 L115 240 L-1 241Z" fill="#fff8e8" class="cut"/>
 <path d="M23 119 L82 119 L100 244 L4 244Z" fill="#2e8b7a" class="cut"/>
 <path d="M45 112 L55 124 L63 111 L55 103Z" fill="#d9483b"/>
 <path d="M92 119 Q113 139 131 160 L166 150 L176 165 L137 187 Q121 191 109 180 L81 155Z" fill="#e6b58a" class="cut"/>
 <path d="M13 117 Q-17 143 -17 196 L5 203 L23 145" fill="#fff8e8" class="cut"/>
 <path d="M-16 194 L5 196 L3 215 Q-9 228 -18 214Z" fill="#e6b58a" class="cut"/>
 <path d="M118 145 L208 143" stroke="#26315c" stroke-width="8" stroke-linecap="round"/>
 <path d="M134 137 Q140 109 164 107 Q190 107 196 137Z" fill="#e3b94a" class="cut"/><circle cx="165" cy="103" r="6" fill="#26315c"/>
 <g id="waiterHead">
 <path d="M12 19 Q58 -4 96 23 L94 74 Q83 110 58 109 Q25 105 17 76Z" fill="#e6b58a" class="cut"/>
 <path d="M9 43 Q-1 1 48 -2 Q109 -15 102 45 L84 37 L71 18 Q47 42 9 43Z" fill="#26315c" class="cut"/>
 <g id="waiterEyes"><path d="M37 57 L37 64 M77 57 L77 64" stroke="#26315c" stroke-width="5" stroke-linecap="round"/></g>
 <path d="M45 83 Q57 95 73 80" class="ink"/>
 </g>
</g>
<!-- the wooden restaurant table -->
<path d="M348 451 L345 622 M753 452 L773 622" stroke="#bd7c38" stroke-width="25"/>
<path d="M310 401 L798 402 L829 449 L293 449Z" fill="#d79b47" class="cut"/><path d="M303 449 H816 V470 H303Z" fill="#c58a40"/>
<path d="M350 424 H760 M401 438 H713" stroke="#b77a36" stroke-width="3" opacity=".6"/>
<!-- menu in customer's hands -->
<g id="handmenu"><path d="M470 321 L528 340 L582 320 L576 407 L526 422 L474 406Z" fill="#f9efce" class="cut"/><path d="M528 340 L526 418 M485 354 L514 363 M485 374 L513 383 M540 360 L566 351 M540 380 L563 371" stroke="#26315c" stroke-width="3"/></g>
<!-- pasta plate -->
<g id="pasta" transform="translate(574 405)"><ellipse cx="0" cy="0" rx="101" ry="30" fill="#fff8e8" class="cut"/><ellipse cx="0" cy="-2" rx="75" ry="22" fill="#e3b94a"/><path d="M-50 -4 Q-5 -27 44 0 Q62 15 0 12 Q-65 12 -44 -10 M-30 -15 Q15 9 49 -7 M-60 2 Q0 -7 51 8 M-21 -13 Q-20 15 18 14" fill="none" stroke="#c88a36" stroke-width="5" stroke-linecap="round"/><path d="M-30 -9 L-14 -19 L0 -9 L-18 -1Z M15 -8 L37 -14 L47 -4 L25 3Z" fill="#efd3a2" stroke="#ce9f68" stroke-width="2"/><path d="M5 -11 L12 -20 L17 -12 M-47 3 L-37 -4 L-35 5" fill="#2e8b7a"/></g>
<!-- glass of water -->
<g id="glass" transform="translate(741 339)"><path d="M-28 -19 L28 -19 L21 64 Q0 73 -21 64Z" fill="#d8e9e3" class="cut"/><path d="M-23 5 H23 L18 60 Q0 67 -18 60Z" fill="#92c5bb"/><path d="M-12 -8 L-9 52" stroke="#fff8e8" stroke-width="6" stroke-linecap="round"/></g>
<path d="M825 570 Q850 563 865 577 Q842 592 825 570Z M844 566 Q835 536 850 523 Q866 552 844 566Z" fill="#2e8b7a"/>
</svg></div>
<div class="stamp" id="stamp">POLITE!</div>
<div class="cta"><span id="cta"></span><div class="pin"></div></div>
<div class="progress"><div></div></div>
<span class="decor" style="left:51px;top:665px;transform:rotate(15deg)">~</span><span class="decor" style="right:33px;top:1340px;transform:rotate(-15deg)">~</span>
<div class="tiny-star" style="left:47px;top:1010px;transform:rotate(-9deg)"></div><div class="tiny-star" style="right:45px;top:530px;transform:rotate(17deg);background:#e8a3c0"></div><div class="tiny-star" style="right:50px;top:1650px;transform:rotate(9deg)"></div>
<div class="papergrain" id="grain"></div>
</div><script>
const slides=SLIDES;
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
 let text=s.en.replace(/\n/g,'<br>');if([2,5,6].includes(i))text=text.replace('I’d like','<mark>I’d like</mark>').replace('please.','<mark>please.</mark>');$('#en').innerHTML=text;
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
</script></body></html>'''
html=html.replace('SLIDES',json.dumps(slides,ensure_ascii=False)).replace('HOLES','<i></i>'*12)
(p/'scene/index.html').write_text(html)
(p/'lesson.json').write_text(json.dumps(slides,ensure_ascii=False,indent=2))
