/* 미리보기 전용: 배낚시 새 화면 바로 가기 버튼 */
try{(function(){const b=document.createElement('button');b.type='button';b.textContent='🚤 배낚시 화면 보기';b.style.cssText='position:fixed;left:50%;transform:translateX(-50%);bottom:calc(12px + env(safe-area-inset-bottom));z-index:9999;font:15px Jua,sans-serif;padding:10px 16px;border-radius:14px;border:3px solid #0b1a2c;background:#ffd36b;box-shadow:0 3px 0 #0b1a2c';
  b.onclick=()=>{try{save.spot='boat';try{goSpot('boat')}catch(e){}store();if(!$('menu').hidden){const go=[...document.querySelectorAll('button')].find(x=>/게임하기/.test(x.textContent));}$('menu').hidden=true;document.body.classList.add('fs');b.hidden=true}catch(e){console.warn(e)}};
  document.body.appendChild(b);setInterval(()=>{b.hidden=$('menu').hidden},800)})()}catch(e){}
