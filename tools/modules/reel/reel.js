/* ===== 릴 모양 (12/25): 1 스피닝릴 · 2 장구통릴 · 3 베이트릴 ===== */
const RV={v:0};
{const O='stroke="#141a26" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"',C=(r,f,x='')=>`<circle r="${r}" fill="${f}" ${x}/>`;
 const around=(n,f)=>Array.from({length:n},(_,i)=>`<g transform="rotate(${i*360/n})">${f(i)}</g>`).join('');
 const knob=(y,c,hi,r=11)=>`<circle cy="${y}" r="${r}" fill="${c}" ${O}/><path d="M${-r*.5} ${y-r*.35}a${r*.62} ${r*.62} 0 0 1 ${r*.8} ${-r*.25}" fill="none" stroke="${hi}" stroke-width="3" stroke-linecap="round"/>`;
 RV.S={
 1:{name:'스피닝릴',body:C(43,'#aeb8c6',O)+C(37,'#e6ebf2')+C(32,'#5fc0ea','stroke="#141a26" stroke-width="2.5"')+[28,24,20].map(r=>`<circle r="${r}" fill="none" stroke="${r===24?'#8fdcf7':'#3d9cc9'}" stroke-width="2"/>`).join('')+C(16,'#f4f7fb','stroke="#141a26" stroke-width="2.5"')
   +'<path d="M-37 -21A43 43 0 0 1 -21 -37" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/><path d="M-41 13A43 43 0 0 0 -13 41" fill="none" stroke="#7d899a" stroke-width="4" stroke-linecap="round"/>',
   arm:`<path d="M-6 3L-4 -24Q-3 -32 3 -40L9 -37Q5 -30 5 -22L6 3Z" fill="#d6dde7" ${O}/><rect x="-10" y="-55" width="26" height="17" rx="8" fill="#20283a" ${O}/><path d="M-3 -50H8" stroke="#6d7c96" stroke-width="3" stroke-linecap="round"/>`+C(9,'#ffd23f',O)+C(3,'#8a6410')},
 2:{name:'장구통릴',body:C(45,'#c08a2c',O)+C(39,'#f0c552')+C(34,'#2a2f3c','stroke="#141a26" stroke-width="2.5"')+around(8,()=>`<circle cy="-25" r="5.5" fill="#0d1119" stroke="#f0c552" stroke-width="2"/>`)+C(15,'#d9a63a','stroke="#141a26" stroke-width="2.5"')+around(4,()=>'<circle cy="-41.5" r="2.2" fill="#6d4a10"/>')
   +'<path d="M-36 -20A41 41 0 0 1 -20 -36" fill="none" stroke="#fff3c4" stroke-width="4" stroke-linecap="round"/>',
   arm:`<path d="M-7 18Q0 25 7 18L5 -40H-5Z" fill="#e4e8ee" ${O}/><circle cy="-15" r="2.4" fill="#141a26"/><circle cy="-24" r="2.4" fill="#141a26"/>`+knob(-42,'#a8552a','#e8a070',13)+C(8.5,'#f0c552',O)+'<path d="M-4 0H4" stroke="#141a26" stroke-width="2.5"/>'},
 3:{name:'베이트릴',body:C(43,'#222838',O)+C(37,'#343d52')+'<path d="M-31 -20A37 37 0 0 1 31 -20L22 -12A25 25 0 0 0 -22 -12Z" fill="#d8392f" stroke="#141a26" stroke-width="2.5"/><path d="M-31 20A37 37 0 0 0 31 20L22 12A25 25 0 0 1 -22 12Z" fill="#a8251e" stroke="#141a26" stroke-width="2.5"/>'
   +`<g fill="#c9d1dc" stroke="#141a26" stroke-width="2.5" stroke-linejoin="round"><path d="${Array.from({length:10},(_,i)=>{const a=i*Math.PI/5-Math.PI/2,r=i%2?13:25;return (i?'L':'M')+(Math.cos(a)*r).toFixed(1)+' '+(Math.sin(a)*r).toFixed(1)}).join('')}Z"/></g>`,
   arm:`<path d="M-5 -36L-7 0L-5 36H5L7 0L5 -36Z" fill="#eef1f6" ${O}/><circle cy="-18" r="2.6" fill="#141a26"/><circle cy="18" r="2.6" fill="#141a26"/>`+knob(-42,'#2b3346','#8896b0')+knob(42,'#2b3346','#8896b0')+C(8.5,'#d8392f',O)+C(3,'#fff')}};
 const k=$('crank'),b=document.createElementNS('http://www.w3.org/2000/svg','svg'),a=b.cloneNode();b.setAttribute('viewBox','-58 -58 116 116');a.setAttribute('viewBox','-58 -58 116 116');b.setAttribute('class','ckBody');k.insertBefore(b,$('ckArm'));$('ckArm').appendChild(a);
 RV.set=v=>{RV.v=v;const S=RV.S[v];k.classList.toggle('rv',!!S);b.style.display=a.style.display=S?'':'none';if(S){b.innerHTML=S.body;a.innerHTML=S.arm}};RV.set(0)}
