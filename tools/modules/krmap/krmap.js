/* ===== 전국 지도에서 지역 고르기 (12/25) — 지도 → 지역 누르기 → 그 지역 포인트 ===== */
const KRM={v:'map',img:'data:image/png;base64,__MAP__',
 /* [점 x,y, 이름표 x,y] — 360×516 기준 */
 at:{incheon:[86,110,38,106],taean:[57,175,30,156],boryeong:[78,213,30,205],gunsan:[84,247,34,252],mokpo:[72,353,28,338],wando:[97,399,72,434],yeosu:[166,360,136,420],namhae:[184,354,194,404],tongyeong:[219,352,252,416],geoje:[238,350,306,384],busan:[270,327,326,340],ulsan:[292,286,332,292],pohang:[299,243,332,240],uljin:[297,181,332,176],gangneung:[258,83,284,56],sokcho:[234,41,272,22],ulleung:[326,98,321,127],jeju:[80,474,140,488],
  hangang:[114,105,66,92],chuncheon:[169,71,116,58],paro:[173,50,222,38],yedang:[102,184,74,206],chungju:[189,154,216,130],daecheong:[158,202,152,228],andong:[249,187,262,212],jangseong:[100,302,96,276],gurye:[149,317,196,300]}};
function krmHtml(fr){const evs=EVENTS.filter(e=>evtOn(e)||evtSoon(e)),hot=HOT.v&&HOT.v.best[fr?'fresh':'sea'];const cur=(POINT()||{}).r||save.region;
 const R=WX_REGIONS.filter(r=>!!r.fresh===fr&&KRM.at[r.id]);
 return `<div class="krMap${typeof isNight==='function'&&isNight()?' nt':''}"><img src="${KRM.img}" alt="" draggable="false"><svg viewBox="0 0 360 516" aria-hidden="true">${R.map(r=>{const a=KRM.at[r.id];return `<path d="M${a[0]} ${a[1]}L${a[2]} ${a[3]}"/><circle cx="${a[0]}" cy="${a[1]}" r="4.5" class="${r.id===cur?'on':''}"/>`}).join('')}</svg>${R.map(r=>{const a=KRM.at[r.id],ev=evs.find(e=>e.reg===r.id),h=hot&&hot.p.r===r.id;return `<button type="button" class="krPin${r.id===cur?' on':''}" data-region="${r.id}" aria-label="${r.name} 낚시 포인트 보기" style="left:${(a[2]/3.6).toFixed(2)}%;top:${(a[3]/5.16).toFixed(2)}%">${r.name}${h?'<i>🔥</i>':ev?`<i>${ev.ico}</i>`:''}</button>`}).join('')}</div>`}
function krmBanner(reg){const L=typeof LM_SRC!=='undefined'&&LM_SRC[reg],r=WX_REGIONS.find(x=>x.id===reg)||{};
 return `<button type="button" class="krBack" data-krback="1">‹ 전국 지도</button><div class="krBan${L?'':' no'}"${L?` style="background-image:url(${L[1]})"`:''}><b>${r.full||r.name}</b>${L?`<small>📍 ${L[0]}</small>`:''}${(()=>{const G=LM_SIGN[reg];return G?`<svg class="krSign" viewBox="0 0 160 78" aria-hidden="true"><text x="${G[1]}" y="${G[2]+2.6}" font-size="${G[3]}" text-anchor="middle" dominant-baseline="central">${G[0]}</text></svg>`:''})()}</div>`}
function krmPaint(){if(KRP.down){KRP.q=true;return}const S=$('spotScreen'),L=$('spotList');if(!S||!L)return;const m=KRM.v==='map',reg=save.region||'busan';S.classList.toggle('krm',m);S.classList.toggle('krr',!m);
 const h=S.querySelector('.sheet-head h2');if(h)h.textContent=m?'어디로 갈까요?':'어느 포인트로 갈까요?';
 let b=$('krBox');if(!b||b.parentElement!==L){b=document.createElement('div');b.id='krBox';const t=L.querySelector('.waterTabs');t?t.after(b):L.prepend(b)}
 const H=m?krmHtml(isFreshReg(reg)):krmBanner(reg);if(b.__h!==H){b.__h=H;b.innerHTML=H}}
