/* ===================== 내 장비 정리 (12/15) =====================
   - 내 장비: 가진 것만 보여 줌 (낚시대·채비·펫·스킨). 캐릭터는 전체(점수로 해금)
   - 채비: 릴·봉돌·줄·바늘·찌 분류 버튼
   - 펫: 상점 「펫」 탭에서 사요 (목록 #pets 를 상점/내 장비 사이로 옮김) */
const INV_TK=[['reel','🎣','릴'],['sink','⚫','봉돌'],['line','🧵','낚싯줄'],['hook','🪝','바늘'],['float','🎈','찌']];
let invTkSel='reel';try{invTkSel=localStorage.getItem('bp_invTk')||'reel'}catch(e){}
let invBusy=0;
const invShown=()=>!$('invScreen').hidden;
function invEmptyNote(grid,txt,tab){let n=grid.nextElementSibling;if(!n||!n.classList.contains('invEmpty')){n=document.createElement('div');n.className='invEmpty';grid.after(n)}
  n.innerHTML=`<span>${txt}</span><button type="button" data-invshop="${tab}">🛒 상점에서 보기</button>`;return n}
function invOwnedApply(){if(invBusy)return;invBusy=1;try{
  const inv=$('invScreen');inv.querySelectorAll('.invEmpty').forEach(x=>x.remove());
  /* 채비 */
  const sec=inv.querySelector('.invSec[data-is="tackle"]');
  if(sec){const ids=['tkReel','tkSink','tkLine','tkHook','tkFloat'];const hs=[...sec.querySelectorAll(':scope>h3.tkH')];
    let bar=sec.querySelector(':scope>.invTkSub');if(!bar){bar=document.createElement('div');bar.className='shSub invTkSub';const now=$('tkNow');(now||sec.firstChild).after?now.after(bar):sec.prepend(bar)}
    const cnt=ids.map(id=>{const g=$(id);return g?[...g.children].filter(t=>!(t.querySelector('[data-tk^="buy:"]'))).length:0});
    bar.innerHTML=INV_TK.map((g,i)=>`<button type="button" data-itk="${g[0]}" class="${g[0]===invTkSel?'on':''}"><i>${g[1]}</i>${g[2]} <small>${cnt[i]}</small></button>`).join('');
    INV_TK.forEach((g,i)=>{const on=g[0]===invTkSel,gr=$(ids[i]);if(hs[i])hs[i].classList.toggle('shHide',!on);if(!gr)return;gr.classList.toggle('shHide',!on);
      [...gr.children].forEach(t=>t.classList.toggle('shHide',!!t.querySelector('[data-tk^="buy:"]')));
      if(on&&!cnt[i])invEmptyNote(gr,`아직 가진 ${g[2]}이 없어요`,'tackle')})}
  /* 낚시대 (목록이 내 장비에 있을 때만) */
  const g=$('shop');if(g&&g.closest('#invScreen')){[...g.querySelectorAll(':scope>.rod')].forEach(d=>{const cv=d.querySelector('canvas[data-rod]');const R=cv&&RODS.find(x=>x.id===cv.dataset.rod);if(R&&!rodOwn(R))d.classList.add('shHide')});
    const vis=[...g.querySelectorAll(':scope>.rod')].filter(d=>!d.classList.contains('shHide')).length;if(!vis)invEmptyNote(g,'이 종류의 낚시대가 아직 없어요','rod')}
  /* 펫 */
  const P=$('pets');if(P&&P.closest('#invScreen')){let vis=0;[...P.children].forEach(d=>{const id=d.dataset.pid||'cat';const own=id==='cat'?!!save.petOwn:petOwned(id);d.classList.toggle('shHide',!own);if(own)vis++});if(!vis)invEmptyNote(P,'아직 함께하는 펫이 없어요','pet')}
  else if(P)[...P.children].forEach(d=>d.classList.remove('shHide'));
  /* 스킨 */
  const S=$('skins');if(S){let vis=0;[...S.children].forEach(d=>{const lock=d.classList.contains('lock');d.classList.toggle('shHide',lock);if(!lock)vis++});
    if(!vis){let n=S.nextElementSibling;if(!n||!n.classList.contains('invEmpty')){n=document.createElement('div');n.className='invEmpty';S.after(n)}n.innerHTML='<span>기록급 대물을 잡으면 랩핑이 생겨요</span>'}}
  /* 낚시대 분류 숫자는 가진 것 기준으로 */
  try{const bar=g&&g.previousElementSibling&&g.previousElementSibling.classList.contains('rodSort')?g.previousElementSibling.previousElementSibling:g&&g.previousElementSibling;
    if(bar&&bar.classList.contains('rodSub')&&g.closest('#invScreen')){const own=RODS.filter(r=>rodOwn(r));const s=own.filter(r=>!isFreshRod(r.id)).length,f=own.length-s;const sm=bar.querySelectorAll('small');if(sm[0])sm[0].textContent=s;if(sm[1])sm[1].textContent=f}}catch(e){}
  }finally{requestAnimationFrame(()=>{invBusy=0})}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-itk]');if(b){invTkSel=b.dataset.itk;try{localStorage.setItem('bp_invTk',invTkSel)}catch(_){}try{sfx.click()}catch(_){}invOwnedApply();return}
  const s=e.target.closest('[data-invshop]');if(s){$('invScreen').hidden=true;try{openShop()}catch(_){}try{shTab(s.dataset.invshop)}catch(_){}}});
