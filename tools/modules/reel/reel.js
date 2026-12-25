/* ===== 릴 모양 (12/25): 지금 낀 릴을 따라 바뀜 ===== */
const RV={v:null,lcd:null};
{const O='stroke="#141a26" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"',C=(r,f,x='')=>`<circle r="${r}" fill="${f}" ${x}/>`;
 const around=(n,f)=>Array.from({length:n},(_,i)=>`<g transform="rotate(${i*360/n})">${f(i)}</g>`).join('');
 const knob=(y,c,hi,r=11)=>`<circle cy="${y}" r="${r}" fill="${c}" ${O}/><path d="M${-r*.5} ${y-r*.35}a${r*.62} ${r*.62} 0 0 1 ${r*.8} ${-r*.25}" fill="none" stroke="${hi}" stroke-width="3" stroke-linecap="round"/>`;
 const SP=(p)=>({body:C(43,p.a,O)+C(37,p.b)+C(32,p.c,'stroke="#141a26" stroke-width="2.5"')+[28,24,20].map(r=>`<circle r="${r}" fill="none" stroke="${r===24?p.d:p.e}" stroke-width="2"/>`).join('')+C(16,'#f4f7fb','stroke="#141a26" stroke-width="2.5"')
   +'<path d="M-37 -21A43 43 0 0 1 -21 -37" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/><path d="M-41 13A43 43 0 0 0 -13 41" fill="none" stroke="#7d899a" stroke-width="4" stroke-linecap="round"/>',
   arm:`<path d="M-6 3L-4 -24Q-3 -32 3 -40L9 -37Q5 -30 5 -22L6 3Z" fill="#d6dde7" ${O}/><rect x="-10" y="-55" width="26" height="17" rx="8" fill="${p.k}" ${O}/><path d="M-3 -50H8" stroke="#6d7c96" stroke-width="3" stroke-linecap="round"/>`+C(9,'#ffd23f',O)+C(3,'#8a6410')});
 RV.S={
 rl_2500:SP({a:'#aeb8c6',b:'#e6ebf2',c:'#5fc0ea',d:'#8fdcf7',e:'#3d9cc9',k:'#20283a'}),
 rl_2000:SP({a:'#d7dde6',b:'#ffffff',c:'#4cc79a',d:'#8fe6c4',e:'#2f9c76',k:'#2f7f64'}),
 rl_4000:SP({a:'#8b97a8',b:'#c9ced8',c:'#e0503f',d:'#f59082',e:'#a83226',k:'#20283a'}),
 rl_8000:SP({a:'#1d2230',b:'#39415a',c:'#e8b030',d:'#ffdc7a',e:'#b5821a',k:'#e8b030'}),
 rl_jang:{body:C(45,'#c08a2c',O)+C(39,'#f0c552')+C(34,'#2a2f3c','stroke="#141a26" stroke-width="2.5"')+around(8,()=>`<circle cy="-25" r="5.5" fill="#0d1119" stroke="#f0c552" stroke-width="2"/>`)+C(15,'#d9a63a','stroke="#141a26" stroke-width="2.5"')+around(4,()=>'<circle cy="-41.5" r="2.2" fill="#6d4a10"/>')
   +'<path d="M-36 -20A41 41 0 0 1 -20 -36" fill="none" stroke="#fff3c4" stroke-width="4" stroke-linecap="round"/>',
   arm:`<path d="M-7 18Q0 25 7 18L5 -40H-5Z" fill="#e4e8ee" ${O}/><circle cy="-15" r="2.4" fill="#141a26"/><circle cy="-24" r="2.4" fill="#141a26"/>`+knob(-42,'#a8552a','#e8a070',13)+C(8.5,'#f0c552',O)+'<path d="M-4 0H4" stroke="#141a26" stroke-width="2.5"/>'},
 rl_bait:{body:C(43,'#222838',O)+C(37,'#343d52')+'<path d="M-31 -20A37 37 0 0 1 31 -20L22 -12A25 25 0 0 0 -22 -12Z" fill="#d8392f" stroke="#141a26" stroke-width="2.5"/><path d="M-31 20A37 37 0 0 0 31 20L22 12A25 25 0 0 1 -22 12Z" fill="#a8251e" stroke="#141a26" stroke-width="2.5"/>'
   +`<g fill="#c9d1dc" stroke="#141a26" stroke-width="2.5" stroke-linejoin="round"><path d="${Array.from({length:10},(_,i)=>{const a=i*Math.PI/5-Math.PI/2,r=i%2?13:25;return (i?'L':'M')+(Math.cos(a)*r).toFixed(1)+' '+(Math.sin(a)*r).toFixed(1)}).join('')}Z"/></g>`,
   arm:`<path d="M-5 -36L-7 0L-5 36H5L7 0L5 -36Z" fill="#eef1f6" ${O}/><circle cy="-18" r="2.6" fill="#141a26"/><circle cy="18" r="2.6" fill="#141a26"/>`+knob(-42,'#2b3346','#8896b0')+knob(42,'#2b3346','#8896b0')+C(8.5,'#d8392f',O)+C(3,'#fff')},
 rl_elec:{body:C(43,'#aab2c0',O)+C(37,'#d8dde6')+'<rect x="-27" y="-29" width="54" height="22" rx="5" fill="#1c2a22" stroke="#141a26" stroke-width="2.5"/><text id="rvLcd" x="0" y="-12.5" text-anchor="middle" font-family="monospace" font-weight="700" font-size="16" fill="#7af08a">0%</text><circle cx="-20" cy="17" r="5" fill="#e04030" stroke="#141a26" stroke-width="2"/><circle cx="20" cy="17" r="5" fill="#3f78e0" stroke="#141a26" stroke-width="2"/><path d="M3 20L-5 30H1L-3 38L6 27H0Z" fill="#ffd23f" stroke="#141a26" stroke-width="1.5"/>',
   arm:`<path d="M-5 -28L-4 -42H4L5 -28Z" fill="#eef1f6" ${O}/>`+knob(-44,'#20283a','#6d7c96',10)},
 none:{body:C(43,'#8a5a2c',O)+C(38,'#c98f4e')+C(29,'#e9dcc0','stroke="#141a26" stroke-width="2.5"')+[25,21,17].map(r=>`<circle r="${r}" fill="none" stroke="#c9b68c" stroke-width="1.8"/>`).join('')+C(12,'#c98f4e','stroke="#141a26" stroke-width="2.5"')+around(4,()=>'<path d="M-6 -40H6" stroke="#8a5a2c" stroke-width="3" stroke-linecap="round"/>'),
   arm:`<path d="M-6 6Q0 11 6 6L5 -40H-5Z" fill="#b87a3c" ${O}/>`+knob(-42,'#7a4a20','#c98f4e',11)+C(5,'#ffd23f',O)}};
 const k=$('crank'),b=document.createElementNS('http://www.w3.org/2000/svg','svg'),a=b.cloneNode();b.setAttribute('viewBox','-58 -58 116 116');a.setAttribute('viewBox','-58 -58 116 116');b.setAttribute('class','ckBody');k.insertBefore(b,$('ckArm'));$('ckArm').appendChild(a);
 k.classList.add('rv');
 /* 지금 낀 릴에 맞춰 모양을 바꾼다. 민장대·붕어대는 릴이 없어 나무 줄감개로 */
 RV.set=id=>{if(id===RV.v)return;RV.v=id;const S=RV.S[id]||RV.S.rl_2500;b.innerHTML=S.body;a.innerHTML=S.arm;RV.lcd=$('rvLcd')};
 RV.sync=()=>{const r=tkEq('reel');RV.set(r?r.id:'none');if(RV.lcd){const t=Math.round(Math.max(0,Math.min(100,gauge||0)))+'%';if(RV.lcd.textContent!==t)RV.lcd.textContent=t}};
 RV.sync();
 {const R0=render;render=function(){const x=R0.apply(this,arguments);if(st==='fight'||st==='bite')try{RV.sync()}catch(e){}return x}}}