/* 누르는 도중에 화면을 다시 그리면 누르던 버튼이 사라져 탭이 무시된다 → 손을 뗄 때까지 미룬다 */
const KRP={down:false,q:false,t:0};
function krpEnd(){clearTimeout(KRP.t);KRP.down=false;if(KRP.q){KRP.q=false;if(!$('spotScreen').hidden)renderSpotList()}}
document.addEventListener('pointerdown',e=>{if(e.target.closest&&e.target.closest('#spotScreen')){clearTimeout(KRP.t);KRP.down=true;KRP.t=setTimeout(krpEnd,4000)}},true);
for(const ev of['pointerup','pointercancel'])document.addEventListener(ev,()=>{if(KRP.down){clearTimeout(KRP.t);KRP.t=setTimeout(krpEnd,400)}},true);
{const o=hotPaint;hotPaint=function(){if(KRP.down){KRP.q=true;return}return o.apply(this,arguments)}}
{const o=renderSpotList;renderSpotList=function(){if(KRP.down&&!$('spotScreen').hidden){KRP.q=true;return}const r=o.apply(this,arguments);try{krmPaint();hotFetch().then(()=>{if(KRP.down){KRP.q=true;return}if(!$('spotScreen').hidden&&KRM.v==='map')krmPaint()})}catch(e){}return r}}
{const o=openSpots;openSpots=function(){KRM.v=KRM.next||'map';KRM.next=null;const r=o.apply(this,arguments);$('spotScreen').scrollTop=0;return r}}
document.addEventListener('click',e=>{/* 진짜 클릭이 왔으면 미루기를 풀고, 지도 빈 곳·점을 눌렀으면 가장 가까운 지역으로 */
 KRP.down=false;KRP.q=false;clearTimeout(KRP.t);
 const M=e.target.closest&&e.target.closest('.krMap');if(!M||e.target.closest('.krPin'))return;
 const m=M.getBoundingClientRect(),x=(e.clientX-m.left)/m.width*360,y=(e.clientY-m.top)/m.height*516;let best=null;
 for(const p of M.querySelectorAll('.krPin')){const a=KRM.at[p.dataset.region],d=Math.min(Math.hypot(a[0]-x,a[1]-y),Math.hypot(a[2]-x,(a[3]-y)*1.3));if(!best||d<best.d)best={d,p}}
 if(best&&best.d<34)best.p.click()},true);
document.addEventListener('click',e=>{const t=e.target.closest&&e.target.closest('[data-region],[data-water],[data-krback],[data-evgo]');if(!t)return;
 if(t.dataset.evgo){KRM.next='reg';return}
 if($('spotScreen').hidden)return;
 if(t.dataset.krback){KRM.v='map';try{sfx.click()}catch(x){}renderSpotList();$('spotScreen').scrollTop=0;return}
 if(t.dataset.region){KRM.v='reg';setTimeout(()=>{$('spotScreen').scrollTop=0},0)}else KRM.v='map'},true);
{const o=window.appBack;window.appBack=()=>{const T=$('trPick');if(!$('spotScreen').hidden&&KRM.v==='reg'&&(!T||T.hidden)&&$('travel').hidden&&$('noticeScreen').hidden&&$('mailScreen').hidden){KRM.v='map';renderSpotList();$('spotScreen').scrollTop=0;return true}return o?o():false}}
/* 낚시 화면 명소 간판 글씨 (보령해저터널): 캔버스 위에 선명한 글씨로 */
{let e=null;const R0=render;render=function(){window.__lmGeo=null;const r=R0.apply(this,arguments);const g=window.__lmGeo,P=g&&POINT(),G=P&&LM_SIGN[P.r],ok=G&&g.c.isConnected&&document.body.classList.contains('fs')&&['idle','aim','wait','cast','bite'].includes(st);
 if(!ok){if(e)e.style.display='none';return r}
 if(!e){e=document.createElement('div');e.id='lmSignEl';e.textContent='';document.body.appendChild(e)}
 const b=g.c.getBoundingClientRect(),S=b.width/g.c.width,n=TD.night;e.textContent=G[0];e.style.cssText=`position:fixed;left:0;top:0;z-index:2;pointer-events:none;white-space:nowrap;line-height:1;font-family:Jua,sans-serif;color:#fff;opacity:${(1-n*.55).toFixed(2)};font-size:${(G[3]*g.k*S).toFixed(1)}px;transform:translate(${(b.left+(g.x+G[1]*g.k)*S).toFixed(1)}px,${(b.top+(g.y+G[2]*g.k)*S).toFixed(1)}px) translate(-50%,-50%)`;return r}}
