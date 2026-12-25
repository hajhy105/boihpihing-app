/* 미리보기 전용: 첫 화면 시안 바꿔 보기 (앱에는 없음) */
{const d=document.createElement('button');d.type='button';d.id='h2sw';d.style.cssText='position:absolute;z-index:5;right:74px;top:calc(12px + var(--sat,0px));width:66px;height:46px;min-height:0;padding:0;border:2px solid #1b1f2b;background:#ffd23f;color:#1b1f2b;font:15px/1.15 Jua,sans-serif';
 $('menu').appendChild(d);const set=v=>{homSet(v);d.innerHTML=(v?'시안 '+v:'지금 홈')+'<br><small style="font-size:11px">누르면 다음</small>'};
 d.addEventListener('click',e=>{e.stopPropagation();set((HOM.v+1)%4)});set(1)}
