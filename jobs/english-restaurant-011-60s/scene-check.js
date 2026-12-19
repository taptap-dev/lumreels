const slides=[
  {
    "start": 0,
    "end": 4,
    "label": "BƯỚC VÀO NHÀ HÀNG",
    "role": "HỌC QUA TÌNH HUỐNG",
    "en": "Let’s order food!",
    "vi": "Cùng luyện gọi món bằng tiếng Anh.",
    "tip": "Nghe hội thoại, rồi đến lượt bạn.",
    "kind": "exterior"
  },
  {
    "start": 4,
    "end": 9,
    "label": "01 · CHỌN CHỖ NGỒI",
    "role": "KHÁCH",
    "en": "A table for one, please.",
    "vi": "Cho tôi bàn một người nhé.",
    "tip": "a table for one = bàn cho một người",
    "kind": "dining"
  },
  {
    "start": 9,
    "end": 14,
    "label": "02 · XIN THỰC ĐƠN",
    "role": "KHÁCH",
    "en": "Could I see the menu, please?",
    "vi": "Cho tôi xem thực đơn được không?",
    "tip": "Could I…? = Tôi có thể… không?",
    "kind": "menu"
  },
  {
    "start": 14,
    "end": 18,
    "label": "03 · SẴN SÀNG CHƯA?",
    "role": "NHÂN VIÊN",
    "en": "Are you ready to order?",
    "vi": "Bạn đã sẵn sàng gọi món chưa?",
    "tip": "ready to order = sẵn sàng gọi món",
    "kind": "dining"
  },
  {
    "start": 18,
    "end": 25,
    "label": "04 · GỌI MÓN CHÍNH",
    "role": "KHÁCH",
    "en": "I’d like the chicken pasta, please.",
    "vi": "Cho tôi món mì Ý gà nhé.",
    "tip": "I’d like = I would like · Tôi muốn gọi…",
    "kind": "order"
  },
  {
    "start": 25,
    "end": 30,
    "label": "05 · CHỌN ĐỒ UỐNG",
    "role": "NHÂN VIÊN",
    "en": "Anything to drink?",
    "vi": "Bạn có muốn uống gì không?",
    "tip": "Nhìn hình và chọn đồ uống của bạn.",
    "kind": "drinks"
  },
  {
    "start": 30,
    "end": 35,
    "label": "06 · XIN MỘT LY NƯỚC",
    "role": "KHÁCH",
    "en": "A glass of water, please.",
    "vi": "Cho tôi một ly nước nhé.",
    "tip": "a glass of water = một ly nước",
    "kind": "pour"
  },
  {
    "start": 35,
    "end": 40,
    "label": "07 · MÓN ĂN ĐÃ ĐẾN",
    "role": "NHÂN VIÊN",
    "en": "Here you are. Enjoy your meal!",
    "vi": "Món của bạn đây. Chúc ngon miệng!",
    "tip": "Enjoy your meal! = Chúc ngon miệng!",
    "kind": "serve"
  },
  {
    "start": 40,
    "end": 45,
    "label": "08 · CẢM ƠN",
    "role": "KHÁCH",
    "en": "Thank you!",
    "vi": "Cảm ơn bạn!",
    "tip": "Thêm please khi gọi món, thank you khi nhận món.",
    "kind": "thanks"
  },
  {
    "start": 45,
    "end": 51,
    "label": "GHÉP CÂU CỦA BẠN",
    "role": "GHI NHỚ",
    "en": "I’d like + món ăn + please.",
    "vi": "Tôi muốn gọi… / Cho tôi… nhé.",
    "tip": "Đổi món ăn để tạo một câu mới.",
    "kind": "formula"
  },
  {
    "start": 51,
    "end": 60,
    "label": "ĐẾN LƯỢT BẠN",
    "role": "LUYỆN NÓI",
    "en": "What would you like?",
    "vi": "Bạn muốn gọi món gì?",
    "tip": "Hãy gọi món súp bằng tiếng Anh.",
    "kind": "practice"
  }
], cues=[
  {
    "t": 0.35,
    "text": "Let’s order food!",
    "role": "n",
    "voice": "en-US-JennyNeural",
    "duration": 2.04
  },
  {
    "t": 4.1,
    "text": "Welcome!",
    "role": "w",
    "voice": "en-US-AriaNeural",
    "duration": 1.84
  },
  {
    "t": 6.0,
    "text": "A table for one, please.",
    "role": "c",
    "voice": "en-US-GuyNeural",
    "duration": 2.712
  },
  {
    "t": 9.2,
    "text": "Could I see the menu, please?",
    "role": "c",
    "voice": "en-US-GuyNeural",
    "duration": 2.64
  },
  {
    "t": 14.2,
    "text": "Are you ready to order?",
    "role": "w",
    "voice": "en-US-AriaNeural",
    "duration": 2.136
  },
  {
    "t": 18.4,
    "text": "I’d like the chicken pasta, please.",
    "role": "c",
    "voice": "en-US-GuyNeural",
    "duration": 3.024
  },
  {
    "t": 25.2,
    "text": "Anything to drink?",
    "role": "w",
    "voice": "en-US-AriaNeural",
    "duration": 2.088
  },
  {
    "t": 30.3,
    "text": "A glass of water, please.",
    "role": "c",
    "voice": "en-US-GuyNeural",
    "duration": 2.664
  },
  {
    "t": 35.2,
    "text": "Here you are. Enjoy your meal!",
    "role": "w",
    "voice": "en-US-AriaNeural",
    "duration": 3.792
  },
  {
    "t": 40.2,
    "text": "Thank you!",
    "role": "c",
    "voice": "en-US-GuyNeural",
    "duration": 1.7399791666666666
  },
  {
    "t": 42.0,
    "text": "Remember to say please.",
    "role": "n",
    "voice": "en-US-JennyNeural",
    "duration": 2.376
  },
  {
    "t": 45.5,
    "text": "I’d like the soup, please.",
    "role": "c",
    "voice": "en-US-GuyNeural",
    "duration": 2.64
  },
  {
    "t": 51.2,
    "text": "What would you like?",
    "role": "w",
    "voice": "en-US-AriaNeural",
    "duration": 1.992
  },
  {
    "t": 53.7,
    "text": "Your turn.",
    "role": "n",
    "voice": "en-US-JennyNeural",
    "duration": 1.872
  },
  {
    "t": 57.0,
    "text": "I’d like the soup, please.",
    "role": "c",
    "voice": "en-US-GuyNeural",
    "duration": 2.64
  }
];
const C={ink:'#26315c',paper:'#f3ecdd',cream:'#fff8e7',red:'#d9483b',teal:'#2e8b7a',gold:'#e3b94a',pink:'#e8a3c0',skin:'#eabb96'};
const sat=x=>Math.max(0,Math.min(1,x)), lerp=(a,b,x)=>a+(b-a)*x, ease=x=>1-Math.pow(1-sat(x),3);
const pop=x=>{x=sat(x);return 1+2.70158*Math.pow(x-1,3)+1.70158*Math.pow(x-1,2)};
const rad=a=>a*Math.PI/180;
const speaking=(role,t)=>cues.some(c=>c.role===role&&t>=c.t&&t<c.t+(c.duration||2.5));
function group(body,x=0,y=0,s=1,r=0,opacity=1){return `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" opacity="${opacity}">${body}</g>`}
function line(d,color=C.ink,width=4){return `<path d="${d}" fill="none" stroke="${color}" stroke-width="${width}" stroke-linecap="round" stroke-linejoin="round"/>`}
function paper(body){return `<g>${body}</g>`}
function text(str,x,y,size=34,color=C.ink,family='Be Vietnam Pro',weight=600,anchor='middle'){return `<text x="${x}" y="${y}" text-anchor="${anchor}" fill="${color}" font-family="${family}" font-size="${size}" font-weight="${weight}">${str}</text>`}
function star(x,y,s=1,color=C.gold){return group(`<path d="M0 -18 L6 -6 L20 -4 L9 6 L12 20 L0 12 L-12 20 L-9 6 L-20 -4 L-6 -6Z" fill="${color}"/>`,x,y,s)}
function board(x,y,w,h,fill=C.cream,r=-2){return group(`<path d="M5 8 L${w+5} 11 L${w+3} ${h+9} L3 ${h+6}Z" fill="#c4b89e" opacity=".5"/><path d="M0 0 L${w} 3 L${w-2} ${h} L-2 ${h-3}Z" fill="${fill}"/>`,x,y,1,r)}
function steam(t){return [0,1,2].map(i=>{const p=(t*.5+i/3)%1;return group(line('M0 0 Q-18 -18 0 -35 Q16 -51 0 -65','#a98260',4),i*30-30,-35-p*65,1,0,Math.sin(p*Math.PI)*.7)}).join('')}
function dish(kind='pasta',t=0){let core=kind==='soup'?`<ellipse cx="0" cy="-18" rx="100" ry="39" fill="#d9483b"/><path d="M-102 -18 Q-90 62 0 66 Q88 64 103 -18Z" fill="#e3b94a" stroke="#fff8e7" stroke-width="8"/><ellipse cx="0" cy="-20" rx="90" ry="29" fill="#cc6e3a"/><path d="M-45 -22 L-28 -32 L-9 -21 L-26 -11 M14 -18 L32 -30 L50 -19 L34 -7" fill="#f5d078"/>`:`<ellipse cx="0" cy="12" rx="156" ry="49" fill="#c3b59a" opacity=".5"/><ellipse cx="0" cy="0" rx="156" ry="49" fill="#fff8e7" stroke="#d3c09c" stroke-width="4"/><ellipse cx="0" cy="-3" rx="118" ry="32" fill="#e3b94a"/>${line('M-95 -4 Q0 -42 78 0 Q100 22 0 19 Q-107 17 -70 -20 M-65 -17 Q12 10 85 -8 M-90 8 Q-20 -11 78 10 M-30 -22 Q-18 22 35 16','#bd8333',8)}<path d="M-58 -10 L-29 -30 L-7 -10 L-37 8Z M20 -9 L56 -24 L77 -5 L39 12Z" fill="#f3d2a0" stroke="#c19762" stroke-width="3"/><path d="M-9 -7 L5 -26 L18 -11 M-75 8 L-60 -9 L-52 8 M50 14 L68 1 L76 18" fill="#2e8b7a"/>`;
return core+steam(t)}
function glass(fill=1){return `<path d="M-57 -108 L57 -108 L44 95 Q0 115 -44 95Z" fill="#dbe8e1" stroke="#fff8e7" stroke-width="10"/><path d="M${-44-8*fill} ${95-176*fill} H${44+8*fill} L40 90 Q0 108 -40 90Z" fill="#8bc3bb"/><path d="M-31 -76 L-24 75" stroke="#fff8e7" stroke-width="10" stroke-linecap="round"/><ellipse cx="0" cy="-108" rx="57" ry="10" fill="none" stroke="#fff8e7" stroke-width="6"/>`}
function mug(){return `<path d="M50 -65 Q108 -68 99 -13 Q96 12 55 11" fill="none" stroke="#e3b94a" stroke-width="20"/><path d="M-65 -95 H65 L56 75 Q0 103 -56 75Z" fill="#e3b94a" stroke="#fff8e7" stroke-width="8"/><ellipse cx="0" cy="-92" rx="61" ry="18" fill="#77503e"/>`}
function lemon(){return glass(.8)+`<circle cx="36" cy="-86" r="37" fill="#e3b94a" stroke="#fff8e7" stroke-width="5"/><path d="M36 -115 V-57 M7 -86 H65" stroke="#fff8e7" stroke-width="3"/>`}
function arm(side,a,b,waiter){let sleeve=waiter?C.cream:C.red;return group(`<g transform="rotate(${a})"><path d="M0 0 L0 83" stroke="${C.cream}" stroke-width="48" stroke-linecap="round"/><path d="M0 0 L0 83" stroke="${sleeve}" stroke-width="36" stroke-linecap="round"/><g transform="translate(0 83) rotate(${b})"><path d="M0 0 L0 76" stroke="${C.cream}" stroke-width="34" stroke-linecap="round"/><path d="M0 0 L0 76" stroke="${C.skin}" stroke-width="23" stroke-linecap="round"/><ellipse cx="0" cy="85" rx="16" ry="21" fill="${C.skin}" stroke="${C.cream}" stroke-width="4"/></g></g>`,side*57,-189)}
function wrist(x,y,a,b,s=1){return [x+s*(57-83*Math.sin(rad(a))-85*Math.sin(rad(a+b))),y+s*(-189+83*Math.cos(rad(a))+85*Math.cos(rad(a+b)))]}
function person({x,y,t=0,waiter=false,walk=0,arms=[15,0,-15,0],talk=false,head=0,seat=false,scale=1}){
const l=Math.sin(walk)*22,r=-l;
let legs=[-1,1].map((s,i)=>{const a=seat?(s===1?-72:65):(i?l:r),b=seat?(s===1?70:-55):Math.max(0,Math.sin(walk+(i?0:Math.PI))*26);return group(`<g transform="rotate(${a})"><path d="M0 0 L0 93" stroke="${C.cream}" stroke-width="43" stroke-linecap="round"/><path d="M0 0 L0 93" stroke="${C.ink}" stroke-width="32" stroke-linecap="round"/><g transform="translate(0 93) rotate(${b})"><path d="M0 0 L0 93" stroke="${C.cream}" stroke-width="39" stroke-linecap="round"/><path d="M0 0 L0 93" stroke="${C.ink}" stroke-width="28" stroke-linecap="round"/><path d="M-15 82 L21 82 Q42 88 42 105 H-19Z" fill="${waiter?C.ink:C.pink}" stroke="${C.cream}" stroke-width="5"/></g></g>`,s*26,-3)}).join('');
const blink=(t%4.3)>4.14,eye=blink?line('M-30 -5 H-17 M17 -5 H30',C.ink,5):`<ellipse cx="-24" cy="-5" rx="4" ry="7" fill="${C.ink}"/><ellipse cx="24" cy="-5" rx="4" ry="7" fill="${C.ink}"/>`;
let headSvg=`${!waiter?`<path d="M-74 -37 Q-85 -120 0 -115 Q90 -116 75 -25 L80 65 Q0 89 -79 62Z" fill="${C.ink}" stroke="${C.cream}" stroke-width="9"/><ellipse cx="15" cy="-125" rx="32" ry="30" fill="${C.ink}" stroke="${C.cream}" stroke-width="7"/>`:''}<path d="M-60 -68 Q0 -95 61 -66 L55 20 Q42 67 0 68 Q-47 62 -57 22Z" fill="${C.skin}" stroke="${C.cream}" stroke-width="7"/><path d="M-65 -37 Q-82 -104 0 -107 Q84 -108 66 -38 L42 -58 L22 -79 Q-14 -42 -65 -37Z" fill="${C.ink}"/><ellipse cx="-41" cy="20" rx="13" ry="7" fill="#e99586"/><ellipse cx="41" cy="20" rx="13" ry="7" fill="#e99586"/>${eye}${line('M-4 6 L-9 21 L2 22','#c88d6a',3)}${talk&&Math.sin(t*20)>0?`<ellipse cx="0" cy="43" rx="12" ry="9" fill="${C.ink}"/>`:line('M-17 37 Q0 55 20 36',C.ink,4)}`;
let body=`<path d="M-55 -209 Q0 -226 57 -208 L75 10 Q0 29 -75 9Z" fill="${waiter?C.cream:C.red}" stroke="${C.cream}" stroke-width="9"/>${waiter?`<path d="M-35 -174 L35 -174 L57 11 L-58 12Z" fill="${C.teal}"/><path d="M-16 -213 L0 -202 L17 -214 L17 -190 L0 -200 L-16 -189Z" fill="${C.red}"/>`:line('M-37 -184 L-43 -8 M38 -184 L42 -8','#b93635',3)}${arm(-1,arms[0],arms[1],waiter)}${arm(1,arms[2],arms[3],waiter)}${group(headSvg,0,-278,1,head)}`;
return group(legs+body,x,y,scale)}
function menu(open=1){return `<path d="M-152 -162 L0 -135 L154 -162 L145 163 L0 190 L-145 163Z" fill="#c3b59a" opacity=".4" transform="translate(5 7)"/><g transform="scale(${Math.max(.05,open)} 1)"><path d="M-152 -168 L0 -136 L154 -168 L145 163 L0 190 L-145 163Z" fill="${C.cream}" stroke="#d4c3a1" stroke-width="5"/>${line('M0 -136 V188','#cbb996',4)}${text('MENU',-75,-99,26,C.ink,'Playfair Display',700)}${line('M-124 -72 H-24 M-124 -11 H-24 M-122 51 H-22','#cbb996',3)}${text('pasta',-75,-35,28,C.ink,'Patrick Hand',400)}${text('soup',-75,27,28,C.ink,'Patrick Hand',400)}${group(dish('pasta',0),79,-49,.35)}${group(dish('soup',0),79,74,.4)}</g>`}
function chair(x,y){return group(`<path d="M-90 -184 Q0 -225 90 -183 L82 21 L-82 21Z" fill="${C.teal}" stroke="${C.cream}" stroke-width="10"/><path d="M-75 15 L-92 200 M78 15 L94 200" stroke="${C.teal}" stroke-width="20"/>`,x,y)}
function table(){return `<path d="M415 823 L391 1017 M929 823 L958 1017" stroke="#bc7b38" stroke-width="29"/><path d="M389 766 L943 766 L983 826 L352 826Z" fill="#d79b47" stroke="${C.cream}" stroke-width="9"/><path d="M366 828 H971 V852 H366Z" fill="#c58b3e"/>${line('M425 791 H907 M466 813 H829','#bc7b38',3)}`}
function room(){return `<path d="M123 30 L961 30 L963 729 L121 729Z" fill="#e8ddc5" stroke="#f8f0df" stroke-width="9"/><path d="M123 729 H961 V1015 H123Z" fill="#d4ba94" opacity=".65"/>${[180,390,610,820].map(x=>line(`M${x} 742 L${x-32} 1010`,'#c1a67f',3)).join('')}<path d="M170 90 H406 V382 H170Z" fill="#b7d1c0" stroke="#fff8e7" stroke-width="12"/>${line('M288 91 V380 M172 238 H405',C.cream,9)}<path d="M155 388 H422" stroke="#d79b47" stroke-width="18"/>${group(`<path d="M0 0 H173 V205 H0Z" fill="${C.cream}" stroke="#d4c4a8" stroke-width="5"/>${text('TODAY',86,48,30,C.ink,'Playfair Display',700)}${line('M28 70 H145 M28 152 H145 M28 174 H121','#b3a68d',3)}${group(dish('pasta',0),87,110,.35)}`,742,80,1,3)}${group(`<path d="M-56 0 H56 L43 117 H-40Z" fill="${C.red}" stroke="${C.cream}" stroke-width="7"/><path d="M0 4 V-126 M0 -63 Q-83 -153 -63 -55 Q-52 -16 0 -37 M0 -52 Q80 -135 69 -57 Q56 -27 0 -13" fill="${C.teal}" stroke="${C.teal}" stroke-width="10"/>`,905,599,.8)}`}
function exterior(t){const u=ease((t-.6)/2.6),x=lerp(90,710,u),step=t*9;
return `<path d="M154 145 L951 145 L953 906 L152 906Z" fill="#e5c99b" stroke="${C.cream}" stroke-width="12"/><path d="M140 115 H965 V232 H140Z" fill="${C.teal}" stroke="${C.cream}" stroke-width="10"/>${text('THE LITTLE BISTRO',552,190,47,C.cream,'Playfair Display',700)}<path d="M140 232 H966 L947 304 H156Z" fill="${C.red}"/>${[0,1,2,3,4,5].map(i=>`<path d="M${169+i*136} 232 H${225+i*136} L${224+i*136} 304 H${170+i*136}Z" fill="${C.cream}"/>`).join('')}<path d="M201 374 H506 V712 H201Z" fill="#bad1bf" stroke="${C.cream}" stroke-width="13"/>${line('M351 380 V709 M207 545 H503',C.cream,10)}<path d="M620 338 H880 V904 H620Z" fill="#b08760" stroke="${C.cream}" stroke-width="10"/><path d="M638 353 H864 V896 H638Z" fill="#42585b"/>
<g transform="translate(637 350) scale(${1-.8*ease((t-2.5)/.9)} 1)"><path d="M0 0 H226 V546 H0Z" fill="${C.teal}" stroke="#fff8e7" stroke-width="8"/><path d="M22 30 H204 V230 H22Z" fill="#bdd3bc"/><circle cx="190" cy="295" r="9" fill="${C.gold}"/>${text('OPEN',113,154,38,C.ink,'Patrick Hand',400)}</g>
<path d="M105 912 H999 V976 H105Z" fill="#c6b397"/>${person({x,y:757,t,walk:step,arms:[Math.sin(step)*18,0,-Math.sin(step)*18,-5],scale:.57})}${star(521,480,.8)}${group(text('Let’s go!',0,0,52,C.red,'Patrick Hand',400),470,75,1,-6)}`}
function dining(kind,t,local){const g=ease(local/.7),isGreeting=kind==='dining'&&t<9,serving=kind==='serve',thanks=kind==='thanks';
let wx=isGreeting?lerp(40,255,ease(local/1.2)):serving?lerp(180,414,ease(local/1.4)):thanks?lerp(414,180,ease(local/3)):255;
let arms=serving?[8,0,-80,-9]:isGreeting?[14,0,-75,-45]:[12,0,-25,-70];
let customerArms=thanks?[-15,-10,-130,-12]:t<18?[20,-75,-20,75]:[15,-35,-22,40];
let out=room()+chair(735,809)+person({x:735,y:811,t,seat:true,arms:customerArms,talk:speaking('c',t),head:thanks?Math.sin(local*5)*4:-5,scale:.92})+person({x:wx,y:811,t,waiter:true,walk:local<1.4?local*8:0,arms,talk:speaking('w',t),head:!thanks?Math.sin(local*5)*2:0,scale:.92})+table();
if(t<18)out+=group(menu(.86),735,738,.47,-5);
if(t>=30)out+=group(glass(1),889,735,.38);
if(serving){const hand=wrist(wx,811,arms[2],arms[3],.92),v=ease((local-.7)/1.2),px=lerp(hand[0]+25,665,v),py=lerp(hand[1]-12,797,v)-Math.sin(v*Math.PI)*70;out+=group(dish('pasta',t),px,py,.73,lerp(-4,0,v))}
if(thanks)out+=group(dish('pasta',t),665,797,.73)+group(star(0,0,1.3),850,460,1,Math.sin(t)*8)+group(text('Thank you!',0,0,42,C.red,'Patrick Hand',400),597,270,1,-8);
if(isGreeting)out+=group(`<path d="M-10 0 Q74 -19 122 5 L117 49 L-9 55Z" fill="${C.gold}"/>${text('Welcome!',58,34,31,C.ink,'Patrick Hand',400)}`,338,425,pop((local-.2)/.5),-8);
return out}
function menushot(t,local,ordering){let u=ease(local/.8);let out=board(153,48,776,828,C.cream,-1)+group(text('TODAY’S MENU',0,0,52,C.ink,'Playfair Display',700),540,143)+line('M213 179 H852','#d7c8ae',3);
const row=(y,name,price,kind,selected)=>`${selected?`<path d="M199 ${y-74} L869 ${y-77} L868 ${y+145} L195 ${y+142}Z" fill="#f2d671" opacity="${ease((local-.8)/.7)*.7}"/>`:''}${group(dish(kind,t),337,y+40,.65)}${text(name,520,y+32,38,C.ink,'Be Vietnam Pro',700,'start')}${text(price,807,y+88,33,C.teal,'Be Vietnam Pro',600)}${line(`M217 ${y+159} H844`,'#ddd2bd',3)}`;
out+=row(278,'Chicken pasta','$12','pasta',ordering)+row(532,'Soup','$6','soup',false)+text('Freshly made. Enjoy!',541,809,37,C.teal,'Patrick Hand',400);
// the menu is placed and opened on the table, then a cut-paper hand points at the selected dish.
if(ordering){const v=ease((local-.45)/.6);out+=group(`<path d="M0 138 L11 0 Q16 -22 31 -10 L31 45 L42 20 Q52 10 61 24 L67 50 L78 37 Q91 34 98 53 L123 101 L106 180 L21 179Z" fill="${C.skin}" stroke="${C.cream}" stroke-width="9"/><path d="M17 166 L112 166 L118 266 L0 266Z" fill="${C.red}" stroke="${C.cream}" stroke-width="8"/>`,lerp(1050,425,v),lerp(760,315,v),.65,28);
const z=ease((local-2.4)/.7);out+=group(`<circle cx="0" cy="0" r="118" fill="${C.gold}" stroke="${C.cream}" stroke-width="10"/>${group(dish('pasta',t),0,0,.68)}${text('THIS ONE!',0,169,40,C.red,'Patrick Hand',400)}`,328,671,pop(z),-5)}
return group(out,0,lerp(130,0,u),lerp(.93,1,u),0,u)}
function drinkshot(t,local,pouring){let out='';if(!pouring){out+=text('Choose a drink',540,130,55,C.ink,'Patrick Hand',400);[glass(1),mug(),lemon()].forEach((icon,i)=>{const x=284+i*260,up=ease((local-i*.28)/.6),selected=ease((local-2.3)/.5);out+=group(board(-112,-150,224,374,i===0?'#d7e5d7':C.cream,[-4,2,-3][i])+icon+text(['WATER','COFFEE','LEMONADE'][i],0,177,27,C.ink,'Be Vietnam Pro',700),x,460+(1-up)*130,up*(i===0?1+.06*selected:1),0,up)});out+=group(`<circle cx="0" cy="0" r="47" fill="${C.teal}" stroke="${C.cream}" stroke-width="8"/>${line('M-23 0 L-5 19 L26 -21',C.cream,8)}`,335,726,pop((local-2.6)/.45));out+=text('Water, please!',539,871,52,C.teal,'Patrick Hand',400)}
else{out+=board(192,123,690,696,C.cream,2);const v=ease((local-.7)/2.2);out+=group(glass(v),521,570,2);const tilt=local<3.4?lerp(0,-32,ease((local-.2)/.5)):lerp(-32,0,ease((local-3.4)/.6));out+=group(`<path d="M-67 -130 H70 L80 71 Q0 103 -68 71Z" fill="#a7cabc" stroke="${C.cream}" stroke-width="9"/><path d="M70 -105 Q173 -101 143 24 Q131 58 80 50" fill="none" stroke="${C.cream}" stroke-width="15"/><path d="M-63 -130 L-101 -130 L-80 -99" fill="#a7cabc" stroke="${C.cream}" stroke-width="8"/>`,803,260,1.2,tilt);
if(local>.6&&local<3.5)out+=line('M677 246 Q616 281 540 367','#87bdb4',13);
out+=text('a glass of water',540,781,46,C.teal,'Patrick Hand',400)+star(335,355,pop((local-3)/.4))+star(718,680,pop((local-3.2)/.4),C.pink)}return out}
function formula(t,local,practice=false){let out='';if(practice){const reveal=t>=57;out+=group(dish('soup',t),540,324,1.65);out+=board(175,478,750,248,C.cream,-2);out+=text(reveal?'I’d like the soup,':'I’d like the ___,',540,574,52,C.ink,'Be Vietnam Pro',700)+text('please.',540,654,55,C.red,'Be Vietnam Pro',700);
if(t>=54&&t<57){let n=3-Math.floor(t-54),phase=(t-54)%1;out+=group(`<circle r="68" fill="${C.gold}" stroke="${C.cream}" stroke-width="8"/>${text(String(n),0,25,65,C.ink,'Be Vietnam Pro',800)}`,540,867,.9+.13*(1-phase))}else if(reveal){out+=group(`<path d="M-205 -36 L211 -41 L217 45 L-212 47Z" fill="${C.teal}"/>${text('ĐÚNG RỒI!',0,19,43,C.cream,'Be Vietnam Pro',700)}`,540,861,pop((t-57)/.35),-3)}else out+=text('Bạn sẽ gọi món súp thế nào?',540,852,38,C.teal,'Patrick Hand',400);return out}
const parts=[['I’d like',C.ink,C.cream,0],['the soup',C.gold,C.ink,.5],['please.',C.teal,C.cream,1]];
parts.forEach(([str,bg,fg,delay],i)=>{const v=ease((local-delay)/.5);out+=group(board(-240,-65,480,130,bg,[-3,2,-2][i])+text(str,0,25,62,fg,'Be Vietnam Pro',700),lerp(i%2?1100:-100,540,v),165+i*218,1,0,v)});
out+=group(dish('soup',t),540,869,pop((local-2.3)/.55));out+=group(text('Đổi món, giữ mẫu câu!',0,0,43,C.red,'Patrick Hand',400),540,994,1,-3);return out}
const $=s=>document.querySelector(s);
let last=-1;
VideoScene.define({duration:60,fps:30,width:1080,height:1920,
setup(){const c=document.createElement('canvas');c.width=512;c.height=512;const ctx=c.getContext('2d'),r=VideoScene.rng(1160);for(let i=0;i<17000;i++){ctx.fillStyle=i%3?'rgba(83,57,25,.07)':'rgba(255,255,255,.16)';ctx.fillRect(r()*512,r()*512,.6+r(),.6+r())}$('#grain').style.backgroundImage='url('+c.toDataURL()+')'},
render(t){const i=t>=60?10:Math.max(0,slides.findIndex(s=>t<s.end)),s=slides[i],local=t-s.start;
let en=s.en,vi=s.vi,role=s.role;if(i===1&&t<5.95){en='Welcome!';vi='Chào mừng bạn!';role='NHÂN VIÊN'}if(i===8&&t>=42){en='Please + thank you.';vi='Những từ nhỏ giúp bạn lịch sự hơn.';role='GHI NHỚ'}if(i===10&&t>=54&&t<57){en='I’d like the ___, please.';vi='Hãy nói câu trả lời của bạn.';role='BẠN NÓI THỬ'}if(i===10&&t>=57){en='I’d like the soup, please.';vi='Cho tôi món súp nhé.';role='ĐÁP ÁN MẪU'}
$('#section').textContent=s.label;$('#counter').textContent=String(i+1).padStart(2,'0')+' / 11';$('#role').textContent=role;
$('#en').innerHTML=en.replace('I’d like','<mark>I’d like</mark>').replace('please.','<mark>please.</mark>');$('#vi').textContent=vi;$('#tip').textContent=s.tip;
$('#role').style.background=role==='NHÂN VIÊN'?C.teal:C.red;
let art='';switch(s.kind){case'exterior':art=exterior(local);break;case'dining':art=dining(s.kind,t,local);break;case'menu':art=menushot(t,local,false);break;case'order':art=menushot(t,local,true);break;case'drinks':art=drinkshot(t,local,false);break;case'pour':art=drinkshot(t,local,true);break;case'serve':case'thanks':art=dining(s.kind,t,local);break;case'formula':art=formula(t,local);break;case'practice':art=formula(t,local,true);break;}
// Slightly reframe each shot, and let the new paper scene settle into place.
const v=ease(local/.34),sceneMotion=local<.34?lerp(55,0,v):0;
$('#stage').innerHTML=`<g transform="translate(${sceneMotion} 0)" opacity="${.2+.8*v}">${art}</g>`;
$('#bubble').style.transform='translateY('+((1-v)*26)+'px) rotate('+(-.6+(1-v)*2)+'deg)';
$('#progress').style.transform='scaleX('+sat(t/60)+')';
// A real paper wipe separates the setting, menu, drinks and practice shots.
const wipe=local<.22?1-local/.22:0;$('#wipe').style.transform='translateX('+(-1180*(1-wipe))+'px) rotate(-3deg)';$('#wipe').style.opacity=wipe>0?1:0;
}});
