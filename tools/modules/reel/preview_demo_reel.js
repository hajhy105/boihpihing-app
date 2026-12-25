/* 미리보기 전용: 릴 모양 바꿔 보기 (앱에는 없음) */
{const d=document.createElement('button');d.type='button';d.id='rvSw';d.style.cssText='position:fixed;z-index:6;left:8px;top:calc(66px + var(--sat,0px));padding:5px 12px;min-height:0;border:2px solid #1b1f2b;background:#ffd23f;color:#1b1f2b;font:14px/1.2 Jua,sans-serif;display:none';
 document.body.appendChild(d);const N={0:'지금 릴',1:'시안 1 스피닝',2:'시안 2 장구통',3:'시안 3 베이트'},set=v=>{RV.set(v);d.innerHTML='🎣 '+N[v]+'<br><small style="font-size:11px">누르면 다음 릴</small>'};
 for(const ev of['pointerdown','touchstart','mousedown'])d.addEventListener(ev,e=>e.stopPropagation());
 d.addEventListener('click',e=>{e.stopPropagation();set((RV.v+1)%4)});set(1);
 setInterval(()=>{d.style.display=document.body.classList.contains('fs')&&$('menu').hidden&&$('spotScreen').hidden?'':'none'},300)}