try{new MutationObserver(()=>{if(invBusy||!invShown())return;clearTimeout(invOwnedApply.t);invOwnedApply.t=setTimeout(invOwnedApply,30)}).observe($('invScreen'),{childList:true,subtree:true})}catch(e){}
/* 펫 목록을 상점 「펫」 탭으로 */
(function(){const tabs=$('shTabs');if(tabs&&!tabs.querySelector('[data-sht="pet"]')){const b=document.createElement('button');b.type='button';b.dataset.sht='pet';b.innerHTML='<b>🐾</b>펫';const w=tabs.querySelector('[data-sht="wear"]');w?w.after(b):tabs.appendChild(b)}
  const wearSec=document.querySelector('#shopScreen .shSec[data-sh="wear"]');if(wearSec&&!document.querySelector('#shopScreen .shSec[data-sh="pet"]')){const s=document.createElement('section');s.className='shSec';s.dataset.sh='pet';s.hidden=true;
    s.innerHTML='<p class="shLead">한 번 데려오면 계속 함께해요 · 간식을 주면 레벨이 올라요</p><div id="shPetHost"></div>';wearSec.after(s)}})();
function petToShop(){const P=$('pets'),h=$('shPetHost');if(P&&h&&P.parentElement!==h){h.appendChild(P);[...P.children].forEach(d=>d.classList.remove('shHide'))}}
function petToInv(){const P=$('pets'),s=document.querySelector('#invScreen .invSec[data-is="pet"]');if(P&&s&&P.parentElement!==s)s.appendChild(P)}
{const ost=shTab;shTab=function(t){const r=ost.apply(this,arguments);if(t==='pet'){try{petToShop();renderLooks()}catch(e){}}return r}}
{const oid=invDraw;invDraw=function(){try{petToInv()}catch(e){}const r=oid.apply(this,arguments);try{invOwnedApply()}catch(e){}return r}}
/* 내 장비 안내 문구 */
try{const t=document.querySelector('#invScreen .invSec[data-is="rod"] .tip');if(t)t.innerHTML='내가 가진 낚시대예요. 눌러서 바꿔 끼고, 새 낚시대는 상점에서 사요. 바꾼 낚시대는 다음 캐스팅부터 적용돼요. <span hidden><b id="shopPts">0</b></span>'}catch(e){}
try{const t=document.querySelector('#invScreen .invSec[data-is="tackle"] .tip');if(t)t.textContent='내가 가진 채비예요. 종류를 골라 포인트와 낚싯대에 맞게 갈아 끼우세요. 새 채비는 상점 › 장비에서 사요.'}catch(e){}
try{const t=document.querySelector('#invScreen .invSec[data-is="look"] .dexcount');if(t)t.textContent='도전하거나 점수를 모으면 열려요'}catch(e){}
try{const t=document.querySelector('#invScreen .invSec[data-is="pet"] .dexcount');if(t)t.textContent='함께하는 펫 · 새 펫은 상점에서 데려와요'}catch(e){}
/* 종류별 정렬일 때, 내 장비에서 가진 게 없는 종류 제목은 숨김 */
function invGrpFix(){const g=$('shop');if(!g||!g.closest('#invScreen'))return;let cur=null,any=false;const fin=()=>{if(cur)cur.classList.toggle('shHide',!any)};
  for(const c of [...g.children]){if(c.classList.contains('rodGrpH')){fin();cur=c;any=false}else if(!c.classList.contains('shHide'))any=true}fin()}
